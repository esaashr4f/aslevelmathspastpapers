import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1',
 rec='"Determine the equation of the line that passes through (1, 3) and is perpendicular to 3x + 6y − 5 = 0", integer form: rearrange to read the gradient, take the negative reciprocal (m₁m₂ = −1), then y − y₁ = m(x − x₁).',
 plan=['y = 5/6 − ½x, gradient −½.', 'Perpendicular gradient 2.', 'y − 3 = 2(x − 1), rearrange to = 0.'],
 lines=[
  ('3x + 6y − 5 = 0 ⇒ y = 5/6 − ½x, so the gradient is −½', 'M1*', 'S-COORD-005', 'Rearrange to find the gradient of the given line (may be implied later).'),
  ('Perpendicular gradient = −1 ÷ (−½) = 2: y − 3 = 2(x − 1)', 'M1dep*', 'S-COORD-006', 'y − 3 = m(x − 1) with m the negative reciprocal of your −½ (or y = mx + c with c found from (1, 3)).'),
  ('2x − y + 1 = 0', 'A1', 'S-COORD-005', 'Form ax + by + c = 0 with integers (multiples such as −6x + 3y − 3 = 0 allowed), www.')],
 ans='2x − y + 1 = 0',
 dl=['Leaving y = 2x + 1 — not the required form (the commonest slip).', 'Reading the gradient as 3 or −3 from the coefficients.', 'Using ½ instead of 2.'],
 chk='(1, 3): 2 − 3 + 1 = 0 ✓; gradients 2 × (−½) = −1 ✓.', skills=['S-COORD-005', 'S-COORD-006', 'S-COORD-004']))
P.append(dict(q='2',
 rec='"Find the perimeter … in the form (a + b√3)", with DR, given AB = 3 − √3 and area 12: BC = area ÷ AB, which has a surd denominator, so rationalise (multiply by the conjugate 3 + √3) with every step shown.',
 plan=['BC = 12/(3 − √3).', 'Multiply top and bottom by 3 + √3.', 'Perimeter = 2AB + 2BC.'],
 lines=[
  ('BC = 12/(3 − √3)', 'B1', 'S-ALG-005', 'Correct expression for BC (area = length × width).'),
  ('BC = 12(3 + √3)/((3 − √3)(3 + √3)) = (36 + 12√3)/(9 − 3) = (36 + 12√3)/6 = 6 + 2√3', 'M1', 'S-ALG-004', 'Multiply numerator and denominator by (3 + √3), getting a two-term numerator and denominator 9 − 3 = 6. DR: this line must be written — examiners gave M0 when 6 + 2√3 came straight from the calculator.'),
  ('Perimeter = 2(3 − √3) + 2(6 + 2√3)', 'M1', 'S-ALG-005', 'Correct perimeter method with your (rationalised) BC.'),
  ('= 6 − 2√3 + 12 + 4√3 = 18 + 2√3 cm', 'A1', 'S-ALG-004', 'a = 18, b = 2.')],
 ans='(18 + 2√3) cm',
 dl=['Writing 12/(3 − √3) = 6 + 2√3 with no rationalising line: B1 M0 M1 A0 (examiners\' exemplar).', 'Stopping at BC instead of the perimeter.', 'Using 12² for the area.'],
 chk='Decimals: AB = 1.268, BC = 9.464, AB × BC = 12.0 ✓; perimeter 2(10.732) = 21.46 = 18 + 3.46 ✓.'))
P.append(dict(q='3(a)',
 rec='"Show that cos CAB = 2/3" from three sides: the cosine rule rearranged, cos A = (b² + c² − a²)/(2bc), where a = BC is the side opposite A.',
 plan=['cos CAB = (AC² + AB² − BC²)/(2 × AC × AB).', 'Simplify step by step.'],
 lines=[
  ('cos CAB = (4² + 9² − 7²)/(2 × 4 × 9)', 'M1', 'S-TRIG-023', 'Correct cosine rule for angle CAB (it need not be the subject).'),
  ('= (16 + 81 − 49)/72 = 48/72 = 2/3', 'A1', 'S-TRIG-023', 'AG: at least one step of simplification between the formula and 2/3 (e.g. 48/72).')],
 ans='cos CAB = 2/3 (shown)',
 dl=['Going straight from the formula to 2/3 with no middle line: A0.', 'Assuming a right angle (4/9 ≠ 2/3 anyway).'],
 chk='7² = 4² + 9² − 2(4)(9)(2/3) = 97 − 48 = 49 ✓.'))
