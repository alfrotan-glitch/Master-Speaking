# Master Speaking — final implementation report

**Date:** 14 December 2026 · **Branch:** `arena/ebddfb28-master-speaking` (branched from `main` `1c161c0`) · **Status:** improved proof editions and validated source, **not a final publication release** · **Merge / publication authorisation:** not given and not performed.

This report completes the implementation requested after the committed pre-implementation audit (`docs/master-speaking-improvement-audit.md`, commit `bee09d2`). It states what was actually changed, what was generated, what was tested, what was visually inspected, what remains unverified, and whether the course is ready for real students. It does **not** convert a passing build into a claim of pedagogical effectiveness, copyright clearance, CEFR certification, or print approval.

---

## 1. What changed

### 1.1 Course architecture and learner profile

- Preserved the independent original `Master Speaking.docx` **unchanged** and all eight thematic units: Communication; Goals and Habits; Emotional Intelligence; Money and Happiness; Artificial Intelligence; Relationships; Globalization; English and Opportunity.
- Preserved and upgraded the eight existing Speaking Studios; their original titles, scenarios and authored lesson blocks remain in the Student Book.
- Added a defensible, non-certified level profile: **recommended entry B1+–B2, target solid independent B2 exit with selected C1-oriented stretch skills**, three progression bands (Bridge / Consolidate / Extend), prerequisite skills, placement and pacing guidance. The course is deliberately **not** labelled uniformly B2 or C1.
- Authored **9 measurable course completion outcomes**, **4 measurable outcomes per unit (32 total)**, a 12-ability speaking-function coverage map, and a ten-stage adaptable lesson architecture.
- Authored **5 sixty-minute lesson blueprints per unit**, with at least 60% learner talk time, and **40 full Teacher's Book lesson plans**: objective, timing, materials, preparation, step-by-step procedure, suggested teacher language, expected output, common difficulties, correction strategies, support/extension, assessment guidance and homework.
- Made Student Book and Teacher's Book share one data/render source so outcomes, tasks, rubric and feedback criteria cannot drift independently.

### 1.2 Practical pronunciation and measurable fluency

- Added **8 seven-part pronunciation workshops**: short explanation, examples, teacher modeling, controlled repetition, guided practice, communicative speaking application, and self-/peer feedback. Coverage includes word stress, sentence stress, intonation, thought groups/pausing, connected speech, linking, weak forms, clear articulation, intelligibility and natural rhythm. This is classroom practice, not a phonetics textbook.
- Added an **8-step fluency ladder** from 30-second to two-minute turns, with impromptu speaking, picture/situation description, follow-up questions, retelling/summarising, repeat-and-improve, pair simulations, short presentations and a final 90-second task with unscripted questions.
- Added **one substantial assessed speaking performance per unit** with observable criteria and explicit teacher feedback guidance.

### 1.3 Speaking Studios, interaction and cultural safety

- Every Studio now has a practical communication objective, realistic scenario, roles, useful expressions, preparation, measurable outcome, follow-up questions, feedback criteria, teacher guidance, weaker-learner support, stronger-learner extension, an **unscripted twist card** and reflection/homework.
- Studio instructions require clarification, negotiation, paraphrasing and spontaneous responses; prepared dialogue reading is not the assessed outcome.
- Rewrote disclosure-demanding prompts on family, marriage, money and personal experience to permit fictional, neutral or third-person examples. Added a shared **non-disclosure rule** to both books. Useful international perspectives and the original eight themes were retained.

### 1.4 Assessment and progression

- Replaced the legacy four-criterion /16 shorthand with **one six-criterion, four-level analytic rubric /24**: Fluency and coherence; Vocabulary range and appropriateness; Grammatical control; Pronunciation and intelligibility; Interaction and communication strategies; Task achievement.
- Added baseline, unit-level, mid-course and final assessments; a Student Progress Record; feedback guidance; rater-consistency guidance; and a final performance/teacher record.
- Rubric guidance explicitly prioritises intelligibility and effective communication, **not accent imitation**.

### 1.5 Teacher support and complementary resources

