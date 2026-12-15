# TOEFL HOUSE — Speaking Book Library

> **Speak with purpose. Practise with evidence. Build confidence through real communication.**

This repository houses **two separate but complementary English-speaking coursebooks**. The original **Master Speaking** develops communication, listening, reading-to-speak, discussion, pronunciation, and presentation skills. **Grammar for Special Speaking** is a separate 16-lesson grammar-in-conversation course with Student and Teacher editions. Each has its own production and quality checks.

## Master Speaking — original coursebook

The independent original `Master Speaking.docx` is preserved unchanged. The revised, classroom-focused **Student Book** now incorporates eight original, real-life Speaking Studios within their corresponding units, with partner role-plays, usable expressions, sample interactions, mini-presentations, reflection, and a final speaking performance. The eight-unit **Teacher's Book** is authored from the same lesson data, so objectives, tasks and assessment guidance stay aligned.

**Corrected 2026 curriculum edition.** Both volumes now share one authored pedagogical source in `build_master/delivery_model.py`, `build_master/curriculum_framework.py`, `build_master/speaking_enrichment.py`, `build_master/final_curriculum.py` and `build_master/render_curriculum.py`:

- the course leader's corrected institutional model: **2 months / 8 teaching weeks / 4 sessions per week / 32 sessions x 70 minutes = 2,240 minutes = 37 hours and 20 minutes / 24 consolidated core sessions + 8 integrated Speaking Studios**; Month 1 = Weeks 1–4 / Units 1–4 / Sessions 1–16, Month 2 = Weeks 5–8 / Units 5–8 / Sessions 17–32; Days 1–3 core sessions, Day 4 assessed Studio;
- an evidence-based B1+–B2 entry / B2 exit profile with three progression bands, prerequisite skills, placement and pacing guidance (no unsupported blanket CEFR label);
- course completion outcomes and four measurable speaking outcomes per unit, plus a twelve-ability coverage map;
- four 70-minute sessions per unit and **32 complete Teacher's Book plans** with eight timed stages, explicit per-stage active learner-talk minutes, objective, materials, preparation, step-by-step procedure, suggested teacher language, expected output, difficulties, correction, differentiation, assessment and homework; every session totals 70 minutes and at least 42 minutes (60%) of learner talk;
- eight seven-part practical pronunciation workshops covering word/sentence stress, intonation, thought groups, connected speech, linking, weak forms, clear articulation, intelligibility and rhythm;
- a measurable 30-second → two-minute fluency ladder with impromptu speaking, retelling, picture/situation description, follow-up questions, repeat-and-improve, pair simulations and one assessed performance per unit;
- upgraded Speaking Studios with preparation time, follow-up questions, feedback criteria, unscripted twist cards, support/extension and teacher guidance;
- one six-criterion analytic rubric, baseline/unit/mid-course/final assessments, a Student Progress Record and teacher feedback/rater guidance;
- a separate complementary *Grammar for Special Speaking* course and its optional 16-lesson integration map, which adds no Master Speaking sessions; a listening-resource verification inventory with honest statuses, culturally safe alternatives for disclosure-demanding prompts, and factual alt text for all three previously unresolved empty Word text boxes.

**Master Speaking — Student Book (expanded classroom proof)**

- [A4 PDF](proof/Master%20Speaking%20%28TOEFL%20House%29.pdf)
- [EPUB3 ebook](proof/Master%20Speaking%20%28TOEFL%20House%29.epub)
- [Editable Word](proof/Master%20Speaking%20%28TOEFL%20House%29.docx)
- [Browser/print HTML](proof/Master%20Speaking%20%28TOEFL%20House%29.html)

**Master Speaking — Teacher's Book (new eight-unit companion)**

- [A4 PDF](proof/Master%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.pdf)
- [EPUB3 ebook](proof/Master%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.epub)
- [Editable Word](proof/Master%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.docx)
- [Browser HTML](proof/Master%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.html)

For classes without reliable internet, Units 2–8 now contain **seven separate, original teacher-read listening options with their own student questions and teacher answer keys**, alongside the original Unit 1 listening passage. The seven existing externally hosted video resources remain optional: they are linked, not redistributed. Teacher-book tasks make an optional connection to the sixteen *Grammar for Special Speaking* lessons without dividing learners into separate labelled groups.

