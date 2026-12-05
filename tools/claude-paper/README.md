# Claude Paper typesetter

Turns a JSON description of an original AS Maths practice paper ("Claude Papers",
"Combination Papers") into PDFs laid out like a genuine OCR AS Level Mathematics A (H230)
question paper, mark scheme and Printed Answer Booklet, plus crop regions for the app.

The papers are for private revision. Covers carry the paper's own series name instead of a
date, and every page says "Written for private revision. Not an OCR publication." There is
no OCR name, logo, © line, barcode or candidate number anywhere.

## Files

| file | what |
|---|---|
| `schema.md` | the paper JSON schema and markup (read this first) |
| `typeset.js` | paper JSON -> `qp.pdf`, `ms.pdf`, `pab.pdf` (optional), `regions.json` |
| `build.py` | validates and builds every `claude-paper/source/*.json` into `app/pdf/` and `data/coverage.json` |
| `svgkit.py` | OCR-style diagrams as SVG strings (graphs, geometry, vectors, statistics, mechanics) |
| `preview.js` | renders SVGs to PNG to check figures |
| `assets.js` | shared fonts/KaTeX CSS and Playwright loader |

## Setup

```sh
cd tools/claude-paper && npm install          # katex + @fontsource/tinos + @fontsource/arimo
```

Playwright is used from the global install (`require('playwright')`; `chromium.launch()`).
Do not run `playwright install`. Fonts are bundled (Tinos = Times New Roman metrics, Arimo =
Arial metrics) and inlined into the page, so output does not depend on system fonts.

## Usage

```sh
python3 tools/claude-paper/build.py --check                 # validate all papers
python3 tools/claude-paper/build.py                         # typeset all -> app/pdf/p{n}-{slug}-qp.pdf / -ms.pdf, data/coverage.json
python3 tools/claude-paper/build.py --pab                   # also -pab.pdf (Printed Answer Booklets)
python3 tools/claude-paper/build.py claude-paper/source/_test.json --out /tmp/t   # one file, elsewhere

node tools/claude-paper/typeset.js claude-paper/source/_test.json /tmp/t --pab --html
node tools/claude-paper/preview.js fig.svg fig.png          # or: a.svg b.svg --sheet sheet.png
python3 tools/claude-paper/svgkit.py /tmp/demo              # writes demo figures of every kind
```

`build.py` refuses to write anything if validation fails (75 marks in total, or the paper's
`total_marks` for a short paper such as the supplement, which also sets `time`; mark-scheme codes
summing to each part's marks, consecutive question numbers, unique labels, `transfers` that
exist in `analysis/p*-*.json`). It only reads the real-paper analysis files.

## Writing a paper (what a writer must know)

* Write all mathematics in `$...$` (KaTeX). Variables italic, functions upright: `\ln`, `\sin`,
  `\mathrm{f}(x)`, `\d y`, `\e^{x}`. Units outside maths or with `\text{}`: `5 cm`, `$4.2\ms$`.
* Displayed equations (`$$...$$`) print left-aligned at the text indent, like OCR.
* A DR part: set `"dr": true` (or `tags.dr`). The typesetter prints the bold sentence
  "In this question you must show detailed reasoning." — never type it yourself. If every part
  of a question is DR, it is printed once at the question start. "Show that"/"Hence" are ordinary text.
* Marks `[n]` are placed automatically at the right of the last line (or on a new line when the
  last line is full). Don't type them.
* Text between parts ("A Junior member is chosen at random.") goes in the next part's `lead`.
* Figures: generate with `svgkit.py`, check with `preview.js`, paste the SVG string into
  `figure` (question level, part level, or `{"figure": ...}` inside a text flow). Figures print
  at their SVG size in points.
* Questions never split across pages: a question's opening stays with its first part, and parts
  are never broken. Each section starts on a new page. Keep any single part (with its figure)
  under ~700 pt tall.
* Mark scheme: one row per mark (`answer`, `mark`, `ao`, `guidance`); use `{"alt": "Alternative
  method"}` to start a grey alternative block. `DR` and `[n]` are added automatically. Codes
  before the first `alt` row must add up to the part's marks.
