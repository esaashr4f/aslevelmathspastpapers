# Question walkthroughs: schema (one file per paper: data/walkthroughs/p{n}-{slug}.json)

Purpose: for EVERY marked part of every current-spec paper, show Esa (assume he knows no AS maths beyond GCSE) exactly which numbered skills the part needs, how to recognise it, and how each mark in the official scheme is earned, line by line. The whole paper must be covered: one record per part in analysis/p{n}-{slug}.json, same order, same `q` labels.

```json
{ "paper": "p1-jun2024", "parts": [ {
  "q": "3(b)",
  "marks": 4,
  "skills": ["S-ALG-002", "S-CAL-010"],          // ids from data/skills.json ONLY, in the order you use them; must include every skill id that analysis/skills-coverage.json maps to this part's marking points
  "recognise": "One or two sentences: what in the wording tells you which skills/template this is (quote the trigger words briefly).",
  "template": "template id from data/templates.json or null",
  "plan": ["short step 1", "short step 2"],        // the route, 2–6 steps, before any working
  "lines": [                                       // the model written solution, one line per mark row where possible
    { "text": "the exact line to write (Unicode maths)", "mark": "M1", "skill": "S-ALG-002", "why": "what the examiner needs to see for this mark, from the scheme" }
  ],
  "answer": "final answer exactly as it should be written (incl. accuracy/exact form/units/context)",
  "dont_lose": ["concrete ways marks are lost on THIS part, from the scheme guidance, examiner report (analysis/examiners/) and near-miss data (analysis/nearmiss/)"],
  "check": "the end-of-part check for this part (one sentence: e.g. substitute back, units, sign, does it answer the question asked, context sentence present)"
} ] }
```

Rules
- Marks: the `mark` codes across `lines` must account for every marking point of the part (sum of mark values = part marks). Use the scheme's codes (M1, A1, B1, E1, B2, M1dep* …). If two marks fall on one line, write "M1 A1".
- Every line's maths must be correct. Verify numeric/algebraic results (python3 with sympy/scipy is available) — never trust memory. Where the analysis `answer` disagrees with your working, open the PDF page (mark scheme) with the Read tool and settle it; report any discrepancy in your final message.
- Show-that parts: include the line BEFORE the given answer explicitly, then the given answer. DR parts: every step a calculator would hide must be written. Hypothesis tests: hypotheses with parameter defined, distribution, p-value or critical region comparison, conclusion in context with non-assertive wording. Explain/interpret parts: a model sentence that would score, using the scheme's key words.
- Follow docs/writing-standard.md and docs/learner-profile.md (plain words, define a term the first time in a file, no padding; never thin the maths).
- Do not copy long passages from the papers; paraphrase the question in `recognise` only as needed.
- Sources: analysis/p{n}-{slug}.json (marking points, guidance, answer, pitfalls), analysis/skills-coverage.json → mapping[paper][q] (skill per marking point), data/skills.json, data/templates.json + analysis/templates-assign.json, analysis/examiners/*.json, analysis/nearmiss/p{1,2}.json, data/knowledge-working-*.json (already-audited working for many parts — reuse and stay consistent with it), PDFs in past-papers/ocr-a-h230/ (read pages as images when maths matters).
- Validate with: python3 -I tools/check_walkthroughs.py data/walkthroughs/<file>.json — fix every error.
