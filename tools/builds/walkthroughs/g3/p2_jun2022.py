import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1',
 rec='"Write the solution of the inequality (x − 2)(x + 3) > 0 using set notation": a quadratic inequality, already factorised; the answer must be written with set brackets { } and ∪.',
 plan=['Critical values (where the product is 0): x = 2, x = −3.', 'The parabola opens upwards, so the product is positive OUTSIDE the roots.', 'Write as a union of two sets.'],
 lines=[
  ('Critical values: x = 2 and x = −3', 'B1', 'S-ALG-027', 'Both critical values (may be seen inside the set notation).'),
  ('{x : x < −3} ∪ {x : x > 2}', 'B1ft', 'S-ALG-029', 'Set notation: curly brackets, "x :" read as "x such that", and ∪ ("union", meaning either set). Follow-through only from ±2, ±3.')],
 ans='{x : x < −3} ∪ {x : x > 2}',
 dl=['No set notation (just "x < −3 or x > 2") loses the second B1 — examiners say this was common.', 'Sloppy notation such as {x : x < −3 ∪ x > 2}.', '∩ ("intersection", both at once) instead of ∪: no x is both < −3 and > 2.', 'Giving the inside region −3 < x < 2.'],
 chk='Test x = 0 (inside): (−2)(3) = −6 < 0, so the inside is NOT in the solution ✓; x = 3: (1)(6) > 0 ✓.'))
P.append(dict(q='2',
 rec='"Solve the equation 3x + 1 = 4√x" with DR: x = (√x)², so this is a quadratic in disguise in u = √x.',
 plan=['Let u = √x: 3u² − 4u + 1 = 0.', 'Factorise by hand.', 'u = ⅓ or 1, then SQUARE to get x.'],
 lines=[
  ('3(√x)² + 1 = 4√x', 'M1*', 'S-ALG-021', 'Recognise as a quadratic in √x (= 0 not yet needed).'),
  ('3(√x)² − 4√x + 1 = 0', 'A1', 'S-ALG-021', 'All three terms on one side and = 0.'),
  ('(3√x − 1)(√x − 1) = 0 ⇒ √x = ⅓ or √x = 1', 'M1dep*', 'S-ALG-011', 'Attempt to solve for √x — written, because of DR.'),
  ('x = 1/9 or x = 1', 'A1', 'S-ALG-022', 'Both values of x (square the √x values). Alternative scheme: square both sides, 9x² + 6x + 1 = 16x, 9x² − 10x + 1 = 0, (9x − 1)(x − 1) = 0.')],
 ans='x = 1 or x = 1/9',
 dl=['Stopping at √x = ⅓ (the question asks for x).', 'Square-ROOTING ⅓ instead of squaring (examiners reported this).', 'Squaring wrongly: (3x + 1)² ≠ 9x² + 1, and 4² = 16 must be squared too.', 'DR: roots from the calculator equation solver without the factorisation score little.'],
 chk='x = 1/9: 3/9 + 1 = 4/3 and 4√(1/9) = 4/3 ✓; x = 1: 4 = 4 ✓.'))
P.append(dict(q='3',
 rec='"Give a counter example to disprove": one example where both x and y are irrational (cannot be written as p/q with p, q integers) but x + y is rational.',
 plan=['Pick an irrational and its "partner" that cancels the irrational part: x = π + 4, y = 4 − π.', 'Show the sum is rational and conclude.'],
 lines=[
  ('Let x = π + 4 and y = 4 − π; both are irrational (π is irrational, and adding a rational to it keeps it irrational).', 'M1', 'S-PROOF-008', 'x and y chosen so that both are irrational.'),
  ('x + y = 8, which is rational, so the statement is false.', 'A1', 'S-PROOF-005', 'Sum shown to be rational AND the comment that it is rational, disproving the statement.')],
 ans='e.g. x = π + 4, y = 4 − π: both irrational, x + y = 8 is rational, so the statement is false.',
 dl=['Using "irrational" numbers that are not: 1/3 (a recurring decimal is rational) or √4 = 2 — examiners saw both often.', 'No concluding sentence: the A1 needs "rational" and the disproof stated.'],
 chk='Is each chosen number really irrational, and is the sum really p/q? √2 and −√2 (sum 0) work too.'))
