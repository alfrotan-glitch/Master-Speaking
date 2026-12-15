#!/usr/bin/env python3
"""Generate the final editorial QA report from actual rebuilt book text."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
sys.path.insert(0, str(ROOT / "tools"))

from docx import Document  # noqa: E402
import final_curriculum as FQ  # noqa: E402
import final_editorial_pass as EP  # noqa: E402
from validate_final_qa import (  # noqa: E402
    STUDENT, TEACHER, epub_text, html_text, pdf_text, residual_markers,
)

REPORT = ROOT / "docs" / "master-speaking-editorial-qa.md"
QA = ROOT / ".qa" / "final"

# Proper nouns, ELT terms, abbreviations and invented names are not evidence of
# misspelling. The spellchecker is advisory only and never gates the build.
WHITELIST = set("""
toefl house master speaking cefr elf elt ted ed b1 b2 c1 ai api docx pdf epub
html css url doi pubmed eric pnas jpsp nber killingsworth kahneman mellers
diener lucas scollon mauss tamir anderson savino aknin barrington leigh dunn
helliwell burns biswas kemeza nyende ashton james norton boven gilovich
emmanuel acho nfl combine sara nasserzadeh ian goldin patricia ryan stuart
russell farid mina omid zahra laila haroon afghanis afghanistan kabul
paraphrase paraphrasing intelligibility signposting signposts thought groups
weak forms linking chunked unchunked role play role-play followup follow-ups
impromptu retell retelling self-check self-correction peer-facilitator
prosocial experiential hedonic treadmill systemic risk reappraisal
pronunciation clinic mini-debate phrase bank wordlist keyword keywords
learner learners teacher teachers studio studios unit units lesson lessons
rubric criterion criteria descriptor descriptors moderation moderation
baseline capstone formative translanguaging lingua franca affordance
""" .split())


def load_json(name):
    path = QA / name
    if not path.is_file():
        raise SystemExit(f"Missing editorial audit data: {path}. Rebuild both books first.")
    return json.loads(path.read_text(encoding="utf-8"))


def tokens(text):
    return [t for t in re.findall(r"[A-Za-z][A-Za-z'-]{2,}", text.casefold())
            if t not in WHITELIST and not t.startswith("-")]


def spellcheck_advisory(text):
    try:
        from spellchecker import SpellChecker
    except ImportError:
        return {"available": False, "unknown_types": None, "top": []}
    checker = SpellChecker()
    counts = Counter(tokens(text))
    unknown = {word for word in counts if word in checker.unknown([word])}
    unknown = {w for w in unknown if w not in WHITELIST}
    return {
        "available": True,
        "unknown_types": len(unknown),
        "top": [f"{w} ({counts[w]})" for w, _ in
                sorted(((w, counts[w]) for w in unknown),
                       key=lambda x: (-x[1], x[0]))[:20]],
    }


def main():
    student_audit = load_json("editorial_student.json")
    teacher_audit = load_json("editorial_teacher.json")
    student_doc = Document(str(STUDENT) + ".docx")
    teacher_doc = Document(str(TEACHER) + ".docx")
    s_text, t_text = EP.document_text(student_doc), EP.document_text(teacher_doc)
    s_blocks = sum(1 for line in s_text.splitlines() if line.strip())
    t_blocks = sum(1 for line in t_text.splitlines() if line.strip())

    formats = {
        "Student DOCX": s_text, "Teacher DOCX": t_text,
        "Student PDF": pdf_text(STUDENT.with_suffix(".pdf")),
        "Teacher PDF": pdf_text(TEACHER.with_suffix(".pdf")),
        "Student EPUB": epub_text(Path(str(STUDENT) + ".epub")),
        "Teacher EPUB": epub_text(Path(str(TEACHER) + ".epub")),
        "Student HTML": html_text(Path(str(STUDENT) + ".html")),
        "Teacher HTML": html_text(Path(str(TEACHER) + ".html")),
    }
    residuals = {name: residual_markers(text) for name, text in formats.items()}
    spell = spellcheck_advisory(s_text + "\n" + t_text)
    sp = student_audit["editorial_pass"]
    tp = teacher_audit["editorial_pass"]

    lines = [
        "# Master Speaking — final editorial QA report", "",
        f"**Audit date:** {FQ.AUDIT_DATE}. Generated from the rebuilt Student "
        "and Teacher DOCX plus all eight rendered formats.", "",
        "## Status and limits", "",
        "This was a systematic, reproducible, machine-assisted editorial pass "
        "over the generated books. **No senior human editor reviewed or signed "
        "off this edition.** Automated normalization cannot guarantee natural "
        "collocation, level appropriateness, phonetics nuance, assessment "
        "validity or local cultural suitability. Those remain explicit human "
        "review requirements.", "",
        FQ.EDITORIAL_STYLE, "",
        "## Sections and material reviewed", "",
        f"- Student Book: {s_blocks:,} nonempty text blocks, including all "
        "front matter, eight original thematic units, all chapter readings, "
        "vocabulary work, eight replaced listening sections, phrase banks, "
        "guided discussions, pronunciation clinics, research/presentation "
        "tasks, eight Speaking Studios, assessment material, progress record, "
        "research notes and final QA appendices.",
        f"- Teacher's Book: {t_blocks:,} nonempty text blocks, including all "
        "course sections, 40 lesson plans plus 8 assessed Studio plans, eight "
        "unit guides, eight original offline listening scripts and keys, "
        "answer guidance, assessment/moderation procedures, cultural review "
        "and activity guidance index.",
        "- All generated DOCX, PDF, EPUB and HTML editions were scanned for "
        "residual obsolete wording and mixed spelling.", "",
        "## Automated pass results", "",
        "| Measure | Student | Teacher |", "|---|---:|---:|",
        f"| Paragraph elements scanned | {sp['paragraphs_scanned']:,} | {tp['paragraphs_scanned']:,} |",
        f"| Exact content/cultural corrections | {sp['exact_replacements']} | {tp['exact_replacements']} |",
        f"| Style normalizations | {sp['style_replacements']} | {tp['style_replacements']} |",
        f"| Whitespace nodes normalized | {sp['whitespace_nodes_normalized']} | {tp['whitespace_nodes_normalized']} |",
        f"| Residual banned markers | {len(residuals['Student DOCX'])} | {len(residuals['Teacher DOCX'])} |",
        f"| Editorial validator | {student_audit['editorial_residuals']['residual_markers']} residuals | "
        f"{teacher_audit['editorial_residuals']['residual_markers']} residuals |", "",
        "Cross-format residual scan:", "",
        "| Format | Residual markers |", "|---|---:|",
    ]
    for name, found in residuals.items():
        lines.append(f"| {name} | {len(found)} |")
    lines += ["", "## Most frequent exact corrections", "",
              "| Correction key (abbreviated) | Applications |", "|---|---:|"]
    combined = Counter({FQ.redact_retired_wording(k): v
                        for k, v in sp["exact_counts"].items()})
    combined += Counter({FQ.redact_retired_wording(k): v
                         for k, v in tp["exact_counts"].items()})
    for key, count in combined.most_common(18):
        key = FQ.redact_retired_wording(key)
        short = key if len(key) <= 95 else key[:92] + "..."
        lines.append(f"| `{short.replace('|', '/')}` | {count} |")
    lines += ["", "## Important substantive corrections", ""]
    for claim in FQ.CLAIMS:
        if claim["status"] != "Qualified" or claim["id"] in ("C11", "C12"):
            lines.append(f"- **{claim['id']} — {claim['location']}:** {claim['action']} "
                         f"({claim['status']}).")
    lines += ["", "## Unit-by-unit cultural and disclosure edits", "",
              "| Unit | Theme | Revision | Neutral alternative |", "|---:|---|---|---|"]
    for unit, theme, _risk, action, alternative, _flag in FQ.CULTURAL_UNIT_REVIEW:
        lines.append(f"| {unit} | {theme} | {action} | {alternative} |")
    lines += ["", "## Advisory spellcheck", ""]
    if spell["available"]:
        lines += [f"`pyspellchecker` reported {spell['unknown_types']} unknown "
                  "word types after a course-specific whitelist. This is an "
                  "advisory list of proper nouns, ELT terms, invented names and "
                  "possible typos; it is not a proof of correctness and did not "
                  "gate the build.", "",
                  "Most frequent unknown types: " +
                  (", ".join(spell["top"]) or "none") + ".", ""]
    else:
        lines += ["`pyspellchecker` was unavailable in this environment; the "
                  "explicit style/banned-marker checks still ran.", ""]
    lines += [
        "## Remaining uncertainties and human-review requirements", "",
        "- A senior ELT line editor must read every unit for naturalness, "
        "collocation, level, ambiguity and authentic spoken English.",
        "- A phonetics/intelligibility specialist must review the eight "
        "pronunciation workshops and model sentences.",
        "- A local Afghan educational/cultural reviewer must confirm grouping, "
        "sensitive-topic framing and institutional suitability. This edition "
        "makes no invented claim about Afghan culture.",
        "- An assessment specialist must review the parallel forms, descriptors, "
        "moderation and borderline procedure; no reliability coefficient or "
        "official CEFR equivalence is claimed.",
        "- A rights reviewer must verify optional external media, images, fonts "
        "and brand use. No third-party transcript is reproduced.",
        "- Accessibility and print reviewers must test real EPUB devices, "
        "screen readers, captions and a complete print proof.", "",
        "## Automated checks referenced", "",
        "- `tools/test_pdf_heading_normalisation.py` — LibreOffice wrapped-heading regression.",
        "- `tools/validate_final_qa.py` — source, book, documentation and cross-format gates.",
        "- `tools/validate_master_improvements.py` — publication/curriculum alignment.",
        "- `tools/quality_audit_20.py` — 20-lens structural and source-retention audit.",
        "- `tools/run_epubcheck.py` — official W3C EPUBCheck 5.4.0 for four editions.",
        "- `tools/render_visual_qa.py` — rendered page, accessibility and visual-preview checks.", "",
        "These checks support a reproducible proof, not a publication-readiness "
        "or human-editorial approval claim.", "",
    ]
    REPORT.write_text(
        EP.normalize_text(FQ.redact_retired_wording("\n".join(lines))),
        encoding="utf-8")
    print("EDITORIAL_QA_REPORT:", REPORT.relative_to(ROOT),
          "student_blocks", s_blocks, "teacher_blocks", t_blocks,
          "cross_format_residuals", sum(len(v) for v in residuals.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
