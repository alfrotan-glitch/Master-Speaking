#!/usr/bin/env python3
"""Validate the improved Master Speaking course in SOURCE and GENERATED OUTPUT.

Checks the Student/Teacher DOCX, PDF, EPUB and HTML editions, the alignment
between the two books, the generated documentation, accessibility metadata,
navigation, links and honest resource-status statements. Writes a reproducible
results report to docs/master-speaking-automated-validation.md.
"""
from __future__ import annotations

import json
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pymupdf
from docx import Document
from docx.oxml.ns import qn
from lxml import etree, html as lxml_html
from pdf_text_checks import contains_all_headings, contains_heading

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
import curriculum_framework as CF  # noqa: E402
import speaking_enrichment as SE  # noqa: E402
import render_curriculum as RC  # noqa: E402
import final_curriculum as FQ  # noqa: E402
import delivery_model as DM  # noqa: E402
import final_editorial_pass as EP  # noqa: E402

STUDENT = ROOT / "proof" / "Master Speaking (TOEFL House)"
TEACHER = ROOT / "proof" / "Master Speaking — Teacher's Book (TOEFL House)"
REPORT = ROOT / "docs" / "master-speaking-automated-validation.md"


class Checks:
    def __init__(self):
        self.rows = []

    def check(self, name, condition, detail=""):
        ok = bool(condition)
        self.rows.append((name, "PASS" if ok else "FAIL", detail))
        return ok

    @property
    def failures(self):
        return [r for r in self.rows if r[1] == "FAIL"]


def docx_text(doc):
    return ("\n".join(p.text for p in doc.paragraphs) + "\n" +
            "\n".join(c.text for t in doc.tables for r in t.rows for c in r.cells))


def norm(text):
    """Whitespace/case-normalized text for the delivery-model checks."""
    return re.sub(r"\s+", " ", text).casefold()


def epub_links(path):
    """Return (errors, checked, external, xhtml_docs)."""
    errors, checked, external = [], 0, 0
    docs = {}
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        for name in names:
            if name.endswith((".xhtml", ".svg")):
                docs[name] = etree.fromstring(z.read(name), parser)
        ids = {name: set(node.xpath("//@id")) for name, node in docs.items()}
        for name, node in docs.items():
            for element in node.xpath("//*[@href or @src]"):
                for key in ("href", "src"):
                    href = element.get(key)
                    if not href or href.startswith("data:"):
                        continue
                    parsed = urlsplit(href)
                    if parsed.scheme or parsed.netloc:
                        external += 1
                        continue
                    dest = (posixpath.normpath(posixpath.join(
                        posixpath.dirname(name), unquote(parsed.path)))
                        if parsed.path else name)
                    if dest not in names:
                        errors.append(f"{name}: missing {key}={href}")
                    elif parsed.fragment and dest in ids and unquote(parsed.fragment) not in ids[dest]:
                        errors.append(f"{name}: broken fragment {href}")
                    checked += 1
    return errors, checked, external, docs


def nav_links(path):
    with zipfile.ZipFile(path) as z:
        name = next((n for n in z.namelist() if n.endswith("nav.xhtml")), None)
        if not name:
            return []
        root = etree.fromstring(z.read(name), etree.XMLParser(
            resolve_entities=False, no_network=True))
        ns = {"x": "http://www.w3.org/1999/xhtml"}
        navs = root.xpath("//x:nav", namespaces=ns)
        nav = next((n for n in navs
                    if n.get("{http://www.idpf.org/2007/ops}type") == "toc"), None)
        if nav is None:
            nav = navs[0] if navs else None
        if nav is None:
            return []
        return [" ".join(" ".join(a.itertext()).split())
                for a in nav.xpath(".//x:a", namespaces=ns)]


