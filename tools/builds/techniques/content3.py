
# Lessons 9-12
def ev(p, s, q): return {"paper": p, "slug": s, "q": q}
L = []

L.append({
"id": "logs-models",
"title": "Logarithms with exponential models: solve them and straighten them",
"organising_idea": "Taking logs turns multiplication into addition and powers into multiples: log(k·aᵗ) = log k + t log a. So an exponential model becomes a straight line when you plot log y against t, and a power model y = kxⁿ becomes a straight line when you plot log y against log x. The gradient and intercept of that line are the logs of the model's constants, and the same log laws solve 'when does the model reach …?'.",
"spot": [
 "'Show that plotting log₁₀P against t gives a straight line.'",
 "A table or graph of log values with a line of best fit: 'estimate k and a'.",
 "'State what should be plotted to obtain a straight line' for Q = aPⁿ.",
 "'Using logarithms, find when the value first exceeds £500' (an unknown in the exponent).",
 "A model such as T = 25 + ae^(−kt): initial value (t = 0), long-term value (t → ∞), rate of change (differentiate).",
 "'Explain why this prediction may be unreliable' after reading beyond the data (extrapolation)."
],
"why_it_works": [
 "Concrete case: y = 16 × 1.4ᵗ. At t = 0, 1, 2, 3 the values are 16, 22.4, 31.4, 43.9: not a straight line. Their base-10 logs are 1.204, 1.350, 1.496, 1.643: they go up by the same 0.146 (= log 1.4) each step, so (t, log y) is a straight line with gradient log 1.4 and intercept log 16.",
 "Premise 1 (definition): log_b y = x means bˣ = y. A logarithm is the inverse of an exponential; base 10 (log) and base e (ln) are the two used.",
 "Premise 2 (established result, from the index laws): log(MN) = log M + log N, because bᵐ·bⁿ = bᵐ⁺ⁿ; and log(Mⁿ) = n log M, because (bᵐ)ⁿ = bᵐⁿ.",
 "Exponential model y = kaᵗ: log y = log k + t log a. Compare with Y = mX + c: Y = log y, X = t, gradient m = log a, intercept c = log k. So exponential data plot as a straight line of log y against t; and a straight line on that plot means the data are exponential.",
 "Power model y = kxⁿ: log y = log k + n log x. Now both axes are logs: Y = log y, X = log x, gradient n, intercept log k.",
 "Recovering the constants: a = 10^(gradient), k = 10^(intercept) for base 10 (or e^(…) for ln). The gradient is log a, not a.",
 "Solving: aᵗ = b gives t log a = log b, so t = log b / log a. The log law moves the unknown out of the exponent.",
 "Rates (established result): d/dt(e^(kt)) = ke^(kt). So for m = 150e^(2t), dm/dt = 2m: the rate of growth is proportional to the current size (P2 specimen 3(a)). 'Initial' means t = 0, where e⁰ = 1.",
 "Provenance: John Napier published logarithms in 1614 to turn astronomers' multiplications into additions; Henry Briggs produced base-10 tables in 1617. Plotting logs to detect power laws is how Kepler's third law (T² ∝ r³) shows up as a straight line of gradient 1.5.",
 "⚠ A line of best fit drawn on log axes fits log y, not y, so it weights errors differently; fine at AS. ⚠ Any model is only supported over the range of the data: predictions outside it are extrapolation."
],
"method": [
 {"step": 1, "do": "Take logs of the model and apply the product law and the power law as two separate written steps; end in the form Y = mX + c and name Y, X, m, c.", "why": "There is no mark for just log P = log(kaᵗ) (P1 jun2022 6(b)(i)); each law is a step."},
 {"step": 2, "do": "Read the gradient from two well-separated points on your line, and the intercept where X = 0 (check the axis starts at 0).", "why": "Points must be on your line of best fit, not from the table (P1 jun2022 6(b)(iii))."},
 {"step": 3, "do": "Undo the logs: a = 10^gradient, k = 10^intercept.", "why": "'Taking the gradient as q rather than log q' and 'using the intercept as p without 10^' were the specimen's pitfalls (P2 specimen 5(b))."},
 {"step": 4, "do": "To solve for the exponent, isolate the exponential term first, then take logs of both sides.", "why": "From 100eᵗ = 9000 divide first: eᵗ = 90, not 900 (P1 jun2022 6(a)(ii))."},
 {"step": 5, "do": "Interpret the number in context: whole weeks or years, rounding in the direction the question needs ('first exceeds' rounds up).", "why": "P2 specimen 3(c) (t = 2.995 means week 3); P1 jun2026 7(b) (remember the first 2 years)."},
 {"step": 6, "do": "Comment on reliability when predicting: inside or outside the data range, and any model assumption.", "why": "Extrapolation is the expected comment (P2 specimen 5(c))."}
],
"worked": [
 {"question": "A quantity y is modelled by y = abᵗ, where a and b are constants. A graph of log₁₀ y against t is a straight line passing through (2, 1.5) and (10, 2.7). (a) Show that log₁₀ y = log₁₀ a + t log₁₀ b. [2] (b) Find a and b, giving your answers to 3 significant figures. [3] (c) Use the model to predict y when t = 12, and comment on the reliability. [2]",
  "lines": [
   {"text": "log y = log(abᵗ) = log a + log bᵗ", "mark": "M1", "why": "Product law: log of a product is the sum of the logs."},
   {"text": "= log a + t log b, a straight line in t with gradient log b and intercept log a", "mark": "A1", "why": "Power law; then match to Y = mX + c."},
   {"text": "Gradient = (2.7 − 1.5)/(10 − 2) = 0.15", "mark": "M1", "why": "Two points on the line."},
   {"text": "1.5 = 0.15 × 2 + c, so the intercept is 1.2", "mark": "A1", "why": "Substitute one point into Y = 0.15X + c."},
   {"text": "b = 10^0.15 = 1.41 and a = 10^1.2 = 15.8", "mark": "A1", "why": "Undo the logs; the gradient is log b, not b."},
   {"text": "t = 12: log y = 1.2 + 0.15 × 12 = 3.0, so y = 1000", "mark": "B1", "why": "Use the line, then undo the log."},
   {"text": "t = 12 is outside the data (t from 2 to 10), so this is an extrapolation and may be unreliable", "mark": "E1", "why": "The expected comment on a prediction outside the data."}
  ],
  "answer": "a = 15.8, b = 1.41; y ≈ 1000 (extrapolation)"},
 {"question": "Two variables are thought to satisfy y = kxⁿ. A graph of log₁₀ y against log₁₀ x is a straight line with gradient 1.5 that passes through the point (0.5, 1.9). Find n and k. [4]",
  "lines": [
   {"text": "log y = log k + n log x", "mark": "M1", "why": "Logs of the power model: Y = log y, X = log x."},
   {"text": "n = gradient = 1.5", "mark": "A1", "why": "The power is the gradient itself (no 10^ for n)."},
   {"text": "1.9 = log k + 1.5 × 0.5, so log k = 1.15", "mark": "M1", "why": "The point lies on the line."},
   {"text": "k = 10^1.15 = 14.1", "mark": "A1", "why": "Undo the log for the constant."}
  ],
  "answer": "n = 1.5, k = 14.1"},
 {"question": "The temperature of a drink, T °C, t minutes after it is made, is modelled by T = 20 + 60e^(−0.05t). (a) State the initial temperature and find the initial rate of change of temperature. [3] (b) Find, in minutes to 3 s.f., the time taken for the temperature to fall to 50 °C. [3]",
  "lines": [
   {"text": "t = 0: T = 20 + 60e⁰ = 80 °C", "mark": "B1", "why": "Initial means t = 0, and e⁰ = 1."},
   {"text": "dT/dt = 60 × (−0.05)e^(−0.05t) = −3e^(−0.05t)", "mark": "M1", "why": "A rate of change is a derivative: d/dt(e^(kt)) = ke^(kt). (Substituting t = 1 into T instead was the P2 jun2018 6(iii) error.)"},
   {"text": "At t = 0, dT/dt = −3: the drink is cooling at 3 °C per minute", "mark": "A1", "why": "Units and the meaning of the sign."},
   {"text": "50 = 20 + 60e^(−0.05t), so e^(−0.05t) = 1/2", "mark": "M1", "why": "Isolate the exponential before taking logs."},
   {"text": "−0.05t = ln(1/2), so t = 20 ln 2", "mark": "M1", "why": "ln undoes e."},
   {"text": "t = 13.9 minutes", "mark": "A1", "why": "3 s.f. with units, as asked."}
  ],
  "answer": "80 °C, −3 °C per minute; 13.9 minutes"}
],
"variations": [
 "Show the log form, plot, then estimate the constants from the line (P1 jun2022 6(b), P2 specimen 5).",
 "Power model: state what to plot and which feature gives n (P1 nov2021 7).",
 "Predict from the line and criticise the prediction (P2 specimen 5(c)).",
 "Solve an exponential model for t with ln (P1 jun2022 6(a)(ii), P2 jun2018 6(iv), P2 specimen 3(c)).",
 "Compound growth in two stages, then logs for 'first exceeds' (P1 jun2026 7(b)).",
 "Differentiate the model to use a given rate or to interpret dm/dt = 2m (P2 jun2018 6(iii), P2 specimen 3(a))."
],
"traps": [
 {"wrong": "log(kaᵗ) = log k × log aᵗ, or log P = t log(ka).", "right": "log(kaᵗ) = log k + t log a: product law, then power law.", "evidence": ev(1, "jun2022", "6(b)(i)")},
 {"wrong": "Taking the gradient as q (instead of log q), or the intercept as p without raising 10 to it.", "right": "q = 10^gradient, p = 10^intercept.", "evidence": ev(2, "specimen", "5(b)")},
 {"wrong": "Using table values that are not on your line of best fit to find k and a.", "right": "Read two points from your own line; the second constant only scored if the point was on the line.", "evidence": ev(1, "jun2022", "6(b)(iii)")},
 {"wrong": "Plotting log P on the vertical axis and still calling the gradient n.", "right": "For log Q = log a + n log P, plot log Q (vertical) against log P (horizontal); then n is the gradient.", "evidence": ev(1, "nov2021", "7(b)")},
 {"wrong": "Finding k from 'initial rate 15 °C per minute' by substituting t = 1 into T.", "right": "Rate means derivative: dT/dt = −75ke^(−kt), so 75k = 15 at t = 0, k = 1/5.", "evidence": ev(2, "jun2018", "6(iii)")},
 {"wrong": "Trial and improvement when the question says 'using logarithms', or forgetting the first 2 years.", "right": "Take logs: 1.015ⁿ > 1.3466 gives n > 19.99, so 20 more years after the first 2: 22 years. Trial and improvement scored 0.", "evidence": ev(1, "jun2026", "7(b)")},
 {"wrong": "Leaving t = 2.995 as the answer to 'in which week', or rounding it to week 4.", "right": "t = 2.995 is during the third week: week 3.", "evidence": ev(2, "specimen", "3(c)")}
],
"exam_technique": [
 "Show the two log laws as separate lines; then say explicitly 'this is of the form Y = mX + c with gradient … and intercept …'.",
 "Say which variable is on which axis whenever you name a gradient (P1 nov2021 7(b) note).",
 "Decimal or exact as asked. P1 jun2022 6(a)(ii) refused the exact 'ln 90' alone because a value was needed (4.50); P2 jun2024 5 required exact ln form. Read the instruction.",
 "Modelling answers need units (P2 jun2018 6(iv): final A1 needed minutes) and a sentence in context.",
 "'Using logarithms' is a method instruction: a log method must be seen."
],
"reasoning_checks": [
 {"question": "A graph of ln y against x is a straight line with gradient −0.4 and intercept 3. Write y in terms of x.", "answer": "ln y = 3 − 0.4x, so y = e^(3 − 0.4x) = e³e^(−0.4x) ≈ 20.1e^(−0.4x). The intercept gives the constant multiplier e³, the gradient gives the exponent's coefficient."},
 {"question": "Data: (x, y) = (1, 3), (2, 12), (4, 48). Is the relationship exponential (y = kaˣ) or a power law (y = kxⁿ)? Find it.", "answer": "Doubling x (1 → 2 and 2 → 4) multiplies y by 4 both times: that is a power law. n = log 4 / log 2 = 2 and k = 3, so y = 3x². An exponential would need equal multipliers for equal steps in x, but the step from 2 to 4 (size 2) gives the same ×4 as the step from 1 to 2 (size 1)."},
 {"question": "Why does a plot of y against log t not straighten y = kaᵗ?", "answer": "log y = log k + t log a is linear in t when the vertical variable is log y. The log must go on the side where the multiplication happens (y), and the exponent t stays as it is. Plotting y against log t gives a curve."}
]
})

