# Near misses: losing marks while doing the question right

Goal: from every mark scheme's guidance column, catalogue the ways a mathematically sound attempt still loses marks, and the leniencies (what the scheme does NOT penalise).
Inputs: all mark schemes for your paper (`text/p{n}-{slug}-ms.txt`, PDFs for garbled maths), the general marking instructions at the front of each scheme, and the per-part analysis `analysis/p{n}-{slug}.json` (its `guidance` and `pitfalls` fields are a starting point; go back to the scheme to confirm and find more).
Output: `analysis/nearmiss/p{n}.json`

```json
{
 "paper": 1,
 "items": [{
   "id": "p1-nm-01",
   "category": "one of the categories below",
   "topic": "short topic, e.g. 'Binomial hypothesis test conclusion'",
   "looks_right": "what the candidate wrote that seems fine (≤30 words)",
   "why_lost": "the rule in the scheme that costs the mark (≤30 words)",
   "what_scores": "what to write instead (≤30 words)",
   "marks_at_stake": "e.g. 'A1' or 'final A1 and E1'",
   "refs": [{"slug": "jun2019", "q": "11(b)"}],
   "severity": "high | medium | low"
 }],
 "leniencies": [{"rule": "what is allowed / ignored (≤25 words)", "refs": [{"slug": "...", "q": "..."}]}],
 "general": ["paper-wide marking rules a candidate should know (from the marking instructions), paraphrased"]
}
```
- One item per DISTINCT trap; list every occurrence in `refs` (a trap that recurs across sessions is one item with many refs).
- severity: high = recurs in ≥3 sessions or costs ≥2 marks; medium = recurs or costs a key mark; low = one-off.
- Aim for 40–80 items. Paraphrase; do not copy the scheme. Labels in refs must match the analysis files' `q`.

## Categories
- `exact-vs-decimal`: exact form required (surds, fractions, π, ln), or decimal refused.
- `accuracy-rounding`: s.f./d.p. required, awrt ranges, premature rounding, too few figures.
- `method-shown`: DR / "show that" / "use calculus" / "hence" – answer without the required working scores nothing.
- `given-answer`: show-that/AG rules: every step needed, cso, must reach the given form exactly.
- `solutions-and-intervals`: missing or extra solutions, outside the interval, not rejecting invalid roots, degrees vs radians.
- `form-and-notation`: answer in required form (y = mx + c, a(x+b)²+c, set notation, vector form, coordinates), correct notation.
- `inequalities`: strict vs non-strict, 'and'/'or', set notation, direction after multiplying by a negative.
- `sketch-features`: required features of a sketch (intercepts, asymptotes, shape, turning points, labels).
- `proof-and-reasoning`: missing concluding statement, circular argument, incomplete exhaustion, counter-example not checked.
- `hypothesis-tests`: hypotheses in terms of p with defined p, one/two tail, comparison, conclusion in context and non-assertive.
- `statistics-wording`: sampling definitions, interpretation of measures/diagrams, LDS-specific reasoning.
- `context-and-modelling`: interpretation in context, model assumptions/criticisms must refer to the situation.
- `mechanics-conventions`: directions/signs, g = 9.8, forces on diagrams, N2L for the right body, units.
- `marking-rules`: ft, isw, dep, M0 cascades, misread, BC rules.
