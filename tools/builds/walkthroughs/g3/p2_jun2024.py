import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1(a)',
 rec='"Write 3x² + 24x + 5 in the form a(x + b)² + c": completing the square with a leading coefficient 3, so take the 3 out of the x terms first.',
 plan=['3x² + 24x = 3(x² + 8x).', 'x² + 8x = (x + 4)² − 16.', 'Multiply back by 3 and add 5.'],
 lines=[
  ('3x² + 24x + 5 = 3(x² + 8x) + 5 = 3[(x + 4)² − 16] + 5', 'B1', 'S-ALG-014', 'a = 3, in the form 3(x ± α)² + … with α ≠ 0 (no marks until an attempt to complete the square).'),
  ('(x + 4)²', 'B1', 'S-ALG-014', 'b = 4: half of 8.'),
  ('= 3(x + 4)² − 48 + 5 = 3(x + 4)² − 43', 'B1', 'S-ALG-014', 'c = −43: the −16 is multiplied by 3 before adding 5.')],
 ans='3(x + 4)² − 43  (a = 3, b = 4, c = −43)',
 dl=['c = −16 + 5 = −11: forgetting to multiply −16 by 3 (the commonest error).', 'c = −43/3, or (x + 12)² / (x + 8)².'],
 chk='Expand: 3(x² + 8x + 16) − 43 = 3x² + 24x + 48 − 43 = 3x² + 24x + 5 ✓.'))
P.append(dict(q='1(b)',
 rec='"State the inequalities that define R, including its boundaries": R is the finite region between the parabola and the x-axis. The parabola dips below the axis between its roots, so R lies BELOW the x-axis and ABOVE the curve.',
 plan=['Below (or on) the x-axis: y ≤ 0.', 'Above (or on) the curve: y ≥ 3x² + 24x + 5.'],
 lines=[
  ('y ≤ 0', 'B1', 'S-ALG-031', 'R is on or below the x-axis (−43 ≤ y ≤ 0 also accepted).'),
  ('y ≥ 3x² + 24x + 5', 'B1', 'S-ALG-031', 'R is on or above the curve. If both are right but strict, special case SC B1 only.')],
 ans='y ≤ 0 and y ≥ 3x² + 24x + 5',
 dl=['Giving only an x-interval (−7.79 ≤ x ≤ −0.21): that is a vertical strip, not the region.', 'Writing x ≤ 0 for y ≤ 0, or inequalities "in R".', 'Strict or reversed signs.'],
 chk='Test the vertex (−4, −43), which is on R\'s boundary: −43 ≤ 0 ✓ and −43 ≥ −43 ✓; test (0, 1), outside: 1 ≤ 0 fails ✓.'))
P.append(dict(q='2(a)',
 rec='"Determine, in degrees, the size of angle DAB" for a parallelogram with area 50 and sides 14 and 5, angle DAB obtuse: area of a parallelogram = ab sin(angle) (two triangles of ½ab sin C). sin gives an acute angle; the obtuse one is 180° minus it.',
 plan=['14 × 5 × sin θ = 50 ⇒ sin θ = 5/7.', 'θ = sin⁻¹(5/7) = 45.58…°.', 'DAB is obtuse: 180° − 45.58…°.'],
 lines=[
  ('Area = 14 × 5 × sin DAB = 50  (i.e. 2 × ½ × 14 × 5 sin θ = 50)', 'M1*', 'S-TRIG-028', 'Correct area equation for the angle or its supplement (or 14 × 5cos α = 50 for the angle with the vertical).'),
  ('sin θ = 5/7 ⇒ θ = sin⁻¹(5/7) = 45.58…°', 'M1dep*', 'S-TRIG-028', 'The acute (or obtuse) angle, 45.6 or better. Since sin(180° − θ) = sin θ, both 45.6° and 134.4° have sine 5/7.'),
  ('Angle DAB is obtuse, so DAB = 180° − 45.58…° = 134.4°', 'A1', 'S-TRIG-028', 'awrt 134.4 (134.415…).')],
 ans='134.4°',
 dl=['Giving the acute 45.6° even though DAB is stated to be obtuse.', 'Using ½ab sin C = 50 (the triangle, not the parallelogram).', '134° only: 1 d.p. was asked.'],
 chk='14 × 5 × sin 134.4° = 70 × 0.714 = 50 ✓.'))
