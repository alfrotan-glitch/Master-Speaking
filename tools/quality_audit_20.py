#!/usr/bin/env python3
"""Twenty independent editorial and publication review lenses.

Enforce provable invariants. Report unresolved expert and accessibility work
honestly; never equate green CI with a perfect book.
"""
from __future__ import annotations

import posixpath
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pymupdf
from docx import Document
from docx.oxml.ns import qn
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
import speaking_enrichment as SE  # noqa: E402
import final_curriculum as FQ  # noqa: E402
from final_editorial_pass import normalize_text  # noqa: E402
REPORT = ROOT / "docs" / "quality-audit-20-dimensions.md"
MASTER = ROOT / "Master Speaking.docx"
PROOF = ROOT / "proof" / "Master Speaking (TOEFL House).docx"
PDF = PROOF.with_suffix(".pdf")
EPUB = PROOF.with_suffix(".epub")
STUDENT = ROOT / "dist" / "Grammar for Special Speaking (TOEFL House).docx"
TEACHER = ROOT / "dist" / "Grammar for Special Speaking — Teacher's Book (TOEFL House).docx"


def text_of(doc):
    return "\n".join(p.text for p in doc.paragraphs) + "\n" + "\n".join(
        c.text for t in doc.tables for r in t.rows for c in r.cells)


def internal_epub_links(path):
    errors, checked, external = [], 0, 0
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        docs = {}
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
                        errors.append(f"{name}: missing internal {key}={href}")
                    elif parsed.fragment and dest in ids and unquote(parsed.fragment) not in ids[dest]:
                        errors.append(f"{name}: broken fragment {href}")
                    checked += 1
    return errors, checked, external


