#!/usr/bin/env python3
"""Generate the curriculum documentation from the same data as both books.

Run directly (`python build_master/export_curriculum_docs.py`) or implicitly as
part of `tools/build_master_publication.py`. Generated files are committed so
reviewers can read the outcomes without rebuilding the books.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_framework as CF
import speaking_enrichment as SE
import final_curriculum as FQ
import delivery_model as DM
from final_editorial_pass import normalize_text
from offline_listening import OFFLINE


def _write(name: str, text: str):
    path = ROOT / "docs" / name
    path.write_text(normalize_text(text.rstrip()) + "\n", encoding="utf-8")
    print("DOC:", path.relative_to(ROOT))


def learning_outcomes():
    p = CF.LEVEL_PROFILE
    all_plans = DM.session_plans()
    lines = [
        "# Master Speaking — course-level and unit-level learning outcomes",
        "",
        "> Generated from `build_master/curriculum_framework.py` and "
        "`build_master/delivery_model.py`. The same data is rendered into the "
        "Student Book and the Teacher's Book. This is an authored curriculum "
        "alignment, **not a certified CEFR award**.",
        "",
        "## Recommended learner profile",
        "",
        f"- **Recommended entry level:** {p['recommended_entry']}",
        f"- **Target exit level:** {p['target_exit']}",
        f"- **Level rationale:** {p['cefr_rationale']}",
        "",
        "### Verified evidence for the level decision",
        "",
    ]
    lines += [f"- {item}" for item in p["entry_evidence"]]
    lines += ["", "### Required prerequisite skills", ""]
    lines += [f"- {item}" for item in p["prerequisites"]]
    lines += ["", "## Progression and differentiation", "",
              "| Course band | Level focus | Observable change |", "|---|---|---|"]
    lines += [f"| {a} | {b} | {c} |" for a, b, c in p["progression_bands"]]
    lines += ["", "One shared task and one shared rubric are used for the whole "
              "class. Support (frames, extra preparation, fictional examples) and "
              "extension (unscripted objections, alternative interpretations) "
              "are teacher options, never learner labels.", "",
              "## Placement and progression guidance", ""]
    for key in ("when", "task", "decision", "recording", "caution"):
        lines.append(f"- **{key.title()}:** {p['placement'][key]}")
    lines += ["", f"**Confirmed pacing:** {p['pacing']}", "",
              "## Course completion outcomes (measurable)", ""]
    lines += [f"{i}. {o}" for i, o in enumerate(CF.COURSE_OUTCOMES, 1)]
    lines += ["", "## Corrected 32-session / 70-minute delivery model", "",
              FQ.IMPLEMENTATION["institutional_evidence"], "",
              FQ.IMPLEMENTATION["structure"], "",
              FQ.IMPLEMENTATION["calendar"], "",
              FQ.IMPLEMENTATION["calculation"], "",
              FQ.IMPLEMENTATION["placement"], "",
              FQ.IMPLEMENTATION["grammar"], "",
              "### Eight required timing categories", ""]
    lines += [f"{i}. {stage}" for i, stage in enumerate(DM.SESSION_ARCHITECTURE, 1)]
    lines += ["", "| Session type | Minutes | Active learner talk | Talk % | Objective |",
              "|---|---:|---:|---:|---|"]
    for b in [*CF.CHAPTER_BLUEPRINTS, CF.STUDIO_SESSION_BLUEPRINT]:
        lines.append(f"| {b['lesson_label']} — {b['name']} | {b['minutes']} | "
                     f"{b['student_talk_minutes']} | "
                     f"{round(100 * b['student_talk_minutes'] / b['minutes'], 1)}% | "
                     f"{b['objective']} |")
    lines += ["", "### Exact two-month calendar", "",
              "| Month | Week | Day | Session | Unit | Focus | Minutes | Talk min | Cum. time | Assessment |",
              "|---:|---:|---:|---:|---:|---|---:|---:|---:|---|"]
    for r in DM.session_sequence():
        lines.append(
            f"| {r['month']} | {r['week']} | {r['day']} | {r['session']} | "
            f"Unit {r['unit']} | {r['label']} | {r['minutes']} | "
            f"{r['student_talk_minutes']} | {r['cumulative_time']} | "
            f"{r['assessment']} |")
    lines += ["", "The calendar has no duplicated or missing session numbers. "
              "Sessions 1–16 are Month 1 / Weeks 1–4 / Units 1–4; Sessions 17–32 "
              "are Month 2 / Weeks 5–8 / Units 5–8. Days 1–3 are consolidated core "
              "sessions; Day 4 is the assessed Studio. Placement is before "
              "Session 1 and is not a counted session.", "",
              "## Unit-level measurable speaking outcomes", ""]
    for n in range(1, 9):
        u = CF.UNIT_CURRICULUM[n]
        lines += [f"### Unit {n} — {u['theme']} ({u['band']})", "",
                  f"Original unit: {u['original_title']}.", ""]
        lines += [f"- {o}" for o in u["outcomes"]]
        lines += ["", "**Four 70-minute sessions (objective → measurable output → homework)**", "",
                  "| Session / calendar | Focus | Objective and measurable output | Homework | Stage talk min |",
                  "|---|---|---|---|---|"]
        for plan in [x for x in all_plans if x["unit"] == n]:
            stage_talk = "; ".join(f"{s['stage']} {s['student_talk_minutes']}"
                                   for s in plan["stages"])
            lines.append(
                f"| Session {plan['session']} — M{plan['month']} / W{plan['week']} "
                f"/ D{plan['day']}; 70 min; {plan['verified_student_talk_minutes']} min talk | "
                f"{plan['label']} | {plan['objective']} Output: "
                f"{plan['expected_output']} | {plan['homework']} | {stage_talk} |")
        lines += ["", "**Interaction focus:** " + ", ".join(
            CF.SPEAKING_FUNCTIONS[i - 1] for i in CF.FUNCTION_COVERAGE[n]) + ".", ""]
    lines += ["## Twelve-ability coverage matrix", "",
              "| Unit | Speaking abilities explicitly taught, practised and assessed |",
              "|---:|---|"]
    for n in range(1, 9):
        lines.append(f"| {n} | " + ", ".join(
            CF.SPEAKING_FUNCTIONS[i - 1] for i in CF.FUNCTION_COVERAGE[n]) + " |")
    lines += ["", "Every ability appears in at least three units. Coverage is a "
              "planning claim about authored tasks; learner mastery requires "
              "classroom evidence.", ""]
    _write("master-speaking-learning-outcomes.md", "\n".join(lines))


def assessment_rubric():
    a = SE.ASSESSMENT_SYSTEM
    lines = [
        "# Master Speaking — speaking assessment rubric and system",
        "",
        "> Generated from `build_master/speaking_enrichment.py`; the identical "
        "rubric is printed in both books. Score each of six criteria from 1 to 4 "
        "(total /24) with observable evidence.",
        "",
        "## Policy",
        "",
        SE.PRONUNCIATION_POLICY,
        "",
        "## Analytic rubric",
        "",
    ]
    for c in SE.RUBRIC:
        lines += [f"### {c['name']}", "", f"*Focus:* {c['focus']}", "",
                  "| Level | Observable performance descriptor |", "|---:|---|"]
        for level in (4, 3, 2, 1):
            lines.append(f"| {level} | {c['levels'][level]} |")
        lines.append("")
    lines += ["## Assessment points", ""]
    for key in ("baseline", "unit", "mid", "final"):
        item = a[key]
        lines += [f"### {key.title()}", "",
                  f"- **When:** {item['when']}",
                  f"- **Task:** {item['task']}",
                  f"- **Timing:** {item['timing']}",
                  f"- **Scoring:** {item['scoring']}",
                  f"- **Record:** {item['record']}", ""]
    lines += ["## Fit with the corrected 32-session calendar", "",
              FQ.IMPLEMENTATION["assessment_fit"], "",
              "| Session | Assessment / record | How it fits |",
              "|---:|---|---|"]
    for event in DM.ASSESSMENT_EVENTS:
        label = "Before Session 1" if event["session"] == 0 else str(event["session"])
        lines.append(f"| {label} | {event['event']} | {event['detail']} |")
    lines += ["", "No assessment event adds a session or hour. Grammar for "
              "Special Speaking remains a separate complementary course.", "",
              "## Student progress record fields", ""]
    lines += [f"- {f}" for f in a["progress_record"]]
    lines += ["", "## Teacher feedback guidance", ""]
    lines += [f"{i}. {s}" for i, s in enumerate(a["feedback_guidance"], 1)]
    lines += ["", "## Rater consistency and fair scoring", ""]
    lines += [f"- {s}" for s in a["rater_guidance"]]
    lines += [f"- {s}" for s in SE.RUBRIC_GUIDANCE]
    lines += ["", "## Parallel baseline and final forms", "",
              FQ.PARALLEL_FORMS["principle"], "",
              f"**Administration conditions:** {FQ.PARALLEL_FORMS['conditions']}", ""]
    for form in FQ.PARALLEL_FORMS["forms"]:
        lines += [f"### {form['form']} — {form['when']}", "",
                  f"- **Prompt:** {form['prompt']}",
                  f"- **Examiner follow-up:** {form['examiner_followup']}",
                  f"- **Required moves:** {form['required_moves']}", ""]
    for row in FQ.PARALLEL_FORMS["equivalence"]:
        lines.append("| " + " | ".join(row) + " |")
        if row[0] == "Feature":
            lines.append("|---|---|---|---|")
    lines += ["", FQ.PARALLEL_FORMS["capstone"], "",
              "## Observable boundary evidence", "",
              "| Criterion | Level 2 | Level 3 | Level 4 | Borderline cue |",
              "|---|---|---|---|---|"]
    for r in FQ.RUBRIC_BOUNDARY_EVIDENCE:
        lines.append(f"| {r['criterion']} | {r['level2']} | {r['level3']} | "
                     f"{r['level4']} | {r['borderline']} |")
    for heading, items in (("Scoring instructions", "scoring"),
                           ("Sample evidence notes", "sample_evidence"),
                           ("Moderation", "moderation"),
                           ("Borderline-score procedure", "borderline"),
                           ("Fair-comparison guidance", "fair_comparison"),
                           ("Progress-record fields", "progress_fields")):
        lines += ["", f"## {heading}", ""]
        lines += [f"{i}. {item}" if heading in (
            "Scoring instructions", "Moderation", "Borderline-score procedure")
            else f"- {item}" for i, item in enumerate(FQ.ASSESSMENT_ADMIN[items], 1)]
    lines += ["", "## Limits", "",
              "A rubric is not evidence of reliability. The /24 total is an "
              "internal criterion-referenced record, not an official CEFR "
              "level, a TOEFL score or a certification. Parallel forms are "
              "designed for comparable administration, but no statistical "
              "equivalence or reliability coefficient is claimed without "
              "validation data. Moderation with a second rater, a real learner "
              "pilot and a review of recorded performances remain human review "
              "requirements. Raw totals from differently structured tasks must "
              "not be presented as gain scores.", ""]
    _write("master-speaking-assessment-rubric.md", "\n".join(lines))


def grammar_map():
    g = SE.GRAMMAR_INTEGRATION
    lines = [
        "# Master Speaking — Grammar for Special Speaking integration map",
        "",
        "> Generated from `build_master/speaking_enrichment.py`. This is a "
        "cross-reference to a **separate** 16-lesson course, not a merger and "
        "not a second syllabus.",
        "",
        g["principle"],
        "",
        "The corrected Master Speaking model is fixed at 32 sessions x 70 "
        "minutes = 2,240 minutes = 37 hours and 20 minutes. A brief grammar "
        "reference is used only inside an existing speaking session; it adds no "
        "session, replaces no speaking task and is not a prerequisite.",
        "",
        "| Grammar lesson | Master Speaking unit | Communicative function | "
        "Timing | Practical speaking task | Status |",
        "|---:|---|---|---|---|---|",
    ]
    for row in FQ.grammar_map_rows():
        lines.append(
            f"| L{row['lesson']}: {row['title']} | Unit {row['unit']} — "
            f"{row['theme']} | {row['function']} | {row['timing']} | "
            f"{row['task']} | {row['status']} |")
    lines += ["", "## Why each link exists", ""]
    for row in FQ.grammar_map_rows():
        lines.append(f"- **L{row['lesson']} → Unit {row['unit']}:** {row['why']} "
                     f"*Avoid:* {row['avoid']}")
    lines += ["", "## Coverage", "",
              "All 16 grammar lessons are referenced once. No grammar lesson is "
              "a prerequisite, a gate or a condition for entering a Master "
              "Speaking unit. A teacher uses a brief pattern only when an "
              "observed speaking problem makes it useful. The main course "
              "remains focused on speaking performance, with no duplicated "
              "grammar explanations inside the studios.", "",
              "## Student-facing cross-references", ""]
    for n in range(1, 9):
        lines.append(f"- Unit {n}: {g[n]['student_reference']}")
    lines += ["", "## Verification", "",
              "Lesson titles were verified against `build_spec/qa.py` "
              "(`SPEC_TITLES`) and the separate Grammar Student/Teacher "
              "editions. No grammar lesson content is copied into Master "
              "Speaking.", ""]
    _write("master-speaking-grammar-integration-map.md", "\n".join(lines))


def _listening_audit_body(title):
    inv = SE.LISTENING_INVENTORY
    lines = [
        f"# Master Speaking — {title}",
        "",
        f"**Audit date:** {inv['verification_date']}",
        "",
        "> Status vocabulary: " + " · ".join(inv["status_vocabulary"]) + ". "
        "No status below is a claim of live playback, caption accuracy, "
        "transcript licensing or copyright permission unless explicitly stated.",
        "",
        "## Verification environment and limits",
        "",
        inv["environment"],
        "",
        inv["policy"],
        "",
        "## Resource-by-resource inventory",
        "",
        "| Unit | Title | Original / external status | Availability | URL | "
        "Regional accessibility | Captions | Transcript / rights | "
        "Question alignment | Offline alternative | Teacher instructions |",
        "|---:|---|---|---|---|---|---|---|---|---|---|",
    ]
    for (unit, passage, status, availability, url, regional, captions,
         transcript, rights, alignment, offline, instructions) in FQ.LISTENING_AUDIT_ROWS:
        lines.append(
            f"| {unit} | {passage} | {status} | {availability} | {url} | "
            f"{regional} | {captions} | {transcript} {rights} | {alignment} | "
            f"{offline} | {instructions} |")
    lines += ["", "## Core offline teacher procedure", ""]
    lines += [f"{i}. {step}" for i, step in
              enumerate(FQ.LISTENING_TEACHER_PROCEDURE, 1)]
    lines += ["", "## Complete original offline question sets and answer keys", "",
              "These are original teacher-owned texts. They are not transcripts "
              "of third-party media. Equivalent learner wording is acceptable "
              "when supported by the passage; discussion answers are "
              "illustrative, not exclusive.", ""]
    for unit in range(1, 9):
        passage = OFFLINE[unit]
        lines += [f"### Unit {unit} — {passage['title']}", "",
                  "**Teacher-read script:**"]
        lines += [f"> {paragraph}" for paragraph in passage["script"]]
        lines += ["", "**Short-answer key:**", ""]
        for i, (question, answer) in enumerate(passage["checks"], 1):
            lines.append(f"{i}. {question} **Answer:** {answer}")
        lines += ["", f"**After-listening speaking transfer:** {passage['talk']}", ""]
    lines += ["", "## What remains unverified", "",
              "- Live playback and regional availability of all seven "
              "publisher-hosted TED/TED-Ed pages, including availability in "
              "Afghanistan; no claim is made in either direction.",
              "- Whether captions or a legally reusable transcript exist for "
              "each video, and whether any legacy question ever matched the "
              "playable recording. All video-dependent questions are retired.",
              "- Reuse, reproduction, translation and commercial permissions "
              "for third-party media, stills, transcripts and brand names.",
              "- Screen-reader access to third-party players and captions for "
              "learners with disabilities.",
              "- Device-level behavior of the optional resource links.", "",
              "## Required human actions before publication", "",
              "1. Open each link from the intended classroom network and "
              "confirm playback, captions and current content.",
              "2. Keep all external video use optional and unassessed unless "
              "rights and caption/transcript accuracy are verified in writing.",
              "3. Confirm regional accessibility and always provide the "
              "offline passage to any learner who cannot access a stream.",
              "4. Record the reviewer, date and evidence for each verified "
              "resource; update the status column only after that check.",
              "5. Have a local reviewer check cultural suitability and "
              "grouping for the eight fictional scenarios.", ""]
    return lines


def listening_inventory():
    _write("master-speaking-listening-inventory.md",
           "\n".join(_listening_audit_body(
               "listening-resource verification inventory")))


def listening_audit():
    _write("master-speaking-listening-audit.md",
           "\n".join(_listening_audit_body(
               "complete listening-resource and offline-route audit")))


def implementation_pacing():
    lines = [
        "# Master Speaking — confirmed implementation and pacing guide",
        "",
        f"**Audit date:** {FQ.AUDIT_DATE}. Generated from "
        "`build_master/final_curriculum.py` and `build_master/delivery_model.py`; "
        "the same data is printed in both books.",
        "",
        "## Confirmed institutional delivery model",
        "",
        FQ.IMPLEMENTATION["institutional_evidence"], "",
        FQ.IMPLEMENTATION["structure"], "",
        FQ.IMPLEMENTATION["calendar"], "",
        FQ.IMPLEMENTATION["calculation"], "",
        FQ.IMPLEMENTATION["placement"], "",
        FQ.IMPLEMENTATION["grammar"], "",
        "| Confirmed model | Frequency | Session length | Duration | Pattern | Adjustment |",
        "|---|---|---|---|---|---|",
    ]
    for s in FQ.IMPLEMENTATION["scenarios"]:
        lines.append(f"| {s['name']} | {s['frequency']} | {s['length']} | "
                     f"{s['duration']} | {s['pattern']} | {s['adjustment']} |")
    lines += ["", "There is one confirmed model. Earlier alternative pacing "
              "assumptions are retired and must not be used for delivery.", "",
              "## Exact two-month / four-day-week calendar", "",
              "| Month | Week | Day | Session | Unit | Focus | Minutes | Talk min | Cum. time | Assessment |",
              "|---:|---:|---:|---:|---:|---|---:|---:|---:|---|"]
    for r in DM.session_sequence():
        lines.append(
            f"| {r['month']} | {r['week']} | {r['day']} | {r['session']} | "
            f"Unit {r['unit']} | {r['label']} | {r['minutes']} | "
            f"{r['student_talk_minutes']} | {r['cumulative_time']} | "
            f"{r['assessment']} |")
    lines += ["", "Sessions 1–16 are Month 1 / Weeks 1–4 / Units 1–4; "
              "Sessions 17–32 are Month 2 / Weeks 5–8 / Units 5–8. The final "
              "cumulative total is exactly 37 hours and 20 minutes. There are "
              "24 consolidated core sessions and 8 integrated assessed Studios, "
              "with no duplicated, missing or unexplained session.", "",
              "## Eight-stage / 70-minute timing templates", "",
              "Each value is `planned minutes / conservative active learner-talk minutes`. "
              "Core A, Core B and Core C are the three consolidated core sessions; "
              "Studio is the assessed Day 4 session.", "",
              "| Required timing category | Core A | Core B | Core C | Studio |",
              "|---|---|---|---|---|"]
    codes = list(DM.ACTIVE_TIMING_CODES)
    for i, stage in enumerate(DM.SESSION_ARCHITECTURE):
        cells = []
        for code in codes:
            minutes, talk = DM.SESSION_TIMINGS[code][i][1], DM.SESSION_TIMINGS[code][i][2]
            cells.append(f"{minutes} / {talk}")
        lines.append(f"| {stage} | " + " | ".join(cells) + " |")
    totals = [f"{sum(t[1] for t in DM.SESSION_TIMINGS[c])} / "
              f"{sum(t[2] for t in DM.SESSION_TIMINGS[c])}" for c in codes]
    lines.append("| **TOTAL** | " + " | ".join(totals) + " |")
    lines += ["", "## Assessment and progress schedule", "",
              FQ.IMPLEMENTATION["assessment_fit"], "",
              "| Session | Assessment / record | How it fits |",
              "|---:|---|---|"]
    for event in DM.ASSESSMENT_EVENTS:
        label = "Before Session 1" if event["session"] == 0 else str(event["session"])
        lines.append(f"| {label} | {event['event']} | {event['detail']} |")
    lines += ["", "## Essential speaking work (never removed)", ""]
    lines += [f"- {item}" for item in FQ.IMPLEMENTATION["essential"]]
    lines += ["", "## Optional extensions only", ""]
    lines += [f"- {item}" for item in FQ.IMPLEMENTATION["optional"]]
    lines += ["", "## Decisions for different class speeds", ""]
    lines += [f"{i}. {item}" for i, item in
              enumerate(FQ.IMPLEMENTATION["decision_rules"], 1)]
    lines += ["", "## Placement and differentiation", ""]
    for key in ("when", "task", "decision", "recording", "caution"):
        lines.append(f"- **{key.title()}:** {CF.LEVEL_PROFILE['placement'][key]}")
    lines += ["", "CEFR is a transparent reference framework only. This course "
              "does not issue an official CEFR certificate, a TOEFL score or a "
              "fixed ability label. B1+ support and C1-oriented extensions are "
              "task options, not separate tracks.", ""]
    _write("master-speaking-implementation-pacing.md", "\n".join(lines))


def claims_verification():
    lines = [
        "# Master Speaking — source and claims verification inventory",
        "",
        f"**Audit date:** {FQ.AUDIT_DATE}. Generated from "
        "`build_master/final_curriculum.py`; the same decisions are printed in "
        "the Student and Teacher books.",
        "",
        "This is a qualified teaching inventory based on accessible publisher, "
        "PubMed, ERIC or institutional records. It is not a systematic review, "
        "a rights clearance or a claim that a senior human subject editor "
        "approved the material.",
        "",
        "## Sources consulted",
        "",
        "| ID | Citation | DOI | Accessible record | What it supports | Limits |",
        "|---|---|---|---|---|---|",
    ]
    for source in FQ.RESEARCH_SOURCES:
        lines.append(f"| {source['id']} | {source['citation']} | "
                     f"{source['doi']} | {source['url']} | "
                     f"{source['supports']} | {source['limits']} |")
    lines += ["", "## Claim-by-claim decisions", "",
              "The 'Original wording or issue' column quotes retired wording "
              "only as audit evidence. It is not a current instruction or a "
              "claim made by this edition.", "",
              "| ID | Location / kind | Original wording or issue | Finding | "
              "Action | Sources | Status |",
              "|---|---|---|---|---|---|---|"]
    for claim in FQ.CLAIMS:
        lines.append(f"| {claim['id']} | {claim['location']} — {claim['kind']} | "
                     f"{claim['original']} | {claim['finding']} | "
                     f"{claim['action']} | {', '.join(claim['sources']) or '—'} | "
                     f"{claim['status']} |")
    lines += ["", "## Fictional and educational material", "",
              "Farid, Mina, Omid, Zahra, Laila, Haroon, the 30,000-afghani "
              "grant, the microphone order, the scholarship panel, the 80% and "
              "90% figures and the 2050 scenario are invented teaching cases. "
              "They are not research findings or claims about Afghanistan. "
              "No third-party transcript is reproduced and no statistic was "
              "invented to replace a retired claim.", "",
              "## Remaining human review", "",
              "- A subject specialist should confirm the qualified research "
              "wording and source list before publication.",
              "- A local reviewer should confirm cultural and contextual "
              "suitability; no Afghan cultural claim has been invented.",
              "- A rights reviewer should check any optional external media, "
              "image, font or brand use before public distribution.", ""]
    _write("master-speaking-claims-verification.md", "\n".join(lines))


def parallel_assessments():
    lines = [
        "# Master Speaking — parallel baseline and final assessment forms",
        "",
        "> Generated from `build_master/final_curriculum.py`. The same forms, "
        "rubric and administration rules appear in both books.",
        "",
        FQ.PARALLEL_FORMS["principle"], "",
        f"**Administration conditions:** {FQ.PARALLEL_FORMS['conditions']}", "",
    ]
    for form in FQ.PARALLEL_FORMS["forms"]:
        lines += [f"## {form['form']} — {form['when']}", "",
                  f"- **Prompt:** {form['prompt']}",
                  f"- **Examiner follow-up:** {form['examiner_followup']}",
                  f"- **Required moves:** {form['required_moves']}", ""]
    lines += ["## Fit with the corrected 32-session calendar", "",
              "Placement is before Session 1 and is not a taught session. "
              "Form A is integrated into Session 1; moderation and unit "
              "Studios are inside Sessions 4, 8, 12, 16, 20, 24, 28 and 32; "
              "Form B is integrated into Session 31; the Unit 8 capstone and "
              "completed progress record are in Session 32. No assessment "
              "event adds a session or hour.", "",
              "## Equivalence map", ""]
    for row in FQ.PARALLEL_FORMS["equivalence"]:
        lines.append("| " + " | ".join(row) + " |")
        if row[0] == "Feature":
            lines.append("|---|---|---|---|")
    lines += ["", FQ.PARALLEL_FORMS["capstone"], "",
              "## Observable boundary evidence", "",
              "| Criterion | Level 2 | Level 3 | Level 4 | Borderline cue |",
              "|---|---|---|---|---|"]
    for r in FQ.RUBRIC_BOUNDARY_EVIDENCE:
        lines.append(f"| {r['criterion']} | {r['level2']} | {r['level3']} | "
                     f"{r['level4']} | {r['borderline']} |")
    for heading, items in (("Scoring instructions", "scoring"),
                           ("Sample evidence", "sample_evidence"),
                           ("Moderation", "moderation"),
                           ("Borderline-score procedure", "borderline"),
                           ("Fair-comparison guidance", "fair_comparison"),
                           ("Progress-record template", "progress_fields")):
        lines += ["", f"## {heading}", ""]
        lines += [f"{i}. {item}" if heading in (
            "Scoring instructions", "Moderation", "Borderline-score procedure")
            else f"- {item}" for i, item in enumerate(FQ.ASSESSMENT_ADMIN[items], 1)]
    lines += ["", "## Interpretation limits", "",
              "Six criteria x four levels gives an internal /24 record. It is "
              "not an official CEFR level, a TOEFL score, a certification or "
              "proof of reliability. Parallel forms have comparable authored "
              "conditions, but no statistical equivalence or rater-reliability "
              "coefficient is claimed without a validation study.", ""]
    _write("master-speaking-parallel-assessments.md", "\n".join(lines))


def cultural_suitability():
    lines = [
        "# Master Speaking — eight-unit cultural suitability review",
        "",
        f"**Audit date:** {FQ.AUDIT_DATE}. Generated from "
        "`build_master/final_curriculum.py`; the same review is printed in the "
        "Teacher's Book.",
        "",
        "This review makes no invented claim about Afghan culture. It removes "
        "forced private disclosure, keeps intellectual demand through "
        "third-person analysis and evidence questions, and flags uncertain "
        "contextual matters for a local human reviewer.",
        "",
        "## Teacher rules", "",
    ]
    lines += [f"{i}. {rule}" for i, rule in
              enumerate(FQ.CULTURAL_TEACHER_RULES, 1)]
    lines += ["", "## Unit-by-unit review", ""]
    for unit, theme, risk, action, alternative, flag in FQ.CULTURAL_UNIT_REVIEW:
        lines += [f"### Unit {unit} — {theme}", "",
                  f"- **Risk:** {risk}",
                  f"- **Revision:** {action}",
                  f"- **Neutral fictional/third-person alternative:** {alternative}",
                  f"- **Human-review flag:** {flag}", ""]
    lines += ["## Remaining human review", "",
              "- A local Afghan educational reviewer should confirm grouping, "
              "topic framing and classroom language.",
              "- A safeguarding reviewer should confirm the no-disclosure rule "
              "and alternatives for a specific institution.",
              "- An ELT reviewer should confirm that the fictional alternatives "
              "preserve B2/C1-level cognitive demand.", ""]
    _write("master-speaking-cultural-suitability-review.md", "\n".join(lines))


def student_talking_time():
    plans = DM.session_plans()
    lines = [
        "# Master Speaking — active student talking time audit",
        "",
        "> Generated from `build_master/delivery_model.py`, "
        "`build_master/final_curriculum.py` and "
        "`build_master/curriculum_framework.py`. This is a conservative plan "
        "based on explicit stage timings, not an observed classroom measurement.",
        "",
        "Teacher modeling, silent reading, listening-only time and written "
        "reflection are not counted as learner talk. Each of the eight stages "
        "in every 70-minute session carries an explicit learner-talk allocation. "
        "The conservative total is the sum of those allocations, not a metadata "
        "label or a stage weight. All four session templates reach at least 42 "
        "minutes (60%).",
        "",
        "| Session type | Minutes | Claimed learner talk | Conservative estimate | "
        "Percent | Evidence categories |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in FQ.stt_rows():
        lines.append(f"| {row['session']} | {row['minutes']} | "
                     f"{row['claimed']} | {row['conservative']} | "
                     f"{row['percent']}% | {', '.join(FQ.STT_EVIDENCE_CATEGORIES)} |")
    lines += ["", "## Stage talk evidence", ""]
    for stage, evidence in DM.STAGE_TALK_EVIDENCE.items():
        lines.append(f"- **{stage}:** {evidence}")
    lines += ["", "## All 32 sessions verified from actual stage timings", "",
              "| Session | Month / week / day | Unit / kind | Minutes | Talk min | "
              "Talk % | Eight explicit stage talk allocations |",
              "|---:|---|---|---:|---:|---:|---|"]
    for plan in plans:
        stage_talk = "; ".join(
            f"{s['stage']} {s['student_talk_minutes']} min"
            for s in plan["stages"])
        lines.append(
            f"| {plan['session']} | M{plan['month']} / W{plan['week']} / D{plan['day']} | "
            f"Unit {plan['unit']} {plan['kind']} | {plan['total_minutes']} | "
            f"{plan['verified_student_talk_minutes']} | {plan['talk_percent']}% | "
            f"{stage_talk} |")
    lines += ["", f"The 32 session totals are 2,240 planned minutes / "
              f"{sum(p['verified_student_talk_minutes'] for p in plans)} "
              "conservative active learner-talk minutes. Every row is 70 "
              "minutes and at least 42 minutes of learner talk. The full "
              "stage-by-stage teacher instructions and outputs appear in all "
              "32 Teacher's Book lesson plans.", "",
              "## Verification limits", "",
              "A green build proves that the authored stage allocations meet "
              "the threshold. It does not prove that a teacher delivered 60% "
              "learner talk. During a supervised pilot, sample two complete "
              "sessions with a simple learner/teacher speech tally and revise "
              "the plan if observed learner talk falls below 60%.", ""]
    _write("master-speaking-student-talking-time-audit.md", "\n".join(lines))


def pronunciation_fluency_map():
    lines = [
        "# Master Speaking — pronunciation and fluency progression",
        "",
        "> Generated from `build_master/speaking_enrichment.py`. Every workshop "
        "has seven practical parts and every unit has one assessed speaking "
        "performance.",
        "",
        SE.PRONUNCIATION_POLICY,
        "",
        "## Pronunciation scope and sequence",
        "",
        "| Feature | Taught and recycled in |", "|---|---|",
    ]
    lines += [f"| {f} | {u} |" for f, u in SE.PRONUNCIATION_SCOPE]
    lines += ["", "Workshop parts: " + ", ".join(SE.WORKSHOP_PARTS) + ".", "",
              "## Eight workshops", ""]
    for n in range(1, 9):
        w = SE.PRONUNCIATION_WORKSHOPS[n]
        lines += [f"### Unit {n} — {w['title']}", "",
                  f"**Focus:** {', '.join(w['focus'])}", "",
                  f"1. **Explanation:** {w['explanation']}",
                  f"2. **Examples:** {len(w['examples'])} modelled lines.",
                  f"3. **Teacher modeling:** {w['teacher_model']}",
                  f"4. **Controlled repetition:** {len(w['controlled'])} items.",
                  f"5. **Guided practice:** {w['guided']}",
                  f"6. **Communicative application:** {w['communicative']}",
                  f"7. **Self/peer feedback:** {w['feedback']}", ""]
    lines += ["## Measurable fluency ladder", "",
              "| Unit | Studio session | Added demand | Impromptu / retell / "
              "repeat | Assessed performance |", "|---:|---|---|---|---|"]
    for n in range(1, 9):
        f = SE.FLUENCY_LADDER[n]
        lines.append(f"| {n} | {f['duration']} | {f['load']} | "
                     f"{f['impromptu'][:70]} ... | {f['assessed']['task'][:110]} ... |")
    lines += ["", "Every assessed Studio is a 70-minute session. The timed "
              "learner turn grows from 30 seconds to two minutes; the final "
              "capstone is shorter but adds two unscripted questions and a "
              "repair move. Every assessed performance has stated timing, "
              "preparation, rubric criteria and observable evidence.", ""]
    _write("master-speaking-pronunciation-fluency-map.md", "\n".join(lines))


def core_lesson_traceability():
    rows = DM.traceability_rows()
    lines = [
        "# Master Speaking — 40 original core lesson traceability map",
        "",
        "> Generated from `build_master/delivery_model.py` and "
        "`build_master/curriculum_framework.py`. This map accounts for every "
        "original core lesson, important activity, skill and learning outcome "
        "under the corrected four-day / 32-session delivery model.",
        "",
        "The superseded model is historical evidence only and is not operative "
        "delivery guidance. The course leader corrected the schedule to exactly "
        "2 months, 8 weeks, 4 days per week, 32 sessions of 70 minutes, "
        "2,240 minutes = 37 hours and 20 minutes. Each unit has three "
        "consolidated core sessions and one assessed Speaking Studio.",
        "",
        "## Consolidation principles",
        "",
    ]
    lines += [f"{i}. {p}" for i, p in enumerate(DM.CONSOLIDATION_PRINCIPLES, 1)]
    lines += ["", "## Three new core session types per unit", "",
              "| Weekly slot | Original lesson slots | Retained | Merged | Adapted | Deliberately removed | Reason |",
              "|---|---|---|---|---|---|---|"]
    for slot in (1, 2, 3):
        c = DM.CORE_CONSOLIDATION[slot]
        lines.append(
            f"| Day {slot} — {c['label']} | " +
            ", ".join(f"L{n}" for n in c["original_slots"]) +
            f" | {c['retained']} | {c['merged']} | {c['adapted']} | "
            f"{c['removed']} | {c['reason']} |")
    studio = DM.STUDIO_CONSOLIDATION
    lines.append(
        f"| Day 4 — {studio['label']} | L5 | {studio['retained']} | "
        f"All eight Studios preserved | {studio['adapted']} | "
        f"{studio['removed']} | {studio['reason']} |")
    lines += ["", "## All 40 original core lessons", "",
              "| Original ID | Original lesson | Original learning outcome | "
              "Important activities | Skills | New session(s) | Disposition | Reason |",
              "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(
            f"| {r['original_id']} | {r['original_lesson']} | "
            f"{r['learning_outcome']} | {r['important_activities']} | "
            f"{r['skills']} | {r['new_sessions']} | {r['disposition']} | "
            f"{r['reason']} |")
    lines += ["", "The 40 rows cover eight units x five original core lessons. "
              "No original lesson is unaccounted for; 16 standalone core "
              "lessons were consolidated, not deleted, and all eight Studios "
              "remain assessed spoken performances.", "",
              "## Nine course completion outcomes", "",
              "| Outcome | Session types | Disposition | Reason |",
              "|---|---|---|---|"]
    for r in DM.course_outcome_traceability_rows():
        lines.append(f"| {r['outcome']} | {r['sessions']} | "
                     f"{r['disposition']} | {r['reason']} |")
    lines += ["", "## Twelve speaking abilities", "",
              "| Ability | Units | Corrected sessions | Disposition | Reason |",
              "|---|---|---|---|---|"]
    for r in DM.speaking_function_traceability_rows():
        lines.append(f"| {r['function']} | {r['units']} | {r['sessions']} | "
                     f"{r['disposition']} | {r['reason']} |")
    lines += ["", "## Eight unit outcome sets", "",
              "| Unit / theme | Observable outcomes | Sessions | Disposition | Reason |",
              "|---|---|---|---|---|"]
    for r in DM.unit_outcome_traceability_rows():
        lines.append(f"| Unit {r['unit']} — {r['theme']} | {r['outcomes']} | "
                     f"{r['sessions']} | {r['disposition']} | {r['reason']} |")
    lines += ["", "## Deliberately removed or relocated lower-priority work", "",
              "| Work | Decision | Where retained | Reason |",
              "|---|---|---|---|"]
    for row in DM.removed_work_rows():
        lines.append("| " + " | ".join(row) + " |")
    lines += ["", "## Remaining human review", "",
              "- A senior ELT reviewer must confirm that the consolidated "
              "workload, progression and spoken outcomes are achievable in "
              "four 70-minute sessions per unit.",
              "- A local cultural reviewer, assessment reviewer, rights "
              "reviewer, accessibility reviewer and print vendor must complete "
              "their respective gates before publication.",
              "- A supervised pilot must observe actual learner talk time and "
              "assessment conditions; no statistical reliability or learning "
              "gain is claimed.", ""]
    _write("master-speaking-core-lesson-traceability.md", "\n".join(lines))


def main():
    CF.validate_framework()
    SE.validate_enrichment()
    FQ.validate_final_curriculum()
    assert DM.validate_delivery_model()
    assert len(DM.traceability_rows()) == 40
    learning_outcomes()
    assessment_rubric()
    parallel_assessments()
    grammar_map()
    listening_inventory()
    listening_audit()
    claims_verification()
    implementation_pacing()
    core_lesson_traceability()
    cultural_suitability()
    student_talking_time()
    pronunciation_fluency_map()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
