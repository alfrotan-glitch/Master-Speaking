# Master Speaking — final implementation and quality-assurance report

**Audit date:** 14 December 2026 · **Branch:** `arena/ebddfb28-master-speaking` (branched from `main` `1c161c0`) · **PR:** #10, open draft · **Status:** reproducible proof editions, **not a final publication release** · **Merge / publication authorisation:** not given and not performed.

This report supersedes the historical implementation report attached to the earlier `95ca984...` delivery. It describes the final-QA refresh requested after GitHub Actions run `49210309171` failed, the source and generated-output changes made on this branch, the complete local verification, the final CI result, the rendered visual proof, and the human gates that remain open. It does **not** convert a passing build into a claim of pedagogical effectiveness, copyright clearance, CEFR certification, assessment validity, or print approval.

---

## 1. CI defect diagnosed and fixed

The earlier run [49210309171](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49210309171) failed at step 12 with `MASTER_VALIDATION: 162 passed, 1 failed, 163 checks` and `FAIL: Teacher PDF contains course and lesson-plan sections`. The signed Azure job log showed that LibreOffice wrapped the Teacher PDF heading `LESSON PLANS AND TEACHING PROCEDURE` after `TEACHING`, so a literal contiguous-string PDF check failed even though the section was present. Local PyMuPDF fallback pagination did not wrap that phrase, which is why local validation passed.

The fix is renderer-independent, not a suppressed check:

- `tools/pdf_text_checks.py` normalizes extracted PDF whitespace and soft line-end hyphenation before heading comparison.
- `tools/validate_master_improvements.py` and `tools/build_master_teacher_publication.py` use `contains_all_headings()` for PDF text.
- `tools/test_pdf_heading_normalisation.py` reproduces the wrapped-heading defect and proves a genuinely missing heading still fails (4 assertions).
- The regression test runs in CI immediately before the main validator.
- Full diagnosis: `docs/master-speaking-ci-failure-diagnosis.md`.

**Final CI verification:** [run 49224493911](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49224493911) passed on commit `45d54fc...`; exact job, validator and artifact evidence is recorded in section 5 and in PR #10 checks.

---

## 2. Final-QA curriculum and source changes

### 2.1 Course architecture, pacing and student talking time

- The adopted structure is **48 contact sessions = 40 lessons + 8 assessed Studios**: five 60-minute lessons plus one separate 60-minute assessed Studio per unit. The earlier 40-session-only pacing claim and its older 12–16-week estimate at three weekly sessions were retired.
- `curriculum_framework.py` now contains five 60-minute lesson blueprints, a separate ten-stage Studio blueprint, explicit lesson grouping, and three named planning scenarios: Standard A (3×/week, 16 weeks), Intensive B (4×/week, 12 weeks), Supported A+ (2×/week, 24 weeks). All are labelled assumptions because no institutional timetable exists in the repository.
- `final_curriculum.py` audits six session types conservatively; all reach at least 60% planned student talk (69.8–77.8%). The report states that a green build does not prove observed classroom talk.
- `render_curriculum.py` renders **48 session plans** in the Teacher's Book, with grouping, objective, timing, materials, preparation, pair/group organization, suggested teacher language, expected output, difficulties, corrections, differentiation, assessment and homework.

### 2.2 Parallel assessment and score interpretation

- Baseline Form A and final Form B use different prompts but matched administration: 2-minute keyword preparation, 60-second response, one unscripted follow-up, one learner question, six criteria and `/24`.
- Boundary evidence, scoring instructions, moderation, borderline procedure, fair-progress guidance and a progress-record template were added to both books and `docs/master-speaking-parallel-assessments.md`.
- Form B is administered before the separate Unit 8 capstone; raw totals from differently structured tasks must not be presented as gain scores.
- Both books state that `/24` is an internal criterion-referenced record, **not** an official CEFR level, TOEFL score, certification or proven reliable measure. No statistical equivalence is claimed without validation data.

### 2.3 Research claims, fictional material and cultural review

