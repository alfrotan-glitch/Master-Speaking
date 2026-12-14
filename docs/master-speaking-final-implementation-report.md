# Master Speaking — final delivery alignment and quality-assurance report

**Audit date:** 14 December 2026 · **Branch:** `arena/ebddfb28-master-speaking` (branched from `main` `1c161c0`) · **PR:** #10, open draft · **Status:** reproducible proof editions, **not a final publication release** · **Merge / publication authorisation:** not given and not performed.

This report covers the **Final Delivery Alignment** requested after the historical final-QA refresh. It supersedes the earlier implementation narrative as the current delivery description. The historical final-QA completion remains a separate earlier stage: code commit `45d54fc290ecb76c71ac468803c900a5bd215962` and docs-only head `bd464c420ac85f5b61882ac4a91077c96711c5e0`. The new work starts from that head and reconciles the course to the institutional model confirmed by the course leader.

A passing build is not a claim of pedagogical effectiveness, copyright clearance, CEFR certification, assessment validity, learning gains, all-page print approval or unrestricted real-student-pilot readiness.

---

## 1. Confirmed institutional delivery model

| Item | Confirmed value |
|---|---|
| Duration | **2 instructional months** |
| Weekly schedule | **6 sessions per week** |
| Teaching weeks | **8 weeks** |
| Sessions | **exactly 48** |
| Session length | **exactly 70 minutes** |
| Total | **3,360 minutes = 56 instructional hours** |
| Structure | **40 core lessons + 8 assessed Speaking Studios = 48 taught sessions** |
| Month 1 | Weeks 1–4 / Units 1–4 / Sessions 1–24 |
| Month 2 | Weeks 5–8 / Units 5–8 / Sessions 25–48 |
| Weekly pattern | Days 1–5 core lessons; Day 6 integrated assessed Speaking Studio |
| Placement | Before Session 1; not a taught session and not part of the 56 hours |
| Grammar | Separate complementary course; adds no sessions and replaces no speaking lesson |

Earlier alternative pacing assumptions and shorter plans are retired and are not operative delivery guidance. The eight Studios are integrated into the 48-session sequence, not added on top. The full 48-row calendar is printed in both books and in `docs/master-speaking-implementation-pacing.md`.

---

## 2. Final Delivery Alignment changes

### 2.1 Single source of truth and exact calendar

- New `build_master/delivery_model.py` defines the confirmed constants, the exact 48-session sequence, the two-month / six-day calendar, eight required timing categories, explicit per-stage learner-talk minutes, assessment events and a strict `validate_delivery_model()` gate.
- `build_master/curriculum_framework.py` rebuilds the five core-lesson blueprints and the assessed Studio blueprint into eight timed 70-minute stages. Each stage is a five-field record: category, planned minutes, teacher language, expected output and active learner-talk minutes.
- `build_master/final_curriculum.py` now describes one confirmed model, an integrated assessment schedule, separate Grammar status, updated activity timings and a conservative talking-time audit based on summed stage allocations.
- `build_master/speaking_enrichment.py`, `build_master/render_curriculum.py`, `tools/build_master_teacher.py` and `build_master/export_curriculum_docs.py` were reconciled to the same model. Generated documentation now includes the complete 48-session calendar, timing templates, assessment schedule and per-session talk audit.

### 2.2 Complete usable 70-minute plans for all 48 sessions

