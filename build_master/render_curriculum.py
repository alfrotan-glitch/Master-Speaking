"""Render the Master Speaking curriculum framework into both book editions.

This module owns layout helpers only. All wording lives in
``curriculum_framework.py``, ``speaking_enrichment.py`` and
``final_curriculum.py`` so the Student Book, Teacher's Book and generated
documentation stay aligned.
"""
from __future__ import annotations

import sys
from pathlib import Path

from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_framework as CF
import speaking_enrichment as SE
import final_curriculum as FQ

NAVY = RGBColor(27, 52, 76)
TEAL = RGBColor(13, 105, 110)
INK = RGBColor(38, 49, 61)
MID = RGBColor(85, 102, 119)
LIGHT = "EDF4F4"
HEADER_FILL = "1B344C"


# ---------------------------------------------------------------------------
# Layout primitives
# ---------------------------------------------------------------------------

def _outline(style, level):
    ppr = style.element.get_or_add_pPr()
    node = ppr.find(qn("w:outlineLvl"))
    if node is None:
        node = OxmlElement("w:outlineLvl")
        ppr.append(node)
    node.set(qn("w:val"), str(level))


def ensure_course_styles(doc):
    """Create consistent, semantically navigable styles in either edition."""
    styles = doc.styles
    definitions = [
        ("Course Section", "Heading 1", 16, True, NAVY, 14, 0),
        ("Course Subsection", "Heading 2", 11.5, True, TEAL, 10, 1),
        ("Course Body", "Normal", 10, False, INK, 2, None),
        ("Course Accent", "Normal", 10, True, TEAL, 4, None),
        ("Course Note", "Normal", 9, False, MID, 2, None),
    ]
    for name, base, size, bold, color, before, outline in definitions:
        try:
            styles[name]
            continue
        except KeyError:
            pass
        st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = styles[base]
        st.font.name = "Aptos"
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.color.rgb = color
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(4)
        if outline is not None:
            st.paragraph_format.keep_with_next = True
            _outline(st, outline)
    return doc


def section(doc, title, level=1, page_break=False):
    style = "Course Section" if level == 1 else "Course Subsection"
    p = doc.add_paragraph(title, style=style)
    p.paragraph_format.keep_with_next = True
    if page_break:
        p.paragraph_format.page_break_before = True
    return p


def body(doc, text, style="Course Body"):
    return doc.add_paragraph(text, style=style)


def bullets(doc, items, marker="•  "):
    for item in items:
        body(doc, marker + item)


def labelled(doc, label, text):
    p = doc.add_paragraph(style="Course Body")
    r = p.add_run(label + "  ")
    r.bold = True
    r.font.color.rgb = TEAL
    p.add_run(text)
    return p


def box(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    cell = table.cell(0, 0)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), LIGHT)
    cell._tc.get_or_add_tcPr().append(shd)
    p = cell.paragraphs[0]
    r = p.add_run(title.upper())
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = TEAL
    cell.add_paragraph(text, style="Course Body")
    return table


def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    try:
        t.style = "Table Grid"
    except (KeyError, ValueError):
        pass
    t.autofit = True
    for i, head in enumerate(headers):
        cell = t.rows[0].cells[i]
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), HEADER_FILL)
        cell._tc.get_or_add_tcPr().append(shd)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        p = cell.paragraphs[0]
        r = p.add_run(str(head))
        r.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(list(row)[:len(cells)]):
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            p = cells[i].paragraphs[0]
            r = p.add_run(str(value))
            r.font.size = Pt(8.5)
            r.font.color.rgb = INK
    if widths:
        for row in t.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Inches(width)
    doc.add_paragraph()
    return t


def numbered(doc, items):
    for i, item in enumerate(items, 1):
        body(doc, f"{i}. {item}")


# ---------------------------------------------------------------------------
# Student Book — front matter
# ---------------------------------------------------------------------------