L.append({
"id": "factor-theorem-chain",
"title": "Factor theorem → division → quadratic → roots → sketch or count",
"organising_idea": "A polynomial's roots and its linear factors are the same information: f(a) = 0 exactly when (x − a) is a factor. Find one root by trial, divide it out to leave a quadratic, factorise the quadratic or use its discriminant, and you have every real root. That is everything a sketch, a 'solve', a 'hence solve' in disguise, or a 'how many roots' question needs.",
"spot": [
 "'Show that (2x − 1) is a factor of f(x)' or 'use the factor theorem'.",
 "'Given that (x − 2) is a factor, find a.'",
 "'Factorise f(x) completely' or 'solve f(x) = 0'.",
 "'Hence solve' an equation with the same coefficients in sin t, e^(−t), 2ʸ or T (P1 jun2019 3(b), P2 nov2020 4(c), P2 jun2024 11(b)).",
 "'Sketch y = x(x − 3)²' or a cubic in factorised form: roots, touching points, orientation.",
 "'Show that f(x) = 0 has only one real root.'",
 "'For which k does f(x) = k have exactly one / three real roots?' or 'draw a suitable straight line to solve …'."
],
"why_it_works": [
 "Concrete case: f(x) = 2x³ − 3x² − 11x + 6. Trying x = 3: 54 − 27 − 33 + 6 = 0. So (x − 3) is a factor, and f(x) = (x − 3)(2x² + 3x − 2) = (x − 3)(2x − 1)(x + 2). The roots 3, 1/2, −2 and the y-intercept 6 are all a sketch needs.",
 "Premise 1 (established result, division): dividing a polynomial f(x) by (x − a) gives f(x) = (x − a)q(x) + R, with R a constant, because each step of long division lowers the degree by one.",
 "Step: put x = a: f(a) = 0 × q(a) + R = R. So f(a) is the remainder, and (x − a) is a factor exactly when f(a) = 0. This is the factor theorem. For a factor (bx − a), test f(a/b).",
 "Premise 2 (established result): if f has integer coefficients, any rational root p/q (in lowest terms) has p dividing the constant term and q dividing the leading coefficient. So trial values are ±1, ±2, ±3, … and fractions like ±1/2 when the leading coefficient is 2.",
 "Step: dividing out the factor leaves a quadratic. Its discriminant decides whether there are two, one or no further real roots; a negative discriminant means the cubic has exactly one real root (P2 jun2025 4(c)).",
 "Sketching facts: roots are x-intercepts; a squared factor (x − 3)² means the curve touches the axis there (the factor does not change sign); a positive leading coefficient means the cubic rises to the right; the y-intercept is f(0).",
 "Counting roots: solutions of f(x) = k are the x-coordinates where y = f(x) meets the horizontal line y = k. Solutions of f(x) = g(x) are where the two graphs meet.",
 "Provenance: Descartes stated the factor theorem in La Géométrie (1637), in the same book that introduced coordinate geometry.",
 "⚠ 'A cubic has three roots' counts complex and repeated roots. In the reals a cubic has one, two (one repeated) or three distinct roots — but always at least one, because it goes from −∞ to +∞ (or the reverse) without breaks."
],
"method": [
 {"step": 1, "do": "Substitute the value with the arithmetic written out, get 0, and write 'so (x − a) is a factor'.", "why": "The concluding statement is a mark (P1 specimen 6(a) E1; P2 jun2025 4(b)); 'use the factor theorem' means substitution, and long division scored 0 in P2 nov2020 4(a)."},
 {"step": 2, "do": "Divide by the factor (long division or comparing coefficients) to get the quadratic factor.", "why": "Calculator roots turned into factors scored 0 (P1 jun2022 2(b): M0A0A0)."},
 {"step": 3, "do": "Factorise the quadratic, or compute its discriminant if it does not factorise.", "why": "'Stopping at linear × quadratic is not complete factorisation' (P2 nov2020 4(b))."},
 {"step": 4, "do": "List all real roots (or state there are no more, with the discriminant).", "why": "P2 jun2025 4(c): the final A1 needed the negative discriminant and 'only one real root'."},
 {"step": 5, "do": "Sketch: orientation, intercepts labelled, touching at a repeated root.", "why": "P1 jun2018 6(ii) lost marks for crossing at the repeated root or drawing the cubic upside down."},
 {"step": 6, "do": "For 'hence': match the new equation to f with a block (x = sin t, e^(−t), 2ʸ), solve block = each root, reject impossible values.", "why": "P1 specimen 6(b) gave marks for 'connecting the trig equation to f(x)' and for explicitly using the discriminant to rule out more solutions."},
 {"step": 7, "do": "For 'how many roots of f(x) = k': sketch y = f(x) with its turning values and slide a horizontal line.", "why": "Using a discriminant on a cubic was a listed error (P1 jun2019 4(b))."}
],
"worked": [
 {"question": "f(x) = 2x³ − 3x² − 11x + 6. (a) Use the factor theorem to show that (x − 3) is a factor of f(x). [2] (b) Factorise f(x) completely. [2] (c) Sketch y = f(x). [1] (d) In this question you must show detailed reasoning. Hence solve 2(8ʸ) − 3(4ʸ) − 11(2ʸ) + 6 = 0. [3]",
  "lines": [
   {"text": "f(3) = 2(27) − 3(9) − 11(3) + 6 = 54 − 27 − 33 + 6 = 0", "mark": "M1", "why": "Substitution with the arithmetic shown."},
   {"text": "f(3) = 0, so (x − 3) is a factor of f(x)", "mark": "E1", "why": "The conclusion, citing the factor theorem."},
   {"text": "f(x) = (x − 3)(2x² + 3x − 2)", "mark": "M1", "why": "Compare coefficients: 2x² to make 2x³; −2 to make +6; then the x² term: −6x² + 3x² = −3x²."},
   {"text": "= (x − 3)(2x − 1)(x + 2)", "mark": "A1", "why": "Complete factorisation."},
   {"text": "Positive cubic crossing the x-axis at x = −2, 1/2 and 3, and the y-axis at 6", "mark": "B1", "why": "Orientation from the positive x³ coefficient; intercepts labelled."},
   {"text": "8ʸ = (2ʸ)³ and 4ʸ = (2ʸ)², so with u = 2ʸ the equation is f(u) = 0", "mark": "M1", "why": "Make the connection with (b) explicit."},
   {"text": "u = 3, 1/2 or −2; 2ʸ = −2 is impossible because 2ʸ > 0", "mark": "B1", "why": "Reject with the reason."},
   {"text": "2ʸ = 1/2 gives y = −1; 2ʸ = 3 gives y = log₂3 (= ln 3 / ln 2 ≈ 1.58)", "mark": "A1", "why": "Undo the block for each valid root."}
  ],
  "answer": "(x − 3)(2x − 1)(x + 2); y = −1 or y = log₂3"},
 {"question": "g(x) = x³ + x² + 2x + 2. (a) Show that (x + 1) is a factor of g(x). [1] (b) Show that g(x) = 0 has exactly one real root. [4]",
  "lines": [
   {"text": "g(−1) = −1 + 1 − 2 + 2 = 0, so (x + 1) is a factor", "mark": "B1", "why": "Factor (x + 1) means test x = −1, not x = 1."},
   {"text": "g(x) = x²(x + 1) + 2(x + 1)", "mark": "M1", "why": "Divide out the factor; here grouping the terms in pairs shows it directly."},
   {"text": "= (x + 1)(x² + 2)", "mark": "A1", "why": "The quadratic factor."},
   {"text": "For x² + 2 = 0: b² − 4ac = 0 − 8 = −8 < 0, so x² + 2 = 0 has no real roots", "mark": "M1", "why": "Discriminant of the quadratic factor only."},
   {"text": "So the only real root of g(x) = 0 is x = −1", "mark": "A1", "why": "Link back to the whole cubic: exactly one real root."}
  ],
  "answer": "g(x) = (x + 1)(x² + 2); only real root x = −1"},
 {"question": "Find the set of values of k for which x³ − 3x + k = 0 has three distinct real roots. [4]",
  "lines": [
   {"text": "Let y = x³ − 3x; dy/dx = 3x² − 3 = 0 at x = ±1", "mark": "M1", "why": "Turning points of the curve."},
   {"text": "Turning points (−1, 2) and (1, −2)", "mark": "A1", "why": "y(−1) = −1 + 3 = 2, y(1) = 1 − 3 = −2."},
   {"text": "x³ − 3x + k = 0 ⇔ x³ − 3x = −k: the roots are where y = x³ − 3x meets the line y = −k", "mark": "M1", "why": "Turn root-counting into intersections."},
   {"text": "Three intersections when −2 < −k < 2, i.e. −2 < k < 2", "mark": "A1", "why": "Strictly between the turning values; at k = ±2 the line touches and two roots coincide."}
  ],
  "answer": "−2 < k < 2"}
],
"variations": [
 "Find an unknown coefficient from a given factor (P1 jun2022 2(a), P2 nov2021 1, P2 nov2020 4(a)).",
 "Show a factor, then factorise completely or solve (P1 jun2019 3(a), P1 jun2022 2(b), P2 nov2020 4(b)).",
 "Show only one real root by the discriminant of the quadratic factor (P2 jun2025 4(c)).",
 "Hence solve in disguise: sin t (P1 jun2019 3(b), P1 specimen 6(b)); e^(−t) (P2 nov2020 4(c)); a time T in kinematics (P2 jun2024 11(b)).",
 "Sketch a factorised cubic, with a repeated root, or with letters a and b (P1 jun2018 6(ii), P1 nov2020 5(a),(b)); identify a quartic's graph (P1 jun2026 3).",
 "Roots then areas (P1 jun2023 5, P1 nov2020 5(c)); a cubic in a limit (P2 jun2019 7).",
 "Roots as intersections: draw a line to solve (P1 jun2022 3, P1 jun2026 2), read inequalities from a graph (P1 nov2021 3(a)), explain a root count from a sketch (P1 nov2021 3(c), P2 nov2020 2(b)), count roots of f(x) = k from turning points (P1 jun2019 4(b))."
],
"traps": [
 {"wrong": "Using long division when the question says 'use the factor theorem'.", "right": "Substitute: f(½) = 6/8 + k/4 + 57/2 − 20 = 0. Long division earned no marks here.", "evidence": ev(2, "nov2020", "4(a)")},
 {"wrong": "Writing down the roots from the calculator and turning them into factors.", "right": "Divide (or compare coefficients) by the known factor to get 5x² + 6x + 1, then factorise.", "evidence": ev(1, "jun2022", "2(b)")},
 {"wrong": "Stopping at (2x − 1)(3x² − 17x + 20).", "right": "'Completely' means factorise the quadratic too: (2x − 1)(3x − 5)(x − 4).", "evidence": ev(2, "nov2020", "4(b)")},
 {"wrong": "Showing f(−½) = 0 but not saying what it means; or substituting x = ½ for the factor (2x + 1).", "right": "(2x + 1) = 0 at x = −½; write 'so (2x + 1) is a factor'.", "evidence": ev(2, "jun2025", "4(b)")},
 {"wrong": "Finding the negative discriminant of the quadratic factor but not linking it to the cubic.", "right": "'The quadratic factor has no real roots, so f(x) = 0 has only one real root, x = −½.'", "evidence": ev(2, "jun2025", "4(c)")},
 {"wrong": "Drawing y = x(x − 3)² crossing the axis at x = 3.", "right": "The squared factor means the curve touches the axis at (3, 0) (a minimum).", "evidence": ev(1, "jun2018", "6(ii)")},
 {"wrong": "Reading solutions from the calculator instead of the drawn line in a graphical question.", "right": "Draw y = −x + 2 on the graph and read the intersections; answers not from a drawn line were refused.", "evidence": ev(1, "jun2022", "3(b)")},
 {"wrong": "Setting eᵗ (instead of e^(−t)) equal to the roots in a 'hence'.", "right": "Match the block exactly: e^(−t) = ½, 5/3, 4, so t = ln 2, ln(3/5), −ln 4.", "evidence": ev(2, "nov2020", "4(c)(i)")}
],
"exam_technique": [
 "Factor theorem: write the substitution with each term evaluated, then a conclusion sentence. For a given answer (AG) at least one intermediate line is needed (P2 nov2020 4(a)).",
 "DR applies to most 'solve' and 'factorise' parts here: division or comparing coefficients must be visible; calculator solutions score M0 (P1 jun2022 2(b)).",
 "Sketches: correct orientation, every intercept labelled with its value (letters if the question uses letters, P1 nov2020 5(b)), touching at a repeated root.",
 "Graphical solutions must come from the graph: draw the line and use it (P1 jun2026 2(b): no evidence of graph use scored 0/3).",
 "For 'exactly one root' answers in k, write two separate inequalities joined by 'or'."
],
"reasoning_checks": [
 {"question": "f(x) = x³ − 7x + 6. Show that x = 1 is a root, then find the other roots without long division, using the sum of the roots.", "answer": "f(1) = 1 − 7 + 6 = 0. Write f(x) = (x − 1)(x² + bx − 6): the x² coefficient of the product is b − 1, which must be 0, so b = 1. Then x² + x − 6 = (x + 3)(x − 2): roots 2 and −3. (Check: the three roots 1 + 2 − 3 sum to 0, the negative of the x² coefficient.)"},
 {"question": "Why must every cubic have at least one real root, while a quadratic need not?", "answer": "For large |x| the x³ term dominates, so a cubic with positive leading coefficient is negative far to the left and positive far to the right; its graph is unbroken, so it crosses the axis. A quadratic has the same sign at both ends (both up or both down), so it can stay entirely above or below the axis."},
 {"question": "Explain why y = x²(x − 3) touches the x-axis at the origin but crosses it at x = 3.", "answer": "Near x = 0 the factor x² is positive on both sides, so y keeps the sign of (x − 3), which is negative: the curve comes up to 0 and goes back down (a local maximum at the origin). The single factor (x − 3) changes sign at x = 3, so y changes sign there: the curve crosses."}
]
})