- The Teacher's Book now renders **48 unit-specific session plans**, not six generic templates repeated as metadata.
- Every plan states its session number, month/week/day, unit, session focus, learning objective, exact 70-minute time allocation, active student speaking time, required materials, preparation, pair/group organization, unit-specific example, assessment event, expected measurable output, difficulties, correction, differentiation, assessment guidance and homework.
- Every plan has eight timed stages: warm-up/retrieval, listening or model input, vocabulary/useful expressions, guided speaking practice, pair/group interaction, main speaking performance, feedback/correction, and exit task/homework.
- Each stage row gives planned minutes, conservative active learner-talk minutes, suggested teacher language and expected student output. A separate talk-evidence line gives the observable learner-talk basis for all eight stages.
- Every plan totals 70 minutes and at least 42 minutes (60%) of learner talk. The six conservative templates range from 44 to 47 minutes (62.9–67.1%). The 48-session verification table sums the actual stage allocations for every session.
- The two-month calendar has no duplicated, missing or unexplained session numbers: Sessions 1–24 are Month 1 / Weeks 1–4 / Units 1–4; Sessions 25–48 are Month 2 / Weeks 5–8 / Units 5–8.

### 2.3 Assessment fit and Grammar separation

- Placement is before Session 1 and is not counted. Baseline Form A is inside Session 1; Unit Studios and progress records are in Sessions 6, 12, 18, 24, 30, 36, 42 and 48; mid-course moderation is inside Session 24; final Form B is inside Session 47; the Unit 8 capstone and completed progress record are inside Session 48.
- Form A and Form B retain matched administration conditions: 2-minute keyword preparation, 60-second response, one unscripted examiner follow-up, one learner clarification question, the same six criteria and `/24`. The capstone remains a richer 90-second argument and is not compared directly with Form A as a raw gain score.
- Grammar for Special Speaking remains a separate complementary course. Its 16 lessons are optional non-blocking references; no grammar lesson becomes a Master Speaking session, prerequisite or replacement for speaking practice.
- The Student Book, Teacher's Book, `docs/master-speaking-assessment-rubric.md`, `docs/master-speaking-parallel-assessments.md`, `docs/master-speaking-grammar-integration-map.md`, `docs/master-speaking-implementation-pacing.md` and `docs/master-speaking-learning-outcomes.md` state the same schedule and limits.

### 2.4 Documentation, tests, workflow and PR evidence

- Generated curriculum documents were rebuilt from the shared source: learning outcomes, assessment rubric, parallel assessments, grammar map, listening inventory/audit, claims verification, implementation pacing, cultural review, student talking-time audit and pronunciation/fluency map.
- `tools/validate_delivery_model.py` is a new gate. It verifies the exact 48/70/3360/56-hour model, the 40+8 split, the two-month calendar, all 48 complete plans, explicit per-stage talk minutes, assessment events, Grammar separation, generated documentation and both books in DOCX/PDF/EPUB/HTML.
- `tools/validate_master_improvements.py`, `tools/validate_final_qa.py`, `tools/generate_automated_test_results.py` and `.github/workflows/master-speaking.yml` were updated to include the confirmed model and the new validator. `README.md` and the historical improvement audit were updated with a clear supersession note.
- The new report `docs/master-speaking-delivery-model-validation.md`, the final-QA results, automated validation, automated test results and this implementation report are generated/updated as part of the final suite.

---

## 3. Historical final-QA baseline preserved

The earlier final-QA refresh remains the baseline for content and publication QA:

- Eight original teacher-read offline listening passages with matched answer keys replaced eight video-dependent question blocks. Seven external TED/TED-Ed pages remain optional/unverified/not assessed.
- Research, fictional and cultural claims were qualified; parallel Forms A/B, boundary evidence, moderation, borderline procedures and progress records were added.
- A renderer-independent PDF heading fix resolved the LibreOffice wrapped-heading CI defect; `tools/test_pdf_heading_normalisation.py` still regression-tests it.
- The six-criterion /24 rubric, eight-unit cultural/no-disclosure review, 16 non-blocking Grammar links, editorial pass, EPUB metadata, printed addresses, live page fields and representative visual contact sheets remain in place.
- Historical CI run `49224493911` passed on the earlier code commit and `49225406540` passed on the earlier docs-only head. Those results are historical evidence, not evidence for the current delivery-alignment commit.

---

## 4. Generated outputs and rendered visual proof