P.append(dict(q='2(b)',
 rec='"Find the length … of the diagonal BD": triangle ABD has sides 14 and 5 with the included angle DAB = 134.4°, so the cosine rule.',
 plan=['BD² = 5² + 14² − 2(5)(14)cos 134.4°.', 'Keep the unrounded angle; give 1 d.p.'],
 lines=[
  ('BD² = 5² + 14² − 2(5)(14)cos 134.415…°', 'M1', 'S-TRIG-022', 'Correct cosine rule with your DAB (M1 even with an acute angle).'),
  ('BD = 17.9 cm', 'A1', 'S-TRIG-022', 'awrt 17.9 (17.86 whether 134.4 or the unrounded angle is used).')],
 ans='17.9 cm',
 dl=['Using sin in the cosine rule, or dropping the 2.', 'Using 45.6° gives 11.1 cm — impossible, as BD must be longer than AB = 14 (it is opposite the obtuse angle).'],
 chk='BD (17.9) is longer than both 14 and 5, as the side opposite an obtuse angle must be ✓.'))
P.append(dict(q='3(a)',
 rec='"Has no real roots. Show that k satisfies 4k² + 16k − 9 > 0": rearrange to ax² + bx + c = 0 first, then use discriminant b² − 4ac < 0. Given answer: show every line, including the sign flip.',
 plan=['Rearrange: kx² + (2k − 3)x + (2k + 1) = 0.', 'Discriminant (2k − 3)² − 4k(2k + 1) < 0.', 'Expand, simplify, multiply by −1 (reversing the inequality).'],
 lines=[
  ('kx² + 2kx − 3x + 2k + 1 = 0, i.e. kx² + (2k − 3)x + (2k + 1) = 0', 'B1', 'S-ALG-018', 'All terms moved to one side correctly.'),
  ('b² − 4ac = (2k − 3)² − 4(k)(2k + 1)', 'M1*', 'S-ALG-018', 'Discriminant with a = k, b = 2k − 3, c = 2k + 1, written on its own (M0 if only inside the quadratic formula); sign errors allowed.'),
  ('No real roots: (2k − 3)² − 4k(2k + 1) < 0', 'M1dep*', 'S-ALG-019', 'Setting the discriminant < 0.'),
  ('4k² − 12k + 9 − 8k² − 4k < 0 ⇒ −4k² − 16k + 9 < 0 ⇒ 4k² + 16k − 9 > 0', 'A1', 'S-ALG-018', 'AG: at least one line of expansion, and every inequality step correct — multiplying by −1 reverses < to >.')],
 ans='4k² + 16k − 9 > 0 (shown)',
 dl=['Applying the discriminant to the equation before collecting the 3x and −1 terms.', 'Sign errors in the rearrangement but still writing the given answer.', 'Forgetting to reverse the inequality when multiplying by −1.'],
 chk='k = 1: original 2x² − x + 3 = 0 has Δ = 1 − 24 < 0 (no roots), and 4 + 16 − 9 = 11 > 0 ✓ consistent.'))
P.append(dict(q='3(b)',
 rec='"Hence find the set of possible values of k … in set notation": solve 4k² + 16k − 9 > 0; positive quadratic, so outside the roots.',
 plan=['Factorise: (2k − 1)(2k + 9) = 0 ⇒ k = ½, −9/2.', '> 0 ⇒ outside: k < −4.5 or k > 0.5.', 'Write with { } and ∪.'],
 lines=[
  ('(2k − 1)(2k + 9) = 0 ⇒ critical values k = 0.5 and k = −4.5', 'B1', 'S-ALG-027', 'Correct critical values (calculator allowed).'),
  ('{k : k < −4.5} ∪ {k : k > 0.5}', 'B1FT', 'S-ALG-029', 'Must be in set notation exactly like this (follow-through your critical values).')],
 ans='{k : k < −4.5} ∪ {k : k > 0.5}',
 dl=['{k > 0.5} ∪ {k < −4.5} (no "k :") and {k : k > 0.5 or k < −4.5} were NOT accepted.', 'Interval notation (−∞, −4.5) ∪ (0.5, ∞) was not accepted.', '∩ instead of ∪.'],
 chk='k = 1: 4 + 16 − 9 = 11 > 0 ✓ (in the set); k = 0: −9 < 0 ✓ (excluded).'))
