# Assumed knowledge per part

Canonical list: `data/knowledge.json` (113 items; kinds F booklet, R recall, T technique, V conventions, S statistics conventions, M modelling, L Large Data Set, C calculator).
Output: `analysis/knowmap/p{n}-{slug}.json`
```json
{"paper": 1, "slug": "jun2019", "parts": {
  "3(b)(ii)": {
    "needs": ["R-log-laws", "T-exp-equations", "V-exact"],
    "given": ["the value of k from part (a)"],
    "new": [],
    "assumed": "≤25 words: what a candidate must already know or be able to do, in plain words",
    "detail": "≤25 words: the concrete specifics, e.g. 'ln(3x) = ln 3 + ln x; exact answer x = e²/3'"
  }}}
```
Rules
- One entry for EVERY part in `analysis/p{n}-{slug}.json` (same `q` labels).
- `needs`: 1–7 ids of knowledge the part genuinely requires to reach full marks, most important first. Include:
  - every result/formula used that is NOT supplied by the question (R or F ids; F only if the booklet item is actually used);
  - the technique(s) carried out (T ids);
  - conventions that carry marks here (V ids: e.g. V-exact only if exact form is required, V-detailed-reasoning only if DR applies, V-show-that for given answers, V-context if interpretation in context is marked);
  - S, M, L, C ids where relevant (C only if the calculator function is the natural/necessary route).
  Do NOT list things the question gives you (put those in `given`).
- `given`: short phrases for what the question supplies that would otherwise be needed (a formula, a hint, a diagram, a previous result). [] if nothing.
- `new`: knowledge genuinely needed but missing from the list (short phrase each). Use sparingly.
- Be consistent: the same kind of part gets the same ids in every session.
Validate: `python3 -I tools/check_knowmap.py analysis/knowmap/p{n}-{slug}.json`.
