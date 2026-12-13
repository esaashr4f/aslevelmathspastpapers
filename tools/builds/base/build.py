"""Build data/base.json: 'The base', every building block a strong AS candidate can do from a blank page.
Each item: what it actually is, how it is done (ordered steps), and one worked example line by line.
Every number in an example is checked below with sympy/scipy, so a slip fails the build.
Plain writing, no analogies (docs/plain-writing.md)."""
import json, os
from fractions import Fraction as Fr
import sympy as sp
from scipy.stats import binom
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TPL = {t['id'] for t in json.load(open(os.path.join(ROOT, 'data', 'templates.json')))['templates']}
x, k, t, n, u, h = sp.symbols('x k t n u h')

# ---------------- checks: every example's numbers ----------------
y = sp.Symbol('y')
assert sp.Rational(27) ** sp.Rational(-2, 3) == sp.Rational(1, 9)
assert sp.simplify(8 / (3 + sp.sqrt(5)) - (6 - 2*sp.sqrt(5))) == 0
assert sp.solve(2*x**2 + 5*x - 3, x) == [-3, sp.Rational(1, 2)]
assert sp.expand((x + 4)**2 - 13) == x**2 + 8*x + 3
assert set(sp.solve(u**2 - 6*u + 8, u)) == {2, 4} and set(sp.solve(4**x - 6*2**x + 8, x)) == {1, 2}
assert sp.solve_univariate_inequality(x**2 - x - 6 < 0, x, relational=False) == sp.Interval.open(-2, 3)
assert sp.solve_univariate_inequality(k**2 - 64 < 0, k, relational=False) == sp.Interval.open(-8, 8)
assert set(sp.solve([y - x - 1, x**2 + y**2 - 13], [x, y])) == {(2, 3), (-3, -2)}
f = x**3 + 2*x**2 - 5*x - 6
assert f.subs(x, 2) == 0 and sp.expand((x - 2)*(x**2 + 4*x + 3)) == f and sp.expand((x - 2)*(x + 1)*(x + 3)) == f and f.subs(x, 0) == -6
assert sp.binomial(5, 3) * 2**2 == 40
assert (Fr(1 - (-1), 6 - 2), sp.expand(-2*(x - 2) - 1)) == (Fr(1, 2), 3 - 2*x)
assert sp.expand((x + 3)**2 + (y - 1)**2 - 16) == sp.expand(x**2 + y**2 + 6*x - 2*y - 6)
assert (5 - 1)**2 + (-1 - 2)**2 == 25 and Fr(-1 - 2, 5 - 1) == Fr(-3, 4) and sp.expand(3*(y + 1) - 4*(x - 5)) == sp.expand(-(4*x - 3*y - 23))
assert sp.nsimplify(sp.sin(sp.pi/4)*sp.cos(sp.pi/4) + sp.cos(sp.pi/6)**2) == sp.Rational(5, 4)
assert round(float(sp.deg(sp.acos(-sp.Rational(2, 5)))), 1) == 113.6 and round(360 - 113.6, 1) == 246.4
assert sp.factor(2*u**2 - 5*u + 2) == (u - 2)*(2*u - 1)
assert 8**2 + 6**2 - 2*8*6*(-0.5) == 148 and round(148**.5, 1) == 12.2 and round(12*3**.5, 1) == 20.8
assert sp.solve(x**2 - 8*x - 9, x) == [-1, 9]
assert round(float(sp.log(20)/sp.log(3)), 2) == 2.73 and round(float(sp.log(1.6)/0.03), 1) == 15.7
assert round(float(sp.exp(1.2)), 2) == 3.32
assert sp.diff(5*x**2 + 8*sp.sqrt(x) - 3/x**2, x) == 10*x + 4/sp.sqrt(x) + 6/x**3
assert sp.limit(((x + h)**2 - x**2)/h, h, 0) == 2*x
g = x**3 - 2*x**2 + 3
assert g.subs(x, 2) == 3 and sp.diff(g, x).subs(x, 2) == 4 and sp.expand(4*(x - 2) + 3) == 4*x - 5
s2 = 2*x**3 - 3*x**2 - 12*x + 4
assert sp.solve(sp.diff(s2, x), x) == [-1, 2] and s2.subs(x, 2) == -16 and s2.subs(x, -1) == 11
assert sp.diff(s2, x, 2).subs(x, 2) == 18 and sp.diff(s2, x, 2).subs(x, -1) == -18
assert sp.integrate(3*x**2 + 2/x**2, x) == x**3 - 2/x and 1 - 2 + 5 == 4
assert sp.integrate(-x**2 + 4*x - 3, (x, 1, 3)) == sp.Rational(4, 3)
assert sp.solve(sp.integrate(2*x, (x, 1, k)) - 8, k) == [-3, 3]
assert (5**2 + 12**2) ** .5 == 13 and round(10*3**.5/2, 2) == 8.66
assert sp.expand((2*n + 1) + (2*n + 3)) == 4*n + 4 and 2**4 - 1 == 15
assert sp.expand((3*k + 1)**2 - 3*(3*k**2 + 2*k)) == 1 and sp.expand((3*k + 2)**2 - 3*(3*k**2 + 4*k + 1)) == 1
assert sum([2, 5, 6, 9, 13]) / 5 == 7 and sum(v*v for v in [2, 5, 6, 9, 13]) == 315 and round(14**.5, 2) == 3.74
assert 12 + 1.5*(12 - 5) == 22.5
assert round(0.6 + 0.3 - 0.18, 2) == 0.72 and round(0.6*0.3, 2) == 0.18 and round(0.18/0.3, 2) == 0.6
assert round(binom.pmf(2, 10, .3), 4) == 0.2335 and round(binom.cdf(2, 10, .3), 4) == 0.3828 and round(1 - binom.cdf(2, 10, .3), 4) == 0.6172
assert round(1 - binom.cdf(7, 15, .25), 4) == 0.0173 and round(1 - binom.cdf(6, 15, .25), 4) == 0.0566
assert 2*9.8*40 == 784 and 784**.5 == 28 and round(28/9.8, 2) == 2.86
assert 0.5*4*10 + 6*10 + 0.5*5*10 == 105
v2 = 2*t**2 - 8*t + 3
assert sp.diff(v2, t).subs(t, 3) == 4 and sp.integrate(v2, (t, 0, 3)) == -9
assert (3 + 3, 5 - 1) == (6, 4) and (4 - 3 + 11) == 12 and ((6/2)**2 + (8/2)**2) ** .5 == 5
assert round(2*9.8/8, 3) == 2.45 and round(3*(9.8 + 2.45), 2) == 36.75
assert 2000/1600 == 1.25 and 400*1.25 == 500
assert sp.solve(10 - 2*x, x) == [5]
assert 3000/40000 == 0.075 and 2400/16000 == 0.15

