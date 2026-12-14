# Master Speaking — GitHub Actions failure diagnosis and fix

**Run:** [49210309171](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49210309171)
**Workflow:** `Build Master Speaking proof editions`
**Job / step:** `master-proof` / job `151388245008`, step 12 `Validate improved Master Speaking outputs and curriculum alignment`
**Head SHA at failure:** `95ca984ec1e1cbf575dfe01b6f78c5740b7ceac9`
**Conclusion:** failure; later Grammar rebuild, EPUBCheck, artifact upload and commit steps were skipped.

## Exact failure evidence

The signed Azure job log for job `151388245008` was retrieved in 12 chunks; chunk 10 contains the failing step. `gh run view --log-failed` and `gh run view --log` returned EOF, while the signed blob URL from `gh api -i repos/alfrotan-glitch/Master-Speaking/actions/jobs/151388245008/logs` was readable. Exact lines:

```text
MASTER_VALIDATION: 162 passed, 1 failed, 163 checks
FAIL: Teacher PDF contains course and lesson-plan sections -
##[error]Process completed with exit code 1.
```

Earlier CI steps passed and reported Student `pdf_pages: 175`, `pdf_a4_pages: 175`, `pdf_bookmarks: 17`, `epub_embedded_images: 24`; Teacher `teacher_pdf_pages: 108`, `teacher_pdf_bookmarks: 29`, `TEACHER_NAVIGATION: PDF 29, EPUB 28`; `20-LENS AUDIT: PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`. The local committed proofs used the PyMuPDF Story fallback (Student 157 pages, Teacher 92 pages), so their text extraction and pagination differ from CI's LibreOffice output. CI artifacts were not uploaded because the upload step was skipped.

## Reproduction and root cause

`tools/validate_master_improvements.py` used literal substring tests against extracted PDF text, including:

```text
COURSE OVERVIEW, LEVEL AND PLACEMENT
LESSON ARCHITECTURE AND TIMING
SPEAKING ASSESSMENT SYSTEM
LESSON PLANS AND TEACHING PROCEDURE
GRAMMAR INTEGRATION MAP
```

The Teacher DOCX renders eight unit headings of the form `UNIT n | LESSON PLANS AND TEACHING PROCEDURE`. LibreOffice's A4 layout wraps the long phrase after `TEACHING`, so the extracted PDF text contains `LESSON PLANS AND TEACHING` on one line and `PROCEDURE` on the next. A literal contiguous-string check therefore fails even though the section is present. The PyMuPDF fallback did not wrap that phrase, which is why local validation returned 163/0 and CI returned 162/1.

The failure condition was reproduced deterministically in `tools/test_pdf_heading_normalisation.py`: a LibreOffice-style wrapped heading is absent under the old literal test and present under normalized heading matching. The test also proves that a genuinely missing heading still fails, so this is not a suppressed check.

## Source fix

- Added `tools/pdf_text_checks.py` with `normalise_pdf_text`, `contains_heading` and `contains_all_headings`. The helper collapses layout whitespace, casefolds and repairs soft line-end hyphenation before comparing a heading.
- Updated `tools/validate_master_improvements.py` to use the helper for both Student and Teacher PDF section checks. The check still requires every expected heading; only renderer-dependent line breaks are ignored.
- Added `tools/test_pdf_heading_normalisation.py` as a regression test and inserted it into the workflow immediately before the main validator.
- Updated `tools/build_master_teacher_publication.py` to use the same normalized helper for its PDF course-section check.
- Full workflow rerun [49224493911](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49224493911) on commit `45d54fc290ecb76c71ac468803c900a5bd215962` finished **success** in 2m44s: job `master-proof` / `151433523190`, all substantive steps passed, `MASTER_VALIDATION: 187 passed, 0 failed, 187 checks`, `FINAL_QA_VALIDATION: 74 passed, 0 failed, 74 checks`, and artifact `master-speaking-publication-proofs` (ID `16721909133`, 38 files) uploaded. PR check `master-proof` is pass.

## Environment-dependent distinction

Local validation can prove that source data, generated DOCX, fallback PDF, EPUB and HTML are structurally consistent. It cannot reproduce LibreOffice pagination, font substitution or extracted line breaks because this sandbox has no system `libreoffice`, `soffice` or `pandoc` executable and no CI artifact from the failed run. The regression test reproduces the *text-extraction defect*, not the full LibreOffice layout. The successful GitHub Actions run above verifies the CI renderer path and the normalized heading check on the pushed code commit. A later documentation-only commit records that result; the workflow also runs on the final branch head. No completion or print-readiness claim is made from automated tests alone.