L.append({
"id": "calculus-kinematics",
"title": "Calculus in kinematics: differentiate down, integrate up, split at rest",
"organising_idea": "Displacement, velocity and acceleration are linked by calculus: v = ds/dt and a = dv/dt; going back, s = ∫v dt and v = ∫a dt, each with a constant fixed by a starting condition. 'At rest' means v = 0, 'maximum velocity' means a = 0, and 'distance travelled' means splitting the integral wherever v = 0. The suvat formulas are not allowed, because they assume constant acceleration.",
"spot": [
 "v or s given as a polynomial in t (t², t³), or a = 4t − 9.",
 "'instantaneously at rest' (v = 0).",
 "'maximum velocity', 'minimum velocity' (a = 0); 'greatest displacement' (v = 0); 'returns to O' (s = 0).",
 "'total distance travelled' between two times.",
 "Two particles where one has variable velocity and the other constant speed (P2 jun2024 11).",
 "A curved v–t graph with given values and 'acceleration is zero at t = 5' (P2 jun2019 10)."
],
"why_it_works": [
 "Concrete case: v = 3t² − 12t + 9. At t = 0.5 the particle moves forward (v = 3.75), at t = 2 it moves backward (v = −3), at t = 3.5 forward again (v = 3.75). It must stop twice, at t = 1 and t = 3, where v = 0.",
 "Premise 1 (definition): velocity is the rate of change of displacement, v = ds/dt; acceleration is the rate of change of velocity, a = dv/dt.",
 "Premise 2 (established result, fundamental theorem of calculus): integration reverses differentiation, so s = ∫v dt + c and v = ∫a dt + c. The constant is fixed by a known value (s = 0 at t = 0, or v = 2 when t = 1).",
 "Translations (definitions): at rest ⇔ v = 0. A maximum or minimum of v is a stationary point of v(t), so dv/dt = a = 0. Greatest displacement is a stationary point of s(t), so v = 0.",
 "Why suvat is banned here: v = u + at comes from integrating a constant a; s = ut + ½at² from integrating again. If a depends on t those derivations do not apply, and the formulas give wrong answers (P2 jun2025 9(c): suvat used for variable acceleration).",
 "Distance and displacement: ∫v dt is signed; distance is ∫|v| dt, so split at every time v = 0 inside the interval and add sizes (the areas lesson).",
 "Speed is |v|. A 'deceleration of 11 m s⁻²' means a = −11 m s⁻² (P2 nov2020 10(a)).",
 "Provenance: Galileo (1638) found experimentally that a falling body's distance grows like t²; Newton's calculus explained why: constant a integrates to v = u + at and then s = ut + ½at². With variable a you integrate the actual function instead."
],
"method": [
 {"step": 1, "do": "Write down what is given (s, v or a as a function of t) and what is asked.", "why": "Decides whether you differentiate down or integrate up."},
 {"step": 2, "do": "Differentiate down (s → v → a) or integrate up (a → v → s) and find each constant immediately from the given condition.", "why": "Omitting + c was the main error in P2 jun2023 10(a)."},
 {"step": 3, "do": "Translate words: rest → v = 0; max/min velocity → a = 0; at O → s = 0. Write the translation.", "why": "Not using 'zero acceleration at t = 5' as a condition cost marks in P2 jun2019 10(a)."},
 {"step": 4, "do": "Solve (usually a quadratic), and reject any root outside the time interval, saying why.", "why": "'No reason for rejecting T = 4/3' (P2 jun2022 11(b)); t = −½ had to be rejected (P2 nov2020 10(b))."},
 {"step": 5, "do": "For distance, find every time in the interval with v = 0, integrate each piece separately and add the sizes.", "why": "Single integrals across a turn were the commonest loss (P2 jun2022 11(c), P2 jun2023 10(c), P2 nov2020 10(c))."},
 {"step": 6, "do": "Give units and context (a deceleration as a positive number with the word 'deceleration').", "why": "P2 nov2020 10(a): −11 given as a deceleration lost the mark."}
],
"worked": [
 {"question": "A particle P moves in a straight line. At time t seconds its velocity is v = 3t² − 12t + 9 m s⁻¹, for 0 ≤ t ≤ 4. P is at O when t = 0. (a) Find the times when P is at rest. [2] (b) Find the acceleration of P when t = 2. [1] (c) Find the total distance travelled by P for 0 ≤ t ≤ 4. [4]",
  "lines": [
   {"text": "v = 0: 3(t² − 4t + 3) = 3(t − 1)(t − 3) = 0", "mark": "M1", "why": "At rest means v = 0; factorise."},
   {"text": "t = 1 and t = 3", "mark": "A1", "why": "Both inside 0 ≤ t ≤ 4."},
   {"text": "a = dv/dt = 6t − 12, so at t = 2, a = 0 m s⁻²", "mark": "B1", "why": "Differentiate down. (At t = 2 the velocity −3 m s⁻¹ is a minimum.)"},
   {"text": "s = ∫v dt = t³ − 6t² + 9t + c, and s = 0 at t = 0 gives c = 0", "mark": "M1", "why": "Integrate up and fix the constant."},
   {"text": "s(1) = 4, s(3) = 0, s(4) = 4", "mark": "A1", "why": "Positions at the turning times and the end."},
   {"text": "Distance = |4 − 0| + |0 − 4| + |4 − 0|", "mark": "M1", "why": "Split at the times of rest and add the sizes of each stage."},
   {"text": "= 12 m (the final displacement is only 4 m)", "mark": "A1", "why": "Distance, as asked."}
  ],
  "answer": "t = 1, 3; a = 0; 12 m"},
 {"question": "A particle starts from O with velocity 1 m s⁻¹. Its acceleration at time t seconds is (6 − 2t) m s⁻². Find the maximum velocity of the particle and its displacement from O at that time. [6]",
  "lines": [
   {"text": "v = ∫(6 − 2t) dt = 6t − t² + c", "mark": "M1", "why": "Integrate acceleration to get velocity."},
   {"text": "t = 0, v = 1 gives c = 1: v = 6t − t² + 1", "mark": "A1", "why": "Constant from the starting condition."},
   {"text": "Maximum velocity when a = 0: 6 − 2t = 0, t = 3", "mark": "M1", "why": "A maximum of v is where dv/dt = 0 (here a is decreasing, so it is a maximum)."},
   {"text": "v = 18 − 9 + 1 = 10 m s⁻¹", "mark": "A1", "why": "Substitute into v."},
   {"text": "s = ∫(6t − t² + 1) dt = 3t² − t³/3 + t, with s = 0 at t = 0", "mark": "M1", "why": "Integrate again; the constant is 0 because it starts at O."},
   {"text": "s(3) = 27 − 9 + 3 = 21 m", "mark": "A1", "why": "Displacement at t = 3."}
  ],
  "answer": "10 m s⁻¹; 21 m"}
],
"variations": [
 "Differentiate v or s for an acceleration or velocity at a time (P2 nov2020 10(a), P2 jun2025 9(a), P2 specimen 10(c),(d)).",
 "Integrate a with a velocity condition, times of rest, then distance (P2 jun2023 10).",
 "Maximum velocity then distance (P2 jun2022 11); minimum velocity fixes a constant (P2 jun2025 9(b)); maximum velocity and a distance fix k, then time of rest (P2 nov2021 12).",
 "Greatest displacement and return to the start (P2 specimen 10).",
 "Find the coefficients of a velocity from a graph and a zero-acceleration condition, then distance with a constant-speed section (P2 jun2019 10).",
 "Match velocity and acceleration of two particles at a point (P2 jun2018 11(iii)).",
 "Two particles meeting, one with variable velocity: equal displacements give a cubic, solved by the factor theorem (P2 jun2024 11)."
],
"traps": [
 {"wrong": "Using s = ut + ½at² when the velocity is 0.05t² − 0.4t + 7.4.", "right": "Acceleration varies, so integrate: ∫₀^13.1 v dt ≈ 100 m.", "evidence": ev(2, "jun2025", "9(c)")},
 {"wrong": "Integrating from 0 to 3 in one go for the distance when v = 0 at t = 1.5.", "right": "Split at 1.5: 45/8 + 9/8 = 6.75 m (the single integral gives the displacement 4.5 m).", "evidence": ev(2, "jun2023", "10(c)")},
 {"wrong": "Omitting the constant when integrating a to v.", "right": "v = 2t² − 9t + c, and v = 2 at t = 1 gives c = 9.", "evidence": ev(2, "jun2023", "10(a)")},
 {"wrong": "Rejecting t = 4/3 without a reason, or not rejecting it.", "right": "State why: the maximum must occur after the particle has started moving forward (T > 3 from the graph).", "evidence": ev(2, "jun2022", "11(b)")},
 {"wrong": "Substituting t = 6 from part (a) into v to 'show k = 7.4'.", "right": "Find where v is a minimum first: dv/dt = 0.1t − 0.4 = 0 at t = 4, then v(4) = 6.6 gives k = 7.4.", "evidence": ev(2, "jun2025", "9(b)")},
 {"wrong": "Giving the deceleration as −11 m s⁻².", "right": "a = −11 m s⁻², so the deceleration is 11 m s⁻².", "evidence": ev(2, "nov2020", "10(a)")},
 {"wrong": "Writing Q's displacement as 7.08t when Q starts 5 seconds later.", "right": "Q has been running for (t − 5) seconds: s_Q = 7.08(t − 5).", "evidence": ev(2, "jun2024", "11(a)")}
],
"exam_technique": [
 "Show the calculus: 'a = dv/dt = …' and 's = ∫v dt = …'. Under DR (P2 jun2022 11(b), P2 jun2024 11(b)) the solving of the quadratic or cubic must be visible.",
 "State and justify every rejected root (negative time, a root outside the interval).",
 "For 'show that' parts derive forwards from the information; using the printed value to work backwards was criticised (P2 jun2025 9(b)).",
 "Units on every final answer (m, m s⁻¹, m s⁻²), and 3 s.f. unless exact.",
 "Calculator integration is allowed where the scheme says BC (P2 jun2023 10(c)), but the split must still be shown."
],
"reasoning_checks": [
 {"question": "s = t³ − 6t² for t ≥ 0. When does the particle return to O, and what is its velocity then?", "answer": "s = t²(t − 6) = 0 at t = 0 and t = 6, so it returns at t = 6. v = 3t² − 12t = 108 − 72 = 36 m s⁻¹."},
 {"question": "Why does s = ut + ½at² give a wrong distance for v = 0.05t² − 0.4t + 7.4, and what is the right value from t = 0 to 13.1?", "answer": "a = dv/dt = 0.1t − 0.4 changes with t, while s = ut + ½at² was derived by integrating a constant acceleration twice. Integrate v itself: [0.05t³/3 − 0.2t² + 7.4t] from 0 to 13.1 ≈ 37.5 − 34.3 + 96.9 ≈ 100 m."},
 {"question": "v = 2t − 6 for 0 ≤ t ≤ 5. Explain without integrating why the distance is greater than the size of the displacement, then find both.", "answer": "v is negative for t < 3 and positive after, so the particle goes back and then forward: some motion cancels in the displacement. s = t² − 6t: s(3) = −9, s(5) = −5. Displacement −5 m; distance 9 + 4 = 13 m."}
]
})

