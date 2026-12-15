# Master Speaking — complete automated test results

**Local suite result:** PASS — 20/20 commands exited 0.

This report records a local suite run with the PyMuPDF Story fallback PDF renderer. GitHub Actions independently runs the full workflow with LibreOffice on the final pushed commit; see the final implementation report and PR checks for that result. A green suite is not a human editorial, cultural, assessment-validity, rights, accessibility-device or print-proof signoff.

| # | Command / check | Exit | Seconds | Last output lines |
|---:|---|---:|---:|---|
| 1 | **Final curriculum data**<br>`/home/user/Master-Speaking/.venv/bin/python build_master/final_curriculum.py` | 0 | 0.0 | FINAL CURRICULUM OK: 8 offline listening routes, 13 claims, 5 sources, 16 grammar links, 4 talking-time audited session types, 32 x 70-minute sessions = 37 hours and 20 minutes |
| 2 | **Framework validator**<br>`/home/user/Master-Speaking/.venv/bin/python build_master/curriculum_framework.py` | 0 | 0.0 | CURRICULUM FRAMEWORK OK: 8 units, 3 consolidated core-session blueprints + 1 Studio blueprint, 8 x 70-minute stages, 12 speaking functions, 9 course outcomes |
| 3 | **Speaking enrichment validator**<br>`/home/user/Master-Speaking/.venv/bin/python build_master/speaking_enrichment.py` | 0 | 0.0 | SPEAKING ENRICHMENT OK: 8 workshops x 7 parts, 8 fluency steps, 8 studio upgrades, 6 rubric criteria |
| 4 | **Render data validator**<br>`/home/user/Master-Speaking/.venv/bin/python build_master/render_curriculum.py` | 0 | 0.1 | RENDER DATA OK: 32 x 70-minute session plans, 37 hours and 20 minutes, 8 timed stages and >=42 min talk per session |
| 5 | **Student Book rebuild (DOCX/PDF/EPUB/HTML)**<br>`/home/user/Master-Speaking/.venv/bin/python tools/build_master_publication.py` | 0 | 26.6 | DOC: docs/master-speaking-student-talking-time-audit.md<br>DOC: docs/master-speaking-pronunciation-fluency-map.md<br>COMMAND: /home/user/Master-Speaking/.venv/lib/python3.11/site-packages/pypandoc/files/pandoc /home/user/Master-Speaking/proof/Master Speaking (TOEFL House).docx --from=docx --to=ep<br>COMMAND: /home/user/Master-Speaking/.venv/lib/python3.11/site-packages/pypandoc/files/pandoc /home/user/Master-Speaking/proof/Master Speaking (TOEFL House).docx --from=docx --to=ht<br>[WARNING] Deprecated: --self-contained. use --embed-resources --standalone<br>MASTER_PUBLICATION_REPORT={"source_words_estimate": 24051, "working_proof_heading_hierarchy": {"topic_headings": 16, "section_headings": 141, "demoted_prompts": 305}, "text_box_acc |
| 6 | **Teacher Book rebuild (DOCX/PDF/EPUB/HTML)**<br>`/home/user/Master-Speaking/.venv/bin/python tools/build_master_teacher_publication.py` | 0 | 13.4 | [WARNING] Deprecated: --self-contained. use --embed-resources --standalone<br>[WARNING] This document format requires a nonempty <title> element.<br>Defaulting to 'Master Speaking — Teacher's Book (TOEFL House)' as the title.<br>To specify a title, use 'title' in metadata or --metadata title="...".<br>TEACHER_NAVIGATION: PDF 37, EPUB 36<br>TEACHER_PROOF_AUDIT={"unit_count": 8, "teacher_pdf_pages": 146, "teacher_pdf_bookmarks": 37, "teacher_docx_headings": 120, "teacher_paragraphs": 2221, "teacher_files": {"Master Spe |
| 7 | **Corrected 32 x 70-minute delivery model validator**<br>`/home/user/Master-Speaking/.venv/bin/python tools/validate_delivery_model.py` | 0 | 3.8 | DELIVERY_MODEL_VALIDATION: 57 passed, 0 failed, 57 checks |
| 8 | **Delivery-model validator regression tests**<br>`/home/user/Master-Speaking/.venv/bin/python tools/test_validate_delivery_model.py` | 0 | 0.2 | REGRESSION: retired generated-output claims detected (5 patterns)<br>PASS test_obsolete_generated_output_claims_are_detected<br>REGRESSION: previous [retired wording omitted] / [retired wording omitted] model rejected with 56 invariant failures<br>PASS test_previous_48_session_six_day_model_is_rejected<br>PASS test_teaching_weeks_must_be_eight<br>DELIVERY_MODEL_VALIDATOR_REGRESSION_TESTS: 8 passed, 0 failed |
| 9 | **Rendered visual and accessibility QA**<br>`/home/user/Master-Speaking/.venv/bin/python tools/render_visual_qa.py` | 0 | 1.5 | VISUAL_ACCESSIBILITY_QA: PASS student_pages 160 teacher_pages 146 |
| 10 | **Editorial QA report generation**<br>`/home/user/Master-Speaking/.venv/bin/python tools/generate_editorial_report.py` | 0 | 2.7 | EDITORIAL_QA_REPORT: docs/master-speaking-editorial-qa.md student_blocks 4933 teacher_blocks 5511 cross_format_residuals 0 |
| 11 | **LibreOffice PDF heading regression test**<br>`/home/user/Master-Speaking/.venv/bin/python tools/test_pdf_heading_normalisation.py` | 0 | 0.0 | PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions) |
| 12 | **Master improvement validator**<br>`/home/user/Master-Speaking/.venv/bin/python tools/validate_master_improvements.py` | 0 | 5.8 | MASTER_VALIDATION: 207 passed, 0 failed, 207 checks |
| 13 | **Twenty-lens structural audit**<br>`/home/user/Master-Speaking/.venv/bin/python tools/quality_audit_20.py` | 0 | 3.1 | 20-LENS AUDIT: PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0<br>EPUB checked 108 internal resources and found 0 broken; 8 external URL(s). |
| 14 | **Final cross-format QA validator**<br>`/home/user/Master-Speaking/.venv/bin/python tools/validate_final_qa.py` | 0 | 7.6 | FINAL_QA_VALIDATION: 88 passed, 0 failed, 88 checks |
| 15 | **Official EPUBCheck 5.4.0 (four editions)**<br>`/home/user/Master-Speaking/.venv/bin/python tools/run_epubcheck.py` | 0 | 19.3 | === dist/Grammar for Special Speaking — Teacher's Book (TOEFL House).epub ===<br>Validating using EPUB version 3.4 rules.<br>No errors or warnings detected.<br>Messages: 0 fatals / 0 errors / 0 warnings / 0 infos<br>EPUBCheck completed<br>EPUBCHECK_RESULT: PASS report: docs/master-speaking-epubcheck-results.md |
| 16 | **Grammar for Special Speaking QA**<br>`/home/user/Master-Speaking/.venv/bin/python build_spec/qa.py` | 0 | 3.1 | PASS Pair Speaking carries expected-output guidance<br>PASS Real Talk Challenge is separate from Pair Speaking (planning + model response)<br>PASS Intermediate vs Advanced reasoning separated<br>PASS Review links back to Simple Rule and Appendix card<br>PASS speaking-section headings kept with next content (keepNext)<br>RESULT: ALL QA GATES PASS |
| 17 | **Cross-format publication validator**<br>`/home/user/Master-Speaking/.venv/bin/python tools/validate_publication.py` | 0 | 10.9 | EPUBCheck completed<br>EPUBCheck (Grammar for Special Speaking — Teacher's Book (TOEFL House).epub): Validating using EPUB version 3.4 rules.<br>No errors or warnings detected.<br>Messages: 0 fatals / 0 errors / 0 warnings / 0 infos<br>EPUBCheck completed<br>RESULT: all available structural and cross-format checks passed. |
| 18 | **Python byte-compilation**<br>`/home/user/Master-Speaking/.venv/bin/python -m compileall -q build_master tools build_spec` | 0 | 0.0 | (no output) |
| 19 | **Workflow YAML parse**<br>`/home/user/Master-Speaking/.venv/bin/python -c import yaml,pathlib; yaml.safe_load(pathlib.Path('.github/workflows/master-speaking.yml').read_text()); print('YAML PARSE: PASS')` | 0 | 0.0 | YAML PARSE: PASS |
| 20 | **Whitespace patch check**<br>`git diff --check` | 0 | 0.2 | (no output) |

## Generated evidence files

- `docs/master-speaking-delivery-model-validation.md`
- `docs/master-speaking-delivery-model-regression-tests.md`
- `docs/master-speaking-final-qa-results.md`
- `docs/master-speaking-automated-validation.md`
- `docs/master-speaking-editorial-qa.md`
- `docs/master-speaking-accessibility-publication-qa.md`
- `docs/master-speaking-epubcheck-results.md`
- `docs/master-speaking-publication-audit.md`
- `docs/master-teacher-publication-audit.md`
- `docs/quality-audit-20-dimensions.md`
- `proof/visual-preview/master-student-final-qa-contact-sheet.jpg`
- `proof/visual-preview/master-teacher-final-qa-contact-sheet.jpg`

## Environment note

The local sandbox has no system LibreOffice, Soffice or Pandoc. The builders use `tools/publish_fallback.py` and the pinned `pypandoc-binary==1.15` wheel (Pandoc 3.6.1). EPUBCheck uses the official 5.4.0 jar from the `epubcheck` PyPI wheel with the portable `jdk4py` runtime. Local PDF pagination is therefore not identical to CI's LibreOffice pagination.

The local suite validates the committed Grammar for Special Speaking editions. GitHub Actions additionally regenerates those editions with `tools/build_publication.py --all` before running the same Grammar QA and EPUBCheck steps. Regenerating them locally produces byte-level differences unrelated to this Master Speaking change, so those unrelated artifacts are not committed here.
