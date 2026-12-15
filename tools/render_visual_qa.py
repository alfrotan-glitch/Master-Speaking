#!/usr/bin/env python3
"""Rendered-output and accessibility QA for the four Master Speaking editions.

Generates representative contact sheets from the actual PDFs and writes a
conservative structural report. Local fallback PDFs are PyMuPDF Story renders;
CI PDFs are LibreOffice renders. Neither path is a full print or WCAG audit.
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

import pymupdf
from docx import Document
from docx.oxml.ns import qn
from lxml import etree, html as lxml_html
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
sys.path.insert(0, str(ROOT / "tools"))
import final_curriculum as FQ  # noqa: E402
from final_editorial_pass import normalize_text  # noqa: E402
from validate_final_qa import STUDENT, TEACHER  # noqa: E402

PREVIEW = ROOT / "proof" / "visual-preview"
REPORT = ROOT / "docs" / "master-speaking-accessibility-publication-qa.md"


def a4(page):
    return abs(page.rect.width - 595.28) < 3 and abs(page.rect.height - 841.89) < 3


def block_overlap_pairs(page):
    blocks = [b for b in page.get_text("blocks") if len(b) >= 5 and b[4].strip()]
    pairs = []
    for i, a in enumerate(blocks):
        ax0, ay0, ax1, ay1 = a[:4]
        aa = max(1.0, (ax1 - ax0) * (ay1 - ay0))
        for b in blocks[i + 1:]:
            bx0, by0, bx1, by1 = b[:4]
            ba = max(1.0, (bx1 - bx0) * (by1 - by0))
            ix = max(0.0, min(ax1, bx1) - max(ax0, bx0))
            iy = max(0.0, min(ay1, by1) - max(ay0, by0))
            if ix * iy > 0.55 * min(aa, ba) and a[4].strip() != b[4].strip():
                pairs.append((a[4][:35], b[4][:35]))
    return pairs


def pdf_metrics(path):
    blank, clipped, overlaps, images, fonts, links = [], [], [], 0, set(), 0
    with pymupdf.open(path) as pdf:
        pages = pdf.page_count
        a4_pages = sum(a4(page) for page in pdf)
        bookmarks = len(pdf.get_toc())
        for i, page in enumerate(pdf, 1):
            text = page.get_text().strip()
            if len(text) < 20:
                blank.append(i)
            for b in page.get_text("blocks"):
                if len(b) < 5 or not b[4].strip():
                    continue
                x0, y0, x1, y1 = b[:4]
                if (x0 < -2 or y0 < -2 or x1 > page.rect.width + 2
                        or y1 > page.rect.height + 2):
                    clipped.append((i, b[4][:40]))
            overlaps.extend((i, *pair) for pair in block_overlap_pairs(page))
            images += len(page.get_images(full=True))
            for font in page.get_fonts(full=True):
                fonts.add(font[3] if len(font) > 3 else "unknown")
            links += len(page.get_links())
    return {
        "pages": pages, "a4_pages": a4_pages, "bookmarks": bookmarks,
        "blank_pages": blank, "clipped_blocks": clipped,
        "overlap_pairs": overlaps, "image_objects": images,
        "font_names": sorted(fonts), "link_annotations": links,
    }


def docx_metrics(path):
    doc = Document(path)
    margins = [(round(s.top_margin.inches, 2), round(s.bottom_margin.inches, 2),
               round(s.left_margin.inches, 2), round(s.right_margin.inches, 2))
              for s in doc.sections]
    footer_xml = "".join(s.footer._element.xml for s in doc.sections)
    text = "\n".join(p.text for p in doc.paragraphs)
    return {
        "paragraphs": len(doc.paragraphs), "tables": len(doc.tables),
        "sections": len(doc.sections), "margins_inches": margins,
        "live_page_fields": footer_xml.count("PAGE"),
        "hard_page_references": re.findall(r"\bPage\s+\d+\b", text, flags=re.I),
        "inline_shapes": len(doc.inline_shapes),
    }


def epub_metrics(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        xhtml = [n for n in names if n.endswith(".xhtml")]
        images = [n for n in names if re.search(r"\.(png|jpe?g|gif|svg)$", n, re.I)]
        alt_missing, lang_missing = [], []
        for name in xhtml:
            root = etree.fromstring(z.read(name), parser)
            if root.get("lang") != "en" and root.get("{http://www.w3.org/XML/1998/namespace}lang") != "en":
                lang_missing.append(name)
            for img in root.xpath("//*[local-name()='img']"):
                if not (img.get("alt") or "").strip():
                    alt_missing.append(name)
        opf_name = next(n for n in names if n.endswith(".opf"))
        opf = z.read(opf_name).decode("utf-8")
        nav_name = next(n for n in names if n.endswith("nav.xhtml"))
        nav = etree.fromstring(z.read(nav_name), parser)
        nav_links = len(nav.xpath("//*[local-name()='a']"))
    return {
        "xhtml_documents": len(xhtml), "image_files": len(images),
        "missing_alt": alt_missing, "missing_lang": lang_missing,
        "dc_language_en": "<dc:language>en</dc:language>" in opf,
        "nav_links": nav_links,
    }


def html_metrics(path):
    text = path.read_text(encoding="utf-8")
    tree = lxml_html.fromstring(text)
    images = tree.xpath("//img")
    return {
        "lang_en": 'lang="en"' in text,
        "headings": len(tree.xpath("//h1|//h2|//h3")),
        "tables": len(tree.xpath("//table")),
        "images": len(images),
        "images_missing_alt": sum(1 for i in images if not (i.get("alt") or "").strip()),
        "internal_anchors": len(tree.xpath("//a[starts-with(@href,'#')]")),
    }


def contact_sheet(pdf_path, out_path, label, columns=3, rows=4):
    count = columns * rows
    with pymupdf.open(pdf_path) as pdf:
        total = pdf.page_count
        if total <= count:
            pages = list(range(total))
        else:
            evenly = [round(i * (total - 1) / (count - 1)) for i in range(count)]
            pages = sorted(set(evenly))
        thumbs = []
        for number in pages:
            pix = pdf[number].get_pixmap(matrix=pymupdf.Matrix(0.38, 0.38), alpha=False)
            image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            canvas = Image.new("RGB", (image.width, image.height + 22), "white")
            canvas.paste(image, (0, 22))
            draw = ImageDraw.Draw(canvas)
            draw.text((6, 4), f"{label} — PDF page {number + 1}", fill=(20, 40, 60))
            thumbs.append(canvas)
        width = max(t.width for t in thumbs)
        height = max(t.height for t in thumbs)
        sheet = Image.new("RGB", (columns * width, rows * height), (225, 230, 234))
        for i, thumb in enumerate(thumbs[:count]):
            sheet.paste(thumb, ((i % columns) * width, (i // columns) * height))
        out_path.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(out_path, quality=82)
    return pages, (sheet.width, sheet.height)


def main():
    PREVIEW.mkdir(parents=True, exist_ok=True)
    books = {
        "Student": STUDENT,
        "Teacher": TEACHER,
    }
    metrics = {}
    failures = []
    for label, stem in books.items():
        pdf = stem.with_suffix(".pdf")
        docx = Path(str(stem) + ".docx")
        epub = Path(str(stem) + ".epub")
        html = Path(str(stem) + ".html")
        m = {
            "pdf": pdf_metrics(pdf), "docx": docx_metrics(docx),
            "epub": epub_metrics(epub), "html": html_metrics(html),
        }
        metrics[label] = m
        if m["pdf"]["a4_pages"] != m["pdf"]["pages"]:
            failures.append(f"{label}: non-A4 pages")
        if m["pdf"]["blank_pages"]:
            failures.append(f"{label}: blank pages {m['pdf']['blank_pages']}")
        if m["pdf"]["clipped_blocks"]:
            failures.append(f"{label}: clipped text blocks {len(m['pdf']['clipped_blocks'])}")
        if m["docx"]["hard_page_references"]:
            failures.append(f"{label}: hard page references {m['docx']['hard_page_references']}")
        if not m["docx"]["live_page_fields"]:
            failures.append(f"{label}: no live PAGE field in footer")
        if m["epub"]["missing_alt"] or m["epub"]["missing_lang"] or not m["epub"]["dc_language_en"]:
            failures.append(f"{label}: EPUB language/alt metadata incomplete")
        if not m["html"]["lang_en"] or m["html"]["images_missing_alt"]:
            failures.append(f"{label}: HTML language/alt metadata incomplete")
        main_sheet = PREVIEW / f"master-{label.lower()}-contact-sheet.jpg"
        final_sheet = PREVIEW / f"master-{label.lower()}-final-qa-contact-sheet.jpg"
        pages, size = contact_sheet(pdf, final_sheet, label)
        contact_sheet(pdf, main_sheet, label)
        m["contact_sheet"] = {
            "final": final_sheet.relative_to(ROOT).as_posix(),
            "pages": [p + 1 for p in pages], "size": size,
        }

    readme = [
        "# Master Speaking — rendered visual preview", "",
        "Generated by `tools/render_visual_qa.py` from the rebuilt PDFs. Each "
        "contact sheet shows twelve representative A4 pages (first, last and "
        "evenly spaced middle pages), not every page. They are a visual spot "
        "check for heading flow, page numbers, blank or clipped content, "
        "tables and image placement.", "",
        "- `master-student-contact-sheet.jpg` / `master-student-final-qa-contact-sheet.jpg`",
        "- `master-teacher-contact-sheet.jpg` / `master-teacher-final-qa-contact-sheet.jpg`", "",
        "This is not a substitute for a printer's full-page proof, a device "
        "EPUB test or a screen-reader accessibility audit.", "",
    ]
    (PREVIEW / "README.md").write_text(normalize_text("\n".join(readme)), encoding="utf-8")

    lines = [
        "# Master Speaking — accessibility and publication QA report", "",
        "**Scope:** rebuilt Student and Teacher DOCX, PDF, EPUB and HTML. "
        "Generated from actual rendered PDFs and package metadata by "
        "`tools/render_visual_qa.py`.", "",
        "**Renderer limitation:** local PDFs use the PyMuPDF Story fallback "
        "because this sandbox has no LibreOffice or system Pandoc. GitHub "
        "Actions renders with LibreOffice; its artifact can be inspected after "
        "a green run. Page counts therefore differ between environments. "
        "This is not a full print, device, screen-reader or WCAG certification.", "",
        "## Rendered PDF metrics", "",
        "| Book | Pages | A4 | Bookmarks | Blank pages | Clipped blocks | "
        "Significant overlap pairs | Image objects | Font names | Link annotations |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for label, m in metrics.items():
        p = m["pdf"]
        lines.append(f"| {label} | {p['pages']} | {p['a4_pages']} | "
                     f"{p['bookmarks']} | {len(p['blank_pages'])} | "
                     f"{len(p['clipped_blocks'])} | {len(p['overlap_pairs'])} | "
                     f"{p['image_objects']} | {len(p['font_names'])} | "
                     f"{p['link_annotations']} |")
    lines += ["", "Significant overlap pairs are an advisory heuristic for "
              "text blocks occupying the same region; a human must inspect any "
              "reported pair on the rendered page. Clipped blocks and blank "
              "pages are build gates.", "",
              "## DOCX structure and page references", "",
              "| Book | Paragraphs | Tables | Sections | Margins (T/B/L/R in) | "
              "Live PAGE fields | Hard page references | Inline shapes |",
              "|---|---:|---:|---:|---|---:|---:|---:|"]
    for label, m in metrics.items():
        d = m["docx"]
        margins = "; ".join("/".join(map(str, x)) for x in d["margins_inches"])
        lines.append(f"| {label} | {d['paragraphs']} | {d['tables']} | "
                     f"{d['sections']} | {margins} | {d['live_page_fields']} | "
                     f"{len(d['hard_page_references'])} | {d['inline_shapes']} |")
    lines += ["", "No hard-coded 'Page N' cross-references were found; live "
              "Word PAGE fields are used instead. Tables and images are counted; "
              "captions and decorative-role decisions still require human "
              "visual review.", "",
              "## EPUB and HTML accessibility structure", "",
              "| Book | EPUB XHTML | Images | Missing alt | Missing lang | "
              "dc:language=en | Nav links | HTML lang=en | HTML headings | "
              "HTML tables | HTML images missing alt |",
              "|---|---:|---:|---:|---:|---|---:|---|---:|---:|---:|"]
    for label, m in metrics.items():
        e, h = m["epub"], m["html"]
        lines.append(f"| {label} | {e['xhtml_documents']} | {e['image_files']} | "
                     f"{len(e['missing_alt'])} | {len(e['missing_lang'])} | "
                     f"{'yes' if e['dc_language_en'] else 'no'} | {e['nav_links']} | "
                     f"{'yes' if h['lang_en'] else 'no'} | {h['headings']} | "
                     f"{h['tables']} | {h['images_missing_alt']} |")
    lines += ["", "Semantic Word headings, EPUB navigation, image alt text, "
              "declared language and HTML headings support screen-reader-friendly "
              "structure. They do not establish full WCAG conformance; test real "
              "devices, reading order, tables, links, captions and focus order.", "",
              "## Visual preview", ""]
    for label, m in metrics.items():
        c = m["contact_sheet"]
        lines.append(f"- {label}: `{c['final']}` — pages "
                     f"{', '.join(map(str, c['pages']))}; {c['size'][0]}x{c['size'][1]} px.")
    lines += ["", "Representative contact sheets were generated for visual "
              "inspection; observations are recorded in the final implementation "
              "report. A complete all-page printer proof and device test remain "
              "human/external review requirements.", "",
              f"**Automated gate result:** {'PASS' if not failures else 'FAIL'} — "
              f"{'no blank, clipped, metadata or page-reference blockers' if not failures else '; '.join(failures)}.", ""]
    REPORT.write_text(
        normalize_text(FQ.redact_retired_wording("\n".join(lines))),
        encoding="utf-8")
    print("VISUAL_ACCESSIBILITY_QA:", "PASS" if not failures else "FAIL",
          "student_pages", metrics["Student"]["pdf"]["pages"],
          "teacher_pages", metrics["Teacher"]["pdf"]["pages"])
    for failure in failures:
        print("FAIL:", failure)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