P.append(dict(q='3(b)',
 rec='"Hence find the exact value of sin CAB": use sin² + cos² = 1 with cos = 2/3; any triangle angle is between 0° and 180°, so its sine is positive.',
 plan=['sin² = 1 − 4/9 = 5/9.', 'Positive root.'],
 lines=[
  ('sin²CAB + (2/3)² = 1 ⇒ sin²CAB = 5/9', 'M1', 'S-TRIG-026', 'Correct use of sin²X + cos²X = 1 (or a right triangle with hypotenuse 3 and side 2).'),
  ('sin CAB = √5/3  (positive, as CAB is an angle of a triangle)', 'A1', 'S-TRIG-026', 'cao, exact; "±√5/3" is M1 A0.')],
 ans='sin CAB = √5/3',
 dl=['A decimal (0.745) gains nothing.', 'Leaving ±√5/3.', 'A bare √5/3 with no working scored A0 (examiners) — write the identity line.'],
 chk='(√5/3)² + (2/3)² = 5/9 + 4/9 = 1 ✓.'))
P.append(dict(q='3(c)',
 rec='"Find the exact area of triangle ABC": ½ × (two sides) × sin(included angle) with the exact sine from (b).',
 plan=['Area = ½ × AC × AB × sin CAB.'],
 lines=[
  ('Area = ½ × 4 × 9 × √5/3', 'M1', 'S-TRIG-020', 'Correct ½(AC)(AB) sin CAB with your sine.'),
  ('= 6√5 cm²', 'A1', 'S-TRIG-020', 'cao exact (www).')],
 ans='6√5 cm²',
 dl=['Using 2/3 (the cosine) in place of sin.', 'A decimal 13.4 is not exact.'],
 chk='Heron check: s = 10, √(10 × 3 × 1 × 6) = √180 = 6√5 ✓.'))
P.append(dict(q='4(a)',
 rec='"It is given that f′(2) = 16. Show that k = 3": differentiate f (k is a constant), substitute x = 2 into f′, solve. Given answer: show the substitution line.',
 plan=['f′(x) = 6x² − 2kx + 4.', 'f′(2) = 24 − 4k + 4 = 16.', 'k = 3.'],
 lines=[
  ('f′(x) = 6x² − 2kx + 4', 'M1* A1', 'S-CAL-005', 'M1* attempt to differentiate with at least one of the first two terms right; A1 correct (the constant +k differentiates to 0).'),
  ('f′(2) = 6(2)² − 2(2)k + 4 = 16', 'M1dep*', 'S-CAL-009', 'Use f′(2) = 16 to form a linear equation in k.'),
  ('24 − 4k + 4 = 16 ⇒ −4k = −12 ⇒ k = 3', 'A1', 'S-CAL-009', 'AG: at least one step from the substitution to k = 3.')],
 ans='k = 3 (shown)',
 dl=['Using f(2) = 16 instead of f′(2).', 'Differentiating the constant k to something non-zero.'],
 chk='f′(2) with k = 3: 24 − 12 + 4 = 16 ✓.'))
P.append(dict(q='4(b)',
 rec='"Use the factor theorem to show that (2x + 1) is a factor": (2x + 1) is a factor exactly when f(−½) = 0, since −½ is the root of 2x + 1 = 0. Finish with the conclusion sentence.',
 plan=['Substitute x = −½ into f(x) = 2x³ − 3x² + 4x + 3.', 'Show it equals 0 and conclude.'],
 lines=[
  ('f(−½) = 2(−½)³ − 3(−½)² + 4(−½) + 3 = −¼ − ¾ − 2 + 3', 'M1', 'S-ALG-033', 'Substitute x = −½ into f(x).'),
  ('= 0, therefore (2x + 1) is a factor of f(x).', 'A1', 'S-ALG-033', 'AG: "= 0" AND the conclusion must be written.')],
 ans='f(−½) = 0, so (2x + 1) is a factor.',
 dl=['No concluding statement (examiners: often unsatisfactory).', 'Using long division — the question names the factor theorem.', 'Substituting x = ½.'],
 chk='−0.25 − 0.75 − 2 + 3 = 0 ✓.'))