- Teacher's Book now contains course overview, pacing, placement, classroom management, 40 lesson plans, the full rubric, progress tracking, final assessment, pronunciation/fluency progression, listening delivery guidance, cultural guidance and a Grammar integration map.
- *Grammar for Special Speaking* remains a **separate 16-lesson complementary resource**. Each of its lessons is mapped once to a relevant Master Speaking unit with optional cross-references; it was not merged, duplicated or made a prerequisite.
- Listening inventory uses the required status vocabulary — **Verified · Needs replacement · Needs transcript · Needs permission review · Offline-ready** — and preserves eight original offline teacher-read passages with matched questions and answers.

### 1.6 Editorial, accessibility and technical publication fixes

- Applied documented spelling, grammar, terminology, heading, chapter-label and instruction edits; fixed recursive replacement defects found during development.
- Resolved the three previously unresolved empty Word text boxes with factual decorative descriptions derived from their XML. The final Student DOCX has **51 graphic objects and zero missing alt/title descriptions**; every EPUB `<img>` has an `alt` attribute.
- Replaced a legacy Word footer text box that LibreOffice rendered as an unrelated 1899 date with a clean, branded **live PAGE field** in both DOCX editions. Printed publisher addresses were added to the listening sections so non-clickable PDFs remain usable.
- Restored **24 EPUB illustrations** after detecting that Pandoc 3.9 dropped two. `pypandoc-binary` is pinned to **1.15 / Pandoc 3.6.1**, the tested version; older Pandoc 2.19.2, 3.5 and 3.6.1 all preserved 24 images when converting the tracked baseline DOCX. The wheel binary is now preferred over an unchecked system Pandoc.
- Added a documented PyMuPDF Story A4 PDF fallback when LibreOffice is unavailable, with page numbers, bookmarks and recorded engine in the build report. Fallback pagination is explicitly not claimed to match LibreOffice.
- Updated CI to run the new generated-output validator on the improvement branch and upload the new evidence documents.

---

## 2. Files changed

### New authored source / QA files

```
build_master/curriculum_framework.py
build_master/export_curriculum_docs.py
build_master/render_curriculum.py
build_master/speaking_enrichment.py
tools/publish_fallback.py
tools/requirements-qa.txt
tools/run_epubcheck.py
tools/validate_master_improvements.py
```

### Modified source / build / CI / documentation files

```
.github/workflows/master-speaking.yml
README.md
build_master/README.md
build_master/integrate_studios.py
build_spec/requirements.txt
docs/authored-speaking-edition.md
docs/repository-scope-and-release-gates.md
tools/build_master_publication.py
tools/build_master_teacher.py
tools/build_master_teacher_publication.py
tools/quality_audit_20.py
tools/validate_publication.py
```

### Generated curriculum, audit and validation documents

```
docs/master-speaking-assessment-rubric.md
docs/master-speaking-automated-validation.md
docs/master-speaking-epubcheck-results.md
docs/master-speaking-grammar-integration-map.md
docs/master-speaking-learning-outcomes.md
docs/master-speaking-listening-inventory.md
docs/master-speaking-pronunciation-fluency-map.md
docs/master-speaking-publication-audit.md       (regenerated)
docs/master-teacher-publication-audit.md        (regenerated)
docs/master-speaking-heading-inventory.md       (regenerated in place; unchanged)
docs/quality-audit-20-dimensions.md              (regenerated)
```

The already committed `docs/master-speaking-improvement-audit.md` is the pre-implementation baseline and is not overwritten.

### Regenerated Master Speaking proof editions

```
proof/Master Speaking (TOEFL House).docx
proof/Master Speaking (TOEFL House).pdf
proof/Master Speaking (TOEFL House).epub
proof/Master Speaking (TOEFL House).html
proof/Master Speaking — Teacher's Book (TOEFL House).docx
proof/Master Speaking — Teacher's Book (TOEFL House).pdf
proof/Master Speaking — Teacher's Book (TOEFL House).epub
proof/Master Speaking — Teacher's Book (TOEFL House).html
proof/visual-preview/README.md
proof/visual-preview/master-student-contact-sheet.jpg
proof/visual-preview/master-teacher-contact-sheet.jpg
```

Root `Master Speaking.docx`, `archive/`, and the separate Grammar Student/Teacher `dist/` outputs were **not rewritten**. The Grammar EPUBs were validated but remain separate complementary products.

---

## 3. Generated-output inspection

The local environment had no LibreOffice, system Pandoc, Java, EPUBCheck or system fonts. The actual repository build scripts were run with the documented portable fallbacks: pinned wheel Pandoc 3.6.1 for EPUB/HTML and PyMuPDF Story for A4 PDF.

