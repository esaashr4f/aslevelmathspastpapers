# Plain writing: the rewrite rules (Dec 2026)

Esa's verdict on the app: "much of it may be right, but it isn't written simply or built from the ground up; it states facts assuming prior knowledge." The reader is someone who **knows nothing about the AS exam and only GCSE-level maths, maybe shakily**. Every student-facing sentence must be understandable by that reader with no outside help. This document is binding for every rewrite agent. It adds to docs/writing-standard.md and docs/learner-profile.md; it never thins the maths, the evidence or the exam detail. Correctness rules still apply in full: every number checked in Python, every marking claim sourced.

## The rules

**First principles, never analogies (Esa, Dec 2026: "I'm a very first principles kind of guy and don't like shitty analogies but rather explanations of what it actually is").** "Plain" means *the actual definition, stated in ordinary words*, not a comparison to something else. Never write "think of it like…", "imagine a…", "it's a bit like…", "a function is like a machine", "the gradient is like steepness of a hill", "a hypothesis test is like a court case". Instead: state what the thing literally is (a log is the power you need; a derivative is the limit of the gradient of a chord as its length shrinks to zero; a p-value is the probability, assuming H₀ is true, of a result at least this extreme). Then build up from that definition one justified step at a time, labelling each premise as a definition, a convention, or an already-proved result. Plain words serve precision; they never replace it.

1. **Say what it is, in everyday words, before any symbol or rule.** First sentence answers "what is this thing and why would anyone care?" Example — not "log_a x is the inverse of aˣ" but "A logarithm answers one question: *what power do I need?* log₂ 8 asks 'what power of 2 gives 8?' The answer is 3, because 2³ = 8."
2. **Numbers before letters.** Show a concrete case with real numbers first, then the general rule with letters, then what it means for the exam.
3. **Every technical word or symbol is explained in plain words the first time it appears on a page**, in the same sentence or the next one. This includes: function, inverse, coefficient, term, expression, equation vs identity, root, critical value, region, set notation, ∪, ∩, ⇒, ⇔, ∈, ≤, |x|, Σ, ∫, dy/dx, limit, gradient, tangent, asymptote, discriminant, parameter, model, hypothesis, significance level, p-value, distribution, B(n, p), "strictly increasing", "exact", "in context", "s.f.", AO codes, and mark codes (M1, A1, B1, E1, dep, FT, cao, oe, isw, AG, soi, www, BC, DR, SC). If a term needs more than a sentence, explain the core in one sentence and rely on the glossary pop-up for the rest.
4. **No internal ids or tags in reader text.** Never write "F-FUNCTION", "S-ALG-007", "R-trig-graphs", "N-LOG-…" in prose. Use a plain name ("the rule that a function gives one output for each input").
5. **Short sentences, one idea each.** Aim for under 20 words; 30 is the hard limit. No semicolon chains. No "i.e.", "e.g." stacks, "cf.", "wlog", "iff".
6. **Show every step; never skip "obvious" algebra.** If a step uses a rule, name the rule in plain words ("multiply both sides by 3").
7. **Why, not just what.** After a rule, one or two sentences on why it is true (or a pointer to the Map page that proves it).
8. **Keep exam notation, but teach it.** The exam requires notation (set notation, H₀/H₁, ∴…). Use it, and explain it the first time on that page.
9. **Warm, direct, second person.** "You write…", "The examiner wants to see…". No padding, no hype, no "simply", "obviously", "clearly", "trivially", "just".
10. **Test of done:** a 16-year-old who passed GCSE maths could read the page top to bottom and explain it back.

## Where the new text goes (schemas)

### Glossary — data/glossary.json
```json
{"terms":[{"id":"discriminant","term":"discriminant","aliases":["b² − 4ac","b^2-4ac"],"kind":"word|symbol|mark-code|exam|stats|mechanics",
  "plain":"1–3 plain sentences","example":"one tiny concrete example (numbers checked)","more":"optional longer note","see":["map node id or skill id"]}]}
```
`aliases` are the exact strings the app should underline (case-sensitive for symbols and mark codes, case-insensitive for words). Avoid aliases that are common English words in other senses (e.g. "term", "model") unless `kind` makes it safe — list such words with `"auto":false` so they appear in the glossary page but are not auto-underlined.

### Start here — data/start-here.json
```json
{"sections":[{"id":"what-is-as-maths","title":"…","body":["paragraph", "paragraph"],"example":{"question":"…","lines":["…"],"answer":"…"},"next":"#hash-of-a-page"}]}
```
Body paragraphs may use **bold** and line breaks; no HTML.

### Map — tools/builds/map/plain/<area>.json (merged by tools/builds/map/build.py; checked by verify.py)
Keyed by id (node `N-…`, foundation `F-…`, idea, or why-entry id):
```json
{"N-LOG-definition":{
  "title":"plain title (foundations: REQUIRED, used wherever the reason is shown)",
  "intro":"2–5 plain sentences: what this is and why you would care (REQUIRED)",
  "example":{"question":"concrete numeric case","lines":["each line with its plain reason"],"answer":"…"},
  "statement":"the rule restated in plain words (the formal statement stays and is shown under it)",
  "steps":["one plain sentence per derivation step, SAME COUNT AND ORDER as the node's derivation (or why-entry answer_steps)"],
  "symbols":["log_a x: read 'log base a of x' — the power you raise a to, to get x"],
  "exam_plain":"optional: 1–3 sentences on what this means for the exam, in plain words",
  "chk":"Python asserts (sympy as sp) verifying every number in example/steps"}}
```
Do not edit the c*.py maths unless you find an error (then fix it there and say so).

### Skills — tools/builds/skills/plain/<area>.json (merged by tools/builds/skills/build.py)
```json
{"S-CAL-001":{"plain":"what this skill means in everyday words, incl. what the operation IS (e.g. what differentiating means) — 1–3 sentences",
  "why_works":"1–2 sentences: why the method works or where it comes from",
  "when":"how you spot that a question needs it, in plain words",
  "working":["plain sentence replacing each working action, SAME COUNT"],
  "example_why":["plain reason for each example line, SAME COUNT as example.lines"]}}
```

### Walkthroughs — edit data/walkthroughs/*.json in place (their builder scripts are retired)
Add `"in_plain_words"`: 1–3 sentences saying what the question is actually asking and what kind of answer it wants, before any method. Rewrite `recognise`, `plan`, each line's `why`, `dont_lose` and `check` per the rules. Do not change `text` (the line to write), `mark`, `skill`, `answer` unless it is wrong. Keep schema valid: python3 -I tools/check_walkthroughs.py.

### Other data files (marks-method, guide, templates, nearmiss-guide, lds-guide, extra-lessons, techniques, calculator, statements, gaps, memorise, practice, diagnostic)
Rewrite text fields in place; keep every id, structure, number and citation. data/marks-method.json is edited in place only (never regenerated). After editing a file run its validator if one exists (tools/check_*.py, tools/builds/*/verify.py).

## Checking
`python3 tools/check_readability.py <files>` flags: internal ids in prose, sentences over 30 words, banned words (simply/obviously/clearly/trivially/i.e./iff/wlog), and glossary terms used with no glossary entry. Fix everything it flags in your files before finishing.
