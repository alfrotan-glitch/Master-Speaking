#!/usr/bin/env python3
"""Single source of truth for the final Master Speaking QA completion layer.

All wording used by the revised books, generated curriculum documents and
final QA reports lives here. The module intentionally contains no layout code:
`render_curriculum.py` renders it, `export_curriculum_docs.py` exports it, and
`tools/validate_final_qa.py` checks the resulting files.
"""
from __future__ import annotations

import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_framework as CF
import speaking_enrichment as SE
import delivery_model as DM
from offline_listening import OFFLINE

AUDIT_DATE = "14 December 2026"

EDITORIAL_STYLE = (
    "International English with consistent US spelling, sentence case for "
    "instructions, en dashes for ranges, one space after punctuation, and "
    "explicit source attribution. Technical ELT terms (CEFR, B1+, B2, C1, "
    "intelligibility, paraphrase, thought group) are retained. Spelling has "
    "been normalized; accent or pronunciation variety is never treated as an "
    "error. This is a machine-assisted editorial pass, not a senior human "
    "line edit."
)

# Style normalization is deliberately explicit and reversible. Longer forms
# precede shorter forms so a word is never corrected twice.
STYLE_REPLACEMENTS = [
    (r"\bpractising\b", "practicing"), (r"\bpractised\b", "practiced"),
    (r"\bpractises\b", "practices"), (r"\bpractise\b", "practice"),
    (r"\bsummarising\b", "summarizing"), (r"\bsummarised\b", "summarized"),
    (r"\bsummarises\b", "summarizes"), (r"\bsummarise\b", "summarize"),
    (r"\brecognising\b", "recognizing"), (r"\brecognised\b", "recognized"),
    (r"\brecognises\b", "recognizes"), (r"\brecognise\b", "recognize"),
    (r"\brealising\b", "realizing"), (r"\brealised\b", "realized"),
    (r"\brealises\b", "realizes"), (r"\brealise\b", "realize"),
    (r"\borganising\b", "organizing"), (r"\borganised\b", "organized"),
    (r"\borganises\b", "organizes"), (r"\borganise\b", "organize"),
    (r"\borganisational\b", "organizational"), (r"\borganisations\b", "organizations"),
    (r"\borganisation\b", "organization"),
    (r"\banalysing\b", "analyzing"), (r"\banalysed\b", "analyzed"),
    (r"\banalyse\b", "analyze"),
    (r"\bemphasising\b", "emphasizing"), (r"\bemphasised\b", "emphasized"),
    (r"\bemphasises\b", "emphasizes"), (r"\bemphasise\b", "emphasize"),
    (r"\bmodelling\b", "modeling"), (r"\bmodelled\b", "modeled"),
    (r"\bmodeller\b", "modeler"),
    (r"\btravelling\b", "traveling"), (r"\btravelled\b", "traveled"),
    (r"\btraveller\b", "traveler"),
    (r"\bbehavioural\b", "behavioral"), (r"\bbehaviour\b", "behavior"),
    (r"\blicences\b", "licenses"), (r"\blicence\b", "license"),
    (r"\bcentres\b", "centers"), (r"\bcentred\b", "centered"),
    (r"\bcentre\b", "center"),
    (r"\btowards\b", "toward"), (r"\bprogrammes\b", "programs"),
    (r"\bprogramme\b", "program"), (r"\bcolours\b", "colors"),
    (r"\bcolour\b", "color"), (r"\bfavourite\b", "favorite"),
    (r"\bfavours\b", "favors"), (r"\bfavour\b", "favor"),
    (r"\blabour\b", "labor"),
    (r"\brole plays\b", "role-plays"), (r"\brole play\b", "role-play"),
]

