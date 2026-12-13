# AS Maths revision tool: OCR A (H230)

A private revision tool for OCR AS Level Mathematics A (H230), built by following `docs/BUILD-BRIEF.md`.

## The exam
| Paper | Content | Marks | Time |
|---|---|---|---|
| H230/01 (Paper 1) | Pure Mathematics and Statistics | 75 | 1 h 30 |
| H230/02 (Paper 2) | Pure Mathematics and Mechanics | 75 | 1 h 30 |

## What's here
```
past-papers/ocr-a-h230/
  paper-1-pure-statistics/   p1-{session}-qp.pdf  -ms.pdf  -ab.pdf (printed answer book)  p1-specimen-qpms.pdf
  paper-2-pure-mechanics/    p2-…
  examiners-reports/         p{n}-{session}-er.pdf
  model-answers-pmt/         worked solutions written by Physics & Maths Tutor (not OCR)
past-papers/old-spec/        pre-2017 AS units (C1, C2, M1, S1): OCR papers plus Solomon and Delphis practice papers
past-papers/MANIFEST.json    the source URL of every file
grade-boundaries/            OCR boundary documents; h230.json holds the H230 rows
resources/                   formulae booklet, Large Data Set, OCR guides
spec/                        specification (put yours here too)
textbook/                    put your textbook here (see its README)
analysis/  app/  tools/  docs/
```

## Sessions
| Session | Paper 1 | Paper 2 | Examiners' reports |
|---|---|---|---|
| Specimen (SAM) | QP + MS | QP + MS | none |
| June 2018 | QP, MS | QP, MS | both |
| June 2019 | QP (+ erratum), MS | QP, MS | both |
| November 2020 | QP, MS | QP, MS | both |
| November 2021 | QP, MS | QP, MS | none published |
| June 2022 | QP, MS | QP, MS | both |
| June 2023 | QP, MS | QP, MS | both |
| June 2024 | QP, MS | QP, MS | both |
| June 2025 | QP, MS | QP, MS | both |
| June 2026 | QP, MS (third-party copy) | QP, MS (third-party copy) | not yet |

There were no AS exams in June 2020 or June 2021 (cancelled because of COVID-19).
The June 2026 papers are not yet on OCR's public site. Both come from exampaperspractice.co.uk, re-exported through Canva.
Checks: Paper 1 is dated Thursday 14 May 2026 and Paper 2 Friday 22 May 2026, matching OCR's official June 2026 timetable;
both are H230, 75 marks, with mark schemes. Paper 2's answers (circle (x − 4)² + (y + 2)² = 29, 34.8 m in the last question)
match a student's Reddit post from 24 May 2026. No student post with Paper 1 answers was found.
June 2026 boundaries per paper (A): Paper 1 56/75, Paper 2 53/75, overall 109/150.

To re-download everything: `python3 -I tools/download.py`. To rebuild the boundaries file: `python3 -I tools/grade_boundaries.py`.

Private use only.
