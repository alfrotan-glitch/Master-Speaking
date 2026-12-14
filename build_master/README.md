# Master Speaking publication workflow

The **independent** root manuscript, \`Master Speaking.docx\`, is the source of truth for this publication experiment. It is a different book from the separately maintained 16-lesson \`Grammar for Special Speaking\` publication.

Run \`python tools/build_master_publication.py\` with LibreOffice Writer and Pandoc installed and the dependencies in \`build_spec/requirements.txt\`. This creates an editable metadata-corrected Word copy, A4 PDF, reflowable EPUB3 and self-contained HTML in \`proof/\`; it **does not edit the original**.

When LibreOffice is unavailable, \`tools/publish_fallback.py\` renders the A4 PDF with PyMuPDF Story. The pinned \`pypandoc-binary==1.15\` wheel (Pandoc 3.6.1) is the preferred EPUB/HTML engine even when system Pandoc exists; override with \`MASTER_SPEAKING_USE_SYSTEM_PANDOC=1\` only after an image-fidelity check. The PDF fallback is recorded in the generated publication audit. Pandoc 3.9 is avoided because it drops two images from this manuscript's EPUB.

The pipeline checks file integrity, document length, A4 PDF pages, EPUB package structure, and basic text preservation, and writes \`docs/master-speaking-publication-audit.md\`. All files in \`proof/\` are **proofs, not approved final releases**. Before publishing or selling the manuscript, visually proof every page, test the ebook in multiple readers, inspect image/alt-text fidelity and table pagination, confirm copyright permissions, verify all listening assets and links, and complete an expert content and teacher review. Do not equate a successful conversion with correct educational content or rights clearance.

## Curriculum source files

The improved course is authored in `curriculum_framework.py` (level, outcomes, lesson architecture), `speaking_enrichment.py` (pronunciation, fluency, studios, assessment, grammar and listening maps) and `render_curriculum.py` (shared layout for both books). `export_curriculum_docs.py` generates five documents in `docs/` from that same data. `integrate_studios.py` inserts the unit frameworks, studio upgrades, workshops and fluency blocks into the Student Book; `tools/build_master_teacher.py` renders the aligned Teacher's Book.

## Twenty-angle release audit

Run `python tools/quality_audit_20.py` after generating the Master Speaking proofs and the Student/Teacher grammar books. Its evidence report is in [docs/quality-audit-20-dimensions.md](../docs/quality-audit-20-dimensions.md). Also run `python tools/validate_master_improvements.py` for the full generated-output validation and `python tools/run_epubcheck.py` for official EPUB conformance. A clean structural run does not certify the human-reviewed criteria or close copyright, classroom/pilot, print-proof, and listening/media gates.
