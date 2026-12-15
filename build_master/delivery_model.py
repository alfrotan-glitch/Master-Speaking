#!/usr/bin/env python3
"""Authoritative TOEFL House Special Speaking delivery model and 32-session sequence.

This module is the single source of truth for the corrected institutional
calendar. It also defines the 40 -> 24 core-lesson consolidation traceability
map. It contains no document-layout code. `curriculum_framework.py` uses the
exact 70-minute stage timings to build three consolidated core-session
blueprints and one assessed Studio blueprint; `render_curriculum.py` and
`export_curriculum_docs.py` render the same data into both books and the
generated documentation.

The confirmed institutional model is not an assumption:
2 months / 8 weeks / 4 sessions per week / 32 sessions / 70 minutes each /
2,240 minutes / 37 hours and 20 minutes / 24 core sessions + 8 Studios.
"""
from __future__ import annotations

from copy import deepcopy

SESSION_COUNT = 32
SESSIONS_PER_WEEK = 4
WEEKS = 8
MONTHS = 2
SESSION_MINUTES = 70
TOTAL_MINUTES = SESSION_COUNT * SESSION_MINUTES       # 2,240
TOTAL_HOURS_TEXT = "37 hours and 20 minutes"
TOTAL_HOURS = 37 + 20 / 60
MIN_STUDENT_TALK_MINUTES = 42                         # 60% of 70
CORE_LESSON_COUNT = 24
STUDIO_COUNT = 8
UNITS = 8
SESSIONS_PER_UNIT = 4
ORIGINAL_CORE_LESSON_COUNT = 40
MERGED_CORE_LESSON_COUNT = ORIGINAL_CORE_LESSON_COUNT - CORE_LESSON_COUNT  # 16

DELIVERY_MODEL = {
    "duration": "2 months",
    "schedule": "4 sessions per week",
    "sessions": SESSION_COUNT,
    "minutes_per_session": SESSION_MINUTES,
    "total_minutes": TOTAL_MINUTES,
    "total_hours_text": TOTAL_HOURS_TEXT,
    "structure": "24 core sessions + 8 integrated assessed Speaking Studios",
    "confirmed": "The course leader corrected the delivery model on 14 December 2026. "
                 "Earlier alternative pacing assumptions and the previously implemented "
                 "model are superseded historical evidence; they are not operative delivery guidance.",
    "calendar": "Two instructional months of four teaching weeks each, with four teaching "
                "days per week: Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–16; "
                "Month 2 = Weeks 5–8 / Units 5–8 / Sessions 17–32. One thematic unit "
                "is delivered per week: three 70-minute core sessions on Days 1–3 and "
                "one 70-minute assessed Speaking Studio on Day 4.",
    "calculation": "32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes.",
    "placement": "Placement is a 20–25 minute diagnostic before Session 1 or a short "
                 "individual interview. It is not one of the 32 taught sessions and is "
                 "not included in the 37 hours and 20 minutes.",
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
# Legacy codes are retained only so curriculum_framework.py can convert the
# original authored ten-stage text into the eight required timing categories.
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

# Active timing templates for the corrected four-session weekly structure.
SESSION_TIMINGS.update({
    "Core A": SESSION_TIMINGS["Chapter 1"],
    "Core B": SESSION_TIMINGS["Chapter 3"],
    "Core C": SESSION_TIMINGS["Chapter 4"],
})
ACTIVE_TIMING_CODES = ("Core A", "Core B", "Core C", "Studio performance")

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
    1: "Core A",
    2: "Core B",
    3: "Core C",
    4: "Studio performance",
}

SLOT_LABEL = {
    1: "Core session A — Input to intelligible speech",
    2: "Core session B — Listening to interaction",
    3: "Core session C — Integrated performance preparation",
    4: "Speaking Studio — assessed performance",
}

