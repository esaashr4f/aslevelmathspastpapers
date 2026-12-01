from common import *
import sympy as sp

Q = []
S = 'show-dr-proof'
SW = "Show-that / detailed reasoning (DR) / proof: ER p1-jun2023 overview, 'many lost marks for insufficient working on Determine, Show that and detailed reasoning questions'; 'start from one side, work to the other, and state the conclusion clearly'. "
x, k, a, h, m, u = sp.symbols('x k a h m u', real=True)

# trig identity
assert sp.simplify(sp.tan(x) + 1 / sp.tan(x) - 1 / (sp.sin(x) * sp.cos(x))) == 0
# first principles
f = 3 * x ** 2 - x
diffq = sp.expand((f.subs(x, x + h) - f) / h)
assert sp.simplify(diffq - (6 * x + 3 * h - 1)) == 0 and sp.limit(diffq, h, 0) == 6 * x - 1
# factor theorem
p = 2 * x ** 3 - 3 * x ** 2 - 11 * x + 6
assert p.subs(x, 3) == 0 and sp.expand((x - 3) * (2 * x ** 2 + 3 * x - 2) - p) == 0 and sorted(sp.solve(p, x)) == [-2, sp.Rational(1, 2), 3]
# binomial
e = sp.expand((2 - x / 2) ** 7)
assert e.coeff(x, 3) == -70 and e.coeff(x, 2) == 168 and sp.expand((1 + 4 * x) * (2 - x / 2) ** 7).coeff(x, 3) == 602
# circle
circ = x ** 2 + sp.Symbol('y') ** 2 - 6 * x + 4 * sp.Symbol('y') - 12
Y = sp.Symbol('y')
assert circ.subs({x: 6, Y: 2}) == 0 and sp.expand(circ - ((x - 3) ** 2 + (Y + 2) ** 2 - 25)) == 0
assert sp.Rational(2 + 2, 6 - 3) == sp.Rational(4, 3) and 3 * 6 + 4 * 2 == 26
# discriminant
assert sp.expand((k * x - 1) - (x ** 2 + 3) + (x ** 2 - k * x + 4)) == 0
assert sorted(sp.solve(k ** 2 - 16, k)) == [-4, 4] and (2 ** 2 + 3, (-2) ** 2 + 3) == (7, 7)
# exponential
assert sorted(sp.solve(u ** 2 - 7 * u + 12, u)) == [3, 4] and sf(float(sp.log(3, 2)), 4) == '1.585'
# integral
assert sp.integrate(k * x ** 2 - 2 * x, (x, 1, 4)) == 21 * k - 15 and sp.solve(21 * k - 15 - 48, k) == [3]
assert sp.solve(sp.integrate(2 * x - 1, (x, 1, a)) - 6, a) == [-2, 3]
# logs
assert sp.solve(x * (x - 8) - 9, x) == [-1, 9]
# pulley
g = sp.Rational(49, 5)
assert sp.solve((3 - m) / (3 + m) - sp.Rational(1, 4), m) == [sp.Rational(9, 5)]
assert sp.Rational(9, 5) * (g + g / 4) == sp.Rational(441, 20)  # 22.05

Q.append(q('trig-identity-proof', 'exam', 2, 'P1',
  "",
  [part('(a)', "Prove that tan x + 1/tan x ≡ 1/(sin x cos x).", "LHS = sin x/cos x + cos x/sin x = (sin²x + cos²x)/(sin x cos x) = 1/(sin x cos x)", [
      ('M1', "Replace tan x by sin x/cos x", "Work from one side only; do not 'cross-multiply' both sides", "LHS = sin x/cos x + cos x/sin x"),
      ('M1', "Combine over the common denominator sin x cos x", "dep on first M1", "= (sin²x + cos²x)/(sin x cos x)"),
      ('A1', "Use sin²x + cos²x ≡ 1 to reach the RHS", "AG; the line before the final answer must be seen", "= 1/(sin x cos x) = RHS  AG")]),
   part('(b)', "State the values of x, for 0° ≤ x ≤ 180°, for which the identity is not defined.", "0°, 90°, 180°", [
      ('B1', "0°, 90°, 180°", "", "sin x cos x = 0 (and tan x undefined or zero) when x = 0°, 90°, 180°")])],
  SW + "ER p1-jun2023 1(a): 'some lacked rigour by manipulating both sides unclearly'; MS: 'A1 www; must see line before answer'.", S))

