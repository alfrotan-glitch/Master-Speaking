#!/usr/bin/env python3
"""Rebuild the original, aligned Master Speaking TEACHER'S BOOK.

Both volumes share build_master/speaking_studios.py as their lesson authority.
This manuscript includes implementable procedures, spoken models, feedback,
common corrections, assessment anchors, eight original offline listening
scripts with answer keys, and optional publisher-hosted (not copied) video
links for Units 2–8. External media is never required for assessment.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"build_master"))
sys.path.insert(0,str(ROOT/"tools"))
from speaking_studios import UNITS  # noqa
from offline_listening import OFFLINE
from listening_resources import LISTENING_SOURCES  # noqa
import render_curriculum as RC  # noqa
import final_curriculum as FQ  # noqa
import delivery_model as DM  # noqa
import final_editorial_pass as EP  # noqa
from publish_fallback import set_page_number_footer  # noqa

OUT=ROOT/"proof"/"Master Speaking — Teacher's Book (TOEFL House).docx"
NAVY=RGBColor(27,52,76)
TEAL=RGBColor(13,105,110)
MID=RGBColor(85,102,119)
INK=RGBColor(36,44,54)
LIGHT="EDF4F4"
LINE="DCE5E8"


def _shade(cell,fill=LIGHT):
    tcPr=cell._tc.get_or_add_tcPr()
    shd=OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def para(doc,txt="",style=None,bold=False,color=None,size=None):
    p=doc.add_paragraph(style=style)
    r=p.add_run(txt)
    if bold: r.bold=True
    if color: r.font.color.rgb=color
    if size: r.font.size=Pt(size)
    return p



def publisher_link(doc,label,url):
    p=doc.add_paragraph()
    h=OxmlElement("w:hyperlink")
    h.set(qn("r:id"),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
    r=OxmlElement("w:r")
    props=OxmlElement("w:rPr")
    col=OxmlElement("w:color")
    col.set(qn("w:val"),"0D696E")
    props.append(col)
    under=OxmlElement("w:u")
    under.set(qn("w:val"),"single")
    props.append(under)
    r.append(props)
    txt=OxmlElement("w:t")
    txt.text=label
    r.append(txt)
    h.append(r)
    p._p.append(h)
    return p


def lead(doc,heading,body):
    para(doc,heading,bold=True,color=TEAL,size=10)
    para(doc,body)


def rowbox(doc,title,items):
    tbl=doc.add_table(rows=1,cols=1)
    tbl.autofit=False
    cell=tbl.cell(0,0)
    _shade(cell)
    first=cell.paragraphs[0]
    run=first.add_run(title)
    run.bold=True
    run.font.color.rgb=TEAL
    for item in items:
        cell.add_paragraph(item, style="List Bullet")
    doc.add_paragraph()


def _add_page_field(p):
    field=OxmlElement("w:fldSimple")
    field.set(qn("w:instr"),"PAGE")
    p._p.append(field)


def setup(doc):
    for sect in doc.sections:
        sect.page_width=Inches(8.27)
        sect.page_height=Inches(11.69)
        sect.left_margin=Inches(.82)
        sect.right_margin=Inches(.82)
        sect.top_margin=Inches(.82)
        sect.bottom_margin=Inches(.8)
        f=sect.footer.paragraphs[0]
        f.alignment=WD_ALIGN_PARAGRAPH.RIGHT
        f.add_run("TOEFL HOUSE  •  MASTER SPEAKING  |  TEACHER'S BOOK  •  ")
        _add_page_field(f)
    normal=doc.styles["Normal"]
    normal.font.name="Aptos"
    normal.font.size=Pt(10)
    normal.font.color.rgb=INK
    normal.paragraph_format.space_after=Pt(6)
    for name,size,color in [("Title",30,NAVY),("Heading 1",17,NAVY),("Heading 2",12,TEAL),("Heading 3",10,NAVY)]:
        st=doc.styles[name]
        st.font.name="Aptos Display" if name!="Heading 3" else "Aptos"
        st.font.size=Pt(size)
        st.font.color.rgb=color
        st.font.bold=True
        st.paragraph_format.space_before=Pt(16 if name=="Heading 1" else 10)
        st.paragraph_format.space_after=Pt(7)
        st.paragraph_format.keep_with_next=True
    for name in ["Studio Quote","Studio Note"]:
        if name not in doc.styles:
            s=doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
            s.base_style=normal
            s.font.size=Pt(9.5)
            s.font.italic=True
            s.font.color.rgb=MID
            s.paragraph_format.left_indent=Inches(.18)
    props=doc.core_properties
    props.title="Master Speaking — Teacher's Book"
    props.author="TOEFL HOUSE"
    props.subject="Unit teaching guidance and speaking assessment"
    props.keywords="communication, speaking, teacher guide, TOEFL HOUSE"


def heading(doc,title,level=1):
    return doc.add_heading(title,level)


def bullets(doc,entries):
    for item in entries:
        para(doc,item,style="List Bullet")


def cover(doc):
    for _ in range(6):doc.add_paragraph()
    p=para(doc,"TOEFL HOUSE",bold=True,color=TEAL,size=15)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p=para(doc,"MASTER SPEAKING",bold=True,color=NAVY,size=33)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p=para(doc,"THE TEACHER'S BOOK",bold=True,color=NAVY,size=22)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p=para(doc,"Eight thematic units · Speaking studios · Classroom-ready tasks",color=MID,size=12)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for _ in range(3):doc.add_paragraph()
    p=para(doc,"Teach for interaction. Assess what learners can actually do.",color=TEAL,size=13)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()


def foundation(doc):
    heading(doc,"HOW TO TEACH WITH THIS BOOK")
    para(doc,"This companion is designed for one shared classroom. All learners follow the same task. Offer a brief sentence frame or preparation time where helpful; invite more independent reasoning and unscripted responses when learners are ready. Never divide activities into separate student-level tracks.")
    para(doc,"The core outcome is communicative action: students must explain a real choice, listen to another person, respond to a challenge, and revise what they say. A complicated sentence that does not communicate its intended meaning earns no special reward.")
    heading(doc,"A repeatable 70-minute Studio session",2)
    para(doc,"The corrected model is 2 months, 8 teaching weeks, 4 sessions per week, 32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes. Every Day 4 Studio uses the eight timed stages below. The third column is the conservative active learner-talk allocation; its sum is verified against the 42-minute minimum.")
    timings=DM.SESSION_TIMINGS["Studio performance"]
    t=doc.add_table(rows=1,cols=3)
    t.style="Light Shading Accent 1"
    t.rows[0].cells[0].text="Required timing category"
    t.rows[0].cells[1].text="Minutes"
    t.rows[0].cells[2].text="Active learner talk"
    for label,value,talk in timings:
        cells=t.add_row().cells
        cells[0].text=label
        cells[1].text=str(value)
        cells[2].text=str(talk)
    cells=t.add_row().cells
    cells[0].text="TOTAL"
    cells[1].text=str(sum(x[1] for x in timings))
    cells[2].text=str(sum(x[2] for x in timings))
    assert sum(x[1] for x in timings)==70
    assert sum(x[2] for x in timings)>=42
    para(doc,"If time is lost, shorten reading preparation or move vocabulary review to homework. Never cancel the Studio, assessed performance, follow-up questions, feedback or repeat-and-improve stage. Grammar for Special Speaking is a separate complementary course and adds no sessions.",style="Studio Note")
    heading(doc,"Before, during, after",2)
    bullets(doc,[
        "Before: read the original unit and this studio; verify the external listening source and prepare a transcript or permitted alternative.",
        "During: give a clear mission, model a very short exchange, let pairs speak, gather evidence quietly, and return to two or three recurring problems.",
        "After: ask students what they improved on a second attempt; give one priority for the next conversation rather than a list of every mistake."
    ])
    heading(doc,"Feedback that changes the next attempt",2)
    para(doc,"Use the same sequence every time: (1) identify what the learner already did to communicate, (2) quote or paraphrase one observable problem, (3) model a more natural alternative, (4) ask the learner to repeat the same communicative move in a new turn. Do not interrupt a developing conversation for every minor error.")
    heading(doc,"One shared six-criterion speaking rubric",2)
    para(doc,"The full six-criterion rubric with four performance descriptors per criterion, the baseline/unit/mid-course/final assessment blueprint, the student progress record, feedback guidance and rater-consistency guidance are in SPEAKING ASSESSMENT SYSTEM at the front of this book. Score each criterion from 1 to 4; total /24.")
    para(doc,"Use criterion-level evidence, not accent, personality, or an assumption that longer sentences are always better. When comparing performances, use the same task structure, preparation time and criteria. If the prompts differ significantly, describe improvement cautiously.",style="Studio Note")
    heading(doc,"Accessible and respectful participation",2)
    para(doc,"Always allow learners to invent a character or use a fictional example. Nobody must disclose income, personal relationships, political beliefs, family conflict or health circumstances. Do not treat a person's accent as an error unless a sound prevents understanding; offer clarification and repair practice to everyone. Pair roles rotate.")
    heading(doc,"Unit map",2)
    for U in UNITS:
        para(doc,f"Unit {U['unit']} — {U['name']}: {U['can_do']}")

    heading(doc,"Optional grammar bridges across the two speaking books",2)
    para(doc,"The companion Grammar for Special Speaking course offers useful language forms, but these connections are not a prescribed calendar or separate learner pathway. Select a brief pattern only when it helps learners complete a genuine communicative task. The full GRAMMAR INTEGRATION MAP at the front of this book gives the rationale, classroom use and limits for each connection.")
    links=[
        ("Unit 1 | Listening and clarification","L3 Questions and follow-up questions; L12 Relative clauses for descriptions"),
        ("Unit 2 | Goals and contingency","L1 Tenses for real communication; L5 Conditionals for decisions"),
        ("Unit 3 | Emotions and respectful requests","L4 Modal verbs; L6 Wishes, regrets and hypothetical situations"),
        ("Unit 4 | Budget trade-offs","L7 Comparisons; L8 Linking ideas and building arguments"),
        ("Unit 5 | AI and evidence","L9 Passive voice; L15 Hedging, emphasis and natural inversion"),
        ("Unit 6 | Boundaries and agreements","L10 Causative structures; L11 Gerunds and infinitives"),
        ("Unit 7 | Global consequences","L13 Reported speech; L14 Participle and sentence patterns"),
        ("Unit 8 | Clear, responsive English","L2 Storytelling; L16 Grammar in real conversation"),
    ]
    for title,lessons in links:
        para(doc,title,bold=True,color=TEAL)
        para(doc,lessons)
    doc.add_page_break()


def unit_guide(doc,U):
    n=U["unit"]
    heading(doc,f"UNIT {n} | {U['name'].upper()}")
    para(doc,"Theme: "+U["theme"],bold=True,color=TEAL)
    rowbox(doc,"Speaking outcome",[U["mission"],U["can_do"]])
    heading(doc,"Before students speak",2)
    lead(doc,"Teaching focus",U["teacher"]["aim"])
    lead(doc,"Pre-teach in context",U["teacher"]["preteach"])
    heading(doc,"Language bank",2)
    bullets(doc,U["language"])
    heading(doc,"Opening interaction",2)
    para(doc,U["warmup"])
    heading(doc,"Guided pair-speaking mission",2)
    para(doc,U["pair"]["title"],bold=True)
    para(doc,U["pair"]["setup"])
    bullets(doc,U["pair"]["roles"])
    for i,step in enumerate(U["pair"]["steps"],1):
        para(doc,f"{i}. {step}")
    rowbox(doc,"Completion evidence",[U["pair"]["target"],U["teacher"]["evidence"]])
    heading(doc,"Short model exchange",2)
    for line in U["model"]:
        para(doc,line,style="Studio Quote")
    if n in OFFLINE and n != 1:
        # Unit 1's original script and full key are in the dedicated Listening
        # Delivery section, avoiding a duplicate passage in the unit guide.
        offline=OFFLINE[n]
        heading(doc,"No-internet alternative listening",2)
        para(doc,"Core offline route: read this original passage once without interruptions, then a second time for note-taking. It is NOT the transcript of a publisher-hosted video. Students answer the matching short-answer questions in Chapter 2 and use the same passage for the Studio retell. Use the key below; suggested discussion answers are illustrative, not exclusive.",style="Studio Note")
        para(doc,offline["title"],bold=True,color=TEAL)
        for paragraph in offline["script"]:
            para(doc,paragraph)
        heading(doc,"Answers for this original passage",3)
        for i,(question,answer) in enumerate(offline["checks"],1):
            para(doc,f"{i}. {question}  Answer: {answer}")
        lead(doc,"After-listening interaction",offline["talk"])
    heading(doc,"Challenge and mini-presentation",2)
    lead(doc,"Reasoned discussion",U["challenge"])
    lead(doc,"Independent speaking",U["presentation"])
    heading(doc,"Likely error and targeted response",2)
    lead(doc,"Listen for",U["teacher"]["pitfall"])
    lead(doc,"Respond by",U["teacher"]["correction"])
    heading(doc,"Adapting support without splitting the class",2)
    lead(doc,"When the task is difficult",U["teacher"]["support"])
    lead(doc,"When the first attempt is successful",U["teacher"]["stretch"])
    heading(doc,"Assessment and next attempt",2)
    para(doc,U["feedback"])
    para(doc,"Ask learners to retry the same communicative task with a new partner, then complete a one-sentence self-check: 'Today I improved my ability to ... by ...'.")
    lead(doc,"Transfer beyond the lesson",U["transfer"])
    doc.add_page_break()


def listening(doc):
    heading(doc,"LISTENING DELIVERY AND ANSWER GUIDANCE")
    para(doc,"The eight original teacher-read passages below are the core, "
         "offline listening route. Every Student Book Chapter 2 task and every "
         "Studio retell uses one of these passages and its matching short-answer "
         "key. Optional publisher-hosted pages are listed at the end for "
         "enrichment only: no playback, regional accessibility, caption, "
         "transcript accuracy or reuse permission is claimed as verified.")
    heading(doc,"Standard two-reading procedure",2)
    for i,step in enumerate(FQ.LISTENING_TEACHER_PROCEDURE,1):
        para(doc,f"{i}. {step}")
    heading(doc,"Unit 1 | Original active-listening passage",2)
    unit1=OFFLINE[1]
    para(doc,unit1["title"],bold=True,color=TEAL)
    para(doc,"Read the passage once for its main idea and once for specific "
         "answers. Do not distribute the script until after the first listening "
         "attempt.",style="Studio Note")
    for paragraph in unit1["script"]:
        para(doc,paragraph)
    heading(doc,"Unit 1 | Answer key",3)
    for i,(question,answer) in enumerate(unit1["checks"],1):
        para(doc,f"{i}. {question}  Answer: {answer}")
    lead(doc,"After-listening interaction",unit1["talk"])
    para(doc,"Accept equivalent wording when it is supported by the passage. "
         "Suggested discussion answers in this book are illustrative, not "
         "exclusive.",style="Studio Note")
    heading(doc,"All eight offline routes and key locations",2)
    for n in range(1,9):
        passage=OFFLINE[n]
        location=("this section" if n==1
                  else f"the Unit {n} guide, 'No-internet alternative listening'")
        para(doc,f"Unit {n} — {passage['title']}: {len(passage['checks'])} "
             f"short-answer items with a complete key in {location}. "
             f"Transfer question: {passage['talk']}")
    heading(doc,"Units 2–8 | Optional publisher-page index",2)
    para(doc,"These links are not required for any answer or score. Keep "
         "third-party media on its original host; do not reproduce a "
         "proprietary transcript.",style="Studio Note")
    for n,theme,title,url in LISTENING_SOURCES[1:]:
        heading(doc,f"Unit {n}: {theme}",3)
        para(doc,title,bold=True)
        publisher_link(doc,"Open optional publisher page",url)
        para(doc,f"Printed address for a non-clickable copy: {url}",style="Studio Note")
        para(doc,"Status: optional enrichment; playback, captions, regional "
             "access, question alignment to the video and reuse permission "
             "NOT VERIFIED. Use the original offline passage instead.",style="Studio Note")
    heading(doc,"When the source cannot be played",2)
    para(doc,"Use the unit's original passage and key. Keep the same speaking "
         "goal, follow-up question, paraphrase and improved retell. Do not "
         "silently substitute unrelated media and retain an old answer key.")
    doc.add_page_break()


def close(doc):
    heading(doc,"FINAL PERFORMANCE AND TEACHER RECORD")
    para(doc,"Administer parallel Form B inside Session 31 under the same conditions as baseline Form A in Session 1, before the richer Unit 8 capstone in Session 32. Form B is the fair progress-comparison task; both forms use a 60-second response, one unscripted examiner question, one learner clarification question, the same preparation and the same six criteria. The capstone is a 90-second argument linked to a unit topic, with a relevant example, an acknowledged alternative view and two unscripted follow-up questions. Ask learners to clarify or repair once if necessary. Score all six criteria with written evidence, then complete the learner's progress record. Do not compare the capstone raw total directly with Form A.")
    heading(doc,"Final assessment record — six criteria",2)
    for label in ("Learner / date / prompt", "Preparation and speaking time",
                  "Fluency and coherence /4",
                  "Vocabulary range and appropriateness /4",
                  "Grammatical control /4",
                  "Pronunciation and intelligibility /4",
                  "Interaction and communication strategies /4",
                  "Task achievement /4", "Total /24",
                  "Evidence for two borderline decisions",
                  "One observed strength", "One concrete revision",
                  "Learner's self-check", "Learner's next speaking action"):
        para(doc,label+": __________________________________________")
    para(doc,"A learner's strongest performance is not necessarily the longest or most grammatical-sounding one. Listen for a delivered message and a response to another person. Compare criterion-level evidence with the baseline snapshot, never raw totals from differently structured tasks. Accent similarity is not a criterion.",style="Studio Note")
    heading(doc,"Baseline, unit and mid-course records",2)
    para(doc,"Use the same six criteria for baseline Form A inside Session 1, each unit's assessed Studio performance, mid-course moderation inside Session 16, final Form B inside Session 31 and the Session 32 capstone. Placement is before Session 1 and adds no taught session. The writable Student Progress Record in the Student Book has one row per assessment. Keep recordings or observation sheets for moderation.")
    para(doc,"If two teachers are available, independently score the same two performances at the start of a scoring cycle and discuss any criterion that differs by more than one level. If evidence for a criterion is missing, observe another performance rather than guessing.",style="Studio Note")
    heading(doc,"Publication and safeguarding note",2)
    para(doc,"This book is a reproducible teaching resource, not proof of independent classroom effectiveness or third-party video redistribution permission. Review all practice items against the original published source, perform a print/device proof and record professional signoff before commercial release.")
    para(doc,"TOEFL HOUSE • Master Speaking • Instructor edition",bold=True,color=TEAL)


def main():
    assert len(UNITS)==8 and [u["unit"] for u in UNITS]==list(range(1,9))
    doc=Document()
    setup(doc)
    cover(doc)
    RC.teacher_front_matter(doc)
    RC.teacher_final_qa_sections(doc)
    foundation(doc)
    for U in UNITS:
        unit_guide(doc,U)
        RC.teacher_unit_plans(doc,U["unit"])
    listening(doc)
    close(doc)
    set_page_number_footer(doc, "Master Speaking — Teacher's Book")
    editorial_pass = EP.apply_editorial_pass(doc)
    editorial_residuals = EP.validate_editorial_pass(doc)
    qa_dir = ROOT / ".qa" / "final"
    qa_dir.mkdir(parents=True, exist_ok=True)
    (qa_dir / "editorial_teacher.json").write_text(
        json.dumps({"editorial_pass": editorial_pass,
                    "editorial_residuals": editorial_residuals},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    OUT.parent.mkdir(exist_ok=True)
    doc.save(OUT)
    print("TEACHER_EDITORIAL_PASS:", editorial_pass["exact_replacements"],
          "exact,", editorial_pass["style_replacements"], "style,",
          editorial_pass["whitespace_nodes_normalized"], "whitespace;",
          "residuals:", editorial_residuals["residual_markers"])
    print("MASTER_TEACHER_BOOK:",OUT,OUT.stat().st_size, "bytes")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
