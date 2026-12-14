"""Master Speaking — authored speaking, pronunciation and assessment enrichment.

All content is practical and tied to an actual speaking task. Pronunciation aims
at intelligibility and effective communication, never accent imitation. The
seven required workshop parts are present in every unit:
explanation · examples · teacher modeling · controlled repetition ·
guided practice · communicative application · self/peer feedback.
"""
from __future__ import annotations

PRONUNCIATION_POLICY = (
    "The goal of pronunciation work in this course is intelligibility: a listener "
    "can follow the message without effortful repair. Stress, rhythm, pausing, "
    "linking and clear articulation are practised because they carry meaning. "
    "Accent identity is not an error, and imitating a particular native-speaker "
    "accent is not a course objective or an assessment criterion."
)

PRONUNCIATION_SCOPE = [
    ("Word stress", "U2, U4, U8"),
    ("Sentence stress", "U1, U4, U8"),
    ("Intonation", "U3, U7, U8"),
    ("Thought groups and pausing", "U1, U4, U7, U8"),
    ("Connected speech", "U5, U6, U8"),
    ("Linking", "U4, U5, U8"),
    ("Weak forms", "U2, U6, U8"),
    ("Clear articulation", "U6, U8"),
    ("Intelligibility", "Every unit; explicit review in U8"),
    ("Natural rhythm", "U5, U7, U8"),
]

WORKSHOP_PARTS = [
    "Short explanation", "Examples", "Teacher modeling", "Controlled repetition",
    "Guided practice", "Communicative speaking application",
    "Self-correction or peer feedback",
]

