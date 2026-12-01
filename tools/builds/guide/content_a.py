# Content for the five strongest types. Loaded by build.py via exec (python -I safe).
C = {}

C['calculate'] = dict(
  label="Find / calculate a value",
  recognise=dict(
    command_words=["Find", "Determine", "Calculate", "Write down", "State", "Estimate", "Hence find"],
    mark_pattern="M1 A1 (most common), B1 for one-step reads; longer parts chain M1 A1 M1 A1 or B1 M1 A1",
    notes="The answer is a single number (or a point, probability, force, time, area). If the answer is a set of solutions it is 'solve'; if it is printed it is 'show-that'. 'Determine' (57 of 187 parts) means the value must come from visible working: an unsupported answer can score 0. 'Write down' or 'State' means one mark and no working needed. About a third use an earlier part (hence/chain)."),
  what_to_write=[
    "Read the command word first. 'Find'/'Calculate': a correct answer alone usually scores, but write the method so M marks survive a slip. 'Determine' or DR: every step must be on the page, treat it like a show-that.",
    "Write the rule or condition you are using as a line of its own: 'At a stationary point dy/dx = 0', 'N2L for B: …', 'P(one of each) = P(RB) + P(BR)', 'Area = ½ab sin C'. Many M marks are for this line.",
    "Substitute the numbers into that rule in a visible line before evaluating (e.g. 18 = ½(u + 8) × 9), so the M mark is earned even if the arithmetic goes wrong.",
    "Keep full calculator values in intermediate steps (store them); round only the final answer.",
    "Give the final answer to 3 s.f. unless exact form, a number of d.p. or 'nearest' is asked; check angle mode (degrees) and use g = 9.8.",
    "Answer the quantity asked for: both coordinates of a point, a position vector (not coordinates), a positive deceleration, the area (not the integral), units if the question gives them.",
    "Pure (calculus, vectors, trig): differentiate/integrate term by term after rewriting roots and fractions as powers; split areas at roots and take the modulus of a region below the axis; for the nature of a stationary point evaluate d²y/dx² and say '> 0 so minimum'.",
    "Statistics (probability, measures): list the outcomes or draw a grid/tree, multiply along branches, add the cases, include the factor 2 for two orders; for without replacement reduce numerator and denominator. Show Σfx and Σfx² (or the formula) for a grouped mean/sd.",
    "Mechanics: draw a force diagram for each body, choose a positive direction and say it, write F = ma for each particle with its own mass (weight is mg on the force side), then solve. Use suvat only for constant acceleration; for a(t) or v(t) integrate or differentiate. After a string breaks or slackens recompute a.",
    "Under DR: no calculator-only steps. Show the factorisation, the integral with limits substituted, the exact surd work; the calculator is only a check."],
  model=dict(
    question="A curve has equation y = 3x² + 48/x, x > 0. Determine the coordinates of the stationary point on the curve. [5]",
    marks=5,
    lines=[
      dict(text="y = 3x² + 48x⁻¹", mark="", why="Rewrite 48/x as a power before differentiating."),
      dict(text="dy/dx = 6x − 48x⁻²", mark="M1 A1", why="M1: differentiation attempted with at least one term correct; A1: both terms correct."),
      dict(text="At a stationary point dy/dx = 0, so 6x − 48/x² = 0", mark="M1", why="The '= 0' condition must be seen: 'Determine' means working is needed."),
      dict(text="6x³ = 48 ⇒ x³ = 8 ⇒ x = 2", mark="A1", why="Correct x from a correctly cleared equation."),
      dict(text="y = 3(2)² + 48/2 = 12 + 24 = 36, so the stationary point is (2, 36)", mark="A1", why="Substitute back into y, not dy/dx, and give the point as a pair.")]),
  extra_models=[
    dict(
      question="Particle A, mass 3 kg, lies on a smooth horizontal table. It is joined by a light inextensible string passing over a smooth pulley at the edge to particle B, mass 2 kg, which hangs freely. The system is released from rest. Find the acceleration of the particles and the tension in the string. [6]",
      marks=6,
      lines=[
        dict(text="Positive direction: B downwards, A towards the pulley.", mark="", why="State the convention once; it protects the sign of every term."),
        dict(text="B: 2g − T = 2a", mark="M1 A1", why="M1: N2L for one particle with the right number of terms and that particle's mass only; A1: correct."),
        dict(text="A: T = 3a", mark="A1", why="Equation for A correct (smooth table: no friction)."),
        dict(text="Add: 2g = 5a ⇒ a = 2(9.8)/5 = 3.92 m s⁻²", mark="M1 A1", why="M1: the pair solved simultaneously; A1: a = 3.92 using g = 9.8."),
        dict(text="T = 3 × 3.92 = 11.76 ≈ 11.8 N", mark="A1", why="Tension to 3 s.f.; a = 0 or a = g here would have scored M0.")]),
    dict(
      question="A bag has 5 red and 3 blue counters. Two are taken at random without replacement. Find the probability that one of each colour is taken. [3]",
      marks=3,
      lines=[
        dict(text="P(R then B) = 5/8 × 3/7 = 15/56", mark="M1", why="Product of the two probabilities, second one reduced (without replacement)."),
        dict(text="P(one of each) = P(RB) + P(BR) = 2 × 15/56", mark="M1", why="Both orders counted: the common slip is forgetting the factor 2."),
        dict(text="= 15/28 (≈ 0.536)", mark="A1", why="Exact fraction or 3 s.f.")])],
  ms_awards=[
    "M marks for a method applied to this problem (a substituted formula, an equation set up), not a formula quoted; slips are condoned inside the M mark.",
    "A marks for correct values, usually 'awrt' 3 s.f.; an A mark is never given without its M mark, and dep* marks fall with the starred mark.",
    "B1 for single facts and one-step reads (a mean from a table, a probability from a two-way table, the normal reaction).",
    "FT is allowed only where the scheme says so (often from an earlier part); otherwise later A marks need correct earlier values.",
    "Correct answer alone earns full marks only when the part is not DR, 'Determine' or 'Show'; schemes then give 0 or a special case B1 for an answer with no working.",
    "Exactness: where the question or scheme says exact (surd, ln, fraction), a decimal loses the A1 even from correct working."],
  habits=[
    "Write the condition or law as words-plus-equation before using it (dy/dx = 0; N2L for B; P(X = 2) = …).",
    "Draw the diagram the question did not: force diagram, sample-space grid, labelled triangle, sketch of the region.",
    "State the sign convention in mechanics and keep it.",
    "Store calculator values; round once at the end to 3 s.f.",
    "Re-read the last line of the question and answer that quantity with units if asked.",
    "When a later part depends on an earlier answer you could not get, invent a sensible value and continue: method marks are still available."],
  lost=[
    "p2 nov2020 10(c), p2 jun2022 11(c): net displacement given as total distance; split at v = 0 and add magnitudes.",
    "p1 nov2020 5(c), p2 jun2019 7: one integral across a root; regions below the axis must be found separately.",
    "p2 jun2025 11(b), p2 jun2024 10(c): old acceleration used after the string broke (M0 for the phase).",
    "p1 jun2019 12, p1 nov2020 11(b): outcomes not listed systematically, so cases or orders were missed.",
    "p1 jun2024 11(a)(ii): grouped standard deviation formula not known; examiners say it can be required without calculator functions.",
    "p1 jun2023 10(c), p1 jun2025 9(d): outlier test asserted without the fences (mean ± 2sd or Q ± 1.5 IQR) being shown.",
    "p2 jun2022 7(b), p2 jun2025 3(b): exact sine required but a calculator decimal was given.",
    "p2 jun2024 2(a), p2 jun2018 1(i): acute angle given where the obtuse one was required; check 180° − θ.",
    "p2 nov2020 9(a), p2 nov2020 9(c): F = ma for one body using the whole system's mass or missing a force.",
    "p1 nov2020 4(b): exact value computed on the calculator instead of through the given expansion (route specified, so 0)."],
  examples=[(1,"jun2023","9(a)"),(1,"jun2024","5(a)"),(2,"jun2023","11(b)"),(1,"jun2025","9(d)"),(2,"nov2020","10(c)"),(1,"jun2019","12"),(1,"jun2023","8"),(2,"jun2025","11(b)")])