# Exact, auditable content corrections. These are applied to every generated
# DOCX after all authored sections have been inserted.
EDITORIAL_EXACT_EDITS = {
    # Research and evidence language (Unit 4 reading and all research toolboxes)
    "However, once people's basic needs are met, the connection between money and happiness becomes more complicated. Research suggests that after reaching a comfortable standard of living, earning more money does not always lead to greater life satisfaction. Instead, people often become accustomed to their higher income and begin wanting even more. This phenomenon is known as the hedonic treadmill, where increased wealth quickly becomes the new normal.":
        "However, once people's basic needs are met, the connection between money and happiness is more complicated. Research does not support one fixed income threshold for everyone. In a 2023 reanalysis of experience-sampling data, emotional well-being generally continued to rise with income, although a flattening pattern appeared among the least happy group. People also differ in how they adapt to change, so the 'hedonic treadmill' is a theory to discuss, not a universal rule.",
    "Another important factor is how people choose to spend their money. Studies indicate that spending money on meaningful experiences, such as traveling, learning new skills, or spending time with loved ones, often brings greater happiness than buying expensive possessions. Likewise, helping others through charity or generosity can create a stronger sense of purpose and personal satisfaction.":
        "Another important factor is how people choose to spend their money. Some studies in North America have found that people often report more satisfaction from meaningful experiences than from material possessions, although this is not true of every purchase or culture. A large cross-country survey also found an association between spending money on others and reported happiness in most, but not all, of the countries examined. These findings describe group patterns, not a guarantee for an individual.",
    "What is the \"hedonic treadmill\"?":
        "According to the passage, why is the 'hedonic treadmill' not a universal rule?",
    "Spending money on experiences may create longer-lasting happiness than buying possessions.":
        "Some studies suggest that people may report more satisfaction from meaningful experiences than from possessions.",
    "According to research,...": "A named source states that...",
    "Studies have shown that...": "The study I checked reports that...",
    "Experts believe that...": "One named writer argues that...",
    "Why do some experts believe systems are more effective than goals?":
        "Why might a writer argue that systems are more effective than goals? Name the evidence.",
    # Clearly label invented statistics and future scenarios (Unit 8)
    "If 80% of the world's English speakers were non-native speakers, would you still call English an “English-speaking world's language”?":
        "In a fictional scenario where 80% of the world's English speakers were non-native speakers, would you still call English an “English-speaking world's language”? The figure is invented for discussion.",
    "It is the year 2050. English is still the world's most widely used international language—but 90% of its users are non-native speakers.":
        "In this fictional 2050 scenario, imagine that English is still the world's most widely used international language and that 90% of its users are non-native speakers. These figures are invented for discussion, not research findings.",
    # Source-naming and research hygiene
    "Conduct research before your presentation.":
        "Before presenting, research the topic. Record the author, date and source for each factual claim; do not use an unnamed 'experts say' frame.",
    # Personal disclosure and cultural generalization: Unit 1
    "Activity 3 – Personal Connection": "Activity 3 – Fictional Connection",
    "Give one personal example.": "Give one fictional or third-person example.",
    "Think of a time someone listened well to you, or invent a situation. What did the listener actually do? Compare behaviors rather than personalities.":
        "Imagine a fictional situation in which someone listens well. What did the listener actually do? Compare behaviors rather than personalities.",
    # Unit 2
    "Activity 3: Personal Reflection": "Activity 3: Fictional Reflection",
    "Have you ever achieved a difficult goal? What helped you succeed?":
        "In a fictional case, what could help a learner achieve a difficult goal? Give two practical actions.",
    "Have you ever achieved a difficult goal? What was it?":
        "In a fictional case, what might make a goal difficult to achieve? Explain one obstacle.",
    "Have you ever worked tirelessly to achieve something? What was the result?":
        "In a fictional story, a person works very hard toward a goal. What result might follow, and what could the person learn?",
    "What is one goal you have this year? What will you do to go the extra mile and achieve it?":
        "In a fictional case, a learner sets one goal for this year. What observable weekly action could support it?",
    "What is your biggest objective in learning English? How will you achieve it?":
        "In a fictional case, what might be a learner's main objective in studying English, and what weekly action could support it?",
    "If you could change one habit in your life today, what would it be?":
        "In a fictional case, what habit might a learner change, and what observable first step could help?",
    "Which approach do you personally believe is more effective? Why?":
        "Which approach is better supported by the evidence you found? Why?",
    "Think of a successful person you admire. Which expressions from today's lesson describe that person best?":
        "Choose a well-known public figure or a fictional character. Which expressions from today's lesson describe that person best? Use public or invented information only.",
    # Unit 3
    "Do you agree or disagree? Support your opinion with examples from your own experience or from people you know.":
        "Do you agree or disagree? Support your opinion with fictional, third-person or public examples.",
    "Explain your own opinion.": "Explain your reasoned view.",
    # Unit 4
    "What gives you the greatest sense of happiness in your life?":
        "What kinds of everyday experiences might give a fictional character a sense of well-being? Explain one reason.",
    "If you received a large amount of money today, how would you spend it?":
        "In a fictional case, a character receives an unexpected sum of money. What are two responsible options? Explain one trade-off.",
    "Do you think people in your community value money more than happiness? Explain.":
        "In a fictional community, some residents appear to value income more than well-being. What might explain this, and what evidence would you need before judging?",
    "How can young people achieve financial security without sacrificing their well-being?":
        "In a fictional case, what could a young adult consider when balancing income, study time and well-being?",
    "Do you usually put money aside or spend it immediately? Why?":
        "In a fictional case, a person receives a small monthly allowance. What are two possible ways to manage it, and what trade-off does each involve?",
    "If you suddenly received a large amount of money, what would you do first?":
        "In a fictional case, a character suddenly receives a large amount of money. What should the character check before deciding? Explain one risk.",
    "In your opinion, how much money does a person need to live comfortably?":
        "What factors could make a 'comfortable income' differ between two fictional places? Avoid naming an amount without a source.",
    "Do you think the speaker's findings hold true in your country? Why or why not?":
        "What evidence would be needed to decide whether the speaker's findings apply in another country? Do not assume that they do.",
    "What does your country's culture teach about money and happiness?":
        "In a fictional country, what might public messages suggest about money and happiness? What evidence would you need before making a claim?",
    "Have you ever pooled your money with friends or classmates to buy something for another person? If not, would you like to? Why?":
        "In a fictional case, a group pools a small amount of money for a shared gift. What should they agree on first? Discuss without referring to personal finances.",
    # Unit 5
    "Why are people becoming increasingly dependent on technology?":
        "Why might some people become increasingly dependent on technology? What evidence would you need before treating this as a general trend?",
    # Unit 6
    "How have expectations of marriage changed compared with previous generations?":
        "In two fictional generations, how might expectations of a long-term partnership differ? What evidence would you need before generalizing?",
    "Should married couples have completely shared finances or some financial independence?":
        "In a fictional case, what are two possible ways for partners to organize expenses? Discuss advantages without referring to anyone's real finances.",
    "Do you think couples should spend most of their free time together?":
        "In a fictional partnership, what balance of shared and separate activities might work? Explain two possible views.",
    "Can being too emotionally involved in your partner's problems become unhealthy?":
        "In a fictional case, how could a supporter remain caring without taking full responsibility for another person's problem?",
    "If two people genuinely love each other but have completely different values, goals, and lifestyles, should they stay together?":
        "In a fictional case, two long-term partners discover different values and goals. What communication steps could help them understand the difference?",
    # Unit 7 / Unit 8
    "What aspects of your culture should never disappear?":
        "In a fictional community, which cultural practices might residents want to preserve, and why? Do not speak for a real group.",
    "What things from other countries have become popular in your country? Think about food, clothes, music, movies, technology, or lifestyle.":
        "In a fictional country, what imported products or ideas might become popular? Use invented examples and explain one possible reason.",
    "What foreign foods, music, movies, or fashion are popular in your community?":
        "In a fictional community, what imported cultural products might be popular? Use invented examples.",
    "How has the internet made your life more international?":
        "In a fictional case, how might the internet make a person's studies or work more international?",
    # Legacy video/listening wording that survives outside the retired blocks
    "First Viewing": "First listening",
    "Second Viewing": "Second listening",
    "Watch the video again.": "Listen to the passage again.",
    "Before watching, predict the answers.": "Before listening, predict the answers.",
    # Front matter and discussion prompts that still assumed a required video.
    "You will listen to authentic speakers": "You will listen to original teacher-read passages",
    "Some videos may introduce ideas you disagree with.": "Some passages and optional videos may introduce ideas you disagree with.",
    "which strategy from the video": "which strategy from the passage",
    "Which idea from the video": "Which idea from the passage",
    "Which systemic risk mentioned in the video": "Which systemic risk mentioned in the passage",
    "Which prediction in the video": "Which prediction in the passage",
}

# Research sources were checked against accessible publisher, PubMed, ERIC or
# institutional records on the audit date. Abstracts and records support the
# qualified course wording; they do not support universal prescriptions.
RESEARCH_SOURCES = [
    {
        "id": "S1",
        "citation": "Killingsworth, M. A., Kahneman, D., & Mellers, B. (2023). Income and emotional well-being: A conflict resolved. PNAS, 120(10), e2208661120.",
        "url": "https://pubmed.ncbi.nlm.nih.gov/36857342/",
        "doi": "10.1073/pnas.2208661120",
        "supports": "A 2023 adversarial reanalysis found a flattening pattern only among the least happy group; happiness generally rose with log income and accelerated for the happiest group.",
        "limits": "US employed-adult experience-sampling data; emotional well-being is not the same as life satisfaction; no universal income threshold.",
    },
    {
        "id": "S2",
        "citation": "Diener, E., Lucas, R. E., & Scollon, C. N. (2006). Beyond the hedonic treadmill: Revising the adaptation theory of well-being. American Psychologist, 61(4), 305–314.",
        "url": "https://eric.ed.gov/?id=EJ741724",
        "doi": "10.1037/0003-066X.61.4.305",
        "supports": "Adaptation varies by person, event and well-being measure; set points are not neutral and can change under some conditions.",
        "limits": "Theoretical review, not a classroom intervention or a claim that everyone quickly returns to a fixed level.",
    },
    {
        "id": "S3",
        "citation": "Mauss, I. B., Tamir, M., Anderson, C. L., & Savino, N. S. (2011). Can seeking happiness make people unhappy? Paradoxical effects of valuing happiness. Emotion, 11(4), 807–815.",
        "url": "https://pubmed.ncbi.nlm.nih.gov/21517168/",
        "doi": "10.1037/a0022010",
        "supports": "In two small female US samples, experimentally induced valuing happiness reduced a positive reaction to a happy film; disappointment mediated the effect.",
        "limits": "Small, specific samples and a laboratory induction; does not show that wanting happiness is always harmful.",
    },
    {
        "id": "S4",
        "citation": "Aknin, L. B., et al. (2013). Prosocial spending and well-being: Cross-cultural evidence for a psychological universal. Journal of Personality and Social Psychology, 104(4), 635–652.",
        "url": "https://pubmed.ncbi.nlm.nih.gov/23421360/",
        "doi": "10.1037/a0031578",
        "supports": "Gallup World Poll data from 136 countries showed a positive association between prosocial spending and subjective well-being in 120 countries after controls; experiments in a few countries suggested causal effects in those settings.",
        "limits": "The survey is correlational; association was not positive in every country; experimental causality is limited to the studied settings. No country-specific claim is made.",
    },
    {
        "id": "S5",
        "citation": "Van Boven, L., & Gilovich, T. (2003). To do or to have? That is the question. Journal of Personality and Social Psychology, 85(6), 1193–1202.",
        "url": "https://pubmed.ncbi.nlm.nih.gov/14674824/",
        "doi": "10.1037/0022-3514.85.6.1193",
        "supports": "Several surveys and laboratory studies in North America found that participants often reported more happiness from experiential purchases than material purchases.",
        "limits": "Self-report and limited samples; not a universal rule for every purchase, person or culture.",
    },
]

