from h import *

ITEMS = []

# ---------------------------------------------------------------- R-power-rule-int
ITEMS.append({
"id": "R-power-rule-int",
"name": "Integrating xⁿ",
"premises": [
  P("Indefinite integration is the reverse of differentiation: ∫f(x) dx = F(x) + c means F′(x) = f(x). F is called an antiderivative of f.", D),
  P("Power rule for differentiation: d/dx(xⁿ⁺¹) = (n + 1)xⁿ.", R),
  P("The derivative of any constant is 0, so if F is an antiderivative then so is F + c for every constant c.", R),
  P("Two functions with the same derivative on an interval differ by a constant (a consequence of the mean value theorem).", R),
  P("Notation: ∫ … dx; the 'dx' names the variable. The answer to an indefinite integral includes '+ c'.", C)
],
"concrete_case": "Which function has derivative 6x²? Try x³: derivative 3x², too small by a factor 2, so try 2x³: derivative 6x² ✓. But 2x³ + 5 and 2x³ − 1 also have derivative 6x². So ∫6x² dx = 2x³ + c. General pattern: to undo 'multiply by the power and reduce it by 1', we 'raise the power by 1 and divide by the new power'.",
"derivation": [
  "Step 1: we want F with F′(x) = xⁿ. Differentiation reduces the power by 1, so F must contain xⁿ⁺¹.",
  "Step 2: d/dx(xⁿ⁺¹) = (n + 1)xⁿ: one factor (n + 1) too many. Divide by it: d/dx[xⁿ⁺¹/(n + 1)] = xⁿ.",
  "Step 3: this needs n + 1 ≠ 0, i.e. n ≠ −1. For n = −1 the formula would divide by zero; ∫x⁻¹ dx is a different function (ln|x|).",
  "Step 4: add c, because every antiderivative is xⁿ⁺¹/(n + 1) + c (premises 3 and 4).",
  "Step 5: linearity: ∫(af + bg) dx = a∫f dx + b∫g dx, because differentiation is linear. So integrate term by term, keeping coefficients.",
  "Step 6: prepare terms first: √x = x^(½), 4/x² = 4x⁻², (x² + 1)/x = x + x⁻¹ (but the x⁻¹ part cannot be integrated with this rule).",
  "Step 7: check by differentiating the answer: you must get back the integrand."
],
"statement": "∫xⁿ dx = xⁿ⁺¹/(n + 1) + c for n ≠ −1; ∫kxⁿ dx = kxⁿ⁺¹/(n + 1) + c; integrate sums term by term.",
"beyond_as": [
  "⚠ 'Differ by a constant' holds on an interval. On a domain with a gap (e.g. x ≠ 0 for x⁻²) the constant can be different on each side; exam questions ignore this.",
  "⚠ ∫x⁻¹ dx = ln|x| + c is the missing case; it appears in A-level Year 2.",
  "⚠ Products and quotients cannot be integrated factor by factor: ∫x·x dx = x³/3, not (x²/2)(x²/2)."
],
"history": "The link between areas (integration) and tangents (differentiation) was seen by Isaac Barrow, then made into a general method by Newton and Leibniz in the 1660s–1680s. The symbol ∫ is Leibniz's elongated S for 'summa' (1675).",
"uses": [
  "Indefinite integral of a sum of powers with + c (template integrate-powers).",
  "Find a curve from its gradient and a point (template curve-from-gradient).",
  "Definite integrals and areas (template area-under-curve; template integral-condition-find-unknown).",
  "Displacement from velocity and velocity from acceleration (template kinematics-calculus).",
  "Total distance with a change of direction (template kinematics-total-distance)."
],
"working": {
  "what_examiners_expect": [
    "Rewrite roots and reciprocals as powers before integrating (OCR awards a mark for this in specimen 5(b)(i) and jun2018 4(b)).",
    "Each term with the power increased by 1 and divided by the new power.",
    "'+ c' in every indefinite integral.",
    "No integral sign or 'dx' left in the final answer."
  ],
  "mark_lines": [
    ml("At least one power increased by one", "M1", "Method mark for the attempt to integrate.", 1, "specimen", "5(a)"),
    ml("x⁴/4 − 3x² + c", "A1", "Two A1 marks; the second needs + c.", 1, "specimen", "5(a)"),
    ml("4/x² written as 4x⁻²", "B1", "Index form before integrating.", 1, "specimen", "5(b)(i)"),
    ml("√x written as x^(½), then x^(3/2) after integrating", "M1", "Two separate M marks in jun2018 4(b).", 1, "jun2018", "4(b)"),
    ml("−(8/3)x^(3/2)", "A1", "Coefficient 4 ÷ (3/2) = 8/3.", 1, "jun2018", "4(b)"),
    ml("+ c in the final answer", "B1", "Separate mark for the constant; lost if ∫ or dx remains.", 1, "jun2018", "4(b)"),
    ml("2x³ + x⁻² + c", "B1", "B1 for + c (separate from the term marks).", 1, "nov2020", "1(b)"),
    ml("3x²/2 + 5/(2x²) + c", "A1", "All correct including + c.", 1, "jun2019", "1(c)")
  ],
  "accepted_alternatives": [
    "Unsimplified coefficients such as −2x⁻²/(−2) (nov2020 1(b)).",
    "Isw after a correct answer, e.g. writing 'y =' in front or trying to find c (jun2018 4(b)).",
    "Correct answer with no working gets full marks in plain integration questions (jun2018 4(b))."
  ],
  "refused": [
    "Omitting + c (the most common error in jun2018 4(b) and jun2019 1(c)); penalised once across specimen 5(a) and 5(b)(i).",
    "Leaving ∫ or dx in the answer (loses the final B1 in jun2018 4(b)).",
    "Multiplying by x instead of raising powers (jun2019 Q7 note).",
    "Differentiating instead of integrating (jun2025 Q2 report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Find ∫(6x² − 4/x³ + 3√x) dx.",
  "lines": [
    wl("= ∫(6x² − 4x⁻³ + 3x^(½)) dx", "B1", "Index form for every term."),
    wl("6x³/3 − 4x⁻²/(−2) + 3x^(3/2)/(3/2)", "M1", "Each power raised by 1 and divided by the new power."),
    wl("= 2x³ + 2x⁻² + 2x^(3/2)", "A1", "Simplified coefficients: −4/−2 = 2 and 3 ÷ 3/2 = 2."),
    wl("+ c", "B1", "Constant of integration."),
    wl("Check: d/dx(2x³ + 2x⁻² + 2x^(3/2)) = 6x² − 4x⁻³ + 3x^(½) ✓", "", "Differentiate back to confirm.")
  ],
  "answer": "2x³ + 2/x² + 2x^(3/2) + c"
},
"traps": [
  "Forgetting + c.",
  "Dividing by the old power instead of the new one (∫x² = x³/2 is wrong).",
  "Negative indices: ∫x⁻³ dx = x⁻²/(−2), not x⁻⁴/(−4) (that is differentiating).",
  "Fractional coefficients: dividing by 3/2 means multiplying by 2/3.",
  "Trying the rule on x⁻¹."
],
"reasoning_checks": [
  rc("Explain why ∫x⁻¹ dx cannot be x⁰/0 + c, and test what x⁰/0 would even mean.", "x⁰ = 1, and 1/0 is undefined. Also, x⁰ is constant, so its derivative is 0, never x⁻¹. A new function (ln x) is needed."),
  rc("Two students give ∫2x dx as x² + 3 and x² − 7. Who is right?", "Both are antiderivatives because both differentiate to 2x; the general answer x² + c includes both."),
  rc("Find a function whose derivative is 5x^(¾) and check it.", "5x^(7/4)/(7/4) = (20/7)x^(7/4). Derivative: (20/7)(7/4)x^(¾) = 5x^(¾) ✓.")
],
"questions": 29
})

# ---------------------------------------------------------------- T-integrate
ITEMS.append({
"id": "T-integrate",
"name": "Integrating and finding the constant",
"premises": [
  P("∫f(x) dx = F(x) + c, where F′ = f. Each value of c gives a different curve; together they form a family of vertical translations of one another.", D),
  P("A point (x₀, y₀) on the curve fixes c, because exactly one member of the family passes through it.", R),
  P("If dy/dx is given and the curve passes through a point, y = ∫(dy/dx) dx with c chosen to fit the point.", R),
  P("For a second derivative, integrate twice; each integration introduces its own constant, and each needs its own condition.", R),
  P("The answer to 'find the equation of the curve' must be an equation, i.e. it starts 'y = …'.", C)
],
"concrete_case": "A curve has gradient 2x. Possible curves: y = x², y = x² + 1, y = x² − 3, … (every vertical shift of y = x² has the same gradient at each x). Which one passes through (1, 5)? y = x² + c with 5 = 1 + c gives c = 4, so y = x² + 4. Check: at x = 1, y = 5 ✓; gradient 2x ✓.",
"derivation": [
  "Step 1: rewrite dy/dx in powers and integrate term by term, writing + c.",
  "Step 2: substitute the given point (x₀, y₀) into y = F(x) + c.",
  "Step 3: solve for c.",
  "Step 4: write the final equation y = F(x) + c with the number for c.",
  "Step 5 (two conditions): if the gradient is given in terms of a second derivative, integrate once (constant k), use a gradient condition (e.g. dy/dx = 0 at a stationary point), integrate again (constant c), use a point.",
  "Step 6 (unknown in the point): if the point contains an unknown, e.g. (2, a) and (3, 2a), substitute both to get two simultaneous equations in a and c."
],
"statement": "Curve from gradient: y = ∫(dy/dx) dx = F(x) + c, then substitute a known point to find c; write 'y = …'.",
"beyond_as": [
  "⚠ This is the simplest differential equation, dy/dx = f(x). Equations where dy/dx depends on y (e.g. dy/dx = ky) need other methods (A-level Year 2)."
],
"history": None,
"uses": [
  "Indefinite integrals with + c (template integrate-powers).",
  "Find the equation of a curve from its gradient and a point, then intersect it with a line (template curve-from-gradient).",
  "Velocity from acceleration with an initial condition (template kinematics-calculus).",
  "Integrate twice using a stationary point and a point (template curve-from-gradient)."
],
"working": {
  "what_examiners_expect": [
    "The integration with + c.",
    "Substitution of the point shown, then c found.",
    "Final answer as an equation 'y = …' (jun2022 5(a), nov2021 6(b)).",
    "If the curve is then intersected with a line, the resulting equation and its solution shown (jun2024 Q6, jun2026 Q8 DR)."
  ],
  "mark_lines": [
    ml("x³/3 − 3x²/2 (+ c)", "A1", "Integration of x² − 3x.", 1, "jun2022", "5(a)"),
    ml("Substitute (6, 20) to find c", "M1", "Use the point (dependent on integrating).", 1, "jun2022", "5(a)"),
    ml("y = x³/3 − 3x²/2 + 2", "A1", "Must include 'y ='.", 1, "jun2022", "5(a)"),
    ml("−x² + c, then (4, −13) gives c = 3", "M1", "Integrate then use the point.", 1, "jun2024", "6"),
    ml("y′ = 0 at x = −1 gives k = 3", "M1", "First constant from the stationary condition.", 2, "nov2021", "6(b)"),
    ml("Use (−1, ¼) to find c", "M1", "Second constant from the point.", 2, "nov2021", "6(b)"),
    ml("v = 2t² − 9t + 9 using v = 2 at t = 1", "A1", "Velocity from acceleration with initial condition.", 2, "jun2023", "10(a)"),
    ml("Two equations in a and c from (2, a) and (3, 2a); c = −2", "M1", "Simultaneous conditions.", 1, "jun2026", "8")
  ],
  "accepted_alternatives": [
    "f(x) = … instead of y = … (jun2022 5(a)).",
    "Missing + c condoned for the integration method marks in nov2021 6(b), but the constant must then be found.",
    "Using the chord-gradient property of a parabola (jun2026 Q8)."
  ],
  "refused": [
    "Omitting + c, so the point cannot be used (jun2024 Q6: '+ c must be included').",
    "Setting the integral equal to 0, or writing a straight line using the gradient (jun2022 5(a) report).",
    "Answer without 'y =' (nov2021 6(b): must include y =).",
    "v = (4t − 9)t: multiplying by t instead of integrating (jun2023 10(a) report)."
  ],
  "dr": "jun2026 Q8 was DR: the quadratic for the intersection had to be solved with working, and the answer given as coordinates."
},
"worked_example": {
  "question": "A curve has gradient dy/dx = 3x² − 4x + 1 and passes through the point (2, 5). Find the equation of the curve.",
  "lines": [
    wl("y = ∫(3x² − 4x + 1) dx = x³ − 2x² + x + c", "M1", "Integrate each term, with + c."),
    wl("x³ − 2x² + x correct", "A1", "Correct integral."),
    wl("At (2, 5): 5 = 8 − 8 + 2 + c", "M1", "Substitute the point."),
    wl("c = 3", "A1", "Solve for c."),
    wl("y = x³ − 2x² + x + 3", "A1", "Equation with 'y ='.")
  ],
  "answer": "y = x³ − 2x² + x + 3"
},
"traps": [
  "No + c, then forcing the curve through the point anyway.",
  "Substituting the point into dy/dx instead of y.",
  "Writing the tangent line y − 5 = m(x − 2) instead of integrating.",
  "Using the same letter for two different constants when integrating twice."
],
"reasoning_checks": [
  rc("Why does a gradient condition alone never fix c?", "Changing c shifts the curve vertically, which does not change any gradient. Only a condition on y-values (a point) can select one curve."),
  rc("d²y/dx² = 6x. The curve has a stationary point at (1, 2). Find y.", "dy/dx = 3x² + k; 0 = 3 + k ⇒ k = −3. y = x³ − 3x + c; 2 = 1 − 3 + c ⇒ c = 4. y = x³ − 3x + 4."),
  rc("A curve with gradient 2x + 3 passes through (2, a) and (3, 2a). Find a.", "y = x² + 3x + c. 10 + c = a and 18 + c = 2a. Subtract: 8 = a, so c = −2.")
],
"questions": 10
})

# ---------------------------------------------------------------- R-definite-area
ITEMS.append({
"id": "R-definite-area",
"name": "Definite integrals and area",
"premises": [
  P("The definite integral ∫ₐᵇ f(x) dx is the limit of sums of f(x)·δx over thin strips from a to b (Riemann sum). Strips where f < 0 contribute negatively: it is a signed area.", D),
  P("Notation: [F(x)]ₐᵇ means F(b) − F(a).", C),
  P("Fundamental theorem of calculus: if F′ = f, then ∫ₐᵇ f(x) dx = F(b) − F(a).", R),
  P("Area is a positive quantity by definition.", D),
  P("The roots of f(x) = 0 are where the curve crosses the x-axis; between consecutive roots f keeps one sign (for continuous f).", R)
],
"concrete_case": "Area under y = x² from x = 0 to 3. Strips of width 1 using right-hand heights: 1 + 4 + 9 = 14 (too big); left-hand heights: 0 + 1 + 4 = 5 (too small). Width 0.5, right heights: 0.5(0.25 + 1 + 2.25 + 4 + 6.25 + 9) = 11.375. With 1000 strips the right sum is 9.0135. Exact: [x³/3]₀³ = 9 − 0 = 9. Now y = x² − 2x from 0 to 3: ∫₀² = −4/3 (below the axis), ∫₂³ = +4/3, so ∫₀³ = 0, but the area enclosed is 4/3 + 4/3 = 8/3.",
"derivation": [
  "Step 1: let A(x) be the area under y = f(x) from a fixed a up to x (f ≥ 0 for now).",
  "Step 2: A(x + h) − A(x) is a thin strip of width h whose height is between the least and greatest values of f on [x, x + h]. So [A(x + h) − A(x)]/h lies between those values.",
  "Step 3: as h → 0, both bounds tend to f(x) (f continuous). Hence A′(x) = f(x): the area function is an antiderivative of f.",
  "Step 4: any antiderivative F differs from A by a constant: A(x) = F(x) + c. Since A(a) = 0, c = −F(a). So area from a to b = A(b) = F(b) − F(a).",
  "Step 5: where f < 0, the strips f(x)·δx are negative, so the integral is negative there. To get area, split the interval at the roots, integrate each piece, and add the absolute values.",
  "Step 6: + c is not needed in a definite integral, because it cancels in F(b) − F(a)."
],
"statement": "∫ₐᵇ f(x) dx = F(b) − F(a). Area between curve and x-axis = sum of |∫| over the pieces between consecutive roots.",
"beyond_as": [
  "⚠ The theorem needs f continuous on [a, b]. ∫₋₁¹ x⁻² dx 'computed' as [−1/x]₋₁¹ = −2 is nonsense: the integrand is positive and infinite at x = 0, and the integral does not exist.",
  "⚠ The Riemann-sum definition is a limit; Riemann (1854) made it precise. Some functions have no Riemann integral (Lebesgue's theory, 1902, handles more)."
],
"history": "Archimedes (c. 250 BC) found the area of a parabolic segment as 4/3 of an inscribed triangle by exhausting it with triangles: a limiting process 1900 years before calculus. Barrow, Newton and Leibniz found that area and gradient are inverse processes (the fundamental theorem). Riemann gave the modern definition of the integral as a limit of sums in 1854.",
"uses": [
  "Area between a curve and the x-axis, with regions below the axis (template area-under-curve).",
  "A definite integral or area equals a given value: find a constant or limit (template integral-condition-find-unknown).",
  "Total distance from velocity with a change of direction (template kinematics-total-distance).",
  "Displacement over an interval as ∫v dt (template kinematics-calculus)."
],
"working": {
  "what_examiners_expect": [
    "Roots found with working (DR questions), so the limits of each region are justified.",
    "Integration shown, then substitution of limits shown as F(b) − F(a).",
    "Separate integrals for parts above and below the axis; the negative one made positive with a comment, never by writing −4 = 4.",
    "A region below the axis whose area is given as A means the integral equals −A (jun2024 Q6).",
    "Exact answers when asked; reject roots outside the region with a reason."
  ],
  "mark_lines": [
    ml("Add absolute areas from 1 to 2 and 2 to 5", "M1", "Split at the root x = 2.", 1, "specimen", "5(b)(ii)"),
    ml("Total area 2.8", "A1", "Signed integral from 1 to 5 (±4/5) only scores a special case.", 1, "specimen", "5(b)(ii)"),
    ml("Either 8 (from −3 to −1) or −375/4 (from −1 to 4)", "A1", "Separate integrals.", 1, "nov2020", "5(c)"),
    ml("Combine as I₁ − I₂ with one positive and one negative", "M1", "Adding 8 + (−93.75) gets M0.", 1, "nov2020", "5(c)"),
    ml("One region gives ∓4; use symmetry or add with the same sign", "M1", "x³ − 4x from −2 to 2 integrates to 0, which scores at most 3.", 1, "jun2023", "5"),
    ml("Use limits 0 to 2 and set equal to −48", "M1", "Area 48 below the axis means the integral is −48.", 2, "jun2024", "6"),
    ml("Substitute limits 1 and p: p⁴/12 − p³/2 + 2p − 19/12", "A1", "Definite integral as a function of the upper limit.", 1, "jun2022", "5(b)"),
    ml("∫₀³ v dt and ∫₃⁶ v dt separately: −117/4 and 261/4, total 94.5 m", "A1", "Split at the change of direction.", 2, "jun2022", "11(c)")
  ],
  "accepted_alternatives": [
    "Calculator evaluation of definite integrals where DR is not stated (nov2020 5(c), specimen 5(b)(ii) 'BC').",
    "Writing the area below the axis as ∫ from the upper to the lower root, e.g. ∫₀⁻² as −4 consistently (jun2023 Q5).",
    "Difference of two integrals for a combined shape (jun2023 Q5 alternative)."
  ],
  "refused": [
    "A single integral across a root for an area: ∫₋₃⁴ gives net area (nov2020 5(c) reject).",
    "Changing a negative integral to positive without comment, or writing −4 = 4 (jun2023 Q5 report).",
    "Using +48 for a region below the axis (jun2024 Q6 report).",
    "Substituting limits into the part (a) curve instead of integrating it (jun2022 5(b) report)."
  ],
  "dr": "jun2023 Q5 (total area of y = x³ − 4x) was DR: the factorisation x(x² − 4) and roots had to be shown, then the integration and limits; an answer with no working scored only a special case."
},
"worked_example": {
  "question": "In this question you must show detailed reasoning. Find the total area enclosed between y = x² − 2x, the x-axis and the line x = 3.",
  "lines": [
    wl("x² − 2x = x(x − 2) = 0 ⇒ x = 0 or 2", "B1", "Roots found with working: region splits at x = 2."),
    wl("∫(x² − 2x) dx = x³/3 − x²", "M1", "Integrate."),
    wl("∫₀² = (8/3 − 4) − 0 = −4/3 (below the axis)", "A1", "First region, negative as expected."),
    wl("∫₂³ = (9 − 9) − (8/3 − 4) = 4/3", "A1", "Second region."),
    wl("Total area = |−4/3| + 4/3 = 8/3", "M1", "Add the magnitudes, with the reason (region 0 to 2 is below the axis)."),
    wl("Area = 8/3", "A1", "Positive final answer; note ∫₀³ = 0 would be wrong.")
  ],
  "answer": "8/3"
},
"traps": [
  "Integrating straight across a root and getting a net (possibly zero) value.",
  "Writing −4/3 = 4/3.",
  "Sign errors with limits: F(b) − F(a), upper minus lower.",
  "Forgetting that a given area below the axis means a negative integral.",
  "Total distance: integrating v from 0 to T without splitting where v = 0."
],
"reasoning_checks": [
  rc("∫₋₂² (x³ − 4x) dx = 0. Explain why, and what the total area is.", "x³ − 4x is odd: the region from −2 to 0 (above the axis, +4) and from 0 to 2 (below, −4) cancel. Total area 4 + 4 = 8."),
  rc("Why does the + c of an antiderivative not appear in a definite integral?", "(F(b) + c) − (F(a) + c) = F(b) − F(a): it cancels."),
  rc("Without integrating, decide the sign of ∫₁³ (x − 4) dx and explain.", "x − 4 < 0 for 1 ≤ x ≤ 3, so every strip is negative and the integral is negative (it equals −4).")
],
"questions": 16
})

# ---------------------------------------------------------------- T-area
ITEMS.append({
"id": "T-area",
"name": "Areas with integration",
"premises": [
  P("Area between y = f(x) ≥ 0, the x-axis and x = a, x = b is ∫ₐᵇ f(x) dx (see R-definite-area).", R),
  P("A region below the x-axis has integral equal to minus its area.", R),
  P("Area between two curves y = g(x) above y = h(x) from a to b is ∫ₐᵇ (g − h) dx, because each strip has height g − h.", R),
  P("Areas of standard shapes: triangle ½ × base × height; trapezium ½(a + b)h.", R),
  P("The limits of a region are found from the intersection points (solve the two equations simultaneously) or the axis crossings.", C)
],
"concrete_case": "Region between y = 6x − x² and y = 2x. Meet where 6x − x² = 2x, i.e. x(4 − x) = 0, so x = 0 and x = 4. Method A (difference): ∫₀⁴ (6x − x² − 2x) dx = [2x² − x³/3]₀⁴ = 32 − 64/3 = 32/3. Method B (shapes): area under the curve ∫₀⁴(6x − x²) dx = 48 − 64/3 = 80/3, minus the triangle under the line ½ × 4 × 8 = 16, gives 80/3 − 16 = 32/3. Both agree.",
"derivation": [
  "Step 1: sketch the region; mark where curves cross each other and the axis.",
  "Step 2: find all boundary x-values (roots, intersections, given lines).",
  "Step 3: decide for each sub-interval which function is on top and whether the region is above or below the x-axis.",
  "Step 4: write the area as a sum/difference of integrals and standard shapes (triangles, trapezia, rectangles).",
  "Step 5: integrate, substitute limits, combine with correct signs.",
  "Step 6 (unknown limit): if the area is given and a limit is unknown, set the expression in that limit equal to the area and solve; the equation is often a quadratic in disguise (in a^(2/3) or √a). Reject roots outside the region."
],
"statement": "Area = Σ |∫| over pieces between consecutive crossings; between curves ∫(top − bottom) dx; combine with triangle/trapezium areas where a boundary is a straight line.",
"beyond_as": [
  "⚠ ∫(top − bottom) dx works even if both curves are below the x-axis, because only the difference matters; but the 'top' function must stay on top throughout the interval of integration.",
  "⚠ Areas bounded by curves where x is a function of y (integrating with respect to y) are not in AS but follow the same logic."
],
"history": "Archimedes' Quadrature of the Parabola (c. 250 BC) found the area between a parabola and a chord as exactly 4/3 of a triangle: the first exact curved area. With y = 6x − x² and the chord y = 2x, the parabolic segment area 32/3 is 4/3 of the inscribed triangle with vertices (0, 0), (4, 8) and (2, 8), which has area 8.",
"uses": [
  "Total area for a curve crossing the axis (template area-under-curve).",
  "Area of a region bounded by a line, a curve and the axes (template area-under-curve).",
  "Area equals a value: find an unknown limit, rejecting extra roots (template integral-condition-find-unknown)."
],
"working": {
  "what_examiners_expect": [
    "Region boundaries justified (roots found with working under DR).",
    "Separate integrals for regions above and below the axis, with the negative one handled explicitly.",
    "Area of any straight-line piece by a standard formula (trapezium in nov2021 8(c)).",
    "For an unknown limit: the equation in that limit, solving with working, explicit rejection of invalid roots, exact answer."
  ],
  "mark_lines": [
    ml("x − ½x² + 12√x, limits 1 and 4 giving 7.5", "M1", "Integrate the curve and use the limits (M1dep*).", 2, "nov2021", "8(c)"),
    ml("Trapezium under l from 0 to 1: ½(23/4 + 6)(1)", "B1", "Straight-line piece by formula.", 2, "nov2021", "8(c)"),
    ml("Total 107/8", "A1", "Exact area.", 2, "nov2021", "8(c)"),
    ml("Area from 1 to 5 is 32/3", "B1", "First region found.", 2, "jun2019", "7"),
    ml("Reject (9 − √21)/2 since a > 5", "B1", "Explicit reason for rejection.", 2, "jun2019", "7"),
    ml("(3/2)a^(4/3) − (21/2)a^(2/3) − 24 + 42 = 45, solved as a quadratic in a^(2/3)", "M1", "Hidden quadratic, solved with working.", 2, "jun2018", "8"),
    ml("a = (9 + √21)/2 with a > 5", "A1", "Exact root and justification.", 2, "jun2025", "7(b)"),
    ml("Roots x = 0, ±2 from x(x² − 4)", "B1", "Roots with factorisation shown.", 1, "jun2023", "5")
  ],
  "accepted_alternatives": [
    "Symmetry for an odd function (jun2023 Q5).",
    "BC solving of a cubic with inexact roots for the method mark, exact root still needed for the A mark (jun2025 7(b)).",
    "Root x = 5 by symmetry or calculator (jun2025 7(b))."
  ],
  "refused": [
    "a = 27 with no working scores 0/9 (jun2018 Q8, DR).",
    "Non-exact final answers when exact is asked (jun2019 Q7, jun2025 7(b)).",
    "Reversed limits giving −100/3 without correction (jun2025 7(b) report)."
  ],
  "dr": "jun2018 Q8, nov2021 8(c) and jun2023 Q5 were DR: integration, limits and the solving of any resulting equation had to be written out."
},
"worked_example": {
  "question": "The curve y = 6x − x² and the line y = 2x meet at the origin and at point A. Find the exact area of the region enclosed between the curve and the line.",
  "lines": [
    wl("6x − x² = 2x ⇒ x² − 4x = 0 ⇒ x(x − 4) = 0", "M1", "Solve simultaneously to find the limits."),
    wl("x = 0 or 4, so A = (4, 8)", "A1", "Point A."),
    wl("Area = ∫₀⁴ [(6x − x²) − 2x] dx = ∫₀⁴ (4x − x²) dx", "M1", "Top minus bottom (curve above line for 0 < x < 4, e.g. at x = 1: 5 > 2)."),
    wl("= [2x² − x³/3]₀⁴", "A1", "Correct integral."),
    wl("= (32 − 64/3) − 0 = 32/3", "A1", "Exact area.")
  ],
  "answer": "32/3"
},
"traps": [
  "Using the wrong function on top.",
  "Missing a straight-line piece of the boundary.",
  "Keeping a root that lies outside the region.",
  "Decimal answers where exact is required."
],
"reasoning_checks": [
  rc("Check that the region between y = 6x − x² and y = 2x has area 4/3 of the triangle with vertices (0, 0), (4, 8) and the point of the parabola where its tangent is parallel to y = 2x.", "dy/dx = 6 − 2x = 2 ⇒ x = 2, point (2, 8). Triangle (0,0),(4,8),(2,8): base along y = 8 from x = 2 to x = 4 has length 2, height 8 above the origin: area ½ × 2 × 8 = 8. 4/3 × 8 = 32/3 ✓ (Archimedes)."),
  rc("Why can ∫(g − h) dx be used even when both curves lie below the x-axis?", "Each strip has height g(x) − h(x) > 0 regardless of where the axis is, so the integral of the difference is the area between them."),
  rc("∫₄ᵃ (4/√x + 3) dx = 7 gives 3a + 8√a − 35 = 0. Solve it and explain the rejection.", "Put u = √a: 3u² + 8u − 35 = 0 ⇒ (3u − 7)(u + 5) = 0, u = 7/3 or −5. √a cannot be negative, so √a = 7/3 and a = 49/9.")
],
"questions": 7
})

# ---------------------------------------------------------------- T-intersections
ITEMS.append({
"id": "T-intersections",
"name": "Intersections and number of roots",
"premises": [
  P("A point lies on both graphs y = f(x) and y = g(x) exactly when its coordinates satisfy both equations, so the x-coordinates of intersection are the solutions of f(x) = g(x).", R),
  P("The roots of an equation h(x) = 0 are the x-intercepts of y = h(x). Rewriting h(x) = 0 as f(x) = g(x) changes the picture but not the solutions.", R),
  P("For ax² + bx + c = 0 (a ≠ 0), the discriminant Δ = b² − 4ac decides the number of real roots: Δ > 0 two, Δ = 0 one repeated, Δ < 0 none (from the quadratic formula: √Δ must be real).", R),
  P("A line is tangent to a quadratic curve or a circle when substituting gives a quadratic with Δ = 0 (exactly one point of contact).", R),
  P("Real roots means roots that are real numbers; 'distinct' means different from each other.", D)
],
"concrete_case": "How many times does y = kx − 1 meet y = x² + 3? Equate: x² + 3 = kx − 1, so x² − kx + 4 = 0 with Δ = k² − 16. k = 3: Δ = −7, no meeting. k = 4: Δ = 0, the line touches (tangent) at x = 2, point (2, 7). k = 5: Δ = 9, two points: x² − 5x + 4 = (x − 1)(x − 4), points (1, 4) and (4, 19).",
"derivation": [
  "Step 1: to find intersections, set the expressions for y equal (or substitute a line into a curve or circle).",
  "Step 2: rearrange to '= 0' and solve; each real root gives an x-coordinate; substitute into the simpler equation for y.",
  "Step 3: to count roots without solving, use the discriminant of the resulting quadratic. Tangent: Δ = 0; meets: Δ ≥ 0; misses: Δ < 0.",
  "Step 4 (graphical solution): to solve a hard equation with a given graph y = f(x), rearrange it as f(x) = (line), draw the line on the graph, and read the x-coordinates of the crossings.",
  "Step 5 (translations): x³ − 6x² + 9x + k = 0 has the same roots as x³ − 6x² + 9x = −k: the horizontal line y = −k meets the cubic a number of times that depends on where it lies relative to the turning points.",
  "Step 6: from a completed square p(x + q)² + r = 0 with p > 0: r < 0 two roots, r = 0 one, r > 0 none, because p(x + q)² ≥ 0."
],
"statement": "Intersections solve f(x) = g(x); the number of roots equals the number of crossings; for quadratics count with Δ = b² − 4ac.",
"beyond_as": [
  "⚠ Δ counts real roots of a quadratic only. A cubic always has at least one real root; its number of roots is decided by its turning points, not by a discriminant (jun2019 4(b) report warns against using a discriminant on a cubic).",
  "⚠ Graphical readings are approximate (±0.1 typically) and depend on drawing accuracy; they are not proofs."
],
"history": "Descartes's La Géométrie (1637) introduced solving geometric problems by intersecting curves defined by equations; finding a tangent by requiring a double root (Δ = 0) is essentially his 'method of normals'.",
"uses": [
  "Solve an equation graphically by drawing a suitable line (template graphical-solution-roots).",
  "Number of roots from a sketch, including a vertical translation by k (template graphical-solution-roots).",
  "Line tangent to or meeting a curve/circle via the discriminant (template line-meets-curve-discriminant).",
  "Number of roots from a completed square (template complete-the-square).",
  "Collinearity of points (template vectors-coordinates).",
  "Intersections of a line and a curve by substitution (template simultaneous-line-curve)."
],
"working": {
  "what_examiners_expect": [
    "The equation formed by equating or substituting, rearranged to '= 0'.",
    "The discriminant written explicitly (b² − 4ac with values) and the condition (= 0, > 0, ≥ 0, < 0).",
    "For graphical methods: the line identified algebraically, then drawn; readings consistent with the drawn line.",
    "For counting roots: an explanation in words that links the equation to the curves (e.g. 'x ln x − k = 0 is equivalent to ln x = k/x, and these curves cross once').",
    "Final answers in the requested form (inequalities for ranges of k; coordinates for points)."
  ],
  "mark_lines": [
    ml("Rearrange to x² − 4x + 3 = mx + c", "M1", "Make the given curve appear on one side.", 1, "jun2022", "3(a)"),
    ml("m = −1, c = 2", "A1", "The line y = −x + 2 to draw.", 1, "jun2022", "3(a)"),
    ml("Draw their line; roots 0.4 and 2.6", "M1", "Readings must come from a drawn line.", 1, "jun2022", "3(b)"),
    ml("Shows x ln x − k = 0 is equivalent to ln x = k/x", "B1", "The rearrangement linking equation and sketch.", 2, "nov2020", "2(b)"),
    ml("Curves intersect exactly once, so one real root", "B1", "Conclusion from the sketch.", 2, "nov2020", "2(b)"),
    ml("Discriminant = 0: (m + 1)² − 16 = 0, reject m = −5", "M1", "Tangency condition.", 1, "nov2021", "9"),
    ml("Form discriminant (6 + 2m)² − 20(1 + m²) ≥ 0", "M1", "Real solutions condition.", 1, "jun2022", "7(a)"),
    ml("k > 0 or k < −4", "A1", "From translating the cubic by its turning-point values.", 1, "jun2019", "4(b)"),
    ml("r < 0: two roots; r = 0: one; r > 0: none", "A1", "All three cases.", 2, "jun2018", "4(iii)")
  ],
  "accepted_alternatives": [
    "Calculus route for a tangent from an external point: gradient 2x − 1 and tangent through (0, 2) (nov2021 Q9).",
    "Clear correct diagram for collinearity (nov2020 2(a)).",
    "'Zero', 'none', '0' for no real roots (jun2018 4(ii))."
  ],
  "refused": [
    "Correct roots not obtained from a drawn line, or from the axis intercepts of the given curve (jun2022 3(b)).",
    "Using y = 0 instead of the required line (jun2026 2(b) reject).",
    "Strict inequality when the condition is 'real solutions' (≥ 0) (jun2022 7(a)).",
    "Only k > 0, or −4 < k < 0, for 'exactly one root' (jun2019 4(b) report)."
  ],
  "dr": "nov2021 Q9 and jun2022 7(a) were DR: substitution, discriminant and solving all shown."
},
"worked_example": {
  "question": "In this question you must show detailed reasoning. The line y = kx − 1 and the curve y = x² + 3 are given. (a) Find the values of k for which the line is a tangent to the curve. (b) For k = 5, find the coordinates of the points of intersection.",
  "lines": [
    wl("x² + 3 = kx − 1 ⇒ x² − kx + 4 = 0", "M1", "Equate and rearrange to '= 0'."),
    wl("Tangent ⇔ Δ = 0: (−k)² − 4(1)(4) = 0", "M1", "Discriminant with values substituted."),
    wl("k² = 16 ⇒ k = ±4", "A1", "Both values (both lines are tangents)."),
    wl("k = 5: x² − 5x + 4 = 0 ⇒ (x − 1)(x − 4) = 0", "M1", "Solve with working."),
    wl("x = 1, y = 5(1) − 1 = 4; x = 4, y = 19", "A1", "y from the line."),
    wl("(1, 4) and (4, 19)", "A1", "Coordinates as pairs.")
  ],
  "answer": "(a) k = 4 or k = −4; (b) (1, 4) and (4, 19)."
},
"traps": [
  "Forgetting to rearrange to '= 0' before reading a, b, c.",
  "Using Δ > 0 when the question says 'real roots' (needs ≥ 0).",
  "Reading roots from the curve's x-intercepts instead of from the drawn line.",
  "Losing the sign in −k: b = −k, so b² = k².",
  "For a cubic shifted by k, mixing up which side of each turning point value gives one root."
],
"reasoning_checks": [
  rc("To solve x² − 3x + 1 = 0 using the graph of y = x² − 4x + 3, which line should be drawn? Justify.", "x² − 3x + 1 = 0 ⇔ x² − 4x + 3 = −x + 2 (add −x + 2 to both sides). So draw y = −x + 2; its crossings with the given curve have x-coordinates equal to the roots."),
  rc("y = x³ − 6x² + 9x has turning points (1, 4) and (3, 0). For which k does x³ − 6x² + 9x + k = 0 have three distinct real roots?", "The equation is x³ − 6x² + 9x = −k. Three crossings need the horizontal line strictly between the turning values: 0 < −k < 4, i.e. −4 < k < 0."),
  rc("Why does Δ = 0 correspond to a tangent?", "Δ = 0 means the quadratic has a repeated root: the line meets the curve at a single x where the two touch, with equal gradients. Two distinct roots mean it cuts the curve; none means it misses.")
],
"questions": 12
})