P.append(dict(q='4',
 rec='"The circle x² + y² − 6x + 4y + k = 0 has radius 5. Determine the value of k": complete the square to reach (x − a)² + (y − b)² = r², then set r² = 25.',
 plan=['Complete the square in x and y.', 'Right-hand side = 13 − k = 25.'],
 lines=[
  ('(x − 3)² − 9 + (y + 2)² − 4 + k = 0', 'M1*', 'S-COORD-013', 'Completing the square for both x and y: (x ± 3)² + (y ± 2)² + ….'),
  ('(x − 3)² + (y + 2)² = 13 − k, so 13 − k = 5² = 25', 'M1dep*', 'S-COORD-014', 'An equation for k using 5 or 5² (13 − k = 5 still earns this M).'),
  ('k = −12', 'A1', 'S-COORD-014', 'cao.')],
 ans='k = −12',
 dl=['13 − k = 5 (using r, not r²) gives k = 8: A0.', 'Sign errors when moving the −9 and −4 across.'],
 chk='x² + y² − 6x + 4y − 12 = 0 → (x − 3)² + (y + 2)² = 25 ✓.'))
P.append(dict(q='5(a)(i)',
 rec='"y is inversely proportional to x" means y = k/x for a constant k; "determine the equation of the gradient function" means find dy/dx as a function of x.',
 plan=['y = k/x; use (1, −½) to find k.', 'Differentiate y = −½x⁻¹.'],
 lines=[
  ('y = k/x', 'M1', 'S-ALG-038', 'Inverse proportion model (any letter except x, y for the constant).'),
  ('Through (1, −½): −½ = k/1 ⇒ k = −½, so y = −1/(2x)', 'A1', 'S-ALG-038', 'Correct k.'),
  ('y = −½x⁻¹ ⇒ dy/dx = ½x⁻² = 1/(2x²)', 'A1ft', 'S-CAL-006', 'Correct differentiation of your y, with your k substituted and the notation dy/dx (or f′(x)) shown.')],
 ans='dy/dx = 1/(2x²)',
 dl=['Starting from y = 1/x or y = mx + c.', 'Finding a tangent equation instead of the gradient FUNCTION.', 'Losing the sign: d/dx(−½x⁻¹) = +½x⁻².', 'No dy/dx (or f′(x)) label on the answer.'],
 chk='The curve C (in quadrant 4 and 2) is increasing on each branch, so the gradient should be positive: 1/(2x²) > 0 ✓.'))
P.append(dict(q='5(a)(ii)',
 rec='"Sketch this gradient function": y = 1/(2x²) is a k/x² curve with k > 0 — always positive, symmetric about the y-axis.',
 plan=['Two branches, quadrants 1 and 2, mirror images in the y-axis.', 'Both axes are asymptotes; curves reach the edges of the axes.'],
 lines=[('[Sketch] y = 1/(2x²): branches in quadrants 1 and 2 only, symmetric about the y-axis, approaching both axes without touching, extending to the ends of the axes', 'B1ft', 'S-CAL-017', 'Correct symmetric shape, not touching the axes, asymptotes clearly the axes, not finite (follow-through for any k/x² with k > 0).')],
 ans='Symmetric k/x²-type curve in quadrants 1 and 2 with the axes as asymptotes.',
 dl=['Branches in quadrants 3 and 4 (that would be a negative gradient).', 'Curves touching the axes or lacking symmetry.'],
 chk='At x = ±1 the sketch should be at the same height (½) ✓ — symmetry.'))
P.append(dict(q='5(b)',
 rec='"State what feature of your sketch … corresponds to" no stationary points: a stationary point is where dy/dx = 0, i.e. where the gradient graph meets the x-axis.',
 plan=['Name the feature: the gradient graph never meets the x-axis.'],
 lines=[('The graph of the gradient function never intersects (or touches) the x-axis, so dy/dx is never 0.', 'B1', 'S-CAL-017', 'The idea of the gradient curve not meeting / crossing / touching the x-axis.')],
 ans='The gradient-function graph does not meet the x-axis (dy/dx ≠ 0 for all x).',
 dl=['Vague answers ("it has asymptotes") — examiners wanted the x-axis point specifically.'],
 chk='Does your sentence mention the x-axis of the gradient graph?'))