CLAIMS = [
    {
        "id": "C1", "location": "Unit 4 reading, paragraph 2", "kind": "Research claim",
        "original": "A comfortable income produces a general plateau in life satisfaction; increased wealth quickly becomes the new normal.",
        "finding": "Overstated. S1 contradicts a simple universal plateau; S2 says adaptation varies.",
        "action": "Rewritten with named 2023 finding, varied adaptation and no fixed threshold.",
        "sources": ["S1", "S2"], "status": "Corrected and cited",
    },
    {
        "id": "C2", "location": "Unit 4 reading, paragraph 3", "kind": "Research claim",
        "original": "Studies indicate that experiences often bring greater happiness than possessions.",
        "finding": "Partly supported by S5 in limited North American samples; 'often' needed source and population qualification.",
        "action": "Rewritten as 'Some studies in North America have found...' with an explicit non-universal caveat.",
        "sources": ["S5"], "status": "Qualified and cited",
    },
    {
        "id": "C3", "location": "Unit 4 reading, paragraph 3", "kind": "Research claim",
        "original": "Helping others through charity or generosity can create a stronger sense of purpose.",
        "finding": "S4 supports a cross-country association and limited experimental effects, not a universal causal prescription.",
        "action": "Rewritten as a group association in most, but not all, countries; no individual guarantee.",
        "sources": ["S4"], "status": "Qualified and cited",
    },
    {
        "id": "C4", "location": "Unit 3 legacy listening True/False", "kind": "Research claim",
        "original": "Research suggests that constantly chasing happiness may create additional negative emotions.",
        "finding": "S3 supports only a narrow experimental effect in two small female US samples; the sentence was also tied to an unverified video.",
        "action": "Retired with all video-dependent questions. S3 is recorded for teacher background only.",
        "sources": ["S3"], "status": "Removed from assessed material",
    },
    {
        "id": "C5", "location": "Unit 4 legacy listening multiple choice", "kind": "Statistical/source claim",
        "original": "According to the Gallup survey, people who donated money to charity generally reported higher levels of happiness.",
        "finding": "Directionally consistent with S4 but phrased as an unqualified survey fact and tied to an unverified recording.",
        "action": "Retired from the Student Book; S4 records the 136-country association and its limitations.",
        "sources": ["S4"], "status": "Removed from assessed material",
    },
    {
        "id": "C6", "location": "Unit 6 legacy listening True/False", "kind": "Numerical claim",
        "original": "The speaker's research involved 450 couples.",
        "finding": "Attributed to an external speaker; no source, transcript or playback was verifiable in this environment.",
        "action": "Retired with all video-dependent questions; no substitute number invented.",
        "sources": [], "status": "Removed; not replaced with a fabricated statistic",
    },
    {
        "id": "C7", "location": "Unit 8 discussion, 80% / 2050 / 90%", "kind": "Fictional scenario",
        "original": "Figures were presented without an explicit fictional label.",
        "finding": "The numbers are invented thought-experiment inputs, not demographic findings.",
        "action": "Both prompts now say 'fictional scenario' and 'invented for discussion, not research findings'.",
        "sources": [], "status": "Labeled fictional",
    },
    {
        "id": "C8", "location": "Five Presentation Toolbox lists", "kind": "Evidence-language frame",
        "original": "According to research,... / Studies have shown that... / Experts believe that...",
        "finding": "Unnamed appeals to authority; not verifiable claims by themselves but encourage unsupported presentations.",
        "action": "Replaced with source-naming frames; research task now requires author, date and source.",
        "sources": [], "status": "Rewritten",
    },
    {
        "id": "C9", "location": "Unit 2 research prompt", "kind": "Attributed expert opinion",
        "original": "Why do some experts believe systems are more effective than goals?",
        "finding": "Vague 'experts believe' appeal; no source named.",
        "action": "Rewritten as 'Why might a writer argue...? Name the evidence.'",
        "sources": [], "status": "Rewritten",
    },
    {
        "id": "C10", "location": "Offline passages, role cards and Studios", "kind": "Fictional educational scenario",
        "original": "Farid, Mina, Omid, Zahra, Laila, Haroon, a 30,000-afghani grant, a microphone order and an interview panel.",
        "finding": "These are invented teaching scenarios, not factual case studies or claims about Afghanistan.",
        "action": "Inventory explicitly classifies them as fictional; no Afghan cultural or economic claim is inferred from them.",
        "sources": [], "status": "Labeled fictional",
    },
    {
        "id": "C11", "location": "Course level statements", "kind": "CEFR reference",
        "original": "B1+–B2 entry, independent B2 target, C1-oriented extensions.",
        "finding": "CEFR is used as a transparent planning reference, not a certification or score equivalence.",
        "action": "Retained with an explicit no-certification, no-official-CEFR-award statement in both books and reports.",
        "sources": [], "status": "Qualified",
    },
    {
        "id": "C12", "location": "Assessment system", "kind": "Score interpretation",
        "original": "Six criteria x 1–4 = /24.",
        "finding": "No validation sample exists; /24 is not an official CEFR level or a proven reliable measure.",
        "action": "Retained as an internal criterion-referenced record; parallel-form, moderation and caution statements added.",
        "sources": [], "status": "Qualified",
    },
    {
        "id": "C13", "location": "Foreword, How to Use This Book and post-listening discussion", "kind": "Course-route wording",
        "original": "Front matter said learners would listen to authentic speakers; some discussions asked which strategy, idea, prediction or risk came from the video.",
        "finding": "The eight core listening routes are original teacher-read passages. Third-party videos are optional, unverified and not assessed.",
        "action": "Rewritten to name the original passage route, describe videos as optional, and remove discussion questions that required an unverified recording.",
        "sources": [], "status": "Rewritten",
    },
]