P.append(dict(q='4(a)',
 rec='"y = √(2x − 1) is stretched by a scale factor ¼ parallel to the x-axis": a stretch parallel to the x-axis with factor 1/a is y = f(ax), so with factor ¼ replace x by 4x.',
 plan=['Replace x by 4x.', 'Simplify and write "y =".'],
 lines=[
  ('Replace x with 4x: y = √(2(4x) − 1)', 'M1', 'S-ALG-050', 'x replaced by 4x or by x/4.'),
  ('y = √(8x − 1)', 'A1', 'S-ALG-050', 'cao, with "y =".')],
 ans='y = √(8x − 1)',
 dl=['Replacing x by x/4 (that is a stretch with factor 4).', 'Omitting "y =".', 'Scaling outside the root.'],
 chk='The point (5, 3) on the original should move to (5/4, 3): √(8 × 1.25 − 1) = √9 = 3 ✓.'))
P.append(dict(q='4(b)',
 rec='"Translated by the vector (−4, 0) … the point on the curve where x = 5 is transformed to the point P": find the point, then move it 4 left. No need for the new equation.',
 plan=['x = 5: y = √(10 − 1) = 3, point (5, 3).', 'Translate: (5 − 4, 3 + 0).'],
 lines=[
  ('At x = 5: y = √(2(5) − 1) = √9 = 3; (5, 3) + (−4, 0) = (1, 3): x-coordinate 1', 'B1', 'S-ALG-052', 'Correct x-coordinate.'),
  ('P = (1, 3)', 'B1', 'S-ALG-052', 'Correct y-coordinate: √ means the positive root, so 3 only ((1, ±3) scores B1 B0 unless −3 is rejected).')],
 ans='P(1, 3)',
 dl=['Writing ±3: the square-root symbol means the positive root.', 'Moving right (x = 9).', 'Building a wrong new equation, e.g. y = √2(x + 4) − 1 (examiners: the usual failure).', 'Writing P as a column vector (SC B1 only).'],
 chk='New curve y = √(2(x + 4) − 1) at x = 1: √9 = 3 ✓.'))
P.append(dict(q='5(a)',
 rec='"The gradient of the tangent is 3", "x-coordinate of P … in the form ln a": set dy/dx = 3. d/dx e^(3x) = 3e^(3x) (chain of the constant 3).',
 plan=['dy/dx = 3e^(3x) − 21.', '3e^(3x) − 21 = 3 ⇒ e^(3x) = 8.', 'Take ln: 3x = ln 8 ⇒ x = ⅓ln 8 = ln 2.'],
 lines=[
  ('dy/dx = 3e^(3x) − 21', 'B1', 'S-EXPLOG-011', 'Correct derivative.'),
  ('3e^(3x) − 21 = 3 ⇒ e^(3x) = 8', 'M1*', 'S-CAL-008', 'Set derivative = 3 and rearrange to e^(3x) = k with k > 0.'),
  ('3x = ln 8', 'M1dep*', 'S-EXPLOG-007', 'Correctly take natural logs of both sides.'),
  ('x = ⅓ln 8 = ln(8^⅓) = ln 2', 'A1', 'S-EXPLOG-007', 'cao in the form ln a (a = 2); uses the power law k ln a = ln aᵏ.')],
 ans='x = ln 2',
 dl=['Stopping at ⅓ln 8 — not the form ln a (examiners: many lost the last mark).', 'd/dx e^(3x) = e^(3x) or 3xe^(3x).', 'Taking ln of each term of 3e^(3x) − 21 = 3.'],
 chk='3e^(3 ln 2) − 21 = 3 × 8 − 21 = 3 ✓.'))