C['solve'] = dict(
  label="Solve an equation or inequality",
  recognise=dict(
    command_words=["Solve", "Find (the values / set of values)", "Determine", "Hence solve", "Hence find"],
    mark_pattern="M1 A1 A1 (method, then one A per root or per pair of roots); B1 for rejecting an impossible root; B1 for set or interval notation",
    notes="The answer is a set: all roots in an interval, a range of k, both intersection points. Nearly half (29 of 65 parts) are DR, the highest rate of any type, so calculator roots alone often score 0. Inequalities need the region and, when asked, set notation with ∪."),
  what_to_write=[
    "Rearrange to one side = 0 (or one log = one log, one power = one power). Write that line.",
    "Spot a hidden quadratic: in sin x, cos x, e^x, 2^x, √x, x³ or (x + 2)². Introduce a letter (u = e^x) and write the quadratic in u.",
    "Solve it by hand: write the factorised form or the formula with numbers in. Under DR this line is compulsory.",
    "Convert every root back to the original variable (x = u², x = ln u, sin x = u). A value of the substitute letter is not an answer.",
    "Reject impossible roots in words: 'sin x = 2 has no solutions since −1 ≤ sin x ≤ 1', 'e^y > 0 so reject', 'x > 0 for ln x', 'length > 0'. A cross-out alone can lose the B1.",
    "Trig: rewrite the interval for the compound angle (0 ≤ 3x < 1080 for 0 ≤ x < 360), list every angle there with the symmetry of the graph, then transform back. Factorise rather than divide by sin x (dividing loses sin x = 0).",
    "Delete values outside the interval; extra values inside it lose the final A1.",
    "Inequalities: find the critical values, sketch the parabola or graph, choose inside or outside, then write it: 'a < x < b' for one region; 'x < a or x > b' for two. Never 'a > x > b' or 'x > a and x < b' for two regions.",
    "Set notation when asked: {x : x < −3} ∪ {x : x > 2}; interval notation when asked: (2, 5/2]. Use ≤ when the boundary is included (tangent case, 'at most').",
    "Impose the context: lengths positive, t ≥ 0, x in the stated domain. Give exact answers (surds, ln) when asked; otherwise 3 s.f."],
  model=dict(
    question="In this question you must show detailed reasoning. Solve 2cos²x + 3 sin x = 0 for 0° ≤ x < 360°. [5]",
    marks=5,
    lines=[
      dict(text="2(1 − sin²x) + 3 sin x = 0", mark="M1", why="cos²x = 1 − sin²x used to get one trig function."),
      dict(text="2sin²x − 3 sin x − 2 = 0", mark="A1", why="Correct three-term quadratic in sin x, = 0 written."),
      dict(text="(2 sin x + 1)(sin x − 2) = 0", mark="M1", why="Factorisation shown: DR forbids solving the quadratic on the calculator only."),
      dict(text="sin x = 2 has no solutions since −1 ≤ sin x ≤ 1", mark="B1", why="Impossible root rejected with a reason, not just crossed out."),
      dict(text="sin x = −1/2: principal value −30°, so x = 180 + 30 = 210° or x = 360 − 30 = 330°", mark="A1", why="Both angles in range and no extras.")]),
  extra_models=[
    dict(
      question="In this question you must show detailed reasoning. Solve 2x² − 5x − 12 > 0, giving your answer in set notation. [4]",
      marks=4,
      lines=[
        dict(text="2x² − 5x − 12 = (2x + 3)(x − 4)", mark="M1", why="Factorisation attempted and shown."),
        dict(text="Critical values x = −3/2 and x = 4", mark="A1", why="Both critical values."),
        dict(text="Positive quadratic is > 0 outside the roots: x < −3/2 or x > 4", mark="A1", why="Correct regions ('or', not 'and')."),
        dict(text="{x : x < −3/2} ∪ {x : x > 4}", mark="B1", why="Set notation with braces and union.")]),
    dict(
      question="Find the exact solutions of 5^(2x) − 7 × 5^x + 12 = 0. [4]",
      marks=4,
      lines=[
        dict(text="Let u = 5^x: u² − 7u + 12 = 0", mark="M1", why="Hidden quadratic recognised (5^(2x) = (5^x)²)."),
        dict(text="(u − 3)(u − 4) = 0 ⇒ u = 3 or u = 4", mark="A1", why="Both values of u."),
        dict(text="5^x = 3 ⇒ x = ln 3/ln 5 (= log₅3)", mark="M1", why="Logs taken to return to x."),
        dict(text="x = ln 3/ln 5 or x = ln 4/ln 5 (0.683, 0.861)", mark="A1", why="Both exact values; decimals only as a check.")])],
  ms_awards=[
    "M1 for a correct method on the right equation (identity used, quadratic factorised or formula with numbers, logs taken), often allowing one sign slip.",
    "A1 for each correct root or pair; the last A1 usually needs 'no extra solutions in range' (values outside the interval are ignored).",
    "B1 for explicitly rejecting an impossible root (sin x = −3, e^(x/2) = −1, x^(3/2) = −1, (x + 2)² = −2), sometimes with a stated reason.",
    "B1 for the final notation when set or interval notation is requested; an intersection ∩ or missing braces loses it.",
    "Under DR: answer-only responses score 0 or a special case B1/B2; trial and improvement scores 0.",
    "Exact answers (surd, ln, fraction) are cao where the question asks for them."],
  habits=[
    "Write '= 0' on the rearranged line and name the substitution (u = …).",
    "Keep ± when you square-root (tan²x = 1/2 gives tan x = ±1/√2).",
    "Make a two-row list for trig: compound-angle values, then x values; tick each is in range.",
    "Sketch the curve for every quadratic inequality before choosing the region.",
    "Check each answer in the original equation, especially after squaring (extraneous roots).",
    "With 'Hence', use the earlier result (identity, factor, quadratic) visibly; starting again often earns nothing."],
  lost=[
    "p1 jun2024 1, p1 jun2025 6(b): DR log equations answered without the intermediate log or index line (0 or capped).",
    "p1 jun2022 4(b), p1 jun2019 3(b): sin x = −3 crossed out without saying why (B1 lost).",
    "p1 jun2018 3(ii), p2 nov2021 5(b): range not extended for 3θ, so a root was missed.",
    "p1 jun2023 1(b): only the positive root of tan²x taken, missing 145°.",
    "p2 jun2024 3(b), p2 jun2022 1: correct critical values but set notation wrong ({k > 0.5 or …}, ∩ instead of ∪).",
    "p1 jun2018 2(ii): 'x > −2 or x < 3' for a single interval (A0).",
    "p2 jun2025 5: quadratic inequality solved but the context x > 2 (positive length) not imposed, and wrong brackets.",
    "p2 jun2023 8, p2 jun2022 2: stopped at √a or √x instead of a or x; quadratic solved by calculator under DR.",
    "p1 jun2019 7(c): logs taken of a sum instead of spotting a quadratic in e^(x/2)."],
  examples=[(1,"jun2018","2(ii)"),(2,"jun2024","3(b)"),(1,"jun2022","4(b)"),(1,"jun2024","7(b)"),(2,"jun2025","5"),(1,"jun2019","7(c)"),(2,"jun2023","8")])