- `final_curriculum.py` records **13 claim decisions** against **5 accessible source records**: Killingsworth et al. 2023, Diener et al. 2006, Mauss et al. 2011, Aknin et al. 2013, Van Boven & Gilovich 2003. Each source has a DOI, accessible record, supported statement and explicit limitation.
- Overuniversal money/happiness, hedonic-treadmill, experience-purchase and charity claims were qualified or retired. Unnamed `According to research` / `Studies have shown` / `Experts believe` frames were replaced with source-naming frames.
- The 80%, 90% and 2050 inputs are explicitly labelled fictional. Farid, Mina, Omid, Zahra, Laila, Haroon, the 30,000-afghani grant, the microphone order and the scholarship panel are labelled invented teaching cases. No Afghan cultural or economic claim is inferred.
- An eight-unit cultural review replaces forced private disclosure with fictional/third-person alternatives and flags local human review. No invented claim about Afghan culture is made.
- Full audit: `docs/master-speaking-claims-verification.md` and `docs/master-speaking-cultural-suitability-review.md`.

### 2.4 Eight offline listening routes

- `offline_listening.py` now contains **8 original teacher-read passages**, one per unit. Unit 1 gained `A conversation that felt heard` with five short-answer items and a talk prompt; Units 2–8 retain their original passages.
- `tools/build_master_publication.py` deletes all eight legacy `Before Listening` video-dependent blocks and inserts a two-reading original passage task, prediction, strategy, short-answer questions, after-listening transfer and a Teacher's Book key note. The eight third-party video stills inside those blocks were intentionally retired with their unverified questions.
- `tools/build_master_teacher.py` prints `LISTENING DELIVERY AND ANSWER GUIDANCE`: eight offline routes, the two-reading procedure, Unit 1 full script/key, a key-location index, Units 2–8 optional publisher pages with printed addresses and `NOT VERIFIED` status, and the no-internet fallback.
- External TED/TED-Ed pages are **Optional / Unverified / Not assessed**. No playback, regional availability, caption accuracy, transcript licensing, question alignment or reuse permission is claimed. No Afghanistan availability claim is made in either direction.
- Full inventory and complete scripts/keys: `docs/master-speaking-listening-inventory.md` and `docs/master-speaking-listening-audit.md`.

### 2.5 Grammar, activity guidance and editorial pass

- All 16 Grammar for Special Speaking lessons are mapped once to a Master Speaking unit with communicative function, timing, practical task and **non-blocking** status. No grammar lesson is a prerequisite or gate.
- Eleven recurring Student Book activity families have teacher guidance, answer policy, grouping, timing and differentiation in the Teacher's Book.
- `final_editorial_pass.py` applies exact, style and whitespace corrections at the Word `w:t` node level, preserving runs/styles. It normalizes US spelling, `role-play`, whitespace and qualified wording; it does not claim a senior human line edit.
- `FQ.VALIDATION_BANNED_PHRASES` and style regexes are checked in both DOCX, PDF, EPUB and HTML editions and in current reports. Historical source-evidence files that quote the original manuscript verbatim are explicitly labelled as audit evidence, not current course text.
- Front matter and post-listening discussion prompts that assumed a required video were rewritten to name the original passage route and describe videos as optional.

---

## 3. Generated outputs and rendered visual proof

Local PDFs use the PyMuPDF Story fallback because this sandbox has no system LibreOffice, Soffice or Pandoc. CI uses LibreOffice; page counts therefore differ. Exact local metrics are in `docs/master-speaking-accessibility-publication-qa.md`.

