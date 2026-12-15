#!/usr/bin/env python3
"""Validate the corrected 2-month / 8-week / 4-day / 32 x 70-minute model.

This is a mandatory acceptance gate. It checks the source model, the exact
32-session calendar, all 32 complete Teacher's Book plans, summed per-stage
learner-talk minutes, assessment events, the 40-lesson consolidation
traceability map, generated documentation, and both books in DOCX/PDF/EPUB/
HTML. It also rejects retired delivery-model claims in active generated
outputs. A green result is an authored-plan check, not an observed classroom,
editorial, cultural, assessment-validity, rights, accessibility or print
signoff.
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

# Active generated documents are not allowed to quote a retired delivery model
# without an explicit historical-evidence label. The three documents in
# HISTORICAL_EVIDENCE_DOCS are labelled and exempted by the final-QA validator.
HISTORICAL_EVIDENCE_DOCS = {
    "master-speaking-improvement-audit.md",
}
ACTIVE_DOCS = [
    "master-speaking-learning-outcomes.md",
    "master-speaking-assessment-rubric.md",
    "master-speaking-parallel-assessments.md",
    "master-speaking-grammar-integration-map.md",
    "master-speaking-listening-inventory.md",
    "master-speaking-listening-audit.md",
    "master-speaking-implementation-pacing.md",
    "master-speaking-core-lesson-traceability.md",
    "master-speaking-cultural-suitability-review.md",
    "master-speaking-student-talking-time-audit.md",
    "master-speaking-pronunciation-fluency-map.md",
    "master-speaking-editorial-qa.md",
    "master-speaking-accessibility-publication-qa.md",
    "master-speaking-automated-test-results.md",
    "master-speaking-final-implementation-report.md",
    "master-speaking-publication-audit.md",
    "master-teacher-publication-audit.md",
    "master-speaking-automated-validation.md",
    "quality-audit-20-dimensions.md",
    "master-speaking-heading-inventory.md",
    "master-speaking-epubcheck-results.md",
    "master-speaking-final-qa-results.md",
    "master-speaking-delivery-model-validation.md",
    "master-speaking-delivery-model-regression-tests.md",
]

# Specific delivery-model residuals. These are intentionally narrower than the
# editorial banned-phrase list so that unrelated numbers (for example, a
# 48-hour rater-rescore interval) are not treated as retired schedule claims.
OBSOLETE_DELIVERY_CLAIM_PATTERNS = (
    r"\b48\s*(?:taught\s*)?sessions?\b",
    r"\b48\s*(?:complete\s*)?(?:session\s*)?plans?\b",
    r"\b48[- ]session\b",
    r"\b56\s*(?:instructional\s*)?hours?\b",
    r"\b3,360\s*minutes\b",
    r"\b(?:6|six)\s*(?:sessions?|days?)\s+per\s+week\b",
    r"\b(?:6|six)[ -]day\b",
    r"\bsix\s+sessions?\s+per\s+unit\b",
    r"\bsix[- ]session\s+roadmap\b",
    r"\bDay\s*6\b",
    r"\bDays\s*1\s*[–-]\s*5\b",
    r"\bfive\s+core\s+(?:lessons?|sessions?)\b",
    r"\b40\s+core\s+(?:lessons?|sessions?)\b",
    r"\bSession\s*47\b",
    r"\bSession\s*48\b",
    r"\bSessions\s*1\s*[–-]\s*24\b",
    r"\bSessions\s*25\s*[–-]\s*48\b",
    r"\bSessions\s*1\s*[–-]\s*48\b",
)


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
            "# Master Speaking — corrected delivery model validation",
            "",
            f"**Result:** {'PASS' if not self.failures else 'FAIL'} — "
            f"{len(self.rows) - len(self.failures)}/{len(self.rows)} checks passed.",
            "",
            "Automated source, documentation and generated-output checks only. "
            "They verify the authored 32-session plan, not classroom delivery, "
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


def retired_delivery_claims(text):
    """Return retired schedule claims found in one active generated output."""
    return [pattern for pattern in OBSOLETE_DELIVERY_CLAIM_PATTERNS
            if re.search(pattern, text, flags=re.IGNORECASE)]


def evaluate_model(model):
    """Return a list of invariant failures for a module-like delivery model.

    The function is intentionally reusable: the regression suite passes a
    synthetic previous-model object to prove that every required gate fails.
    A valid corrected model returns an empty list.
    """
    failures = []

    def expect(name, condition, detail=""):
        if not condition:
            failures.append(f"{name}: {detail}" if detail else name)

    constants = (
        ("session count", "SESSION_COUNT", 32),
        ("teaching weeks", "WEEKS", 8),
        ("sessions per week", "SESSIONS_PER_WEEK", 4),
        ("teaching months", "MONTHS", 2),
        ("session minutes", "SESSION_MINUTES", 70),
        ("total minutes", "TOTAL_MINUTES", 2240),
        ("core sessions", "CORE_LESSON_COUNT", 24),
        ("Speaking Studios", "STUDIO_COUNT", 8),
        ("units", "UNITS", 8),
        ("sessions per unit", "SESSIONS_PER_UNIT", 4),
        ("minimum student talk minutes", "MIN_STUDENT_TALK_MINUTES", 42),
        ("original core lessons", "ORIGINAL_CORE_LESSON_COUNT", 40),
        ("merged core lessons", "MERGED_CORE_LESSON_COUNT", 16),
    )
    for name, attribute, expected in constants:
        expect(name, getattr(model, attribute, None) == expected,
               f"{attribute}={getattr(model, attribute, None)!r}; expected {expected}")
    expect("total hours text", getattr(model, "TOTAL_HOURS_TEXT", None) ==
            "37 hours and 20 minutes")
    expect("total hours numeric", abs(getattr(model, "TOTAL_HOURS", 0) -
                                     (37 + 20 / 60)) < 1e-9)
    expect("core plus Studios equals sessions",
           getattr(model, "CORE_LESSON_COUNT", 0) +
           getattr(model, "STUDIO_COUNT", 0) ==
           getattr(model, "SESSION_COUNT", 0))
    expect("units times sessions per unit equals sessions",
           getattr(model, "UNITS", 0) * getattr(model, "SESSIONS_PER_UNIT", 0) ==
           getattr(model, "SESSION_COUNT", 0))

    try:
        sequence = list(model.session_sequence())
    except Exception as exc:  # a broken model is a validator failure, not a crash
        return failures + [f"session sequence unreadable: {exc}"]
    expect("calendar has 32 rows", len(sequence) == 32, f"{len(sequence)} rows")
    expect("calendar sessions are 1–32 in order",
           [r.get("session") for r in sequence] == list(range(1, 33)))
    expect("calendar week/day pairs are unique",
           len({(r.get("week"), r.get("day")) for r in sequence}) == 32)
    expect("calendar unit/slot pairs are unique",
           len({(r.get("unit"), r.get("slot")) for r in sequence}) == 32)
    expect("every calendar row is 70 minutes",
           all(r.get("minutes") == 70 for r in sequence))
    expect("every calendar row has at least 42 talk minutes",
           all(r.get("student_talk_minutes", 0) >= 42 for r in sequence))
    expect("calendar total is 2,240 minutes",
           sum(r.get("minutes", 0) for r in sequence) == 2240)
    expect("final cumulative time is 37 h 20 min",
           bool(sequence) and sequence[-1].get("cumulative_time") == "37 h 20 min")
    expect("24 core sessions and 8 Studios",
           sum(r.get("kind") == "Core lesson" for r in sequence) == 24 and
           sum(r.get("kind") == "Speaking Studio" for r in sequence) == 8)
    expect("month 1 and month 2 each have 16 sessions",
           sum(r.get("month") == 1 for r in sequence) == 16 and
           sum(r.get("month") == 2 for r in sequence) == 16)
    expect("month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–16",
           all(r.get("month") == 1 and r.get("week") == r.get("unit") and
               r.get("session") <= 16 for r in sequence if r.get("session", 99) <= 16))
    expect("month 2 = Weeks 5–8 / Units 5–8 / Sessions 17–32",
           all(r.get("month") == 2 and r.get("week") == r.get("unit") and
               r.get("session") >= 17 for r in sequence if r.get("session", 0) >= 17))
    for week in range(1, 9):
        rows = [r for r in sequence if r.get("week") == week]
        expect(f"week {week} has four sessions", len(rows) == 4)
        expect(f"week {week} has Days 1–4 in order",
               [r.get("day") for r in rows] == [1, 2, 3, 4])
        expect(f"week {week} covers one unit", {r.get("unit") for r in rows} == {week})
        expect(f"week {week} has 3 core + 1 Studio",
               sum(r.get("kind") == "Core lesson" for r in rows) == 3 and
               sum(r.get("kind") == "Speaking Studio" for r in rows) == 1 and
               bool(rows) and rows[-1].get("kind") == "Speaking Studio")
    for unit in range(1, 9):
        expect(f"unit {unit} has exactly four sessions",
               len([r for r in sequence if r.get("unit") == unit]) == 4)
    expect("Studio sessions are 4, 8, 12, 16, 20, 24, 28 and 32",
           [r.get("session") for r in sequence
            if r.get("kind") == "Speaking Studio"] ==
           [4, 8, 12, 16, 20, 24, 28, 32])

    try:
        plans = list(model.session_plans())
    except Exception as exc:
        return failures + [f"session plans unreadable: {exc}"]
    expect("exactly 32 complete session plans", len(plans) == 32,
           f"{len(plans)} plans")
    expect("every plan totals 70 minutes across eight required stages",
           all(p.get("total_minutes") == 70 and len(p.get("stages", [])) == 8 and
               [s.get("stage") for s in p.get("stages", [])] ==
               getattr(model, "SESSION_ARCHITECTURE", []) for p in plans))
    expect("every plan has at least 42 summed active-talk minutes",
           all(p.get("verified_student_talk_minutes", 0) >= 42 and
               p.get("talk_percent", 0) >= 60.0 for p in plans))
    expect("active talk is summed from actual stage allocations",
           all(sum(s.get("student_talk_minutes", 0) for s in p.get("stages", [])) ==
               p.get("verified_student_talk_minutes") and
               all(0 <= s.get("student_talk_minutes", -1) <= s.get("minutes", 0)
                   for s in p.get("stages", [])) for p in plans))
    required_plan_fields = (
        "objective", "materials", "preparation", "grouping", "expected_output",
        "difficulty", "correction", "support", "extension",
        "assessment_guidance", "homework", "traceability", "original_lessons",
    )
    expect("every plan has all usable teaching fields",
           all(all(p.get(key) for key in required_plan_fields) and
               all(s.get("teacher_language") and s.get("expected_output") and
                   s.get("talk_evidence") for s in p.get("stages", []))
               for p in plans))
    expect("every calendar row has a matching plan and title",
           len(plans) == len(sequence) and
           all(p.get("session") == r.get("session") and
               p.get("unit") == r.get("unit") and
               p.get("month") == r.get("month") and
               p.get("week") == r.get("week") and
               p.get("day") == r.get("day") and
               f"Session {p.get('session')} — Unit {p.get('unit')}" in
               p.get("title", "") for p, r in zip(plans, sequence)))

    events = list(getattr(model, "ASSESSMENT_EVENTS", []))
    nonzero = [e.get("session") for e in events if e.get("session")]
    expect("assessment events exist", len(events) >= 11)
    expect("all taught assessment events are inside Sessions 1–32",
           bool(nonzero) and all(1 <= s <= 32 for s in nonzero))
    expect("placement is before Session 1 and not a taught session",
           any(e.get("session") == 0 and "Placement" in e.get("event", "")
               for e in events))
    expect("baseline Form A is in Session 1",
           any(e.get("session") == 1 and "Form A" in e.get("event", "")
               for e in events))
    expect("mid-course moderation is in Session 16",
           any(e.get("session") == 16 and "moderation" in e.get("event", "").casefold()
               for e in events))
    expect("final Form B is in Session 31",
           any(e.get("session") == 31 and "Form B" in e.get("event", "")
               for e in events))
    expect("Unit 8 capstone is in Session 32",
           any(e.get("session") == 32 and "capstone" in e.get("event", "").casefold()
               for e in events))
    expect("eight weekly Studio progress checkpoints are present",
           sorted({s for s in nonzero if s in {4, 8, 12, 16, 20, 24, 28, 32}}) ==
           [4, 8, 12, 16, 20, 24, 28, 32])
    expect("Form B has matched administration conditions",
           any("match" in e.get("detail", "").casefold() for e in events
               if "Form B" in e.get("event", "")))

    try:
        traced = list(model.traceability_rows())
    except Exception as exc:
        return failures + [f"traceability map unreadable: {exc}"]
    expect("all 40 original core lessons are traced", len(traced) == 40)
    expect("all 40 original lesson IDs are unique",
           len({r.get("original_id") for r in traced}) == 40)
    expect("every trace row has a destination, disposition and reason",
           all(r.get("new_sessions") and r.get("reason") and
               any(word in r.get("disposition", "").casefold()
                   for word in ("retained", "merged", "adapted", "removed"))
               for r in traced))
    return failures


def main():
    c = Checks()
    failures = evaluate_model(DM)
    c.check("All corrected model invariants pass", not failures,
            f"{len(failures)} invariant failures")
    c.check("Delivery model source validator passes", DM.validate_delivery_model())

    sequence = DM.session_sequence()
    plans = DM.session_plans()
    c.check("Every weekly plan has three core sessions and one Studio",
            all(sum(r["kind"] == "Core lesson" for r in sequence
                    if r["week"] == week) == 3 and
                sum(r["kind"] == "Speaking Studio" for r in sequence
                    if r["week"] == week) == 1 for week in range(1, 9)))
    c.check("Every unit has exactly four sessions",
            all(sum(r["unit"] == unit for r in sequence) == 4
                for unit in range(1, 9)))
    c.check("Every session is 70 minutes with summed talk >=42",
            all(p["total_minutes"] == 70 and
                p["verified_student_talk_minutes"] >= 42 and
                sum(s["student_talk_minutes"] for s in p["stages"]) ==
                p["verified_student_talk_minutes"] for p in plans),
            f"talk range {min(p['verified_student_talk_minutes'] for p in plans)}–"
            f"{max(p['verified_student_talk_minutes'] for p in plans)} min")
    c.check("Assessment calendar is complete and inside the schedule",
            all(e["session"] == 0 or 1 <= e["session"] <= 32
                for e in DM.ASSESSMENT_EVENTS) and
            {e["session"] for e in DM.ASSESSMENT_EVENTS} ==
            {0, 1, 4, 8, 12, 16, 20, 24, 28, 31, 32})
    c.check("Form A and Form B have comparable conditions and task demands",
            all(term in FQ.PARALLEL_FORMS["principle"] for term in (
                "same task type", "preparation", "timing",
                "interaction moves", "cognitive load", "six criteria")) and
            "not claimed to be statistically equivalent" in
            FQ.PARALLEL_FORMS["principle"] and
            all(term in FQ.PARALLEL_FORMS["conditions"] for term in (
                "60-second", "one unscripted examiner follow-up",
                "one clarification question", "same recording/observation conditions")))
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
    traceability = (ROOT / "docs" / "master-speaking-core-lesson-traceability.md").read_text(encoding="utf-8")
    c.check("Pacing guide states the corrected 32 / 70 / 37h20 model",
            all(flat(x) in flat(pacing) for x in (
                "2 months, 8 teaching weeks, 4 days per week, 32 sessions, 70 minutes per session, 2,240 minutes = 37 hours and 20 minutes",
                "32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes",
                "Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–16",
                "Month 2 = Weeks 5–8 / Units 5–8 / Sessions 17–32")))
    c.check("Pacing guide contains all 32 calendar session numbers",
            all(f"| {i} |" in pacing for i in range(1, 33)) and
            "| 33 |" not in pacing)
    c.check("Pacing guide contains all eight required timing categories",
            all(flat(stage) in flat(pacing) for stage in DM.SESSION_ARCHITECTURE))
    c.check("Pacing guide contains the full assessment schedule",
            all(flat(x) in flat(pacing) for x in (
                "Before Session 1", "Baseline Form A", "mid-course moderation",
                "Final Form B", "Unit 8 capstone")))
    c.check("Talk-time audit lists all 32 sessions with stage allocations",
            all(f"| {i} | M" in talk for i in range(1, 33)) and
            "2,240 planned minutes" in talk and
            "Every row is 70 minutes and at least 42 minutes" in talk)
    c.check("Learning outcomes doc has the 32-session calendar and four sessions per unit",
            "Session 32" in outcomes and "Four 70-minute sessions" in outcomes and
            all(flat(stage) in flat(outcomes) for stage in DM.SESSION_ARCHITECTURE))
    c.check("Assessment and grammar docs confirm no extra sessions",
            "No assessment event adds a session or hour" in assessment and
            "adds no session" in grammar)
    c.check("Traceability map accounts for all 40 original core lessons",
            all(f"U{unit}-L{slot}" in traceability
                for unit in range(1, 9) for slot in range(1, 6)) and
            traceability.count("| U") >= 40 and
            "Deliberately removed or relocated lower-priority work" in traceability)

    all_texts = {}
    for label, stem in (("Student", STUDENT), ("Teacher", TEACHER)):
        for suffix in FORMATS:
            path = Path(str(stem) + suffix)
            c.check(f"{label} {suffix[1:].upper()} exists", path.is_file(), path.name)
            if path.is_file():
                all_texts[(label, suffix)] = read_text(path)

    corrected_claims = (
        "32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes",
        "24 core sessions + 8 assessed Speaking Studios",
        "Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–16",
        "Month 2 = Weeks 5–8 / Units 5–8 / Sessions 17–32",
    )
    c.check("Both books contain the corrected model in all four formats",
            all(all(flat(claim) in flat(text) for claim in corrected_claims)
                for text in all_texts.values()))
    c.check("Both books contain the two-month calendar and assessment schedule",
            all(all(flat(marker) in flat(text) for marker in (
                "TWO-MONTH DELIVERY CALENDAR",
                "70-MINUTE SESSION TIMING TEMPLATES",
                "ASSESSMENT AND PROGRESS SCHEDULE")) for text in all_texts.values()))
    c.check("Student Book explains the consolidation",
            all(flat("CURRICULUM CONSOLIDATION AND TRACEABILITY") in flat(text)
                for (label, _), text in all_texts.items() if label == "Student"))
    c.check("Teacher Book contains the full 40-lesson traceability map",
            all(flat("CORE LESSON CONSOLIDATION AND TRACEABILITY") in flat(text) and
                flat("All 40 original core lessons") in flat(text)
                for (label, _), text in all_texts.items() if label == "Teacher"))
    c.check("Teacher Book contains all 32 numbered session plans in all four formats",
            all(all(flat(f"Session {i} — Unit {((i - 1) // 4) + 1}") in flat(text)
                    for i in range(1, 33))
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))
    c.check("Teacher Book verifies all 32 sessions from summed stage timings",
            all(flat("32-SESSION ACTIVE STUDENT TALK VERIFICATION") in flat(text) and
                flat("Explicit stage talk allocations") in flat(text) and
                flat("Talk evidence by stage") in flat(text)
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))
    c.check("Teacher Book has at least 32 explicit talk-minute fields",
            all(flat(text).count("talk min") >= 32 and
                flat(text).count("active student speaking time") >= 32
                for (label, suffix), text in all_texts.items()
                if label == "Teacher"))

    active_outputs = list(all_texts.items())
    for name in ACTIVE_DOCS:
        path = ROOT / "docs" / name
        c.check(f"Active generated doc exists: {name}", path.is_file())
        if path.is_file():
            active_outputs.append((f"docs/{name}", path.read_text(encoding="utf-8")))
    claim_hits = [(label, retired_delivery_claims(text))
                  for label, text in active_outputs]
    c.check("No active generated output contains a retired delivery claim",
            all(not hits for _, hits in claim_hits),
            f"{sum(len(hits) for _, hits in claim_hits)} residuals; "
            f"{len(active_outputs)} outputs scanned")
    c.check("Historical evidence docs are explicitly labelled",
            all("superseded" in (ROOT / "docs" / name).read_text(encoding="utf-8").casefold()
                for name in HISTORICAL_EVIDENCE_DOCS
                if (ROOT / "docs" / name).is_file()))
    return c.write()


if __name__ == "__main__":
    raise SystemExit(main())