PRONUNCIATION_WORKSHOPS = {
    1: {
        "title": "Sentence stress and short thought groups",
        "focus": ["Sentence stress", "Thought groups and pausing", "Intelligibility"],
        "explanation": "In English, speakers make the words that carry the message "
            "longer, louder and clearer. Small grammar words are usually shorter. "
            "A short pause between meaning groups gives a listener time to process "
            "the idea. Stress and pauses change meaning; they are not decoration.",
        "examples": [
            "I wanted to ASK / one more QUESTION.  (two thought groups)",
            "So your main CONCERN / is that quieter students / may not SPEAK.",
            "WEAK: I THINK WE SHOULD LISTEN FIRST BECAUSE IT HELPS.",
            "CLEARER: I think we should LISTEN first / because it HELPS.",
        ],
        "teacher_model": "Say the first example twice: once with equal stress on "
            "every word, once with two clear thought groups. Ask which version is "
            "easier to follow and why. Then model 'So your main CONCERN is ...' at "
            "a natural but slightly slower-than-normal pace.",
        "controlled": [
            "Repeat: 'Could you say a little MORE about that?'",
            "Repeat: 'If I understand you CORRECTLY / the main problem is TIME.'",
            "Repeat: 'I see why that MATTERS / but could we also consider COST?'",
            "Repeat: 'Sorry, I MISSED the last part / could you REPEAT it?'",
        ],
        "guided": "In pairs, mark one slash at a meaning boundary and underline "
            "two stressed words in each studio phrase: 'When you say ... do you "
            "mean ...?', 'Would you tell me a little more about ...?', 'I may "
            "have missed something. Could you explain that last part?' Then say "
            "them to a partner and confirm that the partner heard the key words.",
        "communicative": "Use two marked phrases in the studio role play. Your "
            "partner must paraphrase your concern; if they cannot, change your "
            "stress or pause and try the same sentence again.",
        "feedback": "Peer check: (1) I heard the two key words; (2) the pause came "
            "at a meaning boundary; (3) I did not need to ask for repetition. "
            "Speaker writes one sentence: 'I will stress ... in my next turn.'",
        "teacher_notes": "Do not drill individual sounds here. If a learner's "
            "word stress is different but the message is clear, leave it. Model "
            "the phrase, not an accent.",
    },
    2: {
        "title": "Word stress and weak forms in planning language",
        "focus": ["Word stress", "Weak forms", "Natural rhythm", "Intelligibility"],
        "explanation": "Long topic words have one strong syllable: OBjective, "
            "SCHEDule, obSTACle, ROUTine. Very common grammar words often become "
            "weak: 'to', 'a', 'of', 'and', 'can'. Weak forms keep the rhythm moving, "
            "but key information words stay clear.",
        "examples": [
            "OBjective | obSTACle | ROUTine | priORity | CONTingency",
            "I'm going to / record a ONE-minute answer. ('going to' is short)",
            "a GOAL and a HABIT  →  /ə GOAL ən ə HABIT/",
            "If I MISS the evening / I'll do it in the MORNING.",
        ],
        "teacher_model": "Clap the stress pattern of OB-jective and ob-STAC-le. "
            "Then say 'a goal and a habit' once carefully and once naturally; "
            "learners identify which words became shorter and which stayed clear.",
        "controlled": [
            "Repeat: 'My longer-term AIM is ... / so this WEEK I'll ...'",
            "Repeat: 'A possible OBstacle is TIME.'",
            "Repeat: 'a PLAN and a FALLback' (keep 'and a' short).",
            "Repeat: 'What would you CHANGE / if your SCHEDULE got BUSier?'",
        ],
        "guided": "With a partner, mark the stressed syllable in four unit words "
            "(objective, obstacle, routine, progress) and circle two weak words in "
            "the planning frame. Say the frame once slowly for accuracy and once at "
            "conversation speed for rhythm.",
        "communicative": "In the coaching role play, give a 45-second plan using "
            "at least three stressed unit words. The listener notes the two actions "
            "they heard; if an action was unclear, restate it with stronger stress.",
        "feedback": "Self-check: 'My partner could repeat both actions.' Peer notes "
            "one word whose stress helped and one sentence that became too fast to "
            "follow. Do not speed up as the goal; clarity is the goal.",
        "teacher_notes": "Learners may over-articulate every weak form. Ask for a "
            "natural short version of one phrase only; accept different accent "
            "patterns if key words are audible.",
    },
    3: {
        "title": "Intonation for questions, decisions and polite disagreement",
        "focus": ["Intonation", "Sentence stress", "Intelligibility"],
        "explanation": "A rising tone often signals a genuine question or an "
            "unfinished idea. A falling tone often signals a finished statement or "
            "a decision. A fall–rise tone can soften a partial disagreement. The "
            "same words can sound curious, certain or respectful depending on the "
            "tone. Meaning, not 'correct melody', is the aim.",
        "examples": [
            "↗ 'What made that DIFFicult?' (genuine, open question)",
            "↘ 'We still need the SLIDES tomorrow.' (calm, finished fact)",
            "↘↗ 'I agree with PART of that ...' (qualified disagreement)",
            "↘ 'Could we decide who does each PART?' (request for action)",
        ],
        "teacher_model": "Say 'You finished the work' with a rising tone (surprise "
            "or question) and a falling tone (statement). Then model 'I agree with "
            "part of that, although ...' with a small fall–rise on 'part'. Ask what "
            "attitude learners heard each time.",
        "controlled": [
            "Repeat: '↗ What HAPPENED next?'",
            "Repeat: '↘ We missed one DEADline.'",
            "Repeat: '↘↗ I see it a little DIFFerently ...'",
            "Repeat: '↘ Could we focus on what happens NEXT?'",
        ],
        "guided": "Pairs take four neutral sentences from the studio and choose "
            "question, statement or softened disagreement intonation. They read "
            "them once with the wrong tone and once with the intended tone; the "
            "listener names the difference without looking at the page.",
        "communicative": "In the conflict role play, make one genuine open "
            "question, one calm statement of fact and one partial disagreement. "
            "The partner reports which one sounded most constructive and why.",
        "feedback": "Peer check: 'I could hear whether you were asking, deciding "
            "or softening a disagreement.' Speaker records one phrase to repeat "
            "with clearer intonation in the second attempt.",
        "teacher_notes": "Avoid teaching intonation as a fixed rule for every "
            "question type. Different Englishes use different patterns; assess "
            "whether the speaker's intention was understood.",
    },
    4: {
        "title": "Pausing, linking and clear numbers in trade-off talk",
        "focus": ["Thought groups and pausing", "Linking", "Sentence stress",
                  "Natural rhythm", "Intelligibility"],
        "explanation": "Figures and comparisons are hard to follow in one stream. "
            "Put each figure in its own thought group, link a final consonant to a "
            "following vowel where natural, and stress the number that changes the "
            "decision. A short pause before 'but' or 'whereas' signals the trade-off.",
        "examples": [
            "We have THIRTY thousand / for the FAN / the BOOKS / and the EVENT.",
            "TWELVE thousand plus TEN thousand / leaves EIGHT thousand.",
            "That may help / but it dePENDS on the timing. (link 'depends_on')",
            "Option A is cheaper / whereas Option B is more reLIable.",
        ],
        "teacher_model": "Read a budget line with no pauses, then with three "
            "thought groups. Ask learners to write the figures they heard each "
            "time. Then model one linked phrase ('depends on', 'a lot of') at "
            "natural speed without losing the key number.",
        "controlled": [
            "Repeat: 'TWELVE thousand / plus TEN thousand / leaves EIGHT.'",
            "Repeat: 'That's a NEED / not a PREFERENCE.'",
            "Repeat: 'It depends_on the timing / not only the price.'",
            "Repeat: 'We could reserve some money / for a later NEED.'",
        ],
        "guided": "In pairs, insert slashes into three budget sentences and "
            "underline every figure. Say them while the partner writes the numbers; "
            "compare the written figures with the intended ones.",
        "communicative": "Present the studio budget decision in 75 seconds. The "
            "listener must write down the total, one cost and the reason for the "
            "trade-off without seeing your notes.",
        "feedback": "Peer check: 'I wrote all three figures correctly' and 'the "
            "pause before the trade-off helped me'. If a figure was missed, repeat "
            "only that thought group more clearly.",
        "teacher_notes": "Do not correct a learner's number pronunciation by "
            "asking them to imitate an accent; ask them to slow the figure and "
            "separate the thought group.",
    },
    5: {
        "title": "Connected speech and linking in policy language",
        "focus": ["Connected speech", "Linking", "Natural rhythm", "Intelligibility"],
        "explanation": "In natural speech, a word that ends in a consonant often "
            "joins a following vowel ('check_it', 'turn_it_off'). A vowel at the "
            "end of one word may glide into the next ('verify_it'). Linking helps "
            "a longer turn flow, but the words that carry the rule — verify, "
            "private, evidence — must stay clear.",
        "examples": [
            "check_it → check_it (linked) | depend_on → depend_on",
            "We should check_EVERY claim / against an iDENtifiable source.",
            "Turn_it_off / before you enter_PRIVATE information.",
            "The tool may HELP us / but WE remain reSPONsible.",
        ],
        "teacher_model": "Say 'check every claim' word by word, then linked. "
            "Contrast with an over-linked version in which 'every claim' "
            "disappears. Ask learners which version keeps both fluency and meaning.",
        "controlled": [
            "Repeat: 'check_it / verify_it / protect_it'",
            "Repeat: 'depend_on AI / work_with AI / adapt_to AI'",
            "Repeat: 'What EVIDence supports that statement?'",
            "Repeat: 'I would allow this use / ONLY if ...'",
        ],
        "guided": "Pairs mark two links and two words that must stay unstressed "
            "but audible in the studio phrases. They practise slowly, then at "
            "conversation speed, then record one sentence and listen back.",
        "communicative": "In the policy negotiation, explain one safeguard in "
            "60 seconds using at least two linked phrases. The partner asks "
            "'How would we know it works?' and must be able to repeat the rule.",
        "feedback": "Self-check while listening to the recording: 'Could I hear "
            "the key word evidence / private / verify?' Peer notes one phrase "
            "that was easy to follow and one that became mumbled.",
        "teacher_notes": "Linking is a listening-and-rhythm aid, not a rule that "
            "all words must be joined. Intelligibility takes priority over speed.",
    },
    6: {
        "title": "Weak forms, final consonants and clear commitments",
        "focus": ["Weak forms", "Clear articulation", "Connected speech",
                  "Intelligibility"],
        "explanation": "Small grammar words are often weak, but final consonants "
            "in key verbs carry meaning: 'we agree' vs 'we agreed', 'I can' vs "
            "'I can't'. In an agreement, a listener needs to hear exactly what "
            "was promised and when. Clear articulation of those endings prevents "
            "real misunderstanding.",
        "examples": [
            "We aGREED on SUNday. (final /d/ is clear)",
            "I can TAKE Sunday / but I can't take SATurday. (contrast is clear)",
            "Could we agree_on a review time? ('to' / 'on' are short)",
            "I'd like_us to / check the plan NEXT weekend.",
        ],
        "teacher_model": "Say 'We agree' and 'We agreed' in two short sentences "
            "with a time expression. Ask which one refers to a past decision. "
            "Then model 'I can / I can't' with a clear final consonant and a small "
            "pause, without exaggerating.",
        "controlled": [
            "Repeat: 'We aGREED / to review it NEXT week.'",
            "Repeat: 'I can do SUNdays / but I CAN'T do Saturdays.'",
            "Repeat: 'Could we agree_on / two specific TASKS?'",
            "Repeat: 'Let's CHECK / whether this arrangement is WORKing.'",
        ],
        "guided": "Pairs underline the final consonants in four commitment "
            "sentences and circle the weak words. One reads; the other writes "
            "down exactly what was promised and when. Compare notes.",
        "communicative": "In the negotiation role play, state two responsibilities "
            "and a review time. The partner must repeat both commitments back "
            "accurately before the agreement is accepted.",
        "feedback": "Peer check: 'I heard both tasks and the review time' and "
            "'I could tell can from can't'. Speaker repeats one commitment with "
            "a clearer final sound if needed.",
        "teacher_notes": "This is a meaning-focused articulation workshop, not a "
            "lesson on '-ed' rules or IPA. Do not penalise an accent feature that "
            "does not change understanding.",
    },
    7: {
        "title": "Contrastive intonation and rhythm in a longer briefing",
        "focus": ["Intonation", "Thought groups and pausing", "Natural rhythm",
                  "Intelligibility"],
        "explanation": "A two-minute briefing needs a steady rhythm and audible "
            "contrasts. Signal a contrast by stressing both sides ('BENefit / "
            "RISK'), pausing before 'whereas' or 'however', and letting your tone "
            "fall at the end of a completed point. Listeners should hear the "
            "structure even if they miss a word.",
        "examples": [
            "One BENefit is choice / WHEREAS a RISK is delay.",
            "In the SHORT term it costs more // but over TIME it reduces risk.",
            "Because supplies are connected // a delay HERE / affects classes THERE.",
            "We could reduce the RISK / by using TWO suppliers.",
        ],
        "teacher_model": "Deliver the first two examples twice: once in a flat "
            "tone with no pauses, once with contrastive stress and a pause. Ask "
            "learners to identify the two criteria they heard.",
        "controlled": [
            "Repeat: 'One BENefit is COST / whereas a RISK is TIME.'",
            "Repeat: 'In the SHORT term ... / but over TIME ...'",
            "Repeat: 'For PEOPLE here / this could mean FEWER delays.'",
            "Repeat: 'What would happen / if that conNECtion FAILED?'",
        ],
        "guided": "Learners take four lines from their briefing and mark two "
            "contrasts, two pauses and one falling conclusion. They rehearse once "
            "with the marks and once from memory while a partner ticks the "
            "structure they can hear.",
        "communicative": "Deliver the two-minute global-to-local briefing. The "
            "listener notes the benefit, the risk and the policy response; if one "
            "is missing, the speaker restates that section with clearer contrast.",
        "feedback": "Peer check: 'I heard the contrast' and 'the conclusion "
            "sounded finished'. Speaker identifies one long sentence to split "
            "into two thought groups next time.",
        "teacher_notes": "Sustained rhythm matters more than perfect individual "
            "sounds. Protect planning time and do not interrupt the briefing to "
            "correct a non-blocking pronunciation feature.",
    },
    8: {
        "title": "Intelligibility review: rhythm, repair and self-monitoring",
        "focus": ["Intelligibility", "Natural rhythm", "Word stress",
                  "Sentence stress", "Weak forms", "Clear articulation",
                  "Linking", "Thought groups and pausing"],
        "explanation": "This capstone workshop recycles the course: stress the "
            "message, group ideas, link only where it helps, keep key endings "
            "clear, and repair when a listener is lost. Intelligibility is judged "
            "by whether a listener understood and could respond — not by how "
            "close the speaker sounds to any particular variety of English.",
        "examples": [
            "My poSItion is clear / the purpose of the requirement / should be "
            "COMMUNication.",
            "I recognise that conCERN / howEVER / the evidence suggests ...",
            "Let me rePHRASE that / what I MEAN is ...",
            "Clear English / is not the same / as one particular ACCent.",
        ],
        "teacher_model": "Model a 20-second capstone opening, then deliberately "
            "mumble one key phrase and repair it with 'Let me rephrase that: ...'. "
            "Ask learners which repair strategy helped them stay oriented.",
        "controlled": [
            "Repeat: 'My poSItion is ... / for TWO reasons.'",
            "Repeat: 'I recognise that conCERN / howEVER ...'",
            "Repeat: 'Let me rePHRASE that / what I MEAN is ...'",
            "Repeat: 'A fairer OPtion might be ... / because ...'",
        ],
        "guided": "Learners record their capstone opening, listen once, and mark "
            "one stressed word, one pause and one phrase to repair. A partner "
            "listens and writes down the position and the first reason.",
        "communicative": "Deliver the 90-second capstone and answer two unscripted "
            "questions. Use one clarification or rephrasing phrase naturally if "
            "the listener signals a problem.",
        "feedback": "Self-check against three questions: 'Was my position "
            "understood?', 'Did I pause at meaning boundaries?', 'Did I repair "
            "rather than pretend?'. Peer adds one intelligibility strength and "
            "one concrete next step. Complete the course progress record.",
        "teacher_notes": "Score Pronunciation and intelligibility, never accent "
            "similarity. A learner with a strong regional accent can achieve the "
            "highest level if the message is consistently clear and repair works.",
    },
}

