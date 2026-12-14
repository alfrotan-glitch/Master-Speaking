#!/usr/bin/env python3
"""Run the official W3C EPUBCheck 5.4.0 on all four publication EPUBs.

Uses the `epubcheck` wheel (which bundles the official 5.4.0 jar) and the
portable JRE from `jdk4py`; install them with:
    python -m pip install -r tools/requirements-qa.txt
No network access is needed at validation time. UTF-8 JVM flags are required
for the em-dash in two book filenames.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "docs" / "master-speaking-epubcheck-results.md"
EPUBS = [
    ROOT / "proof" / "Master Speaking (TOEFL House).epub",
    ROOT / "proof" / "Master Speaking — Teacher's Book (TOEFL House).epub",
    ROOT / "dist" / "Grammar for Special Speaking (TOEFL House).epub",
    ROOT / "dist" / "Grammar for Special Speaking — Teacher's Book (TOEFL House).epub",
]


def main():
    try:
        import epubcheck
        import jdk4py
    except ImportError as exc:
        print("SKIP: install `python -m pip install -r tools/requirements-qa.txt`", exc)
        return 2
    jar = pathlib.Path(epubcheck.__file__).parent / "epubcheck.jar"
    java = str(jdk4py.JAVA)
    env = dict(os.environ, LC_ALL="C.UTF-8", LANG="C.UTF-8")
    version = subprocess.run([java, "-jar", str(jar), "--version"],
                             capture_output=True, text=True, env=env, check=True)
    print(version.stdout.strip())
    failures = []
    sections = ["# Master Speaking — official W3C EPUBCheck results", "",
                f"**Checker:** {version.stdout.strip()} (official jar bundled in "
                "the `epubcheck` PyPI wheel).", "",
                "A clean result establishes technical EPUB conformance only; "
                "it is not an editorial, accessibility-device or rights review.",
                ""]
    for epub in EPUBS:
        if not epub.is_file():
            failures.append(f"missing EPUB: {epub}")
            continue
        result = subprocess.run(
            [java, "-Dfile.encoding=UTF-8", "-Dsun.jnu.encoding=UTF-8",
             "-jar", str(jar), str(epub)],
            capture_output=True, text=True, env=env)
        output = (result.stdout + result.stderr).strip()
        print(f"\n=== {epub.relative_to(ROOT)} ===")
        print(output)
        sections += [f"## {epub.relative_to(ROOT)}", "",
                     f"Exit code: `{result.returncode}`", "", "```text",
                     output, "```", ""]
        if result.returncode != 0:
            failures.append(f"EPUBCheck failed: {epub.name}")
    verdict = "PASS" if not failures else "FAIL"
    sections += [f"**Result:** {verdict} — {len(EPUBS) - len(failures)}/"
                 f"{len(EPUBS)} EPUB editions conform.", ""]
    REPORT.write_text("\n".join(sections), encoding="utf-8")
    print("\nEPUBCHECK_RESULT:", verdict, "report:", REPORT.relative_to(ROOT))
    for failure in failures:
        print("FAIL:", failure)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
