# Master Speaking — accessibility and publication QA report

**Scope:** rebuilt Student and Teacher DOCX, PDF, EPUB and HTML. Generated from actual rendered PDFs and package metadata by `tools/render_visual_qa.py`.

**Renderer limitation:** local PDFs use the PyMuPDF Story fallback because this sandbox has no LibreOffice or system Pandoc. GitHub Actions renders with LibreOffice; its artifact can be inspected after a green run. Page counts therefore differ between environments. This is not a full print, device, screen-reader or WCAG certification.

## Rendered PDF metrics

| Book | Pages | A4 | Bookmarks | Blank pages | Clipped blocks | Significant overlap pairs | Image objects | Font names | Link annotations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Student | 159 | 159 | 21 | 0 | 0 | 0 | 16 | 8 | 0 |
| Teacher | 152 | 152 | 36 | 0 | 0 | 0 | 0 | 3 | 0 |

Significant overlap pairs are an advisory heuristic for text blocks occupying the same region; a human must inspect any reported pair on the rendered page. Clipped blocks and blank pages are build gates.

## DOCX structure and page references

| Book | Paragraphs | Tables | Sections | Margins (T/B/L/R in) | Live PAGE fields | Hard page references | Inline shapes |
|---|---:|---:|---:|---|---:|---:|---:|
| Student | 3639 | 110 | 4 | 0.5/0.5/0.5/0.5; 0.5/0.5/0.5/0.5; 0.5/0.5/0.5/0.5; 0.5/0.5/0.5/0.5 | 4 | 0 | 2 |
| Teacher | 2482 | 102 | 1 | 0.82/0.8/0.82/0.82 | 1 | 0 | 0 |

No hard-coded 'Page N' cross-references were found; live Word PAGE fields are used instead. Tables and images are counted; captions and decorative-role decisions still require human visual review.

## EPUB and HTML accessibility structure

| Book | EPUB XHTML | Images | Missing alt | Missing lang | dc:language=en | Nav links | HTML lang=en | HTML headings | HTML tables | HTML images missing alt |
|---|---:|---:|---:|---:|---|---:|---|---:|---:|---:|
| Student | 69 | 16 | 0 | 0 | yes | 23 | yes | 789 | 110 | 0 |
| Teacher | 44 | 0 | 0 | 0 | yes | 37 | yes | 295 | 102 | 0 |

Semantic Word headings, EPUB navigation, image alt text, declared language and HTML headings support screen-reader-friendly structure. They do not establish full WCAG conformance; test real devices, reading order, tables, links, captions and focus order.

## Visual preview

- Student: `proof/visual-preview/master-student-final-qa-contact-sheet.jpg` — pages 1, 15, 30, 44, 58, 73, 87, 102, 116, 130, 145, 159; 681x1368 px.
- Teacher: `proof/visual-preview/master-teacher-final-qa-contact-sheet.jpg` — pages 1, 15, 28, 42, 56, 70, 83, 97, 111, 125, 138, 152; 681x1368 px.

Representative contact sheets were generated for visual inspection; observations are recorded in the final implementation report. A complete all-page printer proof and device test remain human/external review requirements.

**Automated gate result:** PASS — no blank, clipped, metadata or page-reference blockers.