# ---------------------------------------------------------------------------
# Fluency development: a measurable, progressive ladder
# ---------------------------------------------------------------------------

FLUENCY_LADDER = {
    1: {
        "duration": "30 seconds", "load": "one opinion + one reason",
        "timed": "Speak for 30 seconds on 'What makes someone easy to talk to?' "
            "Use one reason and one real or invented example.",
        "impromptu": "Teacher says 'phones at the dinner table'; give a 20-second "
            "response with no preparation.",
        "description": "Describe a pictured or described classroom scene: who is "
            "listening, who is speaking, and what could improve the exchange.",
        "followups": ["What made you say that?", "Could you give an example?",
                      "What would you ask the other person?"],
        "retell": "Retell the active-listening passage's main message in 30 seconds.",
        "repeat": "Record attempt 1; add one clearer reason and repeat attempt 2.",
        "simulation": "Two-minute pair simulation: a classmate explains a problem; "
            "the listener asks two questions before advising.",
        "presentation": "One-minute 'three habits that make difficult conversations "
            "better' talk.",
        "assessed": {
            "task": "In a 60-second pair exchange, ask two open follow-up questions, "
                "paraphrase the concern and close with one polite disagreement.",
            "time": "60 seconds per learner, 2 minutes of preparation with keywords only",
            "criteria": ["Task achievement", "Interaction and communication strategies",
                         "Pronunciation and intelligibility"],
            "evidence": "Partner confirms the paraphrase; teacher records two "
                "follow-up questions and one paraphrase on the unit record.",
        },
    },
    2: {
        "duration": "45 seconds", "load": "goal + two actions + reason",
        "timed": "Speak for 45 seconds about a fictional learner's goal, two "
            "observable actions and why they are realistic.",
        "impromptu": "Teacher says 'the learner has no internet this week'; "
            "adjust the plan in 25 seconds.",
        "description": "Describe a weekly planner picture: what is scheduled, "
            "what is missing, and one risk.",
        "followups": ["What part is hardest?", "What would you change if ...?",
                      "How would you know it is working?"],
        "retell": "Retell the offline goal passage in 30 seconds, then add one "
            "evaluation of the routine.",
        "repeat": "Record a 45-second answer; repeat with a clearer 'if ... then ...' fallback.",
        "simulation": "Coach–learner simulation: three questions before any advice.",
        "presentation": "75-second 'plan under pressure' update.",
        "assessed": {
            "task": "Give a 45-second coaching response containing a goal, two "
                "observable actions, one obstacle and one fallback; then answer "
                "one unscripted question.",
            "time": "45 seconds, 2 minutes of keyword preparation",
            "criteria": ["Fluency and coherence", "Vocabulary range and appropriateness",
                         "Task achievement"],
            "evidence": "Teacher checks that each action is observable and the "
                "fallback is conditional, then records criterion levels.",
        },
    },
    3: {
        "duration": "60 seconds", "load": "situation + two interpretations + qualified view",
        "timed": "Speak for 60 seconds about a fictional misunderstanding: the "
            "observable facts, two possible interpretations and one calm request.",
        "impromptu": "Teacher changes one fact ('the deadline moved'); respond "
            "in 30 seconds without blaming anyone.",
        "description": "Describe a pictured group project: what is visible, what "
            "is uncertain, and what should not be assumed.",
        "followups": ["How did you reach that interpretation?",
                      "What would be a respectful boundary here?",
                      "Could there be another explanation?"],
        "retell": "Retell the offline conflict passage in 45 seconds from the "
            "other person's point of view.",
        "repeat": "Record a blaming version and a neutral version; compare which "
            "opens a conversation better.",
        "simulation": "Two-minute repair simulation with a paraphrase before disagreement.",
        "presentation": "60-second fictional conflict briefing.",
        "assessed": {
            "task": "In a 60-second response, state an observable situation, "
                "acknowledge one concern, make a specific request and disagree "
                "politely with one alternative interpretation.",
            "time": "60 seconds, 90 seconds of preparation",
            "criteria": ["Interaction and communication strategies",
                         "Grammatical control", "Task achievement"],
            "evidence": "Teacher notes one 'I' statement, one acknowledgement and "
                "one request; no personal disclosure is required or scored.",
        },
    },
    4: {
        "duration": "75 seconds", "load": "three options + two criteria + correct total",
        "timed": "Speak for 75 seconds comparing three fictional budget options "
            "against two stated criteria and announce a correct total.",
        "impromptu": "Teacher adds an unexpected cost; revise the allocation in 30 seconds.",
        "description": "Describe a pictured classroom with one repair need and "
            "one learning need; say what each would change.",
        "followups": ["Which option would benefit the most people?",
                      "What assumption is behind that figure?",
                      "What would you postpone, and why?"],
        "retell": "Retell the offline grant passage in 45 seconds with the three figures.",
        "repeat": "Record a 75-second recommendation; repeat with a clearer "
            "trade-off and a more precise figure.",
        "simulation": "Grant-committee simulation with a challenge question.",
        "presentation": "90-second funding recommendation.",
        "assessed": {
            "task": "Deliver a 75-second budget recommendation comparing three "
                "options, stating two criteria and a correct total, then answer "
                "one challenge question.",
            "time": "75 seconds + 30-second challenge, 3 minutes of preparation",
            "criteria": ["Task achievement", "Fluency and coherence",
                         "Vocabulary range and appropriateness"],
            "evidence": "Listener writes the total and the trade-off; teacher "
                "verifies arithmetic and one qualified claim.",
        },
    },
    5: {
        "duration": "90 seconds", "load": "two opportunities + two risks + testable rule",
        "timed": "Speak for 90 seconds on a classroom AI policy: two opportunities, "
            "two risks and one rule that could be tested.",
        "impromptu": "Teacher says 'a student pasted private data'; respond in 30 seconds.",
        "description": "Describe a pictured workflow: where a tool helps, where a "
            "human must check, and what must not be entered.",
        "followups": ["What evidence supports that?", "How would we know it works?",
                      "Who might be disadvantaged by the rule?"],
        "retell": "Retell the offline quotation passage in 45 seconds, "
            "distinguishing fluency from accuracy.",
        "repeat": "Record a 90-second briefing; repeat with one stronger "
            "verification phrase and clearer linking.",
        "simulation": "Policy panel simulation: one pair tests another pair's rule.",
        "presentation": "90-second school policy briefing.",
        "assessed": {
            "task": "In 90 seconds, explain one benefit, one risk, one privacy "
                "rule and one fact-checking rule, then respond to 'How would we "
                "know it works?'",
            "time": "90 seconds + 30-second response, 3 minutes of preparation",
            "criteria": ["Task achievement", "Grammatical control",
                         "Pronunciation and intelligibility"],
            "evidence": "Teacher records one qualified claim and one testable "
                "safeguard; peer repeats the rule accurately.",
        },
    },
    6: {
        "duration": "2 minutes", "load": "problem + boundary + two commitments + review",
        "timed": "Speak for two minutes about a fictional shared-workspace "
            "agreement: the problem, a boundary, two commitments and a review point.",
        "impromptu": "Teacher says 'one promise was missed'; make a non-defensive "
            "repair in 40 seconds.",
        "description": "Describe a pictured shared room: what is observable, what "
            "is unknown, and what a fair question would be.",
        "followups": ["What can each person actually control?",
                      "How is a boundary different from selfishness?",
                      "When should the agreement be reviewed?"],
        "retell": "Retell the offline trust passage in 45 seconds without using "
            "any personal example.",
        "repeat": "Record a two-minute description; repeat with clearer final "
            "consonants on two commitments.",
        "simulation": "Two-minute roommate/club negotiation with a missed-promise twist.",
        "presentation": "Two-minute trust-building agreement description.",
        "assessed": {
            "task": "In a two-minute structured turn, describe a fictional "
                "agreement with an observable problem, one boundary, two specific "
                "commitments, a review point and a repair after a missed promise.",
            "time": "2 minutes + 40-second repair, 3 minutes of preparation",
            "criteria": ["Fluency and coherence", "Interaction and communication strategies",
                         "Pronunciation and intelligibility"],
            "evidence": "Partner repeats both commitments and the review time; "
                "teacher records one paraphrase before disagreement.",
        },
    },
    7: {
        "duration": "2 minutes + 45-second retell",
        "load": "causal chain + two criteria + contingency + impromptu challenge",
        "timed": "Speak for two minutes on a global-to-local supply decision: a "
            "causal chain, two competing criteria and a contingency.",
        "impromptu": "Teacher announces a shipment delay; respond in 45 seconds "
            "without a prepared answer.",
        "description": "Describe an everyday imported object: one cross-border "
            "connection and one consequence if it is interrupted.",
        "followups": ["For whom is this a benefit?", "Over what time period?",
                      "What would happen if that connection failed?"],
        "retell": "Retell the offline supplier passage or a speaker's prediction "
            "in 45 seconds, then evaluate it from two perspectives.",
        "repeat": "Record a two-minute briefing; repeat with two clearer contrasts "
            "and a shorter introduction.",
        "simulation": "Supply-policy meeting with an unforeseen interruption card.",
        "presentation": "Two-minute global-to-local briefing.",
        "assessed": {
            "task": "Deliver a two-minute briefing with a benefit, a risk, a "
                "local consequence and a contingency; then answer one unscripted "
                "'what if' question.",
            "time": "2 minutes + 45-second impromptu response, 3 minutes of preparation",
            "criteria": ["Fluency and coherence", "Task achievement",
                         "Vocabulary range and appropriateness"],
            "evidence": "Listener notes both criteria and the contingency; teacher "
                "notes one 'because / therefore / however' chain.",
        },
    },
    8: {
        "duration": "90-second capstone + 2 unscripted answers",
        "load": "position + example + alternative view + implication + repair",
        "timed": "Deliver a 90-second argument on a question from any unit with a "
            "position, a specific example, an acknowledged alternative view and "
            "a practical implication.",
        "impromptu": "Answer two unscripted follow-up questions; clarify or "
            "rephrase one answer if needed.",
        "description": "Describe a pictured interview scene: what is being "
            "assessed, what is not, and one fair adjustment.",
        "followups": ["What is a limitation of your argument?",
                      "How would that work in practice?",
                      "Could you rephrase your main point?"],
        "retell": "Retell the offline interview passage in 45 seconds and add "
            "one alternative view about language testing.",
        "repeat": "Record the capstone once, receive one criterion-based comment, "
            "and record a revised version for the progress record.",
        "simulation": "Scholarship interview simulation with an unscripted objection.",
        "presentation": "90-second capstone plus two unscripted answers.",
        "assessed": {
            "task": "Final speaking assessment: a 90-second evidence-based "
                "argument on a unit question, two unscripted follow-up questions, "
                "and one clarification or repair move.",
            "time": "90 seconds + up to 2 minutes of questions, 5 minutes of "
                "keyword preparation, no script",
            "criteria": ["Fluency and coherence", "Vocabulary range and appropriateness",
                         "Grammatical control", "Pronunciation and intelligibility",
                         "Interaction and communication strategies", "Task achievement"],
            "evidence": "Teacher scores all six criteria, keeps the recording or "
                "observation sheet, and compares with the baseline snapshot using "
                "criterion-level evidence only.",
        },
    },
}

