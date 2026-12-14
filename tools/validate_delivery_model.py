#!/usr/bin/env python3
"""Validate the confirmed 2-month / 48 x 70-minute / 56-hour delivery model.

This gate checks the source model, the exact 48-session calendar, all 48
complete Teacher's Book plans, explicit per-stage learner-talk minutes, the
generated documentation, and both books in DOCX/PDF/EPUB/HTML. A green result
is an authored-plan check, not an observed classroom, editorial, cultural,
assessment-validity, rights, accessibility or print signoff.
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

import delivery_model as DM  # noqa: E402
import final_curriculum as FQ  # noqa: E402
import final_editorial_pass as EP  # noqa: E402

STUDENT = ROOT / "proof" / "Master Speaking (TOEFL House)"
TEACHER = ROOT / "proof" / "Master Speaking — Teacher's Book (TOEFL House)"
REPORT = ROOT / "docs" / "master-speaking-delivery-model-validation.md"

FORMATS = (".docx", ".pdf", ".epub", ".html")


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

    def write(self):
        lines = [
            "# Master Speaking — confirmed delivery model validation",
            "",
            f"**Result:** {'PASS' if not self.failures else 'FAIL'} — "
            f"{len(self.rows) - len(self.failures)}/{len(self.rows)} checks passed.",
            "",
            "Automated source, documentation and generated-output checks only. "
            "They verify the authored 48-session plan, not classroom delivery, "
            "learning gains, human editorial signoff, assessment reliability, "
            "cultural clearance, media rights, device accessibility or a print proof.",
            "",
            "| # | Check | Result | Evidence |",
            "|---:|---|---|---|",
        ]
        for i, (name, ok, detail) in enumerate(self.rows, 1):
            lines.append(f"| {i} | {name} | {ok} | {detail.replace('|', '/')} |")
        lines.append("")
        REPORT.write_text(
            EP.normalize_text(FQ.redact_retired_wording("\n".join(lines))),
            encoding="utf-8")
        print(f"DELIVERY_MODEL_VALIDATION: {len(self.rows) - len(self.failures)} "
              f"passed, {len(self.failures)} failed, {len(self.rows)} checks")
        for name, _, detail in self.failures:
            print("FAIL:", name, "-", detail)
        return 0 if not self.failures else 1


def flat(text):
    return re.sub(r"\s+", " ", text).casefold()


def docx_text(path):
    return EP.document_text(Document(path))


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


def read_text(path):
    suffix = path.suffix.lower()
    if suffix == ".docx":
        return docx_text(path)
    if suffix == ".pdf":
        return pdf_text(path)
    if suffix == ".epub":
        return epub_text(path)
    if suffix == ".html":
        return html_text(path)
    return path.read_text(encoding="utf-8")


def retired_markers(text):
    lowered = flat(text)
    markers = [phrase for phrase in FQ.VALIDATION_BANNED_PHRASES
               if flat(phrase) in lowered]
    markers += [pattern for pattern in FQ.STYLE_RESIDUAL_PATTERNS
               if re.search(pattern, text, flags=re.IGNORECASE)]
    return markers


def main():
    c = Checks()
    c.check("Delivery model source validator passes", DM.validate_delivery_model())
    c.check("Exactly 48 sessions", DM.SESSION_COUNT == 48)
    c.check("Exactly 6 sessions per week and 8 weeks / 2 months",
            DM.SESSIONS_PER_WEEK == 6 and DM.WEEKS == 8 and DM.MONTHS == 2)
    c.check("Exactly 70 minutes per session", DM.SESSION_MINUTES == 70)
    c.check("Exactly 3,360 minutes and 56.0 instructional hours",
            DM.TOTAL_MINUTES == 3360 and DM.TOTAL_HOURS == 56.0)
    c.check("40 core lessons + 8 integrated Studios = 48 sessions",
            DM.CORE_LESSON_COUNT == 40 and DM.STUDIO_COUNT == 8 and
            DM.CORE_LESSON_COUNT + DM.STUDIO_COUNT == DM.SESSION_COUNT)
    c.check("Minimum active learner talk is 42 minutes (60%)",
            DM.MIN_STUDENT_TALK_MINUTES == 42 and
            DM.MIN_STUDENT_TALK_MINUTES / DM.SESSION_MINUTES == 0.6)

    sequence = DM.session_sequence()
    c.check("Calendar has unique sessions 1–48 in order",
            [r["session"] for r in sequence] == list(range(1, 49)) and
            len({(r["week"], r["day"]) for r in sequence}) == 48)
    c.check("Calendar has 24 sessions in each month and 6 in each week",
            sum(r["month"] == 1 for r in sequence) == 24 and
            sum(r["month"] == 2 for r in sequence) == 24 and
            all(sum(r["week"] == week for r in sequence) == 6
                for week in range(1, 9)))
    c.check("Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–24",
            all(r["month"] == 1 and r["week"] == r["unit"] and r["session"] <= 24
                for r in sequence if r["session"] <= 24))
    c.check("Month 2 = Weeks 5–8 / Units 5–8 / Sessions 25–48",
            all(r["month"] == 2 and r["week"] == r["unit"] and r["session"] >= 25
                for r in sequence if r["session"] >= 25))
    c.check("Days 1–5 are core lessons and Day 6 is an assessed Studio",
            all((r["day"] <= 5 and r["kind"] == "Core lesson") or
                (r["day"] == 6 and r["kind"] == "Speaking Studio")
                for r in sequence))
    c.check("Every calendar row is 70 minutes with >=42 talk minutes",
            all(r["minutes"] == 70 and r["student_talk_minutes"] >= 42
                for r in sequence))
    c.check("Final cumulative total is 56 instructional hours",
            sequence[-1]["cumulative_hours"] == 56.0 and
            round(sum(r["minutes"] for r in sequence) / 60, 6) == 56.0)
    c.check("Calendar has no duplicate or missing unit/slot pairs",
            len({(r["unit"], r["slot"]) for r in sequence}) == 48)

    plans = DM.session_plans()
    c.check("48 complete unit-specific session plans", len(plans) == 48)
    c.check("Every plan totals 70 minutes across 8 required stages",
            all(p["total_minutes"] == 70 and len(p["stages"]) == 8 and
                [s["stage"] for s in p["stages"]] == DM.SESSION_ARCHITECTURE
                for p in plans))
    c.check("Every plan has >=42 active learner-talk minutes",
            all(p["verified_student_talk_minutes"] >= 42 and
                p["talk_percent"] >= 60.0 for p in plans),
            f"range {min(p['verified_student_talk_minutes'] for p in plans)}–"
            f"{max(p['verified_student_talk_minutes'] for p in plans)} min")
    c.check("Learner talk is summed from explicit per-stage timings",
            all(sum(s["student_talk_minutes"] for s in p["stages"]) ==
                p["verified_student_talk_minutes"] and
                all(0 <= s["student_talk_minutes"] <= s["minutes"]
                    for s in p["stages"])
                for p in plans))
    c.check("Every plan has usable objective, materials, procedure and output",
            all(all(p[key] for key in (
                "objective", "materials", "preparation", "grouping",
                "expected_output", "difficulty", "correction", "support",
                "extension", "assessment_guidance", "homework")) and
                all(s["teacher_language"] and s["expected_output"] and
                    s["talk_evidence"] for s in p["stages"])
                for p in plans))
    c.check("All 48 calendar rows have a matching plan and title",
            all(p["session"] == r["session"] and p["unit"] == r["unit"] and
                p["month"] == r["month"] and p["week"] == r["week"] and
                p["day"] == r["day"] and
                f"Session {p['session']} — Unit {p['unit']}" in p["title"]
                for p, r in zip(plans, sequence)))
    c.check("Placement, Form A, moderation, Form B and capstone fit the schedule",
            any(e["session"] == 0 and "Placement" in e["event"]
                for e in DM.ASSESSMENT_EVENTS) and
            any(e["session"] == 1 and "Form A" in e["event"]
                for e in DM.ASSESSMENT_EVENTS) and
            any(e["session"] == 24 and "moderation" in e["event"]
                for e in DM.ASSESSMENT_EVENTS) and
            any(e["session"] == 47 and "Form B" in e["event"]
                for e in DM.ASSESSMENT_EVENTS) and
            any(e["session"] == 48 and "capstone" in e["event"]
                for e in DM.ASSESSMENT_EVENTS))
    c.check("Unit Studios are Sessions 6, 12, 18, 24, 30, 36, 42 and 48",
            [r["session"] for r in sequence if r["kind"] == "Speaking Studio"] ==
            [6, 12, 18, 24, 30, 36, 42, 48])
    c.check("Grammar remains separate and adds no sessions",
            all("separate complementary course" in text and
                "add no sessions" in text
                for text in (DM.DELIVERY_MODEL["grammar"],
                             FQ.IMPLEMENTATION["grammar"])))

    pacing = (ROOT / "docs" / "master-speaking-implementation-pacing.md").read_text(encoding="utf-8")
    talk = (ROOT / "docs" / "master-speaking-student-talking-time-audit.md").read_text(encoding="utf-8")
    outcomes = (ROOT / "docs" / "master-speaking-learning-outcomes.md").read_text(encoding="utf-8")
    assessment = (ROOT / "docs" / "master-speaking-assessment-rubric.md").read_text(encoding="utf-8")
    grammar = (ROOT / "docs" / "master-speaking-grammar-integration-map.md").read_text(encoding="utf-8")
    c.check("Pacing guide states the confirmed 48 / 70 / 56-hour model",
            all(flat(x) in flat(pacing) for x in (
                "2 months, 6 days per week, 48 sessions, 70 minutes per session, 56 instructional hours",
                "48 sessions x 70 minutes = 3,360 minutes = 56 instructional hours",
                "Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–24",
                "Month 2 = Weeks 5–8 / Units 5–8 / Sessions 25–48")))
    c.check("Pacing guide contains all 48 calendar session numbers",
            all(f"| {i} |" in pacing for i in range(1, 49)))
    c.check("Pacing guide contains the eight required timing categories",
            all(flat(stage) in flat(pacing) for stage in DM.SESSION_ARCHITECTURE))
    c.check("Pacing guide contains the full assessment schedule",
            all(flat(x) in flat(pacing) for x in (
                "Before Session 1", "Baseline Form A", "mid-course moderation",
                "Final Form B", "Unit 8 capstone")))
    c.check("Talk-time audit lists all 48 sessions with explicit stage allocations",
            all(f"| {i} | M" in talk for i in range(1, 49)) and
            "3,360 planned minutes" in talk and
            "Every row is 70 minutes and at least 42 minutes" in talk)
    c.check("Learning outcomes doc has the 48-session calendar and six sessions per unit",
            "Session 48" in outcomes and "Six 70-minute sessions" in outcomes and
            all(flat(stage) in flat(outcomes) for stage in DM.SESSION_ARCHITECTURE))
    c.check("Assessment and grammar docs confirm no extra sessions",
            "No assessment event adds a session or hour" in assessment and
            "adds no session" in grammar)

    all_texts = {}
    for label, stem in (("Student", STUDENT), ("Teacher", TEACHER)):
        for suffix in FORMATS:
            path = Path(str(stem) + suffix)
            c.check(f"{label} {suffix[1:].upper()} exists", path.is_file(),
                    path.name)
            if path.is_file():
                all_texts[(label, suffix)] = read_text(path)

    c.check("Both books contain the confirmed model in all four formats",
            all(flat("Confirmed TOEFL House delivery model") in flat(text) and
                flat("48 sessions x 70 minutes = 3,360 minutes = 56 instructional hours") in flat(text) and
                flat("40 core lessons + 8 assessed Speaking Studios") in flat(text)
                for text in all_texts.values()))
    c.check("Both books contain the two-month calendar in all four formats",
            all(flat("TWO-MONTH DELIVERY CALENDAR") in flat(text) and
                flat("Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–24") in flat(text) and
                flat("Month 2 = Weeks 5–8 / Units 5–8 / Sessions 25–48") in flat(text)
                for text in all_texts.values()))
    c.check("Both books contain the 70-minute timing templates and assessment schedule",
            all(flat("70-MINUTE SESSION TIMING TEMPLATES") in flat(text) and
                flat("ASSESSMENT AND PROGRESS SCHEDULE") in flat(text)
                for text in all_texts.values()))
    c.check("Teacher Book contains all 48 numbered session plans in all four formats",
            all(all(flat(f"Session {i} — Unit {((i - 1) // 6) + 1}") in flat(text)
                    for i in range(1, 49))
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))
    c.check("Teacher Book verifies all 48 sessions from actual stage timings",
            all(flat("48-SESSION ACTIVE STUDENT TALK VERIFICATION") in flat(text) and
                flat("Explicit stage talk allocations") in flat(text) and
                flat("Talk evidence by stage") in flat(text)
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))
    c.check("Teacher Book has >=48 explicit talk-minute and active-talk fields",
            all(all(flat(text).count(marker) >= 48 for marker in (
                "talk min", "active student speaking time", "time allocation"))
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))
    c.check("No retired delivery wording appears in any generated book format",
            all(not retired_markers(text) for text in all_texts.values()),
            f"{sum(len(retired_markers(text)) for text in all_texts.values())} residuals")

    return c.write()


if __name__ == "__main__":
    raise SystemExit(main())