def student_front_matter(doc):
    ensure_course_styles(doc)
    section(doc, "COURSE FRAMEWORK AND LEARNING OUTCOMES", page_break=True)
    body(doc, "Master Speaking is a practical speaking course for TOEFL House "
        "Special Speaking classes. Reading, listening and vocabulary work exist "
        "to help you speak: every lesson ends with a measurable spoken outcome, "
        "feedback and a second attempt.")

    section(doc, "Who this course is for", 2)
    labelled(doc, "Recommended entry level", CF.LEVEL_PROFILE["recommended_entry"])
    labelled(doc, "Prerequisite skills", " ")
    bullets(doc, CF.LEVEL_PROFILE["prerequisites"])
    labelled(doc, "Target exit level", CF.LEVEL_PROFILE["target_exit"])
    labelled(doc, "Level and progression", CF.LEVEL_PROFILE["cefr_rationale"])
    table(doc, ["Course band", "Level focus", "What changes in your speaking"],
          [[band, focus, detail] for band, focus, detail in
           CF.LEVEL_PROFILE["progression_bands"]], [1.1, 1.4, 4.1])
    labelled(doc, "Placement", CF.LEVEL_PROFILE["placement"]["task"])
    body(doc, "Placement is a teaching decision, not a public label, a CEFR "
        "certificate or a TOEFL score. Your teacher records a starting snapshot "
        "so that later progress can be discussed with evidence.", "Course Note")

    section(doc, "What you will be able to do by the end of the course", 2)
    numbered(doc, CF.COURSE_OUTCOMES)

    section(doc, "How each unit is built", 2)
    body(doc, "Each of the eight thematic units keeps its original four chapters "
        "and the authored Speaking Studio. The Teacher's Book schedules five "
        "60-minute lessons plus one separate 60-minute assessed Studio per unit: "
        "40 lessons and eight Studios in total. A ten-stage framework runs "
        "through all six sessions; the amount of reading, listening or "
        "pronunciation changes with the purpose of the session. The fifth "
        "lesson prepares the Studio; the sixth session assesses, gives feedback "
        "and repeats one improved performance.")
    table(doc, ["Stage", "Purpose in speaking lessons"],
          [[name, purpose] for name, purpose in zip(
              CF.LESSON_ARCHITECTURE,
              [
                  "Start with a short, low-risk spoken turn.",
                  "Choose phrases you can actually say in the task.",
                  "Hear a model and notice how the message is built.",
                  "Practise stress, rhythm and intelligibility for this unit.",
                  "Build a short accurate answer with a clear frame.",
                  "Repeat the answer longer, with less preparation.",
                  "Negotiate, question and repair with other learners.",
                  "Respond to an unexpected question or condition.",
                  "Give a short structured talk and get criterion-based feedback.",
                  "Record one improvement and transfer it outside class.",
              ])], [2.0, 4.6])
    body(doc, "Lesson plans in the Teacher's Book protect at least 60% planned "
        "student talking time in all 48 sessions. A lesson is not successful "
        "because the class finished a reading; it is successful because every "
        "learner spoke, responded, asked a follow-up question and improved one "
        "attempt. Classroom observation is still needed to verify delivery.")
    labelled(doc, "Recommended pacing", CF.LEVEL_PROFILE["pacing"])

    section(doc, "Unit outcomes at a glance", 2)
    rows = []
    for n in range(1, 9):
        u = CF.UNIT_CURRICULUM[n]
        rows.append([f"Unit {n}\n{u['theme']}", u["band"],
                     u["outcomes"][0], u["outcomes"][-1]])
    table(doc, ["Unit / theme", "Band", "First measurable outcome",
                "Delivery / assessment outcome"], rows, [1.3, 1.2, 2.2, 2.0])
    body(doc, "The full set of four observable outcomes for each unit is printed "
        "at the start of that unit's learning framework.", "Course Note")

    section(doc, "Pronunciation and intelligibility", 2)
    body(doc, SE.PRONUNCIATION_POLICY)
    table(doc, ["Feature", "Taught and recycled in"],
          [[feature, units] for feature, units in SE.PRONUNCIATION_SCOPE],
          [3.1, 3.5])
    body(doc, "Every unit contains a practical seven-part workshop: short "
        "explanation, examples, teacher modeling, controlled repetition, guided "
        "practice, communicative application, and self- or peer feedback.")

    section(doc, "Fluency progression", 2)
    rows = []
    for n in range(1, 9):
        f = SE.FLUENCY_LADDER[n]
        rows.append([f"Unit {n}", f["duration"], f["load"],
                     f["assessed"]["task"][:120] + " ..."])
    table(doc, ["Unit", "Timed turn", "Added demand", "Assessed performance"],
          rows, [0.8, 1.5, 2.0, 2.4])
    body(doc, "Timing increases from a 30-second answer to a two-minute "
        "structured turn. The final capstone is shorter but harder because it "
        "includes two unscripted questions and a repair move.", "Course Note")

    section(doc, "Baseline speaking assessment", 2)
    a = SE.ASSESSMENT_SYSTEM["baseline"]
    labelled(doc, "When", a["when"])
    labelled(doc, "Task", a["task"])
    labelled(doc, "Timing", a["timing"])
    body(doc, "Your teacher records six criterion levels and one priority action. "
        "This is a starting snapshot, not a pass/fail test or a public label.")

    section(doc, "Respectful participation", 2)
    box(doc, "Your choice", SE.NON_DISCLOSURE_RULE)
    body(doc, "International perspectives are included so that you can evaluate "
        "them, not so that you must agree with them or compare private "
        "experiences. Your teacher will offer fictional role cards for sensitive "
        "topics.", "Course Note")

    section(doc, "Optional grammar support", 2)
    body(doc, "Grammar for Special Speaking is a separate course. It is not "
        "merged into this book. If a language pattern would help a speaking "
        "task, your teacher may refer to one short pattern from it. The "
        "reference below is optional and never a substitute for speaking.")
    for n in range(1, 9):
        body(doc, f"Unit {n} — {SE.GRAMMAR_INTEGRATION[n]['student_reference']} "
            f"{SE.GRAMMAR_INTEGRATION[n]['why']}")


# ---------------------------------------------------------------------------
# Student Book — back matter
# ---------------------------------------------------------------------------