Local PDFs use the PyMuPDF Story fallback because this sandbox has no system LibreOffice, Soffice or Pandoc. CI uses LibreOffice; page counts therefore differ. Exact current metrics are recorded in `docs/master-speaking-accessibility-publication-qa.md` and in the generated validation reports.

Both Student and Teacher DOCX/PDF/EPUB/HTML proofs were rebuilt from the authoritative sources after the delivery-model changes. The Student Book front matter now contains the two-month calendar, eight-stage timing templates and assessment schedule; the Teacher's Book front matter and final-QA appendices contain the same model, all 48 session plans, a 48-session active-talk verification table and the assessment schedule.

| Edition | Current local generated-output facts |
|---|---|
| Student DOCX / PDF | 3,639 paragraphs, 110 tables, 4 A4 sections, 4 live PAGE fields, 0 hard page references; 159 searchable A4 pages, 21 bookmarks, 16 embedded images, 0 blank pages, 0 clipped blocks |
| Student EPUB / HTML | 69 XHTML documents, 16 images with `alt`, `dc:language=en` plus `lang`/`xml:lang`, 23 navigation links; HTML `lang="en"`, 789 headings, 110 tables, 0 images missing `alt` |
| Teacher DOCX / PDF | 2,482 paragraphs, 102 tables, 1 A4 section, 120 headings, 48 session plans; 152 searchable A4 pages, 36 bookmarks, 0 blank pages, 0 clipped blocks |
| Teacher EPUB / HTML | 44 XHTML documents, 37 navigation links, declared language, 295 HTML headings, 102 tables, 0 images missing `alt` |

**Visual inspection performed:** two regenerated 12-page contact sheets were inspected: `proof/visual-preview/master-student-final-qa-contact-sheet.jpg` (pages 1, 15, 30, 44, 58, 73, 87, 102, 116, 130, 145, 159) and `proof/visual-preview/master-teacher-final-qa-contact-sheet.jpg` (pages 1, 15, 28, 42, 56, 70, 83, 97, 111, 125, 138, 152). The sampled pages show the new course front matter, two-month calendar, timing templates, unit roadmaps, vocabulary and pronunciation pages, offline listening material, complete numbered 70-minute session plans with talk-minute columns, assessment rubric, final QA appendices and final teacher record. Headings, table boundaries, footers and final-page content are legible; no sampled page is blank or clipped. Automated bounding-box checks found 0 clipped blocks and 0 blank pages across all 311 local PDF pages.

**Visual inspection not performed:** every page at print resolution, LibreOffice-Writer pagination parity, bleed/crop marks, binding margin, paper/ink contrast, embedded-font licensing and device-level EPUB rendering. These remain human/print-vendor gates.

---

## 5. Complete local verification

`tools/generate_automated_test_results.py` rebuilt both books and ran the full local suite: **19 passed, 0 failed, 19 commands**. Exact command-by-command output is in `docs/master-speaking-automated-test-results.md`.

| Gate | Result |
|---|---|
| Final curriculum / framework / enrichment / render validators | `FINAL CURRICULUM OK: ... 48 x 70-minute sessions = 56 hours`; `CURRICULUM FRAMEWORK OK: ... 8 x 70-minute stages`; `SPEAKING ENRICHMENT OK`; `RENDER DATA OK: 48 x 70-minute session plans, 56 hours` |
| New 48 x 70-minute / 56-hour delivery validator | `DELIVERY_MODEL_VALIDATION: 46 passed, 0 failed, 46 checks` |
| Student + Teacher rebuild | Exit 0; DOCX/PDF/EPUB/HTML regenerated; editorial residuals 0 in both books |
| Rendered visual/accessibility QA | `VISUAL_ACCESSIBILITY_QA: PASS student_pages 159 teacher_pages 152`; 0 blank/clipped blocks |
| Editorial QA report | `cross_format_residuals 0`; 5,124 Student and 6,655 Teacher nonempty text blocks reviewed; no human-editor claim |
| LibreOffice heading regression | `PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions)` |
| Master improvement validator | `MASTER_VALIDATION: 204 passed, 0 failed, 204 checks` |
| Twenty-lens audit | `PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`; 108 internal EPUB resources checked, 0 broken, 8 external URLs |
| Final cross-format QA validator | `FINAL_QA_VALIDATION: 85 passed, 0 failed, 85 checks` |
| Official W3C EPUBCheck 5.4.0 | `EPUBCHECK_RESULT: PASS`; all four Master and Grammar EPUBs clean |
| Grammar for Special Speaking QA | `RESULT: ALL QA GATES PASS` |
| Cross-format publication validator | `RESULT: all available structural and cross-format checks passed` |
| Byte-compilation / YAML / whitespace | `compileall`, workflow YAML parse and `git diff --check` all exit 0 |

