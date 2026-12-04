# Claude Papers: writer brief (OCR AS Mathematics A, H230)

Two original full-length practice papers in the real H230 format, for Esa's private revision. If Esa could sit only one pair of papers before the exam, these should be it: they must reach more of what real papers test, weighted by marks, than any collage of real questions does.

## The real format (measured from all 19 papers)
- **H230/01 Pure Mathematics and Statistics**: 75 marks, 1 h 30. Section A Pure about 49–50 marks in about 8 questions; Section B Statistics about 25–26 marks in about 4–5 questions.
- **H230/02 Pure Mathematics and Mechanics**: 75 marks, 1 h 30. Section A Pure about 50 marks in about 8 questions; Section B Mechanics about 25 marks in about 3–4 questions of about 7–8 marks.
- Questions are mostly **one topic area as a story**, with algebra as the glue (mean 1.3 spec sections per question by primary code, 1.8 counting every code). The common pairings are algebra + differentiation, algebra + integration, algebra + coordinate geometry, differentiation + integration, distributions + hypothesis testing, kinematics + forces, and differentiation + kinematics.
- **Paper 1 shape:** Section A opens with algebra, differentiation or trig and usually ends with an algebra-heavy question, often proof. Section B opens with data presentation, sampling or probability. It has a hypothesis test every session (6–8 marks) and data presentation every session (6–15 marks). Large Data Set questions come about once a session. On average 20% of marks are hard.
- **Paper 2 shape:** Section A opens with algebra (6 of 9). Section B opens with forces and ends with kinematics, and the biggest question sits late in the paper. On average 28% of marks are hard.
- **Features per paper:** detailed reasoning on about 2 questions; "show that" on 1.5 (Paper 1) or 2.5 (Paper 2) questions; "hence" on 4–5 questions; proof on about 1 question (Paper 1).
- **How the pair shares pure topics:** vectors are almost always in one paper only (correlation −0.97). Integration (−0.70), trig (−0.67), sequences and series (−0.62) and coordinate geometry (−0.58) are split too, and lean to one paper. Algebra and trig appear in both papers every session.
- Full numbers: analysis/combos.json.

## Coverage target
- `python3 tools/claude-paper-analysis/covcheck.py claude-paper/source/p1-claude.json claude-paper/source/p2-claude.json` scores the pair.
- **The baseline to beat** is the best collage of real questions in the real format: **84.1%**. That breaks down as spec 92%, knowledge 94%, skills 55%, question families 72% and moves 99%.
- **Target: at least 90% for the pair.** One invented question can deliberately reach several spec points, skills, families and traps, where a real one usually reaches one or two.
- Tag every part with the **exact ids** used in the real data. covcheck prints unknown ids, so fix them:
  - spec codes as in analysis/p*-*.json, for example "1.07d";
  - knowledge ids from data/knowledge-index.json, for example "R-power-rule";
  - skill ids from data/skills.json, for example "S-CAL-005";
  - template ids (question families) from data/templates.json;
  - moves from the real move list: algebra, chain, hence-use, substitute, interpret-context, differentiate, model-translate, sketch-reason, integrate, choose-method, trig-identity, accuracy, vectors, logs, calculator-dist, suvat, inference, newton2, discriminant, proof-structure, probability, complete-square, stats-measure, trig-rule, factor-theorem, binomial-expansion, kin-graph, verify, linearise, forces-resolve, sampling, units;
  - plus the flags dr, exact, hence, lds and command_word.
- Heavy elements are listed with their real-mark weights in analysis/claude-paper-elements.json.

## Blueprint (refine it, but keep the shape and the ownership)
Each line gives a family (template id), roughly its marks, and what the question must also reach.

**Paper 1 (H230/01), Section A Pure, 50 marks**
1. indices-surds: an "In this question you must show detailed reasoning" (DR) surd or index simplification, plus rationalising (4).
2. differentiate-powers + tangent-normal-curve: rewrite powers first, then a tangent and a normal, and where the normal meets an axis (6).
3. triangle-trig-rules: sine rule with the ambiguous case, then the area of a triangle (6).
4. vectors-coordinates + vectors-geometry-proof: position vectors, magnitude and direction, collinearity or a parallelogram proof. Vectors are owned by Paper 1 (7).
5. binomial-expansion: terms in ascending powers, then an approximation or a coefficient-unknown follow-on with a "hence" (5).
6. exponential-model-context + log-linearise-model: plot ln y against t (or log against log) from a table, read the gradient and intercept, interpret them in context, then criticise the model (8).
7. stationary-points-nature + optimisation-context + curve-sketching: a modelling context, find the maximum, justify its nature, sketch the curve (8).
8. proof-deduction-algebraic + disproof-counterexample + logic-connectives (⇒ ⇐ ⇔): an algebraic proof and a counter-example (6).

**Paper 1, Section B Statistics, 25 marks**

Use the OCR Large Data Set: travel to work, England and Wales, 2001 and 2011 census, by local authority. See data/lds-guide.json for the variables and facts. The LDS question must be answerable by someone who knows the LDS, as real ones are.

