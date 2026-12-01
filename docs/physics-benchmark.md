# Benchmark: what made the AS Physics material explicit (from Esa's "AS Physics: Every Logical Chain" doc and the Physics app)

## "Every Logical Chain" (Claude Doc)
- Opens with "How to read": a legend for every step marker — P = premise accepted without proof, D = definition (a choice of words), L = empirical law, → = a step that follows logically, ⚠ = stops being true beyond AS.
- An AXIOMS table (A1–A9: code, axiom, kind), and "Six of these…" explaining which do the work; "Beyond AS" note (Noether).
- Every spec module = a section with a one-line organising idea ("One law (F = ma)…", "Energy is…"), then numbered CHAINS (Chain 3.1.2 …): an ordered list deriving each result step by step from the axioms, results in bold, every symbol defined, and a ⚠ step where the model fails. Example (suvat): D a = Δv/Δt → v = u + at; v–t area → s = ½(u+v)t; eliminate v → s = ut + ½at²; eliminate u → s = vt − ½at²; eliminate t → v² = u² + 2as; → "each omits one variable: pick the one that leaves out the unknown you don't need"; ⚠ invalid if a not constant.
- Between chains: short bold-titled exam/skill notes (e.g. "Light gates…", "Connected …", "Projectile…", "Units of …", "Estimation…") — concrete, how the idea is examined.
- "Checked against the past papers": every chain cross-checked against all 826 marked parts; counts in brackets "(18 parts)" say how often a point was tested; never-tested spec points listed and covered anyway.
- Ends with "How to use this document".

## Physics app
- Data-driven pages: question bench with cut-outs, spec coverage with frequency strips, playbook, near misses (looks right / why lost / what scores), techniques with evidence stats + steps + worked example + practice list, definitions drill with key words, knowledge map with bars, skills breakdown, gaps, concepts with canvas simulations, mock, practice set, progress.

## So the Maths build must also produce
- "AS Maths: Every Logical Chain": the same format for the whole H230 spec — axioms (real-number/algebra axioms, definitions of index, log, sin/cos via the unit circle, derivative as a limit, integral/FTC as stated premise, probability axioms, Newton's laws, constant g model), a section per spec area with its organising idea, numbered chains deriving every result with P/D/L/→/⚠, bold results, part counts "(n parts)" from data/knowledge-index.json, short exam-skill notes between chains, never-examined points covered and flagged. Published as a Claude Doc (like the Physics one) and as a page in the app.
