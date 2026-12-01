from h import *

ITEMS = []

# ---------------------------------------------------------------- R-stationary
ITEMS.append({
"id": "R-stationary",
"name": "Stationary points and their nature",
"premises": [
  P("A stationary point of y = f(x) is a point where dy/dx = 0: the tangent is horizontal, so y is momentarily neither increasing nor decreasing.", D),
  P("A local maximum is a point higher than all nearby points; a local minimum is lower than all nearby points. A stationary point of inflection is a stationary point that is neither (the gradient has the same sign on both sides).", D),
  P("If f′(x) > 0 on an interval, f is increasing there; if f′(x) < 0, f is decreasing (a positive gradient means y rises as x rises).", R),
  P("f″(x) is the gradient of f′(x). If f″(a) > 0 then f′ is increasing as x passes through a; if f″(a) < 0 then f′ is decreasing through a.", R),
  P("'Nature' of a stationary point means: maximum, minimum, or point of inflection.", C)
],
"concrete_case": "y = x³ − 3x² − 9x + 5. dy/dx = 3x² − 6x − 9 = 3(x − 3)(x + 1), which is 0 at x = 3 and x = −1. Points: (3, −22) and (−1, 10). Sign of dy/dx: at x = −2 it is 15 (> 0); at x = 0 it is −9 (< 0); at x = 4 it is 15 (> 0). So the curve rises to (−1, 10), falls to (3, −22), then rises: (−1, 10) is a maximum and (3, −22) a minimum. Second derivative: d²y/dx² = 6x − 6, which is −12 at x = −1 (< 0, maximum) and 12 at x = 3 (> 0, minimum). Both tests agree.",
"derivation": [
  "Step 1 (why dy/dx = 0): at a smooth local maximum, the gradient is positive just before (rising) and negative just after (falling). The gradient changes continuously for a polynomial, so it passes through 0. The same argument with signs reversed works for a minimum.",
  "Step 2 (first-derivative sign test): check the sign of dy/dx just either side. + then − gives a maximum; − then + gives a minimum; same sign both sides gives a stationary point of inflection.",
  "Step 3 (second-derivative test, why it works): if f′(a) = 0 and f″(a) > 0, then f′ is increasing through a, so f′ goes from negative to 0 to positive: falling then rising, a minimum. If f″(a) < 0, f′ goes from positive to 0 to negative: a maximum.",
  "Step 4 (when the test fails): if f″(a) = 0 the test says nothing. y = x⁴ has f″(0) = 0 and a minimum at 0; y = −x⁴ has a maximum; y = x³ has a point of inflection. Use the sign test instead.",
  "Step 5 (finding the y-coordinate): substitute each x back into y = f(x), not into dy/dx."
],
"statement": "Stationary where dy/dx = 0. If d²y/dx² > 0 there: minimum. If d²y/dx² < 0: maximum. If d²y/dx² = 0: inconclusive, so check the sign of dy/dx either side.",
"beyond_as": [
  "⚠ 'Maximum' here means local maximum. The greatest value of a function on an interval can occur at an endpoint, where dy/dx need not be 0 (e.g. y = x on 0 ≤ x ≤ 1 has greatest value 1 at x = 1).",
  "⚠ The condition dy/dx = 0 only finds turning points where the curve is differentiable. y = |x| has a minimum at 0 but no derivative there.",
  "⚠ Points of inflection need not be stationary: y = x³ − 3x has a non-stationary point of inflection at x = 0 where f″ changes sign but f′ = −3."
],
"history": "Fermat (c. 1636) found maxima and minima by setting what we now call the derivative to zero. The second-derivative test appears in Maclaurin's Treatise of Fluxions (1742), which also tried to put Newton's calculus on rigorous geometric foundations in reply to Berkeley.",
"uses": [
  "Find the coordinates of stationary points and classify them (template stationary-points-nature).",
  "Find an unknown coefficient from the position of a stationary point (template stationary-points-nature).",
  "Optimise a quantity in context and justify max/min (template optimisation-context).",
  "Maximum velocity or greatest displacement in kinematics (template kinematics-calculus).",
  "Sketch or interpret a gradient-function graph: the x-intercepts of f′ are the stationary points of f (template gradient-function-graph)."
],
"working": {
  "what_examiners_expect": [
    "Differentiate, then write dy/dx = 0 explicitly. Several schemes say the '= 0' step must be seen (jun2023 6(b), jun2024 5(a)).",
    "Solve the equation with working shown (factorise or formula); calculator-only roots were not credited in jun2024 5(a).",
    "Find both coordinates and pair them correctly.",
    "For nature: compute d²y/dx², substitute each x, state the sign ('> 0' or '< 0') and the conclusion ('so minimum').",
    "If asked to 'explain' why a point is stationary, say in words that the gradient is zero there (specimen 4(a) E1)."
  ],
  "mark_lines": [
    ml("dy/dx = 6x² + 6x − k", "A1", "Correct derivative after an attempt (M1).", 1, "specimen", "4(a)"),
    ml("Stationary at x = 2, so dy/dx = 0 when x = 2", "E1", "The stationary condition must be explained, not just used.", 1, "specimen", "4(a)"),
    ml("d²y/dx² = 12x + 6 = 30 at x = 2", "M1", "Differentiate again and substitute.", 1, "specimen", "4(b)"),
    ml("30 > 0, so minimum", "A1", "Conclusion from the sign; FT their value.", 1, "specimen", "4(b)"),
    ml("3x² − 12x + 9 = 0", "A1", "Derivative set equal to zero.", 1, "jun2019", "4(a)"),
    ml("(1, 4) and (3, 0)", "A1", "Both points correctly paired.", 1, "jun2019", "4(a)"),
    ml("d²y/dx² = 8 + 2x⁻³; at x = ½ this is positive, hence minimum", "A1", "Needs the sign statement and the conclusion (jun2024 note: 'need both lines').", 1, "jun2024", "5(b)"),
    ml("336x⁵ + 147x² positive at x = ½ so minimum; negative at x = −1 so maximum", "A1", "Explicit sign statement at each point.", 1, "jun2023", "6(c)"),
    ml("3x² + 2 > 0 for all x, so the stationary point is a minimum", "B1", "Sign argument without knowing the x-value.", 2, "nov2021", "6(a)")
  ],
  "accepted_alternatives": [
    "Sign of dy/dx either side, or y-values either side (specimen 4(b) alternatives; jun2026 6(b)(ii)).",
    "A complete sketch with intercepts and turning points, then a conclusion (specimen 4(b)).",
    "Completing the square for a quadratic, or using roots and symmetry (nov2021 5(b))."
  ],
  "refused": [
    "Setting d²y/dx² = 0 and solving (jun2024 5(b) report).",
    "A value of d²y/dx² with no statement of its sign (jun2023 6(c), jun2024 5(b)).",
    "Solving y = 0 instead of dy/dx = 0 (jun2019 4(a) report).",
    "Calculator stationary points without differentiation shown (jun2024 5(a))."
  ],
  "dr": None
},
"worked_example": {
  "question": "Find the coordinates of the stationary points of y = x³ − 3x² − 9x + 5 and determine their nature.",
  "lines": [
    wl("dy/dx = 3x² − 6x − 9", "M1", "Differentiate."),
    wl("3x² − 6x − 9 = 0 ⇒ 3(x − 3)(x + 1) = 0", "A1", "Set equal to zero and factorise (working shown)."),
    wl("x = 3 or x = −1", "A1", "Both roots."),
    wl("x = 3: y = 27 − 27 − 27 + 5 = −22; x = −1: y = −1 − 3 + 9 + 5 = 10", "A1", "y-coordinates from the original equation, paired: (3, −22), (−1, 10)."),
    wl("d²y/dx² = 6x − 6", "M1", "Differentiate dy/dx."),
    wl("At x = 3: 12 > 0 so (3, −22) is a minimum", "A1", "Sign stated, then conclusion."),
    wl("At x = −1: −12 < 0 so (−1, 10) is a maximum", "A1", "Sign stated, then conclusion.")
  ],
  "answer": "Minimum (3, −22); maximum (−1, 10)."
},
"traps": [
  "Substituting x into dy/dx to find y (gives 0).",
  "Writing the value of f″ but not '> 0, so minimum'.",
  "Concluding 'point of inflection' because f″ = 0: the test is inconclusive, not decisive.",
  "Giving only x-coordinates when coordinates are asked (jun2023 6(b), jun2024 5(a)).",
  "Using x-values from a previous part without showing dy/dx = 0 links to it (jun2023 6(b))."
],
"reasoning_checks": [
  rc("For y = x⁴, f′(0) = 0 and f″(0) = 0. Decide the nature of the point at the origin, explaining the method.", "Second-derivative test is inconclusive. Sign test: f′(x) = 4x³ is negative for x < 0 and positive for x > 0, so the curve falls then rises: a minimum."),
  rc("A cubic y = x³ + px has no stationary points. What can you say about p, and why?", "dy/dx = 3x² + p = 0 needs x² = −p/3, which has no real solution only if p > 0. (If p = 0 there is one stationary point at x = 0.) So p > 0."),
  rc("Explain, using the meaning of f″, why f″(a) < 0 at a stationary point gives a maximum.", "f″ is the rate of change of the gradient. f″(a) < 0 means the gradient is decreasing through a: positive before, 0 at a, negative after. The curve rises then falls, so a is a maximum.")
],
"questions": 24
})

