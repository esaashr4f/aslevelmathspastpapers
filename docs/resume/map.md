# Resume note: The Map (data/map.json)

Status: PAUSED, partial. data/map.json has `"partial": true`.

## Done
- I read the design and the rules: docs/the-map.md (including the view toggle), learner-profile.md, writing-standard.md, old-spec-rule.md and combinations.md.
- I checked the shape of every source file:
  - knowledge.json and knowledge-working-{A,B,C}.json: 113 items. Each item has premises, derivation, statement, beyond_as, history, working{what_examiners_expect, mark_lines(with evidence), accepted_alternatives, refused, dr}, worked_example, traps and reasoning_checks.
  - knowledge-index.json: the parts for each item. Each part has paper, slug, q, marks, template, context and detail.
  - templates.json: 66 templates, each with spec codes.
  - techniques.json: 16 lessons. Each lesson's practice lists its parts.
  - spec/outcomes.json: 104 codes.
  - memorise.json cards: these map knowledge ids to spec codes.
- Builder framework: tools/builds/map/lib.py defines F(), N(), W() and I(). N() takes tf=(prompt, h1, h2, h3, answer), der=[(step, because)], tpl/kw evidence filters, hist ('K' copies the item's history) and ib.
- Foundations: all 20 are written in tools/builds/map/c00_foundations.py and saved in data/map.json. The foundation ids are uppercase so they cannot clash with knowledge ids such as F-sd:
  F-ARITHMETIC, F-ORDER, F-COMPLETENESS, F-EQUALITY, F-LOGIC, F-FUNCTION, F-POWER, F-EUCLID, F-UNITCIRCLE, F-DERIVATIVE, F-INTEGRAL, F-E, F-PROBABILITY, F-DATA, F-SIGNIFICANCE, F-VECTOR, F-NEWTON, F-MODEL, F-SI, F-EXAM.

## Not done (next steps)
1. Write the node content files c01..c12 in dependency order, about 200–240 nodes. Each `because` must point to a foundation or a node defined earlier in the file order.
   - Planned areas and order: Proof, Algebra (arithmetic, indices, surds, quadratics, simultaneous equations, inequalities, polynomials, graphs, proportion), Coordinate geometry and circles, Binomial expansion, Trigonometry, Exponentials and logs, Differentiation, Integration, Vectors, Sampling and Data, Probability, Distributions, Hypothesis tests, Large Data Set, Mechanics (units, kinematics, suvat, forces, modelling), and Exam conventions (the V-* and C-* items).
   - Planned node id form: N-<AREA>-<slug>.
2. Write the `ideas` (about 30), each listing the node ids that follow from it.
3. Write `why_like_that` (at least 20 entries).
4. Write build.py, which will:
   - fill evidence from the parts filtered by tpl/kw;
   - set exam.mark_lines to the item's mark_lines whose evidence matches the node's parts;
   - set exam.what_to_write to the item's what_examiners_expect strings that cite those parts;
   - set exam.templates to the templates of those parts;
   - set exam.techniques to the lessons whose practice overlaps those parts;
   - set depends_on to the union of the `because` ids;
   - build `order` by Kahn's algorithm, using the combinations.md layer first and then downstream marks;
   - build `plain_list` (113 items grouped by kind, with copy_prompt);
   - add `skills` from data/skills.json when that file exists.
5. Write verify.py, which will:
   - check every try_first answer with sympy;
   - check that ids are unique and every reference resolves;
   - check that the why-tree ends at foundations with no cycles;
   - check that `order` is a valid topological order.
