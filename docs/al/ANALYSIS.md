# A level (H240) paper analysis: what to produce

Read `docs/schema-analysis.md` and `docs/schema-examiners.md` first. They define every field, type, move, cause and rule. This page lists only what differs for the A level, plus the new worked-solutions file.

## The exam
- Paper 1 = H240/01 Pure (all section "A"). Paper 2 = H240/02: "A" Pure, "B" Statistics. Paper 3 = H240/03: "A" Pure, "B" Mechanics. 100 marks and 2 hours each.
- Files: `past-papers/ocr-a-h240/p{n}-{slug}-{qp,ms,er}.pdf`; text in `text/al/` with the same names. Specimen = one combined `p{n}-specimen-qpms`.
- `pdftotext` mangles maths and drops graphs. **Read every page of the question paper and mark scheme as images** with the Read tool (`pages: "3-6"`); use the text only for searching.
- Spec codes: `spec/codes-h240.json` (193 codes; `stage2` = second-year only). Meanings: `text/al/spec-h240.txt` from line 811, or `spec/ocr-h240-specification.pdf` pages 18 to 69 (images are clearer). Tag a second-year code whenever the part needs second-year content.

## File 1: `analysis/al/parts/p{n}-{slug}.json`
Same shape as the AS schema, `total_marks` 100. `spec` allows 1 to 5 codes. Extra moves allowed: `radians`, `modulus`, `functions` (composite, inverse, domain, range), `partial-fractions`, `sequences`, `parametric`, `implicit`, `chain-rule`, `product-quotient`, `by-parts`, `by-substitution`, `differential-equation`, `numerical-method`, `small-angle`, `harmonic-form`, `contradiction`, `normal-dist`, `conditional-prob`, `correlation-test`, `moments`, `friction`, `projectile`, `ladder-equilibrium`, `variable-acceleration`.
Two extra required fields:
- `figure`: true if the question has a diagram, graph or table the student must see.
- `needs`: 1 to 8 short plain statements of what the student must already know or be able to do ("The derivative of ln x is 1/x", "Reject a root outside the domain"). Atomic, reusable wording, most important first. Do not include things the question supplies.
`results_used`/`in_booklet`: the A level formulae booklet is printed near the front or back of the specimen paper and in spec Appendix 5e; check it before saying a result is or is not given.

## File 2: `analysis/al/solutions/p{n}-{slug}.json`
```json
{"paper":1,"slug":"jun2023","solutions":{"5(b)":{
  "start":"One or two sentences: what in the question tells you which method to use, and the first thing to write.",
  "lines":[{"w":"2x + 2y\\frac{dy}{dx} = 0","kind":"math","why":"Differentiate each term; y² gives 2y dy/dx by the chain rule.","mark":"M1"}],
  "answer":"dy/dx = -x/y",
  "check":"How to check the answer quickly, or \"\"",
  "trap":"The one mistake most likely to lose marks here, or \"\"",
  "alt":"Another valid method in one or two sentences, or \"\"",
  "verified":"how you confirmed it: e.g. sympy, numerical substitution, or reasoning"
}}}
```
- One entry for every part, same labels. `w` is what the student would write on the page: LaTeX when `kind` is "math", plain sentence when "text" (maths inside text goes between $ signs). JSON needs doubled backslashes.
- One step per line. No skipped algebra: a student who is weak at algebra must be able to follow each line from the last. `why` says why the step is allowed or why you would think of it, in plain words, at most 30 words. `mark` is the mark that line earns, or "".
- The marks on the lines should account for every mark in the scheme.
- **Solve the question yourself first**, then compare with the mark scheme. Confirm every numerical or algebraic answer by running Python (sympy is installed). If you disagree with the mark scheme, recheck by reading the page image; if the disagreement stands, put `"dispute": "..."` in that entry and follow the scheme's answer.
- For sketches, describe what to draw in "text" lines, with the features that earn marks, and add `"sketch"`: `{"curves":["y = ..."],"points":[...],"asymptotes":[...]}` where it makes sense.
- For "explain", "comment" and "state" parts, `w` is a model answer in your own words that would earn the mark.
- Use g = 9.8 unless the paper says otherwise. Statistics: say which calculator function gives each value.

## File 3: `analysis/al/examiners/p{n}-{slug}.json`
As `docs/schema-examiners.md`, from the `-er` file. Not for specimen or jun2026 (no report exists).

## Rules
- Paraphrase. Never copy question, mark scheme or report wording beyond short fragments (8 words at most). Write maths exactly.
- Plain English, short sentences. Define nothing here at length; teaching pages come later.
- Validate: `python3 -I tools/al/check.py p{n}-{slug}` until it prints OK for every file.
- Write only your own files. Do not commit, and do not change anything else in the repo. Put scratch work in the folder you are given.