The 16 `REVIEW` results in the twenty-lens audit are explicit human expert-review gates, not machine failures. The local suite is an authored structural and cross-format check. It does not prove classroom talk time, assessment reliability, editorial quality, cultural clearance, rights clearance, device accessibility or print readiness.

---

## 6. Final GitHub Actions and PR evidence

The full workflow `Build Master Speaking proof editions` passed on the delivery-alignment implementation commit `7c16c9f4af29fe86ed6d110b8e347307ebdb793e`: [run 49280354714](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49280354714), job `master-proof` / `151621271308`, conclusion **success**, duration **2m34s**, started `2026-12-14T11:55:04Z`, completed `2026-12-14T11:57:41Z`. All 21 substantive steps succeeded, including the new `Validate confirmed 48 x 70-minute / 56-hour delivery model` step; the editorial-branch auto-commit step was correctly skipped on this branch. PR check `master-proof` is **pass**.

CI LibreOffice metrics differ from the local fallback as expected: Student PDF **180 A4 pages / 21 bookmarks / 16 EPUB images / 45,996 extracted words / 44,707 EPUB words**; Teacher PDF **211 A4 pages / 36 bookmarks / 35 EPUB navigation entries / 120 DOCX headings / 48 session plans**. CI step results include `DELIVERY_MODEL_VALIDATION: 46 passed, 0 failed, 46 checks`, `20-LENS AUDIT: PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`, `VISUAL_ACCESSIBILITY_QA: PASS student_pages 180 teacher_pages 211`, `EDITORIAL_QA_REPORT ... student_blocks 5124 teacher_blocks 6655 cross_format_residuals 0`, `PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions)`, `MASTER_VALIDATION: 204 passed, 0 failed, 204 checks`, `FINAL_QA_VALIDATION: 85 passed, 0 failed, 85 checks`, `RESULT: ALL QA GATES PASS` for the separate Grammar QA, `RESULT: all available structural and cross-format checks passed`, and `EPUBCHECK_RESULT: PASS` with `No errors or warnings detected` for all four EPUBs.

The workflow uploaded `master-speaking-publication-proofs` (artifact ID `16748409432`, 39 files, 21,200,698 bytes, SHA256 `85bdbf1be8f72e10018e3061211d1da2b72c52fb72cbd4e6dc48551a95f83810`, `expired=false`). Artifact metadata was inspected through the GitHub API and the CI upload log. The only workflow annotation is an unrelated Node.js 20 deprecation warning for pinned actions.

This section was updated in a subsequent **documentation-only** commit that records the successful run; no source, generated book, validator or workflow behavior changed after run `49280354714`. The workflow also runs on that final branch head and its result is visible in PR #10 checks. PR #10 remains an open draft; `main` is unchanged; no merge, release, sale or public distribution has been performed. The PR body is refreshed with the same final commit, test results and remaining human gates.

---

## 7. Files changed and preserved