IMPLEMENTATION = {
    "institutional_evidence": "The course leader corrected the delivery model on 14 December 2026: 2 months, 8 teaching weeks, 4 days per week, 32 sessions, 70 minutes per session, 2,240 minutes = 37 hours and 20 minutes. Earlier alternative pacing assumptions and the previously implemented model are superseded historical evidence; they are not operative delivery guidance.",
    "structure": "24 core sessions + 8 assessed Speaking Studios = 32 taught sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes. One unit is delivered each week: three consolidated core sessions on Days 1–3 and one Studio on Day 4.",
    "duration": DM.DELIVERY_MODEL["duration"],
    "schedule": DM.DELIVERY_MODEL["schedule"],
    "sessions": DM.SESSION_COUNT,
    "minutes_per_session": DM.SESSION_MINUTES,
    "total_minutes": DM.TOTAL_MINUTES,
    "total_hours": DM.TOTAL_HOURS,
    "calendar": DM.DELIVERY_MODEL["calendar"],
    "calculation": DM.DELIVERY_MODEL["calculation"],
    "placement": DM.DELIVERY_MODEL["placement"],
    "assessment_fit": "Placement is before Session 1 and is not a counted hour. Baseline Form A is inside Session 1; unit Studios and progress records occur in Sessions 4, 8, 12, 16, 20, 24, 28 and 32; mid-course moderation is in Session 16; final Form B is inside Session 31; the Unit 8 capstone and completed progress record are in Session 32.",
    "grammar": DM.DELIVERY_MODEL["grammar"],
    "essential": [
        "A measurable spoken outcome in every one of the 32 sessions.",
        "Exactly 70 minutes of planned activity per session and 2,240 minutes / 37 hours and 20 minutes in total.",
        "At least 42 minutes (60%) of active student speaking in every session, verified by explicit stage talk allocations.",
        "Eight timed stages in every plan: warm-up/retrieval, listening/model input, vocabulary/useful expressions, guided speaking, pair/group interaction, main performance, feedback/correction, and exit task/homework.",
        "Two listens to an original offline passage, with a matched answer key and an oral follow-up.",
        "The six-criterion /24 rubric, criterion-level evidence and one next action.",
        "The unscripted Studio twist, assessed performance, feedback and repeat-and-improve step.",
        "Fictional/third-person options for sensitive topics and a no-disclosure rule.",
    ],
    "optional": [
        "Third-party videos, only after local playback/caption/rights checks; never graded.",
        "Extra C1-oriented objections, alternative interpretations and peer-facilitator roles.",
        "A short optional Grammar for Special Speaking pattern focus of 5–10 minutes; it never becomes a session.",
        "Extra research sources or a second recording for a learner's portfolio.",
    ],
    "scenarios": [
        {
            "name": "Confirmed four-day TOEFL House delivery model",
            "frequency": "4 sessions per week",
            "length": "70 minutes",
            "duration": "2 months / 8 teaching weeks / 32 sessions / 37 hours and 20 minutes",
            "pattern": "Weeks 1–8: one unit per week. Days 1–3 are consolidated core sessions; Day 4 is the assessed Speaking Studio. Month 1 = Units 1–4 / Sessions 1–16; Month 2 = Units 5–8 / Sessions 17–32.",
            "adjustment": "No alternative pacing is authorized. The 40 original core lessons are consolidated into 24 core sessions; if time is lost, move reading preparation or vocabulary review to homework. Never cancel a Studio, assessed performance, feedback, follow-up questions or repeat-and-improve stage.",
        },
    ],
    "decision_rules": [
        "Protect the exact 32-session sequence: no duplicated, missing or extra sessions.",
        "Keep every session at 70 minutes and every stage at its authored timing; never substitute a shorter plan.",
        "If a class falls behind, combine reading and vocabulary preparation as homework; never cancel the Studio or assessed speaking.",
        "If a learner cannot sustain a 30-second turn, use frames, extra keyword preparation and a fictional example, then repeat the same task.",
        "If a learner already sustains two minutes, add an unscripted objection, an alternative interpretation or a peer-facilitator role.",
        "If internet or audio fails, use the unit's original teacher-read passage and its key; do not grade unavailable media.",
        "Before any external claim of CEFR alignment, a qualified reviewer must examine placement and performance samples.",
    ],
}

ASSESSMENT_SCHEDULE = list(DM.ASSESSMENT_EVENTS)

PARALLEL_FORMS = {
    "principle": "Forms A and B are parallel progress-comparison tasks. They use different fictional prompts but the same task type, preparation, timing, interaction moves, cognitive load, six criteria and /24 scale. They are not claimed to be statistically equivalent or validated for reliability.",
    "conditions": "2 minutes of keyword preparation (no script); 60-second individual response; one unscripted examiner follow-up; one clarification question from the learner; up to 30 seconds for the examiner interaction; same recording/observation conditions; all six criteria scored 1–4.",
    "forms": [
        {
            "form": "A — Baseline", "when": "Session 1, integrated into the 70-minute lesson (placement occurs before Session 1)",
            "prompt": "A learning center has one free hour each week. Recommend one way to use it so that a mixed-level speaking class can help every learner practice. Give a reason, one concrete or fictional example, one alternative you considered, and one question you would ask the learners before deciding.",
            "examiner_followup": "What would you change if half the class could not attend?",
            "required_moves": "Recommendation, reason, example, alternative, decision, one clarification question, one spontaneous response.",
        },
        {
            "form": "B — Final", "when": "Session 31, inside the 70-minute lesson and before the Session 32 capstone",
            "prompt": "A community library has one free hour each week. Recommend one way to use it so that a mixed-level conversation group can help every member speak. Give a reason, one concrete or fictional example, one alternative you considered, and one question you would ask the members before deciding.",
            "examiner_followup": "What would you change if half the group could not attend?",
            "required_moves": "Recommendation, reason, example, alternative, decision, one clarification question, one spontaneous response.",
        },
    ],
    "equivalence": [
        ["Feature", "Form A", "Form B", "Comparison decision"],
        ["Setting", "Learning center / speaking class", "Community library / conversation group", "Same familiar institution type; different topic nouns"],
        ["Preparation", "2 min, keywords only", "2 min, keywords only", "Matched"],
        ["Individual speech", "60 seconds", "60 seconds", "Matched"],
        ["Interaction", "1 unscripted follow-up + 1 learner question", "1 unscripted follow-up + 1 learner question", "Matched"],
        ["Cognitive demand", "Recommend, justify, exemplify, consider an alternative, decide", "Recommend, justify, exemplify, consider an alternative, decide", "Matched"],
        ["Criteria", "Six criteria, 1–4 each, /24", "Six criteria, 1–4 each, /24", "Matched"],
        ["Content", "Fictional; no private disclosure", "Fictional; no private disclosure", "Matched"],
    ],
    "capstone": "The Unit 8 capstone is the Session 32 assessed Speaking Studio: a richer 90-second argument with two unscripted questions. It uses the same six criteria but is not the parallel Form B progress comparison; do not compare its raw total directly with Form A.",
}

ASSESSMENT_ADMIN = {
    "scoring": [
        "Score only observable evidence from this performance; do not score personality, accent identity, length for its own sake, or a general impression.",
        "Record one short quotation, paraphrase or described behavior for each criterion before assigning a level.",
        "Use all four levels. A level 4 does not require nativelike pronunciation; it requires the descriptor's observable behavior.",
        "Add the six criterion levels for an internal /24 record. Do not translate /24 into a CEFR level, TOEFL score or pass/fail certificate.",
        "If a criterion was not observable because of an administration error, observe another comparable turn instead of guessing.",
    ],
    "sample_evidence": [
        "Fluency: 'The learner produced three connected 20-second turns; one 3-second pause did not require listener repair.'",
        "Vocabulary: 'The learner used “trade-off” accurately and paraphrased “fallback” as “a second plan” when the first word failed.'",
        "Grammar: 'Two agreement errors occurred, but time and condition relationships remained clear without teacher repair.'",
        "Pronunciation: 'Word stress obscured one key term; the learner repeated it with clearer thought grouping and the listener understood.'",
        "Interaction: 'The learner asked “What do you mean by fair?” and paraphrased the answer before disagreeing.'",
        "Task achievement: 'The 60-second response included a recommendation, reason, example, alternative and decision; the challenge answer was brief but relevant.'",
    ],
    "moderation": [
        "At the start of each scoring cycle, two teachers independently score the same two recorded or observed performances when a second teacher is available.",
        "Discuss any criterion differing by more than one level, cite the descriptor and evidence, and record the agreed decision.",
        "Keep anonymized samples and the evidence grid for internal moderation; do not publish reliability coefficients without a validation study.",
        "If only one teacher is available, rescore one sample after 48 hours and note any changed level with a reason.",
    ],
    "borderline": [
        "Write the exact evidence beside the two adjacent descriptors.",
        "Choose the higher level only when its observable behavior is present; if evidence for the higher level is missing, choose the lower level.",
        "Do not average two criteria, split a level, or award a half point.",
        "If the decision would change the total by one point but the evidence is genuinely tied, ask for a second rating or a new comparable turn.",
        "Record 'borderline 2/3' or 'borderline 3/4' and one sentence of rationale on the progress record.",
    ],
    "fair_comparison": [
        "Use Form A at baseline and Form B at final with the same preparation, timing, interlocutor moves and recording conditions.",
        "Do not teach either prompt, reuse the same example, or let learners read a prepared script.",
        "Compare criterion-level evidence and conditions first; describe total-score change cautiously.",
        "Note absence, illness, audio failure or a different interlocutor; exclude that administration from progress claims.",
        "A /24 total is an internal criterion-referenced record, not an official CEFR level or proof of reliability.",
    ],
    "progress_fields": [
        "Learner / class / date", "Form A or Form B / capstone / unit / mid-course",
        "Prompt and task type", "Preparation time and speaking time",
        "Administration conditions checked (prep, timing, interlocutor moves, audio)",
        "Six criterion levels /4 and total /24", "Evidence for two borderline decisions",
        "One observed strength (exact words or behavior)", "One concrete next action",
        "Moderator / date / agreed changes", "Learner self-check and transfer action",
    ],
}