ASSESSMENT_EVENTS = [
    {"session": 0, "event": "Placement", "detail": "Before Session 1; diagnostic interview, not a taught session or counted hour."},
    {"session": 1, "event": "Baseline Form A", "detail": "Integrated into the Session 1 main speaking performance under matched Form A conditions."},
    {"session": 4, "event": "Unit 1 Studio / progress record", "detail": "Six-criterion evidence, one strength and one next action."},
    {"session": 8, "event": "Unit 2 Studio / progress record", "detail": "Criterion-level evidence and moderation sample if a second teacher is available."},
    {"session": 12, "event": "Unit 3 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 16, "event": "Unit 4 Studio / mid-course moderation", "detail": "Mid-course record, second-rater moderation where possible, no new session added."},
    {"session": 20, "event": "Unit 5 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 24, "event": "Unit 6 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 28, "event": "Unit 7 Studio / progress record", "detail": "Criterion-level evidence and one transfer action."},
    {"session": 31, "event": "Final Form B", "detail": "Integrated into Session 31 before the Session 32 capstone; matched to Form A."},
    {"session": 32, "event": "Unit 8 capstone / final performance", "detail": "Richer 90-second capstone and full progress-record completion; raw total is not compared directly with Form A."},
]

CONSOLIDATION_PRINCIPLES = [
    "Preserve the speaking-first principle: every retained activity must lead to a measurable spoken outcome, interaction and an improved repeat.",
    "Merge overlapping input-to-speech work instead of deleting lessons or squeezing complete lessons into fewer sessions.",
    "Keep all eight assessed Speaking Studios as the fourth weekly session; each remains an interactive spoken performance, not a lecture or written test.",
    "Retain the full pronunciation progression, fluency ladder, vocabulary activation, follow-up questions, clarification, paraphrase and repair.",
    "Move duplicated reading preparation, isolated vocabulary lists, extended research and second full recordings to homework or optional extension.",
    "Keep the B1+ entry to solid B2 exit progression through the same three course bands; do not claim CEFR certification.",
    "Keep Grammar for Special Speaking separate; no grammar lesson becomes a Master Speaking session.",
]

# Original 40 core lessons = five core slots in each of eight units in the
# superseded model. These descriptors drive the traceability map; no original
# lesson is silently discarded.
ORIGINAL_LESSON_METADATA = {
    1: {
        "title": "Chapter 1 — Reading to Speaking",
        "activities": "Reading claim, four spoken expressions, 30-second model, 45-second structured answer, improved repeat",
        "skills": "Opinion + reason + example; word stress; thought groups; paraphrase",
    },
    2: {
        "title": "Chapter 2 — Listening to Speaking",
        "activities": "Prediction, two listens, 30-second oral summary, retelling, follow-up and clarification questions",
        "skills": "Listening-to-speaking; summarising; questioning; evaluation",
    },
    3: {
        "title": "Chapter 3 — Discussion to Interaction",
        "activities": "Qualified opinion, polite disagreement, rotating pairs, group decision, observer checklist",
        "skills": "Paraphrase; clarification; turn-taking; negotiation; spontaneous response",
    },
    4: {
        "title": "Chapter 4 — Research and Presentation",
        "activities": "Signposting, 40-second model talk, keyword rehearsal, two audience questions, repeat-and-improve",
        "skills": "Structured presentation; signposting; pausing; unscripted answers",
    },
    5: {
        "title": "Studio preparation and transfer",
        "activities": "A/B role cards, model exchange, first attempt, unscripted twist, improved repeat, feedback",
        "skills": "Negotiation; repair; assessment readiness; transfer",
    },
}

CORE_CONSOLIDATION = {
    1: {
        "label": "Core session A — Input to intelligible speech",
        "original_slots": [1, 2],
        "retained": "One short reading claim, one short teacher-read listening passage, essential vocabulary, pronunciation modeling, a 45-second comparison and an improved repeat.",
        "merged": "The reading-to-speaking and listening-to-speaking input routes now share one dual-input task.",
        "adapted": "Two full input blocks become one 8-minute model stage plus a 12-minute spoken comparison; only four blocking expressions are pre-taught.",
        "removed": "A separate full reading lecture, duplicate comprehension questions and a second recorded summary.",
        "reason": "Both original lessons practised the same claim–reason–example and oral-summary moves; combining them protects speaking time without losing either input route.",
    },
    2: {
        "label": "Core session B — Listening to interaction",
        "original_slots": [2, 3, 5],
        "retained": "Oral retelling, two follow-up questions, one clarification, one paraphrase, polite disagreement, a group decision and a short Studio role rehearsal.",
        "merged": "The listening follow-up stage, discussion lesson and the interaction part of Studio preparation now form one three-turn exchange.",
        "adapted": "The observer checklist is reduced to two spoken interaction moves; role cards are used for a short rehearsal, not a full standalone lesson.",
        "removed": "A separate written comprehension worksheet, a full-period discussion warm-up and a duplicate role-play worksheet.",
        "reason": "These lessons overlapped on questioning, clarification and paraphrase; one interaction-focused session keeps the highest-value skills and progression.",
    },
    3: {
        "label": "Core session C — Integrated performance preparation",
        "original_slots": [4, 5],
        "retained": "Structured opening, two developed points, signposting, keyword-only delivery, two audience questions, feedback, repeat-and-improve and Studio keyword preparation.",
        "merged": "The research/presentation lesson and Studio preparation lesson now produce one short performance rehearsal plus readiness for the next-day Studio.",
        "adapted": "Extended research becomes a short evidence card or homework; the assessed twist and full rubric scoring stay in the Studio session.",
        "removed": "A second full presentation recording, a standalone script-writing task and a separate generic preparation hour.",
        "reason": "Presentation structure and Studio rehearsal both prepare one measurable spoken performance; merging them preserves cognitive demand while removing duplicated rehearsal.",
    },
}

STUDIO_CONSOLIDATION = {
    "label": "Speaking Studio — assessed performance",
    "original_slots": [5],
    "retained": "A/B role interaction, keyword preparation, unscripted twist, timed assessed speaking performance, peer feedback, six-criterion evidence and progress recording.",
    "adapted": "All eight Studios are preserved as Day 4; the former standalone preparation lesson is distributed across Core B, Core C and the Studio warm-up.",
    "removed": "Reading a model dialogue aloud, a written test and any lecture-style delivery.",
    "reason": "The Studio is the weekly unit performance checkpoint; it must remain interaction-rich and assessed inside the 32-session schedule.",
}


def _original_lesson_outcome(unit, slot):
    import curriculum_framework as CF
    data = CF.UNIT_CURRICULUM[unit]
    if slot <= 4:
        return data["original_lesson_objectives"][slot - 1]
    return ("Prepare a realistic two-role negotiation, repeat it with improvement "
            "and transfer the unit's speaking skills into an assessed Studio performance.")


def traceability_rows():
    """Return one disposition row for each of the 40 original core lessons."""
    rows = []
    slot_to_new_slots = {
        1: [1],
        2: [1, 2],
        3: [2],
        4: [3],
        5: [2, 3, 4],
    }
    dispositions = {
        1: ("Retained + merged", "Core A keeps the reading claim, reason, example, vocabulary and pronunciation; it is merged with the listening route because both produced the same short structured spoken answer."),
        2: ("Merged + adapted", "The two-listen original passage and oral retelling are split between Core A and Core B; duplicate written comprehension is deliberately removed."),
        3: ("Retained + adapted", "Core B keeps the full three-turn discussion, paraphrase, clarification and polite disagreement; the long observer worksheet is reduced to two observable spoken moves."),
        4: ("Retained + merged", "Core C keeps the structured talk, signposting, audience questions and repeat-and-improve; extended research is moved to homework or an optional evidence card."),
        5: ("Adapted; standalone session deliberately removed", "Studio interaction, twist, feedback and progress recording are retained across Core B, Core C and the preserved Day 4 Studio; a separate generic preparation hour, script reading and written test are removed."),
    }
    for unit in range(1, UNITS + 1):
        base = (unit - 1) * SESSIONS_PER_UNIT
        for slot in range(1, 6):
            meta = ORIGINAL_LESSON_METADATA[slot]
            new_slots = slot_to_new_slots[slot]
            sessions = [base + s for s in new_slots]
            disposition, reason = dispositions[slot]
            rows.append({
                "original_id": f"U{unit}-L{slot}",
                "unit": unit,
                "original_slot": slot,
                "original_lesson": meta["title"],
                "learning_outcome": _original_lesson_outcome(unit, slot),
                "important_activities": meta["activities"],
                "skills": meta["skills"],
                "new_sessions": ", ".join(f"Session {n}" for n in sessions),
                "disposition": disposition,
                "reason": reason,
            })
    return rows


def course_outcome_traceability_rows():
    """Map the nine course completion outcomes to the corrected four-session weeks."""
    import curriculum_framework as CF
    mapping = {
        1: "Core A / Studio", 2: "Core B / Studio", 3: "Core B / Studio",
        4: "Core C / Studio", 5: "Core C / Studio", 6: "Core A / Core B",
        7: "Core C / Studio", 8: "All four sessions", 9: "Studio / progress record",
    }
    return [
        {
            "outcome": outcome,
            "sessions": mapping[i],
            "disposition": "Retained and distributed across all eight units",
            "reason": "The outcome is taught in the named session type, recycled in later units and evidenced in weekly Studio performances.",
        }
        for i, outcome in enumerate(CF.COURSE_OUTCOMES, 1)
    ]


def speaking_function_traceability_rows():
    """Map all 12 practical speaking abilities to the corrected calendar."""
    import curriculum_framework as CF
    rows = []
    for i, function in enumerate(CF.SPEAKING_FUNCTIONS, 1):
        units = [u for u, indices in CF.FUNCTION_COVERAGE.items() if i in indices]
        sessions = ", ".join(
            f"U{u}: S{(u - 1) * SESSIONS_PER_UNIT + 1}–{u * SESSIONS_PER_UNIT}"
            for u in units)
        rows.append({
            "function": function,
            "units": ", ".join(f"Unit {u}" for u in units),
            "sessions": sessions,
            "disposition": "Retained, consolidated and assessed",
            "reason": "The ability is explicitly taught in Core A/B/C and observed in the weekly Studio in each listed unit.",
        })
    return rows


def unit_outcome_traceability_rows():
    """Map each unit's four observable outcomes to its four corrected sessions."""
    import curriculum_framework as CF
    rows = []
    for unit, data in CF.UNIT_CURRICULUM.items():
        base = (unit - 1) * SESSIONS_PER_UNIT
        rows.append({
            "unit": unit,
            "theme": data["theme"],
            "outcomes": " | ".join(data["outcomes"]),
            "sessions": f"Sessions {base + 1}–{base + 4}",
            "disposition": "Retained and redistributed",
            "reason": "Core A builds input and intelligibility, Core B builds interaction, Core C prepares performance and the Studio assesses all four outcomes.",
        })
    return rows


def removed_work_rows():
    """Explicitly account for lower-priority work that was not retained as class time."""
    return [
        ("Duplicate full reading / listening comprehension worksheets", "Deliberately removed", "Core A", "Both input routes now feed one spoken comparison; written questions did not produce measurable speaking."),
        ("Standalone generic Studio preparation hour", "Adapted and merged", "Core B / Core C / Studio", "The useful role, twist, feedback and progress elements are retained; a separate hour would exceed four weekly sessions."),
        ("Second full presentation recording in every unit", "Moved to homework / optional extension", "Core C / Studio", "One in-class improved repeat is retained; a second recording adds workload without adding a new speaking function."),
        ("Extended open research during class", "Moved to homework / optional evidence card", "Core C", "Research remains input for speaking, not a replacement for speaking; this protects learner talk."),
        ("Isolated vocabulary-list drilling", "Adapted", "Core A / Core B / Core C", "Four blocking expressions are spoken in meaningful sentences in each session instead of rehearsed as a list."),
        ("Model-dialogue reading and written Studio test", "Deliberately removed", "Studio", "The Studio assesses unscripted interaction and spoken performance, not reading aloud or writing."),
    ]


def session_sequence():
    """Return the exact 32-session, two-month calendar as a list of dicts."""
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
        minutes_so_far = session * SESSION_MINUTES
        rows.append({
            "session": session,
            "month": month,
            "week": week,
            "day": day,
            "unit": unit,
            "slot": slot,
            "kind": "Speaking Studio" if slot == 4 else "Core lesson",
            "blueprint_code": code,
            "label": SLOT_LABEL[slot],
            "minutes": SESSION_MINUTES,
            "student_talk_minutes": sum(t[2] for t in timings),
            "talk_percent": round(100 * sum(t[2] for t in timings) / SESSION_MINUTES, 1),
            "cumulative_hours": round(minutes_so_far / 60, 2),
            "cumulative_time": f"{minutes_so_far // 60} h {minutes_so_far % 60} min",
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
         str(r["student_talk_minutes"]), r["cumulative_time"]]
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
    """Return 32 complete, unit-specific session plans.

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
        if slot <= 3:
            objective = u["lesson_objectives"][slot - 1]
            output = u["lesson_outputs"][slot - 1]
            homework = u["lesson_homework"][slot - 1]
            example = u["lesson_examples"][slot - 1]
            consolidation = CORE_CONSOLIDATION[slot]
            original_ids = [f"U{unit}-L{s}" for s in consolidation["original_slots"]]
            traceability = (
                f"{consolidation['retained']} {consolidation['merged']} "
                f"{consolidation['adapted']} {consolidation['removed']} "
                f"Reason: {consolidation['reason']}")
        else:
            objective = blueprint["objective"]
            output = SE.FLUENCY_LADDER[unit]["assessed"]["task"]
            homework = SE.STUDIO_UPGRADES[unit]["homework"]
            example = u["lesson_examples"][0]
            consolidation = STUDIO_CONSOLIDATION
            original_ids = [f"U{unit}-L5"]
            traceability = (
                f"{consolidation['retained']} {consolidation['adapted']} "
                f"{consolidation['removed']} Reason: {consolidation['reason']}")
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
            "consolidation": consolidation,
            "original_lessons": original_ids,
            "traceability": traceability,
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
    assert SESSION_COUNT == 32
    assert SESSIONS_PER_WEEK == 4
    assert WEEKS == 8 and MONTHS == 2
    assert SESSION_MINUTES == 70
    assert TOTAL_MINUTES == 2240 and TOTAL_HOURS_TEXT == "37 hours and 20 minutes"
    assert CORE_LESSON_COUNT + STUDIO_COUNT == SESSION_COUNT
    assert UNITS * SESSIONS_PER_UNIT == SESSION_COUNT
    assert ORIGINAL_CORE_LESSON_COUNT == 40 and MERGED_CORE_LESSON_COUNT == 16
    for code in ACTIVE_TIMING_CODES:
        timings = SESSION_TIMINGS[code]
        assert [t[0] for t in timings] == SESSION_ARCHITECTURE, code
        assert sum(t[1] for t in timings) == SESSION_MINUTES, code
        talk = sum(t[2] for t in timings)
        assert talk >= MIN_STUDENT_TALK_MINUTES, (code, talk)
        assert all(0 <= t[2] <= t[1] for t in timings), code
    sequence = session_sequence()
    assert [r["session"] for r in sequence] == list(range(1, 33))
    assert len({(r["week"], r["day"]) for r in sequence}) == 32
    assert len({(r["unit"], r["slot"]) for r in sequence}) == 32
    assert sum(r["kind"] == "Core lesson" for r in sequence) == 24
    assert sum(r["kind"] == "Speaking Studio" for r in sequence) == 8
    assert all(r["minutes"] == 70 and r["student_talk_minutes"] >= 42
               for r in sequence)
    assert sum(r["minutes"] for r in sequence) == TOTAL_MINUTES
    assert sequence[-1]["cumulative_time"] == "37 h 20 min"
    assert sum(1 for r in sequence if r["month"] == 1) == 16
    assert sum(1 for r in sequence if r["month"] == 2) == 16
    for week in range(1, 9):
        week_rows = [r for r in sequence if r["week"] == week]
        assert len(week_rows) == 4
        assert [r["day"] for r in week_rows] == [1, 2, 3, 4]
        assert {r["unit"] for r in week_rows} == {week}
        assert [r["slot"] for r in week_rows] == [1, 2, 3, 4]
        assert sum(r["kind"] == "Core lesson" for r in week_rows) == 3
        assert sum(r["kind"] == "Speaking Studio" for r in week_rows) == 1
        assert week_rows[-1]["kind"] == "Speaking Studio"
    for unit in range(1, 9):
        assert len([r for r in sequence if r["unit"] == unit]) == 4
    assert {e["session"] for e in ASSESSMENT_EVENTS if e["session"]} <= set(range(1, 33))
    assert any(e["session"] == 1 and "Form A" in e["event"] for e in ASSESSMENT_EVENTS)
    assert any(e["session"] == 31 and "Form B" in e["event"] for e in ASSESSMENT_EVENTS)
    assert any(e["session"] == 32 and "capstone" in e["event"] for e in ASSESSMENT_EVENTS)
    assert [r["session"] for r in sequence if r["kind"] == "Speaking Studio"] == \
           [4, 8, 12, 16, 20, 24, 28, 32]
    rows = traceability_rows()
    assert len(rows) == 40
    assert len({r["original_id"] for r in rows}) == 40
    assert all(r["new_sessions"] and r["reason"] and
               any(word in r["disposition"].casefold()
                   for word in ("retained", "merged", "adapted", "removed"))
               for r in rows)
    plans = session_plans()
    assert len(plans) == 32
    for plan in plans:
        assert plan["total_minutes"] == 70
        assert plan["verified_student_talk_minutes"] >= 42
        assert plan["talk_percent"] >= 60.0
        assert [s["stage"] for s in plan["stages"]] == SESSION_ARCHITECTURE
        assert sum(s["student_talk_minutes"] for s in plan["stages"]) == \
               plan["verified_student_talk_minutes"]
        assert plan["traceability"] and plan["original_lessons"]
    return True


if __name__ == "__main__":
    validate_delivery_model()
    print("DELIVERY MODEL OK: 2 months, 8 weeks, 4 days/week, "
          "32 sessions x 70 min = 2,240 min = 37 hours and 20 minutes; "
          "24 core sessions + 8 Studios; 40 original core lessons traced; "
          "every session has 8 timed stages and >=42 min student talk")
