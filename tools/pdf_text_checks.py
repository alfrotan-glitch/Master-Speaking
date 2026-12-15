#!/usr/bin/env python3
"""Renderer-independent helpers for checking headings in extracted PDF text.

LibreOffice and PyMuPDF Story wrap long headings differently. A literal
substring test against extracted PDF text is therefore not a reliable test of
whether a section exists. These helpers compare normalized text so CI checks
the actual presence of a heading rather than a particular line break.
"""
from __future__ import annotations

import re

__all__ = ["normalise_pdf_text", "contains_heading", "contains_all_headings"]


def normalise_pdf_text(text: str) -> str:
    """Collapse layout whitespace and remove soft/line-end hyphenation."""
    text = text.replace("\u00ad", "").replace("\u2011", "-")
    # A heading split at a hard hyphen should read as the original word.
    text = re.sub(r"([A-Za-z])[-‐‑‒–—]\s*\n\s*([A-Za-z])", r"\1\2", text)
    text = re.sub(r"\s+", " ", text)
    return text.casefold()


def contains_heading(pdf_text: str, heading: str) -> bool:
    """Return True when `heading` appears in PDF text regardless of line wraps."""
    return normalise_pdf_text(heading) in normalise_pdf_text(pdf_text)


def contains_all_headings(pdf_text: str, headings) -> list[str]:
    """Return the headings that are genuinely absent after normalization."""
    return [h for h in headings if not contains_heading(pdf_text, h)]