P.append(dict(q='4(c)',
 rec='"Hence show that the equation f(x) = 0 has only one real root": use the factor (2x + 1) to get the quadratic factor, then show the quadratic has no real roots (discriminant < 0). The only real root is then x = −½.',
 plan=['f(x) = (2x + 1)(x² + bx + 3): compare coefficients.', 'Quadratic x² − 2x + 3.', 'Δ = 4 − 12 = −8 < 0.', 'Conclude: one real root, x = −½.'],
 lines=[
  ('f(x) = (2x + 1)(x² + bx + c)', 'M1*', 'S-ALG-035', 'Attempt to factorise as linear × quadratic (or long division to x² + px + q).'),
  ('= (2x + 1)(x² − 2x + 3)', 'A1', 'S-ALG-035', 'Correct quadratic factor (x² terms: 2b + 1 = −3 ⇒ b = −2; constant c = 3).'),
  ('Discriminant of x² − 2x + 3: Δ = (−2)² − 4(1)(3) = 4 − 12 = −8', 'M1dep*', 'S-ALG-037', 'Correct discriminant of your quadratic (or solve it correctly by any method).'),
  ('Δ < 0, so x² − 2x + 3 = 0 has no real roots; the only real root of f(x) = 0 comes from 2x + 1 = 0, i.e. x = −½. So f(x) = 0 has only one real root.', 'A1', 'S-ALG-037', 'Negative discriminant AND an indication of only one real root (e.g. stating the root x = −½).')],
 ans='f(x) = (2x + 1)(x² − 2x + 3); Δ = −8 < 0, so the only real root is x = −½.',
 dl=['Writing (−2)² as −4.', 'Calling (2x + 1) "the root" — the root is x = −½; a factor is not a root.', 'A calculator sketch or a turning-point argument alone scored nothing.', 'No final sentence about ONE real root.'],
 chk='Expand: (2x + 1)(x² − 2x + 3) = 2x³ − 4x² + 6x + x² − 2x + 3 = 2x³ − 3x² + 4x + 3 ✓.'))
P.append(dict(q='5',
 rec='"Volume of the cuboid is at most 9", "range of possible values of x … in interval notation", DR: "at most" means ≤. Volume = 3(x − 2)(2x + 1). Also every length must be positive: x − 2 > 0.',
 plan=['3(x − 2)(2x + 1) ≤ 9.', 'Expand and simplify: 2x² − 3x − 5 ≤ 0.', 'Factorise: (2x − 5)(x + 1) ≤ 0 ⇒ −1 ≤ x ≤ 5/2.', 'Lengths positive: x > 2.', 'Combine: (2, 5/2].'],
 lines=[
  ('3(x − 2)(2x + 1) ≤ 9', 'M1*', 'S-ALG-030', 'An inequality (or equation) with the three lengths and 9.'),
  ('6x² − 9x − 6 ≤ 9 ⇒ 6x² − 9x − 15 ≤ 0 ⇒ 2x² − 3x − 5 ≤ 0', 'M1dep*', 'S-ALG-030', 'A three-term quadratic with all terms on one side (one sign slip allowed).'),
  ('(2x − 5)(x + 1) ≤ 0, critical values x = 5/2 and x = −1', 'B1', 'S-ALG-027', 'Solving the quadratic by factorisation (by hand — DR).'),
  ('DC = x − 2 must be positive, so x > 2; with −1 ≤ x ≤ 5/2 this gives 2 < x ≤ 5/2', 'A1', 'S-ALG-030', 'λ ≤ x ≤ 5/2 with λ = −1, 0 or 2 (strict/mixed signs allowed here).'),
  ('x ∈ (2, 5/2]', 'A1', 'S-ALG-029', 'cao in interval notation: round bracket ( means 2 is excluded, square bracket ] means 5/2 is included.')],
 ans='(2, 5/2]',
 dl=['Set notation {x : 2 < x ≤ 5/2} instead of the interval notation asked for (examiners: common).', 'Missing that x − 2 > 0, giving [−1, 5/2].', 'Wrong brackets, e.g. [2, 5/2].', 'Calculator-only roots under DR.'],
 chk='x = 2.5: 3(0.5)(6) = 9 ✓ (allowed, "at most"); x = 2: DC = 0, not a cuboid ✓ excluded.'))