# ---------------------------------------------------------------------------
# Speaking Studio upgrades: preparation, follow-ups, criteria, spontaneity
# ---------------------------------------------------------------------------

STUDIO_UPGRADES = {
    1: {
        "prep": "2 minutes: write three keywords for your concern and one open "
            "question. Do not write full sentences.",
        "followups": ["Could you say a little more about that?",
                      "What would make the plan work for quieter students?",
                      "When you say 'included', what does that look like in practice?"],
        "criteria": ["I asked a real follow-up question and waited for the answer.",
                     "I paraphrased my partner's concern and they confirmed it.",
                     "Our final plan kept one strength from each proposal."],
        "twist": "New information: the room is only available for 30 minutes. "
            "Respond without restarting the whole conversation.",
        "support": "Use one question stem and one paraphrase frame; keep them "
            "visible for the first attempt only.",
        "extension": "Paraphrase a position you disagree with before giving your "
            "counterargument.",
        "teacher_steps": [
            "Set the mission and model a 30-second exchange with a neutral paraphrase.",
            "Give two minutes of keyword preparation; collect all full scripts.",
            "Run attempt 1 in simultaneous pairs; note two interaction moves per pair.",
            "Give the twist card, then run attempt 2 with new partners.",
            "Score the assessed 60-second exchange and record one next step.",
        ],
        "materials": "Role cards, keyword slips, twist card, timer, unit phrase bank",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which question changed what you said next? Write the question.",
        "homework": "In your next real discussion, ask one question before giving "
            "your own opinion; note how the reply changed your answer.",
    },
    2: {
        "prep": "2 minutes: choose one fictional goal, two possible actions and "
            "one likely obstacle. Keywords only.",
        "followups": ["What part of the week is most difficult?",
                      "What evidence would show progress?",
                      "What would you do if that action were impossible?"],
        "criteria": ["I asked three questions before giving advice.",
                     "Each action is observable and has a frequency or time.",
                     "The plan includes an 'if ... then ...' fallback."],
        "twist": "New information: the learner has only ten minutes a day for "
            "the next two weeks. Revise the plan aloud.",
        "support": "Use the 'If X happens, I'll do Y instead' frame; fictional "
            "goals are always acceptable.",
        "extension": "Challenge the assumption that more frequent practice is "
            "always better.",
        "teacher_steps": [
            "Contrast 'practise more' with one observable action.",
            "Time two minutes of keyword preparation.",
            "In attempt 1, stop any advice given before three questions.",
            "Apply the twist, then repeat with a new partner.",
            "Score the 45-second coaching response and check the fallback.",
        ],
        "materials": "Role cards, weekly planner, twist card, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which of your three questions produced the most useful answer?",
        "homework": "Record the same one-minute prompt again after Unit 4 and "
            "compare clarity, not speed.",
    },
    3: {
        "prep": "2 minutes: list the observable facts, one feeling you can "
            "acknowledge, and one specific request. Use a fictional case.",
        "followups": ["How did you see the situation?",
                      "What would help us finish by tomorrow?",
                      "Could there be another explanation for the delay?"],
        "criteria": ["I described actions rather than judging character.",
                     "I acknowledged one concern before making my request.",
                     "We agreed on who does what, and by when."],
        "twist": "New information: the deadline moved one day earlier. Repair "
            "the agreement without blaming anyone.",
        "support": "Use a three-turn frame: situation, request, agreement.",
        "extension": "Offer a charitable alternative interpretation and set a boundary.",
        "teacher_steps": [
            "Model an 'I' statement that describes impact without guessing motives.",
            "State explicitly that all examples may be fictional.",
            "Run attempt 1; note any 'you always' phrasing.",
            "Give the twist, then repeat more calmly and specifically.",
            "Score the 60-second response; never ask for personal disclosure.",
        ],
        "materials": "Fictional scenario cards, twist card, phrase bank, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which sentence changed the direction of the conversation?",
        "homework": "Rewrite a blaming sentence as an observation plus a request; "
            "record yourself saying it.",
    },
    4: {
        "prep": "3 minutes: write two decision criteria, three figures and one "
            "question for your partner.",
        "followups": ["Which option helps the most people?",
                      "What are we assuming about the cost?",
                      "What would we postpone, and why?"],
        "criteria": ["We named two criteria before choosing.",
                     "We compared at least three uses of the money.",
                     "The agreed total is correct and the trade-off is explicit."],
        "twist": "New information: the repair now costs 15,000 afghanis. "
            "Reach a new decision without exceeding the budget.",
        "support": "Use a four-row budget table with fictional figures.",
        "extension": "Add an accessibility concern and revise the allocation.",
        "teacher_steps": [
            "Model a qualified claim ('might improve' vs 'will make everyone happy').",
            "Check that pairs define criteria before arguing for an option.",
            "Ask pairs to total allocations aloud.",
            "Introduce the twist and require a revised, affordable decision.",
            "Score the 75-second recommendation and verify the arithmetic.",
        ],
        "materials": "Budget table, calculator (optional), twist card, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which criterion mattered most in the final decision, and why?",
        "homework": "Ask two classmates what 'good value' means; report the two "
            "views without naming anyone's personal finances.",
    },
    5: {
        "prep": "3 minutes: list two limited uses, two risks and one check a "
            "student could actually follow.",
        "followups": ["What evidence supports that claim?",
                      "How would we know the rule works?",
                      "Who might be disadvantaged by this policy?"],
        "criteria": ["The policy states a clear learning goal.",
                     "It includes one fact-checking rule and one privacy rule.",
                     "Claims are qualified, not speculative or absolute."],
        "twist": "New information: a student pasted classmates' names and grades "
            "into the tool. Respond and revise the policy aloud.",
        "support": "Use an allowed / not allowed / check-needed table.",
        "extension": "Test whether the policy disadvantages learners with limited "
            "internet access.",
        "teacher_steps": [
            "Contrast 'the tool said' with 'the cited source supports'.",
            "Keep the discussion on one concrete use case at a time.",
            "Have pairs exchange policies and test them with the twist.",
            "Require one testable safeguard, not a general warning.",
            "Score the 90-second briefing and the 'How would we know?' answer.",
        ],
        "materials": "Policy table, twist card, phrase bank, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which claim in your policy could someone actually test?",
        "homework": "Verify one tool-generated claim against an identifiable "
            "source before repeating it.",
    },
    6: {
        "prep": "3 minutes: write one observable problem, one constraint you "
            "might not know, and two possible responsibilities.",
        "followups": ["What can each of us actually control?",
                      "What would be a realistic time to review this?",
                      "How should we repair the agreement if it is missed?"],
        "criteria": ["I named a concrete problem without labelling a person.",
                     "We asked about a constraint before deciding.",
                     "Two responsibilities and a review time are specific."],
        "twist": "New information: one commitment was missed. Make a calm, "
            "non-defensive repair and agree on a review.",
        "support": "Use a three-turn scaffold and fictional roles only.",
        "extension": "Add a missed commitment and require a boundary-setting repair.",
        "teacher_steps": [
            "State the non-disclosure rule before distributing role cards.",
            "Model a boundary ('I can't stay late') versus an accusation.",
            "Run attempt 1; listen for vague promises.",
            "Give the twist and require a specific repair.",
            "Score the two-minute turn and check the partner's repetition of "
            "both commitments.",
        ],
        "materials": "Fictional role cards, agreement card, twist card, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "What made the agreement specific enough to keep?",
        "homework": "Write two sentences: one polite boundary and one way to "
            "check agreement; use a fictional example.",
    },
    7: {
        "prep": "3 minutes: draw a two-column benefit/risk chart and note one "
            "'what if' question.",
        "followups": ["For whom is this a benefit?",
                      "Over what time period?",
                      "What happens if the delivery stops?"],
        "criteria": ["We used at least two competing criteria.",
                     "Our explanation names who benefits and who bears the risk.",
                     "The plan includes a workable contingency."],
        "twist": "New information: the shipment is delayed one week before a "
            "speaking event. Revise the policy out loud.",
        "support": "Use a two-column benefit/risk chart and one causal frame.",
        "extension": "Require a revised decision that is transparent about its "
            "new costs.",
        "teacher_steps": [
            "Model a 'because / therefore / however' chain with a familiar object.",
            "Ask 'For whom? When? Under what conditions?' during monitoring.",
            "Run the simulation, then introduce the interruption card.",
            "Require pairs to explain the revision, not just the outcome.",
            "Score the two-minute briefing and the impromptu response.",
        ],
        "materials": "Benefit/risk chart, supplier cards, twist card, timer",
        "duration": "70 minutes (confirmed Day 6 Studio session)",
        "reflection": "Which criterion changed when the delivery was delayed?",
        "homework": "Choose an everyday object; describe one cross-border "
            "connection and one consequence if it were interrupted.",
    },
    8: {
        "prep": "5 minutes: write a position, one example, one alternative view "
            "and one practical implication as keywords only.",
        "followups": ["What is a limitation of your argument?",
                      "How would that work in practice?",
                      "Could you rephrase your main point more clearly?"],
        "criteria": ["My position and one specific example were clear.",
                     "I acknowledged another view and responded to it.",
                     "I answered two unscripted questions and repaired once if needed."],
        "twist": "New information: an interviewer objects that the policy is "
            "too difficult to score. Respond without a prepared answer.",
        "support": "Allow a five-keyword outline card and two minutes of "
            "organisation; never require personal educational history.",
        "extension": "Ask an unscripted objection, then assess the qualified "
            "response and self-repair.",
        "teacher_steps": [
            "Revisit the baseline snapshot and the six rubric criteria.",
            "Give five minutes of keyword preparation; collect all scripts.",
            "Run the 90-second capstone with a visible timer.",
            "Ask two unscripted follow-up questions per learner.",
            "Score all six criteria and complete the final progress record "
            "with the learner.",
        ],
        "materials": "Capstone prompt cards, keyword outline card, timer, "
            "six-criterion rubric, progress record",
        "duration": "70 minutes (large-class rotation remains inside the same session)",
        "reflection": "Compare this performance with your baseline using "
            "criterion-level evidence, not a general feeling of improvement.",
        "homework": "Save the final talk and feedback; set one precise goal for "
            "your next real-life English conversation.",
    },
}