P.append(dict(q='5(b)',
 rec='"Hence determine the equation of the tangent at P … y = 3x + c where c is an exact constant": find y at x = ln 2 exactly (e^(3 ln 2) = 2³ = 8), then use y − y₁ = 3(x − x₁).',
 plan=['y = e^(3 ln 2) − 21 ln 2 − 8 = −21 ln 2.', 'y + 21 ln 2 = 3(x − ln 2).', 'y = 3x − 24 ln 2.'],
 lines=[
  ('y = e^(3 ln 2) − 21 ln 2 − 8 = 8 − 21 ln 2 − 8 = −21 ln 2', 'B1FT', 'S-CAL-010', 'Exact y-coordinate for your x (need not be simplified).'),
  ('y − (−21 ln 2) = 3(x − ln 2)', 'M1', 'S-CAL-010', 'Tangent through (x₁, your y₁) with gradient 3 (or y = 3x + c with c = y₁ − 3x₁).'),
  ('y = 3x − 3 ln 2 − 21 ln 2 = 3x − 24 ln 2', 'A1', 'S-CAL-010', 'c exact: −24 ln 2 (oe, e.g. −ln 2²⁴).')],
 ans='y = 3x − 24 ln 2',
 dl=['A decimal c (−16.6) loses the A1: "exact" was asked.', 'Not simplifying e^(3 ln 2) to 8.'],
 chk='At x = ln 2: 3 ln 2 − 24 ln 2 = −21 ln 2 = y_P ✓.'))
P.append(dict(q='6',
 rec='"Minimum at P where x = 2", "area of the shaded region is 48", "determine the y-coordinate of P": two unknowns a, b need two equations — dy/dx = 0 at x = 2, and the integral from 0 to 2 (the region is BELOW the x-axis, so the integral is −48).',
 plan=['dy/dx = 20x³ + 3ax² + b; at x = 2: 160 + 12a + b = 0.', '∫₀² y dx = 32 + 4a + 2b = −48.', 'Solve: a = −12, b = −16.', 'y(2) = 80 − 96 − 32.'],
 lines=[
  ('dy/dx = 20x³ + 3ax² + b', 'M1*', 'S-CAL-005', 'Attempt to differentiate (at least two terms correct).'),
  ('At x = 2: 160 + 12a + b = 0 ⇒ 12a + b = −160', 'M1dep*', 'S-CAL-013', 'Substitute x = 2 and set the derivative to zero (a minimum is a stationary point).'),
  ('∫(5x⁴ + ax³ + bx) dx', 'M1*', 'S-CAL-021', 'Attempt to integrate: all powers up by 1, at least one term correct.'),
  ('= x⁵ + ax⁴/4 + bx²/2', 'A1', 'S-CAL-021', 'cao (need not be simplified).'),
  ('[x⁵ + ax⁴/4 + bx²/2]₀² = 32 + 4a + 2b = −48 ⇒ 2a + b = −40', 'M1dep*', 'S-CAL-027', 'Limits 0 and 2 and set equal to −48 (the region is under the x-axis, so the integral is negative).'),
  ('Subtract: 10a = −120 ⇒ a = −12, b = −16', 'A1', 'S-ALG-023', 'Both values (calculator allowed).'),
  ('y_P = 5(16) − 12(8) − 16(2) = 80 − 96 − 32 = −48', 'A1', 'S-CAL-012', 'cao, www (without wrong working).')],
 ans='y-coordinate of P is −48',
 dl=['Setting the integral equal to +48 (most common error).', 'Setting d²y/dx² = 0 instead of dy/dx = 0.', 'Stopping at a and b without finding y.'],
 chk='y = 5x⁴ − 12x³ − 16x: y\'(2) = 160 − 144 − 16 = 0 ✓; y(1) = −23 < 0 so the curve is below the axis between 0 and 2 ✓.'))
P.append(dict(q='7(a)(i)',
 rec='"State the greatest value of y" for y = 5 + 3cos(30x + 60)°: cos is at most 1.',
 plan=['5 + 3(1).'],
 lines=[('Greatest y = 5 + 3 × 1 = 8', 'B1', 'S-TRIG-017', '8.')],
 ans='8',
 dl=['6.5, 1 or 6 (seen by examiners).'],
 chk='The graph peaks a little above the y-intercept 5 + 3cos 60° = 6.5 ✓.'))
