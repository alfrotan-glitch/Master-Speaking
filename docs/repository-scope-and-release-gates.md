# Manuscript scope and publication-release gates

## Two different deliverables live in this repository

1. `Master Speaking.docx` is a distinct, approximately 6 MB legacy/original manuscript at the repository root. It is **not** rebuilt, proofread or validated by the `build_spec/` pipeline. Its editorial status must be established from a complete document inspection; no claim of completeness or quality is implied by the grammar book's checks.
2. `Grammar for Special Speaking` has a maintained, structured 16-lesson Student Book and companion Teacher's Book. `build_spec/` is the authoritative source; `dist/` holds the published output formats. These editions have 16 grammar-oriented speaking lessons, diagnostic, three cumulative reviews, final assessment and appendices.

Do **not** confuse these products or silently replace one with the other. The student-facing grammar edition serves a single shared classroom without proficiency labels inside activities. Differentiation stays in the teacher guidance.

## Release acceptance criteria

- **Source/content:** review every lesson for grammatical accuracy, natural spoken English, answer-key alternatives, communicative purpose, balanced teacher/learner speaking time and the distinction between rehearsal and spontaneous speaking.
- **Assessments:** no out-of-scope review questions, no answer leakage, complete coverage, stable instructions, genuinely observable criteria and baseline/final caveats.
- **Build:** regenerate both editions from source. All files in `dist/` must match that source; the root working DOCX files must match their distributed copies.
- **Formats:** run `python build_spec/qa.py` and `python tools/validate_publication.py` against the newly generated DOCX/PDF/EPUB files. Perform EPUBCheck separately when available. Do not represent custom ZIP validation as EPUBCheck.
- **Visual/accessibility proof:** inspect actual PDF and DOCX rendered pages, table breaks, TOC links, fonts, contrast and EPUB navigation; take a physical A4 print proof before commercial printing.
- **Human evidence:** record qualified teacher feedback, trial the activities with actual learners, correct observed problems and record a release decision. A passing automated test is not proof of learning effectiveness.
- **Legacy Master Speaking:** perform its own full-text, copyrighted-material, image-rights, structure, language, layout, assessment and format audit **before** calling that independent document complete.

## Reproducible workflow

After modifying `build_spec/`, run:

```bash
python -m pip install -r build_spec/requirements.txt
python tools/build_publication.py --all
python build_spec/qa.py
python tools/validate_publication.py
```

The editorial branch workflow also builds and checks the editions in a clean Linux runner, and commits the regenerated book files to the editorial branch if its validations pass. The published files must not be claimed updated until that commit exists.

## 2026 Master Speaking improvement status

A full pre-implementation audit of `Master Speaking.docx`, the eight units, studios, pronunciation clinics, listening resources, teacher companion, grammar resource, build scripts and tests is recorded in [master-speaking-improvement-audit.md](master-speaking-improvement-audit.md) as clearly labelled superseded historical evidence. The Student and Teacher editions now share an authored curriculum framework with measurable outcomes, eight pronunciation workshops, a fluency ladder, a six-criterion assessment system, parallel baseline/final forms and 32 session plans (24 consolidated core sessions + 8 assessed Studios). The [40-original-lesson traceability map](master-speaking-core-lesson-traceability.md) documents what was retained, merged, adapted or deliberately removed. Eight original offline passages are the core assessed listening route; third-party videos are optional/unverified/not assessed. Generated documentation, final-QA reports, validation results and the [final implementation report](master-speaking-final-implementation-report.md) are committed.

## Remaining limits

A documented structural audit, official EPUBCheck 5.4.0 conformance and passing automated validation are **not** an independent classroom trial, signed expert review, ISBN assignment, professional Word/physical print proof, live third-party media verification, caption/transcript licensing, or full line-by-line language signoff. These are release gates, not defects to conceal. No final release or merge to `main` has been authorised.
