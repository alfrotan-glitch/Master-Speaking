#!/usr/bin/env python3
"""Confirmed TOEFL House Special Speaking delivery model and 48-session sequence.

This module is the single source of truth for the two-month course calendar.
It contains no document-layout code. `curriculum_framework.py` uses the exact
70-minute stage timings to build the six session blueprints; `render_curriculum.py`
and `export_curriculum_docs.py` render the same data into both books and the
generated documentation.

The confirmed institutional model is not an assumption:
2 months / 6 sessions per week / 48 sessions / 70 minutes each / 56 hours.
"""
from __future__ import annotations

from copy import deepcopy

SESSION_COUNT = 48
SESSIONS_PER_WEEK = 6
WEEKS = 8
MONTHS = 2
SESSION_MINUTES = 70
TOTAL_MINUTES = SESSION_COUNT * SESSION_MINUTES       # 3,360
TOTAL_HOURS = TOTAL_MINUTES / 60                      # 56.0
MIN_STUDENT_TALK_MINUTES = 42                         # 60% of 70
CORE_LESSON_COUNT = 40
STUDIO_COUNT = 8
UNITS = 8
SESSIONS_PER_UNIT = 6

DELIVERY_MODEL = {
    "duration": "2 months",
    "schedule": "6 sessions per week",
    "sessions": SESSION_COUNT,
    "minutes_per_session": SESSION_MINUTES,
    "total_minutes": TOTAL_MINUTES,
    "total_hours": TOTAL_HOURS,
    "structure": "40 core lessons + 8 Speaking Studios",
    "confirmed": "The course leader confirmed this delivery model on 14 December 2026. "
                 "It replaces all earlier alternative pacing assumptions.",
    "calendar": "Two instructional months of four six-day weeks each: Month 1 = "
                "Weeks 1–4 / Units 1–4 / Sessions 1–24; Month 2 = Weeks 5–8 / "
                "Units 5–8 / Sessions 25–48. One thematic unit is delivered per "
                "week: five 70-minute core lessons on Days 1–5 and one 70-minute "
                "assessed Speaking Studio on Day 6.",
    "calculation": "48 sessions x 70 minutes = 3,360 minutes = 56 instructional hours.",
    "placement": "Placement is a 20–25 minute diagnostic before Session 1 or a short "
                 "individual interview. It is not one of the 48 taught sessions and is "
                 "not included in the 56 instructional hours.",
    "grammar": "Grammar for Special Speaking remains a separate complementary course. "
               "Its 16 lessons are optional non-blocking references; they add no "
               "sessions, replace no speaking lesson and are not prerequisites.",
    "verification": "Every stage below has an explicit learner-talk allocation. "
                    "The conservative total is the sum of those stage allocations, "
                    "not a metadata label or an estimate.",
}

SESSION_ARCHITECTURE = [
    "Warm-up and retrieval",
    "Listening or model input",
    "Vocabulary and useful expressions",
    "Guided speaking practice",
    "Pair/group interaction",
    "Main speaking performance",
    "Feedback and correction",
    "Exit task and homework",
]

# Each tuple is (stage, planned minutes, conservative active learner-talk minutes).
# Talk minutes are deliberately lower than stage minutes for teacher modeling,
# listening, feedback and written exit tasks. Summed talk is verified against 42.
SESSION_TIMINGS = {
    "Chapter 1": [
        ("Warm-up and retrieval", 6, 5),
        ("Listening or model input", 8, 2),
        ("Vocabulary and useful expressions", 7, 4),
        ("Guided speaking practice", 10, 8),
        ("Pair/group interaction", 12, 11),
        ("Main speaking performance", 12, 11),
        ("Feedback and correction", 10, 4),
        ("Exit task and homework", 5, 1),
    ],
    "Chapter 2": [
        ("Warm-up and retrieval", 5, 4),
        ("Listening or model input", 10, 2),
        ("Vocabulary and useful expressions", 7, 4),
        ("Guided speaking practice", 9, 7),
        ("Pair/group interaction", 12, 11),
        ("Main speaking performance", 12, 11),
        ("Feedback and correction", 10, 4),
        ("Exit task and homework", 5, 1),
    ],
    "Chapter 3": [
        ("Warm-up and retrieval", 5, 4),
        ("Listening or model input", 7, 2),
        ("Vocabulary and useful expressions", 8, 5),
        ("Guided speaking practice", 9, 7),
        ("Pair/group interaction", 13, 12),
        ("Main speaking performance", 12, 11),
        ("Feedback and correction", 11, 4),
        ("Exit task and homework", 5, 1),
    ],
    "Chapter 4": [
        ("Warm-up and retrieval", 5, 4),
        ("Listening or model input", 7, 2),
        ("Vocabulary and useful expressions", 7, 4),
        ("Guided speaking practice", 10, 8),
        ("Pair/group interaction", 12, 11),
        ("Main speaking performance", 13, 12),
        ("Feedback and correction", 11, 4),
        ("Exit task and homework", 5, 1),
    ],
    "Speaking Studio": [
        ("Warm-up and retrieval", 5, 4),
        ("Listening or model input", 6, 2),
        ("Vocabulary and useful expressions", 6, 3),
        ("Guided speaking practice", 9, 7),
        ("Pair/group interaction", 12, 11),
        ("Main speaking performance", 15, 14),
        ("Feedback and correction", 12, 5),
        ("Exit task and homework", 5, 1),
    ],
    "Studio performance": [
        ("Warm-up and retrieval", 4, 3),
        ("Listening or model input", 5, 1),
        ("Vocabulary and useful expressions", 5, 3),
        ("Guided speaking practice", 8, 6),
        ("Pair/group interaction", 10, 9),
        ("Main speaking performance", 20, 18),
        ("Feedback and correction", 13, 5),
        ("Exit task and homework", 5, 1),
    ],
}