C['show-that'] = dict(
  label="Show that … (given answer)",
  recognise=dict(
    command_words=["Show that", "Hence show that", "Use the factor theorem to show", "Verify", "Give evidence"],
    mark_pattern="M1 A1 (AG); longer: B1 M1* M1dep* A1 (AG). The last mark is almost always the A1 for reaching the printed result",
    notes="The result is printed, so marks are for the route. Schemes say 'AG: sufficient working' or 'must see intermediate step'. A correct-looking final line after a jump, a fudge or backward working scores the M marks at most. 8 of 42 parts are also DR."),
  what_to_write=[
    "Start from the information given (the equation, the model, the definition), never from the printed answer.",
    "Write every manipulation as its own line: substitute the identity, multiply through by the denominator, collect terms, expand brackets fully, simplify. At least one line must sit between your last method step and the printed result.",
    "Name each identity or law the first time you use it (tan x = sin x/cos x; sin²x = 1 − cos²x; log a + log b = log ab; log 8 = 3 log 2).",
    "Keep exact values throughout: surds, fractions, ln. Decimals do not show equality (√65 = √65, not 8.06 = 8.06).",
    "If you expand pieces separately, recombine them explicitly in one line before the result.",
    "Copy the printed result exactly, including '= 0', the variable letter and the order of terms.",
    "Finish with a conclusion when the statement is a claim: '… = 0, so (x − 3) is a factor'; '1.97 < 2, so P stops before the pulley'; 'Δ < 0, so only one real root'.",
    "Verifying is allowed only when the question allows it, and then every condition must be checked with working and a closing sentence.",
    "Inequality show-thats: reverse the sign when multiplying or dividing by a negative and show that line; every line must be correct for the A1.",
    "Use the method named ('use the factor theorem': substitute, not long division). Under DR also show the arithmetic of substitutions (27 − 18 − 15 + 6 = 0).",
    "Even if you cannot show it, use the printed result in the next part: it is given so you can continue."],
  model=dict(
    question="The line y = kx − 2 does not meet the curve y = x² + 3x + 2. Show that k² − 6k − 7 < 0. [4]",
    marks=4,
    lines=[
      dict(text="x² + 3x + 2 = kx − 2", mark="", why="Equate the two expressions for y."),
      dict(text="x² + (3 − k)x + 4 = 0", mark="B1", why="Rearranged to = 0 with the x terms collected into one coefficient b = 3 − k."),
      dict(text="Discriminant: b² − 4ac = (3 − k)² − 4(1)(4)", mark="M1", why="b² − 4ac written on its own line with a = 1, b = 3 − k, c = 4 (not hidden inside the quadratic formula)."),
      dict(text="No intersection ⇒ (3 − k)² − 16 < 0", mark="M1", why="Condition for no real roots stated (< 0)."),
      dict(text="9 − 6k + k² − 16 < 0 ⇒ k² − 6k − 7 < 0 (as required)", mark="A1", why="Expansion shown before the printed inequality; all inequality work correct.")]),
  extra_models=[
    dict(
      question="Show that the equation 3 tan x sin x = 8 can be written as 3cos²x + 8cos x − 3 = 0. [3]",
      marks=3,
      lines=[
        dict(text="3 (sin x/cos x) sin x = 8", mark="M1", why="tan x = sin x/cos x used."),
        dict(text="3 sin²x = 8 cos x", mark="", why="Multiply through by cos x as a separate line: skipping it is the classic lost A1."),
        dict(text="3(1 − cos²x) = 8 cos x", mark="M1", why="sin²x = 1 − cos²x used."),
        dict(text="3 − 3cos²x − 8 cos x = 0 ⇒ 3cos²x + 8cos x − 3 = 0", mark="A1", why="Collected and multiplied by −1, matching the printed form with '= 0'.")]),
    dict(
      question="In this question you must show detailed reasoning. Use the factor theorem to show that (x − 3) is a factor of f(x) = x³ − 2x² − 5x + 6. [2]",
      marks=2,
      lines=[
        dict(text="f(3) = 3³ − 2(3²) − 5(3) + 6 = 27 − 18 − 15 + 6", mark="M1", why="Substitution of x = 3 with an intermediate line free of brackets and powers (DR)."),
        dict(text="= 0, so (x − 3) is a factor of f(x)", mark="A1", why="'= 0' seen and the conclusion stated in words.")])],
  ms_awards=[
    "M marks for each key step of the route (identity used, logs combined, discriminant formed, N2L written, substitution made); these can be earned even if the end is not reached.",
    "The final A1 (or E1) is 'AG: sufficient working': it needs a correct line immediately before the printed result and no errors anywhere.",
    "'49 = 49' or a calculator value without the simplification step scores A0; decimal comparison where exactness is needed scores A0.",
    "A conclusion statement is often a separate mark (E1/A1): factor, collinear, minimum, inequality comparison.",
    "Alternative routes (verification, whole-system N2L, gradient methods) are credited only if complete; the scheme lists what each must show.",
    "Where a method is named (factor theorem, first principles), other methods score 0."],
  habits=[
    "Plan backwards on scrap, write forwards on the page.",
    "One operation per line; no arrows that skip algebra.",
    "Underline or box the identity you are about to use.",
    "Write the printed result word for word as the last line, then the concluding sentence.",
    "Check signs on every line: a fudge to the given answer loses the A1 even when the end looks right.",
    "Mechanics show-thats: diagram, positive direction, separate equations per particle, then solve."],
  lost=[
    "p2 jun2025 3(a): cosine rule written then the given 2/3 stated without the simplification step (A0).",
    "p2 jun2024 11(a): s = vt used for variable velocity and the cubic fudged; working backwards from 35.4.",
    "p2 jun2024 3(a): discriminant applied before rearranging, or inequality not reversed when multiplying by −1.",
    "p2 nov2020 4(a): long division instead of the named factor theorem scored 0; no intermediate line under DR.",
    "p1 jun2024 7(a): expansions with dropped or reappearing terms 'recombined' into the given quartic.",
    "p1 jun2025 7(b), p1 jun2023 2(a)(i): parallel vectors shown but no shared point and no conclusion, so collinearity not established.",
    "p2 jun2023 11(c): new deceleration after the string broke not found, and no comparison 1.97 < 2.",
    "p2 jun2022 6(c): quadratic solved by calculator without showing both roots and rejecting x = 6.",
    "p2 jun2018 11(a)(i): speed 4 claimed without explaining why u = −4 (sign chosen to fit)."],
  examples=[(2,"jun2023","6(a)"),(1,"specimen","6(a)"),(2,"jun2018","7(i)"),(2,"jun2024","3(a)"),(1,"jun2025","7(a)"),(2,"nov2020","4(a)"),(2,"jun2024","11(a)"),(2,"jun2023","11(c)")])

