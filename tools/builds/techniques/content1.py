
# Lessons 1-4. evidence and practice are computed in build.py
def ev(p, s, q): return {"paper": p, "slug": s, "q": q}
L = []

L.append({
"id": "hidden-quadratic",
"title": "Quadratics in disguise",
"organising_idea": "Any equation of the form a(□)² + b(□) + c = 0 is a quadratic in the block □, whatever the block is: eˣ, √x, x³, sin x, (x + 2)², even a time t inside a suvat equation. Give the block a new letter, solve the quadratic for that letter, then undo the block — and throw away, with a written reason, every value the block can never take.",
"spot": [
 "Two powers where one is exactly the square of the other: e^(2x) and eˣ; x⁶ and x³; x³ and x^(3/2); x and √x; 4ˣ and 2ˣ; a^(4/3) and a^(2/3).",
 "A trig equation that contains a squared trig function and a plain one (cos²x and sin x; tan²x and cos x): after an identity it is a quadratic in one trig function.",
 "A log equation with 2 log x (or log x²) on one side: after the log laws you are left with x² = something linear.",
 "Mechanics: s = ut + ½at² with s, u and a known and t unknown; or two bodies with 'equally far' / 'meet' / 'overtake'.",
 "Vectors or coordinates: a length or magnitude equal to a number, with the unknown inside both components, e.g. (−2 + 3k)² + (4 − k)² = 20.",
 "A definite integral with an unknown limit a: after substituting the limits you see a and √a, or a^(4/3) and a^(2/3), together.",
 "'Hence solve' straight after a part that produced a quadratic or a cubic: the new equation is the same polynomial in a new block."
],
"why_it_works": [
 "Premise 1 (established result): the quadratic au² + bu + c = 0 with a ≠ 0 has the real solutions u = (−b ± √(b² − 4ac)) / 2a when b² − 4ac ≥ 0, and none when b² − 4ac < 0. The letter u is only a name; the result is about any number u that satisfies the equation.",
 "Premise 2 (definition): a substitution gives one name to an expression that appears more than once. If u = eˣ then u² = (eˣ)² = e^(2x), by the index law (aᵐ)ⁿ = aᵐⁿ. The same law gives (x³)² = x⁶, (√x)² = x, (2ˣ)² = 4ˣ.",
 "Step: so 3e^(2x) + 2eˣ − 1 = 0 and 3u² + 2u − 1 = 0 are the same statement written with fewer symbols. If x solves the first, then u = eˣ solves the second.",
 "Step: the reverse direction needs a hidden premise. A value of u only gives a value of x if the block can actually equal u. eˣ > 0 for every real x, so u = −1 gives no x. √x ≥ 0 (by the convention that √ means the non-negative root), so a negative u gives no x. −1 ≤ sin x ≤ 1, so sin x = −3 gives no x. A square is never negative, so (x + 2)² = −2 gives no x. This is why a rejection, with its reason, is part of the solution rather than tidying up.",
 "Step: for each surviving u, undo the block: ln for eˣ, squaring for √x, the cube root for x³, the inverse sine plus the symmetry of the sine graph for sin x. Odd roots of negative numbers exist: x³ = −8 gives x = −2.",
 "General result: whenever an equation is a polynomial in one block, solve the polynomial for the block first. A cubic in a block works the same way with the factor theorem (P1 jun2019 3(b): a cubic in sin t).",
 "Provenance: al-Khwārizmī's book al-jabr (Baghdad, about 820 CE) solved quadratics by completing a square geometrically and called the unknown the 'root'. Treating a whole expression as the unknown is the same idea one level up; Viète (1590s) made it routine by writing unknowns as letters.",
 "⚠ Beyond AS: in the complex numbers (Further Maths) eˣ = −1 does have solutions (x = iπ, Euler 1748). 'eˣ > 0' is true for real x, which is what H230 means. In the exam write 'eˣ > 0 for all real x'.",
 "⚠ Squaring both sides is a different technique from substitution and can create false roots (it turns 'a = b' into 'a = b or a = −b'). After squaring, every answer must be checked in the original equation."
],
"method": [
 {"step": 1, "do": "Find the pair of terms where one block is the square of the other. Write 'Let u = …' on the page.", "why": "Naming the block makes the quadratic visible, and the written substitution (or the quadratic in the block) earns the first method mark (P1 jun2025 1(b), P2 jun2022 2)."},
 {"step": 2, "do": "Rewrite every term in u, make one side zero and write the 3-term quadratic au² + bu + c = 0.", "why": "The solving M1 in most schemes is for 'a 3-term quadratic' seen; a missing '= 0' was criticised (P2 jun2019 6(a) report)."},
 {"step": 3, "do": "Solve it by factorising or by the formula with the numbers written in. List both u-values.", "why": "Under 'show detailed reasoning' a calculator root scores nothing: answers only were 0/4 in P1 jun2025 1(b) and 0/9 in P2 jun2018 8."},
 {"step": 4, "do": "Test each u-value against what the block can be. Reject the impossible one in a sentence that gives the reason.", "why": "The rejection carries its own mark (B1 in P1 jun2019 7(c), P1 nov2020 6(b), P2 jun2025 8(b); A1 in P1 jun2024 7(b))."},
 {"step": 5, "do": "Undo the block for each surviving u, then check each x in the original equation.", "why": "The final mark is for x, not u: stopping at x³ = 1/8 or √x = 1/3 lost it (P1 jun2023 6(a), P2 jun2022 2)."},
 {"step": 6, "do": "In a context, also reject values the context forbids (negative time, a length ≤ 0, an angle outside the interval), again with the reason.", "why": "P2 specimen 11(c): 'the negative root must be clearly discarded'; P1 nov2021 9: B1 for rejecting m = −5."}
],
"worked": [
 {"question": "In this question you must show detailed reasoning. The curves y = 2e^(2x) and y = 5eˣ + 3 meet at the point P. Find the exact coordinates of P. [6]",
  "lines": [
   {"text": "2e^(2x) = 5eˣ + 3", "mark": "M1", "why": "At a point where the curves meet, both y-values are equal."},
   {"text": "Let u = eˣ, so e^(2x) = u². Then 2u² − 5u − 3 = 0", "mark": "M1", "why": "The 3-term quadratic in the block is the key step and earns the method mark."},
   {"text": "(2u + 1)(u − 3) = 0, so u = −1/2 or u = 3", "mark": "A1", "why": "The factorisation is the detailed reasoning; a calculator root alone would score 0."},
   {"text": "eˣ = −1/2 has no solution because eˣ > 0 for all real x", "mark": "B1", "why": "The rejection must be written with its reason."},
   {"text": "eˣ = 3, so x = ln 3", "mark": "A1", "why": "Undo the block with ln; keep it exact."},
   {"text": "y = 5(3) + 3 = 18 (check: 2e^(2 ln 3) = 2 × 9 = 18), so P is (ln 3, 18)", "mark": "A1", "why": "The question asks for coordinates, exact."}
  ],
  "answer": "P(ln 3, 18)"},
 {"question": "In this question you must show detailed reasoning. Solve 2x + √x − 6 = 0. [4]",
  "lines": [
   {"text": "Let u = √x, so x = u²: 2u² + u − 6 = 0", "mark": "M1", "why": "x is the square of √x, so the equation is a quadratic in √x."},
   {"text": "(2u − 3)(u + 2) = 0, so u = 3/2 or u = −2", "mark": "A1", "why": "Both roots of the quadratic, from visible factorising."},
   {"text": "√x = −2 is impossible because √x ≥ 0", "mark": "B1", "why": "By convention √ means the non-negative root, so a negative value is rejected."},
   {"text": "√x = 3/2, so x = 9/4. Check: 2(9/4) + 3/2 − 6 = 4.5 + 1.5 − 6 = 0", "mark": "A1", "why": "Undo the block by squaring; the check confirms no false root."}
  ],
  "answer": "x = 9/4"},
 {"question": "A stone is thrown vertically upwards at 7 m s⁻¹ from a point 3 m above horizontal ground. Find the time it takes to reach the ground. [4]",
  "lines": [
   {"text": "Take upwards as positive: u = 7, a = −9.8, s = −3", "mark": "", "why": "The ground is 3 m below the start, so the displacement is −3 m. One sign convention for every quantity."},
   {"text": "s = ut + ½at²: −3 = 7t − 4.9t²", "mark": "M1", "why": "The whole flight in one equation; the scheme accepts it only with consistent signs (P2 jun2022 10)."},
   {"text": "4.9t² − 7t − 3 = 0", "mark": "A1", "why": "A quadratic in t hiding in a suvat equation."},
   {"text": "t = (7 ± √(49 + 58.8)) / 9.8 = (7 ± √107.8) / 9.8", "mark": "M1", "why": "Quadratic formula with the numbers written in."},
   {"text": "t = 1.77 s; the other root, t = −0.345, is rejected because the motion starts at t = 0", "mark": "A1", "why": "3 s.f. with g = 9.8, and the negative root discarded in words."}
  ],
  "answer": "1.77 s"}
],
"variations": [
 "Exponentials: e^(2x) and eˣ when two curves meet (P1 jun2019 7(c)); e^(2y) and e^y after eliminating x (P2 jun2025 8); a cubic in e^(−t) using the factors of an earlier cubic (P2 nov2020 4(c)(i)).",
 "Powers: x⁶ and x³ (P1 jun2023 6(a), P1 jun2025 1(b)); x³ and x^(3/2) (P1 nov2020 6(b)); x and √x (P2 jun2022 2); a and √a after integrating (P2 jun2023 8); a^(4/3) and a^(2/3) after integrating (P2 jun2018 8).",
 "A bracket as the block: (x + 2)² in a quartic, set up by an identity in the part before (P1 jun2024 7).",
 "Trigonometry: an identity first, then a quadratic in sin x or cos x (P1 jun2022 4(b), P2 specimen 2, P2 jun2018 7, P2 jun2019 6, P2 nov2021 5); see the trig-equation-chain lesson.",
 "Logarithms: 2log₂x = log₂(…) + 3 becomes x² − 8x + 12 = 0 or x² − 8kx + 8 = 0 (P2 jun2022 6(c), P2 jun2019 8).",
 "Mechanics: s = ut + ½at² for a time (P2 jun2022 10, P2 nov2021 11(a), P2 specimen 11(c)); equal displacements of two bodies (P2 nov2020 11(a)); after a string breaks (P2 jun2019 11(c)).",
 "Vectors and coordinates: |vector|² = r² (P1 jun2026 4(b)(iii), P2 jun2019 5(b), P1 nov2021 4(b)); a force magnitude (P2 jun2018 9); a perpendicular bisector condition (P2 jun2024 8(c)).",
 "Calculus: stationary points of a cubic give a quadratic (P1 jun2019 4(a)); a cubic in a hidden power (P1 jun2023 6(b)); an integration constant then a line meeting the curve (P1 jun2024 6, P1 jun2026 8).",
 "Binomial expansion: a coefficient condition that produces k² (P2 jun2023 4(b))."
],
"traps": [
 {"wrong": "Crossing out the impossible root, or writing 'error' beside it.", "right": "Write a sentence: 'e^(x/2) = −1 has no solution because e^(x/2) > 0 for all real x.' The scheme refused 'just a cross'.", "evidence": ev(1, "jun2019", "7(c)")},
 {"wrong": "Rejecting sin t = −3 'because it is negative'.", "right": "Reject it because −1 ≤ sin t ≤ 1. Negative values of sin t are perfectly possible; the stated reason was refused.", "evidence": ev(1, "jun2019", "3(b)")},
 {"wrong": "Stopping at the block: giving x³ = 1/8 (or √x = 1/3) as the answer.", "right": "Undo the block: x = 1/2 (or x = 1/9). The final A1 is for the value of x.", "evidence": ev(1, "jun2023", "6(a)")},
 {"wrong": "Writing the roots straight from the calculator's equation solver in a 'detailed reasoning' question.", "right": "Show the quadratic in the block and its factorisation or formula. Answers only scored 0/4.", "evidence": ev(1, "jun2025", "1(b)")},
 {"wrong": "Saying y³ = −8 has no solution because 'negative numbers have no cube root'.", "right": "(−2)³ = −8, so y = −2. Only even roots of negative numbers fail in the reals.", "evidence": ev(1, "jun2025", "1(b)")},
 {"wrong": "Squaring 3x + 1 = 4√x as 9x² + 1 = 16x.", "right": "Use u = √x and avoid squaring; if you do square, (3x + 1)² = 9x² + 6x + 1, and check both answers in the original.", "evidence": ev(2, "jun2022", "2")},
 {"wrong": "Leaving (x + 2)² = −2 without comment, or reaching for long division instead of using the identity from (a).", "right": "State '(x + 2)² = −2 has no real solutions because a square cannot be negative', then solve (x + 2)² = 8.", "evidence": ev(1, "jun2024", "7(b)")},
 {"wrong": "Keeping a negative time, or not saying why it is discarded.", "right": "State that t < 0 is before the motion began; the scheme says the negative root 'must be clearly discarded'.", "evidence": ev(2, "specimen", "11(c)")}
],
"exam_technique": [
 "Detailed reasoning (DR) is attached to most of these questions. Show the quadratic in the block and how you solved it (brackets or the formula with numbers in). A calculator answer with no working scores 0 (P1 jun2025 1(b), P2 jun2018 8, P1 jun2024 7(b)).",
 "Write 'Let u = …' with a new letter. The P1 jun2025 report criticised labelling the u-values as y; a separate letter keeps the two stages apart.",
 "The rejection is a separate mark. P1 jun2019 required a valid reason ('just a cross' and 'because it is negative' were refused); P2 jun2023 8 and P2 jun2025 8(b) accepted an explicit rejection without a reason. Safe rule: always write the reason.",
 "Give the final answer in the variable the question asks for, and exact if asked (x = ln 3, not 1.10; a = 49/9, not 5.44).",
 "In mechanics use g = 9.8 and give 3 s.f.; recent schemes penalise g = 9.81 or 10 in the final answer.",
 "In a 'hence' version the connection must be visible: write which earlier equation the new one matches and what the block is (P1 specimen 6(b): 'connection between the equations must be shown')."
],
"reasoning_checks": [
 {"question": "Solve 9ˣ − 4·3ˣ + 3 = 0. Which block do you use, why is it legitimate, and why is neither root rejected?", "answer": "Use u = 3ˣ, because 9ˣ = (3²)ˣ = (3ˣ)² = u². Then u² − 4u + 3 = 0, so u = 1 or u = 3. Both are positive, and 3ˣ takes every positive value, so both give solutions: x = 0 and x = 1. Check: 1 − 4 + 3 = 0 and 9 − 12 + 3 = 0."},
 {"question": "A student squares to solve x − 3√x − 4 = 0: x − 4 = 3√x, so x² − 8x + 16 = 9x, so x² − 17x + 16 = 0, giving x = 1 or x = 16. Which answer is false, and which step let it in?", "answer": "x = 1 is false: 1 − 3 − 4 = −6 ≠ 0. Squaring made the equation also true when x − 4 = −3√x, which holds at x = 1 (−3 = −3). The substitution route avoids this: u = √x gives u² − 3u − 4 = 0, u = 4 or u = −1, and u = −1 is rejected, leaving only x = 16 (16 − 12 − 4 = 0)."},
 {"question": "Why does x⁶ + 7x³ − 8 = 0 have only two real roots, although its degree is 6?", "answer": "As a quadratic in u = x³ it has exactly two roots, u = 1 and u = −8. The cube function is one-to-one on the real numbers, so each u gives exactly one real x: x = 1 and x = −2. The other four roots of the degree-6 equation are complex (beyond AS)."}
]
})