# ---------------------------------------------------------------------------
# Six-criterion speaking assessment system
# ---------------------------------------------------------------------------

RUBRIC = [
    {
        "name": "Fluency and coherence",
        "focus": "Sustained, connected speech that a listener can follow.",
        "levels": {
            4: "Speaks in connected turns with only brief, natural hesitation; "
               "ideas are sequenced with clear signposts and the listener does "
               "not need to reconstruct the message.",
            3: "Sustains the required turn with some hesitation or repetition; "
               "main ideas are connected and mostly easy to follow.",
            2: "Frequent long pauses, restarts or loosely connected ideas; the "
               "listener sometimes has to ask what comes next.",
            1: "Speech is mostly isolated phrases or stops before the task is "
               "achieved even with support.",
        },
    },
    {
        "name": "Vocabulary range and appropriateness",
        "focus": "Enough precise, situation-appropriate language to do the task.",
        "levels": {
            4: "Uses a flexible range of topic and interaction language precisely; "
               "paraphrases successfully when a word is missing.",
            3: "Uses sufficient topic vocabulary and common discussion phrases; "
               "occasional vague or slightly unnatural choices do not obscure meaning.",
            2: "Relies on a limited set of general words; repeated wrong or vague "
               "choices sometimes obscure meaning.",
            1: "Vocabulary is too restricted to convey the intended message, even "
               "with prompts.",
        },
    },
    {
        "name": "Grammatical control",
        "focus": "Accuracy that serves meaning in real-time speech.",
        "levels": {
            4: "Uses a range of structures with good control; errors are rare and "
               "self-corrected when they affect meaning.",
            3: "Meaning is usually clear despite some errors; key time, condition "
               "and agreement relationships are understandable.",
            2: "Repeated errors in common structures sometimes make the message "
               "ambiguous; repair needs teacher help.",
            1: "Limited control frequently prevents the listener from "
               "understanding the intended meaning.",
        },
    },
    {
        "name": "Pronunciation and intelligibility",
        "focus": "Stress, rhythm, pausing and clear articulation that support meaning.",
        "levels": {
            4: "Consistently intelligible; stress, thought groups and intonation "
               "help the listener follow; repairs unclear stretches independently.",
            3: "Generally intelligible with some effort; rhythm or word stress "
               "occasionally obscures a phrase but repair succeeds when prompted.",
            2: "Frequent unclear stretches or flat, unchunked delivery; the "
               "listener often needs repetition or substantial help.",
            1: "Limited understandable speech even with repetition and support.",
        },
    },
    {
        "name": "Interaction and communication strategies",
        "focus": "Listening, responding and repairing with another person.",
        "levels": {
            4: "Responds directly, asks genuine follow-up questions, paraphrases "
               "or clarifies accurately and helps the exchange progress.",
            3: "Responds relevantly, asks or answers follow-up questions and "
               "usually clarifies when asked.",
            2: "Responses are sometimes unrelated or delayed; few questions, and "
               "clarification depends on the partner or teacher.",
            1: "Minimal interaction even with clear prompts and support.",
        },
    },
    {
        "name": "Task achievement",
        "focus": "Completing the communicative goal with the required content.",
        "levels": {
            4: "Fully completes the task within the time limit, including all "
               "required moves (for example reason, example, alternative view, "
               "decision) and a relevant response to a challenge.",
            3: "Completes the main task within time; one required move is "
               "underdeveloped but the message is achieved.",
            2: "Partly completes the task; a required move is missing, the "
               "response is off-target, or the time limit is substantially missed.",
            1: "Does not achieve the task's communicative purpose even with support.",
        },
    },
]