def main():
    original = Document(MASTER)
    working = Document(PROOF)
    student = Document(STUDENT)
    teacher = Document(TEACHER)
    source_text, working_text = text_of(original), text_of(working)
    g_text, t_text = text_of(student), text_of(teacher)
    src_count, dst_count = len(source_text.split()), len(working_text.split())
    graphics = list(working.element.body.iter(qn("wp:docPr")))
    missing_alt = [(i+1, node.get("name", "") or node.get("id", ""))
                   for i,node in enumerate(graphics)
                   if not (node.get("descr") or node.get("title"))]
    heads1 = [p.text.strip() for p in working.paragraphs if p.style.name == "Heading 1"]
    heads2 = [p.text.strip() for p in working.paragraphs if p.style.name == "Heading 2"]
    bad_heads = [p.text.strip() for p in working.paragraphs
                 if p.style.name.startswith("Heading") and re.match(
                     r"(?i)^(?:[0-9]+[.)]\s+|_{3,}|[A-D]\.\s+|choose the best answer)", p.text.strip())]
    links_bad, links_tested, external_links = internal_epub_links(EPUB)
    with pymupdf.open(PDF) as pdf:
        pages = pdf.page_count
        a4 = sum(abs(page.rect.width-595.28)<3 and abs(page.rect.height-841.89)<3 for page in pdf)
        bookmarks = [e[1] for e in pdf.get_toc()]
        blank = [i+1 for i,p in enumerate(pdf) if len(p.get_text().strip()) < 20]
    student_ok = all(f"LESSON {i}" in g_text for i in range(1,17))
    teacher_ok = all(f"LESSON {i}" in t_text for i in range(1,17))
    teacher_guides = t_text.count("TEACHER GUIDE")
    failures = []
    word_external_links = [str(r.target_ref) for r in working.part.rels.values()
                           if r.is_external and "ted.com/talks/" in str(r.target_ref)]
    if len(word_external_links) != 7:
        failures.append(f"Expected seven official video hyperlinks in working Word: {len(word_external_links)}")
    forbidden_copy = [
        "Chooses 10 expressions and create a short conversation",
        "related to the week's topic",
        "collocations from Day 2 or Day 3",
        "Before watching, predict the answers.",
        "Should governments pose restrictions on",
    ]
    unresolved_copy = [term for term in forbidden_copy if term in working_text]
    if unresolved_copy:
        failures.append("Uncorrected known learner-copy defects: " + "; ".join(unresolved_copy))
    if re.search(r"(?m)^\\s*ducation, employment", working_text):
        failures.append("Uncorrected missing initial letter in AI listening")
    if "The speaker's research involved 450 couples." in working_text:
        failures.append("Retired video-dependent 450-couples item is still present")
    retired_video_markers = [phrase for phrase in FQ.VALIDATION_BANNED_PHRASES
                             if phrase in working_text]
    retired_video_markers += [pattern for pattern in FQ.STYLE_RESIDUAL_PATTERNS
                              if re.search(pattern, working_text, flags=re.IGNORECASE)]
    if retired_video_markers:
        failures.append("Obsolete research/video wording remains: " +
                        "; ".join(retired_video_markers[:4]))
    # This edition deliberately ADDS a full curriculum framework (outcomes,
    # eight pronunciation workshops, fluency ladder, assessment system and
    # studio upgrades) and applies a small, documented list of exact editorial
    # and cultural-safety edits. Verify preservation of every OTHER original
    # long paragraph instead of using a crude growth ceiling.
    from collections import Counter
    verified_copyedit_markers = [
        "Chooses 10 expressions and create a short conversation",
        "related to the week's topic", "based on the TED-Ed lesson",
        "You will work with an authentic video or speech connected to the topic.",
        "Before watching, predict the answers.", "First Viewing: Listen only.",
        "Second Viewing. Take notes.",
        "According to the video, good listening helps build",
        "after watching this video", "Watch the video again.",
        "collocations from Day 2 or Day 3",
        "ducation, employment, healthcare, communication, entertainment",
        "The speaker's research involved 450 couples.",
        "Choose one and explain their choice.",
        "Should governments pose restrictions on",
        "FORWARD", "TOEFL House-Master speaking course",
        "How Is Each Unit Organized?",
        "CHAPTER 4 — Speaking through Research & Present",
        "Forward",
    ]
    # Compare normalized text so the documented machine-assisted style and
    # whitespace pass is not misreported as undocumented content loss.
    intentional_markers = [
        normalize_text(marker)
        for marker in (list(SE.CULTURAL_PROMPT_EDITS)
                       + list(SE.EDITORIAL_EDITS)
                       + list(FQ.EDITORIAL_EXACT_EDITS)
                       + FQ.VALIDATION_BANNED_PHRASES
                       + verified_copyedit_markers)
        if marker.strip()
    ]
    # The final QA pass retires each complete video-dependent listening block,
    # including its strategy, comprehension items and third-party still, up to
    # the next independent discussion/homework heading. Record all source
    # paragraphs in those blocks as deliberate, documented removals.
    retired_listening_paragraphs=set()
    in_listening_block=False
    for paragraph in original.paragraphs:
        text=paragraph.text.strip()
        if text == "Before Listening" and paragraph.style.name.startswith("Heading"):
            in_listening_block=True
            retired_listening_paragraphs.add(normalize_text(text))
            continue
        if in_listening_block:
            lowered=text.casefold()
            if (paragraph.style.name.startswith("Heading") and text and
                    (lowered.startswith("group discussion")
                     or lowered == "homework"
                     or lowered.startswith("discuss the following questions"))):
                in_listening_block=False
                continue
            retired_listening_paragraphs.add(normalize_text(text))
    original_paras=Counter(normalize_text(p.text.strip())
                           for p in original.paragraphs
                           if len(p.text.strip())>=45)
    working_paras=Counter(normalize_text(p.text.strip())
                          for p in working.paragraphs
                          if len(p.text.strip())>=45)
    intentionally_edited={text for text in original_paras
                          if any(marker and marker in text
                                 for marker in intentional_markers)
                          or text in retired_listening_paragraphs
                          or any(re.search(pattern, text, re.I)
                                 for pattern in FQ.STYLE_RESIDUAL_PATTERNS)}
    unchanged={text:count for text,count in original_paras.items()
               if text not in intentionally_edited}
    retained=sum(min(count,working_paras[text]) for text,count in unchanged.items())
    retention=retained/max(1,sum(unchanged.values()))
    if retention < .98:
        failures.append(f"Undocumented source paragraphs changed or omitted: "
                        f"retention of untouched originals={retention:.1%}")
    # Every exact cultural prompt must actually be gone from the student proof.
    remaining_cultural=[old for old in SE.CULTURAL_PROMPT_EDITS
                        if old in working_text]
    if remaining_cultural:
        failures.append("Unrevised disclosure-demanding prompts: "
                        + "; ".join(remaining_cultural[:4]))
    # Loose sanity bounds plus explicit new-content checks below.
    if not src_count*1.3 < dst_count < src_count*2.5:
        failures.append(f"Authored student text outside documented expansion "
                        f"range: source={src_count}, published={dst_count}")
    for marker in ("COURSE FRAMEWORK AND LEARNING OUTCOMES",
                   "SPEAKING ASSESSMENT SYSTEM", "STUDENT PROGRESS RECORD",
                   "FINAL SPEAKING ASSESSMENT", "LISTENING RESOURCE STATUS",
                   "PARALLEL BASELINE AND FINAL FORMS", "IMPLEMENTATION AND PACING",
                   "RESEARCH AND CLAIMS NOTES", "EDITORIAL AND CULTURAL USE NOTES",
                   "LISTENING: ORIGINAL CLASSROOM PASSAGE"):
        if marker not in working_text:
            failures.append(f"Working Student Book lost new course section: {marker}")
    for n in range(1, 9):
        for marker in (f"UNIT {n} LEARNING FRAMEWORK",
                       f"PRONUNCIATION WORKSHOP {n}",
                       f"FLUENCY DEVELOPMENT {n}"):
            if marker not in working_text:
                failures.append(f"Working Student Book lost {marker}")
    for criterion in SE.RUBRIC:
        if criterion["name"] not in working_text:
            failures.append(f"Working Student Book lost rubric criterion {criterion['name']}")
    if working_text.count("ASSESSED SPEAKING PERFORMANCE") < 8:
        failures.append("Fewer than eight assessed speaking performances")
    if working_text.count("Unscripted twist card") < 8:
        failures.append("Fewer than eight spontaneous studio twist cards")
    studio_count=sum(p.text.strip().startswith("SPEAKING STUDIO |") for p in working.paragraphs)
    if studio_count!=8:
        failures.append(f"Expected 8 embedded speaking studios; found {studio_count}")
    chapter_start=[i for i,p in enumerate(working.paragraphs)
                   if re.match(r"(?i)^chapter\s+1\s*:\s*speaking\s+through\s+reading$",
                               " ".join(p.text.split()))]
    studio_start=[i for i,p in enumerate(working.paragraphs)
                  if p.text.strip().startswith("SPEAKING STUDIO |")]
    if len(chapter_start)==8 and len(studio_start)==8:
        for k in range(8):
            if not chapter_start[k] < studio_start[k] or (
                    k<7 and not studio_start[k]<chapter_start[k+1]):
                failures.append(f"Studio {k+1} was not integrated into its own unit")
    else:
        failures.append(f"Incorrect chapter/studio count: {len(chapter_start)}/{len(studio_start)}")
    if any(re.search(r"(?i)\bPage\s*\d+\b",p.text)
           for p in working.paragraphs[2:10]):
        failures.append("Contents still shows outdated hard-coded source page numbers")
    if len(heads1)<10 or len(heads1)>25 or bad_heads:
        failures.append(f"Working Word headings: H1={len(heads1)}, misplaced prompts={bad_heads[:6]}")
    if pages!=a4 or blank:
        failures.append(f"PDF proof A4 pages={a4}/{pages}, blank pages={blank}")
    # Twelve original content topics plus at least five new course/assessment
    # sections; the final QA layer adds four more topical navigation entries.
    if len(bookmarks)<17:
        failures.append(f"PDF navigation has {len(bookmarks)} bookmarks, fewer than 17")
    if links_bad:
        failures.extend(links_bad[:30])
    if not (student_ok and teacher_ok and teacher_guides>=16):
        failures.append("Student/Teacher grammar lessons or guide markers are missing")
    if working.core_properties.author != "TOEFL HOUSE":
        failures.append("Master working copy lacks expected publisher metadata")
    rows=[
        ("Source integrity & metadata","PASS" if retention>=.98 else "BLOCKER",f"Original/expanded proof tokens {src_count}/{dst_count}; {len(intentionally_edited)} documented edited source paragraphs (including {len(retired_listening_paragraphs)} retired video-dependent listening blocks); retained untouched originals {retention:.1%}; publisher {working.core_properties.author}"),
        ("Audience and measurable learning objectives","REVIEW","Expert inspection and course-level learning-outcome review required"),
        ("Course architecture and unit consistency","REVIEW",f"{len(heads1)} top-level topic headings and {len(heads2)} section headings"),
        ("Skill progression and cognitive load","REVIEW","Review learning sequence and activity demand with real learners"),
        ("Grammatical accuracy and naturalness","REVIEW","Qualified full-text line-by-line language edit required"),
        ("Vocabulary, collocations and recycling","REVIEW","Check topic relevance, lexical recurrence and examples"),
        ("Speaking time and genuine interaction","REVIEW","Run an observed classroom trial measuring learner talk"),
        ("Listening/audio/media reliability","REVIEW","Verify source URLs, licenses, transcripts and accessibility"),
        ("Reading-to-speaking transfer","REVIEW","Audit reading activities for purposeful oral outputs"),
        ("Pronunciation and intelligibility","REVIEW","Expert phonetics and audio modeling review required"),
        ("Practice-item clarity and answer alternatives","REVIEW","Check every prompt, distractor and response alternative"),
        ("Assessment, rubrics, scorer reliability","REVIEW","Pilot repeatability, scoring anchors, trained raters"),
        ("Teacher guide and key completeness","PASS" if student_ok and teacher_ok and teacher_guides>=16 else "BLOCKER",f"Grammar 16 student lessons={student_ok}; teacher lessons={teacher_ok}; guide tags={teacher_guides}; quality still requires review"),
        ("Cultural inclusion and safe participation","REVIEW","Offer non-disclosure options and culturally fair topics"),
        ("Editable Word semantic headings","PASS" if len(heads1)>=10 and not bad_heads else "BLOCKER",f"Topic headings={len(heads1)}, accidental question headings={len(bad_heads)}"),
        ("Typography, layout and print proof","REVIEW",f"{a4}/{pages} A4 pages; full visual and physical proof remain unverified"),
        ("Images, alt text and accessible contrast","BLOCKER" if missing_alt else "REVIEW",f"{len(graphics)} graphic objects; {len(missing_alt)} lack alt/title; image-by-image descriptions and color contrast inspection required"),
        ("EPUB internal navigation and links","PASS" if not links_bad and len(bookmarks)>=17 else "BLOCKER",f"{len(bookmarks)} curated PDF bookmarks (12 original topics + course/assessment/final-QA sections); {links_tested} checked internal links; {len(links_bad)} broken"),
        ("Cross-format text and image fidelity","REVIEW",f"Original/proof tokens {src_count}/{dst_count}; compare images and tables in rendered copies"),
        ("Intellectual property, sources and approval","REVIEW","Rights for media, bibliography, ISBN, and independent publication signoff required"),
    ]
    verified=sum(x[1]=="PASS" for x in rows)
    blockers=sum(x[1]=="BLOCKER" for x in rows)
    review=sum(x[1]=="REVIEW" for x in rows)
    body=["# TOEFL HOUSE — 20-dimension evidence-led quality assessment",
          "",
          f"**Current results:** {verified} machine-verified, {blockers} publication blocker(s), {review} expert-review categories.",
          "",
          "A PASS establishes only the specific automated invariant; it is not a score of 100%. A REVIEW is not a failure, but the book cannot be certified flawless without evidence.",
          "",
          "| # | Lens | State | Observed evidence / outstanding test |",
          "|---:|---|---|---|"]
    for i,(title,state,evidence) in enumerate(rows,1):
        body.append(f"| {i} | {title} | **{state}** | {evidence.replace('|','/')} |")
    body += ["","## Graphics needing meaningful alt text / decorative treatment",
             f"{len(missing_alt)} elements without an alt/title description. No invented visual descriptions have been added.",
             "",
             "| Number | Name / ID |","|---:|---|"]
    for i,name in missing_alt:
        body.append(f"| {i} | {name.replace('|','/')} |")
    body += ["","## Blocking automated defects",""]
    body += ["- "+x for x in failures] if failures else ["- None found among enforced structural checks."]
    body += ["",
             "## Honest release constraints",
             "Human teaching trials, exhaustive language editing, visual pagination proof, image rights and accessibility, EPUBCheck, media verification, and print proof are not certified by this run.",
             ""]
    REPORT.write_text(normalize_text(FQ.redact_retired_wording("\n".join(body))),encoding="utf-8")
    print(f"20-LENS AUDIT: PASS={verified}, BLOCKERS={blockers}, REVIEW={review}, MACHINE_FAILURES={len(failures)}")
    print(f"EPUB checked {links_tested} internal resources and found {len(links_bad)} broken; {external_links} external URL(s).")
    for problem in failures: print("FAIL:",problem)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