P.append(dict(q='6(a)',
 rec='"Stretched by a scale factor 3 in the x-direction": a stretch parallel to the x-axis with factor a replaces x by x/a. So x becomes x/3.',
 plan=['Replace x by x/3; write "y =".'],
 lines=[('y = ln(x/3)  (or y = ln x − ln 3)', 'B2', 'S-ALG-050', 'B2 for a correct equation including "y =". B1 only if "y =" is missing, or for y = ln(3x).')],
 ans='y = ln(x/3)',
 dl=['y = ln(3x): that squashes by ⅓.', 'Writing "f(x) =" or no "y =" (examiners: not credited for B2).', '3 ln x, ln(x − 3), ⅓ ln x are wrong.'],
 chk='(1, 0) on y = ln x should move to (3, 0): ln(3/3) = 0 ✓.'))
P.append(dict(q='6(b)',
 rec='"Describe fully the single transformation" from y = x² + 1 to y = x² − 6x + 8: complete the square to see the new vertex; the shape (x² coefficient 1) is unchanged, so it is a translation. "Fully" = the word translation and the vector.',
 plan=['x² − 6x + 8 = (x − 3)² − 1, vertex (3, −1).', 'Old vertex (0, 1).', 'Vector = (3 − 0, −1 − 1) = (3, −2).'],
 lines=[
  ('x² − 6x + 8 = (x − 3)² − 9 + 8', 'M1', 'S-ALG-013', 'Attempt to complete the square (or differentiate to find the minimum).'),
  ('= (x − 3)² − 1, minimum point (3, −1)', 'A1', 'S-ALG-013', 'Correct completed square (seeing (3, −1) implies M1 A1).'),
  ('Translation …', 'B1', 'S-ALG-053', 'The word "translation" (condone "translate"); not shift/move/transform.'),
  ('… by the vector (3, −2): y = x² + 1 has vertex (0, 1), and (0, 1) + (3, −2) = (3, −1)', 'A1', 'S-ALG-049', 'Correct vector (or words "3 in the positive x-direction and 2 in the negative y-direction").')],
 ans='Translation by vector (3, −2).',
 dl=['Vector (3, −1): forgetting the original curve\'s vertex is at (0, 1), not (0, 0).', '"Shift" or "move".', 'Words like "3 to the right" alone, or "along the axis", are refused.'],
 chk='Replace x by x − 3 and add −2 to y = x² + 1: (x − 3)² + 1 − 2 = x² − 6x + 8 ✓.'))
P.append(dict(q='7(a)',
 rec='"Show that f(x) = 4x² − 24x + 20" from a minimum at (3, −16) and a root at (1, 0): a quadratic with turning point (3, −16) is y = k(x − 3)² − 16; the point (1, 0) fixes k.',
 plan=['y = k(x − 3)² − 16.', 'Put (1, 0): k = 4.', 'Expand.'],
 lines=[
  ('y = k(x − 3)² − 16', 'M1*', 'S-ALG-016', 'Expression from the minimum point with an unknown k (k ≠ 1).'),
  ('0 = k(1 − 3)² − 16 ⇒ 4k = 16 ⇒ k = 4', 'M1dep*', 'S-ALG-016', 'Use (1, 0) to find k.'),
  ('f(x) = 4(x − 3)² − 16 = 4(x² − 6x + 9) − 16 = 4x² − 24x + 20', 'A1', 'S-ALG-016', 'AG: the expansion shown. (Verifying instead must check BOTH that (1, 0) is on the curve AND that (3, −16) is the stationary point.)')],
 ans='f(x) = 4x² − 24x + 20 (shown)',
 dl=['Assuming k = 1.', 'Checking only one condition when verifying.'],
 chk='f(1) = 4 − 24 + 20 = 0 ✓; f′(3) = 24 − 24 = 0 and f(3) = 36 − 72 + 20 = −16 ✓.'))