def student_back_matter(doc):
    ensure_course_styles(doc)
    section(doc, "SPEAKING ASSESSMENT SYSTEM", page_break=True)
    body(doc, "Six criteria are used for the baseline, every unit performance, "
        "the mid-course check and the final assessment. Score each criterion "
        "from 1 to 4; the total is out of 24. Your teacher records evidence, "
        "not a general impression.")
    for criterion in SE.RUBRIC:
        section(doc, criterion["name"], 2)
        body(doc, criterion["focus"], "Course Note")
        for level in (4, 3, 2, 1):
            body(doc, f"{level} — {criterion['levels'][level]}")
    section(doc, "What the rubric does not assess", 2)
    bullets(doc, SE.RUBRIC_GUIDANCE)
    body(doc, "A strong regional accent can receive the highest pronunciation "
        "level. The question is whether a listener can understand and respond.",
        "Course Accent")

    section(doc, "Assessment points through the course", 2)
    rows = []
    for key in ("baseline", "unit", "mid", "final"):
        a = SE.ASSESSMENT_SYSTEM[key]
        rows.append([key.title(), a["when"], a["task"], a["timing"]])
    table(doc, ["Assessment", "When", "Task", "Timing / preparation"],
          rows, [0.9, 1.2, 3.3, 1.3])
    section(doc, "How feedback works", 2)
    numbered(doc, SE.ASSESSMENT_SYSTEM["feedback_guidance"])
    body(doc, "After feedback, repeat the same communicative task with a new "
        "partner. Improvement is visible in the second attempt, not in a list "
        "of corrected sentences.", "Course Note")

    section(doc, "STUDENT PROGRESS RECORD", page_break=True)
    body(doc, "Complete one row after each assessed performance. Use criterion "
        "levels, one observable strength and one next action. Keep this record "
        "with your recordings so you can compare evidence over time.")
    header = ["Assessment", "Date / prompt / time", "F  V  G  P  I  T  /4",
              "Observed strength", "Next speaking action"]
    blank = ["________________", "________________", "________________",
             "________________"]
    table(doc, header, [
        ["Baseline"] + blank,
        *[[f"Unit {n}"] + blank for n in range(1, 9)],
        ["Mid-course"] + blank,
        ["Final"] + blank,
    ], [0.9, 1.5, 1.2, 1.5, 1.5])
    body(doc, "F = Fluency and coherence · V = Vocabulary · G = Grammatical "
        "control · P = Pronunciation and intelligibility · I = Interaction · "
        "T = Task achievement.", "Course Note")
    section(doc, "Self-check after each unit", 2)
    for item in ("Today I improved my ability to ... by ...",
                 "One question I asked that changed the conversation: ...",
                 "One pronunciation feature that helped my listener: ...",
                 "One next action for a real conversation: ..."):
        body(doc, item + " _______________________________________________")

    section(doc, "FINAL SPEAKING ASSESSMENT", page_break=True)
    final = SE.ASSESSMENT_SYSTEM["final"]
    labelled(doc, "Task", final["task"])
    labelled(doc, "Timing and preparation", final["timing"])
    labelled(doc, "Scoring", final["scoring"])
    labelled(doc, "Record", final["record"])
    body(doc, "Choose a question from any unit. You may use a fictional or "
        "third-person example. Keywords are allowed; a full script is not. "
        "Your teacher will ask two unscripted follow-up questions. If a listener "
        "signals a problem, clarify or rephrase rather than pretending.")
    section(doc, "Final learner reflection", 2)
    for prompt in ("Compared with my baseline, one criterion that changed is ... "
                   "because ...",
                   "The most useful interaction strategy I now use is ...",
                   "One intelligibility feature I will keep practising is ...",
                   "In my next real-life English conversation I will ..."):
        body(doc, prompt + " _______________________________________________")

    section(doc, "LISTENING RESOURCE STATUS", page_break=True)
    inv = SE.LISTENING_INVENTORY
    body(doc, inv["policy"])
    body(doc, inv["environment"], "Course Note")
    rows = []
    for (n, title, url, kind, statuses, transcript, playback, alignment,
         rights, offline) in SE.LISTENING_ROWS:
        rows.append([f"Unit {n}", ", ".join(statuses),
                     "Yes — original script" if n == 1 else offline,
                     playback])
    table(doc, ["Unit", "Status", "Offline alternative", "Playback / alignment"],
          rows, [0.7, 1.7, 2.2, 2.1])
    body(doc, "Status vocabulary: Verified · Needs replacement · Needs "
        "transcript · Needs permission review · Offline-ready. No external "
        "recording, caption, transcript or licence is claimed as verified in "
        "this edition.", "Course Note")
    body(doc, "For every unit, an original teacher-read passage with matched "
        "questions and answers is available offline. If a video cannot be "
        "played, your teacher will use that passage and will not grade you on "
        "content you could not hear.")
    section(doc, "Printed publisher addresses", 2)
    body(doc, "In a printed or non-clickable copy, type the address below into "
        "a browser. These are third-party addresses for reference only; they "
        "are not verified playback, caption, transcript or reuse permission.",
        "Course Note")
    for (n, title, url, kind, statuses, transcript, playback, alignment,
         rights, offline) in SE.LISTENING_ROWS:
        if url:
            body(doc, f"Unit {n}  |  {url}", "Course Note")


# ---------------------------------------------------------------------------
# Student Book — per-unit additions
# ---------------------------------------------------------------------------

def student_unit_frame(doc, unit):
    """Insert before the Speaking Studio: outcomes and a five-lesson roadmap."""
    ensure_course_styles(doc)
    u = CF.UNIT_CURRICULUM[unit]
    section(doc, f"UNIT {unit} LEARNING FRAMEWORK  |  {u['theme'].upper()}",
            page_break=True)
    box(doc, "Level band and original theme",
        f"{u['band']} · Original unit: {u['original_title']}")
    section(doc, "Measurable speaking outcomes", 2)
    bullets(doc, u["outcomes"])
    section(doc, "Interaction focus in this unit", 2)
    body(doc, ", ".join(CF.SPEAKING_FUNCTIONS[i - 1]
                        for i in CF.FUNCTION_COVERAGE[unit]) + ".")
    section(doc, "Five lessons plus one assessed Studio", 2)
    rows = []
    for i, blueprint in enumerate(CF.CHAPTER_BLUEPRINTS):
        chapter = blueprint["code"]
        if chapter == "Speaking Studio":
            objective = SE.STUDIO_UPGRADES[unit]["criteria"][0]
        else:
            objective = u["lesson_objectives"][i]
        rows.append([
            f"{blueprint['lesson_label']}\n{blueprint['minutes']} min\n≥ {blueprint['student_talk_minutes']} min student talk",
            objective + "  Measurable output: " + u["lesson_outputs"][i]
            if i < 4 else objective,
            u["lesson_homework"][i] if i < 4
            else SE.STUDIO_UPGRADES[unit]["homework"],
        ])
    studio = CF.STUDIO_SESSION_BLUEPRINT
    rows.append([
        f"Studio session\n{studio['minutes']} min\n≥ {studio['student_talk_minutes']} min student talk",
        "Assessed performance: " + SE.FLUENCY_LADDER[unit]["assessed"]["task"],
        SE.STUDIO_UPGRADES[unit]["homework"],
    ])
    table(doc, ["Session", "Objective and measurable spoken output", "Homework / transfer"],
          rows, [1.35, 3.5, 1.85])
    section(doc, "Language model for this unit", 2)
    numbered(doc, u["lesson_examples"])
    labelled(doc, "Optional grammar support",
             SE.GRAMMAR_INTEGRATION[unit]["student_reference"] + " " +
             SE.GRAMMAR_INTEGRATION[unit]["use"])
    body(doc, "Reading and listening in this unit are input for speaking. If a "
        "task takes time away from speaking, shorten the reading rather than "
        "removing the spoken output, feedback or second attempt.", "Course Note")


def studio_preparation_block(doc, unit):
    ensure_course_styles(doc)
    up = SE.STUDIO_UPGRADES[unit]
    section(doc, "Preparation — notes only", 2)
    body(doc, up["prep"] + " A full script is not allowed: the studio assesses "
        "communication, not reading aloud.")
    section(doc, "Follow-up questions", 2)
    bullets(doc, up["followups"])
    body(doc, "Ask at least two of these, or two of your own, during the role "
        "play. A genuine follow-up question responds to something your partner "
        "actually said.", "Course Note")


