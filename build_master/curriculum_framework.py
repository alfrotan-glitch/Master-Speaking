"""Master Speaking — course-level curriculum framework (authoritative data).

This module is the pedagogical source of truth for the improved Student and
Teacher editions. It is deliberately separate from the original manuscript and
from the Grammar for Special Speaking course. Content is authored for one shared
classroom: support and extension are teacher options, never learner labels.
"""
from __future__ import annotations

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import delivery_model as DM

# ---------------------------------------------------------------------------
# 1. Level, entry profile and progression (evidence-led, not a certificate)
# ---------------------------------------------------------------------------

LEVEL_PROFILE = {
    "recommended_entry": "B1+ to B2 on the CEFR speaking scales: learners can sustain a "
        "simple conversation on familiar topics, give a short reason and ask for "
        "clarification, but often lose precision, fluency or interaction control "
        "when the topic is abstract.",
    "entry_evidence": [
        "The original manuscript expects learners to read 400–600-word argument texts "
        "containing B2/C1 lexis (for example 'prosocial', 'systemic risk', "
        "'reappraisal', 'self-fulfilling prophecy', 'prohibitive').",
        "Authentic TED/TED-Ed talks, mini-debates, research presentations and "
        "two-minute individual talks are set as listening and speaking input.",
        "The authored Speaking Studios provide sentence frames and role cards that "
        "a strong B1 learner can use with teacher support.",
        "The confirmed course model gives every unit one 70-minute assessed "
        "Studio session in a four-day week, with a single shared class rather "
        "than separate proficiency tracks.",
    ],
    "prerequisites": [
        "Can ask and answer simple questions about familiar situations.",
        "Can speak for at least 30 seconds with pauses on a familiar topic.",
        "Can recognise and use common opinion, reason and example markers.",
        "Can use basic clarification language ('Could you repeat that?', "
        "'What do you mean by ...?').",
        "Can read a short paragraph and identify its main idea.",
    ],
    "target_exit": "A solid, independent B2 speaking profile with selected C1-oriented "
        "stretch skills: sustained reasoned turns, unscripted follow-up questions, "
        "respectful disagreement, negotiated decisions, repair of misunderstanding "
        "and a structured two-minute presentation. This is a course target, not a "
        "certified CEFR level or a TOEFL score prediction.",
    "cefr_rationale": "The material is not uniform. Reading input and research tasks "
        "reach into C1, while controlled pair tasks are accessible at B1+. The course "
        "therefore uses a three-band progression (Bridge / Consolidate / Extend) with "
        "one rubric for everyone. A qualified reviewer and a placement sample are "
        "needed before any external CEFR claim is published.",
    "progression_bands": [
        ("Units 1–2", "Bridge B1+ → B2",
         "Short, supported turns; asking questions, paraphrasing, giving one clear "
         "reason and one concrete example."),
        ("Units 3–5", "Consolidate B2",
         "Longer turns; qualifying claims, acknowledging another view, clarifying "
         "and negotiating a shared decision."),
        ("Units 6–8", "Extend B2 → C1-oriented",
         "Sustained two-minute turns; impromptu responses, evidence-based "
         "argument, spontaneous repair and a capstone with unscripted questions."),
    ],
    "placement": {
        "when": "Before Unit 1, in the first 20–25 minutes of class or in a short "
            "individual interview.",
        "task": "Ask each learner to (a) give a 30-second opinion on a neutral "
            "situation, (b) respond to one follow-up question, and (c) ask you "
            "one question about the topic. Use the six-criterion rubric as a "
            "starting snapshot, not a pass/fail test.",
        "decision": "Learners who cannot produce a 30-second turn should use the "
            "sentence frames and extended preparation time in Units 1–2. Learners "
            "who already sustain two minutes should take the extension tasks, "
            "unscripted challenges and peer-facilitator roles.",
        "recording": "Record the six criterion levels and one priority speaking "
            "action on the Student Progress Record. Do not label learners publicly.",
        "caution": "Placement is a teaching decision. It is not a CEFR certificate, "
            "a TOEFL score or a fixed ability group.",
    },
    "pacing": "Corrected TOEFL House delivery model: 2 months, 8 teaching weeks, "
        "4 sessions per week, exactly 32 sessions of 70 minutes each, "
        "2,240 minutes = 37 hours and 20 minutes. Each week delivers one thematic "
        "unit: three consolidated core sessions on Days 1–3 and one assessed "
        "Speaking Studio on Day 4. Month 1 covers Units 1–4 (Sessions 1–16); "
        "Month 2 covers Units 5–8 (Sessions 17–32). Placement happens before "
        "Session 1 and is not a counted session. The 40 original core lessons "
        "are consolidated into 24 core sessions; no Studio, assessed performance, "
        "follow-up question, feedback or repeat-and-improve step is removed.",
    "classroom_management": [
        "Aim for at least 60% student talking time in every lesson; the teacher "
        "models for no more than 60–90 seconds at a time.",
        "Rotate partners every task so a learner is not always the same role; "
        "use A/B role cards and a visible timer.",
        "Give preparation as notes or keywords only, never a full script to read aloud.",
        "Monitor with a small evidence grid; note two or three recurring issues "
        "and teach those after the speaking, not during every turn.",
        "Allow any learner to answer with a fictional, third-person or hypothetical "
        "example; never require disclosure of family, income, health, relationships "
        "or personal beliefs.",
        "If a class is large, use simultaneous pairs or groups of three with one "
        "observer who records two examples of successful interaction.",
        "If internet or audio fails, use the original offline listening passages "
        "and never grade learners on media they could not access.",
    ],
}

COURSE_OUTCOMES = [
    "Give a clear opinion with at least two relevant reasons and one specific or "
    "fictional example in a 60-second unrehearsed turn.",
    "Ask and answer at least two genuine follow-up questions and use clarification "
    "or paraphrasing to repair a misunderstanding in a pair exchange.",
    "Agree, disagree partially and qualify a claim politely while keeping the "
    "conversation constructive.",
    "Compare at least two options against explicit criteria and reach a negotiated "
    "decision that both partners can explain.",
    "Explain a problem, propose a workable solution with a fallback, and respond to "
    "one unscripted challenge question.",
    "Retell or summarise a short spoken or written input in 30–45 seconds without "
    "reading notes aloud, then add a personal or fictional evaluation.",
    "Deliver a structured 90-second to two-minute presentation with an opening, "
    "two developed points, a conclusion and a response to audience questions.",
    "Use intelligible stress, rhythm, pausing and linking to keep a listener "
    "oriented, and self-correct at least one delivery problem after feedback.",
    "Use the six assessment criteria to describe one strength and one next step in "
    "their own speaking, with evidence from a recorded or observed performance.",
]