C['hypothesis-test'] = dict(
  label="Binomial hypothesis test",
  recognise=dict(
    command_words=["Test", "Carry out the test", "Use a binomial model to test", "Determine (the critical / rejection region)", "Write down (the hypotheses)"],
    mark_pattern="B1 B1 M1 A1 A1 M1 A1 for a full 7-mark test: H0, H1 with p defined, distribution and tail, probability, comparison, decision, conclusion in context",
    notes="Only in Paper 1 Section B and always binomial. A full test is worth 7 marks (5 when the hypotheses were asked earlier). The structure is fixed, so the marks are very learnable: the 11 parts average 5.9 marks, the highest of any type."),
  what_to_write=[
    "Hypotheses: 'H0: p = 0.35, H1: p > 0.35' using the decimal from the claim (not a percentage, not X, not the sample proportion).",
    "Define p on the same line: 'where p is the proportion of all [population] who [property]' (population, not sample).",
    "Choose the tail from the claim's wording: increased/more → >, decreased/less → <, changed/different → ≠ (two-tailed).",
    "State the model under H0 with the observed value: 'Under H0, X ~ B(40, 0.35); observed x = 19'. Use exactly n from the sample and p from H0.",
    "Write the tail probability as an event, never a point probability: upper tail P(X ≥ 19) = 1 − P(X ≤ 18) = 0.0699; lower tail P(X ≤ 6) = 0.0345. Give 3 s.f. or 4 d.p.",
    "Compare explicitly with the level: '0.0699 > 0.05'. Two-tailed: compare each tail with half the level (0.025 for 5%).",
    "Decision about H0 only: 'Reject H0' or 'Do not reject H0' (recent schemes refuse 'reject H1').",
    "Conclusion in context and non-definite, matching H1's direction: 'There is insufficient evidence at the 5% level to suggest that the proportion of … has increased.' Never 'proves', 'is', 'has not increased'.",
    "Critical region ('Determine'): show the two cumulative probabilities either side of the level, e.g. P(X ≤ 5) = 0.0480 < 0.05 and P(X ≤ 6) = 0.1034 > 0.05, then 'critical region X ≤ 5'.",
    "Assumption or criticism parts: independence of trials and constant probability, said in context (whether one shopper buys is independent of another)."],
  model=dict(
    question="A shop claims that 35% of visitors to its website buy something. After a redesign, 19 of a random sample of 40 visitors buy something. Test at the 5% significance level whether the proportion who buy has increased. [7]",
    marks=7,
    lines=[
      dict(text="H0: p = 0.35", mark="B1", why="Null hypothesis about the parameter, as a decimal."),
      dict(text="H1: p > 0.35, where p is the proportion of all visitors to the website who buy something", mark="B1", why="One-tailed in the claimed direction, with p defined for the population."),
      dict(text="Under H0, X ~ B(40, 0.35), where X is the number in the sample who buy; observed x = 19", mark="M1", why="Distribution with n and p from H0 and the observed value."),
      dict(text="P(X ≥ 19) = 1 − P(X ≤ 18) = 1 − 0.9301 = 0.0699", mark="A1", why="Correct upper-tail probability (not P(X = 19), not 1 − P(X ≤ 19))."),
      dict(text="0.0699 > 0.05", mark="A1", why="Explicit comparison with the significance level."),
      dict(text="Do not reject H0.", mark="M1", why="Decision phrased about H0 and consistent with the comparison."),
      dict(text="There is insufficient evidence at the 5% level to suggest that the proportion of visitors who buy something has increased.", mark="A1", why="Non-definite, in context, about the proportion, matching the direction of H1.")]),
  extra_models=[
    dict(
      question="A spinner is designed so that P(red) = 0.25. In 30 spins it lands on red 13 times. Test at the 5% level whether the probability of red is different from 0.25. [7]",
      marks=7,
      lines=[
        dict(text="H0: p = 0.25", mark="B1", why="Null hypothesis."),
        dict(text="H1: p ≠ 0.25, where p is the probability that the spinner lands on red", mark="B1", why="'Different' means two-tailed; p defined."),
        dict(text="Under H0, X ~ B(30, 0.25); observed x = 13 (above the expected 7.5, so use the upper tail)", mark="M1", why="Model stated; the tail chosen by comparing with np."),
        dict(text="P(X ≥ 13) = 1 − P(X ≤ 12) = 0.0216", mark="A1", why="Correct tail probability."),
        dict(text="Two-tailed, so compare with 0.025: 0.0216 < 0.025", mark="A1", why="Half the significance level in each tail."),
        dict(text="Reject H0.", mark="M1", why="Decision about H0."),
        dict(text="There is sufficient evidence at the 5% level to suggest that the probability of the spinner landing on red is not 0.25.", mark="A1", why="Non-definite and in context; 'not 0.25' fits a two-tailed H1.")]),
    dict(
      question="X ~ B(50, 0.2). A test of H0: p = 0.2 against H1: p < 0.2 is carried out at the 5% level. Determine the critical region, showing the relevant probabilities. [3]",
      marks=3,
      lines=[
        dict(text="Lower tail: find the largest c with P(X ≤ c) ≤ 0.05", mark="M1", why="Cumulative probabilities attempted in the correct tail."),
        dict(text="P(X ≤ 5) = 0.0480 < 0.05 and P(X ≤ 6) = 0.1034 > 0.05", mark="A1", why="Both probabilities either side of 5% are shown ('Determine')."),
        dict(text="Critical region: X ≤ 5", mark="A1", why="Region stated with the inequality.")])],
  ms_awards=[
    "B1 H0 and B1 H1: undefined p, p as a percentage, X instead of p or the wrong tail each cost a mark (two errors B0 B0).",
    "M1 for the binomial with correct n and p and the observed value; A1 for the cumulative tail probability (2 s.f. accepted); a point probability caps the attempt.",
    "A1 for an explicit comparison with the correct level (half the level each side for two-tailed).",
    "M1 for the decision about H0; 'accept H0' tolerated, 'reject H1' refused from 2024.",
    "A1 for the conclusion in context, non-assertive, about the proportion, and only from correct working.",
    "Using the wrong p in the distribution (e.g. 0.1 for 0.097) gives max B1 B1 M0 A0 A0 M1 A1."],
  habits=[
    "Learn the seven lines as a template and write all seven every time.",
    "Write P(X ≥ x) = 1 − P(X ≤ x − 1) before typing into the calculator.",
    "Compare the observed value with the mean np to see which tail you are in.",
    "Use 'evidence to suggest' in every conclusion; copy the population and property from the question.",
    "For a critical region always show the probability just inside and just outside the boundary."],
  lost=[
    "p1 jun2018 12: p undefined, P(X = 36) used, and conclusion stated as a fact.",
    "p1 jun2019 11(b): P(X ≤ 51) or 1 − P(X ≤ 51) used instead of 1 − P(X ≤ 50); 'accept H0' and definite conclusions.",
    "p1 jun2022 9(b): H0 rejected although 0.055 > 0.05; no explicit comparison written.",
    "p1 jun2026 11(b)(i): two-tailed test compared with 0.05 instead of 0.025.",
    "p1 jun2025 12(b): conclusions overstated ('the proportion is 1/3') or about the number instead of the proportion.",
    "p1 nov2021 12(c): critical region stated without both boundary probabilities ('Determine').",
    "p1 nov2020 10(a): point probability P(X = 1) used instead of P(X ≤ 1)."],
  examples=[(1,"nov2021","12(b)"),(1,"jun2024","13(b)"),(1,"jun2019","11(b)"),(1,"jun2018","12"),(1,"nov2021","12(c)"),(1,"jun2026","11(b)(i)")])