def studio_interaction_block(doc, unit):
    ensure_course_styles(doc)
    up = SE.STUDIO_UPGRADES[unit]
    section(doc, "Unscripted twist card — second attempt only", 2)
    body(doc, up["twist"])
    body(doc, "Cover this card during attempt 1. Your teacher may give you the "
        "same information after the first attempt, or a new condition. Respond "
        "in English without restarting a prepared dialogue; the goal is a "
        "spontaneous adjustment, not a memorised line.", "Course Note")
    section(doc, "Feedback criteria for this studio", 2)
    numbered(doc, up["criteria"])
    section(doc, "Support and extension", 2)
    labelled(doc, "If you want more support", up["support"])
    labelled(doc, "If you want a harder challenge", up["extension"])
    section(doc, "Reflection and homework", 2)
    labelled(doc, "Reflect", up["reflection"])
    labelled(doc, "Take it further", up["homework"])


def pronunciation_workshop(doc, unit):
    ensure_course_styles(doc)
    w = SE.PRONUNCIATION_WORKSHOPS[unit]
    section(doc, f"PRONUNCIATION WORKSHOP {unit}  |  {w['title']}")
    box(doc, "Focus", ", ".join(w["focus"]) + ". " + SE.PRONUNCIATION_POLICY)
    section(doc, "1. Short explanation", 2)
    body(doc, w["explanation"])
    section(doc, "2. Examples", 2)
    bullets(doc, w["examples"], marker="–  ")
    section(doc, "3. Teacher modeling", 2)
    body(doc, w["teacher_model"])
    section(doc, "4. Controlled repetition", 2)
    bullets(doc, w["controlled"], marker="–  ")
    section(doc, "5. Guided practice", 2)
    body(doc, w["guided"])
    section(doc, "6. Communicative speaking application", 2)
    body(doc, w["communicative"])
    section(doc, "7. Self-correction or peer feedback", 2)
    body(doc, w["feedback"])


def fluency_block(doc, unit):
    ensure_course_styles(doc)
    f = SE.FLUENCY_LADDER[unit]
    section(doc, f"FLUENCY DEVELOPMENT {unit}  |  {f['duration']}")
    box(doc, "Progressive demand", f["load"])
    labelled(doc, "Timed speaking", f["timed"])
    labelled(doc, "Impromptu speaking", f["impromptu"])
    labelled(doc, "Picture or situation description", f["description"])
    section(doc, "Follow-up question practice", 2)
    bullets(doc, f["followups"])
    labelled(doc, "Retelling and summarising", f["retell"])
    labelled(doc, "Repeat-and-improve", f["repeat"])
    labelled(doc, "Pair conversation simulation", f["simulation"])
    labelled(doc, "Short individual presentation", f["presentation"])
    section(doc, "ASSESSED SPEAKING PERFORMANCE", 2)
    a = f["assessed"]
    labelled(doc, "Task", a["task"])
    labelled(doc, "Timing and preparation", a["time"])
    labelled(doc, "Rubric criteria", ", ".join(a["criteria"]))
    labelled(doc, "Observable evidence", a["evidence"])
    body(doc, "Your teacher scores this performance and records one strength "
        "and one next action on the Student Progress Record. Repeat the task "
        "after feedback whenever time allows.", "Course Note")


# ---------------------------------------------------------------------------
# Teacher's Book — course-level front matter
# ---------------------------------------------------------------------------

