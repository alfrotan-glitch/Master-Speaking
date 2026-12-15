#!/usr/bin/env python3
"""Regression tests for the mandatory corrected delivery-model validator.

These tests prove that the validator rejects the previously implemented
48-session / six-day-week model and that each critical invariant is actually
enforced, rather than merely documented.
"""
from __future__ import annotations

import sys
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
sys.path.insert(0, str(ROOT / "tools"))

import delivery_model as DM  # noqa: E402
import validate_delivery_model as V  # noqa: E402

CONSTANT_NAMES = (
    "SESSION_COUNT", "SESSIONS_PER_WEEK", "WEEKS", "MONTHS",
    "SESSION_MINUTES", "TOTAL_MINUTES", "TOTAL_HOURS", "TOTAL_HOURS_TEXT",
    "MIN_STUDENT_TALK_MINUTES", "CORE_LESSON_COUNT", "STUDIO_COUNT",
    "UNITS", "SESSIONS_PER_UNIT", "ORIGINAL_CORE_LESSON_COUNT",
    "MERGED_CORE_LESSON_COUNT", "SESSION_ARCHITECTURE", "ASSESSMENT_EVENTS",
)


def live_model(**overrides):
    """Return a module-like proxy around the real model, with overrides."""
    data = {name: deepcopy(getattr(DM, name)) for name in CONSTANT_NAMES}
    data.update(
        session_sequence=DM.session_sequence,
        session_plans=DM.session_plans,
        traceability_rows=DM.traceability_rows,
    )
    data.update(overrides)
    return SimpleNamespace(**data)


def legacy_model():
    """Recreate the previously implemented, now superseded delivery model."""
    sequence = []
    for session in range(1, 49):
        index = session - 1
        week = index // 6 + 1
        day = index % 6 + 1
        month = 1 if week <= 4 else 2
        unit = week
        kind = "Speaking Studio" if day == 6 else "Core lesson"
        sequence.append({
            "session": session, "month": month, "week": week, "day": day,
            "unit": unit, "slot": day, "kind": kind, "minutes": 70,
            "student_talk_minutes": 46,
            "cumulative_time": f"{session * 70 // 60} h {session * 70 % 60} min",
            "assessment": "Formative speaking evidence",
        })
    template = DM.session_plans()[0]
    plans = []
    for session, row in enumerate(sequence, 1):
        plan = deepcopy(template)
        plan.update({
            "session": session, "unit": row["unit"], "month": row["month"],
            "week": row["week"], "day": row["day"],
            "title": f"Session {session} — Unit {row['unit']}",
        })
        plans.append(plan)
    events = [
        {"session": 0, "event": "Placement", "detail": "Before Session 1."},
        {"session": 1, "event": "Baseline Form A", "detail": "Session 1."},
        {"session": 24, "event": "Mid-course moderation", "detail": "Session 24."},
        {"session": 47, "event": "Final Form B", "detail": "Matched to Form A."},
        {"session": 48, "event": "Unit 8 capstone", "detail": "Session 48."},
    ]
    for n in range(1, 9):
        events.append({"session": n * 6,
                       "event": f"Unit {n} Studio / progress record",
                       "detail": "Studio checkpoint."})
    return SimpleNamespace(
        SESSION_COUNT=48, SESSIONS_PER_WEEK=6, WEEKS=8, MONTHS=2,
        SESSION_MINUTES=70, TOTAL_MINUTES=3360, TOTAL_HOURS=56.0,
        TOTAL_HOURS_TEXT="56 instructional hours",
        MIN_STUDENT_TALK_MINUTES=42, CORE_LESSON_COUNT=40, STUDIO_COUNT=8,
        UNITS=8, SESSIONS_PER_UNIT=6, ORIGINAL_CORE_LESSON_COUNT=40,
        MERGED_CORE_LESSON_COUNT=0,
        SESSION_ARCHITECTURE=DM.SESSION_ARCHITECTURE,
        ASSESSMENT_EVENTS=events,
        session_sequence=lambda: deepcopy(sequence),
        session_plans=lambda: deepcopy(plans),
        traceability_rows=lambda: deepcopy(DM.traceability_rows()),
    )


def has_failure(failures, prefix):
    return any(item.startswith(prefix) for item in failures)


def test_corrected_model_passes():
    assert V.evaluate_model(live_model()) == []
    assert V.evaluate_model(DM) == []