# Twelve practical speaking abilities and the units in which they are explicitly
# taught, practised and assessed. Used for coverage checks and the teacher map.
SPEAKING_FUNCTIONS = [
    "Expressing opinions clearly",
    "Giving reasons and examples",
    "Asking follow-up questions",
    "Clarifying meaning",
    "Paraphrasing",
    "Agreeing and disagreeing politely",
    "Comparing and evaluating ideas",
    "Explaining problems and proposing solutions",
    "Negotiating and reaching decisions",
    "Participating in discussions",
    "Delivering structured presentations",
    "Speaking spontaneously",
]
FUNCTION_COVERAGE = {
    1: [1, 2, 3, 4, 5, 6, 10],
    2: [1, 2, 3, 4, 8, 9, 10],
    3: [1, 2, 4, 6, 8, 10, 12],
    4: [1, 2, 6, 7, 9, 10, 11],
    5: [1, 2, 3, 6, 7, 9, 11],
    6: [1, 4, 5, 6, 8, 9, 10, 12],
    7: [1, 2, 6, 7, 8, 9, 11, 12],
    8: [1, 2, 3, 4, 5, 6, 7, 10, 11, 12],
}

# ---------------------------------------------------------------------------
# 2. Eight-stage, 70-minute lesson architecture (confirmed delivery model)
# ---------------------------------------------------------------------------

LESSON_ARCHITECTURE = list(DM.SESSION_ARCHITECTURE)