P.append(dict(q='7(a)(ii)',
 rec='"Determine the value of x for which this greatest value of y occurs" (for 0 ≤ x ≤ 12): cos(30x + 60)° = 1. The angle 30x + 60 runs from 60° to 420°, so the only angle with cosine 1 in that range is 360°. "Determine": show these steps.',
 plan=['cos(30x + 60)° = 1.', '30x + 60 = 360 (the only value in 60°–420°).', 'x = 10.'],
 lines=[
  ('cos(30x + 60)° = 1', 'M1*', 'S-TRIG-018', 'Setting the cosine equal to 1 (may be implied by the next line).'),
  ('For 0 ≤ x ≤ 12, 60 ≤ 30x + 60 ≤ 420, so 30x + 60 = 360', 'M1dep*', 'S-TRIG-018', 'Setting the angle equal to 360.'),
  ('x = 10', 'A1', 'S-TRIG-018', 'From sufficient working; a bare x = 10 scores M0 A0.')],
 ans='x = 10',
 dl=['30x + 60 = 0 ⇒ x = −2 (outside the domain).', 'Writing x = 10 with no working ("Determine").', 'cos(30x + 60) = cos 30x + cos 60 is false.'],
 chk='y(10) = 5 + 3cos 360° = 8 ✓.'))
P.append(dict(q='7(b)',
 rec='"Two points on the curve for which the value of y is 7. Determine the values of x": solve 5 + 3cos(30x + 60)° = 7 with the angle θ = 30x + 60 in 60° to 420°.',
 plan=['cos θ = 2/3; principal value 48.19°.', 'Other angles with cos θ = 2/3: 360° − 48.19° = 311.81°, 360° + 48.19° = 408.19° (both in 60–420; 48.19 is not).', 'x = (θ − 60)/30.'],
 lines=[
  ('5 + 3cos(30x + 60) = 7 ⇒ cos(30x + 60) = 2/3', 'M1', 'S-TRIG-019', 'Rearranged to cos(30x + 60) = k with −1 ≤ k ≤ 1 (sign errors condoned).'),
  ('Principal value: 30x + 60 = cos⁻¹(2/3) = 48.189…°', 'A1', 'S-TRIG-004', 'Principal value (it gives x < 0, so it is not itself a solution).'),
  ('30x + 60 = 360 − 48.189… = 311.810… or 360 + 48.189… = 408.189…', 'M1', 'S-TRIG-002', 'At least one correct value using cosine symmetry: cos(360° ± α) = cos α.'),
  ('x = (311.810… − 60)/30 = 8.39', 'A1', 'S-TRIG-014', 'awrt 8.39.'),
  ('x = (408.189… − 60)/30 = 11.6', 'A1', 'S-TRIG-014', 'awrt 11.6.')],
 ans='x = 8.39 and x = 11.6',
 dl=['x = −0.394 from the principal value (outside 0 ≤ x ≤ 12).', 'x = 8.4: give 3 s.f.', 'Exact-looking 42/5 and 58/5 are wrong.', 'Expanding cos(30x + 60) as cos 30x + cos 60.'],
 chk='y(8.39) = 5 + 3cos(311.8°) = 5 + 3(0.667) = 7 ✓; both x are within 0 to 12 and on the rising part beyond the minimum, matching the graph ✓.'))
P.append(dict(q='8(a)',
 rec='"Find, in terms of p, the coordinates of the midpoint of AB": average the coordinates.',
 plan=['((4 + 6)/2, (8 + p)/2).'],
 lines=[('Midpoint = ((4 + 6)/2, (8 + p)/2) = (5, (8 + p)/2)', 'B1', 'S-COORD-002', 'Correct coordinates (unsimplified allowed).')],
 ans='(5, (8 + p)/2)',
 dl=['A column vector instead of coordinates.'],
 chk='p = 8 would give (5, 8), the midpoint of (4, 8) and (6, 8) ✓.'))
P.append(dict(q='8(b)',
 rec='"Find, in terms of p, the gradient of the line AB": gradient = change in y ÷ change in x.',
 plan=['(p − 8)/(6 − 4).'],
 lines=[('m_AB = (p − 8)/(6 − 4) = (p − 8)/2', 'B1', 'S-COORD-001', 'Correct (unsimplified allowed).')],
 ans='(p − 8)/2',
 dl=['Δx/Δy upside down: 2/(p − 8).'],
 chk='p = 10: (10 − 8)/2 = 1, and from (4, 8) to (6, 10) is up 2, across 2 ✓.'))