P.append(dict(q='5(c)',
 rec='"C is translated by the vector (−2, 0). Find the equation of the curve": a translation by (a, 0) replaces x with (x − a); here a = −2, so x becomes x + 2.',
 plan=['Replace x by x + 2 in y = −1/(2x).', 'Write "y =".'],
 lines=[
  ('Replace x with x + 2: y = −1/(2(x + 2))', 'M1', 'S-ALG-049', 'Your y = f(x) with x replaced by x ± 2.'),
  ('y = −1/(2(x + 2))  (or y = −1/(2x + 4))', 'A1', 'S-ALG-049', 'Correct, with "y =".')],
 ans='y = −1/(2(x + 2))',
 dl=['Using (x − 2): that moves the curve RIGHT.', 'y = −1/(2x) − 2: a vertical shift.', 'Translating the gradient function instead of C.', 'Untidy forms like −0.5/(x + 2) were frowned on; omitting "y =".'],
 chk='The point (1, −½) should move to (−1, −½): −1/(2(1)) = −½ ✓.'))
P.append(dict(q='6(a)',
 rec='"State the x-coordinate of point A": A is where y = 2log₂x meets the x-axis, i.e. y = 0. log₂1 = 0 because 2⁰ = 1.',
 plan=['2log₂x = 0 ⇒ log₂x = 0 ⇒ x = 2⁰.'],
 lines=[('2log₂x = 0 ⇒ x = 2⁰ = 1', 'B1', 'S-EXPLOG-002', 'cao, x = 1 (or (1, 0)).')],
 ans='x = 1',
 dl=['x = 2 (confusing the base with the answer).'],
 chk='2log₂1 = 2 × 0 = 0 ✓.'))
P.append(dict(q='6(b)',
 rec='"Determine the x-coordinate of point B": B is where y = log₂(x − 3/2) + 3 meets the x-axis. Isolate the log, then use the definition log₂N = c ⇔ N = 2ᶜ.',
 plan=['Set y = 0 and isolate the log.', 'Remove logs: x − 3/2 = 2⁻³.', 'Solve.'],
 lines=[
  ('log₂(x − 3/2) + 3 = 0 ⇒ log₂(x − 3/2) = −3', 'M1', 'S-EXPLOG-006', 'Set equal to 0 and isolate the whole log term.'),
  ('x − 3/2 = 2⁻³ = 1/8', 'M1', 'S-EXPLOG-006', 'Correctly removing logs.'),
  ('x = 13/8 = 1.625', 'A1', 'S-EXPLOG-006', 'cao (13/8 exact; 1.63 condoned).')],
 ans='x = 13/8 (1.625)',
 dl=['Splitting log₂(x − 3/2) into log₂x − log₂(3/2): there is no such law, and it scored zero.', '2⁻³ = −8 or −6: it is 1/8.'],
 chk='log₂(1/8) + 3 = −3 + 3 = 0 ✓.'))
P.append(dict(q='6(c)',
 rec='"By solving an equation involving logarithms, show that the x-coordinate of C is 2": C is where the two curves meet, so set 2log₂x = log₂(x − 3/2) + 3 and use log laws to get a quadratic.',
 plan=['2log₂x = log₂x² (power law).', 'Collect logs: log₂(x²/(x − 3/2)) = 3.', 'Remove logs: x² = 8(x − 3/2).', 'Solve x² − 8x + 12 = 0, pick x = 2.'],
 lines=[
  ('2log₂x = log₂x²', 'B1', 'S-EXPLOG-004', 'Power law n log a = log aⁿ.'),
  ('log₂x² − log₂(x − 3/2) = 3 ⇒ log₂(x²/(x − 3/2)) = 3', 'M1', 'S-EXPLOG-005', 'Subtraction (or addition) law to combine (or write 3 = log₂8).'),
  ('x²/(x − 3/2) = 2³ ⇒ x² = 8x − 12 ⇒ x² − 8x + 12 = 0', 'M1', 'S-EXPLOG-006', 'Remove logs correctly and rearrange to a three-term quadratic.'),
  ('(x − 2)(x − 6) = 0 ⇒ x = 2 or 6; the curves meet twice, and C (the vertex of the sail next to A and B) is at x = 2', 'A1', 'S-ALG-011', 'AG: sufficient working shown. If solved by calculator, both x = 2 and x = 6 must be seen and x = 2 chosen.')],
 ans='x = 2 (shown; x = 6 is the other intersection, not C)',
 dl=['Not converting 2log₂x to log₂x² (examiners: this was the main block).', 'Splitting log₂(x − 3/2) again.', 'Not choosing x = 2 from the two roots.'],
 chk='At x = 2: 2log₂2 = 2 and log₂(0.5) + 3 = −1 + 3 = 2 ✓.'))
