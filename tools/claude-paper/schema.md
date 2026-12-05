# Claude Paper JSON schema

One file per paper in `claude-paper/source/<name>.json` (files starting with `_` are tests:
typeset on request, never added to `data/coverage.json`). `typeset.js` turns it into a
question paper, mark scheme, optional Printed Answer Booklet and `regions.json`; `build.py`
validates it and builds everything.

## Paper

```json
{
  "paper": 1,                          // 1 = H230/01 Pure + Statistics, 2 = H230/02 Pure + Mechanics
  "slug": "claude",                    // id becomes "p1-claude"; PDFs app/pdf/p1-claude-qp.pdf / -ms.pdf
  "series": "Claude Paper",            // printed on the cover, MS cover, running heads and footers
                                       // e.g. "Combination Paper A" (slug "combo-a")
  "title": "Pure Mathematics and Statistics",   // or "Pure Mathematics and Mechanics"
  "total_marks": 45,                   // optional, short papers only (default 75)
  "time": "50 minutes",                // optional, short papers only (default "1 hour 30 minutes")
  "sections": [ Section, Section ]
}
```

Total of all part marks must be **75** and the time allowed is 1 hour 30 minutes, as in a real
H230 paper. A short paper (for example a supplement that fills coverage gaps) sets `total_marks`
(the part marks must add up to it) and `time`; both are printed on the covers of the question paper and the Printed Answer Booklet ("Time
allowed" and the INFORMATION line) and copied into `data/coverage.json`. The
formulae sheet (page 2) is the full H230 sheet in every paper, so it needs no option. A short
paper may use three sections, `A` Pure Mathematics, `B` Statistics, `C` Mechanics.

## Section

```json
{ "name": "A", "heading": "Pure Mathematics", "questions": [ Question, ... ] }
```

Use `A` / `Pure Mathematics` then `B` / `Statistics` (paper 1) or `B` / `Mechanics` (paper 2).
Each section starts on a new page, as in real H230 papers.

## Question

```json
{
  "n": 3,                       // numbered 1, 2, 3 ... consecutively across both sections
  "stem": Flow,                 // optional opening text at the question indent
  "figure": Figure,             // optional, printed after the stem
  "dr": false,                  // optional: print the DR sentence once for the whole question
  "parts": [ Part | Group, ... ]
}
```

A question with no lettered parts has a single part with `"q": "3"` (no label).

## Part (a leaf: has marks)

```json
{
  "q": "3(b)",                  // unique label: "3", "3(a)", "3(a)(i)"  (region / app label)
  "label": "(b)",               // optional; derived from q
  "lead": Flow,                 // optional text BEFORE the part label, at the question indent
                                //   (e.g. "Two members are chosen at random."); kept with the part
  "text": Flow,                 // the part itself, after "(b)"
  "figure": Figure,             // optional, after the text
  "marks": 3,
  "dr": false,                  // optional; tags.dr also counts.  Prints
                                //   "In this question you must show detailed reasoning." (bold)
                                //   before the text; if every part of a question is DR it is
                                //   printed once at question level, exactly as OCR does.
  "answer_lines": 6,            // optional PAB lines (default max(6, round(4.5 x marks)), at most a page)
  "pab": { "lines": 12, "text": Flow, "figure": Figure },   // optional richer PAB space
  "ms": [ MSRow, ... ],
  "answer": "final answer (markup)",
  "working": ["full worked solution, one step per line (markup)"],
  "trap": "the most likely wrong turn",
  "transfers": ["p1-jun2024 3(b)"],       // real parts this one transfers from: "<paper-id> <q>"
                                          //   must exist in analysis/<paper-id>.json
  "tags": {
    "type": "solve", "command_word": "Determine", "spec": ["1.06f"],
    "moves": ["logs"], "skills": [], "knowledge": [], "template": null,
    "difficulty": 2,            // 1-3
    "dr": false, "exact": false, "hence": false, "lds": false,
    "scaffolded": true, "steps": 2
  },
  "decode": null                // free-form (e.g. how to read the question); copied to coverage
}
```

## Group (a lettered part with roman sub-parts)

```json
{
  "q": "4(b)", "label": "(b)",
  "lead": Flow,                 // optional, at the question indent
  "text": Flow,                 // optional stem of (b); if empty, "(b)" sits on the same line as "(i)"
  "figure": Figure,
  "parts": [ Part "4(b)(i)", Part "4(b)(ii)" ]   // one level only
}
```

Groups get their own region unit (`4(b)`) covering all their sub-parts.

## Mark scheme rows

```json
{ "answer": Flow, "mark": "M1", "ao": "1.1a", "guidance": Flow }
{ "alt": "Alternative method" }            // starts a grey "Alternative method" block for this part
```

* One row per mark line; codes print bold in the Marks column. Several codes in one row are fine
  (`"M1A1"`, `"B1B1"`, `"A1FT"`, `"M1dep*"`, `"M1*"`); AO may list several (`"1.1 2.2a"`).
  Rows with an empty `mark` are allowed (extra answer lines or guidance).
* Validation: the codes **before the first `alt` row** must sum to `marks`
  (`M`, `A`, `B`, `E` followed by a number: `B2` = 2, `M1A1` = 2). Each alternative block should
  also sum to `marks` (warning).
* `DR` is printed automatically at the top of the answer column for DR parts, and `[n]` at the bottom
  of the Marks column. Put `SC`, `isw`, `oe`, `cao`, `www`, `awrt`, `AG`, `BC`, `soi` in the answer or
  guidance text, as OCR does.

## Flow (markup)

A string, or an array of strings and block objects.

* `$...$` inline maths, `$$...$$` displayed maths (KaTeX, rendered left-aligned at the text indent,
  as OCR prints displayed equations). Write all variables in maths: `$x$`, `$P$`.
* Blank line = new paragraph (OCR leaves one blank line). Single newline = line break.
* Lines starting `• ` or `- ` become OCR bullets.
* `**bold**` (e.g. `**two**`, `**not**`); simple HTML such as `<i>`, `<sup>`, `<br>` passes through.
* Block objects:
  * `{"table": {"rows": [["", "Beginner", "Advanced"], ["Junior", "35", "5"]], "header_rows": 1,
    "header_cols": 0, "bold_header": false, "widths": [60, 80, 80], "cell_align": "center",
    "first_col_align": "left", "align": "left"}}` — boxed table, cells are markup; a cell may be
    `{"t": "...", "colspan": 2, "bold": true, "align": "left"}` (`null` cells are skipped).
  * `{"figure": Figure}` — a figure inside the text flow (e.g. between lead text and the part).
  * `{"display": "TeX"}`, `{"bullets": ["...", "..."]}`, `{"space": 20}` (points), `{"html": "..."}`.

KaTeX macros: `\d` (upright d), `\e`, `\iv \jv \kv` (bold i j k), `\P`, `\E`, `\Var`, `\B`, `\f`, `\g`,
`\vect{AB}` (arrow), `\cvec{3}{-7}` (column vector), `\ms` (m s⁻¹), `\mss` (m s⁻²);
`\le \ge \leq \geq` print as OCR's slanted ⩽ ⩾.

## Figure

* An SVG string (`"<svg ...>"`, from `svgkit.py`), or
* `"file:figs/q3.svg"`, or
* `{"svg": "...", "src": "figs/q3.svg", "align": "left|center|right", "offset": 20}`
  (`src` relative to the JSON file; `offset` = extra left indent in pt).

SVG width/height are in points and print at that size (text column is ~473 pt wide at the
question indent, ~450 pt after a part label).

## Outputs

`typeset.js <paper.json> <outdir> [--pab]` writes `qp.pdf`, `ms.pdf`, `pab.pdf` (with `--pab`) and
`regions.json`:

```json
{"qp": {"file": "app/pdf/p1-claude-qp.pdf", "pageSize": {"1": [595, 841.9], ...},
        "units": [{"label": "1", "segs": [[3, 97.8, 167.8]]}, {"label": "2(a)", "segs": [[3, 209.8, 237.8]]}, ...]},
 "ms": {"file": "...", "pageSize": {..., "3": [841.9, 595]}, "units": [...]}}
```

Same format as `analysis/regions.json`: `segs` are `[page, y0, y1]` in PDF points from the top of
the page (1-based pages). Units: every question, group and part. A unit that crosses a page
break has one seg per page. QP units start 3 pt above their first line and run to the start of
the next unit (part leads belong to the following part); MS units are the table rows of the part.

`build.py` additionally writes `data/coverage.json`:

```json
{"papers": [{"paper": 1, "slug": "claude", "id": "p1-claude", "series": "Claude Paper",
             "title": "...", "total_marks": 75, "time": "1 hour 30 minutes", "qp": "app/pdf/p1-claude-qp.pdf", "ms": "...", "pab": null}],
 "parts": [{"id": "p1-claude", "paper": 1, "slug": "claude", "series": "...", "q": "3(b)", "qn": "3",
            "section": "A", "marks": 3, "type": ..., "command_word": ..., "spec": [...], ...all tag keys...,
            "answer": ..., "working": [...], "trap": ..., "transfers": [...], "decode": ...,
            "tags": {...}, "text": ..., "lead": ..., "group_text": ..., "stem": ..., "ms": [...]}],
 "regions": {"p1-claude": {"qp": {...}, "ms": {...}}}}
```
