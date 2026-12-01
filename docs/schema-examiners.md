# Examiners' reports: per-part commentary and root causes

One JSON file per report: `analysis/examiners/p{n}-{slug}.json` (reports exist for jun2018, jun2019, nov2020, jun2022, jun2023, jun2024, jun2025 for both papers).
Input: `text/p{n}-{slug}-er.txt` (PDF: `past-papers/ocr-a-h230/examiners-reports/p{n}-{slug}-er.pdf`; open pages with the Read tool when the text is garbled or a figure is referenced).
Part labels must match the per-part analysis: read `analysis/p{n}-{slug}.json` (if present) and use its `q` labels exactly ("3(b)(ii)").

```json
{
 "paper": 1, "slug": "jun2019",
 "overview": ["3-6 short paraphrased bullets: the report's general comments on the paper"],
 "assessment_for_learning": ["each 'Assessment for learning' / 'Exemplar' / 'OCR support' tip, paraphrased"],
 "misconceptions_box": ["each boxed 'Misconception' item, paraphrased"],
 "parts": {
   "3(b)(ii)": {
     "performance": "well | mixed | poor",
     "summary": "one sentence paraphrase of what the examiners said",
     "common_errors": ["concrete error candidates made"],
     "misconceptions": ["underlying wrong idea, if stated"],
     "good_practice": ["what the best responses did"],
     "causes": ["1-2 root causes from the list below; ONLY if performance is mixed or poor"],
     "what_went_wrong": "≤25 words, only if mixed/poor",
     "fix": "≤25 words: what to do instead, only if mixed/poor"
   }
 }
}
```

## performance
- `well`: the report says most/many candidates answered well / correctly / confidently.
- `poor`: the report says it was poorly answered, few candidates scored, many made errors, it was challenging/the most demanding.
- `mixed`: anything in between, or both successes and widespread errors are described.
Include a part only if the report actually comments on it. If the report comments on a whole question, apply it to each of its parts unless it distinguishes them.

## causes (fixed list)
- `misread-question`: answered a different question / missed a condition (interval, "exact", "in terms of").
- `method-not-shown`: lost marks for not showing working (DR, show that, "use calculus", calculator-only answers).
- `algebra-slip`: errors in manipulation, signs, brackets, fractions, indices.
- `misconception`: a wrong mathematical idea (state which in what_went_wrong).
- `wrong-method`: chose an invalid or unsuitable method.
- `incomplete-solution`: stopped early, missed solutions/roots/cases, did not finish the argument or conclusion.
- `accuracy-form`: premature rounding, wrong s.f., decimal instead of exact, wrong form of answer.
- `notation`: incorrect notation (e.g. hypotheses not in terms of p, missing limits, vector notation, = vs ⇒).
- `context-interpretation`: no or poor interpretation in context; conclusion not in context or over-assertive.
- `sketch-graph`: missing key features, wrong shape, poor reading of a graph/diagram.
- `modelling`: could not form the model/equations from the context, or criticise the model.
- `proof-rigour`: incomplete or circular proof, insufficient justification, no concluding statement.
- `stats-knowledge`: did not know a statistical definition, method or convention.
- `mechanics-setup`: wrong force diagram, missing forces, wrong direction/sign convention, wrong N2L equation.

Paraphrase everything. Validate with `python3 -I tools/check_examiners.py analysis/examiners/p{n}-{slug}.json`.
