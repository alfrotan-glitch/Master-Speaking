#!/usr/bin/env python3
"""Run the complete local Master Speaking QA suite and record exact results.

Builders are included so the report reflects artifacts generated in this
workspace, not a previous proof. GitHub Actions independently repeats the full
workflow with LibreOffice on the pushed commit.
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_master"))
import final_curriculum as FQ  # noqa: E402
from final_editorial_pass import normalize_text  # noqa: E402

REPORT = ROOT / "docs" / "master-speaking-automated-test-results.md"
PY = sys.executable

COMMANDS = [
    ("Final curriculum data", [PY, "build_master/final_curriculum.py"]),
    ("Framework validator", [PY, "build_master/curriculum_framework.py"]),
    ("Speaking enrichment validator", [PY, "build_master/speaking_enrichment.py"]),
    ("Render data validator", [PY, "build_master/render_curriculum.py"]),
    ("Student Book rebuild (DOCX/PDF/EPUB/HTML)", [PY, "tools/build_master_publication.py"]),
    ("Teacher Book rebuild (DOCX/PDF/EPUB/HTML)", [PY, "tools/build_master_teacher_publication.py"]),
    ("Corrected 32 x 70-minute delivery model validator", [PY, "tools/validate_delivery_model.py"]),
    ("Delivery-model validator regression tests", [PY, "tools/test_validate_delivery_model.py"]),
    ("Rendered visual and accessibility QA", [PY, "tools/render_visual_qa.py"]),
    ("Editorial QA report generation", [PY, "tools/generate_editorial_report.py"]),
    ("LibreOffice PDF heading regression test", [PY, "tools/test_pdf_heading_normalisation.py"]),
    ("Master improvement validator", [PY, "tools/validate_master_improvements.py"]),
    ("Twenty-lens structural audit", [PY, "tools/quality_audit_20.py"]),
    ("Final cross-format QA validator", [PY, "tools/validate_final_qa.py"]),
    ("Official EPUBCheck 5.4.0 (four editions)", [PY, "tools/run_epubcheck.py"]),
    ("Grammar for Special Speaking QA", [PY, "build_spec/qa.py"]),
    ("Cross-format publication validator", [PY, "tools/validate_publication.py"]),
    ("Python byte-compilation", [PY, "-m", "compileall", "-q", "build_master", "tools", "build_spec"]),
    ("Workflow YAML parse", [PY, "-c",
                             "import yaml,pathlib; "
                             "yaml.safe_load(pathlib.Path('.github/workflows/master-speaking.yml').read_text()); "
                             "print('YAML PARSE: PASS')"]),
    ("Whitespace patch check", ["git", "diff", "--check"]),
]


def main():
    env = dict(os.environ, LC_ALL="C.UTF-8", LANG="C.UTF-8")
    results = []
    failures = 0
    for label, command in COMMANDS:
        start = time.monotonic()
        try:
            proc = subprocess.run(command, cwd=ROOT, env=env, text=True,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  timeout=1200)
            code, output = proc.returncode, proc.stdout
        except subprocess.TimeoutExpired as exc:
            code, output = 124, (exc.stdout or "") + "\nTIMEOUT"
        duration = time.monotonic() - start
        if code:
            failures += 1
        tail = [line.strip() for line in output.splitlines() if line.strip()][-6:]
        results.append((label, " ".join(command), code, duration, tail))
        print(f"[{'PASS' if code == 0 else 'FAIL'}] {label} ({duration:.1f}s)")
        for line in tail[-2:]:
            print("   ", line[:180])

    lines = [
        "# Master Speaking — complete automated test results", "",
        f"**Local suite result:** {'PASS' if not failures else 'FAIL'} — "
        f"{len(results) - failures}/{len(results)} commands exited 0.", "",
        "This report records a local suite run with the PyMuPDF Story fallback "
        "PDF renderer. GitHub Actions independently runs the full workflow "
        "with LibreOffice on the final pushed commit; see the final "
        "implementation report and PR checks for that result. A green suite is "
        "not a human editorial, cultural, assessment-validity, rights, "
        "accessibility-device or print-proof signoff.", "",
        "| # | Command / check | Exit | Seconds | Last output lines |",
        "|---:|---|---:|---:|---|",
    ]
    for i, (label, command, code, duration, tail) in enumerate(results, 1):
        summary = "<br>".join(line.replace("|", "/")[:180] for line in tail) or "(no output)"
        lines.append(f"| {i} | **{label}**<br>`{command.replace('|', '/')}` | "
                     f"{code} | {duration:.1f} | {summary} |")
    lines += ["", "## Generated evidence files", "",
              "- `docs/master-speaking-delivery-model-validation.md`",
              "- `docs/master-speaking-delivery-model-regression-tests.md`",
              "- `docs/master-speaking-final-qa-results.md`",
              "- `docs/master-speaking-automated-validation.md`",
              "- `docs/master-speaking-editorial-qa.md`",
              "- `docs/master-speaking-accessibility-publication-qa.md`",
              "- `docs/master-speaking-epubcheck-results.md`",
              "- `docs/master-speaking-publication-audit.md`",
              "- `docs/master-teacher-publication-audit.md`",
              "- `docs/quality-audit-20-dimensions.md`",
              "- `proof/visual-preview/master-student-final-qa-contact-sheet.jpg`",
              "- `proof/visual-preview/master-teacher-final-qa-contact-sheet.jpg`", "",
              "## Environment note", "",
              "The local sandbox has no system LibreOffice, Soffice or Pandoc. "
              "The builders use `tools/publish_fallback.py` and the pinned "
              "`pypandoc-binary==1.15` wheel (Pandoc 3.6.1). EPUBCheck uses "
              "the official 5.4.0 jar from the `epubcheck` PyPI wheel with the "
              "portable `jdk4py` runtime. Local PDF pagination is therefore not "
              "identical to CI's LibreOffice pagination.", "",
              "The local suite validates the committed Grammar for Special "
              "Speaking editions. GitHub Actions additionally regenerates those "
              "editions with `tools/build_publication.py --all` before running "
              "the same Grammar QA and EPUBCheck steps. Regenerating them "
              "locally produces byte-level differences unrelated to this "
              "Master Speaking change, so those unrelated artifacts are not "
              "committed here.", ""]
    REPORT.write_text(
        normalize_text(FQ.redact_retired_wording("\n".join(lines))),
        encoding="utf-8")
    print(f"AUTOMATED_TEST_SUITE: {len(results) - failures} passed, "
          f"{failures} failed, {len(results)} commands; report {REPORT.relative_to(ROOT)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