CHAPTER_BLUEPRINTS = [
    {
        "code": "Chapter 1",
        "name": "Reading to Speaking",
        "minutes": 60,
        "student_talk_minutes": 36,
        "objective": "Convert one idea from the unit reading into a short, "
            "intelligible spoken answer with a reason and an example.",
        "materials": "Student Book Chapter 1 reading, vocabulary list, timer, "
            "unit phrase bank, progress record",
        "preparation": "Choose three lines from the reading that can be said aloud. "
            "Prepare one 30-second model answer and one weaker answer to compare.",
        "stages": [
            ("Speaking Warm-up", 6,
             "'In 30 seconds, tell your partner one thing you already think about "
             "this topic. You may invent an example.'",
             "Two 30-second turns each."),
            ("Vocabulary and Useful Expressions", 8,
             "'Choose four expressions you could actually say today. Mark the "
             "stressed syllable in each.'",
             "Four usable phrases, spoken in a sentence."),
            ("Listening and Language Modeling", 7,
             "Read a short passage aloud twice; the second time learners mark "
             "the speaker's pauses.",
             "One main idea identified orally."),
            ("Pronunciation Workshop", 6,
             "Use the unit workshop's model-and-repeat stage on two sentences "
             "from the reading.",
             "Two clearly chunked sentences."),
            ("Controlled Speaking Practice", 8,
             "'Use because, for example and so to build one answer. Notes only.'",
             "One 45-second structured answer."),
            ("Fluency Development", 9,
             "Repeat the same answer to a new partner with one extra reason.",
             "Improved 45-second answer."),
            ("Pair and Group Communication", 9,
             "'Ask one follow-up question, then paraphrase your partner's answer.'",
             "A question, a paraphrase and a response."),
            ("Speaking Challenge", 4,
             "'Give your view in 30 seconds with no notes.'",
             "One impromptu turn."),
            ("Presentation and Feedback", 2,
             "One volunteer repeats; class gives one 'kept the message clear' "
             "observation and one next step.",
             "Two peer feedback comments."),
            ("Reflection and Homework", 1,
             "'Write one sentence: Today I improved ... by ... .'",
             "Completed self-check and homework assignment."),
        ],
        "difficulty": "Learners summarise the whole reading or read notes aloud "
            "instead of speaking; weaker answers become a list of vocabulary items.",
        "correction": "Recast one unclear sentence as a spoken model, then ask the "
            "learner to say the same idea again; do not correct every word.",
        "support": "Provide a three-line frame: 'I think ... because ... For example ...'. "
            "Allow a fictional example and extra preparation.",
        "extension": "Require a counterexample or an alternative interpretation "
            "before giving a final view.",
        "assessment": "Note whether the 45-second answer contains a claim, a reason "
            "and an example; record one criterion level for Fluency and coherence.",
        "homework": "Record a 45-second answer to the Chapter 1 question; listen "
            "once and write one improvement for the next attempt.",
    },
    {
        "code": "Chapter 2",
        "name": "Listening to Speaking",
        "minutes": 60,
        "student_talk_minutes": 38,
        "objective": "Use short spoken input (video, teacher-read passage or "
            "offline text) to summarise a main idea and respond with a question.",
        "materials": "Publisher link or original offline passage, transcript if "
            "legitimately available, comprehension questions, timer",
        "preparation": "Check playback in advance; prepare the offline fallback "
            "and its answer key. Never grade content learners could not hear.",
        "stages": [
            ("Speaking Warm-up", 6,
             "'Predict two ideas you expect to hear. Give a reason for each.'",
             "Two predictions with reasons."),
            ("Vocabulary and Useful Expressions", 7,
             "Pre-teach only four blocking words; practise saying them in a "
             "thought group.",
             "Four pronounced phrases."),
            ("Listening and Language Modeling", 12,
             "First listen for the main message, second listen for two details. "
             "Read the offline passage aloud at a natural pace if needed.",
             "Two notes, no full transcript reading."),
            ("Pronunciation Workshop", 6,
             "Model one line of the input with the unit's stress or linking focus.",
             "One repeated line with clear rhythm."),
            ("Controlled Speaking Practice", 8,
             "'In 30 seconds, summarise the main idea to your partner.'",
             "A 30-second oral summary."),
            ("Fluency Development", 8,
             "Retell the same message to a new partner in 45 seconds with one "
             "evaluation of the idea.",
             "Improved retelling."),
            ("Pair and Group Communication", 8,
             "Ask and answer two follow-up questions; clarify one unclear point.",
             "Two question–answer exchanges."),
            ("Speaking Challenge", 2,
             "'State one thing you would challenge the speaker on, politely.'",
             "One qualified disagreement."),
            ("Presentation and Feedback", 2,
             "Peer checks whether the summary was faithful, not whether it "
             "used the original wording.",
             "One accuracy comment."),
            ("Reflection and Homework", 1,
             "'Which question helped you understand more? Why?'",
             "Self-check plus a 45-second recorded summary."),
        ],
        "difficulty": "Comprehension questions dominate the lesson; learners "
            "read answers instead of retelling; unverified video keys are used.",
        "correction": "Model a shorter summary ('The speaker argues X because Y'), "
            "then ask the learner to retell it without looking at notes.",
        "support": "Allow a keyword card with three words only; use the "
            "teacher-read offline passage and its matched questions.",
        "extension": "Ask learners to distinguish a fact from the speaker's "
            "interpretation and justify the distinction.",
        "assessment": "Record one criterion level for Interaction and communication "
            "strategies based on the follow-up questions.",
        "homework": "Retell the listening to someone outside class in 45 seconds "
            "or record it; note one question you were asked.",
    },
    {
        "code": "Chapter 3",
        "name": "Discussion to Interaction",
        "minutes": 60,
        "student_talk_minutes": 42,
        "objective": "Sustain a discussion by giving a qualified opinion, "
            "responding to a different view and inviting a quieter partner in.",
        "materials": "Discussion questions, unit phrase bank, role cards, "
            "observation grid",
        "preparation": "Select four questions, including one neutral/fictional "
            "alternative; remove any item that pressures personal disclosure.",
        "stages": [
            ("Speaking Warm-up", 5,
             "'Choose one side of the statement and give a five-second reason.'",
             "One rapid opinion per learner."),
            ("Vocabulary and Useful Expressions", 7,
             "Practise three agreement/disagreement and two clarification "
             "expressions with natural intonation.",
             "Five spoken expressions."),
            ("Listening and Language Modeling", 6,
             "Play or read a 20-second model exchange; learners identify the "
             "follow-up question and the paraphrase.",
             "Two observed interaction moves."),
            ("Pronunciation Workshop", 5,
             "Use the unit workshop's intonation or weak-form focus on one "
             "disagreement phrase.",
             "One polite disagreement spoken clearly."),
            ("Controlled Speaking Practice", 8,
             "In pairs, exchange one opinion and one reason using a target frame.",
             "Two structured turns."),
            ("Fluency Development", 10,
             "Repeat with a new partner, adding a counterargument and a "
             "follow-up question; no reading.",
             "A 60-second exchange each."),
            ("Pair and Group Communication", 12,
             "Groups of three decide on one shared position; an observer notes "
             "paraphrase, clarification and turn-taking.",
             "One negotiated group statement."),
            ("Speaking Challenge", 3,
             "Teacher gives an unscripted objection; one learner responds.",
             "One spontaneous response."),
            ("Presentation and Feedback", 3,
             "Group reports its decision; peers give one criterion-based comment.",
             "Short report plus feedback."),
            ("Reflection and Homework", 1,
             "'Whose question changed your thinking? Write it down.'",
             "Self-check and one discussion goal."),
        ],
        "difficulty": "A few confident learners dominate; discussion becomes a "
            "series of unconnected monologues; personal topics cause silence.",
        "correction": "Pause and model 'So you mean ... ? Is that right?' before "
            "rebutting; require a paraphrase before disagreement.",
        "support": "Give an observer role with a two-item checklist; allow "
            "prepared keyword cards and fictional examples.",
        "extension": "Assign a facilitator who must invite a quieter member in and "
            "summarise two opposing views before the decision.",
        "assessment": "Record Vocabulary range and appropriateness plus Interaction "
            "and communication strategies for two learners per lesson.",
        "homework": "Write three follow-up questions for the next discussion and "
            "practise saying them aloud with clear intonation.",
    },
    {
        "code": "Chapter 4",
        "name": "Research and Presentation",
        "minutes": 60,
        "student_talk_minutes": 40,
        "objective": "Turn researched or unit content into a structured short "
            "presentation and handle two audience questions without reading.",
        "materials": "Presentation Toolbox, research notes, keyword outline "
            "card, timer, peer feedback slips",
        "preparation": "Limit research to two reliable sources or unit texts; "
            "prepare one weak and one strong 60-second model introduction.",
        "stages": [
            ("Speaking Warm-up", 5,
             "'Tell your partner the one sentence your talk must leave with "
             "the audience.'",
             "One core message each."),
            ("Vocabulary and Useful Expressions", 6,
             "Select three signposting expressions and say the opening sentence "
             "with clear sentence stress.",
             "One spoken opening."),
            ("Listening and Language Modeling", 6,
             "Model a 40-second mini-talk; listeners note opening, two points "
             "and conclusion.",
             "A three-part outline."),
            ("Pronunciation Workshop", 7,
             "Apply the unit workshop to two sentences from the talk, focusing "
             "on thought groups and pausing.",
             "Two rehearsed sentences."),
            ("Controlled Speaking Practice", 8,
             "Rehearse the opening and first point from keywords only.",
             "A 30-second rehearsal."),
            ("Fluency Development", 10,
             "Deliver the full talk once, then repeat it after one piece of "
             "feedback (repeat-and-improve).",
             "Two versions of the same talk."),
            ("Pair and Group Communication", 9,
             "Audience asks two follow-up questions; speaker paraphrases one "
             "before answering.",
             "Two unscripted answers."),
            ("Speaking Challenge", 3,
             "Teacher changes one condition; speaker gives a 20-second "
             "adjusted conclusion.",
             "One revised conclusion."),
            ("Presentation and Feedback", 5,
             "Peers score two rubric criteria and give one observable strength "
             "and one next step.",
             "Two criterion-based feedback slips."),
            ("Reflection and Homework", 1,
             "'What changed between attempt one and attempt two?'",
             "Self-check and a revised recording."),
        ],
        "difficulty": "Learners read a script, memorise complex wording, or "
            "treat research as the objective instead of input for speaking.",
        "correction": "Replace a written sentence with a spoken signpost; ask "
            "the learner to deliver one point from three keywords only.",
        "support": "Allow a five-keyword card, a shorter talk and a rehearsal "
            "with a partner before presenting.",
        "extension": "Add an acknowledged alternative view, a data point or an "
            "unexpected audience question.",
        "assessment": "Score Task achievement and Pronunciation and intelligibility "
            "on the six-criterion rubric; keep the score with the recording.",
        "homework": "Record the improved talk; complete the Student Progress "
            "Record with one strength and one next action.",
    },
    {
        "code": "Speaking Studio",
        "name": "Integrated performance lesson",
        "minutes": 60,
        "student_talk_minutes": 40,
        "objective": "Complete a realistic two-role negotiation, repeat it with "
            "improvement, and deliver the unit's assessed speaking performance.",
        "materials": "Studio role cards, phrase bank, preparation timer, "
            "follow-up question cards, feedback criteria, progress record",
        "preparation": "Read the studio and the unit workshop; prepare the "
            "unscripted twist card and the offline listening fallback.",
        "stages": [
            ("Speaking Warm-up", 6,
             "Use the studio warm-up; allow a fictional or third-person example.",
             "One short spoken comparison."),
            ("Vocabulary and Useful Expressions", 7,
             "Learners choose three phrases they will actually use and say "
             "them in a complete thought group.",
             "Three personalised phrases."),
            ("Listening and Language Modeling", 5,
             "Model a short exchange; learners identify one paraphrase and "
             "one follow-up question.",
             "Two observed moves."),
            ("Pronunciation Workshop", 6,
             "Run the unit's seven-part workshop with the studio phrases.",
             "A rehearsed line from the role play."),
            ("Controlled Speaking Practice", 8,
             "Two minutes of keyword preparation, then the first role play.",
             "First negotiated attempt."),
            ("Fluency Development", 10,
             "Repeat with a new partner using one clearer structure and one "
             "better question; no script.",
             "Improved second attempt."),
            ("Pair and Group Communication", 7,
             "Exchange the unscripted twist card and respond spontaneously; "
             "pairs compare decisions.",
             "A spontaneous response and a comparison."),
            ("Speaking Challenge", 4,
             "Deliver the unit's assessed performance under timed conditions.",
             "One timed, evaluable performance."),
            ("Presentation and Feedback", 6,
             "Peer feedback against three studio criteria; teacher scores "
             "the six rubric criteria for the unit assessment.",
             "Criterion-based feedback and score."),
            ("Reflection and Homework", 1,
             "'Today I improved my ability to ... by ... .'",
             "Completed reflection and transfer task."),
        ],
        "difficulty": "Pairs read the model dialogue aloud instead of negotiating; "
            "the twist is skipped; feedback becomes general praise.",
        "correction": "Remove the model dialogue, give one clarification stem, "
            "and require the pair to restate the problem before deciding.",
        "support": "Offer one question stem and a three-turn frame; withdraw "
            "the frame on the second attempt.",
        "extension": "Require an accurate paraphrase of a position the learner "
            "disagrees with, then an unscripted objection.",
        "assessment": "Use the full six-criterion rubric for the assessed "
            "performance; record all six levels and one next action.",
        "homework": "Complete the studio transfer task and record one 60-second "
            "repeat-and-improve answer for the progress record.",
    },
]