| Edition | Verified generated-output facts |
|---|---|
| Student DOCX | 3,915 paragraphs, 117 tables, 4 A4 sections, TOEFL HOUSE metadata, 51 graphics with 0 missing alt/title, live page-number footer, 8 unit frameworks, 8 workshops, 8 fluency blocks, 8 assessed performances, 6 rubric criteria |
| Student PDF | 157 searchable A4 pages, 17 curated bookmarks, 24 rendered images, 43,653 extracted words, no blank pages, no text blocks outside page boundary, printed resource addresses and page-number footer |
| Student EPUB | EPUB 3.4, 24 embedded illustrations and 24 `<img>` tags with 24 `alt` attributes, `lang="en" xml:lang="en"`, 108 internal resources with 0 broken, 17 navigation entries (12 original topics + 5 course sections) |
| Student HTML | 7 distinct publisher resource hyperlinks, printed addresses for non-clickable copies, no broken internal anchors, no localhost/127.0.0.1 calls |
| Teacher DOCX | 1,638 paragraphs, 78 tables, 1 A4 section, 118 headings, 8 unit guides, 40 lesson plans, 8 offline passages with keys, full rubric and final record, live page-number footer |
| Teacher PDF | 92 searchable A4 pages, 29 curated bookmarks, no blank pages, no out-of-page text, printed resource addresses |
| Teacher EPUB/HTML | 28 navigation entries, valid internal links, declared language, course and assessment sections, no localhost/127.0.0.1 calls |

**Visual inspection performed:** two low-resolution contact sheets in `proof/visual-preview/` sample Student PDF pages 1, 2, 20, 23, 152, 157 and Teacher PDF pages 1, 11, 24, 90, 92. These show the original contents/foreword, course framework, unit roadmap table, pronunciation workshop, six-criterion rubric, listening status and printed URLs, Teacher level/placement guidance, assessment rubric, lesson plan, listening delivery and final record. Layout, heading hierarchy, table boundaries, footers and wrapped URLs were visually checked; no empty sampled page or clipped text was found. An automated bounding-box check found **zero out-of-page text blocks across all 249 PDF pages**.

**Visual inspection not performed:** every page at print resolution, LibreOffice-Writer pagination parity, bleed/crop marks, binding margin, paper/ink contrast, embedded-font licensing, and device-level EPUB rendering. These remain human/print-vendor gates.

---

## 4. Tests and validation results

All commands below were run against the regenerated outputs on 14 December 2026.

| Check | Result |
|---|---|
| `python build_master/curriculum_framework.py` | `CURRICULUM FRAMEWORK OK: 8 units, 5 lesson blueprints, 12 speaking functions, 9 course outcomes` |
| `python build_master/speaking_enrichment.py` | `SPEAKING ENRICHMENT OK: 8 workshops x 7 parts, 8 fluency steps, 8 studio upgrades, 6 rubric criteria` |
| `python build_master/render_curriculum.py` | `RENDER DATA OK` |
| `python tools/build_master_publication.py` | Exit 0; Student DOCX/PDF/EPUB/HTML generated; report records `pdf_engine: pymupdf-story (LibreOffice unavailable)`, `epub_embedded_images: 24`, `text_box_accessibility_recovery.unresolved: 0` |
| `python tools/build_master_teacher_publication.py` | Exit 0; Teacher DOCX/PDF/EPUB/HTML generated; 92 A4 pages, 29 curated bookmarks |
| `python build_spec/qa.py` | `RESULT: ALL QA GATES PASS` |
| `python tools/validate_publication.py` | `RESULT: all available structural and cross-format checks passed`; official EPUBCheck 5.4.0 now also runs through the optional PyPI wheel when no system executable exists |
| `python tools/quality_audit_20.py` | `PASS=4, BLOCKERS=0, REVIEW=16, MACHINE_FAILURES=0`; 108 internal EPUB resources checked, 0 broken, 8 external URLs |
| `python tools/run_epubcheck.py` | `EPUBCHECK_RESULT: PASS`; all four Master and Grammar EPUBs: `No errors or warnings detected`, `0 fatals / 0 errors / 0 warnings / 0 infos` under EPUB 3.4 rules |
| `python tools/validate_master_improvements.py` | `163 passed, 0 failed, 163 checks`; writes `docs/master-speaking-automated-validation.md` |
| `python tools/inspect_unit_anchors.py`, `audit_master_speaking.py`, `extract_listening_chapters.py`, `audit_master_content.py` | All exit 0; baseline structural/content inventories retained |

