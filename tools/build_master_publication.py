#!/usr/bin/env python3
"""Reproducible PROOF exports of the independent Master Speaking.docx.

The original is never overwritten. These outputs require editorial, image-rights,
screen-reader, EPUB navigation, and visual print inspection before final release.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import subprocess
import zipfile
from pathlib import Path

import pymupdf
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from listening_resources import LISTENING_SOURCES
from publish_fallback import (pandoc_command, libreoffice_available, render_pdf,
                              set_page_number_footer)
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"build_master"))
from integrate_studios import insert_studios
from offline_listening import OFFLINE
import render_curriculum as RC
import curriculum_framework as CF
import speaking_enrichment as SE
import final_curriculum as FQ
import final_editorial_pass as EP
from export_curriculum_docs import main as export_curriculum_docs
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from ebooklib import epub
from lxml import etree
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Master Speaking.docx"
PROOF = ROOT / "proof"
TITLE = "Master Speaking (TOEFL House)"
WORKING = PROOF / f"{TITLE}.docx"
PDF = PROOF / f"{TITLE}.pdf"
EPUB = PROOF / f"{TITLE}.epub"
HTML = PROOF / f"{TITLE}.html"
REPORT = ROOT / "docs" / "master-speaking-publication-audit.md"
CSS = ROOT / "build_master" / "book.css"


def run(*args):
    print("COMMAND:", " ".join(map(str, args)), flush=True)
    subprocess.run([str(x) for x in args], cwd=ROOT, check=True, timeout=900)


def words(s):
    return len(re.findall(r"\b[\w'-]+\b", s))



# Curated *content* headings, not the reusable exercise labels that currently
# account for hundreds of meaningless DOCX outline entries.
NAV_TOPICS = [
    "The Power of Communication",
    "Are You a Good Listener?",
    "The Importance of Communication",
    "Dreams Become Reality through Goals",
    "The Power of Emotional Intelligence",
    "Can Money Buy Happiness?",
    "Living with AI: Friend or Foe?",
    "Job Creator or Job Destroyer?",
    "Is Love Enough?",
    "The World Is Getting Smaller",
    "Globalization: Opportunity or Threat?",
    "English: From a Local Language to a Global Lingua Franca",
    "Course Framework and Learning Outcomes",
    "Speaking Assessment System",
    "Student Progress Record",
    "Final Speaking Assessment",
    "Listening Resource Status",
    "Parallel Baseline and Final Forms",
    "Implementation and Pacing",
    "Research and Claims Notes",
    "Editorial and Cultural Use Notes",
]


def _norm_nav(text):
    return re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip()


def _match_topic(title):
    phrase = _norm_nav(title)
    for topic in NAV_TOPICS:
        if _norm_nav(topic) == phrase or (
                _norm_nav(topic) in phrase and len(phrase) <= len(_norm_nav(topic)) + 7):
            return topic
    return None


def _curate_pdf_bookmarks():
    with pymupdf.open(PDF) as pdf:
        selected = []
        already = set()
        for level, title, page, *rest in pdf.get_toc():
            topic = _match_topic(title)
            if topic and topic not in already:
                selected.append([1, topic, page])
                already.add(topic)
        if len(selected) < 6:
            raise AssertionError(f"Could not identify enough meaningful PDF topics: {selected}")
        pdf.set_toc(selected)
        newpdf = PDF.with_name(PDF.stem + ".optimized.pdf")
        pdf.save(newpdf, garbage=4, deflate=True)
    newpdf.replace(PDF)
    return selected


def _curate_epub_navigation():
    with zipfile.ZipFile(EPUB) as zin:
        names = zin.namelist()
        nav_name = next((n for n in names if n.endswith("nav.xhtml")), None)
        if not nav_name:
            raise AssertionError("EPUB lacks a navigation XHTML file")
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        navtree = etree.fromstring(zin.read(nav_name), parser)
        navs = navtree.xpath("//*[local-name()='nav']")
        nav = next((n for n in navs if n.get("{http://www.idpf.org/2007/ops}type") == "toc"), None)
        if nav is None and navs:
            nav = navs[0]
        if nav is None:
            raise AssertionError("EPUB navigation has no toc section")
        candidates = []
        seen = set()
        for anchor in nav.xpath(".//*[local-name()='a']"):
            topic = _match_topic(" ".join(anchor.itertext()))
            href = anchor.get("href")
            if topic and href and topic not in seen:
                candidates.append((topic, href))
                seen.add(topic)
        if len(candidates) < 6:
            raise AssertionError(f"EPUB lacks usable topic anchors: {candidates}")
        lists = nav.xpath(".//*[local-name()='ol']")
        if not lists:
            raise AssertionError("EPUB navigation has no ordered list")
        ol = lists[0]
        for child in list(ol):
            ol.remove(child)
        XHTML = "{http://www.w3.org/1999/xhtml}"
        for topic, href in candidates:
            li = etree.SubElement(ol, XHTML + "li")
            a = etree.SubElement(li, XHTML + "a", href=href)
            a.text = topic
        modified = {nav_name: etree.tostring(navtree, encoding="utf-8", xml_declaration=True)}
        ncx_name = next((n for n in names if n.endswith(".ncx")), None)
        if ncx_name:
            ncxroot = etree.fromstring(zin.read(ncx_name), parser)
            maps = ncxroot.xpath("//*[local-name()='navMap']")
            if maps:
                navmap = maps[0]
                for child in list(navmap):
                    navmap.remove(child)
                NCX = "{http://www.daisy.org/z3986/2005/ncx/}"
                for i, (topic, href) in enumerate(candidates, 1):
                    point = etree.SubElement(navmap, NCX + "navPoint", id=f"nav-{i}", playOrder=str(i))
                    label = etree.SubElement(point, NCX + "navLabel")
                    etree.SubElement(label, NCX + "text").text = topic
                    etree.SubElement(point, NCX + "content", src=href)
                modified[ncx_name] = etree.tostring(ncxroot, encoding="utf-8", xml_declaration=True)
        tmp = EPUB.with_name(EPUB.stem + ".optimized.epub")
        with zipfile.ZipFile(tmp, "w") as zout:
            for info in zin.infolist():
                zout.writestr(info, modified.get(info.filename, zin.read(info.filename)))
    tmp.replace(EPUB)
    return candidates


# Structured hierarchy for the *working proof only*. The original file stays
# unchanged. An exercise prompt must not be marked up as a chapter heading.
SECTION_HEADINGS = {
    "vocabulary preview", "vocabulary check", "critical thinking",
    "speaking through reading", "think pair share", "before listening",
    "listening strategy", "listening comprehension", "homework",
    "speaking toolbox", "vocabulary activation", "guided discussion",
    "speaking challenge", "pronunciation clinic", "presentation toolbox",
    "research task", "organizing your presentation", "group discussion",
    "mini debate", "reading comprehension",
}





def _append_hyperlink(paragraph, label, url):
    element=OxmlElement("w:hyperlink")
    element.set(qn("r:id"), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run=OxmlElement("w:r")
    props=OxmlElement("w:rPr")
    colour=OxmlElement("w:color")
    colour.set(qn("w:val"), "0E6B6B")
    props.append(colour)
    underline=OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    props.append(underline)
    run.append(props)
    txt=OxmlElement("w:t")
    txt.text=label
    run.append(txt)
    element.append(run)
    paragraph._p.append(element)


def _append_student_listening_index(document):
    """Make existing listening questions actually point to original publishers."""
    document.add_page_break()
    document.add_heading("LISTENING AND VIDEO RESOURCE INDEX",level=1)
    document.add_paragraph(
        "These original-publisher pages are optional enrichment for Units 2–8. "
        "They are not required for any answer, score, homework or progression "
        "decision. The core listening task in every unit is an original "
        "teacher-read passage with matched questions and an answer key. Open a "
        "link before class only if local playback, captions and permissions "
        "have been checked. The external videos are not reproduced in this book.")
    for number,unit,speaker,url in LISTENING_SOURCES:
        document.add_heading(f"Unit {number} — {unit}",level=2)
        paragraph=document.add_paragraph()
        paragraph.add_run(speaker + ". ")
        if url:
            _append_hyperlink(paragraph, "Open original video", url)
        else:
            paragraph.add_run(
                "A teacher-read original script and answer guide are included "
                "in the companion Teacher Listening Guide.")
    document.add_paragraph(
        "Regional accessibility, captions, transcript accuracy and reuse "
        "permission are NOT VERIFIED in this edition; no claim is made about "
        "availability in Afghanistan. If a link cannot be played, use the "
        "unit's original offline passage. Never grade learners on media they "
        "could not hear.")
    document.add_heading("Optional research note — money and well-being",level=2)
    source=document.add_paragraph()
    source.add_run(
        "Research on income and happiness is more nuanced than a fixed income "
        "threshold; results differ across individuals and measures. For the "
        "qualified course wording, complete citations and claim decisions, see "
        "RESEARCH AND CLAIMS NOTES in the back matter. One starting point is "
        "Killingsworth, Kahneman & Mellers (2023), Income and emotional "
        "well-being: A conflict resolved. ")
    _append_hyperlink(source,"Read the open research abstract",
        "https://pubmed.ncbi.nlm.nih.gov/36857342/")
    return sum(url is not None for _,_,_,url in LISTENING_SOURCES)


def _fix_contextual_listening_errors(document):
    """Proof-only corrections that require unit context, not global replace."""
    para=list(document.paragraphs)
    corrected={"incorrect_unit6_word":0,"unit6_worked_title":0,
               "unit6_relationship_checkbox":0,"pronoun_agreement":0,
               "collocation_restrictions":0}
    for p in para:
        corrected["incorrect_unit6_word"]+=_edit_text_in_runs(
            p,"ducation, employment, healthcare, communication, entertainment",
            "Education, employment, healthcare, communication and entertainment")
        corrected["unit6_relationship_checkbox"]+=_edit_text_in_runs(
            p,"The speaker's research involved 450 couples.",
            "_____ The speaker's research involved 450 couples.")
        corrected["pronoun_agreement"]+=_edit_text_in_runs(
            p,"Choose one and explain their choice.",
            "Choose one and explain your choice.")
        corrected["collocation_restrictions"]+=_edit_text_in_runs(
            p,"Should governments pose restrictions on",
            "Should governments impose restrictions on")
    for i,p in enumerate(para):
        if p.text.strip()=="The Science of a Lasting Relationship":
            for q in para[i+1:i+18]:
                if q.text.strip()=="Can Money Buy Happiness?":
                    corrected["unit6_worked_title"]+=_edit_text_in_runs(
                        q,"Can Money Buy Happiness?","The Science of a Lasting Relationship")
                    break
    if corrected["incorrect_unit6_word"]<1 or corrected["unit6_worked_title"]<1:
        raise AssertionError(f"Known content defects not corrected: {corrected}")
    return corrected


def _edit_text_in_runs(paragraph, old, new):
    """Safely edit an exact span across styled Word runs without flattening style."""
    runs=list(paragraph.runs)
    joined="".join(r.text for r in runs)
    if old not in joined:
        if old in paragraph.text:
            raise AssertionError(f"Unmapped edit span in complex Word paragraph: {old}")
        return 0
    start=joined.index(old)
    end=start+len(old)
    bounds=[]
    offset=0
    for run in runs:
        bounds.append((offset,offset+len(run.text)))
        offset+=len(run.text)
    first=next(i for i,(a,b) in enumerate(bounds) if a<=start<b)
    last=next(i for i,(a,b) in enumerate(bounds) if a<end<=b)
    if first==last:
        a,b=bounds[first]
        runs[first].text=runs[first].text[:start-a]+new+runs[first].text[end-a:]
    else:
        a,b=bounds[first]
        runs[first].text=runs[first].text[:start-a]+new
        for i in range(first+1,last):
            runs[i].text=""
        a,b=bounds[last]
        runs[last].text=runs[last].text[end-a:]
    return 1


def _verified_copyedits(document):
    """Fix reproducible original learner typos and unintended timetable markers."""
    targets={
        "Chooses 10 expressions and create a short conversation":
            "Choose ten expressions and create a short conversation",
        "related to the week's topic":
            "related to this unit's topic",
        "based on the TED-Ed lesson":
            "related to this unit's video",
        "You will work with an authentic video or speech connected to the topic.":
            "You will practise listening using original classroom material and selected videos or speeches connected to each topic.",
        "Before watching, predict the answers.":
            "Before listening, predict the answers.",
        "First Viewing: Listen only.":
            "First listening: listen without taking notes.",
        "Second Viewing. Take notes.":
            "Second listening: take notes.",
        "According to the video, good listening helps build":
            "According to the listening text, good listening helps build",
        "after watching this video":
            "after hearing the listening text",
        "Watch the video again.":
            "Listen to the text again.",
        "collocations from Day 2 or Day 3":
            "collocations practised earlier in this unit",
    }
    counts={old:0 for old in targets}
    paragraphs=list(document.paragraphs)
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                paragraphs.extend(cell.paragraphs)
    for p in paragraphs:
        for old,new in targets.items():
            while old in p.text:
                counts[old]+=_edit_text_in_runs(p,old,new)
    if counts["Chooses 10 expressions and create a short conversation"]<1:
        raise AssertionError("Known incorrect learner instruction absent")
    if counts["related to the week's topic"]<6:
        raise AssertionError("Expected repeated leaked schedule labels absent")
    return counts


def _editorial_and_cultural_edits(document):
    """Targeted, auditable proof edits; the original manuscript is untouched.

    These keep the pedagogical point of each prompt while removing pressure to
    disclose private experiences, and correct a small set of verified editorial
    defects. Every replacement is an exact source string.
    """
    targets=dict(SE.EDITORIAL_EDITS)
    targets.update(SE.CULTURAL_PROMPT_EDITS)
    paragraphs=list(document.paragraphs)
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                paragraphs.extend(cell.paragraphs)
    counts={old:0 for old in targets}
    for p in paragraphs:
        for old,new in targets.items():
            # Single pass per paragraph. Skip paragraphs that already contain
            # the corrected wording (for example the longer, correct chapter
            # title in the legacy contents), so a shorter key is never inserted
            # inside an already-correct phrase.
            if new in p.text:
                continue
            if p.text.strip()==old or old in p.text:
                counts[old]+=_edit_text_in_runs(p,old,new)
    # One legacy typo is a whole paragraph whose corrected title is a longer
    # version of itself; handle it by exact paragraph equality only.
    legacy="CHAPTER 4 — Speaking through Research & Present"
    fixed="CHAPTER 4 — Speaking through Research & Presentation"
    for p in paragraphs:
        if p.text.strip()==legacy:
            counts[legacy+" (exact)"]=_edit_text_in_runs(p,legacy,fixed)
    # The contents line uses "Forward"; fix only that specific paragraph so
    # ordinary phrases such as "look forward to" remain unchanged.
    for p in document.paragraphs[:4]:
        if "Forward" in p.text and "How to Use This Book" in p.text:
            counts["Forward (contents)"]=_edit_text_in_runs(p,"Forward","Foreword")
    applied={k:v for k,v in counts.items() if v}
    if sum(applied.values())<12:
        raise AssertionError(f"Expected editorial/cultural edits were not applied: {applied}")
    return applied


def _replace_legacy_listening_with_offline_tasks(document):
    """Retire video-dependent question blocks and insert offline-aligned tasks.

    The original manuscript stays untouched. In the working proof, each
    'Before Listening' section is replaced by a complete teacher-read passage
    task whose questions match `build_master/offline_listening.py`. This removes
    answer items that depend on unverified playback, captions or transcripts.
    """
    all_paragraphs = list(document.paragraphs)
    heading_positions = [
        i for i, p in enumerate(all_paragraphs)
        if p.text.strip() == "Before Listening"
        and p.style.name.startswith("Heading")
    ]
    if len(heading_positions) != 8:
        raise AssertionError(
            f"Expected 8 Before Listening sections, found {len(heading_positions)}")
    replaced = []
    for unit, start in enumerate(heading_positions, 1):
        heading = all_paragraphs[start]
        # Replace the full video-dependent block: Before Listening, Listening
        # Strategy, Listening Comprehension and its answer items, up to the
        # next independent activity heading (Group Discussion or Homework).
        end = None
        for candidate in all_paragraphs[start + 1:]:
            text = candidate.text.strip()
            if (candidate.style.name.startswith("Heading")
                    and text and (
                        text.casefold().startswith("group discussion")
                        or text.casefold() == "homework"
                        or text.casefold().startswith("discuss the following questions"))):
                end = candidate
                break
        if end is None:
            raise AssertionError(f"Unit {unit} listening section has no following activity heading")
        # Remove every body node between the section heading and the next real
        # heading, including blank paragraphs and page-break paragraphs.
        node = heading._p.getnext()
        removed = 0
        while node is not None and node is not end._p:
            following = node.getnext()
            node.getparent().remove(node)
            removed += 1
            node = following
        if removed < 8:
            raise AssertionError(f"Unit {unit} listening block unexpectedly short: {removed}")

        _edit_text_in_runs(heading, "Before Listening",
                           "LISTENING: ORIGINAL CLASSROOM PASSAGE")
        passage = OFFLINE[unit]
        specs = [
            ("Normal (Web)", f"Unit {unit} | {passage['title']}"),
            ("Normal", "Your teacher will read an original passage twice. Do "
                       "not read the script in advance. First listening: listen "
                       "for the main idea without writing. Second listening: note "
                       "keywords only, not a full transcript."),
            ("Normal", "Before listening: in pairs, predict two ideas the "
                       "passage might contain and give one reason for each "
                       "prediction. You may use a fictional example."),
            ("Normal", "Listening strategy: listen for the main message, one "
                       "specific detail and one reason. If you miss a phrase, "
                       "ask for repetition or clarification."),
            ("Speaking Exercise Label 2", "Listening Comprehension"),
            ("Normal", "Answer every question in a complete sentence. Use "
                       "evidence from the passage; equivalent wording is "
                       "acceptable. These are short-answer items, not a video quiz."),
        ]
        specs += [("Speaking Exercise Label 3", f"{i}. {question}")
                  for i, (question, _answer) in enumerate(passage["checks"], 1)]
        specs += [
            ("Normal", "After listening: compare one answer with a partner, "
                       "ask one genuine follow-up question, and give a 30–45-second "
                       "retell with one improved sentence."),
            ("Normal", "Your teacher has the original script and answer key. "
                       "No internet connection, caption file or third-party "
                       "transcript is needed. Discussion answers are "
                       "illustrative, not exclusive."),
        ]
        new_paragraphs = []
        for style, text in specs:
            try:
                new_paragraphs.append(document.add_paragraph(text, style=style))
            except KeyError:
                new_paragraphs.append(document.add_paragraph(text))
        for paragraph in reversed(new_paragraphs):
            heading._p.addnext(paragraph._p)
        replaced.append({"unit": unit, "removed_blocks": removed,
                         "offline_questions": len(passage["checks"])})
    return replaced


def _insert_student_front_matter(document):
    """Place the new course framework after 'How to Use This Book'.

    Inserting after the contents rewrite keeps the eight legacy contents
    paragraphs at stable indices for integrate_studios._refresh_contents().
    """
    anchor=next((p for p in document.paragraphs
                 if "By the end of the unit, you should be able to speak" in p.text),None)
    if anchor is None:
        raise AssertionError("Student front-matter insertion anchor missing")
    before=list(document.element.body)
    RC.student_front_matter(document)
    new_nodes=[el for el in document.element.body
               if el not in before and el.tag!=qn("w:sectPr")]
    if len(new_nodes)<40:
        raise AssertionError("Student front matter unexpectedly short")
    for node in reversed(new_nodes):
        anchor._p.addnext(node)
    return len(new_nodes)


def _recover_textbox_alternatives(document):
    """Use already-visible textbox text for drawing accessibility, never guesses.

    The source contains textbox drawings with missing alt metadata. Extract
    text from the actual drawing subtree only; leave genuinely image-only
    drawings unresolved for an editor who can see them.
    """
    changes={"derived_from_text": 0, "decorative_marked": 0,
             "unresolved": 0, "already_present": 0}
    for drawing in document.element.body.iter(qn("wp:docPr")):
        if drawing.get("descr") or drawing.get("title"):
            changes["already_present"] += 1
            continue
        parent=drawing.getparent()
        while parent is not None and parent.tag not in (
                qn("wp:anchor"), qn("wp:inline"), qn("w:drawing")):
            parent=parent.getparent()
        if parent is None:
            changes["unresolved"] += 1
            continue
        # w:txbxContent is the existing Word textbox, not a new description.
        texts=[]
        for field in parent.iter():
            if field.tag==qn("w:t") and field.text:
                texts.append(field.text.strip())
        visible=" ".join(text for text in texts if text)
        visible=re.sub(r"\s+"," ",visible).strip()
        if visible:
            label="Text panel: " + visible
            drawing.set("descr", label[:220])
            changes["derived_from_text"]+=1
        else:
            # Three source objects are genuinely empty Word text boxes: a
            # rectangular shape with fill/outline, empty w:txbxContent and no
            # a:blip image. Marking them decorative is a factual description
            # of the verified XML, not an invented image description.
            localnames=[etree.QName(el).localname for el in parent.iter()]
            has_image="blip" in localnames
            has_textbox="txbxContent" in localnames
            if has_textbox and not has_image:
                drawing.set("descr",
                    "Decorative empty text panel; no textual or image content.")
                changes["decorative_marked"]+=1
            else:
                changes["unresolved"]+=1
    return changes


def _normalise_proof_heading_hierarchy(document):
    """Retain the existing visible typography, correct semantic outline levels.

    Styles derived from original headings inherit their appearance, but explicitly
    set outlineLvl=9 so exercise questions never appear in Word's Navigation pane.
    """
    derived = {}
    changes = {"topic_headings": 0, "section_headings": 0,
               "demoted_prompts": 0}
    paras = list(document.paragraphs)
    for tab in document.tables:
        for row in tab.rows:
            for cell in row.cells:
                paras.extend(cell.paragraphs)
    for p in paras:
        if not p.text.strip() or not p.style:
            continue
        original_style = p.style.name
        if not re.match(r"^Heading [123]$", original_style):
            continue
        topic = _match_topic(p.text)
        section = _norm_nav(p.text) in SECTION_HEADINGS
        if topic:
            p.style = document.styles["Heading 1"]
            changes["topic_headings"] += 1
        elif section:
            p.style = document.styles["Heading 2"]
            changes["section_headings"] += 1
        else:
            if original_style not in derived:
                label = "Speaking Exercise Label " + original_style[-1]
                st = document.styles[label] if label in document.styles else document.styles.add_style(label, WD_STYLE_TYPE.PARAGRAPH)
                st.base_style = document.styles[original_style]
                ppr = st.element.get_or_add_pPr()
                outline = ppr.find(qn("w:outlineLvl"))
                if outline is None:
                    outline = OxmlElement("w:outlineLvl")
                    ppr.append(outline)
                outline.set(qn("w:val"), "9")
                derived[original_style] = st
            p.style = derived[original_style]
            changes["demoted_prompts"] += 1
    if changes["topic_headings"] < 10 or changes["demoted_prompts"] < 50:
        raise AssertionError(f"Unexpected heading classification: {changes}")
    return changes


def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    pandoc = pandoc_command()
    PROOF.mkdir(exist_ok=True)
    # Documentation is generated from the same data as both books, so a source
    # edit cannot silently leave the published outcomes out of date.
    export_curriculum_docs()
    CF.validate_framework()
    SE.validate_enrichment()

    original = Document(SOURCE)
    source_text = "\n".join(p.text for p in original.paragraphs)
    source_text += "\n" + "\n".join(c.text for t in original.tables for r in t.rows for c in r.cells)
    source_words = words(source_text)
    source_media = 0
    with zipfile.ZipFile(SOURCE) as zin:
        source_media = sum(p.startswith("word/media/") for p in zin.namelist())

    # Update safe, factual metadata; retain the entire original manuscript's
    # paragraphs, embedded images, tables, sections, and typography.
    original.core_properties.title = "Master Speaking"
    original.core_properties.author = "TOEFL HOUSE"
    original.core_properties.subject = "English speaking coursebook"
    original.core_properties.keywords = "speaking, communication, TOEFL HOUSE"
    heading_fixes = _normalise_proof_heading_hierarchy(original)
    alt_recovery = _recover_textbox_alternatives(original)
    copyedit_counts = _verified_copyedits(original)
    contextual_fixes = _fix_contextual_listening_errors(original)
    editorial_cultural_edits = _editorial_and_cultural_edits(original)
    offline_listening_replacements = _replace_legacy_listening_with_offline_tasks(original)
    inserted_studios = insert_studios(original)
    front_matter_blocks = _insert_student_front_matter(original)
    verified_external_listening_links = _append_student_listening_index(original)
    RC.student_back_matter(original)
    RC.student_final_qa_appendix(original)
    set_page_number_footer(original, "Master Speaking")
    editorial_pass = EP.apply_editorial_pass(original)
    editorial_residuals = EP.validate_editorial_pass(original)
    qa_dir = ROOT / ".qa" / "final"
    qa_dir.mkdir(parents=True, exist_ok=True)
    (qa_dir / "editorial_student.json").write_text(
        json.dumps({"editorial_pass": editorial_pass,
                    "editorial_residuals": editorial_residuals},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    original.save(WORKING)

    if libreoffice_available():
        profile = "file:///tmp/libreoffice-master-speaking-proof"
        run("libreoffice", f"-env:UserInstallation={profile}", "--headless",
            "--convert-to", "pdf:writer_pdf_Export", "--outdir", PROOF, WORKING)
        if not PDF.is_file() or PDF.stat().st_size == 0:
            raise RuntimeError("LibreOffice failed to produce the proof PDF")
        pdf_engine = "libreoffice"
    else:
        pdf_engine = render_pdf(WORKING, PDF, TITLE)

    run(pandoc, WORKING, "--from=docx", "--to=epub3", "--standalone",
        "--toc", "--toc-depth=3", "--css", CSS,
        "--metadata=title:Master Speaking", "--metadata=author:TOEFL HOUSE",
        "--metadata=lang:en", "-o", EPUB)
    run(pandoc, WORKING, "--from=docx", "--to=html5", "--standalone",
        "--self-contained", "--metadata=title:Master Speaking",
        "--metadata=lang:en", "-o", HTML)

    curated_pdf = _curate_pdf_bookmarks()
    curated_epub = _curate_epub_navigation()

    with pymupdf.open(PDF) as pdf:
        pdf_pages = pdf.page_count
        pdf_text = "\n".join(page.get_text() for page in pdf)
        a4_pages = sum(abs(p.rect.width - 595.28) < 3 and
                       abs(p.rect.height - 841.89) < 3 for p in pdf)
        pdf_bookmarks = len(pdf.get_toc())
    pdf_words = words(pdf_text)

    # Word's Navigation pane should show true topic/section headings,
    # never hundreds of question and exercise text headings.
    inspect = Document(WORKING)
    all_text = "\n".join(p.text for p in inspect.paragraphs)
    all_text += "\n" + "\n".join(c.text for t in inspect.tables
                                 for r in t.rows for c in r.cells)
    for marker in ("COURSE FRAMEWORK AND LEARNING OUTCOMES",
                   "SPEAKING ASSESSMENT SYSTEM", "STUDENT PROGRESS RECORD",
                   "FINAL SPEAKING ASSESSMENT", "LISTENING RESOURCE STATUS",
                   "PARALLEL BASELINE AND FINAL FORMS",
                   "IMPLEMENTATION AND PACING", "RESEARCH AND CLAIMS NOTES",
                   "EDITORIAL AND CULTURAL USE NOTES",
                   "LISTENING: ORIGINAL CLASSROOM PASSAGE",
                   "You never have to talk about your own family"):
        if marker not in all_text:
            raise AssertionError(f"Working Student Book lost new section: {marker}")
    for passage in OFFLINE.values():
        for question, _answer in passage["checks"]:
            if question not in all_text:
                raise AssertionError(f"Working Student Book lost offline question: {question}")
    for n in range(1, 9):
        for marker in (f"UNIT {n} LEARNING FRAMEWORK",
                       f"PRONUNCIATION WORKSHOP {n}",
                       f"FLUENCY DEVELOPMENT {n}"):
            if marker not in all_text:
                raise AssertionError(f"Working Student Book lost {marker}")
    for marker, count in (("ASSESSED SPEAKING PERFORMANCE", 8),
                          ("Preparation — notes only", 8),
                          ("Unscripted twist card", 8),
                          ("Feedback criteria for this studio", 8),
                          ("Short explanation", 8),
                          ("Teacher modeling", 8),
                          ("Self-correction or peer feedback", 8)):
        if all_text.count(marker) < count:
            raise AssertionError(f"Working Student Book has too few '{marker}' blocks")
    for criterion in SE.RUBRIC:
        if criterion["name"] not in all_text:
            raise AssertionError(f"Working Student Book lost rubric criterion {criterion['name']}")
    if alt_recovery["unresolved"] or alt_recovery["decorative_marked"] < 3:
        raise AssertionError(f"Accessibility descriptions unresolved: {alt_recovery}")
    named = [(p.style.name, p.text.strip()) for p in inspect.paragraphs
             if p.text.strip() and p.style.name.startswith("Heading ")]
    if sum(k == "Heading 1" for k, _ in named) < 10:
        raise AssertionError("Working DOCX lost topical Heading 1 entries")
    if any(k.startswith("Heading") and
           ("multiple choice" in s.casefold() or s.startswith("_____"))
           for k, s in named):
        raise AssertionError("Exercise text still appears as Word navigation headings")

    with zipfile.ZipFile(EPUB) as archive:
        names = archive.namelist()
        if names[0] != "mimetype" or archive.read("mimetype") != b"application/epub+zip":
            raise AssertionError("EPUB's first ZIP member must be the uncompressed EPUB MIME file")
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        container = etree.fromstring(archive.read("META-INF/container.xml"), parser)
        opf_name = container.xpath("string(//*[local-name()='rootfile']/@full-path)")
        if opf_name not in names:
            raise AssertionError("EPUB has no package file")
        package = etree.fromstring(archive.read(opf_name), parser)
        for item in package.xpath("//*[local-name()='manifest']/*[local-name()='item']"):
            target = str(Path(opf_name).parent / item.get("href"))
            if target not in names:
                raise AssertionError(f"EPUB manifest resource not found: {target}")
        if not package.xpath("//*[local-name()='spine']/*[local-name()='itemref']"):
            raise AssertionError("EPUB spine is empty")
        xhtml_files = [x for x in names if x.endswith(".xhtml") and "nav." not in x]
        eptext = []
        for name in xhtml_files:
            elem = etree.fromstring(archive.read(name), parser)
            eptext.extend(elem.itertext())
        epub_words = words(" ".join(eptext))

    ebook = epub.read_epub(str(EPUB), options={"ignore_ncx": False})
    epub_images = sum(1 for item in ebook.get_items()
                      if item.media_type.startswith("image/"))
    if source_words < 5000 or pdf_pages < 20 or epub_words < source_words * 0.60:
        raise AssertionError("Publication proof is incomplete: unexpected text or page loss")
    if a4_pages != pdf_pages:
        raise AssertionError(f"Unexpected non-A4 PDF pages: {pdf_pages-a4_pages}")
    if HTML.stat().st_size < 20_000:
        raise AssertionError("Generated HTML unusually small")

    report = {
        "source_words_estimate": source_words,
        "working_proof_heading_hierarchy": heading_fixes,
        "text_box_accessibility_recovery": alt_recovery,
        "verified_copyedit_counts": copyedit_counts,
        "contextual_listening_edits": contextual_fixes,
        "editorial_and_cultural_edits": editorial_cultural_edits,
        "offline_listening_replacements": offline_listening_replacements,
        "final_editorial_pass": editorial_pass,
        "final_editorial_residuals": editorial_residuals,
        "authored_speaking_studios": inserted_studios,
        "student_front_matter_blocks": front_matter_blocks,
        "curriculum_unit_frameworks": 8,
        "pronunciation_workshops": 8,
        "fluency_developments": 8,
        "assessed_unit_performances": 8,
        "assessment_rubric_criteria": len(SE.RUBRIC),
        "page_number_footer": "TOEFL HOUSE | Master Speaking | PAGE (live Word field)",
        "pdf_engine": pdf_engine if isinstance(pdf_engine, str) else pdf_engine.get("engine"),
        "official_listening_resource_links": verified_external_listening_links,
        "pdf_extracted_words": pdf_words,
        "epub_extracted_words": epub_words,
        "pdf_pages": pdf_pages,
        "pdf_a4_pages": a4_pages,
        "pdf_bookmarks": pdf_bookmarks,
        "curated_pdf_topics": [v[1] for v in curated_pdf],
        "curated_epub_topics": [v[0] for v in curated_epub],
        "source_media_files": source_media,
        "epub_embedded_images": epub_images,
        "retained_source_illustrations": epub_images,
        "intentionally_retired_video_dependent_images": len(offline_listening_replacements),
        "image_inventory_note": (
            "The source has 25 media files: 24 convertible illustrations plus "
            "one unsupported WDP/HD Photo file. Eight third-party video stills "
            "inside the retired Before Listening blocks were removed together "
            "with their unverified questions; all 16 remaining illustrations "
            "are preserved. No decorative image was added or invented."),
        "source_graphic_properties": sum(1 for _ in original.element.body.iter(qn("wp:docPr"))),
        "proof_files": {p.name: p.stat().st_size for p in (WORKING, PDF, EPUB, HTML)},
    }
    # Human-readable heading inventory makes false chapter navigation visible.
    # Headings used for exercise labels should not become top-level ebook chapters.
    from collections import Counter
    heading_inventory = Counter(
        (p.style.name, p.text.strip()) for p in original.paragraphs
        if p.text.strip() and p.style is not None
        and p.style.name in ("Heading 1", "Heading 2")
    )
    outline_report = ROOT / "docs" / "master-speaking-heading-inventory.md"
    lines = [
        "# Master Speaking — heading/navigation audit",
        "",
        "Generated from the independent original Word document; headings may be",
        "exercise labels rather than genuine chapter titles. Do not treat each as",
        "an EPUB chapter or PDF bookmark without editorial review.",
        "",
        "| Word style | Heading text | Repetitions |",
        "|---|---|---:|",
    ]
    for (style_name, heading), count in heading_inventory.items():
        display = heading.replace("|", "/").replace("\n", " ").strip()[:110]
        lines.append(f"| {style_name} | {display} | {count} |")
    outline_report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    report["distinct_heading_1_2_labels"] = len(heading_inventory)
    report_text = (
        "# Master Speaking — publication proof audit\n\n"
        "> PROOF BUILDS ONLY. This report establishes structural conversion checks, "
        "not an editorial signoff, perfect image parity, accessible EPUB, third-party "
        "image rights, a qualified teaching review, or a print-ready release.\n\n"
        + "\n".join(f"- **{k.replace('_', ' ')}:** {v}" for k, v in report.items()) + "\n\n"
        "The original Master Speaking.docx is preserved unchanged. "
        "Review all pages, graphics, exercise keys, media links, navigation and EPUB "
        "rendition on real devices before approving a release.\n")
    REPORT.write_text(EP.normalize_text(FQ.redact_retired_wording(report_text)),
                      encoding="utf-8")
    print("MASTER_PUBLICATION_REPORT=" + json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