RUBRIC_BOUNDARY_EVIDENCE = [
    {
        "criterion": "Fluency and coherence",
        "level2": "Three or more long pauses; listener asks what comes next.",
        "level3": "Required turn sustained with some hesitation; main ideas connected.",
        "level4": "Connected turns with brief natural hesitation and clear signposts; no listener reconstruction.",
        "borderline": "If hesitation is frequent but the listener never has to repair, compare with the level 3 wording before choosing 2.",
    },
    {
        "criterion": "Vocabulary range and appropriateness",
        "level2": "General words repeat and a wrong choice obscures meaning at least once.",
        "level3": "Sufficient topic vocabulary; a vague choice does not obscure the message.",
        "level4": "Flexible, precise topic/interaction language plus successful paraphrase of a missing word.",
        "borderline": "One successful paraphrase plus precise topic language distinguishes 4 from a merely sufficient 3.",
    },
    {
        "criterion": "Grammatical control",
        "level2": "Repeated common-structure errors cause ambiguity; teacher repair is needed.",
        "level3": "Some errors, but time, condition and agreement remain understandable.",
        "level4": "Range with good control; rare meaning-affecting errors are self-corrected.",
        "borderline": "Score meaning, not error count; an error that the listener understood belongs at 3, not 2.",
    },
    {
        "criterion": "Pronunciation and intelligibility",
        "level2": "Frequent unclear stretches; listener often needs repetition.",
        "level3": "Generally intelligible; one unclear phrase is repaired when prompted.",
        "level4": "Consistently intelligible; stress and thought groups help the listener; unclear stretch repaired independently.",
        "borderline": "A strong regional accent is irrelevant. Ask whether repair was independent (4) or prompted (3).",
    },
    {
        "criterion": "Interaction and communication strategies",
        "level2": "Delayed or unrelated responses; clarification depends on others.",
        "level3": "Relevant response, a follow-up question and clarification when asked.",
        "level4": "Direct response, genuine follow-up, accurate paraphrase/clarification and help to the exchange.",
        "borderline": "A scripted question does not prove level 4; look for a question that responds to the partner's actual words.",
    },
    {
        "criterion": "Task achievement",
        "level2": "A required move is missing, off-target or the time limit is substantially missed.",
        "level3": "Main task completed; one required move underdeveloped but message achieved.",
        "level4": "All required moves within time plus a relevant response to a challenge.",
        "borderline": "Check the prompt's move list first; a fluent but incomplete answer cannot be level 4.",
    },
]

CULTURAL_UNIT_REVIEW = [
    (1, "Communication", "Listening examples could invite personal or family disclosure.",
     "Renamed 'Personal Connection' and replaced the recall prompt with a fictional listener scenario.",
     "A fictional classmate describes a difficult day; learners discuss observable listening behaviors.",
     "Local reviewer: confirm that a mixed-gender pair discussion about listening is appropriate."),
    (2, "Goals and habits", "'Have you ever' goals, success and personal objectives can pressure disclosure.",
     "Five personal-history prompts changed to fictional or public-figure cases; reflection renamed.",
     "A fictional learner sets a weekly recording routine; a public figure is discussed using public information only.",
     "Local reviewer: confirm goal examples do not imply a particular family or employment norm."),
    (3, "Emotional intelligence", "Emotion prompts requested examples from the learner's own experience or people they know.",
     "Changed to fictional, third-person or public examples; retired unverified video-dependent happiness claim.",
     "A fictional deadline misunderstanding is analyzed with 'I' statements and a repair question.",
     "Local reviewer/ELT specialist: confirm emotion vocabulary is suitable for the class."),
    (4, "Money and happiness", "Income, savings, charity, community values and national culture prompts risk privacy and unsupported generalization.",
     "Personal finance prompts rewritten as fictional budget cases; overclaims qualified; video-dependent Gallup and lottery questions retired.",
     "A fictional 30,000-afghani learning-center grant; a fictional monthly allowance; a fictional country with public messages.",
     "Local reviewer: confirm money examples, currency and gender grouping; no claim about Afghan norms is made."),
    (5, "Artificial intelligence", "A prompt asserted that people are becoming increasingly dependent on technology.",
     "Rewritten as a hedged question requiring evidence; private-data scenarios remain fictional.",
     "A fictional student verifies an invented quotation and declines to upload names and grades.",
     "Local reviewer: confirm tool-access assumptions and privacy examples."),
    (6, "Relationships", "Marriage, shared finances, emotional involvement and value differences can be sensitive and may force private views.",
     "Third-person/fictional framing added; no dating, physical intimacy, family-conflict or debt disclosure required.",
     "Two fictional long-term partners discuss a shared study-room agreement and different goals.",
     "Local reviewer: confirm grouping choices; offer self-selected or single-gender groups without assuming a local rule."),
    (7, "Globalization", "Culture-preservation and imported-products prompts asked learners to speak for a real country or community.",
     "Changed to fictional communities/countries with invented examples and an evidence requirement.",
     "A fictional community chooses which practices to preserve; a fictional center compares two microphone suppliers.",
     "Local reviewer: confirm no example is read as a claim about Afghanistan or another real group."),
    (8, "English and opportunity", "80%/90% figures were unlabeled hypotheticals; questions about a learner's life and community could disclose private experience.",
     "Figures explicitly labeled fictional; personal internet/community prompts changed to fictional cases.",
     "A fictional 2050 language scenario; a fictional scholarship panel assesses clarification rather than accent.",
     "Local reviewer: confirm accent, gender and international-perspective examples are inclusive."),
]

CULTURAL_TEACHER_RULES = [
    "State the no-disclosure rule before Units 1, 3, 4, 6, 7 and 8; accept a fictional, hypothetical or third-person answer from any learner without asking why.",
    "Offer self-selected or single-gender groups for relationship, money and emotion tasks when learners prefer them; do not present any grouping rule as an Afghan cultural requirement.",
    "Never require a learner to describe their family, income, health, beliefs, marriage views, private experiences or community's values.",
    "Treat international perspectives as material to evaluate, not norms to adopt; do not ask a learner to represent a country, religion or culture.",
    "If a learner volunteers a personal story, thank them, do not probe, and return to the fictional case.",
    "Flag uncertain contextual matters for a local human reviewer; this edition makes no invented claim about Afghan culture.",
]

LISTENING_TEACHER_PROCEDURE = [
    "Preparation: print or display only the unit's offline questions; keep the original script and key in the Teacher's Book. Do not distribute the script before listening.",
    "First listening (3–4 min): read the passage once at a natural pace without interruption. Learners listen for the main idea and do not write.",
    "Second listening (4–5 min): read it again. Learners note keywords only, never a full transcript.",
    "Individual answers (5 min): learners answer every short-answer question in complete sentences.",
    "Pair check (4 min): partners compare evidence, paraphrase one answer and identify one disagreement.",
    "Feedback (4 min): use the Teacher's Book key; accept equivalent wording when the meaning is supported by the passage. Mark suggested discussion answers as illustrative, not exclusive.",
    "Speaking transfer (8–10 min): use the after-listening interaction question, one follow-up question and one improved 30–45-second retell.",
    "Offline fallback: the core task needs no internet, video, caption or third-party transcript. External pages are optional enrichment only and are never scored.",
]

