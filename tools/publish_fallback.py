#!/usr/bin/env python3
"""Portable publication helpers for environments without LibreOffice/Pandoc.

The repository's preferred build uses LibreOffice Writer for PDF and a system
Pandoc for EPUB/HTML (as in CI). This module supplies two documented fallbacks:

* ``pandoc_command()`` prefers the tested binary from the pinned
  ``pypandoc-binary==1.15`` wheel, so EPUB/HTML remain real Pandoc conversions
  with all illustrations preserved; a system Pandoc is an explicit override;
* ``render_pdf()`` converts DOCX to semantic HTML with Mammoth and lays it out
  to a searchable A4 PDF with PyMuPDF Story, bookmarks and page numbers.

The fallback is only used when ``libreoffice`` is absent. Its pagination differs
from LibreOffice's, so generated PDFs are inspected separately and the build
report records which engine produced them. It never edits a source file.
"""
from __future__ import annotations

import html as html_lib
import os
import re
import shutil
import sys
from pathlib import Path

import mammoth
import pymupdf
from lxml import html as lxml_html

STYLE_MAP = "\n".join([
    "p[style-name='Course Section'] => h1:fresh",
    "p[style-name='Course Subsection'] => h2:fresh",
    "p[style-name='Studio Section'] => h2:fresh",
    "p[style-name='Studio Subsection'] => h3:fresh",
    "p[style-name='Studio Body'] => p:fresh",
    "p[style-name='Course Body'] => p:fresh",
    "p[style-name='Course Accent'] => p:fresh",
    "p[style-name='Course Note'] => p:fresh",
    "p[style-name='Studio Dialogue'] => p:fresh",
    "p[style-name='Studio Accent'] => p:fresh",
])

PDF_CSS = """
body { font-family: sans-serif; font-size: 9.5pt; line-height: 1.3; color: #1a1a1a; }
h1 { font-size: 16pt; color: #1b344c; page-break-after: avoid; margin: 0 0 8pt 0; }
h2 { font-size: 12pt; color: #0d696e; page-break-after: avoid; margin: 10pt 0 5pt 0; }
h3 { font-size: 10.5pt; color: #1b344c; margin: 8pt 0 4pt 0; }
p { margin: 0 0 5pt 0; }
ul, ol { margin: 0 0 6pt 14pt; }
li { margin: 0 0 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0; }
td, th { border: 0.5pt solid #c8cdd4; padding: 3pt; vertical-align: top; }
img { max-width: 100%; height: auto; }
a { color: #0e6b6b; }
blockquote { margin: 4pt 0 4pt 12pt; color: #556677; }
"""


def set_page_number_footer(doc, label: str) -> None:
    """Give every Word section a clean branded footer with a live PAGE field.

    The independent Master manuscript carries a legacy footer text box that
    LibreOffice renders as an unrelated 1899 date. This replaces that footer
    only in the working proof, preserving the TOEFL HOUSE name in plain text
    and making the DOCX/LibreOffice PDF usable for page references. PyMuPDF
    Story renders its own equivalent footer and ignores Word footers.
    """
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt, RGBColor

    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        for child in list(footer._element):
            if child.tag in (qn("w:p"), qn("w:tbl")):
                footer._element.remove(child)
        paragraph = footer.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(2)
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(f"TOEFL HOUSE  |  {label}  |  ")
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(85, 102, 119)
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), "PAGE")
        field_run = OxmlElement("w:r")
        properties = OxmlElement("w:rPr")
        size = OxmlElement("w:sz")
        size.set(qn("w:val"), "16")
        properties.append(size)
        colour = OxmlElement("w:color")
        colour.set(qn("w:val"), "556677")
        properties.append(colour)
        field_run.append(properties)
        text = OxmlElement("w:t")
        text.text = "1"
        field_run.append(text)
        field.append(field_run)
        paragraph._p.append(field)


def pandoc_command() -> str:
    """Return the pinned, tested Pandoc binary unless explicitly overridden.

    `pypandoc-binary==1.15` supplies Pandoc 3.6.1, the tested version that
    preserves all 24 illustrations in this manuscript's EPUB. A newer system
    Pandoc (3.9 in the local environment) silently drops two. Set
    MASTER_SPEAKING_USE_SYSTEM_PANDOC=1 only when the system version has been
    checked for image fidelity.
    """
    if os.environ.get("MASTER_SPEAKING_USE_SYSTEM_PANDOC") != "1":
        try:
            import pypandoc
            pinned = Path(pypandoc.get_pandoc_path())
            if pinned.is_file() and os.access(pinned, os.X_OK):
                return str(pinned)
        except Exception:
            pass
    found = shutil.which("pandoc")
    if found:
        return found
    raise RuntimeError(
        "Pandoc is not installed and pypandoc_binary is unavailable. "
        "Install pandoc or `pip install pypandoc-binary==1.15`."
    )