# The older ten-stage authored text is preserved by combining its stage
# instructions/outputs under the eight required timing categories.
STAGE_SOURCE_MAP = {
    "Warm-up and retrieval": ["Speaking Warm-up"],
    "Listening or model input": ["Listening and Language Modeling"],
    "Vocabulary and useful expressions": ["Vocabulary and Useful Expressions"],
    "Guided speaking practice": ["Pronunciation Workshop", "Controlled Speaking Practice"],
    "Pair/group interaction": ["Pair and Group Communication"],
    "Main speaking performance": ["Fluency Development", "Speaking Challenge"],
    "Feedback and correction": ["Presentation and Feedback"],
    "Exit task and homework": ["Reflection and Homework"],
}

STAGE_TALK_EVIDENCE = {
    "Warm-up and retrieval": "Short paired spoken turns and retrieval answers",
    "Listening or model input": "Oral prediction, paraphrase and noticed detail",
    "Vocabulary and useful expressions": "Phrases spoken in meaningful sentences",
    "Guided speaking practice": "Controlled rehearsal, pronunciation and improved repeats",
    "Pair/group interaction": "Follow-up questions, clarification and negotiation",
    "Main speaking performance": "Timed individual/pair performance and spontaneous response",
    "Feedback and correction": "Peer comments, self-correction and spoken repeat",
    "Exit task and homework": "Oral exit statement and assigned spoken transfer",
}

BLUEPRINT_BY_SLOT = {
    1: "Chapter 1",
    2: "Chapter 2",
    3: "Chapter 3",
    4: "Chapter 4",
    5: "Speaking Studio",
    6: "Studio performance",
}

SLOT_LABEL = {
    1: "Core lesson 1 — Reading to Speaking",
    2: "Core lesson 2 — Listening to Speaking",
    3: "Core lesson 3 — Discussion to Interaction",
    4: "Core lesson 4 — Research and Presentation",
    5: "Core lesson 5 — Studio preparation and transfer",
    6: "Speaking Studio — assessed performance",
}