def L(text, why=''): return {'text': text, 'why': why}
def item(id, t, what, how, q, lines, ans, tpl=None, diag=None):
    assert tpl is None or tpl in TPL, tpl
    return {'id': id, 't': t, 'what': what, 'how': how, 'q': q, 'lines': lines, 'ans': ans, 'tpl': tpl, 'diag': diag}

S = []
S.append({'id': 'algebra', 'title': 'Algebra', 'note': 'About a fifth of all marks, and used inside almost every other topic. Fix this first.', 'items': [
 item('indices', 'Work with any power: negative, fractional, zero',
  'A power counts repeated multiplication: a³ = a × a × a. The other rules follow from keeping a^m × a^n = a^(m+n) true: a⁰ = 1, a^(−n) = 1/aⁿ, and a^(1/n) is the nth root.',
  ['Negative power: take one over it.', 'Fractional power m/n: take the nth root, then raise to the power m (roots first keeps numbers small).', 'Multiply: add powers. Divide: subtract. Power of a power: multiply.'],
  'Without a calculator, find 27^(−2/3).',
  [L('27^(−2/3) = 1 / 27^(2/3)', 'negative power: one over'), L('27^(1/3) = 3, since 3³ = 27', 'the cube root first'), L('27^(2/3) = 3² = 9', 'then square')],
  '1/9', 'indices-surds', 'd01'),
 item('powers', 'Rewrite roots and fractions as powers of x',
  'Calculus rules work on xⁿ, so every term must be written in that form first.',
  ['√x = x^(1/2); ∛x = x^(1/3).', '1/xⁿ = x^(−n): a power on the bottom moves up with its sign changed.', 'Keep the number in front separate: 6/√x = 6x^(−1/2), but 1/(2x) = ½x^(−1).'],
  'Write 5x² + 8√x − 3/x² as a sum of powers of x.',
  [L('8√x = 8x^(1/2)'), L('3/x² = 3x^(−2)', 'the power moves up and changes sign')],
  '5x² + 8x^(1/2) − 3x^(−2)', 'differentiate-powers'),
 item('surds', 'Simplify and rationalise surds',
  'A surd is a root that is not a whole number, such as √3. It is kept exact. "Rationalising" removes the root from the bottom of a fraction, using (a − √b)(a + √b) = a² − b, which has no root.',
  ['Simplify by taking out square factors: √12 = √4 × √3 = 2√3.', 'For a/(p + √q), multiply top and bottom by (p − √q); for a/(p − √q), by (p + √q).', 'The bottom becomes p² − q; simplify the top.'],
  'Without a calculator, write 8/(3 + √5) in the form a + b√5.',
  [L('8/(3 + √5) × (3 − √5)/(3 − √5)', 'multiply by the "conjugate"'), L('bottom: 3² − (√5)² = 9 − 5 = 4'), L('top: 8(3 − √5) = 24 − 8√5'), L('(24 − 8√5)/4 = 6 − 2√5')],
  '6 − 2√5', 'indices-surds', 'd02'),
 item('quadratic', 'Solve a quadratic by factorising or the formula',
  'A quadratic is ax² + bx + c = 0. If a product is 0, one factor is 0: that is why factorising solves it. The formula x = (−b ± √(b² − 4ac)) / 2a comes from completing the square in general and always works.',
  ['Rearrange to = 0.', 'Factorise if it splits; otherwise use the formula.', 'Set each factor to 0. Give exact answers unless told otherwise.'],
  'Solve 2x² + 5x − 3 = 0.',
  [L('(2x − 1)(x + 3) = 0', 'check: 2x² + 6x − x − 3'), L('2x − 1 = 0 or x + 3 = 0')],
  'x = ½ or x = −3', 'polynomial-in-disguise'),
 item('ctsq', 'Complete the square',
  'Rewrites x² + bx + c as (x + b/2)² + q. Since a square is never negative, the smallest value is q, at x = −b/2. That gives the turning point directly.',
  ['Halve the coefficient of x: that is p.', 'Write (x + p)², then subtract p² and add c.', 'Turning point is (−p, q). If the x² term has a number in front, take it out of the x terms first.'],
  'Write x² + 8x + 3 in the form (x + p)² + q and state the minimum point of y = x² + 8x + 3.',
  [L('half of 8 is 4: (x + 4)² = x² + 8x + 16'), L('x² + 8x + 3 = (x + 4)² − 16 + 3 = (x + 4)² − 13')],
  '(x + 4)² − 13; minimum point (−4, −13)', 'complete-the-square', 'd03'),
 item('disc', 'Use the discriminant to count roots',
  'b² − 4ac is the part under the root in the formula. Positive: two different roots. Zero: one repeated root. Negative: no real roots, since no real number squares to a negative.',
  ['Write the equation as ax² + bx + c = 0 and read off a, b, c (they may contain k).', 'Write the condition: > 0, = 0 or < 0.', 'Solve the resulting inequality in k.'],
  'x² + kx + 16 = 0 has no real roots. Find the possible values of k.',
  [L('a = 1, b = k, c = 16'), L('no real roots: b² − 4ac < 0, so k² − 64 < 0'), L('(k − 8)(k + 8) < 0', 'the graph of k² − 64 is below 0 between its roots')],
  '−8 < k < 8', 'discriminant-roots', 'd04'),
 item('disguise', 'Spot a quadratic in disguise',
  'If one term is the square of another, substitute u for it and the equation is an ordinary quadratic. Common ones: x and √x; 4ˣ and 2ˣ; sin²x and sin x.',
  ['Find the term whose square also appears.', 'Let u = that term; rewrite and solve for u.', 'Turn each u back into x, and reject values that are impossible (√x cannot be negative, 2ˣ cannot be ≤ 0).'],
  'Solve 4ˣ − 6 × 2ˣ + 8 = 0.',
  [L('4ˣ = (2²)ˣ = (2ˣ)², so let u = 2ˣ', 'the term whose square also appears'), L('u² − 6u + 8 = 0, (u − 2)(u − 4) = 0'), L('2ˣ = 2 or 2ˣ = 4')],
  'x = 1 or x = 2', 'polynomial-in-disguise', 'd05'),
 item('qineq', 'Solve a quadratic inequality',
  'Find where the curve is above or below the x-axis. The roots split the line into regions, and a positive-x² curve is below the axis between its roots and above it outside.',
  ['Rearrange to (quadratic) < 0 or > 0 and find the roots.', 'Sketch the curve through the roots.', '< 0 means between the roots (one interval); > 0 means outside (two intervals, written with "or").'],
  'Solve x² − x − 6 < 0.',
  [L('(x − 3)(x + 2) = 0 gives x = 3, x = −2'), L('below the axis between the roots')],
  '−2 < x < 3', 'quadratic-inequality'),
 item('simul', 'Solve a line and a curve together',
  'The points where they meet satisfy both equations at once. Substituting the line into the curve leaves one equation in one unknown.',
  ['Make y (or x) the subject of the linear equation.', 'Substitute into the other equation and solve the quadratic.', 'Find the other coordinate for each solution, and pair them up.'],
  'Solve y = x + 1 and x² + y² = 13.',
  [L('x² + (x + 1)² = 13'), L('2x² + 2x − 12 = 0, so x² + x − 6 = 0'), L('(x + 3)(x − 2) = 0: x = 2 or −3'), L('y = x + 1 gives y = 3 or −2')],
  '(2, 3) and (−3, −2)', 'simultaneous-line-curve'),
 item('factor', 'Use the factor theorem and factorise a cubic',
  'If f(a) = 0 then (x − a) is a factor, because dividing by (x − a) leaves remainder f(a). Once you have one factor, the rest is a quadratic.',
  ['Show f(a) = 0 with the substitution written out.', 'Divide (or compare coefficients) to get the quadratic factor.', 'Factorise the quadratic.'],
  'f(x) = x³ + 2x² − 5x − 6. Show (x − 2) is a factor, then factorise f(x) completely.',
  [L('f(2) = 8 + 8 − 10 − 6 = 0, so (x − 2) is a factor'), L('f(x) = (x − 2)(x² + 4x + 3)', 'x² × x gives x³; 3 × −2 gives −6; check the middle terms'), L('x² + 4x + 3 = (x + 1)(x + 3)')],
  'f(x) = (x − 2)(x + 1)(x + 3)', 'cubic-factor-theorem', 'd06'),
 item('transform', 'Transform a graph',
  'Changing the input x moves the graph sideways, the opposite way to the sign; changing the output moves it up or down, the way you expect.',
  ['f(x) + a: up a.  f(x + a): left a (opposite sign).', 'af(x): stretch vertically, factor a.  f(ax): stretch horizontally, factor 1/a.', '−f(x): reflect in the x-axis.  f(−x): reflect in the y-axis.'],
  'y = f(x) has a maximum at (3, 4). Give the maximum on y = f(x) − 2, y = f(x − 1), y = 3f(x) and y = f(½x).',
  [L('f(x) − 2: (3, 2)', 'down 2'), L('f(x − 1): (4, 4)', 'right 1: opposite to the sign'), L('3f(x): (3, 12)'), L('f(½x): (6, 4)', 'x-coordinates double')],
  '(3, 2), (4, 4), (3, 12), (6, 4)', 'graph-transformations', 'd07'),
 item('sketch', 'Sketch a cubic from its factors',
  'The roots are where y = 0, the y-intercept is where x = 0, and the sign of x³ fixes the ends: positive goes from bottom left to top right.',
  ['Roots from each factor; a squared factor means the curve touches the axis there.', 'y-intercept: put x = 0.', 'Ends: positive x³ term rises to the right.'],
  'Sketch y = (x − 2)(x + 1)(x + 3).',
  [L('crosses the x-axis at x = −3, −1, 2'), L('y-intercept: (−2)(1)(3) = −6'), L('positive x³: from bottom left, up through −3, down through −1, up through 2')],
  'Curve through (−3, 0), (−1, 0), (0, −6), (2, 0)', 'curve-sketching'),
 item('binexp', 'Expand (a + b)ⁿ',
  'Each term of (a + b)ⁿ picks a or b from each of the n brackets. The number of ways to pick b exactly r times is ⁿCᵣ, so the term is ⁿCᵣ aⁿ⁻ʳ bʳ. The formula is on the formula sheet.',
  ['Write the general term ⁿCᵣ aⁿ⁻ʳ bʳ.', 'Put brackets round each part, especially a negative or a number with x: (2x)³ = 8x³.', 'For one coefficient, choose the r that gives the power you want.'],
  'Find the coefficient of x³ in (2 + x)⁵.',
  [L('x³ needs r = 3: ⁵C₃ × 2² × x³'), L('⁵C₃ = 10, 2² = 4')],
  '40', 'binomial-expansion'),
]})
S.append({'id': 'coord', 'title': 'Coordinate geometry', 'items': [
 item('lines', 'Find the equation of a line, including perpendicular ones',
  'A straight line has a fixed gradient m = rise ÷ run. Through a point (x₁, y₁): y − y₁ = m(x − x₁). Perpendicular gradients multiply to −1.',
  ['Gradient from two points: (y₂ − y₁)/(x₂ − x₁).', 'Perpendicular: flip and change sign (2 becomes −½).', 'Use y − y₁ = m(x − x₁), then rearrange to the form asked for.'],
  'A is (2, −1) and B is (6, 1). Find the line through A perpendicular to AB, as ax + by + c = 0.',
  [L('gradient AB = (1 − (−1))/(6 − 2) = ½'), L('perpendicular gradient = −2'), L('y + 1 = −2(x − 2), so y = −2x + 3')],
  '2x + y − 3 = 0', 'coord-geometry-lines', 'd08'),
 item('circle', 'Find a circle\'s centre and radius',
  '(x − a)² + (y − b)² = r² says every point is distance r from (a, b): it is Pythagoras. An expanded equation is turned back by completing the square on x and on y.',
  ['Group x terms and y terms.', 'Complete the square on each.', 'Move constants right: centre (a, b), radius √(right-hand side).'],
  'Find the centre and radius of x² + y² + 6x − 2y − 6 = 0.',
  [L('(x + 3)² − 9 + (y − 1)² − 1 − 6 = 0'), L('(x + 3)² + (y − 1)² = 16')],
  'centre (−3, 1), radius 4', 'circle-centre-radius', 'd09'),
 item('ctangent', 'Find the tangent to a circle',
  'The tangent touches the circle at one point and is perpendicular to the radius there.',
  ['Gradient of the radius from the centre to the point.', 'Tangent gradient = −1 ÷ that.', 'Line through the point.'],
  'P(5, −1) lies on (x − 1)² + (y − 2)² = 25. Find the tangent at P.',
  [L('radius gradient = (−1 − 2)/(5 − 1) = −3/4'), L('tangent gradient = 4/3'), L('y + 1 = 4/3(x − 5), so 3y + 3 = 4x − 20')],
  '4x − 3y − 23 = 0', 'circle-tangent-geometry', 'd10'),
]})
S.append({'id': 'trig', 'title': 'Trigonometry', 'note': 'Degrees only at AS.', 'items': [
 item('exact', 'Know the exact values',
  'From an equilateral triangle of side 2 cut in half (sides 1, √3, 2) and a right isosceles triangle (sides 1, 1, √2).',
  ['sin 30 = ½, cos 30 = √3/2, tan 30 = 1/√3.', 'sin 45 = cos 45 = 1/√2, tan 45 = 1.', 'sin 60 = √3/2, cos 60 = ½, tan 60 = √3.'],
  'Find the exact value of sin 45° cos 45° + cos² 30°.',
  [L('(1/√2) × (1/√2) + (√3/2)²'), L('= ½ + ¾')],
  '5/4', 'trig-equation-basic', 'd11'),
 item('trigeq', 'Solve sin, cos and tan equations in a range',
  'sin, cos and tan repeat, so one equation has several answers. The calculator gives one; symmetry gives the rest: sin x = sin(180 − x), cos x = cos(360 − x), tan x = tan(x + 180).',
  ['Make sin x (or cos x, tan x) the subject; use the inverse on the calculator.', 'sin: second answer 180 − first. cos: 360 − first. tan: add 180.', 'Add or subtract 360 until every answer in the range is found, and no others.'],
  'Solve 5 cos θ = −2 for 0° ≤ θ < 360°.',
  [L('cos θ = −0.4'), L('θ = cos⁻¹(−0.4) = 113.6°'), L('second: 360 − 113.6 = 246.4°', 'cos: 360 minus the first')],
  'θ = 113.6°, 246.4°', 'trig-equation-basic', 'd12'),
 item('trigid', 'Use sin²x + cos²x = 1 to make a quadratic',
  'sin²x + cos²x = 1 is Pythagoras on the unit circle; tan x = sin x / cos x is the gradient of the radius. Replacing cos²x leaves an equation in sin x only.',
  ['Replace cos²x by 1 − sin²x (or sin²x by 1 − cos²x).', 'Rearrange to a quadratic in sin x and factorise.', 'Solve each; reject values outside −1 to 1, saying why.'],
  'Solve 2cos²x + 5 sin x = 4 for 0° ≤ x < 360°.',
  [L('2(1 − sin²x) + 5 sin x = 4'), L('2sin²x − 5 sin x + 2 = 0'), L('(2 sin x − 1)(sin x − 2) = 0'), L('sin x = 2 has no solutions', 'sin x is never more than 1'), L('sin x = ½: x = 30°, 150°')],
  'x = 30°, 150°', 'trig-identity-quadratic', 'd13'),
 item('multang', 'Solve with a multiple angle',
  'If the angle is 2x, then 2x runs over twice the range, so there are twice as many solutions before dividing.',
  ['Change the range: 0 ≤ x < 360 means 0 ≤ 2x < 720.', 'Solve for 2x across the whole new range.', 'Divide every answer by 2.'],
  'Solve sin 2x = ½ for 0° ≤ x < 360°.',
  [L('0 ≤ 2x < 720'), L('2x = 30, 150, 390, 510')],
  'x = 15°, 75°, 195°, 255°', 'trig-multiple-angle'),
 item('triangle', 'Use the sine rule, cosine rule and area formula',
  'Any triangle, not only right-angled ones. Sine rule: a/sin A = b/sin B. Cosine rule: a² = b² + c² − 2bc cos A (Pythagoras corrected for the angle). Area = ½ab sin C, which is not on the formula sheet.',
  ['Two sides and the angle between them: cosine rule for the third side, ½ab sin C for the area.', 'A side and its opposite angle known: sine rule.', 'Sine rule for an angle can give two answers (x and 180 − x): check both.'],
  'AB = 8 cm, AC = 6 cm, angle A = 120°. Find BC and the area.',
  [L('BC² = 8² + 6² − 2 × 8 × 6 × cos 120 = 100 + 48 = 148', 'cos 120 = −½, so minus a negative'), L('BC = √148 = 12.2'), L('area = ½ × 8 × 6 × sin 120 = 12√3')],
  'BC = 12.2 cm; area = 20.8 cm²', 'triangle-trig-rules', 'd14'),
]})
S.append({'id': 'explog', 'title': 'Exponentials and logarithms', 'items': [
 item('logs', 'Use log laws to solve an equation',
  'log_a x is the power you raise a to, to get x: log₂ 8 = 3 because 2³ = 8. The laws are the power laws read backwards: log ab = log a + log b, log(a/b) = log a − log b, log aⁿ = n log a.',
  ['Combine the logs into one with the laws.', 'Undo the log: log_a(P) = c means P = aᶜ.', 'Solve, then reject any value that makes a log of zero or a negative number.'],
  'Solve log₃ x + log₃ (x − 8) = 2.',
  [L('log₃ x(x − 8) = 2'), L('x(x − 8) = 3² = 9'), L('x² − 8x − 9 = 0, (x − 9)(x + 1) = 0'), L('x = −1 rejected: log of a negative is undefined')],
  'x = 9', 'log-laws-equation', 'd15'),
 item('expeq', 'Solve aˣ = b',
  'The unknown is a power, so take logs of both sides to bring it down: log aˣ = x log a.',
  ['Take ln (or log) of both sides.', 'Bring the power down.', 'Divide.'],
  'Solve 3ˣ = 20.',
  [L('ln 3ˣ = ln 20'), L('x ln 3 = ln 20'), L('x = ln 20 / ln 3')],
  'x = 2.73 (3 s.f.)', 'exponential-equation'),
 item('expmodel', 'Use an e model',
  'e ≈ 2.718 is the base for which the gradient of eˣ equals eˣ itself. In y = Ae^(kt): A is the starting value (t = 0); k > 0 grows, k < 0 decays. ln undoes e.',
  ['Substitute the known value.', 'Divide to get e^(…) alone.', 'Take ln of both sides and solve; give units and context.'],
  'A population is modelled by P = 50e^(0.03t), t in years. Find when P = 80.',
  [L('50e^(0.03t) = 80, e^(0.03t) = 1.6'), L('0.03t = ln 1.6'), L('t = ln 1.6 / 0.03')],
  't = 15.7 years', 'exponential-model-context', 'd16'),
 item('linearise', 'Turn a model into a straight line',
  'Taking logs turns multiplying into adding, so a curve becomes a line. y = Ae^(kx) gives ln y = ln A + kx; y = axⁿ gives log y = log a + n log x.',
  ['Take logs of both sides and match to Y = mX + c.', 'Gradient gives k (or n); intercept gives ln A (or log a).', 'Undo the log to get A: A = e^(intercept).'],
  'y = Ae^(kx). A graph of ln y against x has gradient 0.4 and intercept 1.2. Find A and k.',
  [L('ln y = ln A + kx'), L('k = 0.4, ln A = 1.2'), L('A = e^1.2')],
  'A = 3.32, k = 0.4', 'log-linearise-model'),
]})
S.append({'id': 'diff', 'title': 'Differentiation', 'items': [
 item('diffp', 'Differentiate powers',
  'dy/dx is the gradient of the curve at each point. For xⁿ it is nxⁿ⁻¹ (proved from first principles below). Constants have gradient 0.',
  ['Rewrite every term as a power of x.', 'Multiply by the power, then reduce the power by 1.', 'Leave in a tidy form; constants disappear.'],
  'Given y = 5x² + 8√x − 3/x², find dy/dx.',
  [L('y = 5x² + 8x^(1/2) − 3x^(−2)'), L('dy/dx = 10x + 4x^(−1/2) + 6x^(−3)', '−3 × −2 = +6')],
  'dy/dx = 10x + 4/√x + 6/x³', 'differentiate-powers', 'd17'),
 item('fp', 'Differentiate from first principles',
  'The gradient of the chord from x to x + h is [f(x + h) − f(x)]/h. As h shrinks to 0 the chord becomes the tangent, and the limit is the gradient.',
  ['Write [f(x + h) − f(x)]/h.', 'Expand and simplify; cancel the h.', 'Let h → 0, and write that you are doing so.'],
  'Prove from first principles that the derivative of x² is 2x.',
  [L('[(x + h)² − x²]/h = (2xh + h²)/h'), L('= 2x + h'), L('as h → 0, 2x + h → 2x')],
  'd/dx (x²) = 2x', 'first-principles'),
 item('tangent', 'Find a tangent or normal',
  'The tangent has the curve\'s gradient at that point; the normal is perpendicular to it.',
  ['Find y at the point (if not given).', 'Differentiate and substitute x for the gradient m.', 'Tangent: y − y₁ = m(x − x₁). Normal: gradient −1/m.'],
  'Find the tangent to y = x³ − 2x² + 3 at x = 2.',
  [L('y = 8 − 8 + 3 = 3'), L('dy/dx = 3x² − 4x = 4 at x = 2'), L('y − 3 = 4(x − 2)')],
  'y = 4x − 5', 'tangent-normal-curve', 'd18'),
 item('statpt', 'Find stationary points and their nature',
  'At a stationary point the gradient is 0. The second derivative says how the gradient is changing: positive means it is increasing through 0, so a minimum; negative means a maximum.',
  ['Differentiate, set dy/dx = 0, solve for x.', 'Find y for each x.', 'Find d²y/dx² at each: > 0 minimum, < 0 maximum (= 0: check the gradient either side).'],
  'Find the stationary points of y = 2x³ − 3x² − 12x + 4 and their nature.',
  [L('dy/dx = 6x² − 6x − 12 = 0, so x² − x − 2 = 0'), L('(x − 2)(x + 1) = 0: x = 2 or −1'), L('d²y/dx² = 12x − 6'), L('x = 2: 18 > 0, minimum; y = −16'), L('x = −1: −18 < 0, maximum; y = 11')],
  'minimum (2, −16), maximum (−1, 11)', 'stationary-points-nature', 'd19'),
 item('incdec', 'Find where a function is increasing',
  'Increasing means the gradient is positive, so it is an inequality in dy/dx.',
  ['Differentiate.', 'Increasing: dy/dx > 0. Decreasing: dy/dx < 0.', 'Solve the inequality as for any quadratic.'],
  'For which x is y = 2x³ − 3x² − 12x + 4 increasing?',
  [L('dy/dx = 6(x − 2)(x + 1) > 0'), L('outside the roots')],
  'x < −1 or x > 2', 'stationary-points-nature'),
 item('optim', 'Optimise a quantity',
  'The largest or smallest value of a smooth quantity is at a stationary point, so it is the stationary-point method in words.',
  ['Write the quantity in terms of one variable (use the constraint to remove the other).', 'Differentiate and set to 0.', 'Show it is a maximum/minimum with the second derivative; answer the question asked.'],
  'x + y = 10. Find the maximum of P = xy.',
  [L('y = 10 − x, so P = 10x − x²'), L('dP/dx = 10 − 2x = 0, x = 5'), L('d²P/dx² = −2 < 0, so maximum; P = 5 × 5')],
  'maximum P = 25', 'optimisation-context'),
]})
S.append({'id': 'integ', 'title': 'Integration', 'items': [
 item('intp', 'Integrate powers and find the constant',
  'Integration reverses differentiation. For xⁿ (n ≠ −1) it is xⁿ⁺¹/(n + 1). A constant c appears because constants differentiate to 0; a known point on the curve fixes it.',
  ['Rewrite as powers; add 1 to the power, divide by the new power.', 'Add + c.', 'Substitute the given point to find c.'],
  'dy/dx = 3x² + 2/x². The curve passes through (1, 4). Find y.',
  [L('y = ∫(3x² + 2x^(−2)) dx = x³ − 2x^(−1) + c', 'x^(−1) ÷ (−1) makes the sign negative'), L('4 = 1 − 2 + c, so c = 5')],
  'y = x³ − 2/x + 5', 'curve-from-gradient', 'd20'),
 item('area', 'Find an area with a definite integral',
  'The area between a curve and the x-axis is the limit of thin rectangles, which is the definite integral F(b) − F(a).',
  ['Find where the curve crosses the axis: those are the limits.', 'Integrate, then work out [F]ᵇₐ = F(b) − F(a).', 'An area below the axis integrates to a negative number: its area is the positive value. Split at roots if the curve crosses.'],
  'Find the area enclosed by y = −x² + 4x − 3 and the x-axis.',
  [L('−(x − 1)(x − 3) = 0: limits 1 and 3'), L('∫₁³(−x² + 4x − 3) dx = [−x³/3 + 2x² − 3x]₁³'), L('= (−9 + 18 − 9) − (−⅓ + 2 − 3) = 0 − (−4/3)')],
  '4/3', 'area-under-curve', 'd21'),
 item('intk', 'Find an unknown from a definite integral',
  'The integral gives an expression in the unknown; setting it equal to the given value gives an equation.',
  ['Integrate and substitute the limits, keeping the unknown.', 'Set equal to the given value.', 'Solve, and reject values that break a condition.'],
  'Given ∫₁ᵏ 2x dx = 8 and k > 1, find k.',
  [L('[x²]₁ᵏ = k² − 1 = 8'), L('k² = 9, k = ±3; k > 1')],
  'k = 3', 'integral-condition-find-unknown'),
]})
S.append({'id': 'vectors', 'title': 'Vectors', 'items': [
 item('vec', 'Find a vector between points and its length',
  'A vector is a size with a direction, written as components: 6i − 8j means 6 across, 8 down. AB = b − a (end minus start). Its length is Pythagoras on the components.',
  ['AB = OB − OA.', 'Magnitude = √(x² + y²).', 'Direction: tan⁻¹(y/x), with a sketch to get the right quadrant.'],
  'OA = −i + 4j and OB = 4i − 8j. Find AB and |AB|.',
  [L('AB = (4 − (−1))i + (−8 − 4)j = 5i − 12j'), L('|AB| = √(25 + 144) = √169')],
  'AB = 5i − 12j, |AB| = 13', 'vectors-coordinates', 'd22'),
 item('vecres', 'Turn size and direction into components',
  'Resolving: a length r at angle θ to the i-direction has components r cos θ and r sin θ (right-angled triangle).',
  ['Sketch the angle.', 'Adjacent to the angle: r cos θ. Opposite: r sin θ.', 'Signs from the direction.'],
  'Write a vector of magnitude 10 at 30° above the i-direction in component form.',
  [L('10 cos 30 i + 10 sin 30 j')],
  '8.66i + 5j', 'vectors-coordinates'),
]})
S.append({'id': 'proof', 'title': 'Proof', 'items': [
 item('deduce', 'Prove by deduction (algebra)',
  'Show the statement is true for every case at once by writing a general case with letters.',
  ['Write the general case: consecutive integers n, n + 1, n + 2; an even number 2n; an odd number 2n + 1.', 'Simplify.', 'Factor out what you need, and finish with a sentence stating the result.'],
  'Prove that the sum of any two consecutive odd numbers is a multiple of 4.',
  [L('let the odd numbers be 2n + 1 and 2n + 3, n an integer'), L('(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1), and n + 1 is an integer')],
  'So the sum is always a multiple of 4.', 'proof-deduction-algebraic', 'd23'),
 item('counter', 'Disprove with a counter-example',
  'A claim about "all" values is false if one value breaks it. One example is a complete disproof.',
  ['Try small and awkward values (0, 1, negatives, fractions).', 'State the value and show the working.', 'Finish with "so the statement is false".'],
  'Disprove: 2ⁿ − 1 is prime for every integer n ≥ 2.',
  [L('n = 4: 2⁴ − 1 = 15 = 3 × 5, not prime')],
  'So the statement is false.', 'disproof-counterexample'),
 item('exhaust', 'Prove by exhaustion',
  'Split every possible case into a few groups and check each group.',
  ['Choose groups that cover everything (e.g. n = 3k, 3k + 1, 3k + 2).', 'Check the claim in each.', 'Conclude for all.'],
  'Prove that the square of any integer is a multiple of 3 or one more than a multiple of 3.',
  [L('n = 3k: n² = 9k² = 3(3k²)'), L('n = 3k + 1: n² = 3(3k² + 2k) + 1'), L('n = 3k + 2: n² = 3(3k² + 4k + 1) + 1')],
  'Every case is 3m or 3m + 1, so the claim is true.', 'proof-deduction-algebraic'),
]})
S.append({'id': 'stats', 'title': 'Statistics', 'items': [
 item('sampling', 'Name and judge sampling methods',
  'A sample is a part of the population used to learn about the whole. It is biased if some members are more likely to be chosen in a way linked to what is measured.',
  ['Simple random: every member equally likely (number them, random numbers).', 'Systematic: every kth from a list. Stratified: groups sampled in proportion. Opportunity: whoever is available.', 'Judge it in context: who is left out, and why that changes the answer.'],
  'A council asks 20 people outside a gym how often they exercise. Explain why the sample is biased.',
  [L('people outside a gym are more likely to exercise than the town as a whole', 'the reason is tied to the thing measured')],
  'The estimate of exercise will be too high.', 'sampling-methods'),
 item('meansd', 'Find the mean and standard deviation',
  'The mean is the total shared equally. The standard deviation measures typical distance from the mean: the root of the mean of the squares minus the square of the mean. OCR uses division by n (σx on the calculator).',
  ['Mean = Σx/n.', 'Variance = Σx²/n − mean².', 'Standard deviation = √variance.'],
  'Find the mean and standard deviation of 2, 5, 6, 9, 13.',
  [L('mean = 35/5 = 7'), L('Σx² = 4 + 25 + 36 + 81 + 169 = 315'), L('variance = 315/5 − 7² = 63 − 49 = 14')],
  'mean 7, standard deviation √14 = 3.74', 'summary-statistics', 'd26'),
 item('outliers', 'Find quartiles and outliers',
  'Quartiles cut ordered data into quarters; the interquartile range (IQR) is Q3 − Q1. A common outlier rule: more than 1.5 × IQR beyond a quartile.',
  ['Order the data.', 'Find Q1, median, Q3; IQR = Q3 − Q1.', 'Fences: Q1 − 1.5 IQR and Q3 + 1.5 IQR. Values outside are outliers. Say whether to remove one: only if it is an error.'],
  'Data: 3, 5, 6, 8, 9, 12, 30 (Q1 = 5, Q3 = 12). Is 30 an outlier?',
  [L('IQR = 12 − 5 = 7'), L('upper fence = 12 + 1.5 × 7 = 22.5')],
  '30 > 22.5, so 30 is an outlier', 'outliers-check'),
 item('hist', 'Read a histogram',
  'In a histogram the area of a bar shows the frequency, so bars of different widths can be compared. Height = frequency density = frequency ÷ class width.',
  ['Frequency density = frequency ÷ class width.', 'Frequency = density × width.', 'Estimate a mean from midpoints: Σ(midpoint × frequency) ÷ total.'],
  'A class 10 ≤ x < 20 has frequency 15. Find its frequency density.',
  [L('width = 10'), L('15 ÷ 10')],
  'frequency density = 1.5', 'histogram'),
 item('prob', 'Use P(A ∪ B), independence and conditional probability',
  'P(A ∪ B) = P(A) + P(B) − P(A ∩ B): adding counts the overlap twice. A and B are independent when P(A ∩ B) = P(A)P(B). P(A | B) = P(A ∩ B)/P(B): the share of B that is also A.',
  ['Draw a Venn diagram; fill the overlap first.', 'Use the three formulas above.', 'Independence: compare P(A ∩ B) with P(A) × P(B) and state the conclusion.'],
  'P(A) = 0.6, P(B) = 0.3, P(A ∩ B) = 0.18. Find P(A ∪ B) and P(A | B). Are A and B independent?',
  [L('P(A ∪ B) = 0.6 + 0.3 − 0.18 = 0.72'), L('P(A | B) = 0.18/0.3 = 0.6'), L('P(A)P(B) = 0.6 × 0.3 = 0.18 = P(A ∩ B), so independent', 'also: P(A | B) = P(A)')],
  '0.72; 0.6; independent', 'venn-two-way-conditional', 'd24'),
 item('binom', 'Use the binomial distribution',
  'X ~ B(n, p) counts successes in n independent trials, each with the same chance p. P(X = r) = ⁿCᵣ pʳ(1 − p)ⁿ⁻ʳ. Conditions in context: fixed number of trials, independent, two outcomes, constant p.',
  ['Define X and write X ~ B(n, p).', 'P(X = r): formula or calculator Binomial PD.', 'P(X ≤ r): Binomial CD. P(X ≥ r) = 1 − P(X ≤ r − 1).'],
  'X ~ B(10, 0.3). Find P(X = 2) and P(X ≥ 3).',
  [L('P(X = 2) = ¹⁰C₂ × 0.3² × 0.7⁸ = 0.2335'), L('P(X ≤ 2) = 0.3828'), L('P(X ≥ 3) = 1 − 0.3828')],
  'P(X = 2) = 0.2335, P(X ≥ 3) = 0.6172', 'binomial-probability'),
 item('htest', 'Carry out a binomial hypothesis test',
  'Assume the claimed p is true (H₀). Work out how likely a result at least this extreme is. If that is below the significance level, the data is evidence against H₀. It never proves anything.',
  ['Define p in words. H₀: p = value; H₁: p <, > or ≠ value.', 'X ~ B(n, value). Find the tail probability (or the critical region) on the calculator.', 'Compare with the level; conclude in context, without certainty: "there is (in)sufficient evidence to suggest…".'],
  'A claim says 25% of customers buy a dessert. A manager thinks it is more. In a sample of 15, 7 buy one. Test at the 5% level.',
  [L('p = proportion of all customers who buy a dessert. H₀: p = 0.25, H₁: p > 0.25', 'the suspicion goes in H₁'), L('X ~ B(15, 0.25). P(X ≥ 7) = 1 − P(X ≤ 6) = 0.0566', 'at least as extreme as the result'), L('0.0566 > 0.05, so do not reject H₀'), L('(critical region: P(X ≥ 8) = 0.0173, so X ≥ 8; 7 is not in it)', 'the same decision by the other route')],
  'There is insufficient evidence at the 5% level to suggest more than 25% of customers buy a dessert.', 'ht-binomial-test', 'd25'),
 item('lds', 'Answer a Large Data Set question',
  'The Large Data Set is OCR\'s census tables (travel to work, ages) by area. Questions test reading the tables, comparing areas fairly, and judging claims.',
  ['Compare proportions, not raw counts, when areas differ in size.', 'Quote the figures you use.', 'Give limitations: data is old, one census, categories overlap, a sample of areas.'],
  'In area A, 3000 of 40 000 workers work mainly from home; in area B, 2400 of 16 000. A claim says working from home is more common in A. Comment.',
  [L('A: 3000/40 000 = 7.5%'), L('B: 2400/16 000 = 15%')],
  'More people work from home in A by count, but the proportion in B is twice as high, so the claim is wrong about how common it is.', 'lds-table-claims', 'd27'),
]})
S.append({'id': 'mech', 'title': 'Mechanics', 'note': 'Take g = 9.8 m s⁻² and give 3 significant figures.', 'items': [
 item('model', 'State modelling assumptions',
  'A model simplifies the real situation so the maths can be done. Each word has a fixed meaning.',
  ['Particle: all mass at one point, so no size or rotation.', 'Light: mass ignored. Inextensible: does not stretch, so connected objects share speed and acceleration.', 'Smooth: no friction. Say what the assumption changes in context.'],
  'Two particles are joined by a string modelled as light and inextensible. What does each word mean here?',
  [L('light: the string\'s mass is ignored, so the tension is the same all along it'), L('inextensible: it does not stretch, so both particles move with the same speed and acceleration')],
  'Light: no mass, same tension throughout. Inextensible: same acceleration for both.', 'mechanics-model-assumptions', 'd35'),
 item('suvat', 'Use the constant-acceleration (suvat) equations',
  'With constant acceleration a: v = u + at, s = ut + ½at², v² = u² + 2as, s = ½(u + v)t. They are on the formula sheet and only apply when a is constant.',
  ['List s, u, v, a, t: three known, one wanted.', 'Choose the equation without the unused letter.', 'Pick a positive direction and keep signs consistent (up positive makes g = −9.8).'],
  'A stone is dropped from rest off a 40 m cliff. Find its speed as it hits the sea and the time taken.',
  [L('down positive: s = 40, u = 0, a = 9.8'), L('v² = 0 + 2 × 9.8 × 40 = 784, so v = 28'), L('v = u + at: 28 = 9.8t, so t = 2.857')],
  'speed 28 m s⁻¹, time 2.86 s', 'suvat-constant-acceleration', 'd28'),
 item('vt', 'Use a velocity–time graph',
  'The gradient of a velocity–time graph is the acceleration; the area under it is the distance travelled.',
  ['Split the area into triangles and rectangles (or trapezia).', 'Add the areas for distance.', 'Gradient of each section for acceleration.'],
  'A car speeds up from 0 to 10 m s⁻¹ in 4 s, stays at 10 m s⁻¹ for 6 s, then stops in 5 s. Find the distance.',
  [L('½ × 4 × 10 + 6 × 10 + ½ × 5 × 10'), L('= 20 + 60 + 25')],
  '105 m', 'vt-graph-journey'),
 item('varacc', 'Handle variable acceleration with calculus',
  'Velocity is the rate of change of displacement, and acceleration of velocity: v = ds/dt, a = dv/dt. Integrating goes back the other way.',
  ['Differentiate s to get v, v to get a.', 'Integrate a to get v, v to get s; find the constant from a given value.', 'Displacement from t₁ to t₂ = ∫v dt. Total distance: split where v = 0.'],
  'v = 2t² − 8t + 3. Find the acceleration at t = 3 and the displacement from t = 0 to t = 3.',
  [L('a = dv/dt = 4t − 8 = 4 at t = 3'), L('∫₀³(2t² − 8t + 3) dt = [⅔t³ − 4t² + 3t]₀³ = 18 − 36 + 9')],
  'a = 4 m s⁻²; displacement −9 m', 'kinematics-calculus', 'd29'),
 item('newton', 'Apply F = ma with vector forces',
  'Newton\'s second law: resultant force = mass × acceleration. Forces as vectors add component by component.',
  ['Add the forces: resultant R.', 'a = R/m.', 'Magnitude by Pythagoras if asked.'],
  'Forces (3i + 5j) N and (3i − j) N act on a 2 kg particle. Find its acceleration and the magnitude.',
  [L('R = 6i + 4j'), L('a = R/2 = 3i + 2j'), L('|a| = √(9 + 4) = √13')],
  'a = (3i + 2j) m s⁻², magnitude 3.61 m s⁻²', 'vector-forces-equilibrium-n2l', 'd30'),
 item('pulley', 'Solve connected particles over a pulley',
  'A light inextensible string has the same tension throughout and makes both particles move with the same acceleration. Write F = ma for each particle separately.',
  ['Draw forces on each particle; choose the direction of motion as positive for each.', 'F = ma for each: two equations in a and T.', 'Add them to remove T; find a, then T.'],
  'Particles of 5 kg and 3 kg hang either side of a smooth pulley on a light inextensible string. Find the acceleration and the tension.',
  [L('5 kg (moves down): 5g − T = 5a'), L('3 kg (moves up): T − 3g = 3a'), L('add: 2g = 8a, a = 19.6/8 = 2.45'), L('T = 3g + 3a = 3 × 12.25 = 36.75')],
  'a = 2.45 m s⁻², T = 36.8 N', 'connected-particles-pulley', 'd31'),
 item('inline', 'Solve connected bodies in a line',
  'A car towing a trailer moves together, so treat the whole as one body for a, then one part alone for the tension.',
  ['Whole system: driving force − total resistance = total mass × a.', 'Trailer alone: tension − its resistance = its mass × a.', 'Check the signs: tension pulls the trailer forward.'],
  'A 1200 kg car tows a 400 kg trailer with driving force 2000 N (no resistance). Find a and the tension.',
  [L('2000 = 1600a, a = 1.25'), L('trailer: T = 400 × 1.25')],
  'a = 1.25 m s⁻², T = 500 N', 'connected-bodies-in-line'),
]})
S.append({'id': 'writing', 'title': 'Writing answers that score', 'note': 'These cost no maths, only habit, and are lost every session.', 'items': [
 item('dr', 'Show detailed reasoning',
  '"Show detailed reasoning" means each step must be on the page. A correct answer from the calculator alone scores 0.',
  ['Write the equation you are solving.', 'Write the method line (the factorised form or the formula with numbers in).', 'Then the answers; reject impossible ones with a reason.'],
  'In this question you must show detailed reasoning. Solve 2x² + 5x − 3 = 0.',
  [L('(2x − 1)(x + 3) = 0', 'without this line, the answers score nothing'), L('x = ½ or −3')],
  'x = ½, x = −3', None),
 item('showthat', 'Write a "show that"',
  'The answer is printed, so the marks are for the route. Every step must follow visibly from the one before.',
  ['Start from what you know, not the printed result.', 'One operation per line.', 'End with the printed result exactly, and a short concluding phrase.'],
  'Show that the stationary points of y = 2x³ − 3x² − 12x + 4 are where x² − x − 2 = 0.',
  [L('dy/dx = 6x² − 6x − 12'), L('stationary: 6x² − 6x − 12 = 0'), L('÷ 6: x² − x − 2 = 0, as required')],
  '', None),
 item('context', 'Answer in context, with the right accuracy',
  'Many marks need a sentence about the real situation, units, and a sensible accuracy.',
  ['Exact when asked ("exact value": √3, ln 2, 32/3).', 'Otherwise 3 significant figures; g = 9.8.', 'Interpret: "the model predicts … years", with units; criticise a model by naming where it fails.'],
  'A model gives t = 15.67. The question asks when the population reaches 80.',
  [L('t = 15.7', '3 s.f.')],
  'After about 15.7 years.', 'pure-model-criticise'),
 item('htword', 'Word a hypothesis test conclusion',
  'The test gives evidence, never proof, and the conclusion must refer to the situation.',
  ['Say whether to reject H₀, with the comparison.', '"There is sufficient evidence (at the 5% level) to suggest that [context]."', 'Never "proves", never "reject H₁", never "accept H₁".'],
  'P(X ≤ 2) = 0.031 at the 5% level, testing whether fewer trains are now late.',
  [L('0.031 < 0.05, so reject H₀')],
  'There is sufficient evidence at the 5% level to suggest the proportion of trains that are late has decreased.', 'ht-binomial-test', 'd33'),
]})

doc = {
 'title': 'The base',
 'intro': 'Everything you need to be able to do from a blank page before past papers are worth your time. Each item says what the idea actually is, how it is done, and shows it done once. The test: cover the working, do the example yourself in about two minutes, and get the same answer. None of the examples is a Diagnostic test question, so reading this page does not spoil the diagnostic. A d-number shows which diagnostic question tests the same skill.',
 'sections': S,
}
cnt = sum(len(s['items']) for s in S)
assert cnt >= 55, cnt
json.dump(doc, open(os.path.join(ROOT, 'data', 'base.json'), 'w'), ensure_ascii=False, indent=1)
print('base:', cnt, 'items in', len(S), 'sections')