# In the historical source, the fifth taught lesson prepared the authored
# Speaking Studio and the Studio was a separate sixth contact session. These
# five original blueprints are preserved below as provenance for the corrected
# four-day consolidation; they are not the active weekly timetable.
CHAPTER_BLUEPRINTS[4]["name"] = "Studio preparation and transfer"
CHAPTER_BLUEPRINTS[4]["lesson_label"] = "Lesson 5 — Studio preparation"

LESSON_GROUPING = {
    "Core A": "Individual keyword notes, simultaneous pairs for a dual-input "
              "comparison, then rotating pairs for the improved repeat.",
    "Core B": "Whole-class short model, simultaneous pairs for a three-turn "
              "exchange, then groups of three with a rotating observer.",
    "Core C": "Pairs rehearse from keywords; groups of four act as audience and "
              "ask two unscripted questions; Studio roles are previewed in pairs.",
    "Chapter 1": "Individual keyword notes, then simultaneous pairs; one "
                 "volunteer demonstration only after all pairs have spoken.",
    "Chapter 2": "Whole-class first listening, simultaneous pairs for oral "
                 "retelling, then groups of three for follow-up questions.",
    "Chapter 3": "Rapid individual stance, rotating pairs, then groups of three "
                 "with a rotating observer who records two interaction moves.",
    "Chapter 4": "Pairs rehearse from keywords; groups of four act as audience "
                 "and ask two unscripted questions of each speaker.",
    "Speaking Studio": "A/B role pairs for the first attempt, new pairs for the "
                       "improved repeat, and a group of three for the twist.",
    "Studio performance": "Assessed pairs with a timed individual turn; other "
                          "learners work simultaneously as listeners and "
                          "evidence recorders before rotating.",
}

for _blueprint in CHAPTER_BLUEPRINTS:
    _blueprint["grouping"] = LESSON_GROUPING[_blueprint["code"]]
    _blueprint.setdefault("lesson_label",
                          f"Lesson {CHAPTER_BLUEPRINTS.index(_blueprint) + 1} — "
                          f"{_blueprint['code']}")

# Convert the original authored stage text into the confirmed eight-category,
# 70-minute plans. Every stage carries explicit active learner-talk minutes.
for _blueprint in CHAPTER_BLUEPRINTS:
    _blueprint["stages"] = DM.rebuilt_blueprint_stages(
        _blueprint, _blueprint["code"])
    _blueprint["minutes"] = DM.SESSION_MINUTES
    _blueprint["student_talk_minutes"] = DM.blueprint_talk_minutes(
        _blueprint["code"])

# Preserve the five original authored core blueprints after their conversion
# to the eight required 70-minute timing categories. They are the source for
# an intelligent 5 -> 3 consolidation, not three deleted lessons.
ORIGINAL_CORE_BLUEPRINTS = list(CHAPTER_BLUEPRINTS)

COMBINED_STAGE_SOURCES = {
    # For each required stage, choose the original blueprint whose authored
    # teacher language/output best serves the new consolidated session.
    "Core A": [0, 1, 0, 0, 1, 0, 1, 0],
    "Core B": [2, 1, 2, 2, 2, 1, 2, 2],
    "Core C": [3, 3, 3, 3, 4, 3, 4, 3],
}