P.append(dict(q='7(b)',
 rec='"Shaded region … enclosed by the curve, the x-axis, and the line x = a … area 100/3", "exact value of a": the region starts at the second root (x = 5, by symmetry about x = 3) and lies above the x-axis for x > 5. Integrate from 5 to a and set = 100/3.',
 plan=['Other root: 5 (symmetric to 1 about x = 3).', '∫(4x² − 24x + 20) dx = (4/3)x³ − 12x² + 20x.', '[ ]₅ᵃ = 100/3 gives a cubic in a.', 'a³ − 9a² + 15a = 0; a = (9 ± √21)/2; choose a > 5.'],
 lines=[
  ('The curve also meets the x-axis at x = 5 (symmetric with x = 1 about x = 3)', 'B1', 'S-ALG-011', 'Second root (calculator, symmetry or inspection).'),
  ('∫(4x² − 24x + 20) dx', 'M1*', 'S-CAL-021', 'Attempt to integrate: at least one term with power increased and coefficient changed.'),
  ('= (4/3)x³ − 12x² + 20x', 'A1', 'S-CAL-021', 'Correct (unsimplified allowed).'),
  ('((4/3)a³ − 12a² + 20a) − ((4/3)(125) − 12(25) + 100) = 100/3', 'M1dep*', 'S-CAL-027', 'Cubic in a from correct limits 5 and a and the given 100/3 (one slip allowed). The bracket at 5 equals −100/3.'),
  ('(4/3)a³ − 12a² + 20a = 0 ⇒ a³ − 9a² + 15a = 0 ⇒ a(a² − 9a + 15) = 0 ⇒ a = 0 or a = (9 ± √21)/2', 'M1', 'S-ALG-036', 'Solve your cubic (calculator allowed; dependent on both previous M marks).'),
  ('a > 5, so a = (9 + √21)/2', 'A1', 'S-EXAM-001', 'Exact root WITH the justification (the other values 0 and 2.21 are less than 5).')],
 ans='a = (9 + √21)/2',
 dl=['Limits 1 to a or 0 to a.', 'Limits reversed, giving −100/3.', 'A decimal 6.79.', 'No reason for choosing the + root.', 'Integrating x² − 6x + 5 (dropping the 4): special case, max 4.'],
 chk='a = 6.791: (4/3)(313.2) − 12(46.12) + 135.8 ≈ 417.6 − 553.4 + 135.8 ≈ 0 ✓.'))
P.append(dict(q='8(a)',
 rec='"Show that the y-coordinate of P satisfies 3e^(2y) + 4e^y − 39 = 0": eliminate eˣ — make eˣ the subject of the first equation and substitute into the second.',
 plan=['eˣ = 1 + 2e^y.', 'Substitute into 2eˣ + 3e^(2y) = 41 and simplify.'],
 lines=[('eˣ = 1 + 2e^y ⇒ 2(1 + 2e^y) + 3e^(2y) = 41 ⇒ 2 + 4e^y + 3e^(2y) − 41 = 0 ⇒ 3e^(2y) + 4e^y − 39 = 0', 'B1', 'S-ALG-024', 'AG: rearrange, substitute and simplify to the three-term quadratic, all lines shown (www).')],
 ans='3e^(2y) + 4e^y − 39 = 0 (shown)',
 dl=['Taking logs of each term (ln of a sum is not a sum of lns).', 'Skipping the substitution line.'],
 chk='At P (found in (b)): 3(9) + 4(3) − 39 = 0 ✓.'))
P.append(dict(q='8(b)',
 rec='"Hence find the exact coordinates of P", DR: 3e^(2y) + 4e^y − 39 = 0 is a quadratic in u = e^y (since e^(2y) = (e^y)²). Factorise by hand, reject the negative value (e^y > 0 always), then find x.',
 plan=['(3e^y + 13)(e^y − 3) = 0.', 'e^y = 3 only (e^y = −13/3 impossible).', 'y = ln 3.', 'eˣ = 1 + 2(3) = 7 ⇒ x = ln 7.'],
 lines=[
  ('(3e^y + 13)(e^y − 3) = 0', 'B1', 'S-ALG-011', 'Correct factorisation (or the formula with both roots shown).'),
  ('e^y = 3 only, since e^y = −13/3 is impossible (e^y > 0)', 'B1', 'S-ALG-022', 'Correct value stated and the other root rejected (crossing it out is acceptable).'),
  ('y = ln 3', 'M1', 'S-EXPLOG-007', 'Correctly solve e^y = a (a > 0).'),
  ('eˣ − 2(3) = 1 ⇒ eˣ = 7', 'M1', 'S-ALG-025', 'Substitute your e^y (or y) to get an equation in x only.'),
  ('x = ln 7: P(ln 7, ln 3)', 'A1', 'S-ALG-025', 'cao, exact.')],
 ans='P(ln 7, ln 3)',
 dl=['Calculator-solved quadratic with no factorisation under DR.', 'Decimal coordinates (1.95, 1.10).', 'Not rejecting −13/3.', 'Writing ln(3e^(2y)) + ln(4e^y) = ln 39 (invalid log law).'],
 chk='Second curve: 2(7) + 3(9) = 14 + 27 = 41 ✓.'))
