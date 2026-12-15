#!/usr/bin/env python3
"""Final cross-format QA gates for the Master Speaking completion layer.

This validator checks source data, both books in DOCX/PDF/EPUB/HTML, generated
documentation, editorial residuals, parallel assessment alignment, listening
keys, cultural review, grammar integration and planned student talking time.
It writes a machine-readable Markdown result and never treats a green build as
a human editorial, accessibility or validation signoff.
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

import pymupdf
from docx import Document
from lxml import etree, html as lxml_html

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
sys.path.insert(0, str(ROOT / "tools"))

import curriculum_framework as CF  # noqa: E402
import speaking_enrichment as SE  # noqa: E402
import render_curriculum as RC  # noqa: E402
import final_curriculum as FQ  # noqa: E402
import delivery_model as DM  # noqa: E402
import final_editorial_pass as EP  # noqa: E402
from offline_listening import OFFLINE  # noqa: E402
from pdf_text_checks import contains_all_headings  # noqa: E402

STUDENT = ROOT / "proof" / "Master Speaking (TOEFL House)"
TEACHER = ROOT / "proof" / "Master Speaking — Teacher's Book (TOEFL House)"
REPORT = ROOT / "docs" / "master-speaking-final-qa-results.md"

CURRENT_DOCS = [
    "master-speaking-learning-outcomes.md",
    "master-speaking-assessment-rubric.md",
    "master-speaking-parallel-assessments.md",
    "master-speaking-grammar-integration-map.md",
    "master-speaking-listening-inventory.md",
    "master-speaking-listening-audit.md",
    "master-speaking-claims-verification.md",
    "master-speaking-implementation-pacing.md",
    "master-speaking-core-lesson-traceability.md",
    "master-speaking-cultural-suitability-review.md",
    "master-speaking-student-talking-time-audit.md",
    "master-speaking-pronunciation-fluency-map.md",
    "master-speaking-editorial-qa.md",
    "master-speaking-accessibility-publication-qa.md",
    "master-speaking-automated-test-results.md",
    "master-speaking-ci-failure-diagnosis.md",
    "master-speaking-final-implementation-report.md",
    "master-speaking-publication-audit.md",
    "master-teacher-publication-audit.md",
    "master-speaking-improvement-audit.md",
    "master-speaking-automated-validation.md",
    "quality-audit-20-dimensions.md",
    "master-speaking-heading-inventory.md",
    "master-speaking-epubcheck-results.md",
    "master-speaking-delivery-model-validation.md",
    "master-speaking-delivery-model-regression-tests.md",
]

# These documents quote retired strings deliberately as clearly labelled
# historical audit evidence; they are not active delivery guidance.
AUDIT_QUOTE_DOCS = {
    "master-speaking-claims-verification.md",
    "master-speaking-ci-failure-diagnosis.md",
    "master-speaking-improvement-audit.md",
}

STUDENT_SECTIONS = (
    "TWO-MONTH DELIVERY CALENDAR",
    "70-MINUTE SESSION TIMING TEMPLATES",
    "ASSESSMENT AND PROGRESS SCHEDULE",
    "PARALLEL BASELINE AND FINAL FORMS", "IMPLEMENTATION AND PACING",
    "RESEARCH AND CLAIMS NOTES", "EDITORIAL AND CULTURAL USE NOTES",
    "CURRICULUM CONSOLIDATION AND TRACEABILITY",
    "LISTENING: ORIGINAL CLASSROOM PASSAGE",
)
TEACHER_SECTIONS = (
    "CORE LESSON CONSOLIDATION AND TRACEABILITY",
    "TWO-MONTH DELIVERY CALENDAR",
    "70-MINUTE SESSION TIMING TEMPLATES",
    "ASSESSMENT AND PROGRESS SCHEDULE",
    "32-SESSION ACTIVE STUDENT TALK VERIFICATION",
    "IMPLEMENTATION, PLACEMENT AND PACING",
    "PARALLEL ASSESSMENT FORMS AND MODERATION",
    "SOURCE AND CLAIMS VERIFICATION", "STUDENT TALKING TIME AUDIT",
    "COMPLETE STUDENT-ACTIVITY GUIDANCE INDEX",
    "LISTENING AUDIT AND ANSWER-GUIDANCE POLICY",
    "CULTURAL SUITABILITY REVIEW",
)


class Checks:
    def __init__(self):
        self.rows = []

    def check(self, name, ok, detail=""):
        self.rows.append((name, bool(ok), str(detail)))
        return bool(ok)

    @property
    def failed(self):
        return [row for row in self.rows if not row[1]]

    def write(self):
        lines = [
            "# Master Speaking — final QA validation results", "",
            f"**Result:** {'PASS' if not self.failed else 'FAIL'} — "
            f"{len(self.rows) - len(self.failed)}/{len(self.rows)} checks passed.", "",
            "Automated structural and cross-format checks only. They do not "
            "constitute a senior human line edit, local cultural signoff, "
            "assessment validation, rights clearance, device accessibility "
            "test or print proof.", "",
            "| # | Check | Result | Evidence |", "|---:|---|---|---|",
        ]
        for i, (name, ok, detail) in enumerate(self.rows, 1):
            lines.append(f"| {i} | {name} | {'PASS' if ok else 'FAIL'} | "
                         f"{detail.replace('|', '/')} |")
        lines.append("")
        REPORT.write_text(
            EP.normalize_text(FQ.redact_retired_wording("\n".join(lines))),
            encoding="utf-8")
        print(f"FINAL_QA_VALIDATION: {len(self.rows) - len(self.failed)} passed, "
              f"{len(self.failed)} failed, {len(self.rows)} checks")
        for name, _, detail in self.failed:
            print("FAIL:", name, "-", detail)
        return 0 if not self.failed else 1


def flat(text):
    return re.sub(r"\s+", " ", text).casefold()


def residual_markers(text):
    lowered = flat(text)
    phrases = [p for p in FQ.VALIDATION_BANNED_PHRASES
               if flat(p) in lowered]
    patterns = [p for p in FQ.STYLE_RESIDUAL_PATTERNS
                if re.search(p, text, flags=re.IGNORECASE)]
    return phrases + patterns


def pdf_text(path):
    with pymupdf.open(path) as pdf:
        return "\n".join(page.get_text() for page in pdf)


def epub_text(path):
    chunks = []
    with zipfile.ZipFile(path) as z:
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        for name in z.namelist():
            if name.endswith(".xhtml"):
                root = etree.fromstring(z.read(name), parser)
                chunks.extend(root.itertext())
    return "\n".join(chunks)


def html_text(path):
    tree = lxml_html.fromstring(path.read_text(encoding="utf-8"))
    return "\n".join(tree.itertext())


def docx_text(path):
    return EP.document_text(Document(path))


def main():
    c = Checks()
    c.check("Final curriculum data validates",
            FQ.validate_final_curriculum() and CF.validate_framework()
            and SE.validate_enrichment() and RC.validate_render_data(),
            f"8 units, 5 lessons + 1 Studio, 16 grammar links, "
            f"{len(FQ.CLAIMS)} claims")

    student_docx = Document(str(STUDENT) + ".docx")
    teacher_docx = Document(str(TEACHER) + ".docx")
    s_text, t_text = EP.document_text(student_docx), EP.document_text(teacher_docx)
    s_pdf, t_pdf = pdf_text(STUDENT.with_suffix(".pdf")), pdf_text(TEACHER.with_suffix(".pdf"))
    s_epub = epub_text(Path(str(STUDENT) + ".epub"))
    t_epub = epub_text(Path(str(TEACHER) + ".epub"))
    s_html = html_text(Path(str(STUDENT) + ".html"))
    t_html = html_text(Path(str(TEACHER) + ".html"))

    formats = {
        "Student DOCX": s_text, "Teacher DOCX": t_text,
        "Student PDF": s_pdf, "Teacher PDF": t_pdf,
        "Student EPUB": s_epub, "Teacher EPUB": t_epub,
        "Student HTML": s_html, "Teacher HTML": t_html,
    }
    for label, text in formats.items():
        residuals = residual_markers(text)
        c.check(f"{label} has no obsolete wording or mixed-style residuals",
                not residuals, ", ".join(residuals[:4]) or "0 residuals")

    for label, text in formats.items():
        residuals = EP.residual_editorial_markers(
            student_docx if label.startswith("Student") else teacher_docx) \
            if label.endswith("DOCX") else residual_markers(text)
        if label.endswith("DOCX"):
            c.check(f"{label} passes editorial residual validator", not residuals,
                    ", ".join(residuals[:4]) or "0 residuals")

    for section in STUDENT_SECTIONS:
        c.check(f"Student Book section present in DOCX/PDF/EPUB/HTML: {section}",
                all(flat(section) in flat(text) for text in
                    (s_text, s_pdf, s_epub, s_html)),
                "all four formats")
    for section in TEACHER_SECTIONS:
        c.check(f"Teacher Book section present in DOCX/PDF/EPUB/HTML: {section}",
                all(flat(section) in flat(text) for text in
                    (t_text, t_pdf, t_epub, t_html)),
                "all four formats")

    c.check("Renderer-independent Teacher PDF heading check",
            contains_all_headings(t_pdf, (
                "COURSE OVERVIEW, LEVEL AND PLACEMENT",
                "LESSON ARCHITECTURE AND TIMING",
                "SPEAKING ASSESSMENT SYSTEM",
                "LESSON PLANS AND TEACHING PROCEDURE",
                "GRAMMAR INTEGRATION MAP")) == [],
            "CI run 49210309171 regression case")

    for unit, passage in OFFLINE.items():
        in_student = all(flat(q) in flat(s_text) for q, _ in passage["checks"])
        in_teacher = (flat(passage["title"]) in flat(t_text)
                      and all(flat(q) in flat(t_text) and flat(a) in flat(t_text)
                              for q, a in passage["checks"]))
        c.check(f"Unit {unit} offline questions and complete key aligned",
                in_student and in_teacher,
                f"{len(passage['checks'])} questions; Student questions + Teacher key")

    for form in FQ.PARALLEL_FORMS["forms"]:
        c.check(f"{form['form']} prompt and follow-up in both books",
                all(flat(form["prompt"]) in flat(text) and
                    flat(form["examiner_followup"]) in flat(text)
                    for text in (s_text, t_text)),
                "different prompts, same required moves")
    c.check("Parallel forms have matched conditions and required moves",
            FQ.PARALLEL_FORMS["forms"][0]["required_moves"] ==
            FQ.PARALLEL_FORMS["forms"][1]["required_moves"] and
            "60-second" in FQ.PARALLEL_FORMS["conditions"] and
            "six criteria" in FQ.PARALLEL_FORMS["conditions"],
            FQ.PARALLEL_FORMS["conditions"][:100] + " ...")

    for source in FQ.RESEARCH_SOURCES:
        c.check(f"Source {source['id']} DOI and qualified limit in both books",
                all(source["doi"] in text and flat(source["limits"]) in flat(text)
                    for text in (s_text, t_text)),
                source["doi"])
    c.check("No official CEFR certification or /24-to-CEFR claim",
            all(flat("not an official CEFR") in flat(text) for text in (s_text, t_text))
            and not re.search(r"/24\s*(?:equals|is)\s*(?:an?\s*)?CEFR",
                              s_text + t_text, re.I),
            "CEFR is a transparent reference framework only")

    c.check("Exactly one confirmed delivery model",
            len(FQ.IMPLEMENTATION["scenarios"]) == 1 and DM.validate_delivery_model())
    scenario = FQ.IMPLEMENTATION["scenarios"][0]
    pacing_doc = (ROOT / "docs" / "master-speaking-implementation-pacing.md").read_text(encoding="utf-8")
    c.check(f"Confirmed delivery model {scenario['name']} in both books and guide",
            all(flat(scenario["name"]) in flat(text) for text in
                (s_text, t_text, pacing_doc)),
            scenario["duration"])
    c.check("Exact 32 x 70-minute / 37-hour-20-minute calculation in both books and guide",
            all(flat("32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes") in flat(text)
                for text in (s_text, t_text, pacing_doc)),
            "2,240 minutes / 37 hours and 20 minutes")
    c.check("24 core sessions + 8 integrated Studios stated consistently",
            all(flat("24 core sessions + 8 assessed Speaking Studios") in flat(text)
                for text in (s_text, t_text, pacing_doc)),
            "32 taught sessions")
    c.check("Source model has 32 sessions, 70 minutes and 37 hours 20 minutes",
            DM.SESSION_COUNT == 32 and DM.SESSION_MINUTES == 70 and
            DM.TOTAL_MINUTES == 2240 and DM.TOTAL_HOURS_TEXT == "37 hours and 20 minutes")
    c.check("All 32 numbered session plans appear in the Teacher Book",
            all(flat(f"Session {i} — Unit {((i - 1) // 4) + 1}") in flat(t_text)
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

    grammar_doc = (ROOT / "docs" / "master-speaking-grammar-integration-map.md").read_text(encoding="utf-8")
    grammar_rows = FQ.grammar_map_rows()
    c.check("All 16 Grammar lessons precisely mapped and non-blocking",
            [r["lesson"] for r in grammar_rows] == list(range(1, 17))
            and all("non-blocking" in r["status"] for r in grammar_rows)
            and all(f"L{r['lesson']}:" in grammar_doc for r in grammar_rows)
            and "No grammar lesson is a prerequisite" in grammar_doc,
            "16 rows; separate complementary resource")

    for unit, theme, *_ in FQ.CULTURAL_UNIT_REVIEW:
        c.check(f"Cultural review covers Unit {unit} — {theme}",
                f"Unit {unit} — {theme}" in t_text and
                f"Unit {unit} — {theme}" in
                (ROOT / "docs" / "master-speaking-cultural-suitability-review.md").read_text(encoding="utf-8"),
                "fictional/third-person alternative and human-review flag")
    c.check("No invented Afghan cultural claim",
            not re.search(r"Afghan(?:istan)?\s+(?:culture|cultural norms?)\s+(?:is|are|teaches|requires|believes)",
                          s_text + t_text, re.I),
            "local human review flagged")

    c.check("All four session types meet >=60% planned student talking time",
            len(FQ.stt_rows()) == 4 and
            all(r["percent"] >= 60 for r in FQ.stt_rows()),
            ", ".join(f"{r['session']}: {r['percent']}%" for r in FQ.stt_rows()))
    c.check("All 32 individual session plans meet >=60% planned student talking time",
            len(DM.session_plans()) == 32 and
            all(p["talk_percent"] >= 60.0 and
                p["verified_student_talk_minutes"] >= 42 for p in DM.session_plans()),
            f"range {min(p['verified_student_talk_minutes'] for p in DM.session_plans())}–"
            f"{max(p['verified_student_talk_minutes'] for p in DM.session_plans())} min")
    for marker in ("Learning objective", "Time allocation", "Required materials",
                   "Preparation", "Pair/group organization",
                   "Suggested teacher language", "Expected measurable output",
                   "Common learner difficulties", "Correction strategies",
                   "Differentiation — support", "Differentiation — extension",
                   "Assessment guidance", "Homework instructions"):
        count = t_text.count(marker)
        c.check(f"Teacher Book has 32 session plans with '{marker}'",
                count >= 32, f"{count} occurrences")

    c.check("Both books retain six criteria and /24 rubric",
            all(all(criterion["name"] in text for criterion in SE.RUBRIC)
                and "/24" in text for text in (s_text, t_text)),
            ", ".join(c["name"] for c in SE.RUBRIC))

    # Current documentation must agree; audit-only quotes are explicitly allowed.
    doc_failures = []
    for name in CURRENT_DOCS:
        path = ROOT / "docs" / name
        if not path.is_file():
            doc_failures.append(f"missing {name}")
            continue
        text = path.read_text(encoding="utf-8")
        if name not in AUDIT_QUOTE_DOCS:
            found = residual_markers(text)
            if found:
                doc_failures.append(f"{name}: {', '.join(found[:2])}")
    c.check("Current reports have no obsolete wording or style residuals",
            not doc_failures, "; ".join(doc_failures[:4]) or
            f"{len(CURRENT_DOCS)} reports checked; audit quotes excluded by design")

    for label, epub_path in (("Student", Path(str(STUDENT) + ".epub")),
                             ("Teacher", Path(str(TEACHER) + ".epub"))):
        with zipfile.ZipFile(epub_path) as z:
            opf_name = next(n for n in z.namelist() if n.endswith(".opf"))
            opf = z.read(opf_name).decode("utf-8")
            xhtml = [z.read(n).decode("utf-8") for n in z.namelist()
                     if n.endswith(".xhtml")]
        c.check(f"{label} EPUB declares English language metadata",
                "<dc:language>en</dc:language>" in opf and
                all('xml:lang="en"' in doc and 'lang="en"' in doc
                    for doc in xhtml),
                "OPF dc:language plus XHTML lang/xml:lang")

    c.check("Both HTML editions declare lang=en",
            'lang="en"' in Path(str(STUDENT) + ".html").read_text(encoding="utf-8")
            and 'lang="en"' in Path(str(TEACHER) + ".html").read_text(encoding="utf-8"),
            "screen-reader-friendly base metadata")

    return c.write()


if __name__ == "__main__":
    raise SystemExit(main())