See the [improvement audit](docs/master-speaking-improvement-audit.md), [course and unit outcomes](docs/master-speaking-learning-outcomes.md), [speaking assessment rubric](docs/master-speaking-assessment-rubric.md), [pronunciation and fluency map](docs/master-speaking-pronunciation-fluency-map.md), [grammar integration map](docs/master-speaking-grammar-integration-map.md), [listening-resource inventory](docs/master-speaking-listening-inventory.md), [final implementation report](docs/master-speaking-final-implementation-report.md), [Master Speaking publication audit](docs/master-speaking-publication-audit.md), [Teacher edition audit](docs/master-teacher-publication-audit.md), [twenty-lens quality audit](docs/quality-audit-20-dimensions.md), [automated validation results](docs/master-speaking-automated-validation.md), and [production instructions](build_master/README.md). These are reproducibly built **publication proofs**, not evidence of a finished classroom trial, physical print proof, full editorial signoff, live third-party media availability, or content rights clearance.

## Grammar for Special Speaking — Student and Teacher Books

> **Learn the grammar. Use it in conversation. Make it part of your speech.**

A dedicated grammar-speaking resource for one shared classroom, using core practice and optional stretch challenges without dividing students into labelled proficiency groups. The maintained lesson and assessment data in `build_spec/` generate editable DOCX, A4 PDF, HTML and reflowable EPUB for both volumes.

## Generated book editions

**Student Book — Grammar for Special Speaking**

- [PDF — print and digital reading](dist/Grammar%20for%20Special%20Speaking%20%28TOEFL%20House%29.pdf)
- [EPUB — reflowable ebook](dist/Grammar%20for%20Special%20Speaking%20%28TOEFL%20House%29.epub)
- [DOCX — editable Word manuscript](dist/Grammar%20for%20Special%20Speaking%20%28TOEFL%20House%29.docx)
- [HTML — browser/print fallback with in-page navigation](dist/Grammar%20for%20Special%20Speaking%20%28TOEFL%20House%29.html)

**Teacher's Book — Grammar for Special Speaking — Teacher's Book**

- [PDF — print and digital reading](dist/Grammar%20for%20Special%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.pdf)
- [EPUB — reflowable ebook](dist/Grammar%20for%20Special%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.epub)
- [DOCX — editable Word manuscript](dist/Grammar%20for%20Special%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.docx)
- [HTML — browser/print fallback with in-page navigation](dist/Grammar%20for%20Special%20Speaking%20%E2%80%94%20Teacher%27s%20Book%20%28TOEFL%20House%29.html)

The root-level `.docx` files remain the generated working manuscripts. The copies in `dist/` are the distribution files.

## Rebuild from a clean checkout