| Edition | Verified local generated-output facts |
|---|---|
| Student DOCX | 3,656 paragraphs, 105 tables, 4 A4 sections, 4 live PAGE fields, 0 hard `Page N` references, 2 inline shapes, 21 curated PDF/EPUB topics, 8 unit frameworks, 8 workshops, 8 fluency blocks, 8 assessed performances, 6 rubric criteria |
| Student PDF | 153 searchable A4 pages, 21 curated bookmarks, 16 retained source images, 0 blank pages, 0 clipped text blocks, 0 significant text-overlap pairs, printed publisher addresses, live page-number footer |
| Student EPUB | 65 XHTML documents, 16 images with `alt`, `dc:language=en` plus `lang`/`xml:lang`, 23 navigation links, 104 internal resources checked with 0 broken, official EPUBCheck clean |
| Student HTML | `lang="en"`, 793 headings, 105 tables, 0 images missing `alt`, 7 optional publisher links plus printed addresses, no localhost/127.0.0.1 calls |
| Teacher DOCX | 2,182 paragraphs, 93 tables, 1 A4 section, 120 headings, 48 session plans, 8 unit guides, 8 offline scripts/keys, parallel forms, moderation, cultural review and activity guidance, live PAGE field |
| Teacher PDF | 121 searchable A4 pages, 36 curated bookmarks, 0 blank pages, 0 clipped blocks, 0 significant overlap pairs, printed publisher addresses |
| Teacher EPUB/HTML | 37 XHTML documents / 37 navigation links, declared language, 288 HTML headings, 93 tables, no missing image alt, official EPUBCheck clean |

**Visual inspection performed:** two 12-page contact sheets were generated from the rebuilt PDFs and inspected: `proof/visual-preview/master-student-final-qa-contact-sheet.jpg` (pages 1, 15, 29, 42, 56, 70, 84, 98, 112, 125, 139, 153) and `proof/visual-preview/master-teacher-final-qa-contact-sheet.jpg` (pages 1, 12, 23, 34, 45, 56, 66, 77, 88, 99, 110, 121). The sampled pages show front matter, unit roadmaps, vocabulary tables, a full-page illustration, pronunciation clinics, offline listening sections, lesson/Studio plans, assessment rubric, source/claims tables and final QA appendices. Headings, table boundaries, footers and final-page content are legible; no sampled page is blank or clipped. Automated bounding-box checks found zero clipped blocks and zero blank pages across all 274 local PDF pages.

**Visual inspection not performed:** every page at print resolution, LibreOffice-Writer pagination parity, bleed/crop marks, binding margin, paper/ink contrast, embedded-font licensing, and device-level EPUB rendering. These remain human/print-vendor gates.

The source has 25 media files: 24 convertible illustrations plus one unsupported WDP/HD Photo file. Eight third-party video stills were intentionally removed with their retired blocks; all **16 remaining source illustrations** are preserved. `pypandoc-binary==1.15` / Pandoc 3.6.1 remains pinned because Pandoc 3.9 dropped two images in earlier testing.

---

## 4. Complete local verification

`tools/generate_automated_test_results.py` rebuilt both books and ran **18 commands, all exit 0**. Exact output is in `docs/master-speaking-automated-test-results.md`.

| Gate | Result |
|---|---|
| Final curriculum / framework / enrichment / render validators | `FINAL CURRICULUM OK: 8 offline listening routes, 13 claims, 5 sources, 16 grammar links, 6 talking-time audited session types`; `CURRICULUM FRAMEWORK OK: 8 units, 5 lesson blueprints + 1 Studio blueprint, 12 speaking functions, 9 course outcomes`; `SPEAKING ENRICHMENT OK`; `RENDER DATA OK` |
| Student + Teacher rebuild | Exit 0; DOCX/PDF/EPUB/HTML regenerated; editorial residuals 0 in both books |
| Rendered visual/accessibility QA | `VISUAL_ACCESSIBILITY_QA: PASS student_pages 153 teacher_pages 121` |
| Editorial QA report | `cross_format_residuals 0`; 4,563 Student and 4,955 Teacher nonempty text blocks reviewed; no human-editor claim |
| LibreOffice heading regression | `PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions)` |
| Master improvement validator | `MASTER_VALIDATION: 187 passed, 0 failed, 187 checks` |
| Twenty-lens audit | `PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`; 104 internal EPUB resources checked, 0 broken, 8 external URLs |
| Final cross-format QA validator | `FINAL_QA_VALIDATION: 74 passed, 0 failed, 74 checks` |
| Official W3C EPUBCheck 5.4.0 | `EPUBCHECK_RESULT: PASS`; all four Master and Grammar EPUBs: `No errors or warnings detected`, `0 fatals / 0 errors / 0 warnings / 0 infos` |
| Grammar for Special Speaking QA | `RESULT: ALL QA GATES PASS` |
| Cross-format publication validator | `RESULT: all available structural and cross-format checks passed` |
| Byte-compilation / YAML / whitespace | `compileall`, workflow YAML parse and `git diff --check` all exit 0 |