L.append({
"id": "n2l-suvat-chain",
"title": "Newton's second law + suvat: chains across stages",
"organising_idea": "Forces decide the acceleration (F = ma, for each body separately); the acceleration then feeds the suvat equations. Whenever the forces change — a string breaks or goes slack, a body hits the floor, a driving force stops — the motion enters a new stage: recompute the acceleration, and carry the velocity and position at the end of one stage in as the starting values of the next. Two bodies meet when their positions are equal at the same time on one shared clock.",
"spot": [
 "Particles connected by a 'light inextensible string' over a 'smooth pulley' or along a table.",
 "'The string breaks', 'Q hits the floor and does not rebound', 'the string becomes slack'.",
 "A car and trailer, a lift and crate, a train and coupling: connected bodies in a line.",
 "'B starts 1.5 s later', 'overtakes', 'meet', 'are equally far from O'.",
 "A journey in stages on a v–t graph, with a total time or distance given.",
 "'Show that P does not reach the pulley' or 'never reaches B': a comparison at the end of a chain."
],
"why_it_works": [
 "Concrete case: P (4 kg) and Q (6 kg) hang over a smooth pulley. The resultant force on the system along the string is 6g − 4g = 2g, moving a total mass of 10 kg, so a = 0.2g = 1.96 m s⁻². When Q lands after 1.5 m, the string goes slack, the tension vanishes, and P — still moving up at 2.42 m s⁻¹ — now decelerates at g. Same particle, new force, new acceleration.",
 "Premise 1 (empirical law): Newton's second law, resultant force = mass × acceleration, F = ma, applied in the direction of motion to one body, or to several moving together as one system. Newton stated it in the Principia (1687); it is confirmed to high precision at everyday speeds. ⚠ It fails at speeds near light speed (relativity), far outside this course.",
 "Premise 2 (empirical): weight W = mg with g = 9.8 m s⁻² (OCR's value). ⚠ Real g varies from about 9.78 to 9.83 m s⁻² with latitude.",
 "Premise 3 (modelling definitions): 'light' string — its mass is ignored, so the tension is the same all along it; 'inextensible' — the connected particles have equal speeds and equal sizes of acceleration; 'smooth' pulley — no friction, so the tension is the same on both sides; 'particle' — the size is ignored.",
 "Premise 4 (empirical law): Newton's third law — the forces two bodies exert on each other are equal and opposite (tension pulls both particles; the car pushes the crate and the crate pushes the car).",
 "Premise 5 (derived): v = u + at, s = ut + ½at², v² = u² + 2as, s = ½(u + v)t all come from integrating a constant acceleration. They are valid only while a is constant — that is, within one stage.",
 "Stage change: when a string breaks or goes slack, its tension becomes 0, so the resultant force changes and so does a. Velocity cannot jump (a finite force cannot change velocity instantly), so the final v of one stage is the initial u of the next, and the displacements add.",
 "Two bodies: they meet when s_A(t) = s_B(t) at the same t. Use one clock: a body that starts d seconds later has been moving for (t − d) seconds."
],
"method": [
 {"step": 1, "do": "Draw each body separately with all its forces as arrows; choose and mark the positive direction.", "why": "Missing forces and weight used for mass were the main errors (P2 jun2019 11(a), P2 nov2020 9)."},
 {"step": 2, "do": "Write F = ma for each body: (forces in the direction of motion) − (forces against) = mass × a.", "why": "The equation must have the right number of terms and be dimensionally consistent (P2 jun2023 11(a))."},
 {"step": 3, "do": "Solve the simultaneous equations for a and the tension(s); keep answers in terms of g if asked.", "why": "Assuming a = 0 or a = g in a moving system scored M0 (P2 jun2018 10(i), P2 jun2024 10(a))."},
 {"step": 4, "do": "Stage 1 suvat: list s, u, v, a, t with signs; find what is needed at the event (velocity, position).", "why": "Each stage's end values are the next stage's start values."},
 {"step": 5, "do": "At the event, redo F = ma for the new forces to get the new acceleration.", "why": "Using the old acceleration after a break scored M0 (P2 jun2023 11(c)); this error is repeated in five reports."},
 {"step": 6, "do": "Stage 2 suvat with u = the velocity at the event, and a consistent sign convention.", "why": "u = 0 after the break and ignoring the upward velocity were listed errors (P2 jun2019 11(c))."},
 {"step": 7, "do": "Combine: add distances or times across stages and answer the question (compare with the given length; total distance; time).", "why": "Forgetting the distance already travelled before the break (P2 jun2023 11(c), P2 jun2025 11(b))."}
],
"worked": [
 {"question": "Particles P, of mass 4 kg, and Q, of mass 6 kg, are attached to the ends of a light inextensible string which passes over a smooth fixed pulley. The system is released from rest with the string taut and Q 1.5 m above the floor. (a) Find the acceleration of the particles and the tension in the string. [4] (b) Find the speed of Q when it hits the floor. [2] (c) Q does not rebound and P does not reach the pulley. Find the greatest height of P above its starting position. [3]",
  "lines": [
   {"text": "Q (down positive): 6g − T = 6a", "mark": "M1", "why": "N2L for Q: weight down, tension up, mass 6 (not 6g) times a."},
   {"text": "P (up positive): T − 4g = 4a", "mark": "A1", "why": "N2L for P; both equations correct."},
   {"text": "Adding: 2g = 10a, so a = 0.2g = 1.96 m s⁻²", "mark": "A1", "why": "The tensions cancel when the equations are added."},
   {"text": "T = 4(g + a) = 4 × 11.76 = 47.0 N", "mark": "A1", "why": "3 s.f. with g = 9.8."},
   {"text": "v² = u² + 2as = 0 + 2 × 1.96 × 1.5 = 5.88", "mark": "M1", "why": "Constant acceleration in stage 1, from rest."},
   {"text": "v = 2.42 m s⁻¹", "mark": "A1", "why": "√5.88 = 2.425."},
   {"text": "After Q lands the string is slack, so the only force on P is its weight: a = −9.8 m s⁻² (up positive), u = 2.42 m s⁻¹", "mark": "M1", "why": "New stage, new acceleration; the velocity carries over."},
   {"text": "0 = 5.88 − 2 × 9.8 × s, so s = 0.3 m", "mark": "A1", "why": "P rises a further 0.3 m before stopping."},
   {"text": "Greatest height = 1.5 + 0.3 = 1.8 m above its starting position", "mark": "A1", "why": "P rose 1.5 m in stage 1 because the string is inextensible; add the stages."}
  ],
  "answer": "a = 1.96 m s⁻², T = 47.0 N; 2.42 m s⁻¹; 1.8 m"},
 {"question": "Car B passes a point O travelling at a constant 15 m s⁻¹. Two seconds later car A starts from rest at O and accelerates at 3 m s⁻² in the same direction. Find when and where A catches up with B. [6]",
  "lines": [
   {"text": "Let t be the time in seconds since B passed O: s_B = 15t", "mark": "B1", "why": "One clock for both cars."},
   {"text": "A has been moving for (t − 2) s: s_A = ½ × 3 × (t − 2)² for t ≥ 2", "mark": "M1", "why": "s = ut + ½at² with u = 0, using A's own elapsed time."},
   {"text": "1.5(t − 2)² = 15t, so t² − 14t + 4 = 0", "mark": "M1", "why": "Equal positions at the same time."},
   {"text": "t = 7 ± √45 = 7 ± 3√5, i.e. t = 13.7 or t = 0.292", "mark": "A1", "why": "Quadratic formula."},
   {"text": "t = 0.292 is rejected because A has not started until t = 2", "mark": "B1", "why": "The model s_A only applies for t ≥ 2: check every root against the context."},
   {"text": "A catches B 13.7 s after B passes O (11.7 s after A starts), 15 × 13.7 = 206 m from O", "mark": "A1", "why": "When and where, 3 s.f."}
  ],
  "answer": "13.7 s after B passes O; 206 m from O"}
],
"variations": [
 "Pulley systems: tension and acceleration (P2 jun2018 10(i), P2 jun2024 10(a)); a table with friction (P2 jun2019 11(a)); three particles and two strings (P2 jun2023 11, P2 jun2025 11(a)); force on the pulley 2T (P2 jun2022 12(b)).",
 "String slackens when a particle lands: the other moves freely under gravity (P2 jun2018 10(ii), P2 jun2022 12(c), P2 jun2024 10(b),(c)).",
 "String breaks while moving: new acceleration, signed displacement (P2 jun2019 11(c),(d), P2 jun2023 11(c), P2 jun2025 11(b)).",
 "Connected bodies in a line: lift and crate with a reaction (P2 nov2020 9), train and coupling (P2 nov2021 11(b),(c)).",
 "Force then motion: acceleration of a ship then suvat (P2 specimen 11).",
 "Suvat chains in one direction with a turn (P2 jun2018 11(a)(i), 11(b)(i), 11(ii)); a vertical throw (P2 jun2022 10).",
 "Two bodies with a delay or different motions: equal displacements (P2 nov2020 11), overtaking after a deceleration ends (P2 jun2025 10).",
 "Multi-stage journeys on v–t graphs (P2 jun2023 9(c), P2 nov2021 10, P2 specimen 9(b))."
],
"traps": [
 {"wrong": "Taking a = 0 or a = g for particles that are moving together over a pulley.", "right": "Write N2L for each particle; a comes out of the equations (a = g/4 here). a = 0 or g scored M0.", "evidence": ev(2, "jun2018", "10(i)")},
 {"wrong": "Keeping the system acceleration after the string goes slack.", "right": "After P lands, Q moves freely: a = −g, so it rises a further 0.25 m; total 2 m.", "evidence": ev(2, "jun2022", "12(c)")},
 {"wrong": "Using the old acceleration a = 3.5 m s⁻² after the string breaks.", "right": "New N2L with the new forces gives a = −0.58 m s⁻²; using 3.5 scored M0.", "evidence": ev(2, "jun2023", "11(c)")},
 {"wrong": "Taking u = 0, or a displacement of 2 m, after the string breaks with Q moving up 2.31 m above the floor.", "right": "u = +1.24 (up), s = −2.31, a = −9.8: −2.31 = 1.24t − 4.9t².", "evidence": ev(2, "jun2019", "11(c)")},
 {"wrong": "Ignoring the free-flight phase after P lands, so stopping at t₁.", "right": "Q keeps rising under gravity: 0 = 5.77 − 9.8t₂, total time t₁ + t₂ = 1.39 s.", "evidence": ev(2, "jun2024", "10(c)")},
 {"wrong": "Using weight instead of mass on the right of F = ma (e.g. 3ga).", "right": "The right-hand side is mass × acceleration: 3a, not 3ga; weight-for-mass scored M0.", "evidence": ev(2, "jun2019", "11(a)")},
 {"wrong": "Writing the later starter's displacement with (t + 1.5) or with t.", "right": "It has been moving for (t − 1.5) s: s = 16(t − 1.5).", "evidence": ev(2, "nov2020", "11(a)")},
 {"wrong": "Equating distances using the deceleration formula beyond the time the deceleration stops.", "right": "After t = 20, P moves at a constant 7 m s⁻¹: 10t = 220 + 7(t − 20), t = 26.7.", "evidence": ev(2, "jun2025", "10(b)")}
],
"exam_technique": [
 "Use g = 9.8 and give 3 s.f.; recent schemes (Nov 2020, Nov 2021, June 2023–2025) penalise final answers from g = 9.81 or 10. Give answers in terms of g when asked (P2 jun2025 11(a)).",
 "Each N2L equation is marked separately: name the body, include every force, mass × a on the right.",
 "State the sign convention once ('take upwards as positive') and keep it for every stage.",
 "For 'show that P does not reach the pulley', finish with an explicit comparison and sentence ('1.97 < 2, so P stops before the pulley'), or the final A1 is lost (P2 jun2023 11(c), P2 jun2018 11(ii)).",
 "One-mark modelling parts after a chain: name a specific refinement (string not light, pulley not smooth, air resistance) and its effect (P2 jun2024 10(d), P2 jun2025 11(c))."
],
"reasoning_checks": [
 {"question": "In the first worked example, why must the tension (47.0 N) lie between P's weight (39.2 N) and Q's weight (58.8 N)?", "answer": "P accelerates upwards, so the upward tension must exceed P's weight: T > 4g. Q accelerates downwards, so its weight must exceed the tension: T < 6g. If T equalled either weight, that particle would have zero resultant force and would not accelerate."},
 {"question": "A string breaks while Q is moving upwards at 1.24 m s⁻¹. A student uses u = 0 for Q's next stage. Explain the error and describe Q's motion just after the break.", "answer": "Breaking the string changes the force on Q, not its velocity: a finite force cannot change velocity instantly. Q keeps moving up at 1.24 m s⁻¹, decelerating at 9.8 m s⁻², stops after 1.24/9.8 ≈ 0.127 s, then falls. Using u = 0 ignores that upward motion."},
 {"question": "Runner A sets off at a constant 6 m s⁻¹. Runner B sets off from the same point 3 s later at a constant 8 m s⁻¹. When and where does B catch A? What goes wrong if you write B's distance as 8(t + 3)?", "answer": "With t measured from A's start: 6t = 8(t − 3), so t = 12 s and the distance is 72 m. With 8(t + 3) you get 6t = 8t + 24, t = −12: a negative time, the sign that the delay was put the wrong way."}
]
})