def teacher_front_matter(doc):
    ensure_course_styles(doc)
    section(doc, "COURSE OVERVIEW, LEVEL AND PLACEMENT")
    labelled(doc, "Recommended entry level", CF.LEVEL_PROFILE["recommended_entry"])
    section(doc, "Evidence for the level decision", 2)
    bullets(doc, CF.LEVEL_PROFILE["entry_evidence"])
    labelled(doc, "Target exit level", CF.LEVEL_PROFILE["target_exit"])
    labelled(doc, "CEFR rationale", CF.LEVEL_PROFILE["cefr_rationale"])
    section(doc, "Prerequisite skills", 2)
    bullets(doc, CF.LEVEL_PROFILE["prerequisites"])
    section(doc, "Progression across the course", 2)
    table(doc, ["Units", "Band", "Observable change"],
          [[b, f, d] for b, f, d in CF.LEVEL_PROFILE["progression_bands"]],
          [1.1, 1.5, 4.0])
    section(doc, "Placement guidance", 2)
    for key in ("when", "task", "decision", "recording", "caution"):
        labelled(doc, key.title(), CF.LEVEL_PROFILE["placement"][key])
    section(doc, "Recommended course pacing", 2)
    body(doc, CF.LEVEL_PROFILE["pacing"])
    section(doc, "Classroom management for speaking time", 2)
    bullets(doc, CF.LEVEL_PROFILE["classroom_management"])

    section(doc, "COURSE AND UNIT LEARNING OUTCOMES", page_break=True)
    section(doc, "Course completion outcomes", 2)
    numbered(doc, CF.COURSE_OUTCOMES)
    section(doc, "Unit outcomes (observable and assessable)", 2)
    for n in range(1, 9):
        u = CF.UNIT_CURRICULUM[n]
        section(doc, f"Unit {n} — {u['theme']} ({u['band']})", 2)
        bullets(doc, u["outcomes"])
    section(doc, "Interaction-skill coverage", 2)
    rows = []
    for n in range(1, 9):
        rows.append([f"Unit {n}", ", ".join(CF.SPEAKING_FUNCTIONS[i - 1]
                                           for i in CF.FUNCTION_COVERAGE[n])])
    table(doc, ["Unit", "Explicitly taught, practised and assessed"],
          rows, [0.8, 5.8])
    body(doc, "Every one of the twelve speaking abilities appears in at least "
        "three units. Coverage is a planning claim about the authored tasks, "
        "not evidence of learner mastery.", "Course Note")

    section(doc, "LESSON ARCHITECTURE AND TIMING", page_break=True)
    body(doc, "The ten-stage architecture below is a framework, not a rigid "
        "template. Each of the five lessons and each separate assessed Studio "
        "per unit has its own objective, materials, preparation, procedure, "
        "teacher language, expected output, pair/group organization, "
        "difficulties, correction, differentiation, assessment, homework and "
        "transfer in the 48 session plans that follow.")
    for blueprint in [*CF.CHAPTER_BLUEPRINTS, CF.STUDIO_SESSION_BLUEPRINT]:
        section(doc, f"{blueprint['lesson_label']} — {blueprint['name']} "
                f"({blueprint['minutes']} min; ≥ {blueprint['student_talk_minutes']} "
                f"min learner talk)", 2)
        labelled(doc, "Learning objective", blueprint["objective"])
        labelled(doc, "Materials", blueprint["materials"])
        labelled(doc, "Preparation", blueprint["preparation"])
        labelled(doc, "Pair/group organization", blueprint["grouping"])
        table(doc, ["Stage", "Min", "Suggested teacher language", "Expected output"],
              [[s[0], str(s[1]), s[2], s[3]] for s in blueprint["stages"]],
              [1.3, 0.4, 3.1, 1.8])
        labelled(doc, "Common learner difficulties", blueprint["difficulty"])
        labelled(doc, "Correction strategy", blueprint["correction"])
        labelled(doc, "Support for weaker learners", blueprint["support"])
        labelled(doc, "Extension for stronger learners", blueprint["extension"])
        labelled(doc, "Assessment guidance", blueprint["assessment"])
        labelled(doc, "Homework", blueprint["homework"])

    section(doc, "SPEAKING ASSESSMENT SYSTEM", page_break=True)
    body(doc, "Use one analytic rubric for the whole course: six criteria, four "
        "performance levels each, total /24. Score evidence you can observe; "
        "do not score accent identity, personality or length for its own sake.")
    for criterion in SE.RUBRIC:
        section(doc, criterion["name"], 2)
        body(doc, criterion["focus"], "Course Note")
        for level in (4, 3, 2, 1):
            body(doc, f"{level} — {criterion['levels'][level]}")
    section(doc, "Assessment blueprint", 2)
    rows = []
    for key in ("baseline", "unit", "mid", "final"):
        a = SE.ASSESSMENT_SYSTEM[key]
        rows.append([key.title(), a["when"], a["timing"], a["scoring"],
                     a["record"]])
    table(doc, ["Point", "When", "Timing", "Scoring", "Record"],
          rows, [0.7, 1.0, 1.3, 2.0, 1.7])
    section(doc, "Progress tracking", 2)
    body(doc, "Keep one Student Progress Record per learner with the following "
        "fields. The Student Book contains a writable copy.")
    bullets(doc, SE.ASSESSMENT_SYSTEM["progress_record"])
    section(doc, "Teacher feedback guidance", 2)
    numbered(doc, SE.ASSESSMENT_SYSTEM["feedback_guidance"])
    section(doc, "Rater consistency and fair scoring", 2)
    bullets(doc, SE.ASSESSMENT_SYSTEM["rater_guidance"])
    bullets(doc, SE.RUBRIC_GUIDANCE)
    section(doc, "Final course assessment", 2)
    f = SE.ASSESSMENT_SYSTEM["final"]
    labelled(doc, "Task", f["task"])
    labelled(doc, "Timing", f["timing"])
    labelled(doc, "Scoring", f["scoring"])
    body(doc, "A passing automated build is not evidence of learning. Record "
        "criterion-level evidence, compare with the baseline cautiously, and "
        "keep the recording or observation sheet for moderation.", "Course Note")

    section(doc, "PRONUNCIATION AND FLUENCY PROGRESSION", page_break=True)
    body(doc, SE.PRONUNCIATION_POLICY)
    table(doc, ["Feature", "Units"],
          [[feature, units] for feature, units in SE.PRONUNCIATION_SCOPE],
          [3.0, 3.6])
    body(doc, "Each workshop has seven parts: " + ", ".join(SE.WORKSHOP_PARTS) + ".")
    section(doc, "Workshop teacher notes", 2)
    for n in range(1, 9):
        w = SE.PRONUNCIATION_WORKSHOPS[n]
        labelled(doc, f"Unit {n} — {w['title']}", w["teacher_notes"])
    section(doc, "Fluency ladder and assessed performances", 2)
    rows = []
    for n in range(1, 9):
        f = SE.FLUENCY_LADDER[n]
        rows.append([f"Unit {n}", f["duration"], f["load"],
                     f["assessed"]["time"]])
    table(doc, ["Unit", "Timed turn", "Added demand", "Assessed conditions"],
          rows, [0.7, 1.5, 2.6, 1.8])

    section(doc, "LISTENING RESOURCE INVENTORY", page_break=True)
    inv = SE.LISTENING_INVENTORY
    body(doc, inv["policy"])
    body(doc, inv["environment"], "Course Note")
    body(doc, "Status vocabulary: " + " · ".join(inv["status_vocabulary"]) + ".",
         "Course Note")
    rows = []
    for (n, title, url, kind, statuses, transcript, playback, alignment,
         rights, offline) in SE.LISTENING_ROWS:
        rows.append([str(n), title[:70], ", ".join(statuses), transcript,
                     playback, offline])
    table(doc, ["Unit", "Resource", "Status", "Transcript", "Playback / alignment",
                "Offline alternative"], rows,
          [0.4, 1.5, 1.2, 1.1, 1.1, 1.3])
    body(doc, "Seven original teacher-read passages (Units 2–8) and the Unit 1 "
        "script are verified locally for text and matched answer keys. No "
        "third-party playback, caption, transcript or reuse permission is "
        "claimed as verified.", "Course Note")

    section(doc, "GRAMMAR INTEGRATION MAP", page_break=True)
    body(doc, SE.GRAMMAR_INTEGRATION["principle"])
    rows = []
    for n in range(1, 9):
        g = SE.GRAMMAR_INTEGRATION[n]
        lessons = "; ".join(f"L{num}: {title}" for num, title in g["lessons"])
        rows.append([str(n), lessons, g["why"], g["use"], g["avoid"]])
    table(doc, ["Unit", "Optional grammar lessons", "Why", "Classroom use",
                "Avoid"], rows, [0.4, 1.7, 1.6, 1.5, 1.4])
    body(doc, "This map is a cross-reference, not a merged course or a second "
        "syllabus. Student-facing cross-references are printed in each unit's "
        "learning framework.", "Course Note")

    section(doc, "CULTURAL AND CONTEXTUAL GUIDANCE", page_break=True)
    box(doc, "Non-disclosure rule (also in the Student Book)",
        SE.NON_DISCLOSURE_RULE)
    bullets(doc, SE.CULTURAL_TEACHER_GUIDANCE)
    body(doc, "Keep international perspectives as material for evaluation. "
        "Do not remove them, and do not present any single cultural arrangement "
        "as the norm learners must describe or defend.", "Course Note")
    doc.add_page_break()


