from common import *


def M(id, area, wrong, correct, reasoning, q, a, refs, beyond=None):
    d = {"id": id, "area": area, "wrong_idea": wrong, "correct_idea": correct, "reasoning": reasoning,
         "test": {"question": q, "answer": a}, "refs": rs(*refs)}
    if beyond:
        d["beyond_AS"] = beyond
    return d


def misconceptions():
    X = []
    # ---------------- proof and logic
    X.append(M("examples-prove", "proof", "Checking several numbers proves a general statement.",
               "Examples can only disprove a 'for all' statement (one counter-example); proving it needs a general argument.",
               ["Premise (logic): 'for every integer n, P(n)' asserts infinitely many facts.", "Checking n = 1, 2, 3 establishes three of them and says nothing about n = 4 or n = 10¹⁰.", "Famous case: n² + n + 41 is prime for n = 0 to 39 (Euler, 1772) but n = 40 gives 1681 = 41².", "So only algebra with a general n (covering all values at once) can prove the claim."],
               "n² − n + 41 is prime for n = 1, 2, 3, 4, 5. Is it prime for every positive integer n?", "No: n = 41 gives 41² − 41 + 41 = 1681 = 41², not prime.",
               ["1/jun2018/5", "1/jun2019/5(b)", "1/jun2023/7(a)(ii)"]))
    X.append(M("one-way-implication", "proof", "If P implies Q then Q implies P (treating ⇒ as ⇔); each connective symbol is used once across a set of questions.",
               "P ⇒ Q and Q ⇒ P are separate claims; each must be checked. Use ⇔ only when both hold. Symbols may be reused.",
               ["Definition: P ⇒ Q means whenever P is true, Q is true.", "Example: y = 3x⁵ − 4x² + 12x ⇒ dy/dx = 15x⁴ − 8x + 12, but dy/dx = 15x⁴ − 8x + 12 only gives y up to a constant, so the converse fails.", "ln y < 0 ⇒ y < 1, but y = −1 satisfies y < 1 while ln(−1) is undefined: converse fails."],
               "P: x² = 9. Q: x = 3. Which of P ⇒ Q, Q ⇒ P, P ⇔ Q is true?", "Q ⇒ P only (x = 3 gives x² = 9; but x² = 9 also allows x = −3).",
               ["2/jun2018/3(i)", "2/jun2018/3(ii)", "2/jun2018/3(iii)"]))
    X.append(M("recurring-irrational", "proof", "Recurring decimals are irrational; every square root is irrational.",
               "A recurring decimal is rational. √n is irrational unless n is a perfect square.",
               ["Definition: rational = p/q with integers p, q (q ≠ 0).", "x = 0.333... gives 10x − x = 3, so x = 1/3: rational. Any recurring decimal can be cleared the same way.", "√9 = 3 = 3/1: rational. Only non-square integers have irrational square roots (⚠ the proof that √2 is irrational is by contradiction, an A-level Year 2 method)."],
               "Is 0.272727... rational? Is √49 + √2 rational?", "0.2727... = 27/99 = 3/11, rational. √49 + √2 = 7 + √2, irrational (rational + irrational).",
               ["2/jun2022/3"]))
    X.append(M("assume-the-result", "proof", "A proof may start from what is to be proved (e.g. assume the diagonals bisect, then show consistency).",
               "Start from what is given and known; reach the claim. Working from the result proves nothing unless every step reverses.",
               ["A false statement can imply a true one: from 1 = −1, squaring gives 1 = 1 (true).", "So reaching a true statement from the claim does not make the claim true."],
               "Is this a proof that x² + 4 ≥ 4x? 'x² + 4 ≥ 4x ⇒ x² − 4x + 4 ≥ 0 ⇒ (x − 2)² ≥ 0, true.'", "Only if the steps are reversed and stated: start from (x − 2)² ≥ 0 (a square is never negative), expand, add 4x. As written it argues backwards.",
               ["1/jun2018/7(b)", "1/jun2025/4(a)"]))
    X.append(M("bisect-perpendicular", "vectors", "'Bisect' means 'cut at right angles'; equal lengths alone show diagonals meet at midpoints.",
               "To bisect is to cut into two equal parts. Diagonals of a parallelogram bisect each other (meet at each other's midpoint); they are perpendicular only in a rhombus.",
               ["Definition: bisect = divide into two equal parts.", "In parallelogram OABC with OA = a, OC = c: OB = a + c, and the midpoint of AC has position a + ½(c − a) = ½(a + c) = ½OB, which is the midpoint of OB too."],
               "Square ABCD vs non-square rectangle: in which do the diagonals bisect each other, and in which are they perpendicular?", "They bisect each other in both; they are perpendicular only in the square.",
               ["1/jun2018/7(b)"]))
    X.append(M("vector-sum-collinear", "vectors", "Writing AQ + QC = AC shows Q lies on AC.",
               "AQ + QC = AC is true for ANY point Q (triangle law). Collinearity needs AQ = kAC and a shared point.",
               ["Triangle law of vector addition (definition): AQ + QC = AC for any three points.", "So the equation carries no information about Q.", "Parallel: AQ = kAC; common point A; together they put Q on line AC."],
               "A = (0, 0), C = (4, 8), Q = (1, 2). Show Q lies on AC.", "AQ = i + 2j, AC = 4i + 8j = 4AQ, so AQ ∥ AC, and they share A, so Q lies on AC.",
               ["1/jun2023/2(a)(i)", "1/jun2025/7(b)"]))
    X.append(M("vector-vs-length", "vectors", "A vector and its length are interchangeable; a position vector is the same as a displacement vector; AD = a + d.",
               "A vector has direction; its magnitude |v| is a number. A position vector is from O; a displacement AB = b − a.",
               ["Definition: OA = a, OD = d. Route A → O → D: AD = AO + OD = −a + d = d − a, not a + d.", "A ratio of lengths uses |v|; a ratio of vectors is only defined when they are parallel."],
               "A has position vector 2i + j, D has 5i + 5j. Find AD and |AD|.", "AD = 3i + 4j; |AD| = √(9 + 16) = 5.",
               ["1/jun2023/2(a)(ii)", "1/jun2024/2(a)", "2/jun2019/5(b)"]))
    X.append(M("direction-angle", "vectors", "The 'direction' of a vector can be given as any angle.",
               "Direction is conventionally the angle measured anticlockwise from the positive x-axis (OCR convention in these schemes).",
               ["Convention: angle θ with tan θ = y/x, placed in the right quadrant, measured anticlockwise from +x.", "The vector −3i + 3j lies in the second quadrant, so θ = 180° − 45° = 135°, not −45°."],
               "Give the direction of −3i + 3j.", "135° (anticlockwise from the positive x-axis).",
               ["1/jun2023/2(b)"]))
    # ---------------- algebra
    X.append(M("factor-vs-root", "algebra", "Factors and roots are the same thing; the roots of f(x) = 0 are the factors of f(x).",
               "A factor is an expression (x − 2); a root is a number (2). (x − a) is a factor iff f(a) = 0.",
               ["Definition: (x − a) is a factor if f(x) = (x − a)q(x).", "Then f(a) = 0 × q(a) = 0, so a is a root (factor theorem).", "So 'factors' asks for brackets, 'solutions/roots' for numbers; and (2x + 1) corresponds to the root −1/2, not 2x + 1 = 'x = 2'."],
               "f(x) = 2x² − x − 1. Give its factors and the roots of f(x) = 0.", "Factors (2x + 1) and (x − 1); roots x = −1/2 and x = 1.",
               ["1/jun2022/2(b)", "2/jun2025/4(c)"]))
    X.append(M("discriminant-cubic", "algebra", "b² − 4ac decides the number of roots of a cubic.",
               "The discriminant b² − 4ac is defined for quadratics. For a cubic, factorise first and apply it to the quadratic factor.",
               ["Derivation: completing the square, ax² + bx + c = a[(x + b/2a)² − (b² − 4ac)/4a²], so the sign of b² − 4ac decides whether the bracket can be zero. That argument uses the quadratic form only.", "A cubic always has at least one real root (its values run from −∞ to +∞)."],
               "How many real roots has (x − 1)(x² + 2x + 5) = 0?", "One: x = 1; the quadratic has 4 − 20 = −16 < 0.",
               ["1/jun2019/4(b)"]))
    X.append(M("hidden-quadratic", "algebra", "Every exponential equation is solved by taking logs immediately.",
               "If the equation has terms in a^(2x) and a^x, it is a quadratic in u = a^x: solve for u first, then take logs.",
               ["a^(2x) = (a^x)² (index law).", "Taking logs of a sum does not separate the terms: log(A + B) ≠ log A + log B.", "So 3^(2x) − 4·3^x + 3 = 0 is u² − 4u + 3 = 0."],
               "Solve 2^(2x) − 6·2^x + 8 = 0.", "u = 2^x: u² − 6u + 8 = 0, (u − 2)(u − 4) = 0, u = 2 or 4, so x = 1 or x = 2.",
               ["1/jun2019/7(c)"]))
    X.append(M("no-cube-root-negative", "algebra", "Negative numbers have no cube root.",
               "Every real number has exactly one real cube root; the cube root of a negative is negative.",
               ["(−2)³ = −8, so ∛(−8) = −2.", "Square roots fail for negatives because a square is never negative; cubes keep the sign."],
               "Solve x⁶ + 7x³ − 8 = 0.", "u = x³: u² + 7u − 8 = 0, (u + 8)(u − 1) = 0, x³ = −8 or 1, so x = −2 or x = 1.",
               ["1/jun2023/6(a)", "1/jun2025/1(b)"]))
    X.append(M("cancel-terms", "algebra", "Terms can be cancelled across a fraction (e.g. (a + b)/a = b), or a fraction simplified by dividing term by term in the denominator.",
               "Only common FACTORS of the whole numerator and whole denominator cancel.",
               ["(a + b)/a = a/a + b/a = 1 + b/a (splitting the numerator is valid).", "But a/(a + b) ≠ a/a + a/b: test a = b = 1: 1/2 ≠ 2.", "So factorise first, then cancel a factor present in every term."],
               "Simplify (x² − 4)/(x² + 2x).", "(x − 2)(x + 2)/(x(x + 2)) = (x − 2)/x.",
               ["1/nov2020/3(b)", "1/jun2024/9"]))
    X.append(M("square-of-sum", "algebra", "(a + b)² = a² + b².",
               "(a + b)² = a² + 2ab + b².",
               ["(a + b)² = (a + b)(a + b) = a² + ab + ba + b².", "Test a = b = 1: 4 ≠ 2."],
               "Expand (√3 + 2)².", "3 + 4√3 + 4 = 7 + 4√3.",
               ["2/jun2022/2"]))
    X.append(M("not-equal-to-common", "algebra", "Expressions can be set equal because they relate to the same quantity, even when they are not equal (P1 Nov 2020 7).",
               "Only quantities that are actually equal can be equated; state the reason they are equal (same point, same gradient, same area).",
               ["An equation is a claim of equality; equating two different quantities creates a false equation, so its solution means nothing."],
               "A line has gradient 3 and a curve has dy/dx = 2x. Where is the curve parallel to the line, and why may you equate them?", "Parallel means equal gradients: 2x = 3, so x = 1.5. Equating is valid because 'parallel' is defined by equal gradient.",
               ["1/nov2020/7"]))
    X.append(M("sf-dp", "presentation", "Significant figures and decimal places are interchangeable.",
               "s.f. count from the first non-zero digit; d.p. count after the decimal point.",
               ["0.004728: 3 s.f. → 0.00473; 3 d.p. → 0.005.", "352.71: 3 s.f. → 353; 1 d.p. → 352.7."],
               "Write 0.06349 to 2 s.f. and to 2 d.p.", "2 s.f.: 0.063; 2 d.p.: 0.06.",
               ["2/nov2020/1(a)", "2/nov2020/1(b)"]))
    X.append(M("decimal-is-exact", "presentation", "A calculator decimal is an exact value.",
               "Exact means unrounded: surds, fractions, π, e, ln forms. A decimal is exact only if it terminates (0.25).",
               ["Spec 2d 'Exact': the answer to ln x = 2 is e², not 7.389056.", "√5/3 = 0.745355..., any decimal you write is rounded."],
               "cos θ = 2/3, θ acute. Find sin θ exactly.", "sin θ = √(1 − 4/9) = √5/3.",
               ["2/jun2022/7(b)"]))
    # ---------------- logarithms and exponentials
    X.append(M("log-laws", "logarithms", "log(a + b) = log a + log b; log(a − b) = log a − log b; log(ab) = b log a; the product and sum laws are confused.",
               "log(ab) = log a + log b; log(a/b) = log a − log b; log(aⁿ) = n log a. There is no law for log(a + b) or log(a − b).",
               ["Definition: logₐx = y means aʸ = x.", "If a^p = x and a^q = y then xy = a^(p+q), so log(xy) = p + q = log x + log y: the product law comes from adding indices.", "No index law turns a^p + a^q into a single power, so log(x + y) has no simplification. Test: log₁₀(10 + 10) = 1.301 but log 10 + log 10 = 2."],
               "Solve log₂(x + 2) − log₂x = 3.", "log₂((x + 2)/x) = 3, so (x + 2)/x = 8, x + 2 = 8x, x = 2/7.",
               ["1/jun2022/6(b)(i)", "1/jun2024/1", "1/jun2025/6(a)", "2/jun2019/8(a)", "2/jun2022/6(b)", "2/jun2022/6(c)", "2/jun2023/5(b)", "2/jun2024/5(a)", "2/jun2025/8(b)"]))
    X.append(M("log-negative", "logarithms", "log₂x cannot be negative, so negative values of log₂x are rejected.",
               "log₂x can be any real number; it is x (the argument) that must be positive.",
               ["log₂(1/4) = −2 because 2⁻² = 1/4.", "The domain restriction is x > 0 because 2ʸ > 0 for every y."],
               "Solve (log₂x)² − log₂x − 2 = 0.", "u = log₂x: (u − 2)(u + 1) = 0, so log₂x = 2 or −1, x = 4 or x = 1/2 (both valid, both positive).",
               ["2/jun2019/8(b)"]))
    X.append(M("diff-exp", "calculus", "d/dx e^(kx) = kx e^(kx) or e^(kx) (other rules applied).",
               "d/dx e^(kx) = k e^(kx).",
               ["Established result: d/dx eˣ = eˣ (this property defines e).", "e^(kx) is a stretch of eˣ by factor 1/k parallel to the x-axis, which multiplies every gradient by k (⚠ at A-level Year 2 this is the chain rule)."],
               "Find the gradient of y = 5e^(−2x) at x = 0.", "dy/dx = −10e^(−2x); at x = 0, −10.",
               ["1/jun2019/7(a)", "2/jun2024/5(a)"]))
    # ---------------- trig
    X.append(M("tan-symmetry", "trigonometry", "tan has the same symmetry as sine (θ and 180° − θ).",
               "tan θ repeats every 180°: solutions are θ and θ + 180°.",
               ["tan θ = sin θ/cos θ. Replacing θ by θ + 180° changes the sign of both sin and cos, so the ratio is unchanged.", "180° − θ keeps sin but negates cos, so tan(180° − θ) = −tan θ."],
               "Solve tan x = −1 for 0° ≤ x < 360°.", "x = 135° and 315°.",
               ["1/jun2018/3(ii)"]))
    X.append(M("negative-sine", "trigonometry", "A negative value of sin is impossible.",
               "sin θ takes every value in [−1, 1]; negative for 180° < θ < 360°. Only values outside [−1, 1] are impossible.",
               ["sin θ is the y-coordinate of the point at angle θ on the unit circle, which ranges from −1 to 1."],
               "Solve sin x = −0.5 for 0° ≤ x < 360°; and say why sin x = −3 has none.", "x = 210°, 330°. sin x = −3 is impossible because −1 ≤ sin x ≤ 1.",
               ["1/jun2019/3(b)"]))
    X.append(M("pythagorean-misquoted", "trigonometry", "Pythagorean identity misquoted (e.g. sin²x − cos²x = 1, or sin x + cos x = 1).",
               "sin²θ + cos²θ ≡ 1.",
               ["Point at angle θ on the unit circle: (cos θ, sin θ). Its distance from O is 1, so by Pythagoras cos²θ + sin²θ = 1."],
               "Check sin x + cos x = 1 at x = 45°.", "√2/2 + √2/2 = √2 ≈ 1.414 ≠ 1, but sin²45° + cos²45° = 1/2 + 1/2 = 1.",
               ["1/jun2025/4(a)"]))
    X.append(M("cos-linear", "trigonometry", "cos(A + B) = cos A + cos B; cos(ab) = a cos b.",
               "cos is not linear: no rule distributes it over a sum or pulls out a factor.",
               ["Test: cos(60° + 60°) = cos 120° = −0.5, but cos 60° + cos 60° = 1.", "Test: cos(2 × 60°) = −0.5 but 2 cos 60° = 1. (⚠ The correct addition formula cos(A + B) = cos A cos B − sin A sin B is A-level Year 2.)"],
               "Is cos 2x = 2 cos x? Test x = 0.", "No: cos 0 = 1 but 2 cos 0 = 2.",
               ["2/jun2023/3(b)", "2/jun2024/7(a)(ii)", "2/jun2024/7(b)"]))
    X.append(M("sine-rule-unique", "trigonometry", "The sine rule always gives a unique angle.",
               "sin C = k has two angles in (0°, 180°): C and 180° − C. Both may give a triangle (the ambiguous case).",
               ["sin(180° − C) = sin C (symmetry).", "The second angle is valid if it plus the known angle is less than 180°."],
               "a = 5 opposite A = 30°, b = 8. Find B.", "sin B = 8 sin 30°/5 = 0.8, B = 53.1° or 126.9° (both valid: 126.9 + 30 < 180).",
               ["2/jun2018/1(i)"]))
    # ---------------- graphs and calculus
    X.append(M("increasing-derivative", "calculus", "Not knowing that 'increasing' means dy/dx > 0 (or reading increasing from y-values).",
               "f is increasing on an interval where f′(x) > 0 (spec 1.07o; OCR accepts ≥ 0 in places).",
               ["The derivative is the gradient; positive gradient means y rises as x rises."],
               "For which x is y = x³ − 12x increasing?", "dy/dx = 3x² − 12 > 0 when x² > 4: x < −2 or x > 2.",
               ["1/jun2018/4(a)(ii)"]))
    X.append(M("integrate-constant-root", "calculus", "Integrating a constant gives 0 or the constant; √x integrates to something like 1/(2√x).",
               "∫k dx = kx + c; ∫x^n dx = x^(n+1)/(n + 1) + c (n ≠ −1), with √x = x^(1/2).",
               ["Integration reverses differentiation: d/dx(kx) = k, so ∫k dx = kx + c.", "d/dx(x^(3/2)/(3/2)) = x^(1/2), so ∫√x dx = (2/3)x^(3/2) + c."],
               "Find ∫(4 + 3√x) dx.", "4x + 2x^(3/2) + c.",
               ["1/jun2018/4(b)"]))
    X.append(M("tangent-normal", "calculus", "The normal has the same gradient as the tangent; at a turning point the normal is horizontal.",
               "Normal gradient = −1/(tangent gradient). At a turning point the tangent is horizontal and the normal is vertical (x = constant).",
               ["Perpendicular lines with gradients m₁, m₂ satisfy m₁m₂ = −1 (rotating a direction (1, m) by 90° gives (−m, 1), gradient −1/m)."],
               "y = x² has a turning point at (0, 0). Give the equation of the normal there.", "x = 0.",
               ["1/jun2019/7(b)", "2/jun2019/2(c)"]))
    X.append(M("perpendicular-gradient", "coordinate geometry", "Perpendicular gradient is the negative (or the reciprocal) of the gradient.",
               "Perpendicular gradient is the negative reciprocal: −1/m.",
               ["Same reason as the normal: m₁m₂ = −1."],
               "Give the gradient perpendicular to 2x + 3y = 6.", "Line gradient −2/3, so perpendicular gradient 3/2.",
               ["1/nov2020/2(b)"]))
    X.append(M("curve-vs-tangent", "calculus", "The derivative expression is the equation of the tangent; or the curve can be replaced by a straight line through a point.",
               "The tangent at x = a is the line y − f(a) = f′(a)(x − a): f′(a) is just its gradient, a number.",
               ["dy/dx is a function giving the gradient at each x; a tangent is one line, touching at one point."],
               "Find the tangent to y = x³ at x = 2.", "Gradient 3(2)² = 12, point (2, 8): y − 8 = 12(x − 2), so y = 12x − 16.",
               ["1/jun2022/5(a)", "2/jun2022/8(b)"]))
    X.append(M("area-by-differentiating", "calculus", "Area is found by substituting limits into y, or by differentiating.",
               "Area under y = f(x) from a to b is ∫ₐᵇ f(x) dx = F(b) − F(a), with F an antiderivative.",
               ["Fundamental theorem of calculus (established result, spec 1.08a): the area function A(x) has A′(x) = f(x), so A is an antiderivative of f."],
               "Find the area under y = 3x² from x = 1 to x = 2.", "[x³] from 1 to 2 = 8 − 1 = 7.",
               ["1/jun2022/5(b)", "2/jun2018/8"]))
    X.append(M("negative-area", "calculus", "Integrals below the axis count as positive area automatically; distance equals the integral of velocity even when direction changes.",
               "A definite integral counts area below the axis as negative. Split at roots (or at v = 0) and add magnitudes.",
               ["The integral sums f(x)δx; where f < 0 each strip contributes negatively.", "Test: ∫ from −1 to 1 of x dx = 0, though the total area between y = x and the x-axis is ½ + ½ = 1."],
               "Find the area between y = x² − 1 and the x-axis from x = 0 to x = 2.", "∫₀¹ = −2/3 (below), ∫₁² = 4/3; area = 2/3 + 4/3 = 2.",
               ["2/jun2019/7", "2/jun2022/11(c)", "2/jun2023/10(c)", "2/nov2020/10(c)"]))
    X.append(M("second-derivative-zero", "calculus", "To classify a stationary point, set d²y/dx² = 0.",
               "Find stationary points from dy/dx = 0; then evaluate d²y/dx² there: > 0 minimum, < 0 maximum (= 0: test fails, use another method).",
               ["d²y/dx² is the rate of change of the gradient. At a minimum the gradient goes from negative to positive, so it is increasing: d²y/dx² > 0 (if non-zero)."],
               "Classify the stationary point of y = x² − 6x.", "dy/dx = 2x − 6 = 0 at x = 3; d²y/dx² = 2 > 0, so minimum (3, −9).",
               ["1/jun2024/5(b)"]))
    X.append(M("fdoubleprime-gradient", "calculus", "The value of f″ is confused with the gradient of the graph of f″ (or of f).",
               "f″(x) is a value; the gradient of y = f″(x) is f‴(x). For a quadratic f, f″ is a constant, so the graph of f″ is horizontal: gradient 0.",
               ["f(x) = ax² + bx + c gives f′ = 2ax + b and f″ = 2a, a constant function."],
               "f(x) = 3x² − x. What is the gradient of y = f″(x)?", "f″(x) = 6, a horizontal line: gradient 0.",
               ["1/jun2023/3(b)"]))
    X.append(M("gradient-before-minimum", "calculus", "The gradient is positive (or the derivative graph lies above the axis) before a minimum.",
               "Before a minimum the curve falls, so the gradient is negative; after it, positive; the derivative crosses zero at the minimum.",
               ["Gradient sign = direction of travel of y as x increases."],
               "y = (x − 2)². Sketch dy/dx.", "dy/dx = 2x − 4: a straight line, negative for x < 2, zero at x = 2, positive after.",
               ["1/jun2023/3(a)"]))
    X.append(M("rate-vs-value", "calculus", "A rate of change is the same as the value of the function.",
               "Rate of change of y with respect to t is dy/dt, a gradient, not y.",
               ["Example: m = 150e^(2t) has dm/dt = 300e^(2t) = 2m: the rate depends on m but is not m."],
               "T = 20 + 60e^(−0.1t). Find the rate of change of T at t = 0.", "dT/dt = −6e^(−0.1t); at t = 0, −6 °C per unit time (T itself is 80).",
               ["2/jun2018/6(iii)"]))
    X.append(M("stretch-vs-translation", "graphs", "A change to the constant multiplying f is a translation; 'stretch' and 'translation' are interchangeable.",
               "y = af(x) is a stretch parallel to the y-axis, scale factor a; y = f(x) + a is a translation by (0, a).",
               ["af(x) multiplies every y-value by a: distances from the x-axis scale. f(x) + a adds a: every point moves the same amount."],
               "Describe the transformation from y = 1/x to y = 4/x, and to y = 1/x + 4.", "Stretch parallel to the y-axis, scale factor 4; translation by vector (0, 4).",
               ["2/jun2018/2(ii)"]))
    X.append(M("region-x-interval", "graphs", "A region is described by its x-interval alone.",
               "A region bounded by curves is described by an inequality for each boundary (y ≤ ..., y ≥ ..., x ≥ ...).",
               ["Each boundary curve splits the plane in two; the region is the intersection of the chosen sides."],
               "Describe the region inside the triangle with vertices (0, 0), (2, 0), (0, 2), including its boundary.", "x ≥ 0, y ≥ 0, x + y ≤ 2.",
               ["2/jun2024/1(b)"]))
    X.append(M("gradient-inverted", "coordinate geometry", "Gradient = change in x / change in y.",
               "Gradient = change in y / change in x (rise over run).",
               ["Definition: the gradient of y = mx + c is m, the increase in y per unit increase in x."],
               "Gradient through (1, 2) and (3, 10)?", "(10 − 2)/(3 − 1) = 4.",
               ["2/jun2023/6(d)"]))
    X.append(M("circle-general-form", "coordinate geometry", "The coefficients in x² + y² + ax + by + c = 0 are the centre and radius; r and r² are confused.",
               "Complete the square: (x + a/2)² + (y + b/2)² = a²/4 + b²/4 − c, so centre (−a/2, −b/2), radius √(a²/4 + b²/4 − c).",
               ["Definition: the circle centre (p, q), radius r is (x − p)² + (y − q)² = r² (Pythagoras for every point on it)."],
               "Find the centre and radius of x² + y² − 6x + 4y − 12 = 0.", "(x − 3)² + (y + 2)² = 25: centre (3, −2), radius 5.",
               ["1/jun2018/8", "1/jun2025/3(b)"]))
    # ---------------- statistics
    X.append(M("sig-level-vs-p", "hypothesis testing", "The significance level is the value of p, or the probability that H₀ is true.",
               "p is the population proportion in H₀; the significance level is the probability of rejecting H₀ when it is true (the threshold for the tail probability).",
               ["The test computes P(result at least this extreme | H₀ true) and compares it with the level."],
               "In 'H₀: p = 0.3, 5% level', what is 0.3 and what is 0.05?", "0.3 is the assumed population proportion; 0.05 is the threshold for the tail probability (probability of wrongly rejecting a true H₀).",
               ["1/jun2018/12", "1/jun2019/11(b)"]))
    X.append(M("point-probability", "hypothesis testing", "A test compares P(X = x) with the significance level.",
               "Use the tail P(X ≥ x) or P(X ≤ x): the probability of a result at least as extreme as observed.",
               ["With n = 100, every single value has small probability (P(X = 30) for B(100, 0.3) ≈ 0.087), so point probabilities would make even the most typical result look unusual."],
               "X ~ B(20, 0.25), observed x = 9, H₁: p > 0.25. Which probability do you compare with 5%?", "P(X ≥ 9) = 1 − P(X ≤ 8) = 0.0409.",
               ["1/jun2023/11(a)", "1/nov2020/10(a)"]))
    X.append(M("not-reject-proves", "hypothesis testing", "Not rejecting H₀ proves H₀ is true.",
               "Not rejecting H₀ means there is insufficient evidence for H₁; H₀ is not shown to be true.",
               ["A test only measures how surprising the data would be if H₀ were true. Unsurprising data are compatible with H₀ and also with values near it."],
               "A test of H₀: p = 0.4 does not reject H₀. May you conclude p = 0.4?", "No: conclude 'there is insufficient evidence to suggest that p has [changed/increased]'.",
               ["1/jun2023/11(b)", "1/jun2025/12(b)"]))
    X.append(M("vocab-not-process", "hypothesis testing", "Knowing the test vocabulary is enough without understanding the process.",
               "The process: hypotheses about a population parameter → distribution under H₀ → tail probability of the observed result → compare with level → decision about H₀ → conclusion in context, non-definite.",
               ["Each stage has its own mark in the schemes (B1 B1 M1 A1 A1 M1 A1 pattern, e.g. P1 June 2018 12)."],
               "List, in order, what a full binomial test answer contains.", "H₀/H₁ with p defined; X ~ B(n, p₀); tail probability; comparison; reject/do not reject H₀; conclusion in context with 'evidence to suggest'.",
               ["1/jun2022/9(b)"]))
    X.append(M("binomial-dist-vs-expansion", "statistics", "The binomial distribution and the binomial expansion are unrelated (or the expansion is 'the binomial theorem' as an answer to 'state the distribution').",
               "The probabilities of B(n, p) are the terms of the expansion of (q + p)ⁿ with q = 1 − p; they sum to (q + p)ⁿ = 1.",
               ["Each term ⁿCₓ pˣ qⁿ⁻ˣ counts the ⁿCₓ orders of x successes, each with probability pˣqⁿ⁻ˣ.", "So a + b = 1 is the condition for the terms of (a + b)ⁿ to be probabilities."],
               "Which expansion's terms give P(X = x) for X ~ B(4, 0.3)?", "(0.7 + 0.3)⁴; e.g. P(X = 1) = 4(0.3)(0.7)³ = 0.4116.",
               ["1/jun2022/9(a)(i)", "1/jun2022/9(a)(ii)", "1/jun2023/11(c)(i)", "1/jun2024/4(b)(i)"]))
    X.append(M("independent-probabilities", "statistics", "Probabilities are independent; or built-in binomial conditions (two outcomes, fixed n) are assumptions to state.",
               "Events (outcomes of trials) are independent; the conditions to state are independence of trials and constant probability, in context.",
               ["Independence of events A and B: P(A and B) = P(A)P(B). A probability is a number; 'a number is independent' is meaningless."],
               "State a condition for X, the number of left-handed people in a random sample of 20, to be binomial.", "Whether one person is left-handed is independent of whether another is.",
               ["1/jun2019/11(a)"]))
    X.append(M("total-vs-each", "probability", "'A total of one goal in three matches' means one goal in each match.",
               "A total of 1 means one match has 1 goal and the other two have 0, in any of 3 orders.",
               ["Event = union of (1, 0, 0), (0, 1, 0), (0, 0, 1)."],
               "P(goal) per match: P(0) = 0.5, P(1) = 0.3, P(2+) = 0.2. P(total of 1 goal in 2 matches)?", "2 × 0.3 × 0.5 = 0.3.",
               ["1/jun2022/11(a)(i)"]))
    X.append(M("number-vs-proportion", "statistics (LDS)", "Counts and proportions are interchangeable; a larger number means a larger proportion; equal percentage increases mean equal proportions; an absolute change equals a change in proportion.",
               "Proportion = count ÷ total. Compare proportions between places of different sizes; use counts for capacity. Percentage increase compares a group with its own past, not with the population.",
               ["Example: LA A 30,000 of 300,000 (10%); LA B 20,000 of 100,000 (20%): A has more people, B a larger proportion.", "Two groups both rising 10% keep their ratio, but each's share of the whole depends on other groups too."],
               "Group X rises from 1,000 to 1,100 and the total from 10,000 to 12,000. Did X's proportion rise?", "No: 10% → 9.17%.",
               ["1/jun2018/13(iii)", "1/jun2019/10(a)", "1/jun2019/10(b)", "1/jun2023/12(b)", "1/jun2024/12(a)", "1/jun2024/12(b)", "1/jun2025/10(a)"]))
    X.append(M("cohort", "statistics (LDS)", "A cross-sectional age band (e.g. 20–65 in two censuses) is a fixed cohort of the same people.",
               "Only bands shifted by the gap between censuses (8–9 in 2001 → 18–19 in 2011) follow the same people.",
               ["Ten years later everyone is ten years older; the 20–65 band in 2011 has lost those then aged 56–65 in 2001 and gained those then aged 10–19."],
               "Which 2011 band contains the people aged 30–34 in 2001?", "40–44.",
               ["1/jun2022/10(d)"]))
    X.append(M("age-band-birthday", "statistics", "An age group like '20–29' stops at exactly 29 (or ends at 29.0).",
               "Ages are recorded at last birthday, so 20–29 includes everyone from 20 up to (but not including) 30: class boundaries 20 and 30.",
               ["Someone aged 29 years 11 months is recorded as 29."],
               "What are the class boundaries for ages 10–19?", "10 and 20 (width 10).",
               ["1/jun2019/8(a)"]))
    X.append(M("lds-regions", "statistics (LDS)", "Misunderstanding the regional structure of the Large Data Set.",
               "The census LDS lists local authorities within regions; London LAs were excluded from some tables (P1 Nov 2020 9(a)); each figure is a count of residents of that LA.",
               ["So a table of 'largest decreases' drawn from the LDS can omit LAs (such as London ones) that are not in that data."],
               "Why might the 10 LAs with the largest drop in car use in a table from the LDS not be the 10 largest in England?", "The data exclude some LAs (e.g. London), which could have larger drops.",
               ["1/jun2025/10(d)"]))
    X.append(M("inverse-proportion", "statistics", "Negative correlation means inverse proportion.",
               "Negative correlation: as one variable increases the other tends to decrease. Inverse proportion is the exact law y = k/x.",
               ["y = 10 − x has perfect negative correlation but is not inverse proportion (xy is not constant)."],
               "Data (1, 9), (2, 8), (3, 7). Negative correlation? Inverse proportion?", "Yes; no (xy = 9, 16, 21 not constant).",
               ["1/jun2022/8(a)"]))
    X.append(M("correlation-causation", "statistics", "Correlation shows that one variable causes the other; or the same people cannot be causally linked.",
               "Correlation is association; causation needs a mechanism or experiment. A third factor can drive both.",
               ["Ice-cream sales and sunburn correlate because sunny weather increases both."],
               "Towns with more hospitals have more deaths. Does building hospitals cause deaths?", "No: larger populations have both more hospitals and more deaths (third factor: population).",
               ["1/jun2025/9(b)"]))
    X.append(M("bivariate-outlier", "statistics", "A bivariate outlier must be an outlier in at least one of the variables.",
               "A point can lie inside both variables' ranges yet far from the pattern: an outlier relative to the relationship.",
               ["E.g. in data where y ≈ 2x, the point (5, 3) has ordinary x and ordinary y but is far from the line."],
               "Points: (1, 2), (2, 4), (3, 6), (4, 8), (5, 3), (6, 12). Is (5, 3) an outlier in x alone? In y alone? In the pattern?", "Not in x; not in y (values range 2-12); yes in the pattern (expected y ≈ 10).",
               ["1/jun2025/9(e)"]))
    X.append(M("freq-density-scale", "statistics", "A histogram can be read using frequency density values when no scale is given, or bar height is frequency.",
               "In a histogram, frequency is proportional to AREA. With no scale, use one known class to find the area-to-frequency factor.",
               ["Frequency density = frequency ÷ class width, so frequency = density × width = area (× a constant if no scale)."],
               "A bar of width 10 and height 3 cm represents 60 people. How many does a bar of width 5 and height 4 cm represent?", "Area 30 ↔ 60, so 2 per unit area; area 20 ↔ 40 people.",
               ["1/jun2023/10(a)"]))
    X.append(M("grouped-mean-unweighted", "statistics", "A grouped mean is the mean of the midpoints.",
               "Grouped mean = Σ f × midpoint ÷ Σ f (each midpoint weighted by its frequency).",
               ["Each value in a class is approximated by the midpoint; there are f such values."],
               "Classes 0–10 (f = 2), 10–20 (f = 8). Estimate the mean.", "(2 × 5 + 8 × 15)/10 = 130/10 = 13.",
               ["1/jun2023/10(b)(i)"]))
    X.append(M("equal-probs-less-spread", "statistics", "Equal probabilities (a fair dice) mean less spread.",
               "A uniform distribution puts as much probability at the extremes as in the middle, so it is MORE spread than one concentrated in the middle.",
               ["Fair dice: variance = E(X²) − E(X)² = 91/6 − 3.5² = 35/12 ≈ 2.92, sd ≈ 1.71."],
               "Which has larger sd: a fair dice, or scores 3 and 4 each with probability 1/2?", "Fair dice (1.71 vs 0.5).",
               ["1/jun2024/11(b)"]))
    # ---------------- mechanics
    X.append(M("scalar-equals-component", "mechanics", "A scalar force (magnitude) can be equated to one vector component.",
               "Resolve: each component equation uses components; a magnitude equals √(component² + component²).",
               ["A vector equation F₁ + F₂ = ma holds componentwise; magnitudes are not additive unless forces are parallel."],
               "Forces (3i + 4j) N and (pi − 4j) N act on a 2 kg particle with acceleration 2i m s⁻². Find p.", "i: 3 + p = 4 so p = 1; j: 4 − 4 = 0 ✓.",
               ["2/jun2018/9"]))
    X.append(M("strings-after-release", "mechanics", "After a string breaks or slackens, a particle keeps the old acceleration, moves at constant speed, or does not move under gravity; connected particles accelerate at g; tension remains after breaking.",
               "When the string breaks or goes slack, its tension becomes 0, so each particle's acceleration is recomputed from its remaining forces: a freely moving particle has acceleration g downward (if no other forces).",
               ["Newton's second law (empirical law): a = (resultant force)/m at each instant. Removing a force changes the resultant, so a changes.", "While connected by a taut string, tension acts on both, so neither has acceleration g."],
               "Particle on a smooth table pulled by a string attached to a hanging mass; the string breaks. What is the table particle's acceleration afterwards?", "0: no horizontal force, so it continues at constant speed (the hanging mass now falls with g).",
               ["2/jun2018/10(i)", "2/jun2018/10(ii)", "2/jun2022/12(c)", "2/jun2023/11(c)", "2/jun2024/10(b)"]))
    X.append(M("speed-velocity", "mechanics", "Speed and velocity are interchangeable.",
               "Velocity has direction (sign in 1D); speed is its magnitude.",
               ["u = −4 m s⁻¹ means 4 m s⁻¹ in the negative direction; speed 4."],
               "v = 3 − 2t. Find speed at t = 4.", "v = −5, speed 5 m s⁻¹.",
               ["2/jun2018/11(a)(i)"]))
    X.append(M("suvat-variable-a", "mechanics", "suvat formulae (or displacement = velocity × time) apply when acceleration varies.",
               "suvat needs constant acceleration; for a(t) or v(t) use calculus: s = ∫v dt, v = ∫a dt.",
               ["suvat is derived by integrating a constant a: v = u + at, s = ut + ½at². If a varies, that integration is invalid."],
               "v = 3t² m s⁻¹. Find displacement from t = 0 to 2.", "∫₀² 3t² dt = 8 m (suvat with 'average a' would be wrong).",
               ["2/jun2018/11(iii)", "2/jun2024/11(a)", "2/jun2025/9(c)"]))
    X.append(M("distance-top-speed", "mechanics", "Distance during acceleration = top speed × time.",
               "Under constant acceleration from u to v, distance = ½(u + v)t (area of the trapezium under the v-t graph).",
               ["Speed is below top speed for most of the interval, so v_max × t overestimates."],
               "From rest to 12 m s⁻¹ in 6 s, constant acceleration. Distance?", "½(0 + 12) × 6 = 36 m.",
               ["2/jun2023/9(c)"]))
    X.append(M("pulley-force", "mechanics", "The force on a pulley equals one tension.",
               "Both string segments pull on the pulley; with parallel strings the force is 2T.",
               ["Each segment exerts tension T on the pulley (Newton's third law); forces add as vectors."],
               "String over a pulley with both parts vertical, tension 15 N. Force on the pulley?", "30 N downward.",
               ["2/jun2022/12(b)"]))
    X.append(M("tension-same-different-strings", "mechanics", "Tension is the same in different strings.",
               "Tension is constant along ONE light string over smooth pulleys; separate strings have separate tensions.",
               ["Model: a light string transmits force unchanged; different strings have independent tensions set by N2L for each body."],
               "A (2 kg) hangs below B (3 kg) by string 2; B hangs from a ceiling by string 1, at rest. Tensions?", "String 2: 2g = 19.6 N; string 1: 5g = 49 N.",
               ["2/jun2025/11(a)"]))
    X.append(M("n2l-forces-mass-weight", "mechanics", "Newton's second law can omit opposing forces; weight and mass are the same.",
               "Resultant of ALL forces on the body = mass × acceleration; weight is mg newtons, mass is m kg.",
               ["N2L (empirical law): F_resultant = ma. Leaving out a force changes the resultant.", "Weight is a force: mass 5 kg has weight 5 × 9.8 = 49 N."],
               "A 5 kg crate is pulled up by a rope with tension 60 N. Acceleration?", "60 − 5g = 5a: 60 − 49 = 5a, a = 2.2 m s⁻².",
               ["2/nov2020/9(a)"]))
    X.append(M("improve-model-change-situation", "modelling", "Improving the model means changing the physical situation (smoother surface, stronger string).",
               "Refining the model changes the mathematical description (include air resistance, friction at the pulley, variable resistance), not the experiment.",
               ["A model's job is to predict the real situation as it is; changing the situation does not improve predictions of it."],
               "Suggest an improvement to a model of a block sliding on a 'smooth' floor that predicts too far a slide.", "Model the floor as rough: include a friction force opposing motion.",
               ["2/jun2019/11(f)"]))
    return X