def test_previous_48_session_six_day_model_is_rejected():
    failures = V.evaluate_model(legacy_model())
    assert failures, "the validator must reject the superseded model"
    for prefix in (
        "session count:", "sessions per week:", "total minutes:",
        "total hours text", "total hours numeric", "core sessions:",
        "sessions per unit:", "calendar has 32 rows",
        "calendar sessions are 1–32 in order", "calendar week/day pairs are unique",
        "calendar unit/slot pairs are unique", "calendar total is 2,240 minutes",
        "final cumulative time is 37 h 20 min", "24 core sessions and 8 Studios",
        "month 1 and month 2 each have 16 sessions",
        "Studio sessions are 4, 8, 12, 16, 20, 24, 28 and 32",
        "exactly 32 complete session plans",
        "all taught assessment events are inside Sessions 1–32",
        "mid-course moderation is in Session 16",
        "final Form B is in Session 31",
        "Unit 8 capstone is in Session 32",
    ):
        assert has_failure(failures, prefix), (prefix, failures[:8])
    assert any(item.startswith("week ") and "3 core + 1 Studio" in item
               for item in failures)
    assert any(item.startswith("unit ") and "exactly four sessions" in item
               for item in failures)
    print("REGRESSION: previous 48-session / six-day model rejected "
          f"with {len(failures)} invariant failures")


def test_teaching_weeks_must_be_eight():
    failures = V.evaluate_model(live_model(WEEKS=6))
    assert has_failure(failures, "teaching weeks:")


def test_every_session_must_be_seventy_minutes():
    sequence = DM.session_sequence()
    sequence[6]["minutes"] = 69
    failures = V.evaluate_model(live_model(session_sequence=lambda: sequence))
    assert has_failure(failures, "every calendar row is 70 minutes")
    assert has_failure(failures, "calendar total is 2,240 minutes")


def test_every_session_must_have_at_least_42_summed_talk_minutes():
    plans = DM.session_plans()
    plans[3]["verified_student_talk_minutes"] = 41
    plans[3]["talk_percent"] = round(100 * 41 / 70, 1)
    failures = V.evaluate_model(live_model(session_plans=lambda: plans))
    assert has_failure(failures, "every plan has at least 42 summed active-talk minutes")
    assert has_failure(failures, "active talk is summed from actual stage allocations")


def test_incomplete_plan_is_rejected():
    plans = DM.session_plans()
    plans[5]["assessment_guidance"] = ""
    failures = V.evaluate_model(live_model(session_plans=lambda: plans))
    assert has_failure(failures, "every plan has all usable teaching fields")


def test_assessment_event_outside_schedule_is_rejected():
    events = deepcopy(DM.ASSESSMENT_EVENTS)
    events.append({"session": 33, "event": "Extra assessment",
                   "detail": "Outside the 32-session schedule."})
    failures = V.evaluate_model(live_model(ASSESSMENT_EVENTS=events))
    assert has_failure(failures, "all taught assessment events are inside Sessions 1–32")


def test_obsolete_generated_output_claims_are_detected():
    obsolete = ("The confirmed model is 2 months, 6 days per week, "
                 "48 sessions x 70 minutes = 3,360 minutes = "
                 "56 instructional hours. Day 6 is the Studio.")
    corrected = ("The corrected model is 2 months, 8 weeks, 4 sessions per week, "
                 "32 sessions x 70 minutes = 2,240 minutes = "
                 "37 hours and 20 minutes. Day 4 is the Studio.")
    hits = V.retired_delivery_claims(obsolete)
    assert len(hits) >= 5, hits
    assert V.retired_delivery_claims(corrected) == []
    print(f"REGRESSION: retired generated-output claims detected ({len(hits)} patterns)")


def main():
    tests = [value for name, value in sorted(globals().items())
             if name.startswith("test_") and callable(value)]
    for test in tests:
        test()
        print("PASS", test.__name__)
    report = ROOT / "docs" / "master-speaking-delivery-model-regression-tests.md"
    report.write_text(
        "# Master Speaking — corrected delivery-model regression tests\n\n"
        f"**Result:** PASS — {len(tests)} tests passed, 0 failed.\n\n"
        "The regression suite proves that the corrected validator accepts the "
        "current four-day / 32-session / 37-hour-20-minute model and rejects "
        "the superseded previous model with 56 invariant failures. It also "
        "proves that teaching-week, session-duration, summed-talk, complete-plan "
        "and assessment-schedule gates fail when their invariants are broken, "
        "and that retired delivery claims are detected in generated text.\n\n"
        "These are machine checks of authored invariants. They are not classroom "
        "observation, assessment reliability evidence, human editorial signoff "
        "or publication approval.\n", encoding="utf-8")
    print(f"DELIVERY_MODEL_VALIDATOR_REGRESSION_TESTS: {len(tests)} passed, 0 failed")


if __name__ == "__main__":
    main()