L.append({
"id": "indices-before-calculus",
"title": "Rewrite as powers before you differentiate or integrate",
"organising_idea": "The power rules, d/dx(xⁿ) = nxⁿ⁻¹ and ∫xⁿ dx = xⁿ⁺¹/(n + 1) + c, only accept a sum of terms of the form k·xⁿ. So every root, reciprocal and single-term fraction must first be turned into k·xⁿ with the index laws. After that, calculus is mechanical.",
"spot": [
 "A root or a reciprocal inside a derivative or integral: √x, ∛x, 1/x, 5/x³, 6/√x, 4/x².",
 "A fraction whose denominator is a single term, e.g. (x² − 2)/√x or (3x + 1)/x²: split it into separate terms.",
 "A product such as √x(x − 4) or (x + 1)²: expand it first; there is no product rule at AS.",
 "A rate of change in context with t in a denominator, e.g. n = 12500 + 5000/t (P1 nov2021 2).",
 "Inverse proportion (y ∝ 1/x) followed by 'find the gradient function' (P2 jun2022 5(a)(i)).",
 "An optimisation formula such as A = x² + 16/x (P1 jun2026 6) or a stationary point of y = 4x² + 1/x (P1 jun2024 5)."
],
"why_it_works": [
 "Concrete case: 5/x³ is not of the form k·xⁿ as written, so the power rule cannot see it. Written as 5x⁻³ it is, and the rule gives −15x⁻⁴. A student who differentiates 'the bottom' gets 5/(3x²), which is wrong at every x: at x = 1 the true gradient is −15.",
 "Premise 1 (definition): x⁻ⁿ = 1/xⁿ. This is a choice, made so that the law xᵃ·xᵇ = xᵃ⁺ᵇ keeps working: x³·x⁻³ must be x⁰ = 1, so x⁻³ has to be 1/x³.",
 "Premise 2 (definition): x^(1/n) = ⁿ√x and x^(m/n) = (ⁿ√x)ᵐ. Again a choice forced by the index laws: (x^(1/2))² = x¹, so x^(1/2) must be √x.",
 "Premise 3 (established result): d/dx(xⁿ) = nxⁿ⁻¹ for every real n. At AS you prove it from first principles only for positive whole n (by the binomial expansion of (x + h)ⁿ); ⚠ for other powers the proof needs A-level tools, but the exam lets you use the rule for any rational n.",
 "Premise 4 (established result): ∫xⁿ dx = xⁿ⁺¹/(n + 1) + c for n ≠ −1, because differentiating the right-hand side gives back xⁿ. ⚠ For n = −1 the formula divides by zero; the true answer, ln|x| + c, is A level, so AS questions avoid integrating 1/x.",
 "Premise 5 (established result): differentiation and integration are linear. The derivative of a sum is the sum of the derivatives, and constants come out in front. So the rules work term by term, but only when the expression is a sum of terms.",
 "Consequence: a product or a quotient must be expanded or split first. (x² − 2)/√x = x²·x^(−1/2) − 2x^(−1/2) = x^(3/2) − 2x^(−1/2). ⚠ A-level adds product and quotient rules; even then, splitting a single-term denominator is usually faster.",
 "Provenance: Newton (1665–66, published later) and Leibniz (1684) both stated the power rule; Newton used fractional and negative powers freely in his work on series, which is why the index-law definitions above were adopted."
],
"method": [
 {"step": 1, "do": "Rewrite every term as k·xⁿ, on its own line: roots as fractional powers, reciprocals as negative powers, split single-term denominators, expand brackets.", "why": "This line is often worth B1 or M1 by itself, and it is where the commonest errors happen (6/√x is 6x^(−1/2), not 6x^(1/2): P2 nov2021 8(a))."},
 {"step": 2, "do": "Differentiate: multiply by the power, then reduce the power by 1. Integrate: raise the power by 1, then divide by the new power.", "why": "Do the two operations in this order for each term and watch the sign of the coefficient."},
 {"step": 3, "do": "For an indefinite integral add + c. Never add + c to a derivative.", "why": "+ c is a separate B1 (P1 nov2020 1(b)); a derivative with + c lost the A1 in P2 nov2020 3."},
 {"step": 4, "do": "Leave negative and fractional indices in the answer unless a form is asked for; convert back only when substituting numbers is easier.", "why": "f′(x) = 3 + 15x⁻⁴ is full marks (P1 jun2019 1(a))."},
 {"step": 5, "do": "For a definite integral substitute the limits into the integrated expression and keep surds exact.", "why": "Exact answers are often required (P2 nov2021 8(c), P2 jun2023 8)."}
],
"worked": [
 {"question": "f(x) = 6√x − 8/x². (a) Find f′(x). [2] (b) Find ∫ f(x) dx. [3]",
  "lines": [
   {"text": "f(x) = 6x^(1/2) − 8x^(−2)", "mark": "", "why": "Index form first: √x = x^(1/2) and 1/x² = x^(−2)."},
   {"text": "(a) f′(x) = 6 × ½x^(−1/2) − 8 × (−2)x^(−3)", "mark": "M1", "why": "Multiply by the power, reduce the power by 1, for each term."},
   {"text": "f′(x) = 3x^(−1/2) + 16x^(−3)", "mark": "A1", "why": "−8 × −2 = +16: the sign of the coefficient flips because the power is negative."},
   {"text": "(b) ∫(6x^(1/2) − 8x^(−2)) dx = 6x^(3/2)/(3/2) − 8x^(−1)/(−1)", "mark": "M1", "why": "Raise each power by 1, divide by the new power."},
   {"text": "= 4x^(3/2) + 8x^(−1)", "mark": "A1", "why": "6 ÷ 3/2 = 4 and −8 ÷ −1 = 8."},
   {"text": "+ c", "mark": "B1", "why": "The constant of integration is its own mark."}
  ],
  "answer": "f′(x) = 3x^(−1/2) + 16x^(−3); ∫f(x) dx = 4x^(3/2) + 8/x + c"},
 {"question": "In this question you must show detailed reasoning. Find the exact value of ∫₁⁴ (x² − 2)/√x dx. [5]",
  "lines": [
   {"text": "(x² − 2)/√x = x^(3/2) − 2x^(−1/2)", "mark": "M1", "why": "Split the single-term denominator: x² ÷ x^(1/2) = x^(3/2), and 2 ÷ x^(1/2) = 2x^(−1/2)."},
   {"text": "∫(x^(3/2) − 2x^(−1/2)) dx = x^(5/2)/(5/2) − 2x^(1/2)/(1/2)", "mark": "M1", "why": "Raise each power by 1 and divide by the new power."},
   {"text": "= (2/5)x^(5/2) − 4x^(1/2)", "mark": "A1", "why": "Both terms correct: 1 ÷ 5/2 = 2/5 and 2 ÷ 1/2 = 4."},
   {"text": "[(2/5)(32) − 4(2)] − [(2/5)(1) − 4(1)] = 4.8 − (−3.6)", "mark": "M1", "why": "4^(5/2) = (√4)⁵ = 32 and 4^(1/2) = 2; upper limit minus lower limit."},
   {"text": "= 42/5", "mark": "A1", "why": "Exact value."}
  ],
  "answer": "42/5"},
 {"question": "The number of fish in a lake is modelled by N = 800 + 3000/t for t ≥ 1, where t is the time in years. Find the rate of change of N when t = 10, and interpret its sign. [4]",
  "lines": [
   {"text": "N = 800 + 3000t^(−1)", "mark": "M1", "why": "Reciprocal as a negative power before differentiating."},
   {"text": "dN/dt = −3000t^(−2)", "mark": "A1", "why": "Derivative of a constant is 0; −1 × 3000 = −3000."},
   {"text": "At t = 10: dN/dt = −3000/100 = −30", "mark": "A1", "why": "Substitute into the derivative, not into N (P1 nov2021 2 pitfall)."},
   {"text": "The population is decreasing by about 30 fish per year at that moment", "mark": "B1", "why": "A rate needs units, and the negative sign means decreasing."}
  ],
  "answer": "−30 fish per year (decreasing)"}
],
"variations": [
 "Plain differentiate or integrate after rewriting (P1 jun2019 1, P1 nov2020 1, P1 jun2018 4(b), P1 specimen 5(b)(i)).",
 "Rate of change in context (P1 nov2021 2) or a gradient function from a proportion statement (P2 jun2022 5(a)(i)).",
 "Stationary points and the second derivative of curves with 1/x or 16/x terms (P1 jun2024 5, P1 jun2026 6).",
 "Tangent or normal to a curve containing √x or 6/√x (P2 nov2020 3, P2 nov2021 8(a), P2 specimen 8 with kx^(3/2)).",
 "Areas and integrals with unknown limits, where the powers then make a hidden quadratic (P2 jun2018 8 with x^(1/3) and x^(−1/3); P2 jun2023 8 with 4/√x; P2 nov2021 8(c); P1 specimen 5(b)(ii))."
],
"traps": [
 {"wrong": "Integrating 4/x² by raising the power in the denominator: 4/(3x³).", "right": "4/x² = 4x⁻², so ∫4x⁻² dx = 4x⁻¹/(−1) = −4/x + c.", "evidence": ev(1, "specimen", "5(b)(i)")},
 {"wrong": "Writing 6/√x as 6x^(1/2).", "right": "Dividing by √x is multiplying by x^(−1/2): 6/√x = 6x^(−1/2).", "evidence": ev(2, "nov2021", "8(a)")},
 {"wrong": "Writing 4/√x as 4x⁻¹, or integrating it to 2x^(1/2).", "right": "4x^(−1/2) integrates to 4x^(1/2)/(1/2) = 8x^(1/2).", "evidence": ev(2, "jun2023", "8")},
 {"wrong": "Differentiating 1/x as ln x (or as x⁰).", "right": "1/x = x⁻¹, so d/dx(x⁻¹) = −x⁻². ln x is what you integrate 1/x to (A level).", "evidence": ev(1, "jun2024", "5(a)")},
 {"wrong": "Losing the sign: −5/x³ differentiated to −15x⁻⁴.", "right": "−5x⁻³ → (−3)(−5)x⁻⁴ = +15x⁻⁴. Multiply the coefficient by the (negative) power.", "evidence": ev(1, "jun2019", "1(a)")},
 {"wrong": "Leaving the integral sign or 'dx' in the final answer, or omitting + c.", "right": "The final answer is an expression plus c, with no ∫ and no dx.", "evidence": ev(1, "jun2018", "4(b)")},
 {"wrong": "Adding + c to a derivative before finding a normal.", "right": "Derivatives have no arbitrary constant; the scheme gave A0 for a derivative with + c.", "evidence": ev(2, "nov2020", "3")}
],
"exam_technique": [
 "Show the index line. If you then slip, the rewriting still earns credit, and the examiner can see the slip is arithmetic.",
 "For a plain 'integrate' or 'differentiate' a correct answer with no working usually scores full marks (P1 jun2018 4(b) note), but under DR or 'show that' every step must be visible.",
 "+ c is penalised once per question in some schemes (P1 specimen 5) and every time in others: always write it.",
 "Negative indices are acceptable in final answers unless a form is asked for. 'Exact' means keep surds and fractions (√13, 42/5, 107/8); a rounded decimal loses the final A1 when exactness is required (P2 nov2021 8(c), P2 jun2023 8).",
 "In a rate-of-change answer give units and say what the sign means; the examiners' reports on modelling questions ask for context every time."
],
"reasoning_checks": [
 {"question": "A student differentiates y = √x(x − 4) as (1/(2√x)) × 1, 'differentiating each factor'. Show this is wrong at x = 4 by finding the true gradient there.", "answer": "Expand first: y = x^(3/2) − 4x^(1/2), so dy/dx = (3/2)x^(1/2) − 2x^(−1/2). At x = 4: (3/2)(2) − 2(1/2) = 3 − 1 = 2. The factor-by-factor answer gives 1/(2 × 2) = 0.25. The derivative of a product is not the product of the derivatives."},
 {"question": "Use the power rule for integration on x⁻¹. What goes wrong, and what does that tell you about the condition n ≠ −1?", "answer": "x⁰/0 — division by zero, so the rule gives no answer at all. The condition is essential, not a technicality. The true antiderivative of 1/x is ln|x| + c (A level), a function that is not a power of x."},
 {"question": "y = 3/(2x²). A student writes dy/dx = 3/(4x). Find the error and the correct gradient at x = 1.", "answer": "They differentiated the denominator 2x² to 4x. Rewrite: y = 1.5x⁻², so dy/dx = −3x⁻³, which is −3 at x = 1. The student's answer, 0.75, even has the wrong sign: the curve is falling for x > 0."}
]
})