def main():
    c = Checks()
    c.check("Curriculum framework data is complete", CF.validate_framework(),
            "8 units, 9 course outcomes, 12 speaking abilities, 5 lesson blueprints")
    c.check("Speaking enrichment data is complete", SE.validate_enrichment(),
            "8 workshops x 7 parts, 8 fluency steps, 8 studio upgrades, 6 rubric criteria")
    c.check("Rendering data is complete", RC.validate_render_data(),
            "shared Student/Teacher renderer validates both data modules")

    grammar_lessons = [num for n in range(1, 9)
                       for num, _ in SE.GRAMMAR_INTEGRATION[n]["lessons"]]
    c.check("All 16 grammar lessons mapped once", sorted(grammar_lessons) == list(range(1, 17)),
            f"mapped {len(grammar_lessons)} cross-references")

    # ---- Student Book DOCX ----
    student_doc = Document(str(STUDENT) + ".docx")
    s_text = docx_text(student_doc)
    teacher_doc = Document(str(TEACHER) + ".docx")
    t_text = docx_text(teacher_doc)
    c.check("Student DOCX uses A4 sections",
            all(abs(s.page_width.inches - 8.27) < .05 and
                abs(s.page_height.inches - 11.69) < .05
                for s in student_doc.sections),
            f"{len(student_doc.sections)} sections")
    c.check("Student DOCX metadata names TOEFL HOUSE",
            student_doc.core_properties.author == "TOEFL HOUSE")
    student_footer_xml = "\n".join(s.footer._element.xml
                                   for s in student_doc.sections)
    c.check("Student DOCX has a branded live page-number footer",
            "TOEFL HOUSE" in student_footer_xml and
            'w:instr="PAGE"' in student_footer_xml,
            "replaces the legacy LibreOffice-rendered 1899 date footer")
    graphics = list(student_doc.element.body.iter(qn("wp:docPr")))
    missing_alt = [g for g in graphics if not (g.get("descr") or g.get("title"))]
    decorative = [g for g in graphics if "Decorative empty text panel" in (g.get("descr") or "")]
    c.check("All graphic objects have alt/title descriptions", not missing_alt,
            f"{len(graphics)} graphics, {len(missing_alt)} missing, "
            f"{len(decorative)} factually marked decorative")
    build_report = (ROOT / "docs" / "master-speaking-publication-audit.md").read_text(encoding="utf-8")
    c.check("Three source empty text boxes resolved during conversion",
            "'decorative_marked': 3" in build_report and
            "'unresolved': 0" in build_report,
            "all three are factually marked decorative in the intermediate "
            "DOCX; one is removed with the rebuilt contents in the final DOCX")

    for n in range(1, 9):
        c.check(f"Unit {n} framework, studio, workshop and fluency block",
                all(marker in s_text for marker in (
                    f"UNIT {n} LEARNING FRAMEWORK", f"PRONUNCIATION WORKSHOP {n}",
                    f"FLUENCY DEVELOPMENT {n}")) and
                s_text.count("SPEAKING STUDIO |") == 8)
    for label in SE.WORKSHOP_PARTS:
        mapped = {"Short explanation": "1. Short explanation",
                  "Examples": "2. Examples",
                  "Teacher modeling": "3. Teacher modeling",
                  "Controlled repetition": "4. Controlled repetition",
                  "Guided practice": "5. Guided practice",
                  "Communicative speaking application": "6. Communicative speaking application",
                  "Self-correction or peer feedback": "7. Self-correction or peer feedback"}[label]
        c.check(f"Pronunciation workshop part present 8x: {label}",
                s_text.count(mapped) >= 8, f"{s_text.count(mapped)} occurrences")
    for marker, count in (("ASSESSED SPEAKING PERFORMANCE", 8),
                          ("Preparation — notes only", 8),
                          ("Follow-up questions", 8),
                          ("Unscripted twist card", 8),
                          ("Feedback criteria for this studio", 8),
                          ("Support and extension", 8),
                          ("Reflection and homework", 8),
                          ("Repeat-and-improve", 8),
                          ("Retelling and summarizing", 8),
                          ("Impromptu speaking", 8),
                          ("Picture or situation description", 8),
                          ("Pair conversation simulation", 8)):
        c.check(f"Student Book contains {count}x '{marker}'",
                s_text.count(marker) >= count, f"{s_text.count(marker)} occurrences")
    c.check("Course-level outcomes in Student Book",
            sum(1 for o in CF.COURSE_OUTCOMES if o in s_text) >= 8,
            f"{len(CF.COURSE_OUTCOMES)} authored outcomes")
    c.check("All 32 unit outcomes in Student Book",
            sum(1 for n in range(1, 9) for o in CF.UNIT_CURRICULUM[n]["outcomes"]
                if EP.normalize_text(o) in s_text) >= 32)
    for criterion in SE.RUBRIC:
        c.check(f"Rubric criterion in Student Book: {criterion['name']}",
                criterion["name"] in s_text)
    for marker in ("Baseline speaking assessment", "Assessment points through the course",
                   "STUDENT PROGRESS RECORD", "FINAL SPEAKING ASSESSMENT",
                   "LISTENING RESOURCE STATUS", "Optional grammar support",
                   "Fluency progression", "Pronunciation and intelligibility",
                   "PARALLEL BASELINE AND FINAL FORMS", "IMPLEMENTATION AND PACING",
                   "RESEARCH AND CLAIMS NOTES", "EDITORIAL AND CULTURAL USE NOTES",
                   "CURRICULUM CONSOLIDATION AND TRACEABILITY",
                   "LISTENING: ORIGINAL CLASSROOM PASSAGE"):
        c.check(f"Student Book section: {marker}", marker in s_text)
    c.check("Non-disclosure rule in Student Book", SE.NON_DISCLOSURE_RULE in s_text)
    remaining = [old for old in SE.CULTURAL_PROMPT_EDITS if old in s_text]
    remaining += [old for old in FQ.EDITORIAL_EXACT_EDITS if old in s_text]
    c.check("Disclosure-demanding prompts and obsolete research wording revised",
            not remaining, f"{len(remaining)} unrevised strings")
    c.check("Eight optional grammar cross-references in Student Book",
            sum(1 for n in range(1, 9)
                if SE.GRAMMAR_INTEGRATION[n]["student_reference"] in s_text) == 8)
    c.check("No hard-coded legacy page numbers in Student Book",
            not re.findall(r"\bPage\s*\d+\b", s_text))
    student_hyperlinks = [str(r.target_ref) for r in student_doc.part.rels.values()
                          if r.is_external]
    ted_links = [u for u in student_hyperlinks if "ted.com/talks/" in u]
    c.check("Seven publisher-hosted listening links in Student DOCX",
            len(ted_links) == 7, f"{len(ted_links)} TED links")
    c.check("No unsafe link schemes in Student DOCX",
            not any(u.startswith(("javascript:", "file:", "http://127.", "http://localhost"))
                    for u in student_hyperlinks))
    heads1 = [p.text.strip() for p in student_doc.paragraphs
              if p.style.name == "Heading 1"]
    c.check("Semantic heading hierarchy retained",
            10 <= len(heads1) <= 25 and not any(
                re.match(r"(?i)^(\d+[.)]|_____|choose the best answer)", h) for h in heads1),
            f"{len(heads1)} Heading 1 entries")

    # ---- Teacher's Book DOCX ----
    c.check("Teacher DOCX uses A4 sections",
            all(abs(s.page_width.inches - 8.27) < .05 and
                abs(s.page_height.inches - 11.69) < .05
                for s in teacher_doc.sections))
    c.check("Teacher DOCX metadata names TOEFL HOUSE",
            teacher_doc.core_properties.author == "TOEFL HOUSE")
    teacher_footer_xml = "\n".join(s.footer._element.xml
                                   for s in teacher_doc.sections)
    c.check("Teacher DOCX has a branded live page-number footer",
            "TOEFL HOUSE" in teacher_footer_xml and
            'w:instr="PAGE"' in teacher_footer_xml)
    for marker in ("COURSE OVERVIEW, LEVEL AND PLACEMENT",
                   "COURSE AND UNIT LEARNING OUTCOMES",
                   "CORE LESSON CONSOLIDATION AND TRACEABILITY",
                   "LESSON ARCHITECTURE AND TIMING",
                   "SPEAKING ASSESSMENT SYSTEM",
                   "PRONUNCIATION AND FLUENCY PROGRESSION",
                   "LISTENING RESOURCE INVENTORY",
                   "GRAMMAR INTEGRATION MAP",
                   "CULTURAL AND CONTEXTUAL GUIDANCE",
                   "TWO-MONTH DELIVERY CALENDAR",
                   "70-MINUTE SESSION TIMING TEMPLATES",
                   "ASSESSMENT AND PROGRESS SCHEDULE",
                   "32-SESSION ACTIVE STUDENT TALK VERIFICATION",
                   "IMPLEMENTATION, PLACEMENT AND PACING",
                   "PARALLEL ASSESSMENT FORMS AND MODERATION",
                   "SOURCE AND CLAIMS VERIFICATION",
                   "STUDENT TALKING TIME AUDIT",
                   "COMPLETE STUDENT-ACTIVITY GUIDANCE INDEX",
                   "LISTENING AUDIT AND ANSWER-GUIDANCE POLICY",
                   "CULTURAL SUITABILITY REVIEW",
                   "One shared six-criterion speaking rubric",
                   "Placement guidance", "Recommended course pacing",
                   "Classroom management for speaking time",
                   "Assessment blueprint", "Progress tracking",
                   "Rater consistency and fair scoring",
                   "Final course assessment", "FINAL PERFORMANCE AND TEACHER RECORD"):
        c.check(f"Teacher Book section: {marker}", marker in t_text)
    for marker, count in (("Learning objective", 32), ("Time allocation", 32),
                          ("Required materials", 32), ("Preparation", 32),
                          ("Pair/group organization", 32),
                          ("Common learner difficulties", 32),
                          ("Correction strategies", 32),
                          ("Differentiation — support", 32),
                          ("Differentiation — extension", 32),
                          ("Assessment guidance", 32),
                          ("Homework instructions", 32),
                          ("Suggested teacher language", 32),
                          ("Talk min", 32),
                          ("Talk evidence by stage", 32),
                          ("Active student speaking time", 32),
                          ("LESSON PLANS AND TEACHING PROCEDURE", 8),
                          ("Speaking Studio — teacher guidance", 8),
                          ("pronunciation workshop — teacher notes", 8)):
        c.check(f"Teacher Book contains {count}x '{marker}'",
                t_text.count(marker) >= count, f"{t_text.count(marker)} occurrences")
    c.check("All six rubric criteria in Teacher Book",
            all(criterion["name"] in t_text for criterion in SE.RUBRIC))
    t_lower = t_text.casefold()
    c.check("Baseline, unit, mid-course and final assessment in Teacher Book",
            all(k in t_lower for k in ("baseline", "unit's assessed studio performance",
                                       "mid-course", "final assessment")))
    from offline_listening import OFFLINE
    c.check("Eight offline listening passages and keys in Teacher Book",
            all(p["title"] in t_text and
                all(q in t_text and a in t_text for q, a in p["checks"])
                for p in OFFLINE.values()))
    teacher_ted = [str(r.target_ref) for r in teacher_doc.part.rels.values()
                   if r.is_external and "ted.com/talks/" in str(r.target_ref)]
    c.check("Seven publisher-hosted listening links in Teacher DOCX",
            len(teacher_ted) == 7, f"{len(teacher_ted)} TED links")

    # ---- Student / Teacher alignment ----
    c.check("Both books use the identical six assessment criteria",
            all(criterion["name"] in s_text and criterion["name"] in t_text
                for criterion in SE.RUBRIC))
    c.check("Both books print the identical non-disclosure rule",
            SE.NON_DISCLOSURE_RULE in s_text and SE.NON_DISCLOSURE_RULE in t_text)
    c.check("All eight assessed performance tasks aligned",
            all(SE.FLUENCY_LADDER[n]["assessed"]["task"] in s_text and
                SE.FLUENCY_LADDER[n]["assessed"]["task"] in t_text
                for n in range(1, 9)))
    c.check("All eight studio feedback criteria aligned",
            all(all(item in s_text and item in t_text
                    for item in SE.STUDIO_UPGRADES[n]["criteria"])
                for n in range(1, 9)))
    c.check("All eight workshop titles aligned",
            all(SE.PRONUNCIATION_WORKSHOPS[n]["title"] in s_text and
                SE.PRONUNCIATION_WORKSHOPS[n]["title"] in t_text
                for n in range(1, 9)))
    c.check("All eight unit first outcomes aligned",
            all(EP.normalize_text(CF.UNIT_CURRICULUM[n]["outcomes"][0]) in s_text and
                EP.normalize_text(CF.UNIT_CURRICULUM[n]["outcomes"][0]) in t_text
                for n in range(1, 9)))

    # ---- Corrected 32 x 70-minute delivery model ----
    c.check("Exactly one confirmed delivery model",
            len(FQ.IMPLEMENTATION["scenarios"]) == 1 and DM.validate_delivery_model())
    scenario = FQ.IMPLEMENTATION["scenarios"][0]
    pacing_doc = (ROOT / "docs" / "master-speaking-implementation-pacing.md").read_text(encoding="utf-8")
    c.check(f"Confirmed delivery model {scenario['name']} in both books and guide",
            all(norm(scenario["name"]) in norm(text) for text in
                (s_text, t_text, pacing_doc)),
            scenario["duration"])
    c.check("Exact 32 x 70-minute / 37-hour-20-minute calculation in both books and guide",
            all(norm("32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes") in norm(text)
                for text in (s_text, t_text, pacing_doc)),
            "2,240 minutes / 37 hours and 20 minutes")
    c.check("24 core sessions + 8 integrated Studios stated consistently",
            all(norm("24 core sessions + 8 assessed Speaking Studios") in norm(text)
                for text in (s_text, t_text, pacing_doc)),
            "32 taught sessions")
    c.check("Source model has 32 sessions, 70 minutes and 37 hours 20 minutes",
            DM.SESSION_COUNT == 32 and DM.SESSION_MINUTES == 70 and
            DM.TOTAL_MINUTES == 2240 and DM.TOTAL_HOURS_TEXT == "37 hours and 20 minutes")
    c.check("All 32 numbered session plans appear in the Teacher Book",
            all(norm(f"Session {i} — Unit {((i - 1) // 4) + 1}") in norm(t_text)
                for i in range(1, 33)),
            "Sessions 1–32")
    c.check("All 32 plans carry explicit stage talk minutes and evidence",
            t_text.count("Talk min") >= 32 and
            t_text.count("Talk evidence by stage") >= 32 and
            t_text.count("Active student speaking time") >= 32,
            "8 stages per plan, >=42 min talk per session")
    c.check("Teacher Book contains all 40 original lesson traceability IDs",
            all(f"U{unit}-L{slot}" in t_text
                for unit in range(1, 9) for slot in range(1, 6)))
    for label, text in (("Student DOCX", s_text), ("Teacher DOCX", t_text)):
        residuals = [phrase for phrase in FQ.VALIDATION_BANNED_PHRASES
                     if norm(phrase) in norm(text)]
        residuals += [pattern for pattern in FQ.STYLE_RESIDUAL_PATTERNS
                      if re.search(pattern, text, flags=re.IGNORECASE)]
        c.check(f"No retired delivery wording in {label}", not residuals,
                f"{len(residuals)} residuals")

    # ---- PDF editions ----
    with pymupdf.open(str(STUDENT) + ".pdf") as pdf:
        s_pages = pdf.page_count
        s_pdf_text = "\n".join(p.get_text() for p in pdf)
        s_blank = [i + 1 for i, p in enumerate(pdf) if len(p.get_text().strip()) < 20]
        s_bookmarks = pdf.get_toc()
        s_a4 = all(abs(p.rect.width - 595.28) < 3 and abs(p.rect.height - 841.89) < 3
                   for p in pdf)
        s_images = sum(len(p.get_images()) for p in pdf)
        s_outside = [(i + 1, b) for i, page in enumerate(pdf)
                     for b in page.get_text("blocks")
                     if b[0] < -1 or b[1] < -1 or
                     b[2] > page.rect.width + 1 or b[3] > page.rect.height + 1]
    c.check("Student PDF is fully A4 and searchable",
            s_a4 and len(s_pdf_text) > 30000,
            f"{s_pages} A4 pages, {len(s_pdf_text)} extracted characters, {s_images} images")
    c.check("Student PDF has no blank pages", not s_blank, f"blank pages: {s_blank}")
    c.check("Student PDF embeds all 16 retained source illustrations",
            s_images >= 16,
            f"{s_images} images detected; 8 third-party video stills were "
            "intentionally retired with their unverified listening blocks")
    student_pdf_topics = [t for _, t, _ in s_bookmarks]
    c.check("Student PDF has curated bookmarks including final QA sections",
            len(s_bookmarks) >= 17 and
            all(topic in student_pdf_topics for topic in (
                "Parallel Baseline and Final Forms", "Implementation and Pacing",
                "Research and Claims Notes", "Editorial and Cultural Use Notes")),
            ", ".join(student_pdf_topics[:3]) + " ...")
    student_pdf_headings = (
        "COURSE FRAMEWORK AND LEARNING OUTCOMES", "SPEAKING ASSESSMENT SYSTEM",
        "STUDENT PROGRESS RECORD", "FINAL SPEAKING ASSESSMENT",
        "LISTENING RESOURCE STATUS", "PRONUNCIATION WORKSHOP 1",
        "ASSESSED SPEAKING PERFORMANCE")
    missing_student_pdf = contains_all_headings(s_pdf_text, student_pdf_headings)
    c.check("Student PDF contains course, assessment and unit sections",
            not missing_student_pdf,
            "renderer-independent heading check; missing: " +
            (", ".join(missing_student_pdf) or "none"))
    c.check("Student PDF page numbers are present",
            "MASTER SPEAKING" in s_pdf_text.upper() and
            bool(re.search(r"MASTER SPEAKING\s*\|\s*\d+", s_pdf_text, re.I)),
            "footer page label detected in extracted PDF text")
    with pymupdf.open(str(TEACHER) + ".pdf") as pdf:
        t_pages = pdf.page_count
        t_pdf_text = "\n".join(p.get_text() for p in pdf)
        t_blank = [i + 1 for i, p in enumerate(pdf) if len(p.get_text().strip()) < 20]
        t_bookmarks = pdf.get_toc()
        t_a4 = all(abs(p.rect.width - 595.28) < 3 and abs(p.rect.height - 841.89) < 3
                   for p in pdf)
        t_outside = [(i + 1, b) for i, page in enumerate(pdf)
                     for b in page.get_text("blocks")
                     if b[0] < -1 or b[1] < -1 or
                     b[2] > page.rect.width + 1 or b[3] > page.rect.height + 1]
    for label, outside in (("Student", s_outside), ("Teacher", t_outside)):
        c.check(f"{label} PDF has no text outside the page boundary",
                not outside, f"{len(outside)} out-of-page text blocks")
    preview = ROOT / "proof" / "visual-preview"
    c.check("Sampled visual proof is available with honest limits",
            all((preview / name).is_file() for name in (
                "README.md", "master-student-contact-sheet.jpg",
                "master-teacher-contact-sheet.jpg")) and
            "not a substitute for a printer's full-page proof" in
            (preview / "README.md").read_text(encoding="utf-8"),
            "A4 layout, representative pages and no clipped text blocks")
    external_urls = [r[2] for r in SE.LISTENING_ROWS if r[2]]
    for label, text in (("Student", s_pdf_text), ("Teacher", t_pdf_text)):
        # Story may wrap a long address at a path boundary; remove layout
        # whitespace before comparing to the authored source URL.
        flat = re.sub(r"\s+", "", text)
        c.check(f"{label} PDF prints all seven third-party addresses",
                flat.count("ted.com/talks/") >= 7 and
                all(url.replace("https://www.", "") in flat for url in external_urls),
                "non-clickable print fallback can still be used offline; the "
                "Teacher Book repeats each address in its audit and delivery sections")
    c.check("Teacher PDF is fully A4 and searchable",
            t_a4 and len(t_pdf_text) > 50000,
            f"{t_pages} A4 pages, {len(t_pdf_text)} extracted characters")
    c.check("Teacher PDF has no blank pages", not t_blank, f"blank pages: {t_blank}")
    c.check("Teacher PDF has curated navigation", len(t_bookmarks) >= 20,
            f"{len(t_bookmarks)} bookmarks")
    teacher_pdf_headings = (
        "COURSE OVERVIEW, LEVEL AND PLACEMENT",
        "LESSON ARCHITECTURE AND TIMING", "SPEAKING ASSESSMENT SYSTEM",
        "LESSON PLANS AND TEACHING PROCEDURE", "GRAMMAR INTEGRATION MAP")
    missing_teacher_pdf = contains_all_headings(t_pdf_text, teacher_pdf_headings)
    c.check("Teacher PDF contains course and lesson-plan sections",
            not missing_teacher_pdf,
            "renderer-independent heading check; missing: " +
            (", ".join(missing_teacher_pdf) or "none"))
    c.check("Teacher PDF page numbers are present",
            "MASTER SPEAKING" in t_pdf_text.upper() and
            bool(re.search(r"MASTER SPEAKING[^\n]{0,40}\|\s*\d+", t_pdf_text, re.I)))

    # ---- EPUB editions ----
    for label, path in (("Student", STUDENT), ("Teacher", TEACHER)):
        epub = Path(str(path) + ".epub")
        with zipfile.ZipFile(epub) as z:
            names = z.namelist()
            c.check(f"{label} EPUB package basics",
                    names and names[0] == "mimetype" and
                    z.read("mimetype") == b"application/epub+zip" and
                    "META-INF/container.xml" in names,
                    f"{len(names)} package members")
            parser = etree.XMLParser(resolve_entities=False, no_network=True)
            bad_xml = []
            for name in names:
                if name.endswith((".xhtml", ".opf", ".ncx", ".xml")):
                    try:
                        etree.fromstring(z.read(name), parser)
                    except etree.XMLSyntaxError as exc:
                        bad_xml.append(f"{name}: {exc}")
            c.check(f"{label} EPUB XML is well formed", not bad_xml,
                    "; ".join(bad_xml[:2]))
            xhtml = b"".join(z.read(n) for n in names if n.endswith(".xhtml"))
            c.check(f"{label} EPUB declares language",
                    b'lang="en"' in xhtml and b'xml:lang="en"' in xhtml)
            img_tags = re.findall(rb"<img[^>]*>", xhtml)
            c.check(f"{label} EPUB images have alt attributes",
                    all(b"alt=" in tag for tag in img_tags),
                    f"{len(img_tags)} image tags")
            ids = re.findall(rb'\sid="([^"]+)"', xhtml)
            c.check(f"{label} EPUB has no duplicate IDs", len(ids) == len(set(ids)))
        errors, checked, external, _ = epub_links(epub)
        c.check(f"{label} EPUB internal links resolve", not errors,
                f"{checked} internal resources checked, {external} external, "
                f"{len(errors)} broken")
        links = nav_links(epub)
        c.check(f"{label} EPUB navigation includes new course sections",
                any("COURSE" in x.upper() or "ASSESSMENT SYSTEM" in x.upper()
                    for x in links), f"{len(links)} navigation entries")
    with zipfile.ZipFile(str(STUDENT) + ".epub") as z:
        student_epub_images = sum(1 for n in z.namelist()
                                  if re.search(r"\.(png|jpe?g|gif|svg)$", n, re.I))
    c.check("Student EPUB preserves all 16 retained source illustrations",
            student_epub_images == 16 and
            "**intentionally retired video dependent images:** 8" in build_report,
            f"{student_epub_images} embedded images; 8 video-dependent stills "
            "retired with their unverified questions")
    c.check("Build report agrees with generated EPUB image count",
            f"**epub embedded images:** {student_epub_images}" in build_report,
            "detects the Pandoc 3.9 image-dropping regression")
    c.check("Portable Pandoc is pinned to the tested 3.6.1 wheel",
            "pypandoc-binary==1.15" in (ROOT / "build_spec" / "requirements.txt").read_text(encoding="utf-8"))
    student_epub_links = nav_links(Path(str(STUDENT) + ".epub"))
    c.check("Student EPUB navigation includes course and final QA sections",
            len(student_epub_links) >= 17 and
            all(topic in student_epub_links for topic in (
                "Parallel Baseline and Final Forms", "Implementation and Pacing",
                "Research and Claims Notes", "Editorial and Cultural Use Notes")),
            f"{len(student_epub_links)} navigation entries")

    # ---- HTML editions ----
    for label, path in (("Student", STUDENT), ("Teacher", TEACHER)):
        html_path = Path(str(path) + ".html")
        raw = html_path.read_text(encoding="utf-8")
        # Pandoc wraps long headings across source lines; normalise before
        # searching for exact section titles.
        flat = re.sub(r"\s+", " ", raw)
        tree = lxml_html.fromstring(raw)
        ids = set(tree.xpath("//@id"))
        broken = [h for h in tree.xpath("//@href")
                  if h.startswith("#") and h[1:] not in ids]
        c.check(f"{label} HTML has no broken internal anchors", not broken,
                f"{len(ids)} ids, {len(broken)} broken")
        c.check(f"{label} HTML has no localhost/127.0.0.1 calls",
                "localhost" not in raw and "127.0.0.1" not in raw)
        c.check(f"{label} HTML contains the new curriculum",
                ("COURSE FRAMEWORK AND LEARNING OUTCOMES" in flat if label == "Student"
                 else "COURSE OVERVIEW, LEVEL AND PLACEMENT" in flat) and
                "SPEAKING ASSESSMENT SYSTEM" in flat,
                f"{len(raw)} characters")
    student_html = Path(str(STUDENT) + ".html").read_text(encoding="utf-8")
    student_hrefs = lxml_html.fromstring(student_html).xpath("//a/@href")
    ted_hrefs = [u for u in student_hrefs if "ted.com/talks/" in u]
    c.check("Student HTML carries seven publisher resource links",
            len(ted_hrefs) == 7 and len(set(ted_hrefs)) == 7,
            f"{len(ted_hrefs)} distinct link targets; printed addresses also "
            "appear as plain text for non-clickable copies")

    # ---- Generated documentation ----
    required_docs = [
        "master-speaking-improvement-audit.md",
        "master-speaking-learning-outcomes.md",
        "master-speaking-assessment-rubric.md",
        "master-speaking-grammar-integration-map.md",
        "master-speaking-listening-inventory.md",
        "master-speaking-pronunciation-fluency-map.md",
        "master-speaking-publication-audit.md",
        "master-teacher-publication-audit.md",
        "quality-audit-20-dimensions.md",
        "master-speaking-epubcheck-results.md",
        "master-speaking-final-implementation-report.md",
        "master-speaking-parallel-assessments.md",
        "master-speaking-listening-audit.md",
        "master-speaking-claims-verification.md",
        "master-speaking-implementation-pacing.md",
        "master-speaking-cultural-suitability-review.md",
        "master-speaking-student-talking-time-audit.md",
        "master-speaking-editorial-qa.md",
        "master-speaking-accessibility-publication-qa.md",
        "master-speaking-final-qa-results.md",
        "master-speaking-automated-test-results.md",
        "master-speaking-ci-failure-diagnosis.md",
        "master-speaking-delivery-model-validation.md",
    ]
    for name in required_docs:
        c.check(f"Documentation exists: {name}", (ROOT / "docs" / name).is_file())
    inventory = (ROOT / "docs" / "master-speaking-listening-inventory.md").read_text(encoding="utf-8")
    c.check("Listening inventory uses required status vocabulary",
            all(s in inventory for s in SE.LISTENING_INVENTORY["status_vocabulary"]))
    c.check("Listening inventory honestly marks external media unverified",
            inventory.count("NOT VERIFIED") >= 7 and
            "reuse/translation permission NOT VERIFIED" in inventory and
            "no Afghanistan availability claim" in inventory,
            "7 optional external pages; rights, captions and playback unverified")
    c.check("Listening inventory documents eight core offline routes",
            all(f"Unit {n} — " in inventory for n in range(1, 9)) and
            "Core offline teacher procedure" in inventory and
            "Complete original offline question sets and answer keys" in inventory and
            "Offline-ready" in inventory,
            "8 original scripts, short-answer keys and a no-internet fallback")
    outcomes = (ROOT / "docs" / "master-speaking-learning-outcomes.md").read_text(encoding="utf-8")
    outcomes_lower = outcomes.casefold()
    c.check("Outcomes doc includes entry, exit, prerequisites and all 8 units",
            all(x in outcomes_lower for x in ("recommended entry level",
                                              "target exit level",
                                              "prerequisite skills",
                                              "placement")) and
            all(f"Unit {n} —" in outcomes for n in range(1, 9)))
    rubric = (ROOT / "docs" / "master-speaking-assessment-rubric.md").read_text(encoding="utf-8")
    c.check("Rubric doc has six criteria with four levels each",
            all(criterion["name"] in rubric for criterion in SE.RUBRIC) and
            rubric.count("| 4 |") >= 6 and rubric.count("| 1 |") >= 6)
    grammar_doc = (ROOT / "docs" / "master-speaking-grammar-integration-map.md").read_text(encoding="utf-8")
    c.check("Grammar map references all 16 lessons and avoids a merger",
            all(f"L{n}:" in grammar_doc for n in range(1, 17)) and
            "not a merger" in grammar_doc)
    quality = (ROOT / "docs" / "quality-audit-20-dimensions.md").read_text(encoding="utf-8")
    c.check("20-lens audit reports no publication blocker",
            "0 publication blocker" in quality and "0 elements without an alt/title" in quality)
    epubcheck_report = ROOT / "docs" / "master-speaking-epubcheck-results.md"
    epubcheck_text = epubcheck_report.read_text(encoding="utf-8") if epubcheck_report.is_file() else ""
    c.check("Official EPUBCheck 5.4.0 passed all four EPUBs",
            "EPUBCheck v5.4.0" in epubcheck_text and
            "**Result:** PASS" in epubcheck_text and
            epubcheck_text.count("No errors or warnings detected") >= 4,
            "see docs/master-speaking-epubcheck-results.md")

    # ---- Write report ----
    passed = sum(1 for r in c.rows if r[1] == "PASS")
    failed = len(c.failures)
    lines = [
        "# Master Speaking — automated validation results",
        "",
        f"**Run:** 14 December 2026 · **Checks:** {len(c.rows)} · "
        f"**Passed:** {passed} · **Failed:** {failed}",
        "",
        "This report is generated by `tools/validate_master_improvements.py`. "
        "It inspects the generated DOCX, PDF, EPUB and HTML editions, not only "
        "source files. A PASS is evidence for the specific structural claim "
        "listed; it is not a claim of pedagogical effectiveness, copyright "
        "clearance, live media availability or print approval.",
        "",
        "| # | Check | Result | Evidence |", "|---:|---|---|---|",
    ]
    for i, (name, state, detail) in enumerate(c.rows, 1):
        lines.append(f"| {i} | {name.replace('|', '/')} | **{state}** | "
                     f"{str(detail).replace('|', '/')} |")
    lines += ["", "## Failed checks", ""]
    lines += [f"- {name}: {detail}" for name, _, detail in c.failures] or ["- None."]
    lines += ["", "## Interpretation", "",
              "Automated checks establish structure, alignment, navigation, "
              "accessibility metadata and honest status labelling. Human "
              "review of language, pronunciation modeling, assessment "
              "reliability, third-party rights, live media and a physical "
              "print proof remains outstanding; see the final implementation "
              "report.", ""]
    REPORT.write_text(
        EP.normalize_text(FQ.redact_retired_wording("\n".join(lines))),
        encoding="utf-8")
    print(f"MASTER_VALIDATION: {passed} passed, {failed} failed, {len(c.rows)} checks")
    for name, _, detail in c.failures:
        print("FAIL:", name, "-", detail)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
