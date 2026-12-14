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


def _write(name: str, text: str):
    path = ROOT / "docs" / name
    path.write_text(text.rstrip() + "\n", encoding="utf-8")
    print("DOC:", path.relative_to(ROOT))


def learning_outcomes():
    p = CF.LEVEL_PROFILE
    lines = [
        "# Master Speaking — course-level and unit-level learning outcomes",
        "",
        "> Generated from `build_master/curriculum_framework.py`. The same data "
        "is rendered into the Student Book and the Teacher's Book. This is an "
        "authored curriculum alignment, **not a certified CEFR award**.",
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
    lines += ["", f"**Pacing:** {p['pacing']}", "",
              "## Course completion outcomes (measurable)", ""]
    lines += [f"{i}. {o}" for i, o in enumerate(CF.COURSE_OUTCOMES, 1)]
    lines += ["", "## Ten-stage lesson architecture", ""]
    lines += [f"{i}. {s}" for i, s in enumerate(CF.LESSON_ARCHITECTURE, 1)]
    lines += ["", "| Lesson | Minutes | Minimum learner talk | Objective |",
              "|---|---:|---:|---|"]
    for b in CF.CHAPTER_BLUEPRINTS:
        lines.append(f"| {b['code']} — {b['name']} | {b['minutes']} | "
                     f"{b['student_talk_minutes']} | {b['objective']} |")
    lines += ["", "## Unit-level measurable speaking outcomes", ""]
    for n in range(1, 9):
        u = CF.UNIT_CURRICULUM[n]
        lines += [f"### Unit {n} — {u['theme']} ({u['band']})", "",
                  f"Original unit: {u['original_title']}.", ""]
        lines += [f"- {o}" for o in u["outcomes"]]
        lines += ["", "**Five-lesson roadmap (objective → measurable output → homework)**", "",
                  "| Lesson | Objective | Output | Homework |", "|---|---|---|---|"]
        for i, b in enumerate(CF.CHAPTER_BLUEPRINTS):
            objective = (u["lesson_objectives"][i] if i < 4
                         else "Complete the studio negotiation and the assessed "
                              "speaking performance.")
            output = (u["lesson_outputs"][i] if i < 4
                      else SE.FLUENCY_LADDER[n]["assessed"]["task"])
            homework = (u["lesson_homework"][i] if i < 4
                        else SE.STUDIO_UPGRADES[n]["homework"])
            lines.append(f"| {b['code']} | {objective} | {output} | {homework} |")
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
    lines += ["## Student progress record fields", ""]
    lines += [f"- {f}" for f in a["progress_record"]]
    lines += ["", "## Teacher feedback guidance", ""]
    lines += [f"{i}. {s}" for i, s in enumerate(a["feedback_guidance"], 1)]
    lines += ["", "## Rater consistency and fair scoring", ""]
    lines += [f"- {s}" for s in a["rater_guidance"]]
    lines += [f"- {s}" for s in SE.RUBRIC_GUIDANCE]
    lines += ["", "## Limits", "",
              "A rubric is not evidence of reliability. Moderation with a second "
              "rater, a real learner pilot and a review of recorded performances "
              "remain human review requirements. Raw totals from differently "
              "structured tasks must not be presented as gain scores.", ""]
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
        "| Master Speaking unit | Optional grammar lessons | Why it helps this "
        "speaking task | Short classroom use | Avoid |",
        "|---|---|---|---|---|",
    ]
    for n in range(1, 9):
        item = g[n]
        lessons = "; ".join(f"L{num}: {title}" for num, title in item["lessons"])
        lines.append(f"| {n} — {CF.UNIT_CURRICULUM[n]['theme']} | {lessons} | "
                     f"{item['why']} | {item['use']} | {item['avoid']} |")
    lines += ["", "## Coverage", "",
              "All 16 grammar lessons are referenced once. The references are "
              "optional: a teacher uses a brief pattern only when an observed "
              "speaking problem makes it useful. The main course remains focused "
              "on speaking performance, with no duplicated grammar explanations "
              "inside the studios.", "",
              "## Student-facing cross-references", ""]
    for n in range(1, 9):
        lines.append(f"- Unit {n}: {g[n]['student_reference']}")
    lines += ["", "## Verification", "",
              "Lesson titles were verified against `build_spec/qa.py` "
              "(`SPEC_TITLES`) and the separate Grammar Student/Teacher "
              "editions. No grammar lesson content is copied into Master "
              "Speaking.", ""]
    _write("master-speaking-grammar-integration-map.md", "\n".join(lines))


