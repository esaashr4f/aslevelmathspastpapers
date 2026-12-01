# The Map — the central learning structure (Esa's request: don't copy the Physics chains; build our own and beat it)

Design (built after the knowledge-working agents finish; data/map.json + the app's Learn hub):
1. Foundations: a small set, each labelled definition (a choice) / convention / result taken as given (e.g. algebra rules on the reals, what a function is, aⁿ for whole n, sin/cos on the unit circle, the derivative as a limit, the probability axioms, Newton's laws, constant g model).
2. Every spec result is a NODE built from foundations and earlier nodes; each derivation step links to the exact rule that justifies it, so "why?" can be followed back recursively to a foundation (a why-tree, not a fixed list).
3. "Try it first": each node opens as a problem with graded hints; the full derivation follows.
4. Organising ideas per topic (frameworks) listing the results that follow from each.
5. "Why is it like that?": proofs for rules that look arbitrary (a⁰ = 1, (−)(−) = +, no division by 0, ln needs x > 0, +360° solutions, + c, probabilities ≤ 1, F = ma partly a definition, …).
6. Three separate layers on every node: Truth (with ⚠ where AS simplifies), Exam (what to write mark by mark, templates), Evidence (every real question, from data/knowledge-index.json).
7. Learning order = the Map's dependency (topological) order -> study plan. The numbered skill list (data/skills.json) is the "can do" side of the same nodes.
8. History/philosophy notes only where they genuinely explain.
Do NOT copy the structure or wording of the Physics "Every Logical Chain" doc (docs/physics-benchmark.md is background only).