9. sampling-methods + lds-table-claims (LDS): a sample of local authorities, a claim to check against a table, and the knowledge of the LDS a real question expects (7).
10. summary-statistics + histogram or scatter-correlation + outliers-check: grouped or raw data, mean and standard deviation (divisor n, as OCR uses), an outlier rule, interpretation (5).
11. venn-two-way-conditional or discrete-distribution-combined + binomial-probability + binomial-model-validity (5).
12. ht-binomial-test: a full one-tailed or two-tailed binomial test with the critical region and an "in context" conclusion that is not over-assertive (8).

**Paper 2 (H230/02), Section A Pure, 50 marks**
1. complete-the-square + discriminant-roots + quadratic-inequality + inequality-region (set notation) (7).
2. circle-centre-radius + circle-tangent-geometry: complete the square for the centre and radius, then a tangent from a radius at right angles, or a line meeting the circle (7).
3. cubic-factor-theorem + polynomial-in-disguise + graph-transformations: the factor theorem, then a disguised quadratic or cubic, then a transformation of y = f(x) (8).
4. trig-identity-quadratic + trig-multiple-angle + trig-identity-proof: prove an identity, then hence solve in an interval with a multiple angle (7).
5. log-laws-equation + exponential-equation, marked DR: exact answers with ln (5).
6. integral-condition-find-unknown + area-under-curve + curve-from-gradient: find a constant from a definite integral, an area between a curve and a line, and a curve from its gradient through a point (8).
7. coord-geometry-lines + line-meets-curve-discriminant: perpendicular lines, then the condition for a tangent (4).
8. first-principles: differentiation from first principles, with "lim" written correctly (4).

**Paper 2, Section B Mechanics, 25 marks**
9. vector-forces-equilibrium-n2l + mechanics-model-assumptions: forces given in i, j form; the resultant, F = ma, magnitude and direction; one modelling assumption (6).
10. connected-particles-pulley + string-breaks-then-suvat: a smooth pulley at the edge of a table, the tension and acceleration, then the string breaks and suvat gives the further motion; state what "light" and "inextensible" let you assume (10).
11. kinematics-calculus + kinematics-total-distance + vt-graph-journey: v given as a polynomial in t, acceleration by differentiating, displacement by integrating, total distance including a change of direction (9).

Totals: Paper 1, 50 + 25 = 75; Paper 2, 50 + 25 = 75. Each part's marks must equal the sum of its mark-scheme codes.

**Families not given a question above:** two-bodies-meet-overtake, suvat-constant-acceleration, connected-bodies-in-line, trig-model-context, pure-model-criticise, gradient-function-graph, graphical-solution-roots, binomial-expansion-distribution-link, proportion-model, integrate-powers, trig-equation-basic, simultaneous-line-curve, exponential-equation, lds-age-cohort-projection, histogram, scatter-correlation and venn. Fold as many of them as fit naturally into parts of the questions above; use covcheck to see what is still missing. Whatever doesn't fit goes into a short supplement paper later.

## House style: copy it from the real papers
- Read 3–4 real question papers and their mark schemes for the paper you are writing. They are in past-papers/ocr-a-h230/; text is in text/.
- Use OCR's sentence forms:
  - "In this question you must show detailed reasoning."
  - "Show that…", "Hence…", "Find the exact value of…", "Determine…", "Give your answer in the form…";
  - "The diagram shows…", "Fig. 1 shows…" when a figure is needed;
  - "You are given that…".
- Use the "A model for … is …" set-up, "State one limitation of the model", and "in the interval 0° ≤ θ < 360°".
- Write the mark scheme in OCR H230 style:
  - codes M1, A1, B1, E1, M1*/M1dep*, B2/B1, FT (follow through);
  - AO codes: 1.1a, 1.1b, 2.1, 2.2a, 2.4, 3.1a, 3.3, 3.4 and so on;
  - guidance written with "Allow", "Condone", "isw", "oe", "cao", "awrt", "BC", "SC", "Must see…";
  - DR parts must say what working is required.

## Rules
- **Original wording, data and settings.** A family can recur; a question must not paraphrase a real one. Check the setting against the contexts in analysis/p*-*.json.
- **Compute every number in Python (sympy, scipy) before writing it,** including the mark-scheme values, critical regions and awrt values. Keep your check scripts in your scratch folder.
- **Every diagram** is drawn with tools/claude-paper/svgkit.py, rendered to PNG with preview.js, and looked at.
- **Per part**, fill in:
  - `answer`;
  - `working`: a full worked solution, one line per step, each with its reason. Write the reasons in plain words, from first principles, with no analogies (docs/plain-writing.md);
  - `trap`: the near-miss this part deliberately contains, in plain words, citing the real mark scheme or examiners' report that shows it (use data/nearmiss-guide.json and analysis/examiners/);
  - `transfers`: 2–6 real parts with the same core, as "p1-jun2024 3(b)", checked to exist.
- **Validation:** marks per section and total are right; each part's codes sum to its marks; labels are unique; transfers exist; `python3 tools/claude-paper/build.py` typesets without errors. Look at every page of your PDFs as PNGs and compare them with a real paper.
