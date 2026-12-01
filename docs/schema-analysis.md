# Per-part analysis: schema and tagging rules (OCR AS Maths H230)

You produce ONE JSON file per paper and session: `analysis/p{n}-{slug}.json`.
Paper 1 = H230/01 Pure Mathematics and Statistics (Section A Pure, Section B Statistics).
Paper 2 = H230/02 Pure Mathematics and Mechanics (Section A Pure, Section B Mechanics).
Every paper is out of **75 marks**. The `marks` of all parts must add to 75 (except a withdrawn question, see below).

## Inputs
- Question paper text: `text/p{n}-{slug}-qp.txt`; mark scheme text: `text/p{n}-{slug}-ms.txt`. Pages are separated by form feeds (`\f`); page N = the Nth chunk.
- The specimen is ONE combined file, `text/p{n}-specimen-qpms.txt` (question paper first, then "SAMPLE MARK SCHEME"); page numbers refer to that combined PDF.
- `pdftotext` mangles maths symbols (e.g. `^a + bhn` is (a + b)^n, `f l^xh` is f'(x), `i` is often θ, `+` can be ~ or ⇒). When an expression is unclear, open the PDF page itself with the Read tool (`past-papers/ocr-a-h230/paper-.../p{n}-{slug}-qp.pdf`, `pages: "4"`) and read it as an image. Do this whenever the maths matters to the tag.
- Spec outcome codes: `spec/outcomes.json` (103 codes, e.g. `1.07b`, `2.05a`, `3.03k`). Use ONLY codes in that file.
- June 2019 Paper 1 has an erratum: `p1-jun2019-erratum.pdf`.

## File shape
```json
{ "paper": 1, "slug": "jun2019", "total_marks": 75, "parts": [ PART, ... ] }
```

## PART fields (all required unless marked optional)
| field | type | rule |
|---|---|---|
| `q` | string | Label exactly as printed, normalised: `"3"`, `"3(a)"`, `"3(b)(ii)"`. One entry per smallest marked part. |
| `section` | `"A"` or `"B"` | A = Pure, B = Statistics (P1) or Mechanics (P2). |
| `marks` | int | Marks for this part as printed in [ ]. |
| `qp_pages` | int[] | PDF page(s) where the part appears in the question paper. |
| `ms_pages` | int[] | PDF page(s) of its mark-scheme rows. |
| `spec` | string[] | 1–4 most specific outcome codes, most important first. Only codes from `spec/outcomes.json`. Proof codes (1.01x) only if the part is genuinely a proof/disproof. |
| `topic` | string | 2–6 words, e.g. "Discriminant, number of roots". |
| `type` | string | ONE primary type from the list below. |
| `type2` | string[] | 0–2 secondary types (optional, default []). |
| `command_word` | string | The instruction verb phrase as printed: "Find", "Show that", "Hence find", "Prove", "Sketch", "Determine", "Explain", "State", "Calculate", "Solve", "In this question you must show detailed reasoning." → use "Find (DR)" etc. when DR applies. |
| `dr` | bool | true if the part is marked "show detailed reasoning" (DR) so a calculator-only answer scores 0. |
| `context` | string | One-sentence paraphrase of what is asked (no copying of long text). |
| `answer` | string | Final answer(s), plain text maths (e.g. `x = -1/2 or x = 3`, `0.0328 (3 s.f.)`, `k > 4`). For "show that", write `given: …`. |
| `marking_points` | object[] | One per mark row: `{"code":"M1","ao":"1.1a","point":"short paraphrase"}`. Codes as in the scheme: M1, A1, B1, E1, M1dep*, B2, etc. (B2 = one row worth 2). AO as given (1.1a, 1.1b, 2.1, 2.2a, 2.4, 3.3, 3.4, 3.5a…), or "" if absent. |
| `guidance` | object | `{"allow":[...], "reject":[...], "notes":[...]}` paraphrased from the guidance column: what is allowed (oe, awrt x, ft), what is refused ("not …", "A0 if …"), and rules (cso, isw, soi, BC, dep, SC). Keep each item short and concrete. |
| `pitfalls` | string[] | 1–3 concrete ways a correct-looking answer loses marks here, from the scheme's guidance (e.g. "A0 for decimal instead of exact surd"). [] if none apparent. |
| `results_used` | string[] | Formulas/results needed, e.g. "b²−4ac > 0 for two real roots", "d/dx xⁿ = nxⁿ⁻¹", "s = ut + ½at²". |
| `in_booklet` | string[] | Which of `results_used` are given in the formulae booklet (`text/formulae.txt`). |
| `difficulty` | 1, 2 or 3 | See rules. |
| `moves` | string[] | 1–5 from the moves list, most important first. |
| `scaffolded` | bool | See rules. |
| `steps` | int | Minimum number of distinct reasoning steps to full marks (1–8). |
| `hence` | bool | true if the part says "Hence" or explicitly needs a result from an earlier part. |
| `exact` | bool | true if an exact answer (surd, fraction, π, ln) is required or the scheme withholds A1 for a decimal. |
| `lds` | bool | true if the part relies on the Large Data Set (P1 statistics). |
| `why` | string | ≤25 words justifying difficulty, moves and scaffolded. |
| `withdrawn` | bool | optional; only for a question OCR withdrew. |

## Types (primary `type`, choose by what the candidate must PRODUCE)
- `calculate`: a numerical value (incl. probabilities, areas, times, forces, lengths).
- `solve`: solve an equation, inequality or simultaneous equations (answer is the solution set).
- `find-expression`: an algebraic result: expand, simplify, factorise, divide, a derivative/integral expression, a coefficient in algebraic form, the equation of a curve, an expression for a quantity.
- `find-equation`: the equation of a line, circle, tangent or normal.
- `show-that`: the answer is given ("show that", "verify", AG); marks are for the route.
- `prove`: proof by deduction/exhaustion, or disproof by counter-example ("prove", "show that … for all", "disprove").
- `sketch`: draw or sketch a curve, graph, transformation, region or diagram (incl. v–t graphs, force diagrams).
- `hypothesis-test`: carry out a test (hypotheses, p-value/critical region, conclusion in context). Also use when only part of a test is asked if it is the main task (e.g. "find the critical region").
- `data-read`: read or extract values/statistics from a given table, diagram or the Large Data Set.
- `interpret`: give the meaning of a value, parameter, gradient, coefficient or result IN CONTEXT.
- `model-evaluate`: state/criticise an assumption, limitation, or refinement of a model; comment on the validity/suitability of a model or method (incl. sampling-method critique).
- `explain`: explain/justify/comment on a claim, error or reasoning (not a model assumption) – e.g. "explain why the student is wrong", "give a reason".
- `state`: recall a fact, definition, condition or name (e.g. "state the conditions for a binomial model", "name the sampling method").
- `other`: anything that fits none of the above (explain in `why`).

## Moves (strict definitions; tag only if the part genuinely needs it)
- `algebra`: non-trivial manipulation: rearranging, expanding/factorising, collecting, clearing fractions, index/surd work beyond one step.
- `substitute`: substituting a value or expression into a formula/expression as a key step.
- `complete-square`: completing the square.
- `discriminant`: using b²−4ac to decide the number/nature of roots.
- `factor-theorem`: factor/remainder theorem or polynomial division.
- `hence-use`: using a result from an earlier part.
- `chain`: the output of one calculation feeds the next (≥2 linked computations).
- `choose-method`: the route is not indicated and several plausible methods exist; the candidate must pick one.
- `model-translate`: turn a worded/real context into equations or a model (forming equations from words).
- `interpret-context`: state what an answer/parameter means in the real context, or relate it back.
- `sketch-reason`: use a sketch/graph/diagram to reason (incl. reading the number of intersections).
- `differentiate`: differentiation (incl. from first principles, tangents, stationary points).
- `integrate`: integration (incl. definite integrals, areas, kinematics from a).
- `trig-identity`: using sin²+cos²=1 or tan = sin/cos, or trig graph symmetry to find all solutions in an interval.
- `trig-rule`: sine rule, cosine rule, ½ab sin C.
- `logs`: laws of logs / taking logs / converting exponential ↔ log form.
- `linearise`: log-transforming to a straight line (ln y vs x or log y vs log x) or reading parameters from such a line.
- `binomial-expansion`: (a+bx)ⁿ expansion or a coefficient from it.
- `vectors`: vector arithmetic, magnitude, direction, unit vectors, position vectors.
- `proof-structure`: setting out a deductive argument, exhaustion over cases, or giving a counter-example.
- `probability`: probability reasoning (Venn/tree/independence/exclusivity, or binomial probability).
- `calculator-dist`: using the calculator's binomial pd/cd (or statistics mode) as the key step.
- `inference`: hypothesis-test logic: hypotheses, comparing p-value or critical region with significance level, conclusion.
- `stats-measure`: compute/compare mean, sd, median, quartiles, IQR, outliers, correlation reading.
- `sampling`: sampling methods, populations and samples.
- `suvat`: constant-acceleration equations.
- `newton2`: forming F = ma (incl. connected particles, pulleys, resolving into one direction).
- `forces-resolve`: resolving forces into components / equilibrium with vectors.
- `kin-graph`: displacement/velocity–time graph reading (gradient, area).
- `units`: unit conversion that carries a mark (e.g. km/h → m/s, cm → m).
- `accuracy`: answer must be to a stated accuracy or exact form with a mark at stake.
- `verify`: checking/verifying a given result or a claim by substitution.

## Difficulty
- 1: one step or direct recall/standard routine; route obvious.
- 2: two or three linked steps, or a standard routine with one non-obvious step.
- 3: unstructured multi-step problem, choosing the method, modelling from words, proof, or combining topics.

## Scaffolded
true only if the question itself leads the candidate through the route: earlier parts set up this part ("hence"), the answer is given ("show that"), or the wording names the method ("use the factor theorem", "by completing the square"). Otherwise false.

## Withdrawn
If OCR withdrew a question, include it with `"withdrawn": true` and do not count its marks; set `total_marks` to the counted total.

## Accuracy rules
- Copy marks exactly from the printed [ ] and check them against the mark scheme total per question.
- Before finishing each file, run `python3 -I tools/check_analysis.py analysis/p{n}-{slug}.json` and fix every error it reports.
- Paraphrase; do not paste long passages from the papers.