LISTENING_AUDIT_ROWS = [
    (
        unit,
        OFFLINE[unit]["title"],
        "TOEFL HOUSE original" if unit == 1 else "TOEFL HOUSE original + optional external page",
        "Offline script, questions and key in both books" if unit == 1 else "Offline script, questions and key in Teacher's Book; questions in Student Book",
        row[2] or "Not applicable — original passage",
        "Not verifiable in this environment; no Afghanistan availability claim" if row[2] else "Not applicable — teacher-read",
        "Not required" if unit == 1 else "Captions NOT VERIFIED",
        "Original text supplied; no third-party transcript" if unit == 1 else "Third-party transcript NOT reproduced; availability/accuracy NOT VERIFIED",
        "No third-party permission needed" if unit == 1 else "Link only; reuse/translation permission NOT VERIFIED",
        "Video-dependent questions retired; 4–5 short-answer items aligned to the offline passage with a complete key",
        OFFLINE[unit]["title"],
        "Two teacher readings, keyword notes, pair evidence check, Teacher's Book key, oral retell and follow-up question; no external media required",
    )
    for unit, row in ((r[0], r) for r in SE.LISTENING_ROWS)
]

ACTIVITY_GUIDANCE = [
    {
        "family": "Reading and vocabulary",
        "student_activities": "Chapter 1 reading, Vocabulary Preview/Check, Reading Comprehension, Speaking through Reading, Think–Pair–Share",
        "guidance": "Set one speaking purpose before reading. Pre-teach no more than four blocking words. After reading, require a 30–45-second oral answer with a reason and an example; do not read the passage aloud line by line.",
        "answers": "For closed items, derive the answer from the printed passage and ask learners to quote or point to the line. Discussion answers are illustrative and non-exclusive.",
        "grouping": "Individual keyword notes, then simultaneous pairs; one short volunteer model.",
        "timing": "Within Core A / Session 1 of each unit; 46 of 70 minutes are planned learner talk.",
        "differentiation": "B1+ support: a three-part frame and one extra minute of keyword preparation. C1 extension: challenge one assumption and qualify the claim.",
    },
    {
        "family": "Original offline listening",
        "student_activities": "Before Listening, Listening Strategy, Listening Comprehension, Group Discussion, Retelling and summarizing",
        "guidance": "Use the two-reading procedure in the Teacher Listening Guide. Keep the script hidden until feedback. Follow every answer with a paraphrase, a follow-up question and an improved oral retell.",
        "answers": "Complete short-answer keys for all eight units are printed in the Teacher's Book. Equivalent wording is acceptable; suggested discussion answers are illustrative.",
        "grouping": "Whole-class listening, individual answers, pairs for evidence check, groups of three for transfer.",
        "timing": "Within Core B / Session 2 of each unit; 46 of 70 minutes are planned learner talk.",
        "differentiation": "B1+ support: keywords on the board and one repeated sentence. C1 extension: challenge a generalization and retell from another viewpoint.",
    },
    {
        "family": "Phrase bank and guided discussion",
        "student_activities": "Speaking Toolbox, Vocabulary Activation, Guided Discussion, Mini Debate, Speaking Challenge",
        "guidance": "Learners choose phrases they can actually say, not copy all ten. Require at least three genuine follow-up questions and one paraphrase before a vote or decision.",
        "answers": "No single correct opinion. Assess observable reason, example, response to a partner and repair; model alternative wording in under 20 seconds.",
        "grouping": "Rotating pairs, then groups of three or four with a rotating observer.",
        "timing": "Within Core B / Session 2 and Core C / Session 3 of each unit; 46 of 70 minutes are planned learner talk in each session.",
        "differentiation": "B1+ support: agree/disagree stems. C1 extension: facilitate, invite a quieter member and summarize two opposing views.",
    },
    {
        "family": "Pronunciation and presentation",
        "student_activities": "Pronunciation Clinic, Presentation Toolbox, Research Task, Organizing Your Presentation, Presentation Language",
        "guidance": "Model for no more than 60–90 seconds. Practice intelligibility, not accent imitation. Require keyword notes only, a first talk, two audience questions and an improved repeat.",
        "answers": "Research claims must name author, date and source. Presentation feedback uses two rubric criteria and one observable comment; peer comments are illustrative.",
        "grouping": "Pairs for rehearsal; groups of four as audience and questioners.",
        "timing": "Within Core C / Session 3 of each unit; 46 of 70 minutes are planned learner talk.",
        "differentiation": "B1+ support: a five-keyword outline and one signposting frame. C1 extension: an unscripted condition change and a revised conclusion.",
    },
    {
        "family": "Unit learning framework and homework",
        "student_activities": "Unit outcomes, four-session roadmap, Language model, Homework, Self-check",
        "guidance": "Read outcomes as observable actions, not as a lecture. Assign homework as a short spoken recording or a real-life transfer action; never as a full script to read aloud.",
        "answers": "Self-checks have no single correct answer; accept any specific, observable improvement.",
        "grouping": "Individual goal setting, then a 30-second pair check.",
        "timing": "Inside the 70-minute Session 1 warm-up plus 1–3 minutes at the end of each of the four weekly sessions.",
        "differentiation": "B1+ support: choose one outcome and one phrase. C1 extension: add an alternative interpretation to the homework recording.",
    },
    {
        "family": "Pronunciation workshop",
        "student_activities": "Short explanation, Examples, Teacher modeling, Controlled repetition, Guided practice, Communicative application, Self/peer feedback",
        "guidance": "Use the seven-part unit workshop. Keep explanation brief; move quickly to spoken examples, a communicative task and one intelligibility repair.",
        "answers": "Teacher models are examples, not the only acceptable pronunciation. Score intelligibility and repair, not accent identity.",
        "grouping": "Whole-class model, simultaneous pairs, one recorded sentence for self/peer feedback.",
        "timing": "5–7 minutes inside each of the three core sessions; revisited in the Day 4 Studio.",
        "differentiation": "B1+ support: two clear thought groups. C1 extension: apply the feature to an unscripted objection.",
    },
    {
        "family": "Fluency ladder",
        "student_activities": "Timed turns, Impromptu speaking, Retelling, Improved repeats, Simulation, Presentation, Assessed performance preparation",
        "guidance": "Use a visible timer, keywords only and a new partner for the improved repeat. Increase the communicative load, not just the number of seconds.",
        "answers": "Evidence is a delivered message, a follow-up and an observable change between attempts; there is no model answer to memorize.",
        "grouping": "Simultaneous pairs with rotating roles; one observer records two successful interaction moves.",
        "timing": "8–12 minutes per 70-minute session; progression from 30 seconds to two minutes across eight units.",
        "differentiation": "B1+ support: one extra keyword and a repeated frame. C1 extension: an unscripted twist and a second viewpoint.",
    },
    {
        "family": "Role cards and Studio preparation",
        "student_activities": "Studio warm-up, A/B role cards, Model exchange, Follow-up questions, Unscripted twist card, Reflection",
        "guidance": "Assign A/B roles, allow fictional examples, and require a first attempt and a repeat with one improvement. Do not turn role play into reading a model dialogue aloud.",
        "answers": "Model exchanges are illustrative. Accept any specific, realistic agreement or decision that satisfies the role-card goal.",
        "grouping": "A/B pairs for attempt 1; new pairs for attempt 2; groups of three for the twist.",
        "timing": "Core C / Session 3 of each unit, 70 minutes, 46 minutes planned learner talk.",
        "differentiation": "B1+ support: three-turn frame and one question stem. C1 extension: accurate paraphrase of a disagreed-with position.",
    },
    {
        "family": "Assessed Studio performance",
        "student_activities": "Timed assessed performance, unscripted question, criterion feedback, improved repeat, transfer",
        "guidance": "Administer the integrated Day 4 / 70-minute Studio session with the stated preparation and timing. Record six criterion levels and written evidence; use the borderline procedure where needed.",
        "answers": "No scripted answer. Score observable evidence against the six descriptors; peer feedback is illustrative and non-exclusive.",
        "grouping": "Timed individual turns inside simultaneous assessed pairs; other learners act as listeners/evidence recorders.",
        "timing": "Studio session, 70 minutes, 46 minutes planned learner talk.",
        "differentiation": "B1+ support is allowed before timing starts; C1 extension is an additional unscripted challenge, not extra marks.",
    },
    {
        "family": "Assessment, progress and reflection",
        "student_activities": "Baseline Form A, Unit records, Mid-course check, Final Form B, Capstone, Student Progress Record, Final reflection",
        "guidance": "Keep administration conditions constant for Forms A and B. Record evidence before scores, moderate borderline decisions, and ask for one transfer action after feedback.",
        "answers": "Rubric descriptors are authoritative; sample evidence is illustrative. /24 is internal evidence, not a CEFR level or certification.",
        "grouping": "Individual performance; paired self-check; teacher or second-rater moderation.",
        "timing": "Baseline Form A in Session 1; mid-course moderation in Session 16; final Form B in Session 31; capstone in Session 32; one row after every assessed performance.",
        "differentiation": "Support and extension change task conditions only when recorded; do not compare a modified administration as if it were parallel.",
    },
    {
        "family": "Listening/resource status and research notes",
        "student_activities": "Listening Resource Status, Printed publisher addresses, Research and claims notes, Optional external links",
        "guidance": "Explain that external videos are optional and unassessed. For research tasks, require author, date and source; distinguish fictional scenarios from factual claims.",
        "answers": "The claims inventory gives qualified wording and sources. No third-party transcript or caption accuracy is asserted.",
        "grouping": "Teacher briefing, then pairs evaluate one claim and one source.",
        "timing": "10 minutes at course start; 5-minute refresh before each research presentation.",
        "differentiation": "B1+ support: one provided source card. C1 extension: compare two sources and identify a limitation.",
    },
]