COMBINED_BLUEPRINT_META = {
    "Core A": {
        "name": "Input to intelligible speech",
        "lesson_label": "Core session A — Input to intelligible speech",
        "objective": "Convert one short reading claim and one short original "
                     "listening passage into a clear 45-second spoken comparison "
                     "with a reason, an example and an improved repeat.",
        "materials": "Short reading extract, original offline passage, four-phrase "
                     "bank, timer, unit pronunciation workshop, progress record",
        "preparation": "Select one speakable line from the reading and one 20-second "
                       "teacher-read model from the offline passage. Prepare one weak "
                       "and one clear 30-second comparison.",
        "difficulty": "Learners summarise both inputs in writing or read notes aloud; "
                      "the comparison becomes two unrelated mini-talks.",
        "correction": "Recast one unclear comparison stem, then ask the learner to say "
                      "the same idea again with one concrete example.",
        "support": "Provide 'The reading says ... whereas the speaker ...' and allow "
                   "a fictional example plus three keywords.",
        "extension": "Require a qualified limitation or an alternative interpretation "
                     "before the final view.",
        "assessment": "Note whether the 45-second comparison contains two sourced "
                      "ideas, a reason, an example and an improved repeat; record one "
                      "criterion level for Fluency and coherence.",
        "homework": "Record one 45-second comparison of the reading and listening "
                    "ideas; listen once and write one improvement.",
    },
    "Core B": {
        "name": "Listening to interaction",
        "lesson_label": "Core session B — Listening to interaction",
        "objective": "Use a short model exchange to sustain a three-turn discussion "
                     "with a follow-up question, one clarification, one paraphrase "
                     "and a polite partial disagreement.",
        "materials": "20-second model exchange, discussion questions, clarification "
                     "phrase bank, A/B role cards, observation grid, timer",
        "preparation": "Select four neutral or fictional questions; prepare one model "
                       "paraphrase and one polite disagreement stem.",
        "difficulty": "A few confident learners dominate; paraphrase is skipped; "
                      "personal topics cause silence.",
        "correction": "Pause and model 'So you mean ... ? Is that right?' before a "
                      "rebuttal; require a paraphrase before disagreement.",
        "support": "Give a two-item observer checklist, keyword cards and a "
                   "three-turn frame; allow fictional examples.",
        "extension": "Assign a facilitator who invites a quieter member in and "
                     "summarises two opposing views before the group decision.",
        "assessment": "Record Interaction and communication strategies plus "
                      "Vocabulary range and appropriateness for two learners per "
                      "session; note two observable interaction moves.",
        "homework": "Write and say aloud two follow-up questions and one "
                    "clarification question for the next discussion.",
    },
    "Core C": {
        "name": "Integrated performance preparation",
        "lesson_label": "Core session C — Integrated performance preparation",
        "objective": "Turn unit evidence and Studio role material into a structured "
                     "60–90 second spoken performance, repeat it after feedback and "
                     "prepare keyword-only Studio interaction without a script.",
        "materials": "Presentation Toolbox, evidence card, signposting bank, Studio "
                     "role cards, keyword outline, timer, peer feedback slips",
        "preparation": "Limit evidence to two unit sources or one teacher-provided "
                       "card; prepare one weak and one strong 30-second opening.",
        "difficulty": "Learners read a script, memorise complex wording or treat "
                      "research/role cards as the objective instead of input for speaking.",
        "correction": "Replace a written sentence with a spoken signpost; ask the "
                      "learner to deliver one point from three keywords only.",
        "support": "Allow a five-keyword card, a shorter talk and one paired rehearsal "
                   "before the assessed Studio.",
        "extension": "Add an acknowledged alternative view, a data point or an "
                     "unexpected audience question.",
        "assessment": "Score Task achievement and Pronunciation and intelligibility "
                      "on one rehearsal; check that keyword notes are not a script.",
        "homework": "Record the improved short talk and prepare three keywords for "
                    "the Day 4 Studio; complete one progress-record next action.",
    },
}


def _combined_blueprint(code):
    meta = COMBINED_BLUEPRINT_META[code]
    sources = COMBINED_STAGE_SOURCES[code]
    timings = DM.SESSION_TIMINGS[code]
    stages = []
    for stage_index, (stage_name, minutes, talk) in enumerate(timings):
        source = ORIGINAL_CORE_BLUEPRINTS[sources[stage_index]]
        lookup = {stage[0]: stage for stage in source["stages"]}
        old = lookup[stage_name]
        stages.append((stage_name, minutes, old[2], old[3], talk))
    return {
        **ORIGINAL_CORE_BLUEPRINTS[sources[0]],
        "code": code,
        "name": meta["name"],
        "lesson_label": meta["lesson_label"],
        "objective": meta["objective"],
        "materials": meta["materials"],
        "preparation": meta["preparation"],
        "grouping": LESSON_GROUPING[code],
        "stages": stages,
        "difficulty": meta["difficulty"],
        "correction": meta["correction"],
        "support": meta["support"],
        "extension": meta["extension"],
        "assessment": meta["assessment"],
        "homework": meta["homework"],
        "minutes": DM.SESSION_MINUTES,
        "student_talk_minutes": DM.blueprint_talk_minutes(code),
    }


# Exactly three consolidated core blueprints remain active. The five original
# blueprints are retained above for traceability and stage-text provenance.
CHAPTER_BLUEPRINTS = [
    _combined_blueprint("Core A"),
    _combined_blueprint("Core B"),
    _combined_blueprint("Core C"),
]

# Separate 70-minute assessed Studio session. The original authored stage
# text is rebuilt into the same eight-stage architecture, with a longer main
# performance and feedback stage. It is not a grammar lesson or a lecture.
STUDIO_SESSION_BLUEPRINT = {
    **ORIGINAL_CORE_BLUEPRINTS[4],
    "code": "Studio performance",
    "name": "Assessed Studio performance",
    "lesson_label": "Studio session — assessed performance",
    "grouping": LESSON_GROUPING["Studio performance"],
    "objective": "Complete the unit's assessed speaking performance under fair, "
                 "stated conditions, respond to an unscripted question, and "
                 "repeat one improved communicative move.",
    "stages": [
        ("Speaking Warm-up", 4,
         "'State one position in 20 seconds. You may use a fictional case.'",
         "One short spoken position per learner."),
        ("Vocabulary and Useful Expressions", 4,
         "'Choose three phrases you can say without reading them.'",
         "Three usable phrases spoken in context."),
        ("Listening and Language Modeling", 4,
         "Model one 20-second exchange; learners identify the repair move.",
         "One observed clarification or paraphrase move."),
        ("Pronunciation Workshop", 4,
         "Rehearse one key sentence with clear thought groups.",
         "One intelligible rehearsed sentence."),
        ("Controlled Speaking Practice", 8,
         "Use the stated keyword preparation, then attempt the task once.",
         "First complete timed attempt."),
        ("Fluency Development", 10,
         "Repeat the same communicative task to a new partner with one "
         "improvement.", "Improved second attempt."),
        ("Pair and Group Communication", 8,
         "Ask and answer one follow-up question; clarify one point.",
         "A question, a response and one repair."),
        ("Speaking Challenge", 6,
         "Give the unscripted twist card and allow no extra preparation.",
         "One spontaneous, relevant response."),
        ("Presentation and Feedback", 10,
         "Score the six criteria with written evidence; peer gives one "
         "observable comment.", "Six criterion levels and one peer comment."),
        ("Reflection and Homework", 2,
         "'Name one change you made between attempts and one transfer action.'",
         "Completed reflection and transfer task."),
    ],
    "student_talk_minutes": 46,
}

STUDIO_SESSION_BLUEPRINT["stages"] = DM.rebuilt_blueprint_stages(
    STUDIO_SESSION_BLUEPRINT, STUDIO_SESSION_BLUEPRINT["code"])