P.append(dict(q='6(d)',
 rec='"Calculate by how much the area is over-estimated or under-estimated when the curved edges … are modelled as straight lines": straight edges make triangle ABC. Compare its area with 0.656 and say which way.',
 plan=['C = (2, 2) — y from y = 2log₂2.', 'Triangle base AB = 1.625 − 1, height = y of C.', 'Compare ½bh with 0.656; state under/over.'],
 lines=[
  ('y-coordinate of C: y = 2log₂2 = 2', 'B1', 'S-EXPLOG-002', 'y of C is 2 (soi = "seen or implied").'),
  ('Triangle area = ½ × AB × height = ½(1.625 − 1)(2) = 0.625', 'M1*', 'S-COORD-022', 'Correct triangle area with your x of B and y of C; base AB lies on the x-axis so ½bh is simplest.'),
  ('0.656 − 0.625 = 0.031', 'M1dep*', 'S-EXAM-003', 'The difference between your value and 0.656.'),
  ('The straight-line model UNDER-estimates the area by 0.031 units²', 'A1', 'S-EXAM-003', 'cao: both the number and the word "under-estimate" (0.026 from x = 1.63 also allowed; 4.73% or 3.96% accepted).')],
 ans='Under-estimate by 0.031 units²',
 dl=['Forgetting to say "under-estimate".', 'Going via the cosine rule or ½ab sin C — valid but slow and error-prone; examiners recommended ½bh.', 'Not actually computing the difference.'],
 chk='0.625 < 0.656, so the model gives too little: under-estimate ✓.'))
P.append(dict(q='7(a)',
 rec='"Show that cos AOB = −2√5/25" for a parallelogram with OA and OB given as vectors: find the three side lengths of triangle OAB exactly, then use the cosine rule. Given answer, so exact surd working throughout.',
 plan=['AB = OB − OA.', 'Lengths |OA|, |OB|, |AB| with Pythagoras.', 'Cosine rule rearranged for cos AOB.', 'Simplify the surd to −2√5/25.'],
 lines=[
  ('AB = OB − OA = (4i − 3j) − (2i + 4j) = 2i − 7j', 'M1', 'S-VEC-002', 'Correct method for AB (or BA).'),
  ('|AB| = √(2² + 7²) = √53', 'A1', 'S-VEC-003', 'cao (or |AB|² = 53).'),
  ('|OA| = √(4 + 16) = √20, |OB| = √(16 + 9) = 5', 'B1', 'S-VEC-003', 'Correct lengths (or their squares).'),
  ('cos AOB = (20 + 25 − 53)/(2 × √20 × 5)', 'M1', 'S-VEC-011', 'Correct use of the cosine rule with your lengths.'),
  ('= −8/(10√20) = −4/(5 × 2√5) = −2/(5√5) = −2√5/25', 'A1', 'S-VEC-011', 'AG: show the surd simplification (√20 = 2√5, then rationalise).')],
 ans='cos AOB = −2√5/25 (shown)',
 dl=['Calculating angles with inverse tan and decimals: a calculator angle cannot show an exact result (scored zero).', 'AB = OA + OB (wrong direction).', 'Not showing how −8/(10√20) becomes −2√5/25.'],
 chk='Dot-product check: (2)(4) + (4)(−3) = −4 and −4/(√20 × 5) = −2√5/25 ✓.'))