LESSON_ACTIVITY_COVERAGE = {
    "Core A": ["Reading and vocabulary", "Original offline listening",
               "Unit learning framework and homework", "Pronunciation workshop",
               "Fluency ladder"],
    "Core B": ["Original offline listening", "Phrase bank and guided discussion",
               "Role cards and Studio preparation", "Pronunciation workshop",
               "Fluency ladder", "Unit learning framework and homework"],
    "Core C": ["Pronunciation and presentation", "Role cards and Studio preparation",
               "Pronunciation workshop", "Fluency ladder",
               "Listening/resource status and research notes",
               "Unit learning framework and homework"],
    "Studio performance": ["Assessed Studio performance", "Fluency ladder",
                           "Assessment, progress and reflection"],
}

# The 70-minute plans carry explicit active learner-talk minutes in each of
# their eight stages. These are actual timings, not metadata or a proxy weight.
# Teacher modeling, silent reading and written reflection are not counted.
STT_STAGE_WEIGHTS = {
    stage: round(
        sum(timing[2] for timing in
            DM.SESSION_TIMINGS[DM.ACTIVE_TIMING_CODES[0]] if timing[0] == stage) /
        sum(timing[1] for timing in
            DM.SESSION_TIMINGS[DM.ACTIVE_TIMING_CODES[0]] if timing[0] == stage), 2)
    for stage in DM.SESSION_ARCHITECTURE
}

STT_EVIDENCE_CATEGORIES = [
    "Short paired speaking turns", "Oral vocabulary activation",
    "Listening followed by oral paraphrasing", "Follow-up questions",
    "Meaning negotiation and clarification", "Spontaneous response",
    "Presenting and peer questions", "Reflection and improved repeats",
]


def stt_rows():
    rows = []
    for blueprint in [*CF.CHAPTER_BLUEPRINTS, CF.STUDIO_SESSION_BLUEPRINT]:
        talk = sum(stage[4] for stage in blueprint["stages"])
        assert talk == blueprint["student_talk_minutes"]
        rows.append({
            "session": blueprint["lesson_label"],
            "minutes": blueprint["minutes"],
            "claimed": blueprint["student_talk_minutes"],
            "conservative": talk,
            "percent": round(100 * talk / blueprint["minutes"], 1),
            "evidence": "; ".join(DM.STAGE_TALK_EVIDENCE.values()),
        })
    return rows


def grammar_map_rows():
    functions = {
        1: "Ask, clarify and paraphrase", 2: "Describe routines and contingencies",
        3: "Soften requests and discuss alternatives", 4: "Compare options and build an argument",
        5: "Qualify claims and focus on evidence", 6: "Negotiate responsibilities and commitments",
        7: "Report sources and add concise detail", 8: "Tell a relevant story and manage a live exchange",
    }
    rows = []
    for unit, data in SE.GRAMMAR_INTEGRATION.items():
        if not isinstance(data, dict):
            continue
        for index, (lesson, title) in enumerate(data["lessons"]):
            rows.append({
                "lesson": lesson, "title": title, "unit": unit,
                "theme": CF.UNIT_CURRICULUM[unit]["theme"],
                "function": functions[unit],
                "timing": "5–8 min after attempt 1, inside a 70-minute session" if index == 0
                          else "5–10 min optional extension or homework; no extra session",
                "task": data["use"],
                "status": "Reinforcement — non-blocking" if index == 0
                          else "Optional extension — non-blocking",
                "why": data["why"], "avoid": data["avoid"],
            })
    return sorted(rows, key=lambda r: r["lesson"])


VALIDATION_BANNED_PHRASES = [
    "According to research,...", "Experts believe that...", "Studies have shown that...",
    "First Viewing", "Second Viewing", "According to the Gallup survey",
    "Research suggests that constantly chasing happiness",
    "hedonic treadmill, where increased wealth quickly becomes the new normal",
    "What does your country's culture teach about money",
    "What aspects of your culture should never disappear",
    "Have you ever pooled your money", "If 80% of the world's English speakers",
    "It is the year 2050. English is still", "approximately 40 taught sessions",
    "12–16 weeks at three sessions per week", "Five-lesson speaking roadmap",
    "Each of the five lessons per unit has its own objective",
    "Emmanuel Acho's main goal in college", "According to the Process Model",
    "what often happens to lottery winners", "Stuart Russell use to explain",
    "The speaker's research involved 450 couples", "Goldin say the future is unpredictable",
    "Ryan's friend's students teach her", "First Viewing: Listen only",
    "You will listen to authentic speakers",
    "Some videos may introduce ideas you disagree with.",
    "which strategy from the video", "Which idea from the video",
    "Which systemic risk mentioned in the video",
    "Which prediction in the video",
    "separate from the earlier video questions",
    "You will work with an authentic video or speech connected to the topic.",
    "Watch the video again.", "Before watching, predict the answers.",
    # Retired alternative pacing from the earlier planning-only implementation
    "60-minute lessons", "five 60-minute lessons", "60-minute plan",
    "60-minute studio", "60–75 minutes", "75–90 minutes",
    "ten-stage", "five-lesson", "five taught lessons", "48 teaching hours",
    "48 contact sessions", "12–16 weeks at three sessions per week",
    "16 teaching weeks", "12 teaching weeks", "24 teaching weeks",
    "3 sessions per week", "2 sessions per week",
    # Superseded six-day / 48-session model (historical audit quotes are allowed).
    "6 sessions per week", "6 days per week", "six sessions per week",
    "six-day week", "six-day", "six sessions per unit", "six-session roadmap",
    "48 sessions", "48 taught sessions", "48 session plans", "48 complete",
    "48 plans", "48-SESSION ACTIVE STUDENT TALK VERIFICATION",
    "48 x 70-minute sessions", "3,360 minutes", "56 instructional hours",
    "56 hours", "56-hour", "40 core lessons", "40 core sessions",
    "five core lessons", "five core sessions", "five taught lessons",
    "Days 1–5", "Day 6", "Session 47", "Session 48",
    "Sessions 1–24", "Sessions 25–48", "Sessions 1–48",
    "Standard A", "Intensive B", "Supported A+",
    "No institutional timetable is present in the repository",
    "The schedules below are explicit planning assumptions",
]

