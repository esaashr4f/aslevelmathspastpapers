# Resume note: The Map (data/map.json)

Status: COMPLETE. `partial` is false. Rebuild with `python3 tools/builds/map/build.py` and check with `python3 tools/builds/map/verify.py` (it must print ALL CHECKS PASSED).

## What is in data/map.json
- `foundations` (20): labelled definition / convention / result taken as given (F-ARITHMETIC … F-EXAM).
- `nodes` (212): ids `N-<AREA>-<slug>`. Each node has try_first (prompt, 3 graded hints, answer); a derivation whose every step has `because` = a foundation or an earlier node (with `because_title`, `because_kind`); statement; truth (statement, ⚠ beyond_as, notes); exam layer (what_to_write, mark_lines, accepted_alternatives, refused, detailed_reasoning, templates, techniques; or a note naming where the node is used when it is not examined on its own); evidence (every past-paper part, H230 only, from knowledge-index.json); marks; history (only where it explains); depends_on; used_by; skills; layer (combinations.md layer).
- `ideas` (32): organising ideas, each listing the node ids that follow from it.
- `why_like_that` (22): proofs for rules that look arbitrary (a⁰ = 1, (−)(−) = +, no ÷0, ln needs x > 0, +360°, + c, P ≤ 1, F = ma partly a definition, 0! = 1, n ≠ −1 in ∫xⁿ, …). Each step names its justifying node/foundation.
- `order` (212): Kahn topological order; ties broken by combinations.md layer, then marks downstream (node marks + all nodes that depend on it).
- `plain_list`: the 113 knowledge items grouped by kind (booklet, recall, techniques, exam conventions, statistics conventions, modelling, LDS, calculator), each with statement, spec codes, working, worked example, traps, every question, map_nodes and `copy_prompt` (same wording as the app's copyPrompt()).
- `view_toggle`: Map ⇄ Plain list, remembered per device (localStorage key "mapview", as app/index.html already does).
- `skills`: linked to data/skills.json frozen ids (tools/builds/skills/ids-frozen.txt) by shared knowledge id, and, when both sides name templates, a shared template. All 301 skills are linked to at least one node; 2 exam-convention nodes have none.

## Source files (tools/builds/map/)
- lib.py — F(), N() (now with `chk`: Python/sympy asserts for every number in the node), W() (with optional `chk`), I().
- c00_foundations.py; c01–c16 node files in dependency order (number/proof, indices/surds, algebra/quadratics, polynomials/graphs/transformations, coordinates/circles, binomial, trig, exp/log, differentiation, integration, vectors, sampling/data, probability/distributions/tests, mechanics, LDS/exam conventions, more); c90_why.py; c91_ideas.py.
- build.py — regenerates EVERYTHING derived (evidence, exam layer, plain_list) from the CURRENT data/knowledge-working-{A,B,C}.json and data/knowledge-index.json on every run. Re-run it whenever those files change (e.g. after audit fixes). Parts not matched by any node's tpl/kw filter are attached to the item's primary node, so every one of the 531 parts appears on a node.
- verify.py — runs every chk; unique ids; every because resolves to a foundation or earlier node; why-tree from every node terminates at foundations with no cycles; ideas/why refs resolve; all 113 knowledge ids and all 104 spec codes on a node; order is topological; plain_list complete; skill ids frozen; all parts covered; not partial.

## Notes
- Audit-A fixes (analysis/audit-A-fixes.json) are picked up automatically by re-running build.py; the last build was after the fixer finished. Hand-written node content does not copy flagged claims; the remainder theorem is marked ⚠ as not on the H230 spec.
- 6 nodes have no numbers (`chk = "pass  # no numbers in this node"`).
- App follow-up (docs/resume/app.md): re-run tools/merge.py; write a node renderer (try_first → hints → derivation with clickable `because` → truth/⚠ → exam → evidence) and switch the study plan to `order`.
- Beginner review A fixes (Dec 2026, analysis/review-beginner-A-fixes.json): exam layers are computed after the learning order and filtered per node — a line must come from the node's own evidence, match the node's optional `exam_kw` (lib.N), and need no topic taught later (TOPICS table in build.py). Dropped lines are pointed to via `exam.later` / `exam.later_note` (or `exam.note` when nothing is left). N-DIFF-chord-limit and N-DIFF-first-principles now live at the top of c08 so N-EXP-e-derivative can depend on them; N-IND-rewrite-powers lives in c09 after the power rule. `plain.statement: null` means the plain statement was identical to the formal one.