P.append(dict(q='9(a)',
 rec='"Find the acceleration … when t = 6" with v given as a function of t: acceleration a = dv/dt.',
 plan=['dv/dt = 0.1t − 0.4.', 'Substitute t = 6.'],
 lines=[
  ('a = dv/dt = 0.1t − 0.4', 'M1', 'S-MECH-015', 'Attempt to differentiate v (one non-zero term right).'),
  ('t = 6: a = 0.6 − 0.4 = 0.2 m s⁻²', 'A1', 'S-MECH-015', '0.2.')],
 ans='0.2 m s⁻²',
 dl=['Substituting t = 6 into v instead of dv/dt.'],
 chk='a is positive at t = 6 (after the minimum at t = 4), so the athlete is speeding up ✓.'))
P.append(dict(q='9(b)',
 rec='"Given that the minimum velocity of the athlete is 6.6 m s⁻¹, show that k = 7.4": the minimum of v is where dv/dt = 0. Work forwards to k — do not start from k = 7.4.',
 plan=['0.1t − 0.4 = 0 ⇒ t = 4.', 'v(4) = 6.6: 0.8 − 1.6 + k = 6.6.', 'k = 7.4.'],
 lines=[
  ('Minimum velocity when a = 0: 0.1t − 0.4 = 0 ⇒ t = 4', 'M1*', 'S-MECH-018', 'Set your acceleration to 0 and solve for t.'),
  ('v(4) = 0.05(4)² − 0.4(4) + k = 6.6', 'M1dep*', 'S-MECH-018', 'Substitute your t into v with v = 6.6.'),
  ('0.8 − 1.6 + k = 6.6 ⇒ k = 6.6 + 0.8 = 7.4', 'A1', 'S-MECH-018', 'AG: enough working to show the result (alternative: set v = 6.6 and require discriminant (−0.4)² − 4(0.05)(k − 6.6) = 0).')],
 ans='k = 7.4 (shown)',
 dl=['Using k = 7.4 to find t = 4 (working backwards) without explaining.', 'Substituting t = 6 from part (a).'],
 chk='v(4) = 0.8 − 1.6 + 7.4 = 6.6 ✓.'))
P.append(dict(q='9(c)',
 rec='"The athlete runs in a straight line from A to B in 13.1 seconds. Calculate the distance AB": v varies with t, so distance = ∫v dt (v > 0 throughout, minimum 6.6), not suvat.',
 plan=['∫₀^13.1 (0.05t² − 0.4t + 7.4) dt (calculator allowed).'],
 lines=[
  ('AB = ∫₀^13.1 (0.05t² − 0.4t + 7.4) dt = [t³/60 − 0.2t² + 7.4t]₀^13.1', 'M1', 'S-MECH-016', 'Correct integral with limits 0 and 13.1 (implied by a correct answer).'),
  ('= 37.47 − 34.32 + 96.94 = 100 m', 'A1', 'S-MECH-016', '100.086… to 3 s.f. or better.')],
 ans='100 m',
 dl=['Using suvat or distance = v × t: acceleration is not constant.'],
 chk='Speeds are between 6.6 and about 10.7, so 13.1 s should give between 86 and 140 m ✓.'))
P.append(dict(q='10(a)',
 rec='"Find the value of t when P and Q have the same velocity": P decelerates uniformly from 15 at 0.4 m s⁻², so v_P = 15 − 0.4t (v = u + at); Q stays at 10.',
 plan=['15 − 0.4t = 10.'],
 lines=[
  ('v_P = 15 − 0.4t', 'M1', 'S-MECH-004', 'Linear expression for P\'s velocity for t < 20.'),
  ('15 − 0.4t = 10 ⇒ t = 12.5', 'A1', 'S-MECH-004', '12.5.')],
 ans='t = 12.5',
 dl=['Confusing "same velocity" with "same position" (that is part (b)).'],
 chk='12.5 < 20, so P is still decelerating then ✓.'))