P.append(dict(q='8(c)',
 rec='"The perpendicular bisector of AB intersects the positive x-axis at x = 7p/5. Determine the x-coordinate": the perpendicular bisector passes through the midpoint with gradient −1/m_AB. Substitute (7p/5, 0) to get an equation in p, solve, then give x (not p).',
 plan=['Perpendicular gradient 2/(8 − p).', 'Line: y − (8 + p)/2 = (2/(8 − p))(x − 5).', 'Put x = 7p/5, y = 0 → quadratic in p.', 'p = 10 (positive) ⇒ x = 14.'],
 lines=[
  ('Perpendicular gradient = −1 ÷ (p − 8)/2 = 2/(8 − p)', 'B1FT', 'S-COORD-006', 'm₁m₂ = −1 applied to your (b).'),
  ('Perpendicular bisector: y − (8 + p)/2 = (2/(8 − p))(x − 5)', 'M1*', 'S-COORD-008', 'Equation through your midpoint with the perpendicular gradient (or y = mx + c with c in terms of p).'),
  ('(7p/5, 0): −(8 + p)/2 = (2/(8 − p))(7p/5 − 5)', 'M1dep*', 'S-COORD-008', 'Substitute the point (7p/5, 0) into your line.'),
  ('−(8 + p)(8 − p) = 4(7p/5 − 5) ⇒ p² − 64 = 28p/5 − 20 ⇒ 5p² − 28p − 220 = 0', 'A1', 'S-COORD-008', 'Expanded and simplified three-term quadratic in p (or a correct four-term cubic).'),
  ('(p − 10)(5p + 22) = 0 ⇒ p = 10 (p > 0), so x = 7(10)/5 = 14', 'A1', 'S-ALG-011', 'cao: x = 14 (calculator allowed for the solving).')],
 ans='x = 14',
 dl=['Stopping at p = 10: the question asks for the x-coordinate.', 'Changing signs in both numerator and denominator when finding the reciprocal (examiners).', 'Using line AB instead of the perpendicular bisector.'],
 chk='p = 10: midpoint (5, 9), perpendicular gradient 2/(−2) = −1, line y = −x + 14 meets y = 0 at x = 14 = 7(10)/5 ✓.'))
P.append(dict(q='9(a)',
 rec='"Is in equilibrium under the action of three horizontal forces … Find the force F₃": equilibrium ⇔ resultant force = 0, so F₁ + F₂ + F₃ = 0 component by component.',
 plan=['F₃ = −(F₁ + F₂).'],
 lines=[
  ('(3, −7) + (−5, 10) + F₃ = 0', 'M1', 'S-MECH-033', 'Use F₁ + F₂ + F₃ = 0 (sign errors allowed; one correct component implies this).'),
  ('F₃ = −(−2, 3) = (2, −3) N', 'A1', 'S-MECH-033', 'cao as a vector (2i − 3j fine); a magnitude found afterwards is ignored.')],
 ans='F₃ = (2, −3) N',
 dl=['Writing F₁ + F₂ = F₃, which gives (−2, 3).', 'Giving only a magnitude.'],
 chk='3 − 5 + 2 = 0 and −7 + 10 − 3 = 0 ✓.'))
P.append(dict(q='9(b)',
 rec='"F₃ is changed to (8, 1) N. Find the acceleration of P … in column vector form": N2L with vectors, resultant = ma, m = 2.5.',
 plan=['Resultant (3 − 5 + 8, −7 + 10 + 1) = (6, 4).', 'a = (6, 4)/2.5.'],
 lines=[
  ('(3, −7) + (−5, 10) + (8, 1) = (6, 4) = 2.5a', 'M1', 'S-MECH-034', 'F = ma with m = 2.5 and at least one correct component of the resultant (6, 4).'),
  ('a = (2.4, 1.6) m s⁻²', 'A1', 'S-MECH-034', 'cao as a column vector (magnitude afterwards ignored).')],
 ans='a = (2.4, 1.6) m s⁻²',
 dl=['Using only the new force: (8, 1) = 2.5a.', 'Giving a magnitude with no vector.'],
 chk='2.5 × (2.4, 1.6) = (6, 4) ✓.'))