Q.append(q('first-principles', 'exam', 2, 'P2',
  "f(x) = 3x² − x.",
  [part('(a)', "Prove from first principles that f′(x) = 6x − 1.", "f′(x) = lim_{h→0} (6xh + 3h² − h)/h = lim (6x + 3h − 1) = 6x − 1", [
      ('M1', "f(x + h) = 3(x + h)² − (x + h)", "", "f(x + h) = 3(x + h)² − (x + h) = 3x² + 6xh + 3h² − x − h"),
      ('A1', "f(x + h) − f(x) = 6xh + 3h² − h", "", "f(x + h) − f(x) = 6xh + 3h² − h"),
      ('M1', "Divide by h", "", "[f(x + h) − f(x)]/h = 6x + 3h − 1 (h ≠ 0)"),
      ('A1', "Limit as h → 0 stated, giving 6x − 1", "AG; 'h = 0' substituted instead of 'h → 0' is A0", "f′(x) = lim_{h→0} (6x + 3h − 1) = 6x − 1  AG")])],
  SW + "Template first-principles: 5 real parts; the limit notation is the usual lost A1.", S))

Q.append(q('cubic-factor-theorem', 'exam', 2, 'P1',
  "f(x) = 2x³ − 3x² − 11x + 6.",
  [part('(a)', "Use the factor theorem to show that (x − 3) is a factor of f(x).", "f(3) = 0", [
      ('B1', "f(3) = 54 − 27 − 33 + 6 = 0, so (x − 3) is a factor", "Must show the substitution and a conclusion", "f(3) = 2(27) − 3(9) − 11(3) + 6 = 54 − 27 − 33 + 6 = 0, so by the factor theorem (x − 3) is a factor")]),
   part('(b)', "In this question you must show detailed reasoning. Solve the equation f(x) = 0.", "x = 3, ½, −2", [
      ('M1', "Divide or compare coefficients to find the quadratic factor", "", "f(x) = (x − 3)(2x² + ax − 2); comparing x² terms: −6 + a = −3 ⇒ a = 3"),
      ('A1', "2x² + 3x − 2", "", "f(x) = (x − 3)(2x² + 3x − 2)"),
      ('M1', "Factorise the quadratic", "Calculator roots without factorisation score 0 under DR", "2x² + 3x − 2 = (2x − 1)(x + 2)"),
      ('A1', "x = 3, ½, −2", "", "x = 3, x = ½, x = −2")])],
  SW + "ER p2-jun2024 11(b) ('poor'): 'under detailed reasoning, most did not show factorisation… using the calculator for the cubic'.", S))

Q.append(q('binomial-expansion', 'exam', 2, 'P1',
  "",
  [part('(a)', "Show that the coefficient of x³ in the expansion of (2 − ½x)⁷ is −70.", "⁷C₃ × 2⁴ × (−½)³ = 35 × 16 × (−⅛) = −70", [
      ('M1', "⁷C₃ (= 35) used", "", "The x³ term is ⁷C₃ × 2⁴ × (−½x)³"),
      ('M1', "Correct powers 2⁴ and (−½)³", "Sign of −½ must be included", "= 35 × 16 × (−⅛)x³"),
      ('A1', "−70", "AG", "= −70x³, so the coefficient is −70  AG")]),
   part('(b)', "Hence find the coefficient of x³ in the expansion of (1 + 4x)(2 − ½x)⁷.", "602", [
      ('M1', "Coefficient of x² in (2 − ½x)⁷: ⁷C₂ × 2⁵ × (−½)² = 168", "", "x² term: ⁷C₂ × 2⁵ × (−½x)² = 21 × 32 × ¼ x² = 168x²"),
      ('A1', "1 × (−70) + 4 × 168 = 602", "", "x³ terms: 1 × (−70x³) + 4x × 168x² = (−70 + 672)x³, coefficient 602")])],
  SW + "Template binomial-expansion: 'hence' structure; negative term inside the bracket is the classic sign slip.", S))