Requirements: Python 3.10 or newer, pip, and the system DejaVu Sans fonts (the `fonts-dejavu-core` package on Debian/Ubuntu). Install the font dependency with `sudo apt install fonts-dejavu-core`; the PDF embeds these Unicode-capable fonts. No Word installation is required to build the files. LibreOffice Writer and Pandoc are the preferred PDF/EPUB/HTML engines; portable Python fallbacks are documented below. For official EPUBCheck locally, also install `tools/requirements-qa.txt`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r build_spec/requirements.txt
.venv/bin/python tools/build_publication.py --all
```

`--all` rebuilds both DOCX manuscripts from `build_spec/`, copies them into `dist/`, creates both HTML editions, then generates the PDFs and EPUBs. Direct build commands are also available:

```bash
.venv/bin/python build_spec/build.py              # Student Book DOCX
.venv/bin/python build_spec/build_teacher.py       # Teacher's Book DOCX
.venv/bin/python tools/build_html.py              # Both HTML editions
.venv/bin/python tools/build_publication.py       # Both PDF + EPUB editions
```

## Quality checks

```bash
.venv/bin/python build_spec/qa.py
.venv/bin/python tools/validate_publication.py
.venv/bin/python tools/quality_audit_20.py
.venv/bin/python tools/validate_master_improvements.py
.venv/bin/python tools/test_pdf_heading_normalisation.py
.venv/bin/python tools/validate_final_qa.py
.venv/bin/python tools/validate_delivery_model.py
.venv/bin/python tools/render_visual_qa.py
.venv/bin/python tools/generate_editorial_report.py
.venv/bin/python tools/generate_automated_test_results.py   # complete local suite + report
.venv/bin/python -m pip install -r tools/requirements-qa.txt   # official EPUBCheck + portable JRE
.venv/bin/python tools/run_epubcheck.py
```

`validate_master_improvements.py` inspects the **generated** Student and Teacher DOCX, PDF, EPUB and HTML editions: curriculum coverage, 32 complete 70-minute session plans (24 consolidated core sessions + 8 assessed Studios), the 40-original-lesson traceability map, book alignment, the six-criterion rubric, accessibility metadata, A4 PDF text and bookmarks, EPUB XML/navigation/links/alt attributes, HTML anchors, resource links and honest listening statuses. It writes `docs/master-speaking-automated-validation.md`. `validate_delivery_model.py` verifies the exact 32-session calendar, 70-minute duration, 37-hour-20-minute total, all 32 stage-timed plans, ≥42 minutes of learner talk in every session, assessment events and the absence of retired delivery claims across source, docs and all four formats. `test_validate_delivery_model.py` regression-tests those gates against the superseded model. `validate_final_qa.py` adds cross-format checks for the final-QA sections, parallel forms, qualified claims, offline keys, cultural review, grammar links, student-talk-time audit and report residuals. `test_pdf_heading_normalisation.py` regression-tests the LibreOffice wrapped-heading CI defect. `run_epubcheck.py` runs the official W3C EPUBCheck 5.4.0 jar on all four EPUBs using a portable JRE and writes `docs/master-speaking-epubcheck-results.md`. `generate_automated_test_results.py` rebuilds both books and records the complete local suite in `docs/master-speaking-automated-test-results.md`.

The source QA checks syllabus titles, all 16 lesson frameworks, pathways, practice/answer-key counts, assessment order and scope, the final-assessment matrix, known grammar regressions, DOCX headings, A4 layout, Lesson 1's approved revision (three core rule groups, 5+4 practice), Pair Speaking vs Real Talk separation, and heading-to-content flow. The publication validator checks **both the Student Book and Teacher's Book** independently for DOCX structure, searchable A4 PDF text and bookmarks, EPUB XML/package/navigation/local links, and required-section consistency across formats.

The DOCX files have native, updateable Word contents fields and live page-number fields; compatible Word processors are asked to refresh fields on open. If the contents has not refreshed, select it and choose **Update Field / Update entire table**. The EPUBs are checked with XML/package/link validation, EbookLib parsing, and—on GitHub Actions—official **W3C EPUBCheck 5.4.0** across all four ebook editions. A successful EPUBCheck run establishes technical EPUB conformance, not a guarantee of readability on every device or independent editorial approval. Both PDFs were structurally checked and rendered for visual inspection at the beginning, contents, diagnostic/baseline, a lesson, a review test, the final assessment/rubric, and the answer-key/end pages. DOCX structures were checked, but rendered DOCX pages still need inspection in Word or LibreOffice. No Word/LibreOffice was available in this environment, so rendered-page inspection was performed via the PDF and HTML renderings.

## Book structure

- Student Book front matter including a copyright/publication page, introduction, use guidance, copyright disclaimer, contents, and baseline diagnostic with matched speaking sample
- **16 lessons** in eight thematic Parts, each retaining the functional eight-part lesson framework (Speaking Hook · Simple Rule · See the Difference · Practice the Pattern · Pair Speaking · Advanced Upgrade · Real Talk Challenge · Review / Self-Check), with expected speaking output, planning guidance, model responses and return-to-rule links
- One shared classroom sequence in each lesson: build the pattern, then stretch the answer when ready; no learner-level labels in the Student Book
- Three cumulative review tests (Lessons 1–4, 1–8, and 1–12)
- Final assessment: 30 written items, an item-level coverage matrix, and a matched speaking interaction/rubric
- Five appendices, including the complete answer key
- Separate Grammar Teacher's Book: front matter, course overview, teaching principles, pacing/feedback guidance, 16 lesson guides with objectives, materials, timing (every Grammar lesson totals 60 minutes and matches that separate course's pacing guidance), step-by-step procedures for all eight functions, answer keys with explanatory notes, model exchanges, assessment guidance for open-ended tasks, differentiation, common-error notes, shorter-session (45-minute) adaptations, and review/consolidation guidance — plus an assessment-guidance section covering the diagnostic, three review-test and final-assessment keys, acceptable alternatives, and a model final speaking response

See [the assessment coverage matrix](docs/final-assessment-coverage.md) and [editorial audit and issue log](docs/editorial-audit.md).

## Editorial and external-validation status

The Student Book and Teacher's Book were produced from shared, reproducible sources and checked with automated regression gates, structural publication validation, and a documented editorial audit. This is **not** a claim of independent expert approval, classroom testing, proven learning gains, third-party content rights, or final print approval. EPUBCheck conformance is reported separately by the build logs. Qualified teacher review and a real learner pilot remain pending; blank instruments are provided at [`docs/teacher-review-checklist.md`](docs/teacher-review-checklist.md) and [`docs/pilot-feedback-form.md`](docs/pilot-feedback-form.md).

## Source-of-truth and release safeguards

The editable `build_spec/` content is the source of truth for **Grammar for Special Speaking** (Student and Teacher editions); changing a source file alone does **not** update previously exported books. The editorial branch includes an automated rebuild that regenerates the distribution formats, runs source QA, and validates the generated DOCX/PDF/EPUB files before committing new exports. A pull request must not be described as publication-ready until the generated files and validation have actually passed.

The separate `Master Speaking.docx` source has its **own** read-only manuscript audit and proof-publication pipeline in `tools/audit_master_speaking.py` and `tools/build_master_publication.py`. Grammar-book QA does not validate this original speaking manuscript, and successful conversion does not replace line-by-line language editing, image rights clearance, accessibility review, media verification or a physical print proof. See [scope and release gates](docs/repository-scope-and-release-gates.md).

## Evidence-led quality assessment (20 lenses)

A source-aware, reproducible [20-dimension audit](docs/quality-audit-20-dimensions.md) checks both book projects and distinguishes verified structural invariants from issues needing independent educational, editorial, accessibility, rights and print review. The [review protocol](docs/quality-protocol-20-dimensions.md) intentionally **does not assign perfect scores without evidence**.

## Master Speaking listening resources and teacher companion

The **Master Speaking** working edition uses an original teacher-read passage as the core assessed listening route in **all eight units**; all eight scripts, short-answer questions and complete keys are in `build_master/offline_listening.py`, the Teacher's Book and `docs/master-speaking-listening-audit.md`. The optional *Listening and Video Resource Index* retains seven original-publisher TED/TED-Ed links for Units 2–8. Those pages are marked **Optional / Unverified / Not assessed**: playback, regional availability, captions, transcript accuracy and reuse permission are not verified, and no question, score or progression decision depends on them. [Read the source-matching and rights register](docs/master-speaking-listening-rights-register.md). The videos are linked, **not copied or redistributed**.

The [content-evidence inventory](docs/master-speaking-content-evidence.md) and [complete listening question review](docs/listening-lesson-review.md) make specific language edits, missing sources and dated statements auditable. Both publications are still labelled proof or unapproved where independent print, pedagogy and licensing signoffs are absent.

### Building Master Speaking from the authoritative sources

```bash
python tools/build_master_publication.py          # Student DOCX/PDF/EPUB/HTML + curriculum/QA docs
python tools/build_master_teacher_publication.py  # Teacher DOCX/PDF/EPUB/HTML
python tools/generate_automated_test_results.py    # full reproducible local suite
```

The original manuscript is not overwritten. `build_master/speaking_studios.py` supplies the eight speaking studios, `build_master/offline_listening.py` supplies eight original no-internet listening passages, and `build_master/curriculum_framework.py`, `speaking_enrichment.py`, `final_curriculum.py`, `final_editorial_pass.py` and `render_curriculum.py` supply the outcomes, workshops, fluency ladder, assessments, parallel forms, source/claim audit, cultural review and 32 session plans. The publisher saves the working copies to `proof/` and regenerates twelve curriculum/final-QA documents—including `docs/master-speaking-core-lesson-traceability.md`—plus the publication and validation reports under `docs/`.

**Publisher portability.** CI uses LibreOffice Writer for A4 PDF and the pinned `pypandoc-binary==1.15` wheel (Pandoc 3.6.1) for EPUB/HTML. That version is preferred because Pandoc 3.9 dropped two of the 24 then-convertible source illustrations in testing. Final QA intentionally retired eight third-party video stills together with their unverified video-dependent questions; all **16 remaining source illustrations** are preserved by Pandoc 3.6.1. Set `MASTER_SPEAKING_USE_SYSTEM_PANDOC=1` only after checking a system Pandoc for image fidelity. When LibreOffice is unavailable, `tools/publish_fallback.py` renders a searchable A4 PDF with PyMuPDF Story (bookmarks and page numbers included). The fallback PDF's pagination differs from LibreOffice's; the build report records the engine used. Both paths produce the same DOCX source content and are validated independently.