P.append(dict(q='7(b)',
 rec='"Hence find the exact value of sin AOB": use sin² + cos² = 1 with the exact cosine. "Exact" means surds, not decimals. sin is positive for any angle of a triangle (0° to 180°).',
 plan=['sin² = 1 − cos² = 1 − 20/625.', 'Square root and simplify.'],
 lines=[
  ('sin²AOB = 1 − (−2√5/25)² = 1 − 20/625 = 605/625 = 121/125', 'M1', 'S-TRIG-026', 'Using cos²X + sin²X = 1 with cos X = −2√5/25.'),
  ('sin AOB = √(121/125) = 11/(5√5) = 11√5/25', 'A1', 'S-TRIG-026', 'Exact value (or exact equivalent); no justification needed for the positive root.')],
 ans='sin AOB = 11√5/25',
 dl=['A decimal (0.984) is not exact — the most common error reported.'],
 chk='(11√5/25)² + (2√5/25)² = 605/625 + 20/625 = 1 ✓.'))
P.append(dict(q='7(c)',
 rec='"Determine the area of OACB" (a parallelogram): it is two copies of triangle OAB, so area = 2 × ½|OA||OB| sin AOB.',
 plan=['Area = 2 × ½ × √20 × 5 × 11√5/25.'],
 lines=[
  ('Area = 2 × ½ × √20 × 5 × (11√5/25)', 'M1', 'S-TRIG-028', 'Use of A = ½ab sin C (or equivalent) with OA, OB and sin AOB, doubled for the parallelogram.'),
  ('= 5 × 2√5 × 11√5/25 = 22', 'A1', 'S-TRIG-028', 'cao (awrt 22.0 condoned).')],
 ans='22',
 dl=['Giving only the triangle (11).', 'Multiplying the side lengths without sin.'],
 chk='Cross-product check: |2 × (−3) − 4 × 4| = |−6 − 16| = 22 ✓.'))
P.append(dict(q='8(a)',
 rec='"Use differentiation from first principles to determine … f′(x)" for f(x) = ax² + bx: use the definition f′(x) = lim_{h→0} [f(x + h) − f(x)]/h.',
 plan=['Expand f(x + h).', 'Subtract f(x).', 'Divide by h.', 'Take the limit h → 0, written explicitly.'],
 lines=[
  ('f(x + h) = a(x + h)² + b(x + h) = ax² + 2axh + ah² + bx + bh', 'M1', 'S-CAL-001', 'Considers f(x + h) and attempts to expand the squared bracket.'),
  ('f(x + h) − f(x) = 2axh + ah² + bh', 'A1', 'S-CAL-002', 'Correct simplified numerator — keep the a on ah², and subtract BOTH terms of f(x).'),
  ('[f(x + h) − f(x)]/h = 2ax + ah + b', 'A1', 'S-CAL-002', 'Correct simplified quotient.'),
  ('f′(x) = lim_{h→0} (2ax + ah + b) = 2ax + b', 'A1', 'S-CAL-003', 'cao; the limit must be explicit (not just "h = 0").')],
 ans='f′(x) = 2ax + b',
 dl=['−(ax² + bx) written as −ax² + bx.', 'h² instead of ah².', 'Writing "h = 0" instead of the limit.'],
 chk='Power rule: d/dx(ax² + bx) = 2ax + b ✓.'))
P.append(dict(q='8(b)',
 rec='"Given that the area of the shaded region is 9 … and the gradient of this tangent is −3/4, determine the value of k": two unknowns a, b need two equations — one from the area (integral), one from the gradient (f′(4) using (a)). Then build the tangent at x = 4 and find its x-intercept.',
 plan=['∫₁⁴ (ax² + bx) dx = 9 → 21a + 7.5b = 9.', 'f′(4) = 8a + b = −0.75.', 'Solve: a = −0.375, b = 2.25.', 'y at x = 4 is 3; tangent y − 3 = −0.75(x − 4); set y = 0.'],
 lines=[
  ('∫(ax² + bx) dx = ⅓ax³ + ½bx²', 'M1*', 'S-CAL-021', 'Attempt to integrate with at least one term correct.'),
  ('[⅓ax³ + ½bx²]₁⁴ = (64a/3 + 8b) − (a/3 + b/2) = 21a + 15b/2', 'M1dep*', 'S-CAL-026', 'Correct use of the limits 1 and 4 (need not be simplified).'),
  ('21a + 15b/2 = 9', 'M1', 'S-CAL-027', 'An equation in a and b from the area (dependent on both previous M marks).'),
  ('f′(4) = 2a(4) + b = 8a + b = −0.75', 'B1', 'S-CAL-009', 'Correct second equation using f′(x) = 2ax + b.'),
  ('a = −0.375, b = 2.25', 'A1', 'S-ALG-023', 'Both values (calculator allowed, oe −3/8, 9/4).'),
  ('At x = 4: y = −0.375(16) + 2.25(4) = 3; tangent: y − 3 = −0.75(x − 4)', 'M1', 'S-CAL-010', 'Tangent at x = 4 using 4, −0.75 and your y (dependent on all previous M marks); or −(their y)/(k − 4) = −0.75.'),
  ('y = 0: −3 = −0.75(k − 4) ⇒ k − 4 = 4 ⇒ k = 8', 'A1', 'S-CAL-010', 'Correct value.')],
 ans='k = 8',
 dl=['Missing the second equation (the gradient condition) — examiners say many stopped here.', 'Treating y = 2ax + b as the tangent line: it is the gradient function.', 'Forgetting to find y at x = 4 before writing the tangent.', 'Sign error with the lower limit.'],
 chk='Area: 21(−0.375) + 7.5(2.25) = −7.875 + 16.875 = 9 ✓; gradient 8(−0.375) + 2.25 = −0.75 ✓.'))
