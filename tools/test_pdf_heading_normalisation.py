#!/usr/bin/env python3
"""Regression test for the GitHub Actions LibreOffice PDF heading failure.

CI run 49210309171 failed because `LESSON PLANS AND TEACHING PROCEDURE` was
wrapped across two lines in the LibreOffice-rendered Teacher PDF. The old check
used a literal substring test. This test preserves that failure case and proves
the normalized check accepts a wrapped heading while still rejecting a truly
missing one.
"""
from __future__ import annotations

from pdf_text_checks import contains_all_headings, contains_heading

LIBREOFFICE_STYLE_TEXT = """COURSE OVERVIEW, LEVEL AND PLACEMENT
LESSON ARCHITECTURE AND TIMING
SPEAKING ASSESSMENT SYSTEM
UNIT 1 | LESSON PLANS AND TEACHING
PROCEDURE
GRAMMAR INTEGRATION MAP"""

EXPECTED = (
    "COURSE OVERVIEW, LEVEL AND PLACEMENT",
    "LESSON ARCHITECTURE AND TIMING",
    "SPEAKING ASSESSMENT SYSTEM",
    "LESSON PLANS AND TEACHING PROCEDURE",
    "GRAMMAR INTEGRATION MAP",
)


def main() -> int:
    # Demonstrate the original defect condition.
    assert "LESSON PLANS AND TEACHING PROCEDURE" not in LIBREOFFICE_STYLE_TEXT
    # Normalized check accepts the wrapped heading and all expected sections.
    assert contains_heading(LIBREOFFICE_STYLE_TEXT,
                            "LESSON PLANS AND TEACHING PROCEDURE")
    assert contains_all_headings(LIBREOFFICE_STYLE_TEXT, EXPECTED) == []
    # It does not merely suppress failures: a genuinely absent heading fails.
    assert contains_all_headings("COURSE OVERVIEW, LEVEL AND PLACEMENT", EXPECTED) == [
        "LESSON ARCHITECTURE AND TIMING",
        "SPEAKING ASSESSMENT SYSTEM",
        "LESSON PLANS AND TEACHING PROCEDURE",
        "GRAMMAR INTEGRATION MAP",
    ]
    # Case and repeated whitespace differences are also handled.
    assert contains_heading("  Lesson   Plans and\nTeaching   Procedure  ",
                            "LESSON PLANS AND TEACHING PROCEDURE")
    print("PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