def libreoffice_available() -> bool:
    return shutil.which("libreoffice") is not None or shutil.which("soffice") is not None


def docx_to_html(docx_path: Path) -> tuple[str, list[str]]:
    """Return semantic HTML and mammoth conversion warnings."""
    with open(docx_path, "rb") as handle:
        result = mammoth.convert_to_html(handle, style_map=STYLE_MAP)
    return result.value, [m.message for m in result.messages]


def _normalise(text: str) -> str:
    return " ".join(text.split()).casefold()


def _heading_entries(tree) -> list[tuple[int, str]]:
    entries = []
    for node in tree.xpath("//h1 | //h2 | //h3"):
        text = " ".join(" ".join(node.itertext()).split())
        if text:
            entries.append((int(node.tag[1]), text))
    return entries


def _page_break_before_headings(tree):
    headings = tree.xpath("//h1")
    for node in headings[1:]:
        div = lxml_html.Element("div")
        div.set("style", "page-break-before:always")
        node.addprevious(div)


def _build_toc(pdf, entries):
    """Locate each heading in sequential page order (PyMuPDF 2.2-safe).

    Story.element_positions() segfaults in some PyMuPDF builds, so positions
    are derived from extracted page text instead. No invented destinations.
    """
    pages_text = [_normalise(page.get_text()) for page in pdf]
    toc = []
    cursor = 0
    for level, title in entries:
        needle = _normalise(title)
        found = None
        for page_no in range(cursor, len(pages_text)):
            if needle and needle in pages_text[page_no]:
                found = page_no + 1
                cursor = page_no
                break
        if found is not None:
            toc.append([min(level, 3), title, found])
    return toc


def render_pdf(docx_path: Path, pdf_path: Path, title: str,
               footer: str = "TOEFL HOUSE  •  MASTER SPEAKING") -> dict:
    """Render a searchable A4 PDF with bookmarks and page numbers."""
    raw_html, warnings = docx_to_html(docx_path)
    tree = lxml_html.fromstring(raw_html)
    entries = _heading_entries(tree)
    _page_break_before_headings(tree)
    document_html = (
        '<html><head><meta charset="utf-8"/><title>'
        + html_lib.escape(title)
        + "</title><style>" + PDF_CSS + "</style></head><body>"
        + lxml_html.tostring(tree, encoding="unicode") + "</body></html>"
    )
    story = pymupdf.Story(html=document_html)
    writer = pymupdf.DocumentWriter(str(pdf_path))
    page_rect = pymupdf.paper_rect("a4")
    content_rect = page_rect + (48, 45, -48, -45)
    more, page_count = 1, 0
    while more:
        device = writer.begin_page(page_rect)
        more, filled = story.place(content_rect)
        story.draw(device)
        writer.end_page()
        page_count += 1
        if not filled or page_count > 2000:
            break
    writer.close()

    with pymupdf.open(pdf_path) as pdf:
        for number, page in enumerate(pdf, 1):
            label = f"{footer}  |  {number}"
            page.insert_text((page_rect.width / 2 - 90, page_rect.height - 24),
                             label, fontname="helv", fontsize=7.5,
                             color=(0.33, 0.4, 0.47))
        toc = _build_toc(pdf, entries)
        pdf.set_toc(toc)
        pdf.set_metadata({"title": title, "author": "TOEFL HOUSE",
                          "subject": "English speaking coursebook"})
        temp = pdf_path.with_name(pdf_path.stem + ".final.pdf")
        pdf.save(temp, garbage=4, deflate=True)
    temp.replace(pdf_path)
    with pymupdf.open(pdf_path) as check:
        return {
            "engine": "pymupdf-story (LibreOffice unavailable)",
            "pages": check.page_count,
            "a4_pages": sum(abs(p.rect.width - 595.28) < 3 and
                            abs(p.rect.height - 841.89) < 3 for p in check),
            "bookmarks": len(check.get_toc()),
            "images": sum(len(p.get_images()) for p in check),
            "text_chars": sum(len(p.get_text()) for p in check),
            "mammoth_warnings": len(set(warnings)),
        }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: publish_fallback.py SOURCE.docx OUTPUT.pdf")
    import json
    print(json.dumps(render_pdf(Path(sys.argv[1]), Path(sys.argv[2]),
                                "Master Speaking proof"), indent=2))