P.append(dict(q='9',
 rec='"Two forces … act on a particle P of mass 4 kg. Given that the acceleration … calculate F": Newton\'s second law in vector form: (sum of forces) = m × (acceleration vector).',
 plan=['F + (3i + 2j) = 4(−2i + 3j).', 'Rearrange for F, component by component.'],
 lines=[
  ('F + (3i + 2j) = 4(−2i + 3j)', 'M1', 'S-MECH-034', 'F = ma with the correct number of terms (resultant = both forces). Column vectors allowed.'),
  ('F = (−8i + 12j) − (3i + 2j) = −11i + 10j N', 'A1', 'S-MECH-034', 'cao; a magnitude found afterwards is ignored (isw).')],
 ans='F = (−11i + 10j) N',
 dl=['Adding 3i + 2j instead of subtracting.', 'Using magnitudes |a| in F = ma instead of the vectors.'],
 chk='(−11 + 3)i + (10 + 2)j = −8i + 12j = 4(−2i + 3j) ✓.'))
P.append(dict(q='10',
 rec='"Projected vertically upwards from a point 2 m above … ground", "takes t seconds to reach the ground": constant acceleration g downwards for the whole flight, so one suvat equation covers up AND down, if signs are consistent.',
 plan=['Upwards positive. u = +3.5, a = −9.8 (g = 9.8), s = −2 (the ground is 2 m BELOW the start).', 's = ut + ½at² → quadratic in t.', 'Take the positive root.'],
 lines=[
  ('Upwards positive: u = 3.5, a = −9.8, s = −2', 'M1', 'S-MECH-006', 'Use of s = ut + ½at² with s = ±2, u = ±3.5, a = ±g and t the total time (signs must be consistent for the A1). Splitting into up and down stages also earns full marks if complete.'),
  ('−2 = 3.5t + ½(−9.8)t² ⇒ 4.9t² − 3.5t − 2 = 0', 'A1', 'S-MECH-006', 'Correct equation (need not be simplified).'),
  ('t = (3.5 + √(3.5² + 4 × 4.9 × 2))/9.8 = 1.09 s (the other root is negative)', 'A1', 'S-MECH-005', 'Positive root only, 1.0890… to 3 s.f. (calculator allowed).')],
 ans='t = 1.09',
 dl=['Taking s = +2 with u = +3.5 and a = −9.8: the ball ends BELOW the start, so s = −2 when up is positive.', 'Initial velocity in the same direction as the displacement (examiners).', 'In a split method, forgetting the time going up.'],
 chk='Split check: up for 3.5/9.8 = 0.357 s, rising 0.625 m; falls 2.625 m from rest: √(2 × 2.625/9.8) = 0.732 s; total 1.089 s ✓.'))
P.append(dict(q='11(a)',
 rec='"State the acceleration of P at time T", where T is the time of maximum velocity: at a maximum of v, the gradient dv/dt (= acceleration) is zero.',
 plan=['State 0 with units.'],
 lines=[('a = 0 m s⁻² (v is a maximum, so dv/dt = 0)', 'B1', 'S-MECH-018', '0 — a value, not an expression.')],
 ans='0 m s⁻²',
 dl=['Writing an expression for a instead of the value 0.'],
 chk='The v–t graph is flat at its peak ✓.'))