# ---------------------------------------------------------------------------
# Teacher's Book — per-unit lesson plans and studio guidance
# ---------------------------------------------------------------------------

def teacher_unit_plans(doc, unit):
    ensure_course_styles(doc)
    u = CF.UNIT_CURRICULUM[unit]
    section(doc, f"UNIT {unit} | LESSON PLANS AND TEACHING PROCEDURE")
    box(doc, "Unit speaking outcome", u["outcomes"][0])
    for i, blueprint in enumerate(CF.CHAPTER_BLUEPRINTS):
        section(doc, f"{blueprint['lesson_label']} — {blueprint['name']} "
                f"({blueprint['minutes']} minutes)", 2)
        labelled(doc, "Learning objective",
                 u["lesson_objectives"][i] if i < 4
                 else "Prepare the studio negotiation, the unscripted twist and "
                      "the assessed speaking performance without rehearsing a script.")
        labelled(doc, "Time allocation",
                 f"{blueprint['minutes']} minutes total; at least "
                 f"{blueprint['student_talk_minutes']} minutes of learner "
                 f"talking time. Teacher modeling is limited to short turns.")
        labelled(doc, "Required materials", blueprint["materials"])
        labelled(doc, "Preparation", blueprint["preparation"])
        labelled(doc, "Pair/group organization", blueprint["grouping"])
        if i < 4:
            labelled(doc, "Unit-specific example", u["lesson_examples"][i])
        table(doc, ["Stage", "Min", "Suggested teacher language",
                    "Expected student output"],
              [[s[0], str(s[1]), s[2], s[3]] for s in blueprint["stages"]],
              [1.3, 0.4, 3.1, 1.8])
        labelled(doc, "Expected measurable output",
                 u["lesson_outputs"][i] if i < 4
                 else SE.FLUENCY_LADDER[unit]["assessed"]["task"])
        labelled(doc, "Common learner difficulties", blueprint["difficulty"])
        labelled(doc, "Correction strategies", blueprint["correction"])
        labelled(doc, "Differentiation — support", blueprint["support"])
        labelled(doc, "Differentiation — extension", blueprint["extension"])
        labelled(doc, "Assessment guidance", blueprint["assessment"])
        labelled(doc, "Homework instructions",
                 u["lesson_homework"][i] if i < 4
                 else SE.STUDIO_UPGRADES[unit]["homework"])

    studio = CF.STUDIO_SESSION_BLUEPRINT
    section(doc, f"Studio session — {studio['name']} "
            f"({studio['minutes']} minutes)", 2)
    labelled(doc, "Learning objective", studio["objective"])
    labelled(doc, "Time allocation",
             f"{studio['minutes']} minutes total; at least "
             f"{studio['student_talk_minutes']} minutes of learner talking "
             "time. Teacher modeling is limited to short turns.")
    labelled(doc, "Required materials", studio["materials"])
    labelled(doc, "Preparation", studio["preparation"])
    labelled(doc, "Pair/group organization", studio["grouping"])
    labelled(doc, "Unit-specific example", u["lesson_examples"][0])
    table(doc, ["Stage", "Min", "Suggested teacher language",
                "Expected student output"],
          [[s[0], str(s[1]), s[2], s[3]] for s in studio["stages"]],
          [1.3, 0.4, 3.1, 1.8])
    labelled(doc, "Expected measurable output",
             SE.FLUENCY_LADDER[unit]["assessed"]["task"])
    labelled(doc, "Common learner difficulties", studio["difficulty"])
    labelled(doc, "Correction strategies", studio["correction"])
    labelled(doc, "Differentiation — support", studio["support"])
    labelled(doc, "Differentiation — extension", studio["extension"])
    labelled(doc, "Assessment guidance", studio["assessment"])
    labelled(doc, "Homework instructions",
             SE.STUDIO_UPGRADES[unit]["homework"])

    section(doc, f"Unit {unit} pronunciation workshop — teacher notes", 2)
    w = SE.PRONUNCIATION_WORKSHOPS[unit]
    labelled(doc, "Focus", ", ".join(w["focus"]))
    labelled(doc, "Modeling", w["teacher_model"])
    labelled(doc, "Correction and differentiation", w["teacher_notes"])
    section(doc, f"Unit {unit} Speaking Studio — teacher guidance", 2)
    up = SE.STUDIO_UPGRADES[unit]
    labelled(doc, "Practical communication objective", u["outcomes"][0])
    labelled(doc, "Materials", up["materials"])
    labelled(doc, "Preparation time", up["prep"])
    numbered(doc, up["teacher_steps"])
    labelled(doc, "Follow-up questions", "; ".join(up["followups"]))
    labelled(doc, "Unscripted twist", up["twist"])
    labelled(doc, "Feedback criteria", " / ".join(up["criteria"]))
    labelled(doc, "Support for weaker learners", up["support"])
    labelled(doc, "Extension for stronger learners", up["extension"])
    labelled(doc, "Measurable outcome", SE.FLUENCY_LADDER[unit]["assessed"]["task"])
    labelled(doc, "Assessment evidence",
             SE.FLUENCY_LADDER[unit]["assessed"]["evidence"])
    labelled(doc, "Reflection and homework", up["reflection"] + " " + up["homework"])
    doc.add_page_break()