ASSESSMENT_EVENTS = [
    {"session": 0, "event": "Placement", "detail": "Before Session 1; diagnostic interview, not a taught session or counted hour."},
    {"session": 1, "event": "Baseline Form A", "detail": "Integrated into the Session 1 main speaking performance under matched Form A conditions."},
    {"session": 6, "event": "Unit 1 Studio / progress record", "detail": "Six-criterion evidence, one strength and one next action."},
    {"session": 12, "event": "Unit 2 Studio / progress record", "detail": "Criterion-level evidence and moderation sample if a second teacher is available."},
    {"session": 18, "event": "Unit 3 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 24, "event": "Unit 4 Studio / mid-course moderation", "detail": "Mid-course record, second-rater moderation where possible, no new session added."},
    {"session": 30, "event": "Unit 5 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 36, "event": "Unit 6 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 42, "event": "Unit 7 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 47, "event": "Final Form B", "detail": "Integrated into Session 47 before the Session 48 capstone; matched to Form A."},
    {"session": 48, "event": "Unit 8 capstone / final performance", "detail": "Richer 90-second capstone and full progress-record completion; raw total is not compared directly with Form A."},
]


def session_sequence():
    """Return the exact 48-session, two-month calendar as a list of dicts."""
    rows = []
    for session in range(1, SESSION_COUNT + 1):
        index = session - 1
        week = index // SESSIONS_PER_WEEK + 1
        day = index % SESSIONS_PER_WEEK + 1
        month = 1 if week <= 4 else 2
        unit = week
        slot = day
        code = BLUEPRINT_BY_SLOT[slot]
        timings = SESSION_TIMINGS[code]
        rows.append({
            "session": session,
            "month": month,
            "week": week,
            "day": day,
            "unit": unit,
            "slot": slot,
            "kind": "Speaking Studio" if slot == 6 else "Core lesson",
            "blueprint_code": code,
            "label": SLOT_LABEL[slot],
            "minutes": SESSION_MINUTES,
            "student_talk_minutes": sum(t[2] for t in timings),
            "talk_percent": round(100 * sum(t[2] for t in timings) / SESSION_MINUTES, 1),
            "cumulative_hours": round(session * SESSION_MINUTES / 60, 2),
            "assessment": "; ".join(
                e["event"] for e in ASSESSMENT_EVENTS if e["session"] == session
            ) or "Formative speaking evidence",
        })
    return rows


def calendar_rows():
    """Return compact calendar rows for Student/Teacher books and docs."""
    return [
        [str(r["month"]), str(r["week"]), str(r["day"]), str(r["session"]),
         f"Unit {r['unit']}", r["label"], str(r["minutes"]),
         str(r["student_talk_minutes"]), f"{r['cumulative_hours']:g}"]
        for r in session_sequence()
    ]


def _combine_stage_text(blueprint, stage_name):
    lookup = {s[0]: (s[2], s[3]) for s in blueprint["stages"]}
    instructions, outputs = [], []
    for old_name in STAGE_SOURCE_MAP[stage_name]:
        if old_name in lookup:
            instructions.append(lookup[old_name][0])
            outputs.append(lookup[old_name][1])
    return " ".join(instructions), " ".join(outputs)


def rebuilt_blueprint_stages(blueprint, code):
    """Return 8 five-field stages for the confirmed 70-minute model.

    Each stage is (category, minutes, teacher language, output, learner-talk minutes).
    """
    timings = SESSION_TIMINGS[code]
    result = []
    for stage_name, minutes, talk in timings:
        instruction, output = _combine_stage_text(blueprint, stage_name)
        if not instruction:
            instruction = "Use the authored unit material for this stage; keep teacher modeling short."
        if not output:
            output = "One observable spoken outcome."
        result.append((stage_name, minutes, instruction, output, talk))
    return result


def blueprint_talk_minutes(code):
    return sum(t[2] for t in SESSION_TIMINGS[code])


def session_plans():
    """Return 48 complete, unit-specific session plans.

    Imports the curriculum/enrichment modules lazily to avoid a circular import
    while `curriculum_framework.py` is constructing its blueprints.
    """
    import curriculum_framework as CF
    import speaking_enrichment as SE

    CF.validate_framework()
    by_code = {b["code"]: b for b in [*CF.CHAPTER_BLUEPRINTS,
                                     CF.STUDIO_SESSION_BLUEPRINT]}
    plans = []
    for row in session_sequence():
        unit = row["unit"]
        slot = row["slot"]
        blueprint = by_code[row["blueprint_code"]]
        u = CF.UNIT_CURRICULUM[unit]
        plan = deepcopy(row)
        if slot <= 4:
            objective = u["lesson_objectives"][slot - 1]
            output = u["lesson_outputs"][slot - 1]
            homework = u["lesson_homework"][slot - 1]
            example = u["lesson_examples"][slot - 1]
        elif slot == 5:
            objective = ("Prepare the Studio negotiation, the unscripted twist "
                         "and the assessed speaking performance without "
                         "rehearsing a script.")
            output = ("A first and improved Studio attempt with one clearer "
                      "repair move.")
            homework = SE.STUDIO_UPGRADES[unit]["homework"]
            example = u["lesson_examples"][0]
        else:
            objective = blueprint["objective"]
            output = SE.FLUENCY_LADDER[unit]["assessed"]["task"]
            homework = SE.STUDIO_UPGRADES[unit]["homework"]
            example = u["lesson_examples"][0]
        stages = []
        for stage_name, minutes, instruction, stage_output, talk in blueprint["stages"]:
            stages.append({
                "stage": stage_name,
                "minutes": minutes,
                "teacher_language": instruction,
                "expected_output": stage_output,
                "student_talk_minutes": talk,
                "talk_evidence": STAGE_TALK_EVIDENCE[stage_name],
            })
        plan.update({
            "title": f"Session {row['session']} — Unit {unit}, {row['label']}",
            "theme": u["theme"],
            "objective": objective,
            "materials": blueprint["materials"],
            "preparation": blueprint["preparation"],
            "grouping": blueprint["grouping"],
            "example": example,
            "expected_output": output,
            "difficulty": blueprint["difficulty"],
            "correction": blueprint["correction"],
            "support": blueprint["support"],
            "extension": blueprint["extension"],
            "assessment_guidance": blueprint["assessment"],
            "homework": homework,
            "stages": stages,
            "total_minutes": sum(s["minutes"] for s in stages),
            "verified_student_talk_minutes": sum(s["student_talk_minutes"] for s in stages),
            "talk_percent": round(100 * sum(s["student_talk_minutes"] for s in stages)
                                  / sum(s["minutes"] for s in stages), 1),
        })
        plans.append(plan)
    return plans


def validate_delivery_model():
    """Assert every numeric and sequencing invariant of the confirmed model."""
    assert SESSION_COUNT == 48
    assert SESSIONS_PER_WEEK == 6
    assert WEEKS == 8 and MONTHS == 2
    assert SESSION_MINUTES == 70
    assert TOTAL_MINUTES == 3360 and TOTAL_HOURS == 56.0
    assert CORE_LESSON_COUNT + STUDIO_COUNT == SESSION_COUNT
    assert UNITS * SESSIONS_PER_UNIT == SESSION_COUNT
    for code, timings in SESSION_TIMINGS.items():
        assert [t[0] for t in timings] == SESSION_ARCHITECTURE, code
        assert sum(t[1] for t in timings) == SESSION_MINUTES, code
        talk = sum(t[2] for t in timings)
        assert talk >= MIN_STUDENT_TALK_MINUTES, (code, talk)
        assert all(0 <= t[2] <= t[1] for t in timings), code
    sequence = session_sequence()
    assert [r["session"] for r in sequence] == list(range(1, 49))
    assert len({(r["week"], r["day"]) for r in sequence}) == 48
    assert len({(r["unit"], r["slot"]) for r in sequence}) == 48
    assert sum(r["kind"] == "Core lesson" for r in sequence) == 40
    assert sum(r["kind"] == "Speaking Studio" for r in sequence) == 8
    assert all(r["minutes"] == 70 and r["student_talk_minutes"] >= 42
               for r in sequence)
    assert sum(r["minutes"] for r in sequence) == TOTAL_MINUTES
    assert round(sum(r["minutes"] for r in sequence) / 60, 6) == 56.0
    assert sum(1 for r in sequence if r["month"] == 1) == 24
    assert sum(1 for r in sequence if r["month"] == 2) == 24
    for week in range(1, 9):
        week_rows = [r for r in sequence if r["week"] == week]
        assert len(week_rows) == 6
        assert [r["day"] for r in week_rows] == [1, 2, 3, 4, 5, 6]
        assert {r["unit"] for r in week_rows} == {week}
        assert [r["slot"] for r in week_rows] == [1, 2, 3, 4, 5, 6]
        assert week_rows[-1]["kind"] == "Speaking Studio"
    assert {e["session"] for e in ASSESSMENT_EVENTS if e["session"]} <= set(range(1, 49))
    assert any(e["session"] == 1 and "Form A" in e["event"] for e in ASSESSMENT_EVENTS)
    assert any(e["session"] == 47 and "Form B" in e["event"] for e in ASSESSMENT_EVENTS)
    assert any(e["session"] == 48 and "capstone" in e["event"] for e in ASSESSMENT_EVENTS)
    plans = session_plans()
    assert len(plans) == 48
    for plan in plans:
        assert plan["total_minutes"] == 70
        assert plan["verified_student_talk_minutes"] >= 42
        assert plan["talk_percent"] >= 60.0
        assert [s["stage"] for s in plan["stages"]] == SESSION_ARCHITECTURE
        assert sum(s["student_talk_minutes"] for s in plan["stages"]) == \
               plan["verified_student_talk_minutes"]
    return True


if __name__ == "__main__":
    validate_delivery_model()
    print("DELIVERY MODEL OK: 2 months, 6 days/week, 48 sessions x 70 min = 56 hours; "
          "40 core lessons + 8 Studios; every session has 8 timed stages and >=42 min student talk")