RUBRIC_GUIDANCE = [
    "Score each criterion from 1 to 4; total /24. Record criterion-level evidence, "
    "not a general impression or a single overall grade.",
    "Use the same task type, preparation time and timing when comparing a baseline "
    "with a later performance; otherwise describe progress cautiously.",
    "Accent similarity, volume of speech, personality and memorised grammatical "
    "complexity are not criteria. A strong regional accent can score 4.",
    "Do not interrupt fluency to correct every error. Note two recurring issues "
    "and address them after the attempt, then ask for one repeat-and-improve turn.",
    "Give one observed strength and one concrete next action. Ask the learner to "
    "write the next action in the progress record.",
]

ASSESSMENT_SYSTEM = {
    "baseline": {
        "when": "Session 1, inside the 70-minute lesson; placement is before Session 1 and is not a counted session",
        "task": "Parallel Form A: 2 minutes of keyword preparation, a 60-second recommendation with a reason, example, alternative and decision, one unscripted examiner follow-up and one learner clarification question.",
        "timing": "Integrated into Session 1's main speaking performance; no extra session or hour is added",
        "scoring": "All six criteria, used as a starting snapshot only. Do not label learners publicly or compare raw totals with differently structured tasks.",
        "record": "Six criterion levels, one observed strength, one priority action, Form A conditions checked.",
    },
    "unit": {
        "when": "Sessions 6, 12, 18, 24, 30, 36, 42 and 48 — the Day 6 Studio of each unit",
        "task": "The unit's assessed speaking performance in FLUENCY_LADDER, "
            "delivered under the stated time and preparation conditions.",
        "timing": "30 seconds to 2 minutes per learner, progressing across the course",
        "scoring": "Three focus criteria per unit plus one comment; by Units 6–8 "
            "score all six criteria at least once.",
        "record": "Unit number, prompt, criterion levels, one strength, one next step.",
    },
    "mid": {
        "when": "Session 24 (Unit 4 Studio), inside the 70-minute lesson",
        "task": "A 75-second comparison of three options with two criteria and a "
            "recommendation, followed by one unscripted challenge question. "
            "Use a new fictional scenario, not a rehearsed studio decision.",
        "timing": "75 seconds + 30-second response; 3 minutes of preparation",
        "scoring": "All six criteria; compare with the baseline by criterion, "
            "not by a raw total gain claim.",
        "record": "Six levels, a short comment on fluency development and one "
            "pronunciation intelligibility goal.",
    },
    "final": {
        "when": "Session 48 (Unit 8 Studio capstone); parallel Form B is in Session 47",
        "task": "A 90-second argument on a question from any unit with a "
            "position, a specific example, an acknowledged alternative view and "
            "a practical implication, plus two unscripted follow-up questions.",
        "timing": "90 seconds + up to 2 minutes of questions; 5 minutes of "
            "keyword preparation, no script",
        "scoring": "All six criteria with written evidence; if possible, a second "
            "teacher independently scores a sample to check consistency.",
        "record": "Six levels, evidence for each, learner self-assessment and one "
            "goal for a real-life conversation.",
    },
    "progress_record": [
        "Learner name / class / date",
        "Prompt and task type", "Preparation time and speaking time",
        "Fluency and coherence /4", "Vocabulary range and appropriateness /4",
        "Grammatical control /4", "Pronunciation and intelligibility /4",
        "Interaction and communication strategies /4", "Task achievement /4",
        "One observed strength (evidence)", "One concrete next action",
        "Learner self-check: 'Today I improved ... by ...'",
    ],
    "feedback_guidance": [
        "Start with what communicated successfully; quote or describe one "
        "observable moment rather than saying 'good job'.",
        "Name one priority issue that affected meaning or interaction; model a "
        "more natural alternative in under 20 seconds.",
        "Ask the learner to repeat the same communicative move, not to recite a "
        "corrected sentence.",
        "End with one next action the learner can try in the next conversation; "
        "write it in the progress record.",
        "Never comment on accent identity, and never ask a learner to disclose "
        "private experiences as evidence of learning.",
    ],
    "rater_guidance": [
        "Before a scoring cycle, two teachers should score the same two recorded "
        "or observed performances and discuss any criterion differing by more "
        "than one level.",
        "Use the written descriptors, not a mental ranking of learners.",
        "Keep the prompt, timing, preparation and support conditions identical "
        "within a comparison.",
        "Record evidence for borderline decisions; if evidence is missing, "
        "observe another performance rather than guessing.",
    ],
}