Q.append(q('circle-tangent-geometry', 'exam', 2, 'P2',
  "The circle C has equation x² + y² − 6x + 4y − 12 = 0.",
  [part('(a)', "Find the centre and radius of C.", "Centre (3, −2), radius 5", [
      ('M1', "Complete the square", "", "(x − 3)² − 9 + (y + 2)² − 4 − 12 = 0 ⇒ (x − 3)² + (y + 2)² = 25"),
      ('A1', "Centre (3, −2), radius 5", "", "Centre (3, −2), radius 5")]),
   part('(b)', "Show that the point P(6, 2) lies on C.", "36 + 4 − 36 + 8 − 12 = 0", [
      ('B1', "Substitution giving 0 with conclusion", "", "6² + 2² − 6(6) + 4(2) − 12 = 36 + 4 − 36 + 8 − 12 = 0, so P is on C")]),
   part('(c)', "Show that the tangent to C at P has equation 3x + 4y = 26.", "Radius gradient 4/3, tangent gradient −3/4, y − 2 = −¾(x − 6)", [
      ('M1', "Gradient of radius from (3, −2) to (6, 2) = 4/3", "", "Gradient of CP = (2 − (−2))/(6 − 3) = 4/3"),
      ('M1', "Tangent gradient = negative reciprocal −3/4", "Tangent ⟂ radius", "The tangent is perpendicular to the radius, so its gradient is −3/4"),
      ('A1', "y − 2 = −¾(x − 6) rearranged to 3x + 4y = 26", "AG", "y − 2 = −¾(x − 6) ⇒ 4y − 8 = −3x + 18 ⇒ 3x + 4y = 26  AG")])],
  SW + "Template circle-tangent-geometry (radius ⟂ tangent) with show-that endings.", S))

Q.append(q('line-meets-curve-discriminant', 'exam', 2, 'P1',
  "The line y = kx − 1 and the curve y = x² + 3 are given, where k is a constant.",
  [part('(a)', "Show that the x-coordinates of any points of intersection satisfy x² − kx + 4 = 0.", "x² + 3 = kx − 1", [
      ('B1', "Equate and rearrange", "AG", "x² + 3 = kx − 1 ⇒ x² − kx + 4 = 0  AG")]),
   part('(b)', "In this question you must show detailed reasoning. Find the values of k for which the line is a tangent to the curve, and the coordinates of the point of contact in each case.", "k = ±4; (2, 7) and (−2, 7)", [
      ('M1', "Tangent ⇔ repeated root ⇔ discriminant = 0", "", "The line is a tangent when the quadratic has a repeated root: b² − 4ac = 0"),
      ('A1', "k² − 16 = 0 ⇒ k = ±4", "", "(−k)² − 4(1)(4) = k² − 16 = 0 ⇒ k = 4 or k = −4"),
      ('M1', "Solve the quadratic for one k value", "", "k = 4: x² − 4x + 4 = (x − 2)² = 0 ⇒ x = 2"),
      ('A1', "(2, 7) and (−2, 7)", "", "k = 4: (2, 7). k = −4: (x + 2)² = 0 ⇒ (−2, 7)")])],
  SW + "Template line-meets-curve-discriminant: 4 real parts; DR requires the discriminant line in full.", S))

Q.append(q('exponential-equation', 'exam', 2, 'P2',
  "In this question you must show detailed reasoning.",
  [part('(a)', "Solve the equation 2^(2x) − 7 × 2ˣ + 12 = 0, giving your answers in exact form.", "x = 2 and x = log₂ 3", [
      ('M1', "Use u = 2ˣ so 2^(2x) = u²", "", "Let u = 2ˣ. Then 2^(2x) = (2ˣ)² = u², so u² − 7u + 12 = 0"),
      ('A1', "u = 3 or u = 4", "", "(u − 3)(u − 4) = 0 ⇒ u = 3 or u = 4"),
      ('M1', "Take logs to solve 2ˣ = 3", "", "2ˣ = 4 ⇒ x = 2; 2ˣ = 3 ⇒ x = log₂ 3"),
      ('A1', "x = 2, x = log₂ 3 (= ln 3/ln 2)", "Exact form required; 1.585 alone is A0", "x = 2 or x = log₂ 3")])],
  SW + "Template polynomial-in-disguise/exponential-equation: substitution must be written explicitly under DR.", S))

