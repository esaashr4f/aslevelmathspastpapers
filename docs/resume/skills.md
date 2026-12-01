# Resume note: atomic skill list (data/skills.json)

Status: DONE. data/skills.json is complete (no "partial" flag); ids are FROZEN.

## What exists
- data/skills.json: 301 skills in 14 areas (ALG 54, MECH 44, CAL 30, TRIG 30, STATS 29, COORD 23, EXPLOG 23, PROB 17, VEC 13, HT 10, BIN 9, PROOF 8, LDS 8, EXAM 3). Each skill has: id (S-AREA-nnn), n (learning order), key, area, statement, knowledge ids, prereqs (ids), combines_with (ids that share parts), templates, working (mark: action), example (question, lines with marks, answer, sympy check), parts (paper, q, marking-point indices, marks), marks_weight, group (examined | learn-last), spec.
- analysis/skills-coverage.json: 1415/1415 marking points and 1425/1425 marks covered, uncovered = []; 104/104 spec outcomes have at least one skill; by_skill weights, unlock weights, learn-last list, and the full per-point mapping (paper -> q -> each marking point -> skill ids). The walkthroughs (data/question-walkthroughs.json) should be built from this mapping.
- tools/builds/skills/ids-frozen.txt: id -> key. Never renumber or delete; the Map links to these ids. A new skill gets a new id appended by hand (next number in its area).

## How to rebuild (from repo root)
- `python3 tools/builds/skills/build.py` validates and writes both JSON files. It fails if: duplicate ids/keys, unknown knowledge/spec/prereq refs, a prerequisite cycle, an examined skill depending on a learn-last one, any marking point unmapped or with the wrong token count, any spec outcome without a skill, any example check false, or a defined key missing from ids-frozen.txt.
- Sources: tools/builds/skills/defs/*.txt (skill definitions; format at top of 01-alg.txt), tools/builds/skills/mapping.txt (one token per marking point; `a+b` = earned jointly, marks split equally), defs_parse.py (parser + sympy checks), mapcheck.py (quick token-count check), make_dumps.py (regenerates the marking-point dumps by template).
- Learning order: Kahn topological sort; among available skills the one with the largest unlock weight (own marks_weight + marks of every skill depending on it) first; learn-last skills after all examined ones.
- learn-last (9): bearing 1.05b, decay 1.06i, vunit 1.10e, sysquota 2.01d, cumfreq 2.02a, dunits 3.01b, derivesuvat 3.02d, gvaries 3.03g, plus clean 2.02j (in spec, zero marks in the papers).
- Examples: 269 checked by sympy; 32 are verbal (no number to check) and are labelled so in the JSON.
- After the audit of knowledge-working-A (analysis/audit-A-fixes.json) the working lines for idx, disc, hidback, nosol, incdec and pexh were aligned with the corrected claims; no skill uses the flagged claims.