def listening_inventory():
    inv = SE.LISTENING_INVENTORY
    lines = [
        "# Master Speaking — listening-resource verification inventory",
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
        "| Unit | Resource / source | Type | Status | Transcript | Playback / "
        "question alignment | Rights | Offline alternative |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for (n, title, url, kind, statuses, transcript, playback, alignment,
         rights, offline) in SE.LISTENING_ROWS:
        resource = f"[{title}]({url})" if url else title
        lines.append(f"| {n} | {resource} | {kind} | {', '.join(statuses)} | "
                     f"{transcript} | {playback}; {alignment} | {rights} | "
                     f"{offline} |")
    lines += ["", "## Offline originals verified in this workspace", "",
              "| Unit | Original teacher-read passage | Status |", "|---:|---|---|"]
    for n, title, statuses in SE.LISTENING_OFFLINE_ROWS:
        lines.append(f"| {n} | {title} | {', '.join(statuses)} |")
    lines += ["", "The Unit 1 original script, its multiple-choice and "
              "True/False key, and the seven additional original passages with "
              "four matched questions and answers each are present in the "
              "Teacher's Book and `build_master/offline_listening.py`. "
              "Their text and answer-key presence were verified locally; this "
              "does not verify any third-party source.", "",
              "## What remains unverified", "",
              "- Live playback and regional availability of all seven "
              "publisher-hosted TED/TED-Ed pages.",
              "- Whether captions or a legally reusable transcript exist for "
              "each video, and whether the original comprehension questions "
              "accurately reflect the playable recording.",
              "- Whether every answer key in the legacy manuscript matches the "
              "current video; the Teacher's Book therefore refuses to assert "
              "unverified keys.",
              "- Reuse, reproduction, translation and commercial permissions "
              "for third-party media, stills, transcripts and brand names.",
              "- Playback of the optional PubMed research link in the Student "
              "Book and device-level behaviour of the resource index links.",
              "- Screen-reader access to third-party players and captions for "
              "learners with disabilities.", "",
              "## Required human actions before publication", "",
              "1. Open each link from the intended classroom network and "
              "confirm playback, captions and current content.",
              "2. Check each comprehension item against the playable source "
              "and correct or retire items that no longer match.",
              "3. Obtain written permission before reproducing any third-party "
              "audio, video, still or transcript; otherwise keep only the link.",
              "4. Confirm regional accessibility and provide the offline "
              "passage to any learner who cannot access the stream.",
              "5. Record the reviewer, date and evidence for each verified "
              "resource; update the status column only after that check.", ""]
    _write("master-speaking-listening-inventory.md", "\n".join(lines))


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
              "| Unit | Timed turn | Added demand | Impromptu / retell / "
              "repeat | Assessed performance |", "|---:|---|---|---|---|"]
    for n in range(1, 9):
        f = SE.FLUENCY_LADDER[n]
        lines.append(f"| {n} | {f['duration']} | {f['load']} | "
                     f"{f['impromptu'][:70]} ... | {f['assessed']['task'][:110]} ... |")
    lines += ["", "Timing grows from 30 seconds to two minutes; the final "
              "capstone is shorter but adds two unscripted questions and a "
              "repair move. Every assessed performance has stated timing, "
              "preparation, rubric criteria and observable evidence.", ""]
    _write("master-speaking-pronunciation-fluency-map.md", "\n".join(lines))


def main():
    CF.validate_framework()
    SE.validate_enrichment()
    learning_outcomes()
    assessment_rubric()
    grammar_map()
    listening_inventory()
    pronunciation_fluency_map()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