STUDIO_SESSION_BLUEPRINT["minutes"] = DM.SESSION_MINUTES
STUDIO_SESSION_BLUEPRINT["student_talk_minutes"] = DM.blueprint_talk_minutes(
    STUDIO_SESSION_BLUEPRINT["code"])

# ---------------------------------------------------------------------------
# 3. Unit-level measurable outcomes and lesson-specific content
# ---------------------------------------------------------------------------

UNIT_CURRICULUM = {
    1: {
        "theme": "Communication",
        "original_title": "The Power of Communication",
        "band": "Bridge B1+ → B2",
        "outcomes": [
            "In a 60-second pair exchange, I can ask two open follow-up questions "
            "and paraphrase my partner's main concern so that they confirm it.",
            "I can state one opinion about listening with a reason and a concrete "
            "or fictional example in 30 seconds.",
            "I can clarify something I did not understand and disagree politely "
            "in the same short conversation.",
            "I can stress the two or three most important words in a sentence and "
            "pause at one meaning boundary so a partner can follow me.",
        ],
        "lesson_objectives": [
            "Explain one idea from the communication reading in a 45-second answer "
            "with a reason and an example.",
            "Summarise the active-listening text in 30 seconds and ask one "
            "clarifying question about it.",
            "Keep a discussion going by paraphrasing a partner and asking a "
            "follow-up question.",
            "Give a one-minute 'three habits' talk with an opening, two points "
            "and a closing action.",
        ],
        "lesson_examples": [
            "'I think listening is a skill because ... For example, in a fictional "
            "group project ...'",
            "'The main message is that ... The part I did not catch was ...'",
            "'So you mean ... ? Is that right? I see it slightly differently because ...'",
            "'First, ... Second, ... So today you could try ...'",
        ],
        "lesson_outputs": [
            "A 45-second structured answer, repeated once with one extra reason.",
            "A 30-second summary plus one clarification question.",
            "A three-turn discussion with one paraphrase and one follow-up question.",
            "A one-minute talk delivered twice, the second time after feedback.",
        ],
        "lesson_homework": [
            "Record the 45-second answer and note one sentence to improve.",
            "Retell the listening to a partner or recording in 45 seconds.",
            "Write three follow-up questions for the next discussion.",
            "Record the improved one-minute talk and complete the progress record.",
        ],
    },
    2: {
        "theme": "Goals and Habits",
        "original_title": "The Art of Goal Setting",
        "band": "Bridge B1+ → B2",
        "outcomes": [
            "I can describe a goal, two observable actions, one obstacle and one "
            "'if ... then ...' fallback in a 45-second coaching exchange.",
            "I can ask three clarification questions before giving advice and "
            "check that my advice is realistic.",
            "I can compare a final target with a repeatable habit and justify "
            "which measure of progress is fairer.",
            "I can put main stress on multi-syllable goal vocabulary and use "
            "weak forms in short planning phrases without losing intelligibility.",
        ],
        "lesson_objectives": [
            "Turn a reading claim about goals into a 45-second spoken answer with "
            "one classroom example.",
            "Summarise the goal-setting listening in 30 seconds and question one "
            "assumption politely.",
            "Coach a partner using three questions before offering any advice.",
            "Deliver a 75-second 'plan under pressure' update with a goal, two "
            "actions, a risk and a revision.",
        ],
        "lesson_examples": [
            "'A goal is ..., whereas a habit is ... For example ...'",
            "'The speaker's main point was ... I would question the idea that ...'",
            "'What part is hardest? What have you already tried? What would a "
            "bad week look like?'",
            "'My aim is ... This week I will ... If X happens, I'll ... instead.'",
        ],
        "lesson_outputs": [
            "A 45-second answer plus a repeated improved version.",
            "A 30-second summary and one qualified question.",
            "A coaching exchange with three questions and an agreed next step.",
            "A 75-second plan update delivered from five keywords.",
        ],
        "lesson_homework": [
            "Record the same 45-second answer twice and compare clarity, not speed.",
            "Retell the listening in 45 seconds with one evaluation.",
            "Write an 'if ... then ...' fallback for a fictional learner.",
            "Record the plan update and mark two stressed words.",
        ],
    },
    3: {
        "theme": "Emotional Intelligence",
        "original_title": "Emotional Intelligence",
        "band": "Consolidate B2",
        "outcomes": [
            "I can describe a fictional conflict as an observable situation, "
            "acknowledge one concern, make a specific request and check agreement.",
            "I can give a qualified opinion about emotions and decisions with a "
            "counterexample and a polite partial disagreement.",
            "I can use rising, falling and fall–rise intonation to distinguish a "
            "genuine question, a decision and a tentative disagreement.",
            "I can respond spontaneously for 60 seconds to an unexpected "
            "interpretation of a situation without blaming a person.",
        ],
        "lesson_objectives": [
            "Explain one idea about emotional intelligence in 45 seconds using a "
            "third-person example.",
            "Summarise the emotions listening in 30 seconds and ask a follow-up "
            "question about a strategy.",
            "Discuss when speaking openly is helpful and when privacy matters, "
            "using polite disagreement.",
            "Present a fictional workplace conflict in 60 seconds with two "
            "interpretations and a constructive response.",
        ],
        "lesson_examples": [
            "'In the story, the deadline was missed; the person felt ...'",
            "'The strategy is ... What would happen if ... ?'",
            "'I agree with part of that, although ... In a fictional case ...'",
            "'What happened was ... One interpretation is ... Another is ... "
            "A constructive next step would be ...'",
        ],
        "lesson_outputs": [
            "A 45-second explanation with a neutral third-person example.",
            "A 30-second summary and one genuine follow-up question.",
            "A discussion turn containing one paraphrase and one partial disagreement.",
            "A 60-second conflict briefing delivered without reading.",
        ],
        "lesson_homework": [
            "Rewrite one blaming sentence as an observation plus a request; say it aloud.",
            "Record a 45-second retelling with one evaluation.",
            "Prepare two polite disagreement phrases with marked intonation.",
            "Record the conflict briefing twice and note one intonation change.",
        ],
    },
    4: {
        "theme": "Money and Happiness",
        "original_title": "Money and Happiness",
        "band": "Consolidate B2",
        "outcomes": [
            "I can compare three spending options against two stated criteria and "
            "justify a budget whose total is correct.",
            "I can distinguish a fact, a prediction and a preference, and qualify "
            "a claim about money and well-being.",
            "I can politely challenge an assumption, concede part of a point and "
            "still reach a shared decision.",
            "I can chunk numbers and trade-offs into clear thought groups with "
            "linked phrases so a listener can follow the calculation.",
        ],
        "lesson_objectives": [
            "Convert a reading claim about money into a 45-second qualified answer.",
            "Summarise the happiness listening in 30 seconds and question one "
            "generalisation about income.",
            "Negotiate a fictional grant allocation using explicit criteria.",
            "Give a 90-second funding recommendation with one figure, one "
            "trade-off and a respectful conclusion.",
        ],
        "lesson_examples": [
            "'This may help, but it depends on ... The reading claims ...'",
            "'The main finding was ... Does that apply to every community?'",
            "'Our criteria are urgency and access. Option A ... whereas Option B ...'",
            "'We propose ... This costs ... The trade-off is ... A reasonable "
            "alternative view is ...'",
        ],
        "lesson_outputs": [
            "A 45-second answer with one qualified claim.",
            "A 30-second summary and one challenge question.",
            "An agreed budget within the limit and a stated reason for each choice.",
            "A 90-second recommendation plus one answer to a challenge question.",
        ],
        "lesson_homework": [
            "Record a 60-second comparison of two hypothetical purchases.",
            "Retell the listening in 45 seconds and separate fact from prediction.",
            "Write three polite challenge questions for a budget discussion.",
            "Record the recommendation and check the stressed figures.",
        ],
    },
    5: {
        "theme": "Artificial Intelligence",
        "original_title": "Living with AI (Artificial Intelligence)",
        "band": "Consolidate B2",
        "outcomes": [
            "I can explain one benefit and one risk of an AI tool, request "
            "evidence and propose a testable safeguard in 60 seconds.",
            "I can distinguish fluent wording from a verified claim and explain "
            "why a source matters.",
            "I can negotiate a short, understandable classroom policy with a "
            "privacy rule and a fact-checking rule.",
            "I can link common consonant–vowel and vowel–vowel word boundaries "
            "in policy phrases while keeping key words clear.",
        ],
        "lesson_objectives": [
            "Turn an AI reading claim into a 45-second answer with one concrete "
            "use case.",
            "Summarise the AI listening in 30 seconds and ask for evidence for "
            "one claim.",
            "Debate a limited classroom AI policy using qualified statements.",
            "Give a 90-second policy briefing with two opportunities, two risks "
            "and one rule.",
        ],
        "lesson_examples": [
            "'The tool may help with ..., but we still need to check ...'",
            "'The speaker argues ... What evidence supports that?'",
            "'I would allow this use only if ... I recognise that concern; however ...'",
            "'Two opportunities are ... Two risks are ... Our rule is ... We would "
            "know it works if ...'",
        ],
        "lesson_outputs": [
            "A 45-second answer with a use case and a limitation.",
            "A 30-second summary and one evidence question.",
            "A three-rule policy negotiated and defended by the pair.",
            "A 90-second briefing and a response to 'How would we know it works?'",
        ],
        "lesson_homework": [
            "Verify one claim from a tool-generated answer with an identifiable source.",
            "Record a 45-second retelling distinguishing fluency from accuracy.",
            "Write two privacy questions for a school policy discussion.",
            "Record the briefing and underline three linked word boundaries.",
        ],
    },
    6: {
        "theme": "Relationships",
        "original_title": "Marriage / The Science of a Lasting Relationship",
        "band": "Extend B2 → C1-oriented",
        "outcomes": [
            "I can raise an issue calmly using an observable fact, explain a "
            "boundary and negotiate two specific responsibilities in a two-minute "
            "role play.",
            "I can paraphrase another person's position fairly before disagreeing "
            "and repair an agreement after a missed promise.",
            "I can compare compromise with a respectful boundary using a fictional "
            "example and a qualified conclusion.",
            "I can use weak forms and clear final consonants so that past-tense "
            "agreements and commitments remain intelligible.",
        ],
        "lesson_objectives": [
            "Explain one reading claim about trust in 45 seconds using a fictional "
            "or third-person example.",
            "Summarise the relationships listening in 30 seconds and ask one "
            "non-personal follow-up question.",
            "Discuss whether compromise is always fair without referring to "
            "anyone's private life.",
            "Describe a fictional trust-building agreement in a structured "
            "two-minute presentation.",
        ],
        "lesson_examples": [
            "'In the passage, trust is described as ... A neutral example is ...'",
            "'The speaker suggests ... How could a group check that in practice?'",
            "'I see why ... ; however, a boundary is different because ...'",
            "'The problem was ... The request was ... We agreed ... We would "
            "review it by ...'",
        ],
        "lesson_outputs": [
            "A 45-second third-person explanation.",
            "A 30-second summary plus one neutral follow-up question.",
            "A qualified discussion turn with one paraphrase before disagreement.",
            "A two-minute structured description delivered from keywords.",
        ],
        "lesson_homework": [
            "Rewrite two vague promises as observable commitments; say them aloud.",
            "Record a 45-second retelling without personal examples.",
            "Prepare two repair phrases for a missed agreement.",
            "Record the two-minute description and mark three final consonants.",
        ],
    },
    7: {
        "theme": "Globalization",
        "original_title": "Globalization / The World Is Getting Smaller",
        "band": "Extend B2 → C1-oriented",
        "outcomes": [
            "I can explain a global-to-local causal chain with a benefit, a risk "
            "and a contingency in a two-minute briefing.",
            "I can compare cost, reliability and access, then justify a mixed "
            "policy rather than a slogan.",
            "I can retell a speaker's prediction in 45 seconds and evaluate it "
            "from more than one community's perspective.",
            "I can use contrastive intonation and a steady rhythm to mark "
            "'whereas', 'however' and 'over time' in a longer turn.",
        ],
        "lesson_objectives": [
            "Convert a globalisation reading claim into a 45-second causal "
            "explanation.",
            "Retell the future-focused listening in 45 seconds and question one "
            "prediction politely.",
            "Evaluate who benefits and who bears risk in a fictional supply "
            "decision.",
            "Deliver a two-minute briefing with a global connection, a local "
            "consequence and a policy response.",
        ],
        "lesson_examples": [
            "'Because X is connected to Y, therefore ... However ...'",
            "'The speaker predicted ... For whom would that be true?'",
            "'One benefit is ..., whereas a risk is ... In the short term ... "
            "but over time ...'",
            "'A global connection is ... Locally this could mean ... We could "
            "reduce the risk by ...'",
        ],
        "lesson_outputs": [
            "A 45-second 'because / therefore / however' chain.",
            "A 45-second retelling with one evaluation question.",
            "A group decision naming criteria, beneficiaries and risks.",
            "A two-minute briefing plus one unscripted challenge response.",
        ],
        "lesson_homework": [
            "Record a 60-second causal chain about an everyday object.",
            "Retell the listening in 45 seconds and note one dated prediction.",
            "Write three 'for whom?' questions for a global claim.",
            "Record the briefing and mark two contrastive intonation points.",
        ],
    },
    8: {
        "theme": "English and Opportunity",
        "original_title": "Lingua Franca / English as a Global Language",
        "band": "Extend B2 → C1-oriented (capstone)",
        "outcomes": [
            "I can defend a fair communication policy with a position, a specific "
            "example, an acknowledged alternative view and a practical implication.",
            "I can answer two unscripted follow-up questions and clarify or "
            "rephrase one answer without apologising for my accent.",
            "I can explain the difference between intelligibility and accent "
            "imitation using observable assessment criteria.",
            "I can review my own course progress against all six rubric criteria "
            "and set one precise goal for a real-life conversation.",
        ],
        "lesson_objectives": [
            "Turn a reading claim about English and opportunity into a 45-second "
            "qualified answer.",
            "Summarise the English-language listening in 30 seconds and challenge "
            "one assumption about testing.",
            "Design an interview policy using two observable communication "
            "criteria and a clarification opportunity.",
            "Deliver the 90-second capstone argument and two unscripted answers.",
        ],
        "lesson_examples": [
            "'The purpose of the requirement should be ... A limitation is ...'",
            "'The speaker argues ... Would that hold for someone whose schooling "
            "was interrupted?'",
            "'Clear communication is not the same as a particular accent. We "
            "would assess ...'",
            "'My position is ... For example ... I recognise ... ; however ... "
            "Therefore ...'",
        ],
        "lesson_outputs": [
            "A 45-second answer with one acknowledged limitation.",
            "A 30-second summary and one challenge question.",
            "An agreed interview policy with two observable criteria.",
            "A 90-second capstone argument plus two unscripted answers.",
        ],
        "lesson_homework": [
            "Record a 60-second answer about a fair assessment rule.",
            "Retell the listening in 45 seconds with one alternative view.",
            "Prepare two clarification phrases and say them with falling intonation.",
            "Save the capstone recording and complete the full progress record.",
        ],
    },
}