P.append(dict(q='10(b)',
 rec='"Determine the value of t when Q overtakes P": they started together, so Q overtakes when they have travelled the same distance (area under each v–t graph). P has two phases: decelerating to 7 m s⁻¹ over 20 s, then constant 7.',
 plan=['P\'s speed at t = 20: 15 − 0.4(20) = 7.', 'P\'s distance for t > 20: ½(15 + 7)(20) + 7(t − 20).', 'Q\'s distance: 10t.', 'Equate and solve.'],
 lines=[
  ('Speed of P at t = 20: 15 + (−0.4)(20) = 7 m s⁻¹', 'M1', 'S-MECH-004', 'Attempt at P\'s speed at t = 20.'),
  ('Distance of Q = 10t', 'B1', 'S-MECH-013', 'Q\'s displacement.'),
  ('10t = ½(15 + 7)(20) + 7(t − 20)', 'A1FT', 'S-MECH-013', 'Correct equation with your speed at t = 20 (trapezium area for the first 20 s, then a rectangle).'),
  ('10t = 220 + 7t − 140 ⇒ 3t = 80 ⇒ t = 26.7', 'A1', 'S-MECH-013', '26.7 or better (80/3 accepted).')],
 ans='t = 26.7 (80/3)',
 dl=['10t = 220 + 7t (forgetting that P\'s second phase lasts only t − 20 seconds).', 'Using 15t − 0.2t² beyond t = 20 (P stops decelerating at t = 20).', 'Mixing time origins: measuring from t = 20 and not adding 20 back.'],
 chk='At t = 80/3: Q 266.7 m; P 220 + 7(6.67) = 266.7 m ✓; and Q cannot catch P before t = 20 (P is ahead: at t = 20, P 220 m, Q 200 m) ✓.'))
P.append(dict(q='11(a)',
 rec='"Determine, in terms of g, the tension in the string connecting B and C": three connected particles with TWO different strings, so two different tensions T_AB and T_BC. C (3 kg) is heavier than A (2 kg), so C falls, B slides towards Q, A rises — all with the same acceleration a. B is on a smooth table, so only the tensions act on it horizontally.',
 plan=['Directions of motion positive for each particle.', 'C: 3g − T_BC = 3a; B: T_BC − T_AB = 5a; A: T_AB − 2g = 2a.', 'Add all three: g = 10a ⇒ a = g/10.', 'T_BC = 3g − 3a.'],
 lines=[
  ('C (down +): 3g − T_BC = 3a;  B (towards Q +): T_BC − T_AB = 5a;  A (up +): T_AB − 2g = 2a', 'M1* A1', 'S-MECH-027', 'M1* N2L for at least one particle (sign errors condoned; using one T for both strings is condoned for this M1 only). A1 all three equations correct.'),
  ('Add: 3g − 2g = (3 + 5 + 2)a ⇒ a = g/10', 'M1dep*', 'S-MECH-028', 'Solve simultaneously for a or a tension (whole-system equation g = 10a is the alternative route).'),
  ('T_BC = 3g − 3(g/10) = 27g/10', 'A1', 'S-MECH-028', 'cao in terms of g (2.7g accepted; 26.46 is not "in terms of g").')],
 ans='T_BC = 27g/10 (= 2.7g)',
 dl=['One tension T for both strings (examiners: the main error).', 'Giving 26.46 N when "in terms of g" was asked.'],
 chk='T_AB = 2g + 2(g/10) = 2.2g; B: 2.7g − 2.2g = 0.5g = 5(g/10) ✓.'))