def student_final_qa_appendix(doc):
    """Final QA sections shared with the generated documentation."""
    ensure_course_styles(doc)
    section(doc, "PARALLEL BASELINE AND FINAL FORMS", page_break=True)
    body(doc, FQ.PARALLEL_FORMS["principle"])
    labelled(doc, "Administration conditions", FQ.PARALLEL_FORMS["conditions"])
    for form in FQ.PARALLEL_FORMS["forms"]:
        section(doc, f"{form['form']} — {form['when']}", 2)
        labelled(doc, "Prompt", form["prompt"])
        labelled(doc, "Examiner follow-up", form["examiner_followup"])
        labelled(doc, "Required moves", form["required_moves"])
    section(doc, "Why the forms are comparable", 2)
    table(doc, FQ.PARALLEL_FORMS["equivalence"][0],
          FQ.PARALLEL_FORMS["equivalence"][1:], [1.1, 1.8, 1.8, 2.0])
    body(doc, FQ.PARALLEL_FORMS["capstone"], "Course Note")
    body(doc, "The six criteria, four levels and /24 total are an internal "
        "criterion-referenced record. They are not an official CEFR level, a "
        "TOEFL score, a certification, or proof of statistical reliability.",
        "Course Note")

    section(doc, "IMPLEMENTATION AND PACING", page_break=True)
    body(doc, FQ.IMPLEMENTATION["institutional_evidence"])
    body(doc, FQ.IMPLEMENTATION["structure"])
    table(doc, ["Scenario", "Frequency", "Session length", "Duration", "Pattern"],
          [[s["name"], s["frequency"], s["length"], s["duration"], s["pattern"]]
           for s in FQ.IMPLEMENTATION["scenarios"]], [1.0, 1.0, 1.0, 1.5, 2.2])
    section(doc, "Essential speaking work", 2)
    bullets(doc, FQ.IMPLEMENTATION["essential"])
    section(doc, "Optional extensions only", 2)
    bullets(doc, FQ.IMPLEMENTATION["optional"])
    section(doc, "Teacher decisions for different class speeds", 2)
    numbered(doc, FQ.IMPLEMENTATION["decision_rules"])

    section(doc, "RESEARCH AND CLAIMS NOTES", page_break=True)
    body(doc, "The reading passages, role cards and offline listening scripts "
        "are teaching texts. Fictional names, budgets, percentages and future "
        "scenarios are invented for discussion; they are not research findings "
        "or claims about Afghanistan or any other real community.")
    for source in FQ.RESEARCH_SOURCES:
        section(doc, f"{source['id']} — {source['citation']}", 2)
        labelled(doc, "DOI", source["doi"])
        labelled(doc, "Accessible record", source["url"])
        labelled(doc, "Supports", source["supports"])
        labelled(doc, "Limitation", source["limits"])
    section(doc, "Claim decisions", 2)
    table(doc, ["ID", "Location / kind", "Decision", "Status"],
          [[c["id"], c["location"] + " — " + c["kind"], c["action"], c["status"]]
           for c in FQ.CLAIMS], [0.5, 2.0, 2.7, 1.5])
    body(doc, "Use the source's author, date and DOI or stable record when "
        "presenting a factual claim. An unnamed 'experts say' frame is not "
        "evidence. A machine-assisted editorial pass checked these claims; a "
        "subject specialist should confirm the final wording before publication.",
        "Course Note")

    section(doc, "EDITORIAL AND CULTURAL USE NOTES", page_break=True)
    body(doc, FQ.EDITORIAL_STYLE)
    box(doc, "Your choice", SE.NON_DISCLOSURE_RULE)
    bullets(doc, FQ.CULTURAL_TEACHER_RULES)
    body(doc, "Automated checks cover spelling consistency, residual obsolete "
        "wording, source markers, parallel-form conditions, answer keys and "
        "cross-format structure. They cannot replace a senior human line edit, "
        "local cultural review, phonetics review, assessment validation, "
        "rights clearance, device accessibility testing or a supervised pilot.",
        "Course Note")