L.append({
"id": "tangent-normal",
"title": "Tangents and normals: calculus meets the straight line",
"organising_idea": "Differentiation gives one number: the gradient of the curve at one point. A tangent needs that gradient and the point; a normal needs the negative reciprocal of that gradient and the same point. After that it is a GCSE straight line, y − y₁ = m(x − x₁). If the gradient is given and the point is not, run the chain backwards: solve dy/dx = m for x.",
"spot": [
 "The words 'tangent', 'normal', 'gradient of the curve at'.",
 "A line 'parallel to' or 'perpendicular to' a given line, touching a curve: set dy/dx equal to a number and solve (often a quadratic, so two points).",
 "'Where does the tangent/normal meet the x-axis (or another line)?'",
 "The normal at a turning point (P2 jun2019 2(c)).",
 "'Give your answer in the form ax + by + c = 0 where a, b and c are integers.'",
 "A curve with √x or 6/√x: the indices lesson comes first (P2 nov2020 3, P2 nov2021 8(a))."
],
"why_it_works": [
 "Premise 1 (definition): the gradient of a curve at a point is the limit of the gradients of chords through that point as the second point slides in: f′(x) = lim (f(x + h) − f(x))/h as h → 0. The tangent at the point is defined as the line through the point with this gradient.",
 "Premise 2 (established result, GCSE): the line through (x₁, y₁) with gradient m is y − y₁ = m(x − x₁). Why: any other point (x, y) on it has (y − y₁)/(x − x₁) = m; multiply up.",
 "Premise 3 (established result): perpendicular lines with gradients m₁ and m₂ satisfy m₁m₂ = −1. Why: a gradient triangle 'across 1, up m' rotated through 90° becomes 'across −m, up 1', whose gradient is 1/(−m) = −1/m.",
 "Premise 4 (definition): the normal at a point of a curve is the line through that point perpendicular to the tangent.",
 "Hidden premise: the point must lie on the curve, so y₁ comes from the curve's equation, never from the derivative. In P1 jun2019 7(b) some candidates used y = 1 at x = 2 on y = e^(x/2); the curve gives y = e.",
 "Special case: at a turning point the tangent is horizontal (m = 0), so −1/m does not exist. The normal is vertical, x = x₁ — a line with no gradient, which cannot be written as y = mx + c.",
 "General chain: x-value → dy/dx → m_T → (−1/m_T) → line. Backwards chain: given gradient → dy/dx = m → x-values → y-values from the curve.",
 "⚠ 'A tangent touches the curve without crossing it' is false in general. y = x³ has tangent y = 0 at the origin, and that line crosses the curve. Tangency is about matching the gradient. For circles and parabolas a line meeting the curve exactly once (repeated root) is a tangent, which is what discriminant questions use; for other curves it can fail."
],
"method": [
 {"step": 1, "do": "Rewrite the curve in index form and differentiate.", "why": "Most tangent/normal questions are set on curves with √x or 1/x terms."},
 {"step": 2, "do": "Substitute the x-value into dy/dx to get the tangent gradient m_T. Write the substitution.", "why": "This is the usual A1; 'not substituting x = 2 into dy/dx' was a listed error (P1 jun2019 7(b))."},
 {"step": 3, "do": "Find y₁ from the curve's equation.", "why": "The point must be on the curve."},
 {"step": 4, "do": "For a normal, m_N = −1/m_T. If m_T = 0, the normal is x = x₁.", "why": "The M1 for the line in P2 jun2023 7(a) was dependent on an attempted normal gradient, not the tangent gradient."},
 {"step": 5, "do": "Write y − y₁ = m(x − x₁) with numbers in.", "why": "This line usually earns the M1 even if a later rearrangement slips."},
 {"step": 6, "do": "Rearrange into exactly the form requested (integers, '= 0', or 'y = 3x + c' with c exact).", "why": "The last A1 is often for the form (P2 nov2020 3, P2 jun2023 7(a), P2 jun2024 5(b))."},
 {"step": 7, "do": "If asked where the line meets an axis or another line, substitute (y = 0 for the x-axis) and give coordinates.", "why": "'Must be given as coordinates' (P1 jun2025 8)."}
],
"worked": [
 {"question": "Find the equation of the normal to the curve y = x² − 8√x + 3 at the point where x = 4. Give your answer in the form ax + by + c = 0, where a, b and c are integers. [6]",
  "lines": [
   {"text": "y = x² − 8x^(1/2) + 3, so dy/dx = 2x − 4x^(−1/2)", "mark": "M1", "why": "Index form, then the power rule term by term."},
   {"text": "At x = 4: dy/dx = 8 − 4/2 = 6", "mark": "A1", "why": "4^(−1/2) = 1/2."},
   {"text": "y = 16 − 16 + 3 = 3, so the point is (4, 3)", "mark": "B1", "why": "y from the curve: 8√4 = 16."},
   {"text": "Gradient of normal = −1/6", "mark": "M1", "why": "Negative reciprocal of the tangent gradient."},
   {"text": "y − 3 = −(1/6)(x − 4)", "mark": "M1", "why": "Line through (4, 3) with the normal gradient."},
   {"text": "6y − 18 = −x + 4, so x + 6y − 22 = 0", "mark": "A1", "why": "Integers and '= 0', as asked."}
  ],
  "answer": "x + 6y − 22 = 0"},
 {"question": "The curve C has equation y = x³ − 3x² + 2. The tangents to C at A and B are parallel to the line y = 9x + 1, and A has the positive x-coordinate. (a) Find the coordinates of A and B. [5] (b) Find where the tangent at A meets the x-axis. [3]",
  "lines": [
   {"text": "dy/dx = 3x² − 6x", "mark": "B1", "why": "Power rule."},
   {"text": "Parallel to y = 9x + 1 means gradient 9: 3x² − 6x = 9", "mark": "M1", "why": "Parallel lines have equal gradients, so the derivative equals 9."},
   {"text": "x² − 2x − 3 = 0, so (x − 3)(x + 1) = 0, x = 3 or x = −1", "mark": "A1", "why": "A quadratic hidden in a tangent question: two x-values, so two tangents."},
   {"text": "y(3) = 27 − 27 + 2 = 2 and y(−1) = −1 − 3 + 2 = −2", "mark": "M1", "why": "y-values from the curve, not from the line y = 9x + 1."},
   {"text": "A(3, 2) and B(−1, −2)", "mark": "A1", "why": "Coordinates, correctly paired."},
   {"text": "(b) y − 2 = 9(x − 3)", "mark": "M1", "why": "Tangent at A: gradient 9 through (3, 2)."},
   {"text": "y = 9x − 25", "mark": "A1", "why": "Simplified line."},
   {"text": "y = 0 gives x = 25/9, so the tangent meets the x-axis at (25/9, 0)", "mark": "A1", "why": "The x-axis is y = 0 (setting x = 0 instead was a listed error in P1 jun2025 8)."}
  ],
  "answer": "A(3, 2), B(−1, −2); (25/9, 0)"}
],
"variations": [
 "Gradient only: write down or evaluate the gradient of the tangent (P1 jun2019 7(a), P1 jun2023 4(b) with e^(3x)).",
 "Show that a tangent passes through a given point, e.g. the origin (P1 jun2019 7(b)).",
 "Normal in integer form at a given x (P2 nov2020 3, P2 nov2021 8(a), P2 jun2023 7(a)).",
 "Normal at a turning point is vertical (P2 jun2019 2(c)).",
 "Gradient given, point unknown: solve dy/dx = 3 for an exponential curve, then the tangent with an exact constant (P2 jun2024 5).",
 "Normal parallel to a given line fixes an unknown coefficient, then a circle (P2 specimen 8).",
 "Tangent combined with an area condition to find two unknowns (P2 jun2022 8(b)).",
 "Tangent from an external point by the discriminant instead of calculus (P1 nov2021 9); see the circle-line-discriminant lesson.",
 "A line through two stationary points (P1 jun2025 8): calculus produces the points, then straight-line work."
],
"traps": [
 {"wrong": "Using the tangent gradient −6 in the normal's equation.", "right": "Normal gradient = −1/(−6) = 1/6. The line mark depends on an attempted normal gradient.", "evidence": ev(2, "jun2023", "7(a)")},
 {"wrong": "Giving y = −17 (the tangent) as the normal at a minimum point.", "right": "The tangent at a turning point is horizontal, so the normal is vertical: x = 2.", "evidence": ev(2, "jun2019", "2(c)")},
 {"wrong": "Treating 'the normal is parallel to 2x + 3y = 0' as 'the tangent has gradient −2/3'.", "right": "The normal has gradient −2/3, so the tangent has gradient 3/2; set dy/dx = 3/2.", "evidence": ev(2, "specimen", "8")},
 {"wrong": "Stopping at y = ½x − 5 when integer form '= 0' was requested.", "right": "Multiply through and collect: x − 2y − 10 = 0.", "evidence": ev(2, "nov2020", "3")},
 {"wrong": "Using y = 1 as the y-coordinate at x = 2 on y = e^(x/2).", "right": "Substitute into the curve: y = e¹ = e; the tangent is y = (e/2)x, which passes through (0, 0).", "evidence": ev(1, "jun2019", "7(b)")},
 {"wrong": "Leaving c as a decimal, or x as (1/3) ln 8 when 'ln a' form is asked.", "right": "(1/3) ln 8 = ln 8^(1/3) = ln 2; and c = −24 ln 2 exactly.", "evidence": ev(2, "jun2024", "5(b)")}
],
"exam_technique": [
 "Write the substitution into dy/dx explicitly ('at x = 4, dy/dx = 8 − 2 = 6'); it is the evidence for the gradient mark.",
 "Under 'show detailed reasoning' (P2 nov2020 3) every stage must be visible: derivative, gradient, point, line.",
 "For 'show that the tangent passes through the origin', state the tangent equation and then substitute (0, 0) into it in a separate line (P1 jun2019 7(b)).",
 "Finish in the requested form. Integer coefficients and '= 0' are a separate A1 in several schemes.",
 "When the question says 'exact', keep e and ln in the answer: 3e⁶ (the scheme then ignores a wrong decimal after it, P1 jun2023 4(b)).",
 "Give points as coordinates (x, y), not just an x-value (P1 jun2025 8)."
],
"reasoning_checks": [
 {"question": "The tangent to y = x² at (a, a²) passes through (0, −4). Find all possible a. Why are there two answers?", "answer": "dy/dx = 2a, so the tangent is y − a² = 2a(x − a), i.e. y = 2ax − a². Through (0, −4): −a² = −4, so a = 2 or a = −2. A point below a U-shaped curve has two tangents to it, one on each side — the quadratic in a records both."},
 {"question": "Why does the formula m_N = −1/m_T fail at a maximum point, and what is the normal there?", "answer": "At a maximum m_T = 0, and −1/0 is undefined. The tangent is the horizontal line y = y₁, so the perpendicular through the point is the vertical line x = x₁. A vertical line has no gradient, which is exactly why the formula breaks."},
 {"question": "Is the x-axis a tangent to y = x³ at the origin, even though it crosses the curve there?", "answer": "Yes. dy/dx = 3x² = 0 at x = 0, so the tangent at the origin has gradient 0 and passes through (0, 0): it is y = 0. A tangent is defined by matching gradient at the point; crossing is allowed (the origin is a point of inflection)."}
]
})