Current alignment touches the delivery-model source, curriculum framework, final curriculum, speaking enrichment, renderer, Teacher's Book builder, documentation exporter, validators, automated suite, workflow, README, generated curriculum documents, generated validation/test reports and both Student/Teacher DOCX/PDF/EPUB/HTML proofs.

The root `Master Speaking.docx`, `archive/`, the separate Grammar Student/Teacher root DOCX files and `dist/` outputs remain unchanged in this change set. Historical source-evidence documents are retained with prominent historical-evidence notes; they quote the original manuscript and are not current course text. The separate Grammar course keeps its own 16-lesson structure and is not converted into Master Speaking sessions.

---

## 8. Resources, claims and human review still unverified

The sandbox permits outbound access to `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org` and `files.pythonhosted.org` only. A live request to `www.ted.com` failed with `SSL_ERROR_SYSCALL`. Therefore **no external playback, regional availability in Afghanistan, caption accuracy, transcript availability, transcript licensing, question-to-video alignment, or reuse permission was verified**. Linking to a public page is not permission to reproduce audio, video, stills or a proprietary transcript.

- Seven TED/TED-Ed publisher pages remain optional/unverified/not assessed; all video-dependent questions were retired.
- Third-party image rights, brand-name usage and embedded-font licensing remain unverified.
- The eight original offline passages and keys are verified as repository text only; classroom audibility, timing and question quality need human trial.
- Source records were checked through accessible publisher, PubMed, ERIC or institutional pages. This is a qualified teaching inventory, not a systematic review or senior subject-editor signoff. Van Boven & Gilovich 2003 remains search-snippet-level.
- No external CEFR certificate, TOEFL score prediction, external level validation, statistical parallel-form equivalence, rater-reliability coefficient or learner outcome claim is made.
- No full all-page print proof, physical print proof, screen-reader/device test, senior line edit or real learner pilot has been completed.

### Human gates before release or a real-student pilot

1. **Senior ELT editor / curriculum reviewer:** full manuscript line edit, natural collocation, task sequencing, age/context appropriateness, workload and the 60% student-talk-time claim.
2. **Afghan-context reviewer:** cultural safety of relationships, marriage, money and personal-experience prompts; confirm fictional alternatives and grouping for a specific institution.
3. **Pronunciation / phonetics reviewer:** modeling notes, stress and intonation examples, intelligibility guidance; confirm no accent-imitation requirement.
4. **Assessment reviewer:** parallel Form A/B equivalence, rubric descriptors, boundary examples, moderation, rater training and a pilot reliability study.
5. **Rights and media reviewer:** open each optional link from the intended classroom network; confirm playback, captions, current content and written permissions before any reproduction; review all image, font and brand rights.
6. **Accessibility reviewer:** real-device EPUB and screen-reader testing, alt-text meaning, table reading order, color contrast, keyboard navigation and focus order.
7. **Production/print vendor:** inspect the final CI LibreOffice PDF on every page at print resolution; confirm bleed/binding/fonts, bookmarks and page-reference parity.
8. **Course leader:** placement sample, six-day pacing, safeguarding, offline fallback plan and a small supervised pilot with recorded feedback before wider use.

---

## 9. Readiness decision

**Not ready for an unrestricted real-student pilot or final publication.** The repository now contains a coherent 48-session / 70-minute / 56-hour speaking curriculum, eight integrated assessed Studios, complete stage-timed Teacher's Book plans, explicit per-session learner-talk verification, a fitted assessment calendar, separate Grammar status, regenerated books/docs, automated gates and a reproducible workflow. These are proof-stage achievements.

A **tightly supervised internal pilot using only the eight original offline passages** may be considered only after the human ELT, cultural, assessment, rights, accessibility and print gates above are closed. It must not be presented as a validated course, a certified CEFR level, a rights-cleared publication, or evidence of learning gains until that review and pilot are documented. No merge to `main`, release, sale, or public distribution has been authorised or performed.
