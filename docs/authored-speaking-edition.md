# Master Speaking — authored classroom edition

**Date:** 23 October 2026

## Educational aim

A speaking course should change what a learner can **do with another person**. This edition treats a lesson as a complete interaction cycle: understand a problem; choose meaningful language; speak without reading a script; listen and respond; repair what was unclear; reflect; and transfer the skill to a different situation. Long or complex wording has no value unless it communicates a useful meaning.

## Authored changes

- Eight integrated Student Book Speaking Studios, one per original unit, with distinct situations, role cards, challenge discussions, model conversations, one-minute presentations, peer review and real-world transfer.
- A matching eight-unit Master Speaking Teacher's Book with 32 session plans (24 consolidated core sessions + 8 assessed Studios), lesson outcomes, pre-teaching notes, 70-minute implementation plans, common mistakes, feedback, optional support and unscripted extension, plus parallel baseline/final forms, moderation guidance, a final performance record, the 40-original-lesson traceability map and the current six-criterion analytic descriptors.
- Eight original offline listening passages (Units 1–8) with four or five short-answer questions and verified author-written answer keys. They are the core assessed listening route and do **not** pretend to be copies or transcripts of the optional linked third-party recordings. Video-dependent questions and their eight third-party stills were retired in final QA.
- A cross-book optional grammar bridge covering all sixteen lessons of Grammar for Special Speaking. Grammar remains a tool for communication, not a separate student pathway.
- The outdated fixed-page printed contents is replaced with truthful thematic navigation; the PDF/EPUB retain curated topic navigation.
- Student and teacher deliverables regenerate from one shared original lesson source, and the release tests confirm all eight tasks, their placement, original-manuscript retention, publication metadata, links and A4 packaging.

## Classroom method

A single shared class moves from one first attempt to feedback and a second attempt. The teacher may offer an example sentence or a planning card, then withdraw support on the next attempt. Every learner should be able to contribute a meaningful response; no learner is labelled or assigned a different book. All personal/sensitive scenarios can be fictionalized.

**Assessment (2026 revision):** one six-criterion analytic rubric—fluency and coherence, vocabulary range and appropriateness, grammatical control, pronunciation and intelligibility, interaction and communication strategies, and task achievement—each with four observable performance levels. The earlier four-criterion shorthand has been retired so both books use the same scale. The final capstone is a ninety-second argument and two unscripted questions. Never score accent identity or memorized grammatical complexity as a proxy for communication.

## What final publication still requires

The automated checks are evidence for structural correctness only. The source manuscript remains much longer than the eight studios; a full independent line edit and proofread are still necessary. All three previously unresolved empty Word text boxes have now been factually described as decorative from their XML (no invented image descriptions), and the working proof has zero graphic objects without alt/title metadata. Third-party image and recording permissions, live playback and caption/transcript availability still require independent verification. Official EPUBCheck 5.4.0 checks the EPUB format in CI and locally; actual reader-device testing, all-page rendered proofing and real-classroom piloting still require separate evidence. Do not publish or sell the books as definitively error-free until these are signed off.

## How to rebuild

- `python tools/build_master_publication.py`
- `python tools/build_master_teacher_publication.py`
- `python tools/quality_audit_20.py`
- Grammar books remain in `build_spec/` and retain their own independent tests.