# ---------------------------------------------------------------- T-stationary-points
ITEMS.append({
"id": "T-stationary-points",
"name": "Finding and classifying stationary points",
"premises": [
  P("Stationary point: dy/dx = 0 (see R-stationary for the reasoning).", D),
  P("Second-derivative test: f″ > 0 minimum, f″ < 0 maximum, f″ = 0 inconclusive.", R),
  P("First-derivative sign test: + to − maximum, − to + minimum, no sign change: stationary point of inflection.", R),
  P("Solving polynomial equations: a quadratic by factorising or the quadratic formula; a cubic or higher by first taking out common factors or using the factor theorem.", R),
  P("Under 'Determine' or 'Show', the decisive steps must be written; a calculator result alone is not evidence.", C)
],
"concrete_case": "y = x⁴ − 4x³. dy/dx = 4x³ − 12x² = 4x²(x − 3). Zero at x = 0 and x = 3. Points (0, 0) and (3, −27). d²y/dx² = 12x² − 24x: at x = 3 it is 108 − 72 = 36 > 0 (minimum); at x = 0 it is 0 (test fails). Sign test at x = 0: dy/dx at x = −1 is −16 and at x = 1 is −8. Negative both sides, so (0, 0) is a stationary point of inflection: the curve keeps falling through it.",
"derivation": [
  "Step 1: rewrite y in powers and differentiate.",
  "Step 2: write dy/dx = 0 and solve. Take out common factors first (4x² here); never divide by x, because that loses the root x = 0.",
  "Step 3: substitute each x into y to get coordinates.",
  "Step 4: differentiate again; substitute each x into d²y/dx² and state the sign.",
  "Step 5: if d²y/dx² = 0, use the sign of dy/dx at a value just below and just above (close enough that no other stationary point lies between).",
  "Step 6: state the nature for each point in words."
],
"statement": "Method: dy/dx → set = 0 → solve (shown) → y-values → d²y/dx² sign at each → conclusion (sign test if f″ = 0).",
"beyond_as": [
  "⚠ The sign test must use points close enough to the stationary point that no other stationary point (or discontinuity, e.g. at x = 0 for 1/x terms) lies between them.",
  "⚠ For functions with x⁻¹ terms the curve may be undefined at x = 0; a 'sign change' across x = 0 there is not a turning point."
],
"history": None,
"uses": [
  "Coordinates and nature of stationary points of a polynomial or power sum (template stationary-points-nature).",
  "Line through two stationary points, then where it meets an axis (jun2025 Q8, template stationary-points-nature).",
  "Justifying that an optimum is a minimum or maximum (template optimisation-context)."
],
"working": {
  "what_examiners_expect": [
    "dy/dx written, then '= 0' written.",
    "The solving shown (factorised form or formula).",
    "Coordinates as pairs, matching each x to its y.",
    "d²y/dx² found from dy/dx; value or sign at each point; explicit 'so maximum/minimum'.",
    "Final answer as coordinates when coordinates are asked (jun2025 Q8 note)."
  ],
  "mark_lines": [
    ml("Differentiate and set equal to 0", "M1", "Method mark requires the equation dy/dx = 0.", 1, "jun2019", "4(a)"),
    ml("x = 1 or 3", "A1", "Roots of 3x² − 12x + 9 = 0.", 1, "jun2019", "4(a)"),
    ml("56x⁶ + 49x³ − 7 = 0, linked to part (a)", "M1", "Must see '= 0' and the solving link.", 1, "jun2023", "6(b)"),
    ml("8x − x⁻² = 0", "M1", "Set dy/dx = 0 for y = 4x² + 1/x.", 1, "jun2024", "5(a)"),
    ml("x = ½, then y = 3", "A1", "x and y both required (two A1s).", 1, "jun2024", "5(a)"),
    ml("x = −3 or 1; y = 15 or −17", "A1", "Stationary points of y = x³ + 3x² − 9x − 12.", 1, "jun2025", "8"),
    ml("d²A/dx² = 2 + 32/x³ = 6 > 0 at x = 2, hence minimum", "A1", "Positive value stated and conclusion.", 1, "jun2026", "6(b)(ii)")
  ],
  "accepted_alternatives": [
    "Gradient or function values either side instead of d²y/dx² (jun2026 6(b)(ii), specimen 4(b)).",
    "Decimals 11.3 and −2.67 for exact y-values when exact form is not demanded (jun2023 6(b))."
  ],
  "refused": [
    "Calculator stationary points with no differentiation (jun2024 5(a)).",
    "Extra invalid solutions left in the answer (jun2024 5(a) note).",
    "Differentiating the part (a) expression instead of dy/dx (jun2023 6(c): maximum 2/4)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Find the stationary points of y = x⁴ − 4x³ and determine their nature.",
  "lines": [
    wl("dy/dx = 4x³ − 12x²", "M1", "Differentiate."),
    wl("4x³ − 12x² = 0 ⇒ 4x²(x − 3) = 0", "A1", "Set to zero and factorise (do not divide by x)."),
    wl("x = 0 or x = 3; points (0, 0) and (3, −27)", "A1", "Both points with y from the curve: 81 − 108 = −27."),
    wl("d²y/dx² = 12x² − 24x", "M1", "Second derivative."),
    wl("x = 3: 108 − 72 = 36 > 0 ⇒ minimum at (3, −27)", "A1", "Sign and conclusion."),
    wl("x = 0: d²y/dx² = 0, inconclusive. dy/dx at x = −1 is −16 < 0, at x = 1 is −8 < 0", "M1", "Sign test on both sides."),
    wl("No sign change ⇒ (0, 0) is a stationary point of inflection", "A1", "Conclusion from the sign test.")
  ],
  "answer": "(3, −27) minimum; (0, 0) stationary point of inflection."
},
"traps": [
  "Dividing by x² and losing x = 0.",
  "Declaring 'inflection' as soon as f″ = 0.",
  "Sign test points chosen beyond another stationary point (e.g. testing at x = 4 for the point at x = 0).",
  "Mis-pairing x- and y-values."
],
"reasoning_checks": [
  rc("A student tests the nature of the stationary point at x = 0 of y = x⁴ − 4x³ using x = −1 and x = 4. Why is x = 4 a poor choice?", "Between 0 and 4 lies the minimum at x = 3, where the gradient changes sign. At x = 4 the gradient is positive (64), which reflects the minimum at 3, not the behaviour next to 0."),
  rc("y = x + 4/x has stationary points at x = ±2. Without the second derivative, show that (2, 4) is a minimum.", "dy/dx = 1 − 4/x². At x = 1.9: 1 − 4/3.61 < 0; at x = 2.1: 1 − 4/4.41 > 0. − to +, so minimum."),
  rc("Can a cubic have exactly one stationary point? Give an example and its nature.", "Yes: y = x³ has dy/dx = 3x², zero only at 0, positive on both sides: a stationary point of inflection.")
],
"questions": 8
})

# ---------------------------------------------------------------- R-increasing
ITEMS.append({
"id": "R-increasing",
"name": "Increasing/decreasing functions",
"premises": [
  P("f is increasing on an interval if, for any two points a < b in it, f(a) ≤ f(b) (strictly increasing: f(a) < f(b)). Decreasing is defined with the inequalities reversed.", D),
  P("If f′(x) > 0 at every point of an interval then f is strictly increasing there; if f′(x) < 0 it is strictly decreasing (a result proved with the mean value theorem).", R),
  P("Solving a quadratic inequality: find the roots, then use the shape of the parabola to decide which side of the roots satisfies the inequality.", R),
  P("OCR's specification defines increasing by f′(x) ≥ 0 and decreasing by f′(x) ≤ 0; both strict and non-strict answers are usually accepted at stationary endpoints.", C)
],
"concrete_case": "f(x) = 2x³ + 3x² − 12x + 7. f′(x) = 6x² + 6x − 12 = 6(x + 2)(x − 1). Values: f′(−3) = 24, f′(0) = −12, f′(2) = 24. So f′ > 0 for x < −2 and x > 1, and f′ < 0 for −2 < x < 1. f(−2) = 27 and f(1) = 0: the function climbs to 27, falls to 0, then climbs again.",
"derivation": [
  "Step 1: f′(x) is the gradient. A positive gradient means that a small step right gives a step up, so the function is increasing near that point.",
  "Step 2: to find where f is increasing, solve the inequality f′(x) > 0 (or ≥ 0); for decreasing, solve f′(x) < 0 (or ≤ 0).",
  "Step 3: for a quadratic f′, find the roots (the stationary points of f), then decide the sign between and outside them using the shape of the parabola y = f′(x).",
  "Step 4: write the answer as inequalities or set notation. Two separate pieces need 'or' / '∪', not 'and'.",
  "Step 5 (to show f is increasing for all x): show f′(x) > 0 for all x, e.g. by completing the square: 3x² − 6x + 5 = 3(x − 1)² + 2 ≥ 2 > 0."
],
"statement": "f is increasing where f′(x) > 0 (≥ 0 by the OCR convention) and decreasing where f′(x) < 0 (≤ 0).",
"beyond_as": [
  "⚠ f′(x) > 0 is sufficient but not necessary for strictly increasing: f(x) = x³ is strictly increasing everywhere although f′(0) = 0.",
  "⚠ 'f′ > 0 on an interval ⇒ increasing' needs an interval. f(x) = −1/x has f′(x) = 1/x² > 0 for all x ≠ 0, but f(−1) = 1 > f(1) = −1: it is increasing on each piece separately, not across the gap at 0."
],
"history": None,
"uses": [
  "Find the set of x for which a curve is increasing or decreasing (template stationary-points-nature).",
  "Show a function is increasing for all x by completing the square on f′ (template complete-the-square).",
  "Link to the gradient-function graph: f is increasing where the graph of f′ lies above the x-axis (template gradient-function-graph)."
],
"working": {
  "what_examiners_expect": [
    "Write the inequality f′(x) > 0 (or ≥ 0) using the derivative already found in the question.",
    "Solve it with working and give the final range of x.",
    "Use correct inequality notation; strict or non-strict are both accepted in the evidence below."
  ],
  "mark_lines": [
    ml("2x + 3 > 0", "M1", "Set the derivative from (a)(i) greater than zero.", 1, "jun2018", "4(a)(ii)"),
    ml("x > −3/2", "A1", "Correct range; FT their derivative.", 1, "jun2018", "4(a)(ii)"),
    ml("8x − x⁻² ≥ 0", "M1", "Set dy/dx ≥ 0.", 1, "jun2024", "5(c)"),
    ml("x ≥ ½", "A1", "Strict inequality also allowed.", 1, "jun2024", "5(c)")
  ],
  "accepted_alternatives": [
    "x ≥ −3/2 (jun2018) or x > ½ (jun2024): strict and non-strict both accepted.",
    "Identifying the minimum at x = −3/2 and then stating the region to its right (jun2018 4(a)(ii))."
  ],
  "refused": [
    "Answers such as x < −1.5, or x < −1.5 and x > 1.5, from not understanding 'increasing' (jun2018 report).",
    "Starting again without using the derivative already found, or finding f″ and not using it (jun2018 report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "f(x) = 2x³ + 3x² − 12x + 7. Find the set of values of x for which f is increasing, giving your answer in set notation.",
  "lines": [
    wl("f′(x) = 6x² + 6x − 12", "B1", "Correct derivative."),
    wl("Increasing where 6x² + 6x − 12 > 0", "M1", "Inequality f′(x) > 0 written."),
    wl("6(x + 2)(x − 1) > 0, critical values x = −2, x = 1", "A1", "Factorise to find the roots."),
    wl("Positive outside the roots (positive x² coefficient): x < −2 or x > 1", "A1", "Correct regions."),
    wl("{x : x < −2} ∪ {x : x > 1}", "B1", "Correct set notation with union.")
  ],
  "answer": "{x : x < −2} ∪ {x : x > 1} (non-strict inequalities also acceptable for 'increasing')."
},
"traps": [
  "Solving f(x) > 0 instead of f′(x) > 0.",
  "Taking the region between the roots when the parabola f′ opens upwards (it is negative between).",
  "Writing 'x < −2 and x > 1' (no number satisfies both).",
  "Ignoring points where f is undefined (e.g. x = 0 for 1/x terms) in jun2024 5(c)-type questions."
],
"reasoning_checks": [
  rc("Show that f(x) = x³ − 3x² + 5x is increasing for all x.", "f′(x) = 3x² − 6x + 5 = 3(x − 1)² + 2. A square is never negative, so f′(x) ≥ 2 > 0 for all x."),
  rc("For y = 4x² + 1/x (x ≠ 0), dy/dx = 8x − 1/x² is negative for every x < ½ except x = 0, where y is undefined. Is y decreasing on the whole set x < ½?", "No. Compare y(−1) = 4 − 1 = 3 with y(0.25) = 0.25 + 4 = 4.25: a larger x gives a larger y. The result 'f′ < 0 ⇒ decreasing' only applies on an interval with no gap. y is decreasing on x < 0 and, separately, on 0 < x ≤ ½."),
  rc("Why is 'decreasing where f′(x) < 0' consistent with a gradient of −3 meaning 'falls 3 units per unit right'?", "A negative gradient means rise/run < 0: moving right (run > 0) gives a fall, so later x-values give smaller f(x): the definition of decreasing.")
],
"questions": 2
})

# ---------------------------------------------------------------- T-optimisation
ITEMS.append({
"id": "T-optimisation",
"name": "Optimisation problems",
"premises": [
  P("An optimisation problem asks for the greatest or least value of a quantity (area, volume, cost, distance) subject to a constraint.", D),
  P("A constraint (e.g. 'surface area is 600 cm²') lets one variable be written in terms of another, so the quantity becomes a function of a single variable.", C),
  P("Local maxima and minima of a differentiable function occur where its derivative is 0 (see R-stationary).", R),
  P("The second derivative or sign test decides whether that point is a maximum or minimum.", R),
  P("Physical quantities such as lengths must be positive; this restricts the domain and decides which roots to reject.", C)
],
"concrete_case": "Square sheet of card, 12 cm by 12 cm. Cut equal squares of side x from each corner and fold up an open box. Volume V = x(12 − 2x)². Table: x = 1 → 100; x = 2 → 128; x = 3 → 108; x = 4 → 64; x = 5 → 20. The volume rises then falls, with a peak near x = 2. Calculus confirms: V = 144x − 48x² + 4x³, dV/dx = 144 − 96x + 12x² = 12(x − 2)(x − 6), zero at x = 2 (x = 6 would leave no base). Maximum volume 128 cm³.",
"derivation": [
  "Step 1: name the variables and draw a diagram with all lengths labelled.",
  "Step 2: write the quantity to be optimised (Q) in terms of two variables, e.g. V = x²h.",
  "Step 3: write the constraint as an equation and rearrange it for the unwanted variable, e.g. h = 4/x².",
  "Step 4: substitute to get Q as a function of one variable (this is usually a 'show that' part).",
  "Step 5: differentiate, set dQ/dx = 0 and solve. Reject values outside the physical domain, with a reason.",
  "Step 6: justify max or min with the second derivative (or sign test), then compute the optimal value of Q, with units and the requested accuracy."
],
"statement": "Optimise: express Q in one variable using the constraint → dQ/dx = 0 → solve and reject impossible roots → check nature → evaluate Q.",
"beyond_as": [
  "⚠ The stationary value is a local optimum. The true greatest/least value on a closed domain may be at an endpoint; in exam questions the stationary point is the answer, but in real problems endpoints must also be checked.",
  "⚠ The model (e.g. card thickness ignored, flaps for gluing ignored) changes the real optimum slightly."
],
"history": "Dido's problem (enclosing maximum area with a given boundary) is an ancient optimisation story. Fermat's 1636 method of maxima and minima was the first general calculus approach; Kepler (1615) had already noticed that near a maximum, small changes in the variable produce almost no change in the quantity, which is the idea behind dQ/dx = 0.",
"uses": [
  "Build an expression for area or volume from a constraint, then show a given formula (template optimisation-context).",
  "Find the value of x giving maximum/minimum, and the optimal value (template optimisation-context).",
  "Maximum separation of two moving bodies (template two-bodies-meet-overtake).",
  "Maximum of a quadratic model, where completing the square is an alternative (template optimisation-context)."
],
"working": {
  "what_examiners_expect": [
    "A clear expression for the quantity and the constraint, with the substitution shown in 'show that' parts.",
    "Derivative of the one-variable expression, set equal to 0, solved with working.",
    "A justification of the nature when asked ('show that it is a minimum') or when the command is 'Determine'.",
    "The final value with units and correct accuracy (nov2021 5(b): units essential; nov2020 7(c): nearest cm³)."
  ],
  "mark_lines": [
    ml("V = x²y and slant height x√2", "B1", "Correct volume formula and geometry.", 2, "nov2020", "7(a)"),
    ml("Make y the subject of the surface-area equation and substitute into V", "M1", "Reduce to one variable.", 2, "nov2020", "7(a)"),
    ml("dV/dx = k(300 − 3x²)", "A1", "Correct derivative (k may be left as k).", 2, "nov2020", "7(b)"),
    ml("dV/dx = 0 ⇒ x = 10", "M1", "Set to zero and solve (M1dep*).", 2, "nov2020", "7(b)"),
    ml("Maximum volume 828 cm³", "B1", "To the nearest cm³ as asked.", 2, "nov2020", "7(c)"),
    ml("h = 4/x² from the volume", "M1", "Use the constraint.", 1, "jun2026", "6(a)"),
    ml("dA/dx = 2x − 16/x² = 0 ⇒ x = 2, A = 12", "A1", "x = 2 then A = 12 (separate A marks).", 1, "jun2026", "6(b)(i)"),
    ml("d²C/dv² = −6/125 < 0 so maximum; v = 50 mph", "M1", "Show it is a maximum; final A1 needs units.", 1, "nov2021", "5(b)")
  ],
  "accepted_alternatives": [
    "Completing the square or vertex x = −b/(2a) for a quadratic model (nov2021 5(b)).",
    "Roots 0 and 100 with a sketch, using symmetry, for a quadratic (nov2021 5(b)).",
    "Using the midpoint of the roots of a quadratic separation function (nov2020 11(c)).",
    "Full marks following through their a and b (nov2020 7(b))."
  ],
  "refused": [
    "Other x-values left without rejection: A0 (jun2026 6(b)(i)).",
    "The final speed without units (nov2021 5(b)).",
    "Stopping after finding x when the optimal value is asked (nov2020 7(c) report: commonly not attempted)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A square sheet of card has side 12 cm. A square of side x cm is cut from each corner and the sides are folded up to make an open box. (a) Show that V = 4x³ − 48x² + 144x. (b) Find the value of x for which V is a maximum, justify that it is a maximum, and find the maximum volume.",
  "lines": [
    wl("Base is (12 − 2x) by (12 − 2x), height x, so V = x(12 − 2x)²", "M1", "Volume from the diagram."),
    wl("V = x(144 − 48x + 4x²) = 4x³ − 48x² + 144x", "A1", "Expansion shown to reach the given answer."),
    wl("dV/dx = 12x² − 96x + 144", "M1", "Differentiate."),
    wl("12(x² − 8x + 12) = 0 ⇒ 12(x − 2)(x − 6) = 0", "M1", "Set to zero and solve with working."),
    wl("x = 2 (x = 6 rejected: base 12 − 12 = 0, no box; need 0 < x < 6)", "A1", "Reject the impossible root with a reason."),
    wl("d²V/dx² = 24x − 96 = −48 < 0 at x = 2, so maximum", "M1", "Second derivative sign and conclusion."),
    wl("V = 2 × 8² = 128 cm³", "A1", "Maximum volume with units.")
  ],
  "answer": "x = 2; maximum volume 128 cm³."
},
"traps": [
  "Not reducing to one variable before differentiating.",
  "Wrong geometry in the constraint (nov2020 7(a): V = 2x²y, wrong surface area).",
  "Forgetting to find the optimal value of the quantity itself.",
  "No units, or not the accuracy asked.",
  "Keeping a root that gives a negative or zero length."
],
"reasoning_checks": [
  rc("A farmer fences three sides of a rectangle against a wall with 120 m of fence. Find the maximum area and prove it is a maximum.", "Sides x, x, y with 2x + y = 120: A = x(120 − 2x) = 120x − 2x². dA/dx = 120 − 4x = 0 ⇒ x = 30, y = 60, A = 1800 m². d²A/dx² = −4 < 0, so maximum."),
  rc("Why is the derivative of the optimised quantity zero at an interior maximum, in terms of small changes?", "Near a maximum, a small increase in x neither increases Q (it would not be a maximum) nor, symmetrically, decreases it to first order; the rate of change must be zero. If dQ/dx were positive, moving right would increase Q, contradicting the maximum."),
  rc("An open tank with square base x m and volume 4 m³ has surface area A = x² + 16/x. Without the second derivative, confirm x = 2 gives a minimum.", "dA/dx = 2x − 16/x². At x = 1.9: 3.8 − 4.43 < 0; at x = 2.1: 4.2 − 3.63 > 0. − to +, so minimum. A(2) = 4 + 8 = 12 m².")
],
"questions": 7
})

# ---------------------------------------------------------------- V-intervals
ITEMS.append({
"id": "V-intervals",
"name": "Interval and set notation",
"premises": [
  P("A set is a collection of objects; {x : condition} means 'the set of all x such that the condition holds'.", D),
  P("A ∪ B (union) is the set of elements in A or B (or both). A ∩ B (intersection) is the set of elements in both.", D),
  P("Interval notation: [a, b] includes both ends (a ≤ x ≤ b); (a, b) excludes both (a < x < b); (a, b] means a < x ≤ b; (−∞, a) means x < a. Infinity always takes a round bracket because it is not a number that can be included.", C),
  P("'x < −3 or x > 5' describes two separate pieces; 'and' means both conditions together, so 'x < −3 and x > 5' describes nothing.", D),
  P("A boundary line or curve that is included in a region is shown by ≤ or ≥; one that is excluded by < or >.", C)
],
"concrete_case": "Solve x² − 2x − 15 > 0. Factorise: (x − 5)(x + 3) > 0. Test values: x = −4 gives 9 > 0 ✓; x = 0 gives −15 ✗; x = 6 gives 9 ✓. So the solution is two pieces: x < −3 or x > 5. Set notation: {x : x < −3} ∪ {x : x > 5}. Interval notation: (−∞, −3) ∪ (5, ∞). The opposite inequality x² − 2x − 15 ≤ 0 is the single piece −3 ≤ x ≤ 5: {x : −3 ≤ x ≤ 5}, or [−3, 5].",
"derivation": [
  "Step 1: solve the problem as inequalities first (critical values, then a sign or sketch argument).",
  "Step 2: count the pieces. A positive quadratic '> 0' gives two outer pieces; '< 0' gives one inner piece.",
  "Step 3 (set notation): each piece becomes {x : …}; join two pieces with ∪. One piece with two bounds stays inside one set: {x : −3 ≤ x ≤ 5}.",
  "Step 4 (interval notation): square bracket for an included end, round bracket for an excluded end or infinity.",
  "Step 5 (regions): for a region in the plane, write one inequality per boundary, each with the correct direction (is the region above or below that boundary?) and ≤/≥ if the boundary is included.",
  "Step 6 (context): intersect the algebraic answer with the physical restrictions (e.g. a length x − 2 must be positive, so x > 2)."
],
"statement": "Two-piece answers: {x : x < a} ∪ {x : x > b}. One piece: {x : a < x < b} or (a, b). Brackets: [ ] included, ( ) excluded; ∞ always ( ).",
"beyond_as": [
  "⚠ In set notation, the 'such that' symbol is ':' (OCR) or '|' (common elsewhere); both mean the same.",
  "⚠ OCR mark schemes apply set notation strictly (jun2024 3(b), jun2022 Q1): {x : x < −3 ∪ x > 2} mixes a set operation with inequalities and is not accepted, although a reader would understand it."
],
"history": "Set notation comes from Georg Cantor's set theory (1870s–1890s). The symbols ∪ and ∩ were introduced by Giuseppe Peano (1888). Interval brackets with ( and [ became standard in the 20th century.",
"uses": [
  "Quadratic inequality answers in set or interval notation (template quadratic-inequality).",
  "Ranges of k for the number of roots (template discriminant-roots).",
  "Regions bounded by lines and curves described by inequalities (template inequality-region).",
  "Trig inequalities over an interval (template trig-identity-quadratic).",
  "Reading where f(x) < c from a graph (template graphical-solution-roots)."
],
"working": {
  "what_examiners_expect": [
    "Critical values found with working (factorising or formula) when DR applies.",
    "Correct pieces chosen, then written in the notation requested: 'set notation' means curly brackets with ':' and ∪; 'interval notation' means brackets.",
    "Inequalities for regions written in terms of x and y (not labels), with ≤/≥ when boundaries are included.",
    "Physical restrictions applied in context (jun2025 Q5: x > 2)."
  ],
  "mark_lines": [
    ml("{x : x < −3} ∪ {x : x > 2}", "B1", "Correct set notation with union (B1ft).", 1, "nov2020", "6(a)"),
    ml("(x − 2)(x + 3) > 0", "A1", "Factorised inequality under DR.", 1, "nov2020", "6(a)"),
    ml("Critical values 2 and −3", "B1", "First B1 for the critical values.", 2, "jun2022", "1"),
    ml("{k : k < −4.5} ∪ {k : k > 0.5}", "B1", "Second mark requires set notation.", 2, "jun2024", "3(b)"),
    ml("(2, 5/2] in interval notation", "A1", "cao; uses the context restriction x > 2.", 2, "jun2025", "5"),
    ml("y ≤ 0 and y ≥ 3x² + 24x + 5", "B1", "One B1 each for the two boundaries, non-strict.", 2, "jun2024", "1(b)"),
    ml("y ≤ −2x + 4, y ≥ x² − 4, x ≥ 0", "B1", "One B1 per boundary inequality.", 2, "nov2021", "2"),
    ml("k < −3/2 or k > 3/2", "A1", "Two-piece answer with 'or'.", 2, "jun2023", "1"),
    ml("0° < θ < 30°, 150° < θ < 222°, 318° < θ < 360°", "A1", "All three intervals from the graph (cao).", 2, "jun2019", "6(b)")
  ],
  "accepted_alternatives": [
    "Interval notation with union, ( ) instead of { } in nov2020 6(a) (that scheme allowed it); jun2022 Q1 allowed only curly-bracket set notation.",
    "'or' or a comma between two pieces when set notation is not demanded (nov2020 6(a) A1).",
    "−43 ≤ y ≤ 0 as the y-bound for jun2024 1(b).",
    "Strict inequalities in regions earn a special-case mark only (SC B1 or B2)."
  ],
  "refused": [
    "{k > 0.5} ∪ {k < −4.5} and {k : k > 0.5 or k < −4.5} (jun2024 3(b) report).",
    "{x : x < −3 ∪ x > 2} (jun2022 Q1 report).",
    "−3 < x > 2 (nov2020 6(a) reject).",
    "Set notation when interval notation is asked (jun2025 Q5 report).",
    "Inequalities in terms of labels R, l₁, C (jun2023 7(b), jun2024 1(b))."
  ],
  "dr": "nov2020 6(a) and jun2025 Q5 were DR: the factorisation or formula had to be shown; calculator-found critical values lost marks."
},
"worked_example": {
  "question": "In this question you must show detailed reasoning. Solve x² − 2x − 15 > 0, giving your answer in set notation. Then give the solution of x² − 2x − 15 ≤ 0 in interval notation.",
  "lines": [
    wl("x² − 2x − 15 = (x − 5)(x + 3)", "M1", "Factorise (shown, because of DR)."),
    wl("Critical values x = 5, x = −3", "A1", "Roots of the quadratic."),
    wl("Parabola opens upwards, so (x − 5)(x + 3) > 0 outside the roots: x < −3 or x > 5", "A1", "Correct pieces with a reason."),
    wl("{x : x < −3} ∪ {x : x > 5}", "B1", "Set notation with union."),
    wl("x² − 2x − 15 ≤ 0 for −3 ≤ x ≤ 5, i.e. [−3, 5]", "B1", "Interval notation with included endpoints.")
  ],
  "answer": "{x : x < −3} ∪ {x : x > 5}; [−3, 5]"
},
"traps": [
  "Using ∩ instead of ∪ for two separate pieces.",
  "Putting ∪ inside one set: {x : x < −3 ∪ x > 5}.",
  "Using a square bracket next to ∞.",
  "Strict inequalities for a region whose boundaries are included.",
  "Ignoring the context restriction (a length must be positive)."
],
"reasoning_checks": [
  rc("Explain why {x : x < −3} ∩ {x : x > 5} is the empty set, while the union is the solution of x² − 2x − 15 > 0.", "No number is both less than −3 and greater than 5, so the intersection has no elements. The solution needs numbers in either piece, which is the union."),
  rc("A cuboid has sides 3, 2x + 1 and x − 2 cm and volume at most 9 cm³. The algebra gives −1 ≤ x ≤ 5/2. Why is the answer (2, 5/2]?", "Lengths must be positive: x − 2 > 0 ⇒ x > 2 (and 2x + 1 > 0 then holds). Intersect with −1 ≤ x ≤ 5/2 to get 2 < x ≤ 5/2, which is (2, 5/2]."),
  rc("The region is above y = x² − 4, below y = −2x + 4, and to the right of the y-axis, boundaries included. Write it with inequalities and say which inequality would change if the region were to the left of the y-axis.", "y ≥ x² − 4, y ≤ −2x + 4, x ≥ 0. To the left: x ≤ 0.")
],
"questions": 10
})
