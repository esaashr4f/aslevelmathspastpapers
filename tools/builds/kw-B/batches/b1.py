from h import *

ITEMS = []

# ---------------------------------------------------------------- F-first-principles
ITEMS.append({
"id": "F-first-principles",
"name": "Differentiation from first principles",
"premises": [
  P("The gradient of a straight line through (x₁, y₁) and (x₂, y₂) is (y₂ − y₁)/(x₂ − x₁): 'rise over run'. A curve has no single gradient, so we must define what 'gradient at a point' means.", D),
  P("A chord is the straight line joining two points on a curve. For y = f(x), the chord from (x, f(x)) to (x + h, f(x + h)) has gradient [f(x + h) − f(x)]/h, where h ≠ 0 is the horizontal step.", D),
  P("'lim (h→0) g(h) = L' means: g(h) can be made as close to L as we like by taking h close enough to 0, with h never actually equal to 0.", D),
  P("The derivative (gradient function) is defined as f′(x) = lim (h→0) [f(x + h) − f(x)]/h, when that limit exists. This is the formula printed in the OCR formulae booklet.", D),
  P("Algebra of polynomials: (x + h)² = x² + 2xh + h², (x + h)³ = x³ + 3x²h + 3xh² + h³, and in general the binomial expansion of (x + h)ⁿ.", R),
  P("Notation: f′(x), dy/dx and the gradient of the tangent at x all name the same quantity.", C)
],
"concrete_case": "Take f(x) = x² at the point x = 3, where f(3) = 9. Chord to x = 3 + h has gradient [(3 + h)² − 9]/h = (6h + h²)/h = 6 + h. Table: h = 1 gives 7; h = 0.1 gives 6.1; h = 0.01 gives 6.01; h = 0.001 gives 6.001; h = −0.01 gives 5.99. The chord gradients close in on 6 from both sides, but no chord ever has gradient exactly 6, because h = 0 would give 0/0. So the gradient of the curve at x = 3 is defined to be the limit, 6. Check with the general result f′(x) = 2x: f′(3) = 6.",
"derivation": [
  "Step 1 (why chords): a tangent touches the curve at one point, so we cannot compute its gradient from two points on it. A chord uses two points, so its gradient is computable. Bring the second point closer to get better approximations.",
  "Step 2 (set up): second point at x + h. Gradient of chord = [f(x + h) − f(x)]/[(x + h) − x] = [f(x + h) − f(x)]/h.",
  "Step 3 (expand): for f(x) = x³, f(x + h) − f(x) = (x³ + 3x²h + 3xh² + h³) − x³ = 3x²h + 3xh² + h³. The x³ cancels; this always happens, because f(x) is subtracted.",
  "Step 4 (divide while h ≠ 0): [3x²h + 3xh² + h³]/h = 3x² + 3xh + h². Dividing by h is legal only because h ≠ 0 at this stage.",
  "Step 5 (take the limit): as h → 0, the terms 3xh and h² each tend to 0, so the quotient tends to 3x². Hence d/dx(x³) = 3x².",
  "Step 6 (why the limit is not 'putting h = 0'): the quotient [f(x + h) − f(x)]/h is undefined at h = 0. We simplified it to an expression (3x² + 3xh + h²) that is equal to it for every h ≠ 0 and that is continuous, so its limit equals its value at h = 0. That is the logical justification; writing 'h = 0' skips it and examiners refuse it.",
  "Step 7 (general n): (x + h)ⁿ = xⁿ + nxⁿ⁻¹h + (terms containing h² or higher). Subtract xⁿ, divide by h: nxⁿ⁻¹ + (terms containing h). Limit: nxⁿ⁻¹. This proves the power rule for positive integers n."
],
"statement": "f′(x) = lim (h→0) [f(x + h) − f(x)]/h. For a polynomial: expand f(x + h), subtract f(x), divide by h, then let h → 0.",
"beyond_as": [
  "⚠ The limit does not always exist. f(x) = |x| at x = 0 has chord gradient +1 for h > 0 and −1 for h < 0, so there is no derivative there although the curve is continuous.",
  "⚠ AS treats 'limit' intuitively. The rigorous ε–δ definition (Cauchy 1821, made precise by Weierstrass in the 1860s) is university material: for every ε > 0 there is δ > 0 with |g(h) − L| < ε whenever 0 < |h| < δ.",
  "⚠ The exam only asks for first-principles proofs of polynomials (and x at a numerical point). Proofs for √x, 1/x, sin x or eˣ need extra algebra or known limits."
],
"history": "Fermat (1630s) found tangents and maxima by a method he called adequality, effectively using a small increment and then discarding it. Newton (fluxions, 1665–66) and Leibniz (published 1684, who introduced dy/dx) built calculus on 'infinitely small' quantities. Bishop Berkeley attacked this in The Analyst (1734): an increment cannot be non-zero when you divide by it and zero when you discard it ('ghosts of departed quantities'). The limit concept, made rigorous by Cauchy and Weierstrass, answers Berkeley: h is never zero; we ask what the quotient approaches.",
"uses": [
  "Proving the derivative of a given polynomial from the definition (template first-principles).",
  "Finding a gradient at a specific point, e.g. f′(2), from first principles (template first-principles).",
  "Justifying the power rule d/dx(xⁿ) = nxⁿ⁻¹ used in every differentiation question (template differentiate-powers)."
],
"working": {
  "what_examiners_expect": [
    "Write the definition with f(x + h) clearly: e.g. f′(x) = lim (h→0) [f(x + h) − f(x)]/h.",
    "Expand f(x + h) fully and correctly, keeping any coefficient on every term (a(x + h)² = ax² + 2axh + ah²).",
    "Show the subtraction f(x + h) − f(x) with brackets, then show the simplified numerator.",
    "Divide by h and show the simplified quotient before any limit is taken.",
    "Write 'lim h→0' (or 'as h → 0') and state that the terms in h tend to 0. Do not write 'h = 0'.",
    "Keep limit notation on every line where it belongs; the specimen paper gave an E1 for good use of limit and function notation."
  ],
  "mark_lines": [
    ml("(x + h)⁴ = x⁴ + 4x³h + 6x²h² + 4xh³ + h⁴", "M1", "Attempted expansion with the right power structure.", 2, "specimen", "7"),
    ml("f′(x) = lim (h→0) [(x + h)⁴ − x⁴]/h", "M1", "Forms the difference quotient with f(x + h) − f(x) over h.", 2, "specimen", "7"),
    ml("= lim (h→0) (4x³ + 6x²h + 4xh² + h³)", "A1", "Correct simplified quotient after dividing by h.", 2, "specimen", "7"),
    ml("As h → 0 every term containing h tends to 0, so f′(x) = 4x³", "A1", "Explicit statement that the h terms vanish in the limit.", 2, "specimen", "7"),
    ml("Correct lim and function notation throughout", "E1", "Communication mark for a well-presented argument.", 2, "specimen", "7"),
    ml("[f(2 + h) − f(2)]/h considered", "B1", "Setting up the quotient at the specific point x = 2.", 2, "nov2021", "4"),
    ml("lim (h→0)(2h + 8) = 8, with the limit written explicitly", "A1", "Final A1 requires a limit, not substitution of h = 0.", 2, "nov2021", "4"),
    ml("f(x + h) − f(x) = 2axh + ah² + bh", "A1", "Correct numerator; the common error was losing the a on h².", 2, "jun2022", "8(a)"),
    ml("lim (h→0) … = 4x³ + 2, with lim written", "M1", "The second M mark needs 'lim h→0' written, not h = 0.", 1, "jun2026", "5(b)")
  ],
  "accepted_alternatives": [
    "Working with general x and substituting x = 2 at the end when asked for f′(2) (nov2021 Q4).",
    "Using δx instead of h, with 'δx → 0' (the definition is the same).",
    "Writing 'as h → 0, quotient → 4x³' instead of the lim symbol on each line, provided the limit is clearly stated."
  ],
  "refused": [
    "'Let h = 0' or 'substitute h = 0' in place of a limit: the final A1 is lost (nov2021 Q4, jun2022 8(a), jun2026 5(b)).",
    "Differentiating by the power rule when the question says 'from first principles': no credit for the method.",
    "−(ax² + bx) written as −ax² + bx: sign error loses the numerator A1 (jun2022 8(a) examiners' report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Given f(x) = x³ − 5x, find f′(x) from first principles.",
  "lines": [
    wl("f′(x) = lim (h→0) [f(x + h) − f(x)]/h", "", "State the definition you are using; it frames every later line."),
    wl("f(x + h) = (x + h)³ − 5(x + h) = x³ + 3x²h + 3xh² + h³ − 5x − 5h", "M1", "Expansion of f(x + h) with the correct structure."),
    wl("f(x + h) − f(x) = 3x²h + 3xh² + h³ − 5h", "A1", "The x³ and −5x cancel; show the numerator."),
    wl("[f(x + h) − f(x)]/h = 3x² + 3xh + h² − 5   (h ≠ 0)", "A1", "Divide every term by h; legal because h ≠ 0."),
    wl("f′(x) = lim (h→0) (3x² + 3xh + h² − 5) = 3x² − 5, since 3xh → 0 and h² → 0", "M1", "Limit written with lim notation and reason."),
    wl("f′(x) = 3x² − 5", "A1", "Correct final answer, consistent with the power rule.")
  ],
  "answer": "f′(x) = 3x² − 5"
},
"traps": [
  "Writing 'h = 0' instead of taking a limit. The quotient is undefined at h = 0; the scheme requires lim h→0.",
  "Dropping the coefficient: a(x + h)² expanded as ax² + 2axh + h² (the ah² slip in jun2022 8(a)).",
  "Sign slip in the subtraction: −(ax² + bx) must become −ax² − bx.",
  "Dividing only some terms by h ('spurious division' noted in jun2022 8(a)).",
  "Reaching the right answer after wrong working: examiners check every line, so a correct final result after faulty algebra does not earn the A marks."
],
"reasoning_checks": [
  rc("For f(x) = x², the chord gradient between x = 3 and x = 3 + h is 6 + h. Explain why the gradient at x = 3 is 6 even though no value of h makes the chord gradient equal 6.", "The gradient at a point is defined as the limit of chord gradients as h → 0. 6 + h can be made as close to 6 as we like by taking h small, so the limit is 6. The definition never needs h = 0, which would give the undefined 0/0."),
  rc("Using first principles, show that the derivative of a constant function f(x) = 7 is 0.", "[f(x + h) − f(x)]/h = (7 − 7)/h = 0 for every h ≠ 0, so the limit is 0."),
  rc("Show from first principles that d/dx(1/x) = −1/x². (Hint: combine the fractions in the numerator.)", "1/(x + h) − 1/x = [x − (x + h)]/[x(x + h)] = −h/[x(x + h)]. Divide by h: −1/[x(x + h)]. As h → 0 this tends to −1/x². This agrees with the power rule with n = −1.")
],
"questions": 4
})

# ---------------------------------------------------------------- T-first-principles
ITEMS.append({
"id": "T-first-principles",
"name": "First-principles proofs",
"premises": [
  P("Derivative at a point: f′(a) = lim (h→0) [f(a + h) − f(a)]/h, the limiting gradient of chords from (a, f(a)).", D),
  P("Derivative as a function: replace a by a general x to get f′(x) = lim (h→0) [f(x + h) − f(x)]/h.", D),
  P("Binomial expansions: (x + h)² = x² + 2xh + h²; (x + h)³ = x³ + 3x²h + 3xh² + h³; (x + h)⁴ = x⁴ + 4x³h + 6x²h² + 4xh³ + h⁴ (coefficients from Pascal's triangle).", R),
  P("A limit of a sum is the sum of the limits; c·h → 0 and hᵏ → 0 (k ≥ 1) as h → 0.", R),
  P("A 'proof from first principles' must start from the definition; quoting the power rule proves nothing because the power rule is itself proved this way.", C)
],
"concrete_case": "Find f′(2) for f(x) = x² + 3x directly. f(2) = 10. f(2 + h) = 4 + 4h + h² + 6 + 3h = 10 + 7h + h². Numerator: 7h + h². Quotient: 7 + h. Values: h = 0.1 → 7.1, h = 0.001 → 7.001. Limit: 7. Power rule check: f′(x) = 2x + 3, f′(2) = 7.",
"derivation": [
  "Step 1: decide whether the question wants f′(x) (general x) or f′(a) (one point). Both use the same quotient.",
  "Step 2: compute f(x + h) by replacing every x by (x + h), keeping brackets, then expand.",
  "Step 3: subtract f(x). Every term without h cancels. If a term without h survives, there is an algebra error: this is a built-in check.",
  "Step 4: every remaining term has a factor h, so divide by h (h ≠ 0).",
  "Step 5: take the limit h → 0. Terms with a factor h vanish; the h-free terms remain and form f′(x).",
  "Step 6: state the result in the requested form (f′(x) = …, or the numerical value of f′(a))."
],
"statement": "Proof structure: definition → f(x + h) expanded → f(x + h) − f(x) → divide by h → lim h→0 → result.",
"beyond_as": [
  "⚠ The method relies on every surviving numerator term containing h. For non-polynomials (√x, 1/x) you need extra algebra (rationalising, combining fractions). For sin x and eˣ you need special limits such as lim (sin h)/h = 1 (radians) and lim (eʰ − 1)/h = 1, which are A-level Year 2 material.",
  "⚠ Exam proofs only test 'nice' functions. A real analysis course also proves that the limit exists and is unique."
],
"history": "The difference quotient with a vanishing increment appears in Fermat's work (1630s) and Newton's fluxions. The insistence that a proof must go through the limit (not through discarding 'infinitesimals') came from Cauchy's Cours d'analyse (1821).",
"uses": [
  "Prove f′(x) for a quadratic, cubic or quartic (template first-principles).",
  "Find f′(a) at a given point from first principles (template first-principles).",
  "Differentiate ax² + bx with letters as coefficients, then use the result later in the same question (jun2022 Q8, template first-principles then integral-condition-find-unknown)."
],
"working": {
  "what_examiners_expect": [
    "A line with the full quotient: [f(x + h) − f(x)]/h written with the actual function.",
    "Expanded and simplified numerator shown.",
    "Simplified quotient after division by h shown on its own line.",
    "Limit notation 'lim h→0' and a statement that terms in h vanish.",
    "For a point: either work at the point throughout (f(2 + h)) or at general x and substitute at the end."
  ],
  "mark_lines": [
    ml("Considers f(x + h) and expands: a(x + h)² + b(x + h) = ax² + 2axh + ah² + bx + bh", "M1", "Method: correct substitution and expansion.", 2, "jun2022", "8(a)"),
    ml("[f(x + h) − f(x)]/h = 2ax + ah + b", "A1", "Correct quotient after division.", 2, "jun2022", "8(a)"),
    ml("lim (h→0)(2ax + ah + b) = 2ax + b", "A1", "Final A1 cao; the limit must be explicit.", 2, "jun2022", "8(a)"),
    ml("f(2 + h) = 2(2 + h)² − 3 expanded", "M1", "Expanding at the point.", 2, "nov2021", "4"),
    ml("f(2 + h) − f(2) = 2h² + 8h", "A1", "Correct numerator.", 2, "nov2021", "4"),
    ml("Quotient simplifies to 2h + 8", "A1", "Division by h shown.", 2, "nov2021", "4"),
    ml("[f(x + h) − f(x)]/h set up for y = x⁴ + 2x", "M1", "M1* for the set-up; the later M is dependent on it.", 1, "jun2026", "5(b)")
  ],
  "accepted_alternatives": [
    "General-x route then substitute x = 2 (allowed in nov2021 Q4).",
    "Using δx, or writing the limit at the end with a clear 'as h → 0' statement."
  ],
  "refused": [
    "'h = 0' instead of a limit (explicit note in nov2021 Q4, jun2022 8(a), jun2026 5(b)).",
    "Use of the power rule instead of the definition.",
    "Correct final answer after incorrect intermediate algebra (examiners' report jun2022: correct result 'often appearing after faulty working')."
  ],
  "dr": None
},
"worked_example": {
  "question": "Given f(x) = 3x² + x, use differentiation from first principles to find f′(3).",
  "lines": [
    wl("f′(3) = lim (h→0) [f(3 + h) − f(3)]/h", "B1", "Correct quotient at the point."),
    wl("f(3 + h) = 3(9 + 6h + h²) + 3 + h = 30 + 19h + 3h²", "M1", "Expands f(3 + h)."),
    wl("f(3) = 27 + 3 = 30, so f(3 + h) − f(3) = 19h + 3h²", "A1", "Correct numerator; the constant 30 cancels."),
    wl("[f(3 + h) − f(3)]/h = 19 + 3h", "A1", "Quotient after dividing by h ≠ 0."),
    wl("As h → 0, 3h → 0, so f′(3) = lim (h→0)(19 + 3h) = 19", "A1", "Explicit limit; consistent with f′(x) = 6x + 1 at x = 3.")
  ],
  "answer": "f′(3) = 19"
},
"traps": [
  "Substituting h = 0 instead of writing a limit.",
  "Forgetting to multiply the expansion by the coefficient (3(3 + h)² is not 9 + 6h + h²).",
  "Leaving h in the final answer, e.g. 19 + 3h.",
  "Quoting the power rule when 'first principles' is demanded."
],
"reasoning_checks": [
  rc("After subtracting f(x) you get 2xh + h² + 5. What does the surviving 5 tell you?", "A term with no h should have cancelled, so there is an error in f(x + h) or f(x). Every surviving term must contain h, otherwise the quotient would contain 5/h, which has no limit."),
  rc("Prove from first principles that the derivative of f(x) = mx + c is m, and explain why this is what you expect geometrically.", "[m(x + h) + c − mx − c]/h = mh/h = m for every h ≠ 0, so the limit is m. A straight line's chords all coincide with the line, so every chord gradient is m."),
  rc("Using (x + h)⁵ = x⁵ + 5x⁴h + 10x³h² + 10x²h³ + 5xh⁴ + h⁵, find d/dx(x⁵) from first principles.", "Numerator 5x⁴h + 10x³h² + 10x²h³ + 5xh⁴ + h⁵; quotient 5x⁴ + 10x³h + 10x²h² + 5xh³ + h⁴; limit 5x⁴.")
],
"questions": 4
})

# ---------------------------------------------------------------- R-power-rule-diff
ITEMS.append({
"id": "R-power-rule-diff",
"name": "Differentiating xⁿ",
"premises": [
  P("Derivative definition: f′(x) = lim (h→0) [f(x + h) − f(x)]/h.", D),
  P("Index laws: x⁻ⁿ = 1/xⁿ, x^(1/n) = ⁿ√x, x^(p/q) = (q√x)ᵖ, xᵃxᵇ = xᵃ⁺ᵇ.", D),
  P("For positive integers n, (x + h)ⁿ = xⁿ + nxⁿ⁻¹h + (terms in h² and higher) (binomial theorem).", R),
  P("Linearity: the derivative of k·f(x) is k·f′(x), and the derivative of f(x) + g(x) is f′(x) + g′(x). Both follow because limits respect constant multiples and sums.", R),
  P("Notation: if y = f(x), then dy/dx = f′(x); the second derivative d²y/dx² = f″(x) is the derivative of the derivative.", C)
],
"concrete_case": "y = x³. At x = 2 the chord gradients [(2 + h)³ − 8]/h = 12 + 6h + h² give 12.61 for h = 0.1 and 12.0601 for h = 0.01. Limit 12. Power rule: dy/dx = 3x² = 12 at x = 2. Now y = 5x³: every y-value is 5 times bigger, so every rise is 5 times bigger and every gradient is 5 times bigger: 60 at x = 2, matching 15x².",
"derivation": [
  "Step 1 (positive integer n): from the binomial expansion, [(x + h)ⁿ − xⁿ]/h = nxⁿ⁻¹ + (terms each containing h). Limit: nxⁿ⁻¹.",
  "Step 2 (n = −1): [1/(x + h) − 1/x]/h = −1/[x(x + h)] → −1/x² = (−1)x⁻². The same pattern nxⁿ⁻¹ holds.",
  "Step 3 (n = ½): [√(x + h) − √x]/h. Multiply top and bottom by √(x + h) + √x: numerator becomes (x + h) − x = h, so the quotient is 1/[√(x + h) + √x] → 1/(2√x) = ½x^(−½). Again nxⁿ⁻¹.",
  "Step 4 (constants): the derivative of a constant is 0 because its graph is horizontal (every chord gradient is 0). So d/dx(kx) = k and d/dx(k) = 0.",
  "Step 5 (sums and multiples): differentiate term by term, keeping coefficients: d/dx(kxⁿ) = knxⁿ⁻¹.",
  "Step 6 (preparation): a term must be in the form kxⁿ before using the rule. So rewrite 5/x³ as 5x⁻³, 4√x as 4x^(½), (x² + 1)/x as x + x⁻¹. Products and quotients must be expanded or split first (AS has no product or quotient rule).",
  "Step 7 (second derivative): apply the rule again to f′(x) to get f″(x)."
],
"statement": "d/dx(kxⁿ) = knxⁿ⁻¹ for any rational n (and k constant); differentiate sums term by term; constants differentiate to 0.",
"beyond_as": [
  "⚠ The rule holds for every real n (e.g. x^π), but proving it for irrational n needs xⁿ = e^(n ln x) and the chain rule (A-level Year 2).",
  "⚠ At AS you cannot differentiate a product like (x² + 1)√x directly; you must expand to x^(5/2) + x^(½). The product and chain rules come in Year 2.",
  "⚠ The derivative of x^(½) is not defined at x = 0 (the gradient becomes infinite): the rule gives a formula, but only where the function is differentiable."
],
"history": "Newton found the general binomial series (1665) and used it to differentiate fractional powers; Leibniz's 1684 paper 'Nova Methodus' stated rules for differentiating powers and sums in dx notation, which is the notation used today.",
"uses": [
  "Differentiate a polynomial or sum of powers, including negative and fractional indices (template differentiate-powers).",
  "Gradient at a point, then tangent or normal (template tangent-normal-curve).",
  "Stationary points and their nature (template stationary-points-nature).",
  "Rates of change and velocity/acceleration in kinematics (template kinematics-calculus).",
  "Find an unknown coefficient from a given gradient, e.g. f′(2) = 16 (template differentiate-powers)."
],
"working": {
  "what_examiners_expect": [
    "Rewrite roots and fractions as powers before differentiating, and show that line when the term is awkward (√x → x^(½), 5/x³ → 5x⁻³).",
    "Each term differentiated: power reduced by 1, coefficient multiplied by the old power.",
    "Use dy/dx or f′(x) notation (jun2022 5(a)(i) required it).",
    "When a value is asked, substitute after differentiating and show the substitution.",
    "Simplified answers are not required unless stated; incorrect simplification after a correct answer is ignored (isw)."
  ],
  "mark_lines": [
    ml("f′(x) = 18x² − 5", "B1", "One B1 for each correct term of 6x³ − 5x.", 1, "specimen", "1(a)"),
    ml("d/dx(−5x⁻³) = +15x⁻⁴", "M1", "M1 for a kx⁻⁴ term (power reduced correctly); A1 for +15.", 1, "jun2019", "1(a)"),
    ml("+15x⁻⁴ or 15/x⁴", "A1", "Correct sign: (−5)(−3) = +15; the negative index was the main error.", 1, "jun2019", "1(a)"),
    ml("d/dx(5/x²) = −10x⁻³", "M1", "Method for the reciprocal term: form ±k/x³.", 1, "nov2020", "1(a)"),
    ml("dy/dx = 2/√x − 3 (from 4x^(½) − 3x + 1)", "A1", "Fractional power handled: 4 × ½x^(−½) = 2x^(−½).", 2, "nov2020", "3"),
    ml("f′(x) = 6x² − 2kx + 4, then 24 − 4k + 4 = 16 so k = 3", "A1", "Correct derivative then substitution into f′(2), not f(2).", 2, "jun2025", "4(a)")
  ],
  "accepted_alternatives": [
    "Unsimplified answers such as 3 + 15x⁻⁴ or −5 × −3x⁻⁴ (jun2019 1(a)).",
    "−10/x³ or −10x⁻³ (nov2020 1(a) 'oe forms').",
    "Verifying a given k by substitution, with working (jun2025 4(a))."
  ],
  "refused": [
    "A derivative with '+ c' attached: A0 (nov2020 Q3 scheme).",
    "Using f(2) = 16 when the condition is about the gradient f′(2) = 16 (jun2025 4(a) examiners' report).",
    "Differentiating 5/x³ as −15x⁻² or −15x⁻⁴ (jun2019 report: negative index errors)."
  ],
  "dr": None
},
"worked_example": {
  "question": "f(x) = 4x³ − 6/x² + 5√x for x > 0. Find f′(x) and the value of f′(1).",
  "lines": [
    wl("f(x) = 4x³ − 6x⁻² + 5x^(½)", "B1", "Rewrite every term as kxⁿ; often 'soi' (seen or implied)."),
    wl("f′(x) = 12x² + 12x⁻³ + (5/2)x^(−½)", "M1", "Powers reduced by one on the awkward terms."),
    wl("(−6)(−2) = +12 and 5 × ½ = 5/2 checked", "A1", "All three terms correct, signs included."),
    wl("f′(1) = 12 + 12 + 2.5 = 26.5", "A1", "Substitute x = 1 into the derivative, not into f.")
  ],
  "answer": "f′(x) = 12x² + 12/x³ + 5/(2√x); f′(1) = 26.5"
},
"traps": [
  "Sign of negative powers: d/dx(x⁻²) = −2x⁻³, so d/dx(−6x⁻²) = +12x⁻³.",
  "Reducing −2 to −1 instead of −3 (the power always goes down by 1: −2 − 1 = −3).",
  "Differentiating a quotient term by term: (x² + 1)/x is x + x⁻¹, not 2x/1.",
  "Adding + c to a derivative (that belongs to integration).",
  "Substituting into f instead of f′ when a gradient is required."
],
"reasoning_checks": [
  rc("A student says d/dx(√x) = ½√x. Test this at x = 4 using the chord from x = 4 to x = 4.01 and decide who is right.", "Chord gradient = (√4.01 − 2)/0.01 ≈ 0.24984. ½√4 = 1, but ½x^(−½) = 1/(2√4) = 0.25. The correct derivative is ½x^(−½)."),
  rc("Why must the derivative of a constant be 0, using the definition rather than the rule?", "f(x + h) − f(x) = c − c = 0 for all h, so every quotient is 0 and the limit is 0. Geometrically the graph is horizontal."),
  rc("y = (2x + 1)²/x. Explain why you cannot differentiate numerator and denominator separately, then find dy/dx.", "Derivative of a quotient is not the quotient of derivatives (try y = x²/x = x: separate differentiation gives 2x/1 = 2x, but dy/dx = 1). Expand: y = (4x² + 4x + 1)/x = 4x + 4 + x⁻¹, so dy/dx = 4 − x⁻².")
],
"questions": 36
})

# ---------------------------------------------------------------- T-differentiate
ITEMS.append({
"id": "T-differentiate",
"name": "Differentiating",
"premises": [
  P("The derivative dy/dx is the rate of change of y with respect to x: how many units y changes per unit change in x, at that instant (the limit of chord gradients).", D),
  P("Power rule d/dx(kxⁿ) = knxⁿ⁻¹ and term-by-term differentiation (see R-power-rule-diff).", R),
  P("d/dx(e^(kx)) = ke^(kx) (an established A-level result used alongside the power rule in some questions).", R),
  P("Second derivative d²y/dx² = d/dx(dy/dx): the rate of change of the gradient.", D),
  P("In context, a derivative has units: (units of y)/(units of x). E.g. metres per second for ds/dt.", C)
],
"concrete_case": "A population is modelled by n = 12500 + 5000/t (t in years, t > 0). Average rate between t = 5 and t = 6: n(6) − n(5) = 833.33… − 1000 = −166.67 people per year. Between t = 5 and t = 5.01: 5000/5.01 − 1000 = 998.004 − 1000 = −1.996 people over 0.01 years, i.e. −199.6 people per year. Shrinking the interval, the average rates approach the instantaneous rate dn/dt = −5000t⁻², which at t = 5 is −5000/25 = −200 people per year: the population is decreasing at 200 people per year at that instant.",
"derivation": [
  "Step 1: rewrite the function as a sum of kxⁿ terms (expand brackets, split fractions over a single power of x, convert roots to fractional powers).",
  "Step 2: apply d/dx(kxⁿ) = knxⁿ⁻¹ to each term; constants vanish.",
  "Step 3: if a gradient or rate is required at a point, substitute the x-value into dy/dx.",
  "Step 4: if the second derivative is required, differentiate dy/dx again.",
  "Step 5: interpret: the sign of dy/dx says whether y is increasing (+) or decreasing (−); in context a negative rate is a rate of decrease (e.g. 'decreasing at 200 people per year')."
],
"statement": "To differentiate: rewrite in powers → differentiate term by term → substitute if a value is asked → differentiate again for d²y/dx².",
"beyond_as": [
  "⚠ Only sums of powers (and e^(kx), ln x in the exponentials topic) are differentiable at AS. Products, quotients and compositions such as (3x + 1)⁵ need the Year 2 product, quotient and chain rules.",
  "⚠ A derivative gives an instantaneous rate. A model's derivative may be meaningless outside the model's domain (e.g. 5000/t at t = 0)."
],
"history": "Leibniz's notation dy/dx (1684) records the derivative as a ratio of small changes; Lagrange introduced f′(x) (1797). Both are used in OCR papers and either is accepted unless a question specifies.",
"uses": [
  "Differentiate polynomials and power sums, then find f″ (template differentiate-powers).",
  "Rate of change in context, e.g. dn/dt at t = 5 (template differentiate-powers).",
  "Tangent and normal gradients (template tangent-normal-curve).",
  "Velocity and acceleration from displacement (template kinematics-calculus).",
  "Gradient function graphs: what f′ and f″ look like (template gradient-function-graph).",
  "Exponential rate equations: dT/dt = −ake^(−kt) (template exponential-model-context)."
],
"working": {
  "what_examiners_expect": [
    "The derivative written with its notation: dy/dx = …, f′(x) = … or dn/dt = ….",
    "Rewriting of reciprocal and root terms shown or clearly implied.",
    "Substitution shown when a numerical gradient or rate is required.",
    "For 'rate of decrease', a positive magnitude with the word 'decrease' or a negative rate of change, consistent with the question.",
    "Second derivative by differentiating the first derivative (not the original function again)."
  ],
  "mark_lines": [
    ml("f″(x) = 36x, f″(2) = 72", "M1", "M1 for differentiating their f′(x); A1FT for 72.", 1, "specimen", "1(b)"),
    ml("Constant term of f′ differentiates to 0; f″(x) = −60x⁻⁵", "B1", "Two B1f marks: one for the constant vanishing, one for −60x⁻⁵.", 1, "jun2019", "1(b)"),
    ml("dn/dt = −5000t⁻²", "A1", "Correct derivative after an attempt to differentiate.", 1, "nov2021", "2"),
    ml("Substitute t = 5: −5000/25 = −200", "M1", "Substitution into a derivative containing t⁻².", 1, "nov2021", "2"),
    ml("dT/dt = −ake^(−kt), then t = 0 and equate to ±15", "B1", "Derivative of the exponential term; then M1 for using the rate.", 2, "jun2018", "6(iii)"),
    ml("dy/dx = 1/(2x²) written with dy/dx notation", "A1", "Gradient function; notation required (jun2022 note).", 2, "jun2022", "5(a)(i)"),
    ml("a = dv/dt = 0.1t − 0.4; at t = 6, a = 0.2", "M1", "Differentiate v to get a, then A1 for 0.2.", 2, "jun2025", "9(a)")
  ],
  "accepted_alternatives": [
    "Unsimplified derivatives, isw incorrect later simplification (jun2019 1(a), nov2021 Q2).",
    "Calculator evaluation of dv/dt at a point where allowed (nov2020 10(a): BC allowed).",
    "Any letter for an unknown constant (jun2022 5(a)(i))."
  ],
  "refused": [
    "Substituting a rate as if it were a value of the function (jun2018 6(iii): putting 85 = 25 + ae^(−k) instead of using dT/dt).",
    "Giving the gradient of the graph of f″ as the value of f″ (jun2023 3(b): many wrote 2 instead of 0).",
    "Giving a tangent equation when the gradient function is asked (jun2022 5(a)(i) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "y = (2x − 1)(x + 3)/x, x ≠ 0. Find dy/dx and d²y/dx², and the values of both at x = 1.",
  "lines": [
    wl("y = (2x² + 5x − 3)/x = 2x + 5 − 3x⁻¹", "B1", "Expand and split into powers before differentiating."),
    wl("dy/dx = 2 + 3x⁻²", "M1", "Power rule on each term; −3x⁻¹ → +3x⁻²."),
    wl("d²y/dx² = −6x⁻³", "A1", "Differentiate dy/dx, not y."),
    wl("At x = 1: dy/dx = 2 + 3 = 5", "A1", "Substitute into the derivative."),
    wl("At x = 1: d²y/dx² = −6", "A1", "Substitute into the second derivative.")
  ],
  "answer": "dy/dx = 2 + 3/x², d²y/dx² = −6/x³; at x = 1 these are 5 and −6."
},
"traps": [
  "Differentiating numerator and denominator separately.",
  "Confusing 'the gradient of the graph of f″' with 'the value of f″' (jun2023 3(b)).",
  "Using the function value where the rate is given (jun2018 6(iii)).",
  "Forgetting units or the meaning of the sign in context."
],
"reasoning_checks": [
  rc("If f(x) is a quadratic with positive x² coefficient, describe the graphs of f′ and f″ and justify each feature.", "f(x) = ax² + bx + c with a > 0 gives f′(x) = 2ax + b: a straight line with positive gradient 2a, crossing the x-axis at x = −b/(2a), directly below the minimum. f″(x) = 2a: a horizontal line, so its own gradient is 0."),
  rc("A tank's volume is V = 200 − 3t² litres (t minutes). Is the volume increasing or decreasing at t = 4, and at what rate?", "dV/dt = −6t = −24 at t = 4: decreasing at 24 litres per minute."),
  rc("Why does differentiating twice remove a linear term entirely?", "kx → k (a constant) → 0. The second derivative measures change of gradient, and a linear term has constant gradient.")
],
"questions": 20
})

# ---------------------------------------------------------------- R-tangent-normal
ITEMS.append({
"id": "R-tangent-normal",
"name": "Tangent and normal",
"premises": [
  P("The tangent to a curve at point P is the straight line through P whose gradient equals the curve's gradient dy/dx at P (the limit of chords through P).", D),
  P("The normal at P is the straight line through P perpendicular to the tangent.", D),
  P("Two non-vertical lines with gradients m₁ and m₂ are perpendicular exactly when m₁m₂ = −1 (proved by rotating a gradient triangle through 90°: rise a, run b becomes rise b, run −a).", R),
  P("Equation of a line through (x₁, y₁) with gradient m: y − y₁ = m(x − x₁).", R),
  P("'ax + by + c = 0 with integers' means a, b, c are integers (any common multiple is usually accepted); this is a convention for the form of the answer.", C)
],
"concrete_case": "Curve y = x² − 4√x + 1 at x = 4. Point: y = 16 − 8 + 1 = 9, so P = (4, 9). dy/dx = 2x − 2x^(−½) = 8 − 1 = 7. Tangent: y − 9 = 7(x − 4), i.e. y = 7x − 19. Check: x = 4 gives 9. Normal gradient: −1/7. Normal: y − 9 = −(1/7)(x − 4) → 7y − 63 = −x + 4 → x + 7y − 67 = 0. Check: 4 + 63 − 67 = 0.",
"derivation": [
  "Step 1 (why m₁m₂ = −1): a line with gradient m = a/b goes a up per b across. Rotating the triangle through 90° gives b up per −a across: gradient −b/a = −1/m. Product: m × (−1/m) = −1.",
  "Step 2: find the point: if only x is given, compute y from the curve equation.",
  "Step 3: find the tangent gradient: differentiate and substitute the x-coordinate.",
  "Step 4: normal gradient = −1/(tangent gradient), provided the tangent gradient is not 0.",
  "Step 5: use y − y₁ = m(x − x₁) with the point and the chosen gradient.",
  "Step 6 (special cases): if dy/dx = 0 the tangent is horizontal (y = y₁) and the normal is vertical (x = x₁). jun2019 2(c): normal at a minimum is x = 2.",
  "Step 7: rearrange into the requested form, e.g. integers in ax + by + c = 0."
],
"statement": "Tangent at (x₁, y₁): y − y₁ = m(x − x₁) with m = dy/dx at x₁. Normal: gradient −1/m; if m = 0 the normal is x = x₁.",
"beyond_as": [
  "⚠ 'The tangent touches the curve at one point only' is false in general: the tangent to y = x³ at (1, 1) is y = 3x − 2, which meets the curve again at x = −2. A tangent is defined by gradient, not by number of intersections. For circles and parabolas the one-point description happens to work.",
  "⚠ At a cusp or corner (e.g. y = |x| at 0) there is no tangent."
],
"history": "Finding tangents was one of the two founding problems of calculus (with areas). Descartes (1637) found normals to curves using circles touching the curve; Fermat's method of adequality (1630s) gave tangents directly.",
"uses": [
  "Equation of the tangent or normal at a given x (template tangent-normal-curve).",
  "Using a given tangent/normal direction to find an unknown constant, e.g. normal parallel to 2x + 3y = 0 (template tangent-normal-curve).",
  "Where the tangent meets an axis (jun2022 8(b), template integral-condition-find-unknown).",
  "Normal at a stationary point is vertical (template tangent-normal-curve)."
],
"working": {
  "what_examiners_expect": [
    "dy/dx found and evaluated at the point (show the substitution).",
    "The y-coordinate found from the curve if not given.",
    "Normal gradient stated as the negative reciprocal.",
    "Line equation y − y₁ = m(x − x₁) with numbers substituted.",
    "Final answer in exactly the requested form; integer coefficients if stated; '= 0' if the form has '= 0'."
  ],
  "mark_lines": [
    ml("dy/dx = 8x − 10", "B1", "Correct derivative of 4x² − 10x + 7.", 2, "jun2023", "7(a)"),
    ml("At x = ½: dy/dx = −6, so normal gradient = 1/6", "M1", "Substitution and perpendicular gradient (M1*).", 2, "jun2023", "7(a)"),
    ml("y − 3 = (1/6)(x − ½)", "M1", "Line through the point with the normal gradient (M1dep*).", 2, "jun2023", "7(a)"),
    ml("2x − 12y + 35 = 0", "A1", "Integer coefficients and '= 0' required.", 2, "jun2023", "7(a)"),
    ml("Gradient −2 at x = 4, normal gradient ½", "B1", "B1 FT for the negative reciprocal of their gradient.", 2, "nov2020", "3"),
    ml("y = −3 when x = 4", "B1", "The point found from the curve.", 2, "nov2020", "3"),
    ml("Normal at the minimum point: x = 2", "B1", "Vertical line; tangent there is horizontal.", 2, "jun2019", "2(c)"),
    ml("y′ = −1 − 3x^(−3/2), gradient −4 at x = 1, normal gradient ¼", "M1", "Evaluate and take the negative reciprocal.", 2, "nov2021", "8(a)")
  ],
  "accepted_alternatives": [
    "y = mx + c method, substituting the point to find c (jun2023 7(a)).",
    "Any integer multiple of the correct equation, e.g. 2(x − 2y − 10) = 0 (nov2020 Q3).",
    "Working with tangent gradients and showing the relation to the given normal direction (specimen Q8)."
  ],
  "refused": [
    "x − 6y + 17.5 = 0 when integers are required (jun2023 7(a) report).",
    "Using the gradient of the tangent for the normal: the M1dep needs an attempted normal gradient (jun2023 7(a)).",
    "Giving the tangent y = −17 when the normal is asked (jun2019 2(c)).",
    "Answer not in the form '… = 0' when that form is asked (nov2020 Q3 reject)."
  ],
  "dr": "nov2020 Q3 was a detailed-reasoning question: the differentiation, the point, the gradient and the line equation all had to be shown; a calculator-derived gradient alone would not score."
},
"worked_example": {
  "question": "The curve C has equation y = x² − 4√x + 1, x > 0. Find the equation of the normal to C at the point where x = 4, giving your answer in the form ax + by + c = 0 where a, b and c are integers.",
  "lines": [
    wl("y = x² − 4x^(½) + 1, so dy/dx = 2x − 2x^(−½)", "M1", "Differentiate with the root written as a power."),
    wl("dy/dx = 2x − 2/√x", "A1", "Correct derivative."),
    wl("At x = 4: dy/dx = 8 − 2/2 = 7", "A1", "Tangent gradient at the point."),
    wl("Normal gradient = −1/7", "B1", "Negative reciprocal of 7."),
    wl("At x = 4: y = 16 − 8 + 1 = 9", "B1", "The point (4, 9) on the curve."),
    wl("y − 9 = −(1/7)(x − 4)", "M1", "Line through (4, 9) with the normal gradient."),
    wl("7y − 63 = −x + 4, so x + 7y − 67 = 0", "A1", "Integer form with '= 0'.")
  ],
  "answer": "x + 7y − 67 = 0"
},
"traps": [
  "Using −m instead of −1/m, or 1/m instead of −1/m.",
  "Forgetting to find y when only x is given.",
  "Leaving fractions when integers are required.",
  "Normal at a stationary point: the gradient 0 has no reciprocal; the normal is the vertical line x = x₁.",
  "Using the chord from the origin as the gradient (jun2019 7(b) report)."
],
"reasoning_checks": [
  rc("A tangent has gradient 0 at (2, −17). Why is the normal x = 2 and not y = −17 or 'gradient ∞'?", "The normal is perpendicular to the horizontal tangent y = −17, so it is vertical through (2, −17). A vertical line has equation x = constant, here x = 2. Its gradient is undefined, so −1/m cannot be used."),
  rc("Show that the tangent to y = x³ at (1, 1) meets the curve again, and find where. What does this say about the 'touches once' description?", "Tangent: y = 3x − 2. x³ = 3x − 2 ⇒ x³ − 3x + 2 = 0 ⇒ (x − 1)²(x + 2) = 0, so it meets again at (−2, −8). A tangent is defined by matching gradient at the point, not by meeting the curve once."),
  rc("Prove that lines with gradients 2 and −½ are perpendicular using the rotation argument.", "Gradient 2: 2 up per 1 across. Rotate by 90° anticlockwise: 1 across becomes 1 up, 2 up becomes 2 left: gradient 1/(−2) = −½. Product −1.")
],
"questions": 8
})