# Preserve the four original chapter-level objectives/examples/outputs/homework
# for the 40-lesson traceability map, then derive three coherent 70-minute
# core-session outcomes for the corrected four-day week.
for _unit, _data in UNIT_CURRICULUM.items():
    for _key in ("lesson_objectives", "lesson_examples", "lesson_outputs",
                 "lesson_homework"):
        _data["original_" + _key] = list(_data[_key])
    o = _data["original_lesson_objectives"]
    ex = _data["original_lesson_examples"]
    out = _data["original_lesson_outputs"]
    hw = _data["original_lesson_homework"]
    _data["lesson_objectives"] = [
        f"Consolidate the reading and listening routes: {o[0]} Then use one "
        f"detail from the original passage to compare the two inputs orally. {o[1]}",
        f"Turn listening into interaction: {o[2]} Reuse the oral retelling and "
        f"follow-up question from the listening route: {o[1]}",
        f"Prepare the assessed Studio through a short structured performance: "
        f"{o[3]} Adapt the Studio role-card rehearsal so learners use keywords, "
        f"a follow-up question, an unscripted adjustment and an improved repeat.",
    ]
    _data["lesson_examples"] = [
        f"Reading: {ex[0]} Listening: {ex[1]}",
        f"Model: {ex[1]} Interaction: {ex[2]}",
        f"Performance: {ex[3]} Studio rehearsal: use three keywords, one "
        f"follow-up question and one repair move; no full script.",
    ]
    _data["lesson_outputs"] = [
        f"A 45-second dual-input comparison plus an improved repeat, incorporating {out[0]} and {out[1]}",
        f"A three-turn discussion with one paraphrase, one clarification, one "
        f"polite disagreement and one agreed next step, incorporating {out[1]} and {out[2]}",
        f"A 60–90 second keyword-only performance, two audience answers, an "
        f"improved repeat and Studio readiness notes, incorporating {out[3]}",
    ]
    _data["lesson_homework"] = [
        f"Record one 45-second comparison of the reading and listening ideas; "
        f"{hw[0]}",
        f"Say aloud two follow-up questions and one clarification question; {hw[2]}",
        f"Record the improved short talk, prepare three Studio keywords and "
        f"complete one progress-record next action; {hw[3]}",
    ]