P.append(dict(q='10(a)',
 rec='"Determine the tension in the string immediately after the system is set in motion": connected particles over a smooth pulley — same tension T on both (light string, smooth pulley) and same size of acceleration a (inextensible string). Write N2L for each ball in its own direction of motion.',
 plan=['g = 9.8. P (3 kg) moves down: take down positive for P; Q (2 kg) moves up: take up positive for Q.', 'P: 3g − T = 3a; Q: T − 2g = 2a.', 'Eliminate a, solve for T.'],
 lines=[
  ('P (down positive): 3g − T = 3a', 'M1*', 'S-MECH-027', 'N2L for P and Q, three terms each, masses not weights on the right (sign errors condoned; M0 if a = 0 or a = g).'),
  ('Q (up positive): T − 2g = 2a', 'A1', 'S-MECH-027', 'Both equations correct.'),
  ('Add: g = 5a ⇒ a = 1.96 m s⁻²; T = 2g + 2(1.96)', 'M1dep*', 'S-MECH-028', 'Eliminate a (or T) and solve.'),
  ('T = 23.52 N', 'A1', 'S-MECH-028', '23.52 (23.5 or 12g/5 accepted).')],
 ans='T = 23.52 N (12g/5)',
 dl=['3g − T = T − 2g (no acceleration term): that assumes equilibrium.', 'Using a = g for the connected balls.'],
 chk='P: 29.4 − 23.52 = 5.88 = 3 × 1.96 ✓.'))
P.append(dict(q='10(b)',
 rec='"Find the speed of P as it hits the floor": P starts with 4.2 m s⁻¹ down and accelerates at the SYSTEM acceleration 1.96 m s⁻² (not g — the string is still taut) through 4 m.',
 plan=['Down positive: u = 4.2, a = 1.96, s = 4.', 'v² = u² + 2as.'],
 lines=[
  ('v² = 4.2² + 2(1.96)(4) = 17.64 + 15.68 = 33.32', 'M1', 'S-MECH-004', 'v² = u² + 2as with u = 4.2, s = 4 and your positive a (not g); consistent signs if s = −4.'),
  ('v = 5.77 m s⁻¹', 'A1', 'S-MECH-004', '5.7723… to 3 s.f.')],
 ans='5.77 m s⁻¹',
 dl=['a = 9.8: the balls are connected, so their acceleration is 1.96 (most common error).', 'Forgetting to square-root.'],
 chk='5.77 > 4.2: P has sped up, as expected while the heavier ball falls ✓.'))
P.append(dict(q='10(c)',
 rec='"Determine the time, after the start of the motion, at which Q reaches its greatest height": stage 1, P falls 4 m (Q rises) with a = 1.96; then P is stopped, the string slackens, and Q moves freely upward under gravity alone until v = 0. Add the two times.',
 plan=['Stage 1: v = u + at: 5.77 = 4.2 + 1.96t₁ ⇒ t₁ = 0.802 s.', 'Stage 2 (Q, up positive): 0 = 5.77 − 9.8t₂ ⇒ t₂ = 0.589 s.', 'Total t₁ + t₂.'],
 lines=[
  ('Stage 1: 5.7723… = 4.2 + 1.96t₁', 'M1', 'S-MECH-004', 'v = u + at with u = 4.2 and your v and a (a ≠ 0, g); or s = ut + ½at² with s = 4, or s = ½(u + v)t.'),
  ('t₁ = 0.802 s', 'A1', 'S-MECH-004', '0.8022… (0.801 or 0.802 accepted).'),
  ('Stage 2, Q moving freely, up positive (only its weight acts, a = −9.8): 0 = 5.7723… − 9.8t₂ ⇒ t₂ = 0.589 s', 'M1', 'S-MECH-006', 'v = u + at with v = 0, a = −g and your positive u from (b).'),
  ('Time = 0.8022… + 0.5890… = 1.39 s', 'A1', 'S-MECH-031', 'awrt 1.39 s.')],
 ans='1.39 s',
 dl=['Giving only t₁ (Q keeps rising after P lands).', 'Using a = 1.96 after P stops, or a = 9.8 before.', 'Rounding t₁ to 0.8 too early.', 'Recalculating the stage-2 speed with u = 0.'],
 chk='Q\'s speed when P lands equals P\'s (5.77, same string), and 5.77/9.8 = 0.589 ✓.'))