# ---------------------------------------------------------------------------
# Grammar for Special Speaking: optional integration (not a merger)
# ---------------------------------------------------------------------------

GRAMMAR_INTEGRATION = {
    "principle": "Grammar for Special Speaking is a separate 16-lesson course. "
        "Master Speaking remains a speaking-performance course. A teacher may "
        "take a 5–10 minute pattern focus from the grammar book only when it "
        "solves a problem observed in that unit's speaking task. Do not "
        "re-teach a whole grammar lesson inside a studio, and do not create "
        "separate learner tracks.",
    1: {
        "lessons": [(3, "Questions, Auxiliary Verbs, and Follow-up Questions"),
                    (12, "Relative Clauses and Concise Descriptions")],
        "why": "Unit 1 requires open questions, clarification and concise "
            "paraphrases of a partner's concern.",
        "use": "After attempt 1, drill two question forms and one short "
            "descriptive clause; return immediately to the role play.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 3 and 12.",
        "avoid": "Do not turn the studio into a question-form worksheet.",
    },
    2: {
        "lessons": [(1, "Tenses for Real Communication"),
                    (5, "Conditionals for Decisions and Possibilities")],
        "why": "Plans need a clear present routine, a future aim and an "
            "'if ... then ...' fallback.",
        "use": "Use one timeline and one conditional frame while learners "
            "revise their coaching advice.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 1 and 5.",
        "avoid": "Do not drill all conditional types; only the real contingency.",
    },
    3: {
        "lessons": [(4, "Modal Verbs for Real-Life Situations"),
                    (6, "Wishes, Regrets, and Hypothetical Situations")],
        "why": "Polite requests, boundaries and alternative interpretations "
            "need modals and hypothetical language.",
        "use": "Contrast 'You must ...' with 'Could we ...?' and 'What if ...?' "
            "before the second role-play attempt.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 4 and 6.",
        "avoid": "Do not require personal regrets as practice content.",
    },
    4: {
        "lessons": [(7, "Comparisons Beyond the Basics"),
                    (8, "Linking Ideas and Building Arguments")],
        "why": "Budget decisions require explicit comparison criteria and a "
            "clear trade-off chain.",
        "use": "Give one comparative frame and one concession linker; learners "
            "apply them in the 75-second recommendation.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 7 and 8.",
        "avoid": "Do not make the arithmetic a grammar exercise.",
    },
    5: {
        "lessons": [(9, "Passive Voice in Natural English"),
                    (15, "Hedging, Emphasis, and Natural Inversion")],
        "why": "Policy language needs qualified claims and focus on the "
            "action or evidence rather than the speaker.",
        "use": "Model 'The claim should be checked' and 'Only if ... can we ...' "
            "for the policy briefing.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 9 and 15.",
        "avoid": "Do not reward impressive-sounding hedges that hide an "
            "unverified claim.",
    },
    6: {
        "lessons": [(10, "Causative Structures"),
                    (11, "Gerunds and Infinitives")],
        "why": "Negotiating responsibilities involves arranging actions and "
            "committing to what someone will do.",
        "use": "Practise 'We'll have the room cleaned by ...' style arrangements "
            "and 'I can do ... / I can't promise ...' in the agreement.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 10 and 11.",
        "avoid": "Do not use real relationship histories as example sentences.",
    },
    7: {
        "lessons": [(13, "Reported Speech and Reporting Verbs"),
                    (14, "Participles and Advanced Sentence Patterns")],
        "why": "Briefings retell a speaker's prediction and compress a causal "
            "chain into a longer turn.",
        "use": "Use one reporting verb and one reduced clause when learners "
            "retell the listening in 45 seconds.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 13 and 14.",
        "avoid": "Do not let the retelling become a written summary.",
    },
    8: {
        "lessons": [(2, "Telling Stories and Describing Experiences"),
                    (16, "Grammar in Real Conversation")],
        "why": "The capstone needs a specific example and responsive, "
            "unscripted answers.",
        "use": "Use one short past-tense example and two clarification moves "
            "during capstone rehearsal.",
        "student_reference": "Optional language support: Grammar for Special "
            "Speaking Lessons 2 and 16.",
        "avoid": "Do not assess memorised complexity as a proxy for communication.",
    },
}

# ---------------------------------------------------------------------------
# Listening-resource inventory (honest, reproducible status data)
# ---------------------------------------------------------------------------

LISTENING_INVENTORY = {
    "verification_date": "14 December 2026",
    "environment": "This sandbox permits outbound access to github.com, "
        "codeload.github.com, api.github.com, registry.npmjs.org, pypi.org and "
        "files.pythonhosted.org only. A live request to www.ted.com failed "
        "(SSL_ERROR_SYSCALL), so no external playback, regional accessibility, "
        "captions, transcript or license claim is verified here. This is an "
        "environment limitation, not evidence that the resources are or are not "
        "available in Afghanistan.",
    "status_vocabulary": ["Verified", "Offline-ready", "Optional", "Unverified",
                          "Not assessed"],
    "policy": "The eight original teacher-read passages are the core listening "
        "route and have matched answer keys. Video-dependent questions have been "
        "retired from the Student Book. Third-party pages are optional enrichment "
        "only: no score, homework or progression decision may depend on them. "
        "Linking is not permission to reproduce audio, video, stills or a "
        "proprietary transcript. Regional access, captions and rights remain "
        "unverified; no claim is made about availability in Afghanistan.",
    "items": [],
}