def validate_framework():
    """Fail fast if the authored curriculum data is incomplete or inconsistent."""
    assert list(UNIT_CURRICULUM) == list(range(1, 9))
    assert len(COURSE_OUTCOMES) >= 8
    assert len(SPEAKING_FUNCTIONS) == 12
    for unit, data in UNIT_CURRICULUM.items():
        assert len(data["outcomes"]) >= 3, unit
        for key in ("lesson_objectives", "lesson_examples", "lesson_outputs",
                    "lesson_homework"):
            assert len(data[key]) == 3, (unit, key)
        for key in ("original_lesson_objectives", "original_lesson_examples",
                    "original_lesson_outputs", "original_lesson_homework"):
            assert len(data[key]) == 4, (unit, key)
    for blueprint in [*CHAPTER_BLUEPRINTS, STUDIO_SESSION_BLUEPRINT]:
        assert blueprint["minutes"] == DM.SESSION_MINUTES
        assert len(blueprint["stages"]) == 8
        assert [s[0] for s in blueprint["stages"]] == LESSON_ARCHITECTURE
        assert all(len(stage) == 5 for stage in blueprint["stages"])
        assert sum(stage[1] for stage in blueprint["stages"]) == blueprint["minutes"], blueprint["code"]
        talk = sum(stage[4] for stage in blueprint["stages"])
        assert talk == blueprint["student_talk_minutes"], blueprint["code"]
        assert talk >= DM.MIN_STUDENT_TALK_MINUTES, (blueprint["code"], talk)
        assert all(0 <= stage[4] <= stage[1] for stage in blueprint["stages"])
        assert blueprint["grouping"] and blueprint["lesson_label"]
    assert len(CHAPTER_BLUEPRINTS) == 3
    assert len(ORIGINAL_CORE_BLUEPRINTS) == 5
    assert [b["code"] for b in CHAPTER_BLUEPRINTS] == ["Core A", "Core B", "Core C"]
    for unit, indices in FUNCTION_COVERAGE.items():
        assert all(1 <= i <= 12 for i in indices), unit
    # Every function is taught, practised and revisited across the course.
    for i in range(1, 13):
        assert sum(i in v for v in FUNCTION_COVERAGE.values()) >= 3, i
    return True


if __name__ == "__main__":
    validate_framework()
    print("CURRICULUM FRAMEWORK OK: 8 units, 3 consolidated core-session "
          "blueprints + 1 Studio blueprint, 8 x 70-minute stages, "
          "12 speaking functions, 9 course outcomes")