# Whole-word checks avoid false positives such as "programmed" containing
# "programme". British-form verbs are checked with their inflections.
STYLE_RESIDUAL_PATTERNS = [
    r"\bpractis(?:e|es|ed|ing)\b", r"\bsummaris(?:e|es|ed|ing)\b",
    r"\brecognis(?:e|es|ed|ing)\b", r"\brealis(?:e|es|ed|ing)\b",
    r"\borganis(?:e|es|ed|ing|ation|ational|ations)\b",
    r"\banalys(?:e|es|ed|ing)\b", r"\bemphasis(?:e|es|ed|ing)\b",
    r"\bmodell(?:ing|ed|er)\b", r"\btravell(?:ing|ed|er)\b",
    r"\bbehaviour(?:al)?\b", r"\blicences?\b", r"\bcentres?\b",
    r"\bcentred\b", r"\btowards\b", r"\bprogrammes?\b",
    r"\bcolours?\b", r"\bfavou?rites?\b", r"\bfavours?\b", r"\blabour\b",
    r"\brole plays?\b",
    # Retired session lengths. The digit guard prevents a false positive on
    # the confirmed total "2,240 minutes".
    r"(?<!\d)60 minutes\b", r"(?<!\d)60-minute\b",
    # Retired delivery-model wording. Historical audit records are explicitly
    # exempted in the QA validators; active books and current docs are not.
    r"\b48[- ]sessions?\b", r"\b48[- ]session\b",
    r"\b56[- ]hours?\b", r"\b3,360 minutes\b",
    r"\b40 core lessons\b", r"\b40 core sessions\b",
    r"\b(?:6|six)[ -](?:sessions?|days?)\s+per\s+week\b",
    r"\bsix-day\b", r"\bDay 6\b", r"\bDays 1[–-]5\b",
    r"\bfive core lessons\b", r"\bfive taught lessons\b",
    r"\bSession 47\b", r"\bSession 48\b",
    r"\bSessions 25[–-]48\b", r"\bSessions 1[–-]24\b",
]

VALIDATION_BANNED_STRINGS = VALIDATION_BANNED_PHRASES + STYLE_RESIDUAL_PATTERNS

OBSOLETE_RESEARCH_MARKERS = [
    "According to research,...", "Studies have shown that...",
    "Experts believe that...", "According to the Gallup survey",
    "Research suggests that constantly chasing happiness",
]


def normalize_text(text: str) -> str:
    """Apply the same style normalization to generated plain-text reports."""
    for pattern, replacement in STYLE_REPLACEMENTS:
        def _preserve(match):
            value = replacement
            if match.group(0)[:1].isupper():
                value = value[:1].upper() + value[1:]
            return value
        text = re.sub(pattern, _preserve, text, flags=re.IGNORECASE)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text


def redact_retired_wording(text):
    """Replace retired exact phrases in audit/report prose with a safe label.

    Full source data retains the original strings for regression checks. This
    helper prevents generated audit reports from reintroducing obsolete course
    wording while still showing that a documented correction was applied.
    """
    import re as _re
    for phrase in sorted(VALIDATION_BANNED_PHRASES, key=len, reverse=True):
        text = _re.sub(_re.escape(phrase), "[retired wording omitted]",
                       text, flags=_re.IGNORECASE)
    for pattern in STYLE_RESIDUAL_PATTERNS:
        text = _re.sub(pattern, "[retired wording omitted]", text,
                       flags=_re.IGNORECASE)
    return text


def claim_inventory_text(claim):
    """Safe in-book description of a retired claim for a mixed-audience table.

    The full source audit in `CLAIMS` and the generated claims-verification
    document quote retired wording as evidence. The Student and Teacher Books
    should not reproduce obsolete claims verbatim, so this helper describes the
    issue without reintroducing a banned phrase into the course text.
    """
    descriptions = {
        "C4": "A broad claim about pursuing happiness and negative emotions "
              "(retired wording omitted).",
        "C5": "An unqualified Gallup charity-and-happiness claim "
              "(retired wording omitted).",
        "C6": "An unsourced 450-couples claim about an external speaker "
              "(retired wording omitted).",
        "C8": "Three unnamed-authority research frames (retired wording omitted).",
        "C13": "Front matter and discussion prompts that treated an external "
               "video as the core listening route (retired wording omitted).",
    }
    return descriptions.get(claim["id"], claim["original"])


def validate_final_curriculum():
    assert list(OFFLINE) == list(range(1, 9)), sorted(OFFLINE)
    assert all(len(p["checks"]) >= 4 and p["talk"] and p["script"]
               for p in OFFLINE.values())
    assert [r[0] for r in LISTENING_AUDIT_ROWS] == list(range(1, 9))
    assert all(row[11] for row in LISTENING_AUDIT_ROWS)
    assert len({s["id"] for s in RESEARCH_SOURCES}) == len(RESEARCH_SOURCES)
    assert all(s["url"].startswith("https://") and s["doi"] and s["limits"]
               for s in RESEARCH_SOURCES)
    source_ids = {s["id"] for s in RESEARCH_SOURCES}
    assert all(ref in source_ids for claim in CLAIMS for ref in claim["sources"])
    assert len(PARALLEL_FORMS["forms"]) == 2
    assert PARALLEL_FORMS["forms"][0]["required_moves"] == \
           PARALLEL_FORMS["forms"][1]["required_moves"]
    assert len(IMPLEMENTATION["scenarios"]) == 1
    assert len(CULTURAL_UNIT_REVIEW) == 8
    assert [r[0] for r in CULTURAL_UNIT_REVIEW] == list(range(1, 9))
    assert len(grammar_map_rows()) == 16
    assert [r["lesson"] for r in grammar_map_rows()] == list(range(1, 17))
    assert all("non-blocking" in r["status"] for r in grammar_map_rows())
    assert len(ACTIVITY_GUIDANCE) >= 10
    assert all(family in ACTIVITY_GUIDANCE[i]["family"] for i, family in
               [(0, "Reading"), (1, "Original offline listening")])
    assert len(stt_rows()) == 4
    assert all(row["percent"] >= 60 for row in stt_rows())
    assert DM.validate_delivery_model()
    assert len(DM.session_plans()) == 32
    assert len(DM.traceability_rows()) == 40
    assert IMPLEMENTATION["sessions"] == 32
    assert IMPLEMENTATION["minutes_per_session"] == 70
    assert IMPLEMENTATION["total_minutes"] == 2240
    assert DM.TOTAL_HOURS_TEXT == "37 hours and 20 minutes"
    assert len(IMPLEMENTATION["scenarios"]) == 1
    assert all(old not in new for old, new in EDITORIAL_EXACT_EDITS.items())
    assert all(re.compile(pattern).groups == 0
               for pattern, _ in STYLE_REPLACEMENTS)
    return True


if __name__ == "__main__":
    validate_final_curriculum()
    print("FINAL CURRICULUM OK: 8 offline listening routes, "
          f"{len(CLAIMS)} claims, {len(RESEARCH_SOURCES)} sources, "
          f"{len(grammar_map_rows())} grammar links, "
          f"{len(stt_rows())} talking-time audited session types, "
          "32 x 70-minute sessions = 37 hours and 20 minutes")