C['prove'] = dict(
  label="Prove / disprove",
  recognise=dict(
    command_words=["Prove", "Hence prove", "Show that … for all", "Give a counter-example to disprove", "Show by counter-example"],
    mark_pattern="M1 M1 A1 A1 E1 for exhaustion; M1* dM1 A1 for identities; B1 or M1 E1 for a counter-example. The E1 is the concluding sentence",
    notes="A general statement: about all integers, all angles (identity ≡), all a and b, or all parallelograms. Numerical examples never prove; one example is enough to disprove. 6 of 13 parts are difficulty 3, and examiners rated more than half poor."),
  what_to_write=[
    "Decide the kind: deduction (one general algebraic argument), exhaustion (split into all cases), counter-example (one specific case that fails), or identity (work one side into the other).",
    "Define your letters: 'Let the odd numbers be 2n − 1 and 2n + 1, where n is an integer'. Use a new letter, not one already in the question.",
    "Exhaustion: list every case (n even: n = 2k; n odd: n = 2k + 1; or 3k, 3k + 1, 3k + 2) and treat each one fully.",
    "Expand and simplify, then factor out the number you need: 8n, 4(k² + k) + 2, 3(…) + 1, 2(…) + 1.",
    "Say why the bracket is an integer ('k² + k is an integer since k is') and what that means ('so the expression is 2 more than a multiple of 4, not a multiple of 4').",
    "Inequalities: rearrange to (difference) = (perfect square)/positive ≥ 0 and state 'a square is never negative'. Work from a true statement, not from the result.",
    "Identities: start from the more complicated side, combine fractions over a common denominator, use sin² + cos² = 1 or tan = sin/cos, factorise, cancel only factors, and show the line before the result.",
    "Counter-example: give the specific value, show the calculation that breaks the claim (85 = 5 × 17; 2³ < 3²) and write 'so the statement is false'. Make sure the value satisfies the conditions (genuinely irrational, odd, positive).",
    "End with one concluding sentence that restates what was proved in the question's words.",
    "Vector proofs: express each relevant vector in the given vectors, show one is a scalar multiple of another, mention the shared point, conclude."],
  model=dict(
    question="Prove that the difference between the squares of two consecutive odd numbers is always a multiple of 8. [4]",
    marks=4,
    lines=[
      dict(text="Let the consecutive odd numbers be 2n − 1 and 2n + 1, where n is an integer.", mark="M1", why="General algebraic form for the numbers (not examples)."),
      dict(text="(2n + 1)² − (2n − 1)² = (4n² + 4n + 1) − (4n² − 4n + 1)", mark="M1", why="Both squares expanded correctly and subtracted."),
      dict(text="= 8n", mark="A1", why="Simplified to a multiple of 8."),
      dict(text="n is an integer, so 8n is a multiple of 8. Hence the difference of the squares of any two consecutive odd numbers is a multiple of 8.", mark="E1", why="Integer stated and conclusion in the question's words.")]),
  extra_models=[
    dict(
      question="Prove by exhaustion that n² + n + 1 is odd for every integer n. [4]",
      marks=4,
      lines=[
        dict(text="Case 1, n even: n = 2k (k an integer). n² + n + 1 = 4k² + 2k + 1 = 2(2k² + k) + 1", mark="M1", why="Even case set up and written as 2(integer) + 1."),
        dict(text="Case 2, n odd: n = 2k + 1. n² + n + 1 = 4k² + 4k + 1 + 2k + 1 + 1", mark="M1", why="Odd case expanded."),
        dict(text="= 4k² + 6k + 3 = 2(2k² + 3k + 1) + 1", mark="A1", why="Written as 2(integer) + 1."),
        dict(text="2k² + k and 2k² + 3k + 1 are integers, so in both cases n² + n + 1 is one more than an even number. Every integer is even or odd, so n² + n + 1 is always odd.", mark="E1", why="Both cases covered and the conclusion stated.")]),
    dict(
      question="Show by counter-example that the statement '2ⁿ + 1 is prime for every positive integer n' is false. [2]",
      marks=2,
      lines=[
        dict(text="n = 3: 2³ + 1 = 9 = 3 × 3", mark="M1", why="A specific value with the factorisation shown (not just 'not prime')."),
        dict(text="9 is not prime, so the statement is false.", mark="E1", why="Explicit conclusion.")])],
  ms_awards=[
    "M1 for a correct general form (2n + 1, 3k + 1, consecutive integers n, n + 1, n + 2) or for the first identity substitution.",
    "A1 marks for each case expanded correctly and written in the target form.",
    "E1 (dependent on all previous marks) for the conclusion, including the reason the bracket is an integer.",
    "Numerical checks score 0; using the same letter as the question (N = 3p + 1 for N² = 3p + 1) caps the marks.",
    "For identities 'must see the line before the answer'; '=' is accepted for '≡'.",
    "For counter-examples the failing calculation and a comment ('so the sum is rational') are both needed."],
  habits=[
    "Write 'where k is an integer' every time you introduce a letter.",
    "Count the cases before you start and tick them off.",
    "Finish every proof with 'Hence …' restating the claim.",
    "Factorise before cancelling; never cross out matching terms.",
    "For a disproof, check the example meets every condition in the statement."],
  lost=[
    "p1 jun2018 5: only the 3k + 1 case, letter p reused, examples instead of algebra (rated poor).",
    "p1 jun2019 5(b): 4(k² + k) + 2 reached but no reason given why it is not a multiple of 4.",
    "p1 jun2023 7(a)(ii): the inequality was assumed, or (a − b)²/4 reached without saying it is ≥ 0.",
    "p2 jun2022 3: 1/3 + 2/3 or √4 + √9 used as 'irrational' numbers.",
    "p1 nov2020 3(b): terms cancelled instead of factors in a trig identity.",
    "p1 jun2018 7(b): midpoint assumed instead of derived; 'bisect' confused with 'perpendicular'.",
    "p1 jun2019 5(a): counter-example 85 given without a factorisation."],
  examples=[(1,"nov2021","8(a)"),(1,"jun2019","5(a)"),(1,"jun2023","1(a)"),(2,"jun2022","3"),(1,"jun2019","5(b)"),(1,"jun2018","5"),(1,"jun2023","7(a)(ii)"),(1,"nov2020","3(b)")])