P.append(dict(q='11(b)',
 rec='"Determine the value of T" (max velocity), with DR: expand v, differentiate, set dv/dt = 0, solve BY HAND, and give a reason for choosing between the two roots.',
 plan=['Expand v = −t³ + 11t² − 24t.', 'dv/dt = −3t² + 22t − 24 = 0.', 'Factorise: (3t − 4)(t − 6) = 0.', 'From the graph the maximum is after t = 3 (where v changes from negative to positive), so T = 6.'],
 lines=[
  ('v = t(−t² + 11t − 24) = −t³ + 11t² − 24t', 'B1', 'S-ALG-007', 'Expand and simplify v correctly.'),
  ('dv/dt = −3t² + 22t − 24', 'M1', 'S-MECH-015', 'Differentiate your cubic correctly.'),
  ('3t² − 22t + 24 = 0', 'M1', 'S-MECH-018', 'Set your quadratic equal to 0.'),
  ('(3t − 4)(t − 6) = 0 ⇒ t = 4/3 or t = 6', 'M1', 'S-ALG-011', 'Factorise (or formula) by hand — DR.'),
  ('From the sketch T > 3 (t = 4/3 is where v is a minimum, while v < 0), so T = 6', 'A1', 'S-EXAM-001', 'Correct T with a reason why T ≠ 4/3; any working used for the reason must be accurate.')],
 ans='T = 6',
 dl=['Calculator roots with no factorisation under DR.', 'No reason for rejecting 4/3.'],
 chk='v(6) = 6 × 3 × 2 = 36 > 0 and v(4/3) < 0 ✓, so 6 gives the maximum.'))
P.append(dict(q='11(c)',
 rec='"Total distance that P travels between t = 0 and t = T": v < 0 for 0 < t < 3 and v > 0 for 3 < t < 6, so P reverses at t = 3. Distance = sum of the SIZES of the displacements on each side.',
 plan=['∫₀³ v dt (negative).', '∫₃⁶ v dt (positive).', 'Add the magnitudes.'],
 lines=[
  ('∫₀³ (−t³ + 11t² − 24t) dt and ∫₃⁶ (−t³ + 11t² − 24t) dt', 'M1', 'S-MECH-019', 'Attempt at the two separate integrals (may be by calculator).'),
  ('= −117/4 and 261/4', 'A1', 'S-MECH-019', 'Both values; the first is negative because P moves in the negative x-direction then.'),
  ('Total distance = 117/4 + 261/4 = 94.5 m', 'A1', 'S-MECH-019', 'cao.')],
 ans='94.5 m',
 dl=['A single integral from 0 to 6 gives 36 (displacement) — a common error.', 'Wrong split limits (split where v = 0, i.e. t = 3).'],
 chk='94.5 ≥ |36| ✓ and 261/4 − 117/4 = 36 ✓.'))
P.append(dict(q='12(a)',
 rec='"Find the magnitude of the normal reaction force acting on Q" in equilibrium: P (4 kg) hangs still, so the tension T = 4g; Q (6 kg) rests on the plane with T pulling up and R pushing up against its weight 6g.',
 plan=['P: T = 4g.', 'Q: R + T = 6g ⇒ R = 2g.'],
 lines=[('P in equilibrium: T = 4g. Q, upwards: R + 4g = 6g ⇒ R = 2g = 19.6 N', 'B1', 'S-MECH-022', 'cao 19.6 N (oe 2g), with g = 9.8.')],
 ans='19.6 N',
 dl=['Answering 6g = 58.8 N (forgetting the tension pulls Q up) — examiners say this was the usual error.'],
 chk='Forces on Q: up 39.2 + 19.6 = 58.8 = 6 × 9.8 down ✓.'))