LISTENING_ROWS = [
    (1, "Original teacher-read active-listening script", None, "TOEFL HOUSE original",
     ["Verified", "Offline-ready"], "Not required — original script supplied",
     "Not applicable — the teacher reads the original script aloud",
     "Matched multiple-choice and True/False key verified in the repository",
     "No third-party permission needed for the original text",
     "Original script and key in the Teacher's Book and Teacher Listening Guide"),
    (2, "Emmanuel Acho — Why you should stop setting goals (yes, really)",
     "https://www.ted.com/talks/emmanuel_acho_why_you_should_stop_setting_goals_yes_really",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'A goal that survived a busy week'"),
    (3, "TED-Ed — How to manage your emotions",
     "https://www.ted.com/talks/ted_ed_how_to_manage_your_emotions",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'A deadline and two explanations'"),
    (4, "Michael Norton — How to buy happiness",
     "https://www.ted.com/talks/michael_norton_how_to_buy_happiness",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'A grant with more than one good use'"),
    (5, "TED-Ed — How will AI change the world?",
     "https://www.ted.com/talks/ted_ed_how_will_ai_change_the_world",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'The quotation that nobody could find'"),
    (6, "Sara Nasserzadeh — The 6 essential ingredients of loving relationships",
     "https://www.ted.com/talks/sara_nasserzadeh_the_6_essential_ingredients_of_loving_relationships",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'A small promise that rebuilt trust'"),
    (7, "Ian Goldin — Navigating our global future",
     "https://www.ted.com/talks/ian_goldin_navigating_our_global_future",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'Two suppliers, one classroom'"),
    (8, "Patricia Ryan — Don't insist on English!",
     "https://www.ted.com/talks/patricia_ryan_don_t_insist_on_english",
     "Third-party streaming page", ["Needs transcript", "Needs permission review"],
     "Not supplied; captions/transcript not verified", "Playback NOT VERIFIED",
     "Question-to-video accuracy NOT VERIFIED", "Reuse permission NOT VERIFIED",
     "Original offline passage 'An interview that measured understanding'"),
]

# Final QA decision: the original teacher-read passage is the core listening
# route in every unit. Third-party videos are optional enrichment and are never
# required for an answer, a score or course completion. No live playback,
# caption, transcript, regional-access or rights claim is made for them.
LISTENING_ROWS = [
    (n, title, url,
     "Optional third-party enrichment; not assessed" if url else "TOEFL HOUSE original",
     ["Optional", "Unverified", "Not assessed"] if url
     else ["Verified", "Offline-ready"],
     "Not reproduced; captions/transcript NOT VERIFIED" if url
     else "Original teacher-read script supplied",
     "Playback and regional access NOT VERIFIED" if url
     else "Not applicable — the teacher reads the original script aloud",
     "Legacy video-dependent questions retired; offline questions and key aligned"
     if url else "Matched short-answer key verified in the repository",
     "Reuse permission NOT VERIFIED; link only" if url
     else "No third-party permission needed for the original text",
     offline)
    for (n, title, url, kind, statuses, transcript, playback, alignment,
         rights, offline) in LISTENING_ROWS
]

# Each unit has a matching offline original with questions and answers.
LISTENING_OFFLINE_ROWS = [
    (1, "A conversation that felt heard", ["Verified", "Offline-ready"]),
    (2, "A goal that survived a busy week", ["Verified", "Offline-ready"]),
    (3, "A deadline and two explanations", ["Verified", "Offline-ready"]),
    (4, "A grant with more than one good use", ["Verified", "Offline-ready"]),
    (5, "The quotation that nobody could find", ["Verified", "Offline-ready"]),
    (6, "A small promise that rebuilt trust", ["Verified", "Offline-ready"]),
    (7, "Two suppliers, one classroom", ["Verified", "Offline-ready"]),
    (8, "An interview that measured understanding", ["Verified", "Offline-ready"]),
]

# ---------------------------------------------------------------------------
# Cultural and contextual safety: student-facing rule and targeted prompt edits
# ---------------------------------------------------------------------------

NON_DISCLOSURE_RULE = (
    "You never have to talk about your own family, income, health, relationships, "
    "beliefs or private experiences. For every question in this book you may use "
    "a fictional person, a hypothetical situation or a third-person example. "
    "Your teacher will not ask you to explain a personal answer. Listening to "
    "different international perspectives does not require agreeing with them."
)

# Exact strings in the original manuscript that pressured personal disclosure.
# The replacement keeps the pedagogical point but offers a safe alternative.
CULTURAL_PROMPT_EDITS = {
    "Have you ever felt that someone was not listening to you?":
        "In a real or fictional situation, what shows that a person is not "
        "listening? You may describe a fictional situation instead.",
    "Have you ever made a decision based on your emotions? What happened?":
        "Can emotions influence a decision? Give a fictional or third-person "
        "example and explain the result.",
    "If someone offered you $1 million, but you could never see your family again, would you accept? Why or why not?":
        "In a fictional story, a character is offered a large sum of money but "
        "must live far from their family. Should the character accept? Explain "
        "your reasoning without referring to your own family.",
    "Have you ever spent money on an experience that made you happier than buying something? Describe it.":
        "Imagine a person spends money on an experience rather than an object. "
        "Why might that choice affect their well-being? Use a fictional example.",
    "Have you ever spent money on someone else and felt happier afterward? Describe your experience.":
        "Why might spending money on another person affect well-being? Discuss "
        "a hypothetical case rather than your own finances.",
    "Have you ever had a priceless experience that money could not replace? Describe it.":
        "Describe a fictional experience that a character might value more "
        "than money. Explain why the value is not only financial.",
    "What are your criteria for marriage?":
        "What qualities might people in general value in a long-term "
        "partnership? Discuss a neutral, third-person example.",
    "Could a marriage survive without your number 1?":
        "In a fictional case, could a long-term partnership survive if one "
        "important quality were missing? Explain your reasoning.",
    "What do you think is the biggest reason marriages fail?":
        "What factors can make a fictional long-term partnership difficult? "
        "Give two possible reasons and one way to address one of them.",
    "Is financial stability necessary for a successful marriage?":
        "Can financial pressure affect a fictional couple's decisions? Discuss "
        "possible effects without referring to anyone's personal finances.",
    "share your personal experiences":
        "share examples, which may be real, fictional or third-person",
}

CULTURAL_TEACHER_GUIDANCE = [
    "Before Units 3, 4 and 6, state the non-disclosure rule aloud and write it "
    "on the board; it is printed in the Student Book.",
    "Use the fictional role cards for relationship, money and emotion tasks; "
    "never ask a learner to explain why they chose a fictional example.",
    "Keep useful international perspectives on relationships, well-being and "
    "language, but frame them as views to evaluate, not as norms to adopt.",
    "If a learner volunteers a personal story, thank them, do not probe for "
    "details, and return the discussion to the fictional case.",
    "Avoid examples involving dating, romantic physical intimacy, family "
    "conflict, personal debt or mental-health disclosure in whole-class "
    "role plays.",
]

# General editorial corrections applied to the proof (exact source strings).
EDITORIAL_EDITS = {
    "FORWARD": "FOREWORD",
    "TOEFL House-Master speaking course": "TOEFL House Master Speaking course",
    "How Is Each Unit Organized?": "How is each unit organized?",
    "When native speakers speak naturally, the words in a sentence often connect, rather than being pronounced as separate units.":
        "In natural connected speech, words often join rather than being "
        "pronounced as separate units. The goal is intelligibility, not accent imitation.",
    "This is especially useful for your students because it helps them sound more fluent and natural, particularly during presentations and extended speaking.":
        "Clear linking helps a listener follow a longer turn, especially in "
        "presentations. Keep key information words clear.",
    "Have students practice these phrases first slowly, then naturally:":
        "Practise these phrases first slowly, then at conversation speed:",
    "This is a very useful pronunciation problem for B2+ students, especially when they are speaking about relationships, experiences, and research.":
        "The -ed ending has three common pronunciations. Clear endings help a "
        "listener understand whether an agreement is current or past.",
}


def validate_enrichment():
    # A replacement that contains its own search string can be applied
    # repeatedly by a text-edit loop. Keep every mapping single-pass safe.
    assert all(old not in new for old, new in CULTURAL_PROMPT_EDITS.items())
    assert all(old not in new for old, new in EDITORIAL_EDITS.items())
    assert list(PRONUNCIATION_WORKSHOPS) == list(range(1, 9))
    assert list(FLUENCY_LADDER) == list(range(1, 9))
    assert list(STUDIO_UPGRADES) == list(range(1, 9))
    assert len(RUBRIC) == 6
    assert all(len(c["levels"]) == 4 for c in RUBRIC)
    assert set(GRAMMAR_INTEGRATION) >= set(range(1, 9))
    assert [row[0] for row in LISTENING_ROWS] == list(range(1, 9))
    assert [row[0] for row in LISTENING_OFFLINE_ROWS] == list(range(1, 9))
    assert all("Optional" in row[4] for row in LISTENING_ROWS if row[2])
    required = ("title", "focus", "explanation", "examples", "teacher_model",
                "controlled", "guided", "communicative", "feedback", "teacher_notes")
    for unit, workshop in PRONUNCIATION_WORKSHOPS.items():
        for key in required:
            assert workshop.get(key), (unit, key)
        assert len(workshop["examples"]) >= 3
        assert len(workshop["controlled"]) >= 3
    for unit, ladder in FLUENCY_LADDER.items():
        for key in ("duration", "load", "timed", "impromptu", "description",
                    "followups", "retell", "repeat", "simulation",
                    "presentation", "assessed"):
            assert ladder.get(key), (unit, key)
        assert len(ladder["followups"]) >= 3
        assert len(ladder["assessed"]["criteria"]) >= 3
    for unit, upgrade in STUDIO_UPGRADES.items():
        for key in ("prep", "followups", "criteria", "twist", "support",
                    "extension", "teacher_steps", "materials", "duration",
                    "reflection", "homework"):
            assert upgrade.get(key), (unit, key)
        assert len(upgrade["followups"]) >= 3
        assert len(upgrade["criteria"]) >= 3
        assert len(upgrade["teacher_steps"]) >= 4
    return True


if __name__ == "__main__":
    validate_enrichment()
    print("SPEAKING ENRICHMENT OK: 8 workshops x 7 parts, 8 fluency steps, "
          "8 studio upgrades, 6 rubric criteria")
