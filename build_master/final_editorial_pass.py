#!/usr/bin/env python3
"""Deterministic, auditable final editorial pass over generated DOCX editions.

The pass operates on Word text nodes so hyperlinks, emphasis, fields and
styles are preserved. It is applied to both books *after* all authored
sections are inserted, and to generated Markdown through `normalize_text`.
It is a machine-assisted copyedit, not a senior human line edit.
"""
from __future__ import annotations

import re
from collections import Counter

from docx.oxml.ns import qn

import final_curriculum as FQ

W_T = qn("w:t")
W_P = qn("w:p")
XML_SPACE = "{http://www.w3.org/1999/xml}space"


def normalize_text(text: str) -> str:
    """Public helper for Markdown and report generators."""
    return FQ.normalize_text(text)


def _paragraph_elements(document):
    elements = list(document.element.body.xpath(".//w:p"))
    for section in document.sections:
        for part in (section.header, section.footer,
                     section.first_page_header, section.first_page_footer,
                     section.even_page_header, section.even_page_footer):
            try:
                elements.extend(part._element.xpath(".//w:p"))
            except (AttributeError, TypeError):
                continue
    # A paragraph inside a table can appear once per ancestor XPath call only;
    # keep document order stable while removing duplicates.
    seen, unique = set(), []
    for element in elements:
        key = id(element)
        if key not in seen:
            seen.add(key)
            unique.append(element)
    return unique


def _nodes(paragraph):
    return [node for node in paragraph.iter() if node.tag == W_T]


def _joined(nodes):
    return "".join(node.text or "" for node in nodes)


def _preserve_xml_space(node):
    text = node.text or ""
    if text[:1].isspace() or text[-1:].isspace():
        node.set(XML_SPACE, "preserve")
    elif XML_SPACE in node.attrib and not any(c.isspace() for c in (text[:1], text[-1:])):
        # Keep an existing preserve flag; Word may rely on it for mixed runs.
        pass


def _set_span(nodes, start, end, replacement):
    """Replace [start:end] in the concatenated text-node stream."""
    bounds, offset = [], 0
    for node in nodes:
        length = len(node.text or "")
        bounds.append((offset, offset + length))
        offset += length
    if not bounds or end > offset:
        return False
    first = next((i for i, (a, b) in enumerate(bounds) if a <= start < b), None)
    last = next((i for i, (a, b) in enumerate(bounds) if a < end <= b), None)
    if first is None or last is None:
        return False
    if first == last:
        a, _ = bounds[first]
        text = nodes[first].text or ""
        nodes[first].text = text[:start - a] + replacement + text[end - a:]
        _preserve_xml_space(nodes[first])
        return True
    a, _ = bounds[first]
    nodes[first].text = (nodes[first].text or "")[:start - a] + replacement
    _preserve_xml_space(nodes[first])
    for i in range(first + 1, last):
        nodes[i].text = ""
    a, _ = bounds[last]
    nodes[last].text = (nodes[last].text or "")[end - a:]
    _preserve_xml_space(nodes[last])
    return True


def _match_case(original, replacement):
    if original.isupper():
        return replacement.upper()
    if original[:1].isupper():
        return replacement[:1].upper() + replacement[1:]
    return replacement


def _replace_exact(paragraph, old, new):
    nodes = _nodes(paragraph)
    joined = _joined(nodes)
    matches = list(re.finditer(re.escape(old), joined))
    if not matches:
        return 0
    # Reverse order keeps earlier offsets valid while the joined text shortens
    # or lengthens after each replacement.
    count = 0
    for match in reversed(matches):
        if _set_span(nodes, match.start(), match.end(), new):
            count += 1
    return count


def _replace_regex(paragraph, pattern, replacement):
    nodes = _nodes(paragraph)
    joined = _joined(nodes)
    matches = list(re.finditer(pattern, joined, flags=re.IGNORECASE))
    if not matches:
        return 0
    count = 0
    for match in reversed(matches):
        value = _match_case(match.group(0), replacement)
        if _set_span(nodes, match.start(), match.end(), value):
            count += 1
    return count


def _normalise_whitespace(paragraph):
    changes = 0
    for node in _nodes(paragraph):
        text = node.text or ""
        fixed = re.sub(r"[ \t]{2,}", " ", text)
        if fixed != text:
            node.text = fixed
            _preserve_xml_space(node)
            changes += 1
    return changes


def apply_editorial_pass(document):
    """Apply all exact, style and whitespace corrections; return an audit dict."""
    exact_counts = Counter()
    style_counts = Counter()
    whitespace = 0
    paragraphs = _paragraph_elements(document)
    for paragraph in paragraphs:
        for old, new in FQ.EDITORIAL_EXACT_EDITS.items():
            exact_counts[old] += _replace_exact(paragraph, old, new)
        for pattern, replacement in FQ.STYLE_REPLACEMENTS:
            style_counts[replacement] += _replace_regex(paragraph, pattern, replacement)
        whitespace += _normalise_whitespace(paragraph)
    return {
        "paragraphs_scanned": len(paragraphs),
        "exact_replacements": sum(exact_counts.values()),
        "exact_counts": {k: v for k, v in exact_counts.items() if v},
        "style_replacements": sum(style_counts.values()),
        "style_counts": dict(sorted((k, v) for k, v in style_counts.items() if v)),
        "whitespace_nodes_normalized": whitespace,
        "style": FQ.EDITORIAL_STYLE,
        "human_edit_claim": False,
    }


def document_text(document):
    """Return all visible Word text, including tables, headers and footers."""
    chunks = []
    for paragraph in _paragraph_elements(document):
        chunks.append(_joined(_nodes(paragraph)))
    return "\n".join(chunks)


def residual_editorial_markers(document):
    text = document_text(document)
    lowered = text.casefold()
    residuals = [phrase for phrase in FQ.VALIDATION_BANNED_PHRASES
                 if phrase.casefold() in lowered]
    residuals += [pattern for pattern in FQ.STYLE_RESIDUAL_PATTERNS
                  if re.search(pattern, text, flags=re.IGNORECASE)]
    return residuals


def validate_editorial_pass(document):
    residuals = residual_editorial_markers(document)
    if residuals:
        raise AssertionError("Editorial residuals remain: " + "; ".join(residuals))
    return {"residual_markers": 0, "checked_markers": len(FQ.VALIDATION_BANNED_STRINGS)}