P.append(dict(q='12(b)',
 rec='"Determine the magnitude of the force exerted on the pulley by the string": P is now 8 kg, so P falls and Q rises with the same acceleration a (inextensible string) and the same tension T (light string, smooth pulley). Both string sections pull DOWN on the pulley, so the force on it is 2T.',
 plan=['g = 9.8. For P take downwards positive; for Q take upwards positive (the directions each moves).', 'N2L for each particle.', 'Eliminate a to find T.', 'Force on pulley = 2T.'],
 lines=[
  ('P (8 kg), down positive: 8g − T = 8a', 'M1*', 'S-MECH-027', 'N2L for P or Q with the correct number of terms (M0 if a mass has g included, e.g. 8g × a).'),
  ('Q (6 kg), up positive: T − 6g = 6a', 'A1', 'S-MECH-027', 'Both equations correct.'),
  ('a = (8g − T)/8 ⇒ T − 6g = ¾(8g − T) ⇒ 4T − 24g = 24g − 3T ⇒ T = 48g/7 = 67.2 N', 'M1dep*', 'S-MECH-028', 'Eliminate a to get an equation in T only (or find a = g/7 = 1.4 first).'),
  ('Force on pulley = 2T (two vertical string sections, each with tension T)', 'B1', 'S-MECH-029', '2T stated anywhere, or 2 × (your T) seen.'),
  ('= 2 × 67.2 = 134 N', 'A1', 'S-MECH-029', 'awrt 134 N (134.4).')],
 ans='134 N (134.4 N)',
 dl=['Giving T = 67.2 N as the force on the pulley (examiners: few realised it is 2T).', 'Keeping P\'s mass as 4 kg.', 'Writing 8 (a mass) where 8g (a weight) is needed.'],
 chk='a = 1.4: P: 78.4 − 67.2 = 11.2 = 8 × 1.4 ✓; Q: 67.2 − 58.8 = 8.4 = 6 × 1.4 ✓.'))
P.append(dict(q='12(c)',
 rec='"Total distance travelled by Q … until Q first comes momentarily to rest": stage 1, Q rises 1.75 m with a = 1.4 while P falls to the plane; stage 2, the string goes slack and Q moves freely under gravity (a = −g) until v = 0.',
 plan=['a = 1.4 (from (b)).', 'Stage 1: v² = 0 + 2(1.4)(1.75) → speed of Q when P lands.', 'Stage 2 (up positive): 0 = v² + 2(−9.8)s → extra rise s.', 'Total = 1.75 + s.'],
 lines=[
  ('a = g/7 = 1.4 m s⁻²', 'B1', 'S-MECH-028', 'Correct a.'),
  ('Stage 1: v² = u² + 2as = 0 + 2(1.4)(1.75) = 4.9', 'M1*', 'S-MECH-030', 'v² = u² + 2as with u = 0 to find Q\'s speed (or speed²) after rising 1.75 m.'),
  ('Stage 2, string slack, up positive: 0 = 4.9 + 2(−9.8)s ⇒ s = 0.25 m', 'M1dep*', 'S-MECH-006', 'v² = u² + 2as with v = 0 and a = ±g: Q is now a free particle, only its weight acts.'),
  ('Total distance = 1.75 + 0.25 = 2 m', 'A1', 'S-MECH-030', 'cao (awrt 2.0).')],
 ans='2 m',
 dl=['Keeping a = 1.4 after P hits the plane: once the string is slack, Q\'s acceleration is g downwards.', 'Stopping at 1.75 m.', 'Combining distances wrongly, e.g. 2 × 0.25 + 1.75.'],
 chk='Q is assumed not to reach the pulley (given), and 0.25 m extra rise is small compared with 1.75 m, reasonable since the speed is only √4.9 ≈ 2.2 m s⁻¹ ✓.'))
P.append(dict(q='12(d)',
 rec='"State one factor that could account for" Q travelling less far than predicted: name a force or effect the model ignored that would reduce the motion.',
 plan=['Name one modelling assumption that fails, e.g. air resistance.'],
 lines=[('Air resistance acting on P and Q (or: the pulley is not smooth, so there is friction at the pulley).', 'B1', 'S-MECH-042', 'Any correct factor: air resistance, pulley friction, string not light, string not inextensible, P and Q not particles, wind. If several are given, all must be correct.')],
 ans='Air resistance (or friction at the pulley).',
 dl=['"Use a more accurate value of g" scores B0.', 'Listing a wrong factor alongside a right one loses the mark.'],
 chk='Does your factor make the predicted distance smaller? Air resistance opposes motion ✓.'))

build('p2-jun2022', P)