Development-time failures were found and fixed: an older build failed because LibreOffice was absent; three integration errors (`IndexError`, `ValueError`, table-cell `IndexError`); recursive editorial replacements; a 20-lens retention heuristic that misclassified intentional expansion; EPUBCheck filename encoding with em dashes; and the Pandoc 3.9 24→22 EPUB image regression. **No automated check is failing in the final suite.** The 16 `REVIEW` results in the twenty-lens audit are human expert-review gates, not machine failures.

---

## 5. Resources and claims still unverified

The sandbox permits outbound access to `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org` and `files.pythonhosted.org` only. A live request to `www.ted.com` failed with `SSL_ERROR_SYSCALL`. Therefore **no external playback, regional availability, caption accuracy, transcript availability, transcript licensing, question-to-video alignment, or reuse permission was verified**.

- Seven TED/TED-Ed publisher pages remain `Needs transcript` and `Needs permission review`; playback and question alignment are marked `NOT VERIFIED`. Linking to a public page is not permission to reproduce audio, video, stills or a proprietary transcript.
- One optional PubMed research link and all third-party image rights, brand-name usage and embedded-font licensing remain unverified.
- The eight original offline passages and answer keys are verified **as repository text only**; their classroom audibility, timing and question quality need human trial.
- No external CEFR certificate, TOEFL score prediction, external level validation, or qualified alignment review is claimed.
- The local PDF was produced by PyMuPDF Story fallback, not LibreOffice Writer. CI uses LibreOffice; its pagination and footer rendering have not been inspected on this branch yet.
- No full line edit, all-page visual proof, physical print proof, screen-reader/device test, rater-reliability study or learner outcome study has been completed.

Exact resource statuses, titles, links and required reviewer actions are in `docs/master-speaking-listening-inventory.md`.

---

## 6. Human review required before release or a real-student pilot

1. **Senior ELT editor / curriculum reviewer:** full manuscript line edit, task sequencing, age/context appropriateness, workload and 60% student-talk-time claim.
2. **Afghan-context reviewer:** cultural safety of relationships, marriage, money and personal-experience prompts; confirm fictional alternatives are sufficient and international perspectives remain respectful.
3. **Pronunciation / phonetics reviewer:** accuracy of modeling notes, stress and intonation examples, and intelligibility guidance; confirm no accent-imitation requirement.
4. **Assessment reviewer:** rubric descriptors, baseline/mid/final comparability, rater training and evidence recording; pilot scoring reliability.
5. **Rights and media reviewer:** open each link from the intended classroom network; confirm playback, captions and current content; verify each legacy answer key; obtain written permission before reproducing third-party media or transcripts; review all image rights.
6. **Accessibility reviewer:** screen-reader test of EPUB/HTML, alt-text meaning, table reading order, colour contrast, and keyboard navigation; update decorative labels if a human identifies semantic content.
7. **Production/print vendor:** generate the CI LibreOffice PDF, inspect every page at print resolution, confirm bleed/binding/fonts, and compare bookmarks and page references to the Teacher's Book.
8. **Course leader:** placement sample, pacing, safeguarding, offline fallback plan and a small supervised pilot with recorded feedback before any wider use.

---

## 7. Readiness decision

**Not ready for an unrestricted real-student pilot or final publication.** The repository now contains genuinely improved, aligned Student and Teacher books, generated DOCX/PDF/EPUB/HTML proofs, a coherent speaking curriculum, systematic pronunciation and fluency progression, a consistent assessment system, reproducible automated validation, official EPUBCheck conformance, and a sampled visual proof. These are proof-stage achievements.

A **tightly supervised internal pilot using only the eight original offline passages** could be considered after human ELT/cultural/assessment review, a full print/PDF proof and confirmation that no third-party media or unverified answer keys are required. It must not be presented as a validated course, a certified CEFR level, a rights-cleared publication, or evidence of learning gains until that review and pilot are documented. No merge to `main`, release, sale, or public distribution has been authorised or performed.