P.append(dict(q='10(d)',
 rec='"State what it would mean about the accelerations of the balls if the string could not be assumed to be inextensible": the inextensible assumption is exactly what forces both balls to have the same size of acceleration.',
 plan=['Say the accelerations would no longer be equal in magnitude.'],
 lines=[('The accelerations of P and Q would not (necessarily) have the same magnitude.', 'B1', 'S-MECH-041', 'The idea that the accelerations differ (or would not be constant). "They would increase / decrease / be less" scores B0; incorrect extras score B0.')],
 ans='The two balls\' accelerations would not be equal in magnitude.',
 dl=['"The accelerations would be greater" or "lower" — B0.', 'Not mentioning acceleration at all (examiners: very common).'],
 chk='Your sentence names the accelerations of BOTH balls and says they differ.'))
P.append(dict(q='11(a)',
 rec='"Show that the times T s when P and Q are the same distance from O satisfy T³ − 2080T + 35400 = 0": P\'s velocity varies with t, so its displacement is ∫v dt (not v × t); Q runs at constant speed but for only (T − 5) seconds.',
 plan=['s_P = ∫(5 + 0.003t²) dt = 5t + 0.001t³ (s = 0 at t = 0, so no constant).', 's_Q = 7.08(t − 5).', 'Equate at t = T, multiply by 1000.'],
 lines=[
  ('s_P = ∫(5 + 0.003t²) dt', 'M1*', 'S-MECH-016', 'Attempt to integrate v (one term correct or both powers increased).'),
  ('= 5t + 0.001t³  (+ c, with c = 0 since s_P = 0 at t = 0)', 'A1', 'S-MECH-016', 'Correct displacement of P.'),
  ('s_Q = 7.08(t − 5)', 'B1', 'S-MECH-013', 'Correct displacement of Q, allowing for the 5 s delay.'),
  ('5T + 0.001T³ = 7.08(T − 5)', 'M1dep*', 'S-MECH-013', 'Equate your integrated s_P with 7.08(t − 5).'),
  ('0.001T³ + 5T − 7.08T + 35.4 = 0 ⇒ 0.001T³ − 2.08T + 35.4 = 0 ⇒ T³ − 2080T + 35400 = 0', 'A1', 'S-MECH-013', 'AG: at least one line of working between the equated expressions and the given cubic.')],
 ans='T³ − 2080T + 35400 = 0 (shown)',
 dl=['s_P = v × t: P\'s velocity is not constant.', 's_Q = 7.08t or 7.08(t + 5).', 'Working backwards from the answer (35.4 appearing from nowhere) scored nothing.'],
 chk='T = 30: 27000 − 62400 + 35400 = 0 ✓ (the given second meeting time).'))
P.append(dict(q='11(b)',
 rec='"Detailed reasoning", "the second of these is when T = 30", "find the acceleration of P at the first": use (T − 30) as a factor of the cubic, solve the quadratic factor by formula (written out), then a = dv/dt at that time.',
 plan=['T³ − 2080T + 35400 = (T − 30)(T² + 30T − 1180).', 'T = (−30 ± √(900 + 4720))/2; positive root ≈ 22.5.', 'a = dv/dt = 0.006t.', 'a = 0.006 × 22.48…'],
 lines=[
  ('T³ − 2080T + 35400 = (T − 30)(T² + kT − 1180)', 'M1*', 'S-ALG-035', 'Factorise using the given factor to a three-term quadratic (−1180 = 35400 ÷ (−30)); or long division.'),
  ('= (T − 30)(T² + 30T − 1180)', 'A1', 'S-ALG-035', 'Correct quadratic (compare T² terms: k − 30 = 0 ⇒ k = 30).'),
  ('T = (−30 + √(30² − 4(1)(−1180)))/2 = (−30 + √5620)/2 = 22.48…  (the other root is negative)', 'A1', 'S-ALG-011', 'Correct value of T, not 30 and not the negative root (−52.5).'),
  ('a_P = dv/dt = 0.006t', 'B1', 'S-MECH-015', 'Correct acceleration expression.'),
  ('a = 0.006 × 22.483… = 0.135 m s⁻²', 'B1', 'S-MECH-015', 'awrt 0.135.')],
 ans='0.135 m s⁻² (at T ≈ 22.5 s)',
 dl=['Solving the cubic on the calculator with no factorisation under DR (examiners: the main loss).', 'Using T = 30 (the second time, not the first).', 'Substituting T into v instead of a.'],
 chk='22.48³ − 2080(22.48) + 35400 ≈ 11364 − 46765 + 35400 ≈ 0 ✓.'))

build('p2-jun2024', P)