The 16 `REVIEW` results in the twenty-lens audit are explicit human expert-review gates, not machine failures. Development-time failures were fixed: the CI wrapped-heading defect, the old retention heuristic misclassifying intentionally retired listening blocks, 40→48 session-plan checks, 24→16 retained-image checks, obsolete status vocabulary, and generated reports reintroducing retired wording as audit evidence.

---

## 5. Final GitHub Actions result

The full workflow `Build Master Speaking proof editions` was rerun on the pushed code commit `45d54fc290ecb76c71ac468803c900a5bd215962`: [run 49224493911](https://github.com/alfrotan-glitch/Master-Speaking/actions/runs/49224493911), job `master-proof` / `151433523190`, conclusion **success**, duration **2m44s**, started `2026-12-14T06:07:00Z`, completed `2026-12-14T06:09:44Z`. PR check `master-proof` is **pass**. All 20 substantive steps succeeded; the editorial-branch auto-commit step was correctly skipped on this branch.

CI LibreOffice metrics differ from the local fallback as expected: Student PDF **171 A4 pages / 21 bookmarks / 16 EPUB images / 43,497 extracted words**; Teacher PDF **150 A4 pages / 36 bookmarks**; `VISUAL_ACCESSIBILITY_QA: PASS student_pages 171 teacher_pages 150`. CI step results include `20-LENS AUDIT: PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`, `PDF_HEADING_NORMALISATION_TESTS: PASS (4 assertions)`, `MASTER_VALIDATION: 187 passed, 0 failed, 187 checks`, `FINAL_QA_VALIDATION: 74 passed, 0 failed, 74 checks`, `RESULT: ALL QA GATES PASS` for the Grammar QA, and `EPUBCHECK_RESULT: PASS` with `No errors or warnings detected` for all four EPUBs.

The workflow installed `build_spec/requirements.txt` and `tools/requirements-qa.txt`, built both books, ran the 20-lens audit, visual/accessibility QA, editorial report, heading regression, master validation, final-QA validator, Grammar rebuild/QA and official EPUBCheck, then uploaded `master-speaking-publication-proofs` (artifact ID `16721909133`, 38 files, 20,868,087 bytes, SHA256 `7efeef1b7b152a4f07a7349505f9e1af8f1e0240dcadd322d3efface69499bbd`, `expired=false`). Artifact metadata was inspected through the GitHub API and the upload log; a direct ZIP download from the signed Azure blob was blocked by an `SSL_ERROR_SYSCALL`/EOF in this sandbox, so the artifact contents were not re-downloaded here. The only workflow annotation is an unrelated Node.js 20 deprecation warning for pinned actions.

This section and `docs/master-speaking-ci-failure-diagnosis.md` were updated in a subsequent **documentation-only** commit that records the successful run; no source, generated book, validator or workflow behavior changed after run `49224493911`. The workflow also runs on that final branch head and its result is visible in PR #10 checks. Auto-commit is disabled on this branch; `main` is not modified.

---

## 6. Files changed and preserved

New source/QA modules include `build_master/final_curriculum.py`, `build_master/final_editorial_pass.py`, `tools/pdf_text_checks.py`, `tools/test_pdf_heading_normalisation.py`, `tools/validate_final_qa.py`, `tools/render_visual_qa.py`, `tools/generate_editorial_report.py` and `tools/generate_automated_test_results.py`. Eleven curriculum/final-QA documents were generated from the shared source, plus editorial, accessibility, automated-test, final-QA, CI-diagnosis, publication, teacher-publication, EPUBCheck and 20-lens reports. Both Student and Teacher DOCX/PDF/EPUB/HTML proofs and four visual contact sheets were regenerated.

The root `Master Speaking.docx`, `archive/`, the separate Grammar Student/Teacher root DOCX files and `dist/` outputs remain unchanged in this change set. Historical source-evidence documents (`docs/master-speaking-content-evidence.md`, `docs/listening-lesson-review.md`, `docs/master-unit-anchor-map.md`, `docs/master-speaking-listening-rights-register.md`) are retained with prominent historical-evidence notes; they quote the original manuscript and are not current course text.

---

## 7. Resources and claims still unverified

The sandbox permits outbound access to `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org` and `files.pythonhosted.org` only. A live request to `www.ted.com` failed with `SSL_ERROR_SYSCALL`. Therefore **no external playback, regional availability in Afghanistan, caption accuracy, transcript availability, transcript licensing, question-to-video alignment, or reuse permission was verified**. Linking to a public page is not permission to reproduce audio, video, stills or a proprietary transcript.

- Seven TED/TED-Ed publisher pages remain optional/unverified/not assessed; all video-dependent questions were retired.
- Third-party image rights, brand-name usage and embedded-font licensing remain unverified.
- The eight original offline passages and keys are verified **as repository text only**; classroom audibility, timing and question quality need human trial.
- Source records were checked through accessible publisher, PubMed, ERIC or institutional pages. This is a qualified teaching inventory, not a systematic review or senior subject-editor signoff. Van Boven & Gilovich 2003 remains search-snippet-level.
- No external CEFR certificate, TOEFL score prediction, external level validation, statistical parallel-form equivalence, rater-reliability coefficient or learner outcome claim is made.
- No full all-page print proof, physical print proof, screen-reader/device test, senior line edit or real learner pilot has been completed.

---

## 8. Human review required before release or a real-student pilot

1. **Senior ELT editor / curriculum reviewer:** full manuscript line edit, natural collocation, task sequencing, age/context appropriateness, workload and the 60% student-talk-time claim.
2. **Afghan-context reviewer:** cultural safety of relationships, marriage, money and personal-experience prompts; confirm fictional alternatives and grouping for a specific institution.
3. **Pronunciation / phonetics reviewer:** modeling notes, stress and intonation examples, intelligibility guidance; confirm no accent-imitation requirement.
4. **Assessment reviewer:** parallel Form A/B equivalence, rubric descriptors, boundary examples, moderation, rater training and a pilot reliability study.
5. **Rights and media reviewer:** open each optional link from the intended classroom network; confirm playback, captions, current content and written permissions before any reproduction; review all image, font and brand rights.
6. **Accessibility reviewer:** real-device EPUB and screen-reader testing, alt-text meaning, table reading order, color contrast, keyboard navigation and focus order.
7. **Production/print vendor:** inspect the final CI LibreOffice PDF on every page at print resolution; confirm bleed/binding/fonts, bookmarks and page-reference parity.
8. **Course leader:** placement sample, pacing, safeguarding, offline fallback plan and a small supervised pilot with recorded feedback before wider use.

---

## 9. Readiness decision

**Not ready for an unrestricted real-student pilot or final publication.** The repository now contains a coherent 48-session speaking curriculum, eight fully offline assessed listening routes, qualified research claims, parallel baseline/final forms, a cultural/no-disclosure review, non-blocking Grammar links, reproducible editorial and cross-format QA, official EPUBCheck conformance, representative visual contact sheets, and a fixed CI heading check. These are proof-stage achievements.

A **tightly supervised internal pilot using only the eight original offline passages** may be considered only after the human ELT, cultural, assessment, rights, accessibility and print gates above are closed. It must not be presented as a validated course, a certified CEFR level, a rights-cleared publication, or evidence of learning gains until that review and pilot are documented. No merge to `main`, release, sale, or public distribution has been authorised or performed.