def teacher_final_qa_sections(doc):
    """Practical final-QA instrument sections for the Teacher's Book."""
    ensure_course_styles(doc)
    section(doc, "IMPLEMENTATION, PLACEMENT AND PACING", page_break=True)
    body(doc, FQ.IMPLEMENTATION["institutional_evidence"])
    body(doc, FQ.IMPLEMENTATION["structure"])
    table(doc, ["Scenario", "Frequency", "Length", "Duration", "Adjustment"],
          [[s["name"], s["frequency"], s["length"], s["duration"], s["adjustment"]]
           for s in FQ.IMPLEMENTATION["scenarios"]], [1.0, 1.0, 1.0, 1.5, 2.2])
    section(doc, "Essential work that must never be cut", 2)
    bullets(doc, FQ.IMPLEMENTATION["essential"])
    section(doc, "Optional extensions", 2)
    bullets(doc, FQ.IMPLEMENTATION["optional"])
    section(doc, "Placement and progression decisions", 2)
    for key in ("when", "task", "decision", "recording", "caution"):
        labelled(doc, key.title(), CF.LEVEL_PROFILE["placement"][key])
    numbered(doc, FQ.IMPLEMENTATION["decision_rules"])
    body(doc, "CEFR labels are a transparent planning reference only. No "
        "official CEFR certificate, TOEFL score or fixed ability group is "
        "created by this course.", "Course Note")

    section(doc, "PARALLEL ASSESSMENT FORMS AND MODERATION", page_break=True)
    body(doc, FQ.PARALLEL_FORMS["principle"])
    labelled(doc, "Administration conditions", FQ.PARALLEL_FORMS["conditions"])
    for form in FQ.PARALLEL_FORMS["forms"]:
        section(doc, f"{form['form']} — {form['when']}", 2)
        labelled(doc, "Prompt", form["prompt"])
        labelled(doc, "Examiner follow-up", form["examiner_followup"])
        labelled(doc, "Required moves", form["required_moves"])
    table(doc, FQ.PARALLEL_FORMS["equivalence"][0],
          FQ.PARALLEL_FORMS["equivalence"][1:], [1.1, 1.8, 1.8, 2.0])
    body(doc, FQ.PARALLEL_FORMS["capstone"], "Course Note")
    section(doc, "Scoring instructions", 2)
    numbered(doc, FQ.ASSESSMENT_ADMIN["scoring"])
    section(doc, "Observable boundary evidence", 2)
    table(doc, ["Criterion", "Level 2", "Level 3", "Level 4", "Borderline cue"],
          [[r["criterion"], r["level2"], r["level3"], r["level4"], r["borderline"]]
           for r in FQ.RUBRIC_BOUNDARY_EVIDENCE], [1.1, 1.4, 1.4, 1.4, 1.4])
    section(doc, "Sample evidence notes", 2)
    bullets(doc, FQ.ASSESSMENT_ADMIN["sample_evidence"])
    section(doc, "Moderation", 2)
    numbered(doc, FQ.ASSESSMENT_ADMIN["moderation"])
    section(doc, "Borderline-score procedure", 2)
    numbered(doc, FQ.ASSESSMENT_ADMIN["borderline"])
    section(doc, "Fair-comparison guidance", 2)
    bullets(doc, FQ.ASSESSMENT_ADMIN["fair_comparison"])
    section(doc, "Progress-record fields", 2)
    bullets(doc, FQ.ASSESSMENT_ADMIN["progress_fields"])
    body(doc, "A /24 total is not an official CEFR level. Do not claim proven "
        "parallel-form reliability without a validation study.", "Course Note")

    section(doc, "SOURCE AND CLAIMS VERIFICATION", page_break=True)
    body(doc, f"Audit date: {FQ.AUDIT_DATE}. Sources were checked against "
        "accessible publisher, PubMed, ERIC or institutional records. This is "
        "a qualified teaching inventory, not a systematic review or rights "
        "clearance.")
    for source in FQ.RESEARCH_SOURCES:
        section(doc, f"{source['id']} — {source['citation']}", 2)
        labelled(doc, "DOI", source["doi"])
        labelled(doc, "Record", source["url"])
        labelled(doc, "What it supports", source["supports"])
        labelled(doc, "Limits", source["limits"])
    section(doc, "Claim inventory and actions", 2)
    table(doc, ["ID", "Retired issue / classification", "Finding", "Action", "Sources / status"],
          [[c["id"], FQ.claim_inventory_text(c), c["finding"], c["action"],
            ", ".join(c["sources"]) + " · " + c["status"]] for c in FQ.CLAIMS],
          [0.4, 1.8, 1.8, 1.8, 1.0])
    body(doc, "Fictional teaching scenarios are labeled as such. No third-party "
        "transcript is reproduced and no statistic is invented to replace a "
        "retired claim.", "Course Note")

    section(doc, "STUDENT TALKING TIME AUDIT", page_break=True)
    body(doc, "The table is a conservative plan based on stage outputs, not "
        "an observed classroom measurement. Teacher modeling, silent reading, "
        "listening-only time and written reflection are not counted as learner "
        "talk. Every session type still reaches at least 60%.")
    table(doc, ["Session type", "Minutes", "Claimed learner talk",
                "Conservative estimate", "Percent", "Evidence categories"],
          [[r["session"], str(r["minutes"]), str(r["claimed"]),
            str(r["conservative"]), f"{r['percent']}%",
            ", ".join(FQ.STT_EVIDENCE_CATEGORIES)]
           for r in FQ.stt_rows()], [1.4, 0.6, 0.9, 0.9, 0.7, 2.2])
    body(doc, "During a pilot, sample two complete sessions with a simple "
        "tally of learner and teacher speech. Revise the plan if observed "
        "learner talk falls below 60%. A green automated build cannot verify "
        "actual classroom behavior.", "Course Note")

    section(doc, "COMPLETE STUDENT-ACTIVITY GUIDANCE INDEX", page_break=True)
    body(doc, "Every recurring Student Book activity family is mapped to "
        "teacher guidance, answer/suggested-answer policy, grouping, timing "
        "and differentiation. Lesson-specific procedures appear in the 48 "
        "session plans; closed listening keys appear in the Listening Delivery "
        "and Answer Guidance section.")
    table(doc, ["Session type", "Activity families covered"],
          [[code, "; ".join(families)] for code, families in
           FQ.LESSON_ACTIVITY_COVERAGE.items()], [1.5, 5.2])
    for item in FQ.ACTIVITY_GUIDANCE:
        section(doc, item["family"], 2)
        labelled(doc, "Student Book activities", item["student_activities"])
        labelled(doc, "Teacher guidance", item["guidance"])
        labelled(doc, "Answers / suggested answers", item["answers"])
        labelled(doc, "Pair/group organization", item["grouping"])
        labelled(doc, "Timing", item["timing"])
        labelled(doc, "Differentiation", item["differentiation"])

    section(doc, "LISTENING AUDIT AND ANSWER-GUIDANCE POLICY", page_break=True)
    body(doc, "The original teacher-read passage is the core listening route "
        "for every unit. External publisher pages are optional, unassessed "
        "enrichment. No playback, caption, transcript, regional availability "
        "or reuse permission is claimed as verified.")
    numbered(doc, FQ.LISTENING_TEACHER_PROCEDURE)
    for (unit, title, status, availability, url, regional, captions,
         transcript, rights, alignment, offline, instructions) in FQ.LISTENING_AUDIT_ROWS:
        section(doc, f"Unit {unit} — {title}", 2)
        labelled(doc, "Original / external status", status)
        labelled(doc, "Availability", availability)
        labelled(doc, "URL", url)
        labelled(doc, "Regional accessibility", regional)
        labelled(doc, "Captions", captions)
        labelled(doc, "Transcript / rights", transcript + " " + rights)
        labelled(doc, "Question alignment", alignment)
        labelled(doc, "Offline alternative", offline)
        labelled(doc, "Teacher instructions", instructions)
    body(doc, "All suggested discussion answers are illustrative, not "
        "exclusive. Accept equivalent wording when it is supported by the "
        "original passage. Do not grade an external video learners could not "
        "access.", "Course Note")

    section(doc, "CULTURAL SUITABILITY REVIEW", page_break=True)
    body(doc, "This review covers all eight units. It makes no invented claim "
        "about Afghan culture. Uncertain contextual matters are flagged for a "
        "local human reviewer; intellectual demand is maintained through "
        "third-person analysis, evidence questions and fictional cases.")
    numbered(doc, FQ.CULTURAL_TEACHER_RULES)
    for unit, theme, risk, action, alternative, flag in FQ.CULTURAL_UNIT_REVIEW:
        section(doc, f"Unit {unit} — {theme}", 2)
        labelled(doc, "Risk", risk)
        labelled(doc, "Revision", action)
        labelled(doc, "Neutral alternative", alternative)
        labelled(doc, "Human-review flag", flag)
    doc.add_page_break()


def validate_render_data():
    CF.validate_framework()
    SE.validate_enrichment()
    FQ.validate_final_curriculum()
    return True


if __name__ == "__main__":
    validate_render_data()
    print("RENDER DATA OK")