Q.append(q('integral-condition-find-unknown', 'exam', 2, 'P1',
  "In this question you must show detailed reasoning.",
  [part('(a)', "Given that ∫₁⁴ (kx² − 2x) dx = 48, find the value of the constant k.", "k = 3", [
      ('M1', "Integrate: kx³/3 − x²", "", "∫(kx² − 2x) dx = kx³/3 − x²"),
      ('A1', "Correct integral", "", "[kx³/3 − x²]₁⁴"),
      ('M1', "Substitute limits and set equal to 48", "", "(64k/3 − 16) − (k/3 − 1) = 21k − 15 = 48"),
      ('A1', "k = 3", "", "21k = 63 ⇒ k = 3")]),
   part('(b)', "Find the value of a, where a > 1, such that ∫₁ᵃ (2x − 1) dx = 6.", "a = 3", [
      ('M1', "[x² − x]₁ᵃ = a² − a = 6", "", "[x² − x]₁ᵃ = (a² − a) − (1 − 1) = a² − a"),
      ('A1', "a = 3 (a = −2 rejected since a > 1)", "", "a² − a − 6 = 0 ⇒ (a − 3)(a + 2) = 0 ⇒ a = 3 (a = −2 is not > 1)")])],
  SW + "Template integral-condition-find-unknown: 8 real parts, 3 old-spec items.", S))

Q.append(q('log-laws-equation', 'exam', 2, 'P1',
  "In this question you must show detailed reasoning.",
  [part('(a)', "Solve the equation log₃ x + log₃(x − 8) = 2.", "x = 9", [
      ('M1', "log₃[x(x − 8)] = 2", "", "log₃ x + log₃(x − 8) = log₃[x(x − 8)]"),
      ('M1', "Remove logs: x(x − 8) = 3²", "", "log₃[x(x − 8)] = 2 ⇒ x(x − 8) = 3² = 9"),
      ('A1', "x² − 8x − 9 = 0", "", "x² − 8x − 9 = 0 ⇒ (x − 9)(x + 1) = 0"),
      ('A1', "x = 9", "", "x = 9 or x = −1"),
      ('E1', "x = −1 rejected: log₃(−1) is not defined", "Reason required", "x = −1 is rejected because log₃ x needs x > 0 (and x − 8 > 0). So x = 9")])],
  SW + "Template log-laws-equation: 8 real parts; rejecting the invalid root with a reason is the usual lost mark.", S))

Q.append(q('connected-particles-pulley', 'exam', 2, 'P2',
  "Particles A, of mass m kg, and B, of mass 3 kg, are attached to the ends of a light inextensible string which passes over a smooth fixed pulley. The system is released from rest with both parts of the string vertical, and B moves downwards with acceleration ¼g m s⁻².",
  [part('(a)', "Show that m = 1.8.", "From 3g − T = 3(g/4) and T − mg = m(g/4)", [
      ('M1', "N2L for B: 3g − T = 3 × ¼g", "", "B: 3g − T = 3(¼g) ⇒ T = 9g/4"),
      ('M1', "N2L for A: T − mg = m × ¼g", "", "A: T − mg = m(¼g)"),
      ('M1', "Eliminate T", "", "9g/4 = mg + mg/4 = 5mg/4"),
      ('A1', "m = 1.8", "AG", "9 = 5m ⇒ m = 9/5 = 1.8  AG")]),
   part('(b)', "Find the tension in the string.", "22.05 N", [
      ('B1', "T = 22.05 N", "Accept 22.1 or 9g/4", "T = 9g/4 = 9 × 9.8/4 = 22.05 N")])],
  SW + "Template connected-particles-pulley: 11 real parts; 'show that' requires both equations and elimination seen.", S))