P.append(dict(q='11(b)',
 rec='"After 3 seconds the string connecting A and B breaks. B reaches Q after a further 2 seconds. Determine the distance PQ": stage 1 (a = g/10 for 3 s) gives distance and speed; stage 2 has only B and C connected, so recompute a with N2L; then PQ = 5 (start) + stage 1 + stage 2.',
 plan=['g = 9.8. Stage 1: s₁ = ½(0.98)(3²) = 4.41 m, v = 0.98 × 3 = 2.94 m s⁻¹.', 'Stage 2: C: 3g − T = 3a₁; B: T = 5a₁ ⇒ a₁ = 3g/8 = 3.675.', 's₂ = 2.94(2) + ½(3.675)(2²) = 13.23 m.', 'PQ = 5 + 4.41 + 13.23.'],
 lines=[
  ('Stage 1 (a = g/10 = 0.98): s₁ = ½ × 0.98 × 3² = 4.41 m', 'B1FT', 'S-MECH-004', 'Distance of B in the first 3 s using your acceleration from (a) (not ±g).'),
  ('Stage 2, A gone: C (down +): 3g − T = 3a₁;  B (towards Q +): T = 5a₁', 'M1*', 'S-MECH-030', 'N2L for both B and C after the break (B now has only T_BC acting horizontally).'),
  ('Add: 3g = 8a₁ ⇒ a₁ = 3g/8 = 3.675 m s⁻²', 'A1', 'S-MECH-030', 'Correct new acceleration.'),
  ('Speed when the string breaks: v = 0.98 × 3 = 2.94 m s⁻¹', 'B1FT*', 'S-MECH-004', 'Correct (ft) speed of B at the break, from your N2L acceleration.'),
  ('s₂ = 2.94(2) + ½(3.675)(2²) = 5.88 + 7.35 = 13.23 m', 'M1dep*', 'S-MECH-004', 's = ut + ½at² with t = 2, u = your speed and a = your new acceleration.'),
  ('PQ = 5 + 4.41 + 13.23 = 22.64 m', 'A1', 'S-MECH-031', 'B started 5 m from P; 22.6 allowed (www).')],
 ans='PQ = 22.64 m (22.6 m)',
 dl=['Keeping a = g/10 (or using g, or 0) after the break.', 'Forgetting the initial 5 m from P.', 'Leaving out C\'s equation after the break.'],
 chk='Stage 2 acceleration is bigger than stage 1 (3.675 > 0.98), as expected once A stops pulling backwards ✓.'))
P.append(dict(q='11(c)',
 rec='"State what it would mean about the tension in the string connecting B and C if pulley Q could not be assumed to be smooth": a smooth pulley is what lets the tension be the same on both sides.',
 plan=['Say the tension would not be the same throughout the string.'],
 lines=[('The tension would not be the same on both sides of the pulley (not constant throughout the string BC).', 'B1', 'S-MECH-041', 'Any statement that the tension is not constant throughout the string.')],
 ans='The tension in BC would differ on the two sides of pulley Q.',
 dl=['"The tension would increase/decrease" scored nothing (examiners).', 'Talking about acceleration instead of tension.'],
 chk='Your sentence says the tension VARIES along the string, not just that it changes size.'))
P.append(dict(q='11(d)',
 rec='"Complete the diagram … showing all the forces acting on B" when the system stays at rest on a ROUGH surface: B is pulled towards Q by T_BC = 3g and towards P by T_AB = 2g, so it would tend to move towards Q; friction opposes that, acting towards P.',
 plan=['Weight down, normal reaction up.', 'T_BC towards Q, T_AB towards P (different labels).', 'Friction towards P.'],
 lines=[('[Diagram of B] weight 5g ↓; normal reaction R ↑; T_BC (= 3g) towards Q; T_AB (= 2g) towards P; friction F (= g) towards P', 'B1', 'S-MECH-023', 'All five forces correct, F acting towards P (left); B0 if the same T is used for both strings. F and R may be shown as one contact force in the correct direction; do not write F = μR.')],
 ans='B: 5g down, R up, T_BC towards Q, T_AB towards P, friction towards P.',
 dl=['Missing friction, weight or reaction (examiners: common).', 'Same label for both tensions.', 'Friction drawn both ways, or towards Q.'],
 chk='Horizontal forces must balance: towards P 2g + g = 3g = towards Q ✓.', skills=['S-MECH-023', 'S-MECH-039']))
P.append(dict(q='11(e)',
 rec='"State the magnitude of the frictional force acting on B. Give a brief justification": the system is at REST, so each hanging particle is in equilibrium (T_AB = 2g, T_BC = 3g), and B\'s horizontal forces balance.',
 plan=['A at rest: T_AB = 2g; C at rest: T_BC = 3g.', 'B: F = T_BC − T_AB.'],
 lines=[('F = g = 9.8 N, because B is in equilibrium: F = T_BC − T_AB, and with everything at rest T_BC = 3g (holding C) and T_AB = 2g (holding A), so F = 3g − 2g = g.', 'B1', 'S-MECH-038', 'Correct value WITH a justification that mentions the tensions in both strings (or the weights of A and C).')],
 ans='g N (9.8 N), since F = T_BC − T_AB = 3g − 2g.',
 dl=['4.9 N from reusing the moving-system tensions of (a) (examiners: common).', 'A value with no justification.', 'Using F = μR — μ is unknown and friction is not necessarily limiting.'],
 chk='This is the static situation: no acceleration, so the tensions equal the hanging weights ✓.'))

build('p2-jun2025', P)