* H230 question papers have no answer space; answer space only exists in the PAB, sized by
  `answer_lines` (default max(6, 4.5 x marks), capped at one page) or `pab`.
* `transfers` must name real parts, e.g. `"p2-jun2024 10(a)"` (paper id = analysis file name).

## Layout (measured from H230/01 and H230/02, June 2024; checked on 2019-2025)

Question paper (A4 portrait, 595.3 x 841.9 pt; y from top):

| element | value |
|---|---|
| body / maths | Times New Roman 12 pt (Tinos), 14 pt leading; maths in Times italic (KaTeX, letters/digits remapped to Tinos) |
| question number | bold, x = 49.6 |
| question text, "(a)" label | x = 72.3 |
| text after "(a)" | x = 95.0 |
| "(i)" label | right-aligned at x = 106.3; text x = 117.6 |
| marks "[n]" | bold, right edge x = 545.7 |
| page number | bold, centred, top y = 35.1 |
| "Section A" / "Pure Mathematics" | bold centred, y = 58.8 / 72.8; first question y = 100.8 |
| first line on a page without heading | y = 59.0 |
| spacing | one blank line (14 pt) between paragraphs and parts, two (28 pt) between questions; END OF QUESTION PAPER 56 pt below the last line |
| footer | Arial 6 pt at y = 799: note at x = 49.6, "H230/0n <series>" centred; "Turn over" Times bold 11 pt, right edge 545.9, y = 793.8, on odd pages before the last question page |
| cover | Arial: series 20.5 pt bold at (95, 104), "AS Level Mathematics A" 16 pt bold (134), "H230/0n Title" 13.5 pt (162), "Time allowed" 11 pt bold (186); "You must have" rounded box 95-319 x 221-340; grey rounded "QP" square 389-461 x 239-311; INSTRUCTIONS/INFORMATION/ADVICE Arial 11/13 pt from y = 362.6 |
| page 2 | Formulae sheet (Binomial series, Differentiation from first principles, Standard deviation, The binomial distribution, Kinematics), headings bold at x = 49.6 |
| page count | padded with BLANK PAGE pages to a multiple of 4 |

Mark scheme: page 1 portrait cover (GCE / Mathematics A / H230/0n: title / AS Level / Mark
Scheme for <series>), page 2 portrait note, then landscape (841.9 x 595.3): running head Arial
bold 10 pt at y = 39 ("H230/0n" x = 62.5, "Mark Scheme" centred, series x = 649.4), page number
centred y = 545; "1. Annotations" and "Other abbreviations" tables (Arial 9 pt), "2. Subject
Specific Marking Instructions" (Arial 8 pt, copied from the real MS); then the tables: x 41.9 to
780.2, columns Question (3 x ~28 pt) | Answer 210.7 | Marks 53.7 | AO 38.7 | Guidance 351.4,
Times 11 pt, header row per question table (repeated on continuation pages), thick rule between
parts, `[n]` at the foot of each part's Marks cell, grey alternative-method blocks with a dashed rule.

Printed Answer Booklet: cover like the QP with "Printed Answer Booklet", "AB" square and candidate
boxes; answer pages are one ruled box (x 49-545, label column to 98, label right edge 92, 22.7 pt
rules, top y = 65, or 94.5 under a section heading, bottom 768); leftover lines at a page end go to
the part above; a section ending early gets "DO NOT WRITE IN THIS SPACE"; then "EXTRA ANSWER SPACE"
pages (at least two, total a multiple of 4).

`CAL` in `typeset.js` holds the measured offset between CSS line boxes and pdftotext glyph boxes
(`times12` 2.2 pt), checked by comparing ink positions with the real paper at 144 dpi (within 0.5 pt).

## How it works

`typeset.js` renders every block (question opening, part, MS row) into HTML at its final column
width in Chromium, places the `[n]` marks, measures heights, then paginates in Node (keep-with-next
chains: opening + first part; MS header + first part rows; MS parts may break between rows only if
taller than a page; a page that starts mid-question reserves the repeated header row, and every
table ends by y = 531, as on the real June 2024 mark schemes, 14 pt above the page number), writes absolutely positioned A4 pages, prints with `page.pdf()` (named
`@page` sizes give portrait + landscape in one MS) and derives the regions from the placements.