L.append({
"id": "stationary-chain",
"title": "Stationary points: differentiate, set to zero, solve, classify, use",
"organising_idea": "A stationary point is where dy/dx = 0. So 'find the turning points' is really 'solve an equation' — usually a quadratic you factorise — followed by checking the sign of the second derivative, and then using the points for what the question really wants: a value of k, a range of k, a maximum in context, an increasing interval.",
"spot": [
 "The words 'stationary', 'turning point', 'maximum', 'minimum', 'greatest', 'least', 'optimise', 'nature'.",
 "'The curve has a stationary point at x = 2; find k' — an unknown coefficient fixed by dy/dx = 0 (P1 specimen 4(a)).",
 "A practical shape (tank, box, prism) with 'show that A = …' followed by 'find the minimum' (P1 jun2026 6, P2 nov2020 7).",
 "'Find the values of x for which the curve is increasing' (dy/dx > 0).",
 "'For which k does f(x) = k have exactly one (or three) real roots?' after finding turning points (P1 jun2019 4(b)).",
 "Kinematics: maximum velocity means a = dv/dt = 0; greatest displacement means v = ds/dt = 0 (P2 jun2022 11, P2 specimen 10(b))."
],
"why_it_works": [
 "Concrete case: y = x³ − 3x² − 9x + 5. Its gradient is 3x² − 6x − 9. At x = −2 the gradient is 15 (rising); at x = 0 it is −9 (falling); at x = 4 it is 15 (rising again). Somewhere between −2 and 0 the curve stops rising and starts falling: that is the maximum, where the gradient is 0 (x = −1). Between 0 and 4 it stops falling: the minimum (x = 3).",
 "Premise 1 (definition): a stationary point is a point where dy/dx = 0, i.e. the tangent is horizontal.",
 "Premise 2 (established result): at a local maximum or minimum of a smooth curve, dy/dx = 0. Reason: the gradient is positive on one side and negative on the other, and a continuous gradient cannot change sign without passing through 0.",
 "⚠ The converse is false. dy/dx = 0 does not guarantee a maximum or minimum: y = x³ has dy/dx = 0 at x = 0 but keeps rising (a stationary point of inflection). That is why the 'nature' step exists.",
 "Premise 3 (definition): d²y/dx² is the rate of change of the gradient. If it is positive at a stationary point, the gradient is increasing as it passes through 0, so it goes from negative to positive: a minimum. If negative: a maximum.",
 "⚠ If d²y/dx² = 0 the test tells you nothing: y = x⁴ has a minimum at 0 and y = x³ has an inflection at 0, and both have d²y/dx² = 0 there. Then test the sign of dy/dx just either side. AS questions normally avoid this case.",
 "Premise 4 (definition): f is increasing where f′(x) > 0 and decreasing where f′(x) < 0. (OCR's 2024 scheme accepted x ≥ 1/2, counting the single stationary point; either convention is fine if consistent.)",
 "Optimisation: in a context the quantity depends on two lengths linked by a constraint (a fixed volume). Use the constraint to write it in one variable, then the stationary-point chain applies.",
 "Provenance: Fermat (1630s) found maxima by requiring that a tiny change in x make 'no change' in the quantity — the idea behind dy/dx = 0, a generation before Newton and Leibniz."
],
"method": [
 {"step": 1, "do": "Differentiate (index form first).", "why": "M1 for differentiating; 1/x and 16/x terms appear often (P1 jun2024 5, P1 jun2026 6)."},
 {"step": 2, "do": "Write 'dy/dx = 0' and the resulting equation.", "why": "'Must see = 0 step' (P1 jun2024 5(a)); in P1 specimen 4(a) an E1 was for stating the condition dy/dx = 0 at a stationary point."},
 {"step": 3, "do": "Solve it with working: factorise the quadratic (take out common factors first).", "why": "Calculator answers without working lost marks (P1 jun2024 5(a) report); DR applies in some versions."},
 {"step": 4, "do": "Find each y-value from the original curve and write coordinates.", "why": "'Correct x but no or wrong y' was a common loss (P1 jun2024 5(a), P1 jun2023 6(b))."},
 {"step": 5, "do": "Find d²y/dx², substitute each x, write its value and sign ('= 24 > 0'), then the conclusion.", "why": "Both the evaluation and the sign statement are needed (P1 jun2024 5(b), P1 specimen 4(b))."},
 {"step": 6, "do": "Answer the actual question: the minimum value of A (not x), the range of k, the speed, the interval.", "why": "'Giving x = 2 instead of the minimum value of A' (P1 jun2026 6(b)(i))."}
],
"worked": [
 {"question": "The curve C has equation y = x³ − 3x² − 9x + 5. (a) Find the coordinates of the stationary points of C and determine their nature. [6] (b) Find the set of values of k for which x³ − 3x² − 9x + 5 = k has three distinct real roots. [2]",
  "lines": [
   {"text": "dy/dx = 3x² − 6x − 9", "mark": "M1", "why": "Power rule."},
   {"text": "Stationary points where dy/dx = 0: 3x² − 6x − 9 = 0, so 3(x − 3)(x + 1) = 0", "mark": "M1", "why": "State the condition, then factorise (common factor 3 first)."},
   {"text": "x = 3 or x = −1", "mark": "A1", "why": "Both roots."},
   {"text": "y(3) = 27 − 27 − 27 + 5 = −22, y(−1) = −1 − 3 + 9 + 5 = 10: the points are (3, −22) and (−1, 10)", "mark": "A1", "why": "y from the original curve, coordinates paired."},
   {"text": "d²y/dx² = 6x − 6", "mark": "M1", "why": "Differentiate dy/dx, not the original curve or the factorised equation."},
   {"text": "At x = 3, d²y/dx² = 12 > 0, so (3, −22) is a minimum; at x = −1, d²y/dx² = −12 < 0, so (−1, 10) is a maximum", "mark": "A1", "why": "Value, sign, conclusion for each point."},
   {"text": "(b) The roots are where the horizontal line y = k meets C; it meets C three times when it lies strictly between the minimum and maximum values", "mark": "M1", "why": "Turning a root-counting question into a picture of the curve and a horizontal line."},
   {"text": "−22 < k < 10", "mark": "A1", "why": "Strict: at k = −22 or k = 10 the line touches at a turning point, giving a repeated root."}
  ],
  "answer": "Minimum (3, −22), maximum (−1, 10); −22 < k < 10"},
 {"question": "A closed box has a rectangular base 2x cm by x cm and height h cm. Its volume is 72 cm³. (a) Show that its surface area is A = 4x² + 216/x. [3] (b) Find the minimum value of A, justifying that it is a minimum. [4]",
  "lines": [
   {"text": "Volume: 2x · x · h = 72, so h = 36/x²", "mark": "M1", "why": "The constraint lets you remove h."},
   {"text": "A = 2(2x · x) + 2(2x · h) + 2(x · h) = 4x² + 6xh", "mark": "M1", "why": "Six faces: top and bottom, two 2x by h, two x by h."},
   {"text": "A = 4x² + 6x(36/x²) = 4x² + 216/x, as required", "mark": "A1", "why": "Show the substitution line before the given answer."},
   {"text": "dA/dx = 8x − 216x⁻²", "mark": "M1", "why": "216/x = 216x⁻¹ before differentiating."},
   {"text": "8x − 216/x² = 0, so x³ = 27, x = 3", "mark": "A1", "why": "Multiply by x² (x > 0) and take the cube root."},
   {"text": "A = 4(9) + 216/3 = 36 + 72 = 108 cm²", "mark": "A1", "why": "The question asks for the value of A, with units."},
   {"text": "d²A/dx² = 8 + 432x⁻³ = 8 + 16 = 24 > 0 at x = 3, so this is a minimum", "mark": "B1", "why": "Evaluate, state the sign, conclude."}
  ],
  "answer": "Minimum A = 108 cm² (at x = 3)"}
],
"variations": [
 "Coordinates and nature of the turning points of a cubic or a curve with 1/x (P1 jun2019 4(a), P1 jun2024 5, P1 jun2023 6(b),(c)).",
 "An unknown coefficient from 'stationary at x = 2' (P1 specimen 4(a)); two unknowns from a minimum plus an area (P2 jun2024 6).",
 "Increasing/decreasing intervals (P1 jun2018 4(a)(ii), P1 jun2024 5(c)).",
 "Optimisation in context (P1 jun2026 6, P1 nov2021 5(b), P2 nov2020 7).",
 "Using turning points to count roots of f(x) = k (P1 jun2019 4(b)) or to draw a line through them (P1 jun2025 8).",
 "Graph reasoning: sketch f′ from f, or 'no stationary points because f′ never meets the axis' (P1 jun2023 3(a), P2 jun2022 5(b)).",
 "Kinematics: maximum velocity (a = 0), greatest displacement (v = 0), maximum separation of two bodies (P2 jun2022 11, P2 jun2025 9(b), P2 nov2021 12, P2 specimen 10(b), P2 nov2020 11(c)).",
 "Integrating back from d²y/dx² with a stationary-point condition (P2 nov2021 6)."
],
"traps": [
 {"wrong": "Solving y = 0 (the cubic) instead of dy/dx = 0.", "right": "Stationary points come from the derivative: 3x² − 12x + 9 = 0.", "evidence": ev(1, "jun2019", "4(a)")},
 {"wrong": "Writing 'minimum' without evaluating the second derivative's sign, or setting d²y/dx² = 0.", "right": "Substitute x: d²y/dx² = 8 + 2(1/2)⁻³ = 24 > 0, so minimum. The scheme needed both lines.", "evidence": ev(1, "jun2024", "5(b)")},
 {"wrong": "Giving x = 2 when the question asked for the minimum value of A.", "right": "Substitute back: A = 4 + 16/2 = 12.", "evidence": ev(1, "jun2026", "6(b)(i)")},
 {"wrong": "'Exactly one real root' answered as −4 < k < 0, or with the end values included.", "right": "The line y = −k must miss the region between the turning values 0 and 4: k > 0 or k < −4, written as two separate inequalities.", "evidence": ev(1, "jun2019", "4(b)")},
 {"wrong": "Substituting x = 2 into the curve to find k without saying why.", "right": "Write 'at a stationary point dy/dx = 0', then 6(2)² + 6(2) − k = 0. The explanation was an E1.", "evidence": ev(1, "specimen", "4(a)")},
 {"wrong": "Keeping x = −10 for a length after solving 300 − 3x² = 0.", "right": "x is a length, so x = 10 only; say so.", "evidence": ev(2, "nov2020", "7(b)")},
 {"wrong": "Differentiating the part (a) equation 8x⁶ + 7x³ − 1 instead of dy/dx to classify.", "right": "d²y/dx² is the derivative of dy/dx = 56x⁶ + 49x³ − 7, not of the simplified factor.", "evidence": ev(1, "jun2023", "6(c)")}
],
"exam_technique": [
 "Write the condition in words or symbols: 'stationary ⇒ dy/dx = 0'. It costs one line and some schemes give it its own mark.",
 "Classification is three things on the page: the value of d²y/dx², its sign (> 0 or < 0), and the word maximum or minimum.",
 "Coordinates means both values; 'the minimum value' means the y (or A, or C) value; read which is asked.",
 "In context give units (P1 nov2021 5(b): 'units essential', 50 mph) and reject impossible values (negative lengths) in words.",
 "For a given answer ('show that A = …') show at least one line between the set-up and the printed result (P1 jun2026 6(a)).",
 "Inequalities with 'or' are written as two separate inequalities (k < −4 or k > 0), never as −4 > k > 0."
],
"reasoning_checks": [
 {"question": "y = x⁴ − 4x³ has dy/dx = 4x³ − 12x² = 4x²(x − 3). Classify the stationary points at x = 0 and x = 3.", "answer": "d²y/dx² = 12x² − 24x. At x = 3 it is 108 − 72 = 36 > 0: minimum at (3, −27). At x = 0 it is 0, so the test fails. Check the gradient either side: at x = −1, 4(1)(−4) = −16 < 0; at x = 1, 4(1)(−2) = −8 < 0. Negative on both sides, so (0, 0) is a stationary point of inflection, not a turning point."},
 {"question": "The open tank in P1 jun2026 6 has A = x² + 16/x for x > 0, with a stationary point at x = 2. Without the second derivative, explain why it must be a minimum.", "answer": "As x → 0⁺, 16/x grows without bound, and as x → ∞, x² grows without bound, so A is large at both ends. A continuous function on x > 0 that is large at both ends with only one stationary point must have its least value there: A(2) = 4 + 8 = 12."},
 {"question": "v = 6t − t² (m s⁻¹). A student says the maximum speed is when v = 0. What is wrong, and what is the maximum velocity?", "answer": "v = 0 at t = 0 and t = 6: those are the moments of rest, not of greatest speed. Velocity is greatest where its rate of change is zero: dv/dt = 6 − 2t = 0 at t = 3, giving v = 9 m s⁻¹."}
]
})
