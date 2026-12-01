import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1',
 rec='"Given that (x − 2) is a factor … find the value of the constant k": the factor theorem says (x − 2) is a factor exactly when f(2) = 0.',
 plan=['Substitute x = 2 and set equal to 0.', 'Solve for k.'],
 lines=[
  ('f(2) = 2(2)³ + 2k − 4 = 0', 'M1', 'S-ALG-034', 'Sets f(2) equal to 0 (any other complete method, e.g. division with remainder 0, also accepted).'),
  ('16 + 2k − 4 = 0 ⇒ k = −6', 'A1', 'S-ALG-034', 'Correct value.')],
 ans='k = −6',
 dl=['Substituting x = −2 (the root of x − 2 = 0 is +2).', 'Forgetting that there is no x² term: f(x) = 2x³ + kx − 4.'],
 chk='2(8) − 12 − 4 = 0 ✓.'))
P.append(dict(q='2',
 rec='"Write down the inequalities that define R", where R "together with its boundaries": each boundary curve gives one inequality, and "with its boundaries" means ≤ / ≥, not < / >.',
 plan=['R is below the line y = −2x + 4: y ≤ −2x + 4.', 'R is above the parabola y = x² − 4: y ≥ x² − 4.', 'R is to the right of the y-axis: x ≥ 0.'],
 lines=[
  ('y ≤ −2x + 4', 'B1', 'S-ALG-031', 'R lies on or below the line.'),
  ('y ≥ x² − 4', 'B1', 'S-ALG-031', 'R lies on or above the curve.'),
  ('x ≥ 0', 'B1', 'S-ALG-031', 'R is bounded on the left by the y-axis.')],
 ans='y ≤ −2x + 4, y ≥ x² − 4, x ≥ 0',
 dl=['Strict inequalities: boundaries are included. Special case: all three correct but strict = B2 only.', 'Forgetting x ≥ 0 (the y-axis is a boundary too).'],
 chk='Test a point inside R, e.g. (0.5, 0): 0 ≤ 3 ✓, 0 ≥ −3.75 ✓, 0.5 ≥ 0 ✓.'))
P.append(dict(q='3(a)',
 rec='"Using a straight-line model, determine an equation for V in terms of t": two data points (t in MONTHS: 6 → 2375, 12 → 2825) define a line V = at + b. "Determine": show the method.',
 plan=['Points (6, 2375), (12, 2825) — 1 year = 12 months.', 'Gradient a = ΔV/Δt.', 'Find b by substituting one point.'],
 lines=[
  ('V = at + b: 2375 = 6a + b and 2825 = 12a + b', 'M1*', 'S-COORD-011', 'A linear model set up with the two given data pairs (or a correct attempt at the gradient (2825 − 2375)/(12 − 6)).'),
  ('Subtract: 6a = 450 ⇒ a = 75; b = 2375 − 450 = 1925', 'M1dep*', 'S-ALG-023', 'Solve the two equations (calculator allowed) to get the model.'),
  ('V = 75t + 1925', 'A1', 'S-COORD-011', 'cao.')],
 ans='V = 75t + 1925',
 dl=['Using t = 1 for "1 year": t is in months, so t = 12.'],
 chk='t = 6: 450 + 1925 = 2375 ✓; t = 12: 900 + 1925 = 2825 ✓.'))
P.append(dict(q='3(b)',
 rec='"Explain whether or not this fact supports the use of the straight-line model": the original investment is the value at t = 0; compare the model\'s prediction at t = 0 with £1900.',
 plan=['Put t = 0 into the model.', 'Compare with 1900 and give a verdict with a reason.'],
 lines=[
  ('When t = 0, the model gives V = 1925, i.e. an initial investment of £1925.', 'B1ft', 'S-COORD-011', 'Uses the model at t = 0 and identifies the initial value as your b.'),
  ('£1925 is close to the actual £1900 (within about 1.3%), so this supports the straight-line model.', 'B1ft', 'S-EXAM-003', 'A sensible comparison of 1925 with 1900 and a conclusion about support. Either verdict is accepted if the comparison is made (e.g. "1925 ≠ 1900, so the model is not exact").')],
 ans='Model gives £1925 at t = 0, close to £1900, so it broadly supports the model.',
 dl=['Commenting without evaluating the model at t = 0 loses both marks.', 'Only follow-through from a LINEAR model in (a).'],
 chk='Your answer quotes both numbers, 1925 and 1900, and states a verdict.'))
P.append(dict(q='4',
 rec='"Use differentiation from first principles to determine f′(2)": you must use the definition f′(x) = lim_{h→0} [f(x + h) − f(x)]/h (in the formula booklet), not the power rule.',
 plan=['Write the quotient [f(2 + h) − f(2)]/h.', 'Expand f(2 + h).', 'Simplify the numerator and divide by h.', 'Take the limit as h → 0, written explicitly.'],
 lines=[
  ('f′(2) = lim_{h→0} [f(2 + h) − f(2)]/h', 'B1', 'S-CAL-001', 'Considers [f(2 + h) − f(2)]/h (or the general [f(x + h) − f(x)]/h with x = 2 used at some point).'),
  ('f(2 + h) = 2(2 + h)² − 3 = 2h² + 8h + 8 − 3 = 2h² + 8h + 5', 'M1', 'S-CAL-002', 'Considers f(2 + h) and attempts to expand.'),
  ('f(2 + h) − f(2) = (2h² + 8h + 5) − 5 = 2h² + 8h', 'A1', 'S-CAL-002', 'Correct simplified numerator (f(2) = 8 − 3 = 5).'),
  ('[f(2 + h) − f(2)]/h = 2h + 8', 'A1', 'S-CAL-002', 'Correct simplified quotient after cancelling h (allowed because h ≠ 0 inside the limit).'),
  ('f′(2) = lim_{h→0} (2h + 8) = 8', 'A1', 'S-CAL-003', 'cao, and the limit must be explicit: writing "h = 0" instead of "h → 0" loses this mark.')],
 ans='f′(2) = 8',
 dl=['Writing "let h = 0" instead of lim h → 0.', 'Using the power rule (4x → 8) scores nothing.', 'Dropping the "− 3" inconsistently so the numerator does not simplify.'],
 chk='Power rule check (not for the answer): f′(x) = 4x, f′(2) = 8 ✓.'))
P.append(dict(q='5(a)',
 rec='"Show that … can be expressed in the form 5cos²x + 3cos x − 2 = 0": an equation with tan² and cos must become a quadratic in cos x, so use tan x = sin x/cos x and sin²x = 1 − cos²x. Given answer: every step shown.',
 plan=['Replace tan²x by sin²x/cos²x.', 'Replace sin²x by 1 − cos²x.', 'Multiply by cos x, expand, collect on one side.'],
 lines=[
  ('2cos x · sin²x/cos²x = 3(1 + cos x)', 'M1', 'S-TRIG-008', 'Replaces tan²x with sin²x/cos²x.'),
  ('2(1 − cos²x)/cos x = 3(1 + cos x)', 'M1', 'S-TRIG-009', 'Replaces sin²x with 1 − cos²x.'),
  ('2 − 2cos²x = 3cos x + 3cos²x ⇒ 5cos²x + 3cos x − 2 = 0', 'A1', 'S-TRIG-010', 'AG: correct working throughout, including the line after clearing the cos x denominator, before the given equation.')],
 ans='5cos²x + 3cos x − 2 = 0 (shown)',
 dl=['Skipping the "multiply both sides by cos x" line: the A1 needs enough working to justify the result.', 'Sign slip collecting terms (it must be +3cos x).'],
 chk='Test a root of the quadratic in the original: cos x = 2/5 gives tan²x = 0.84/0.16 = 5.25, LHS 2(0.4)(5.25) = 4.2, RHS 3(1.4) = 4.2 ✓.'))
P.append(dict(q='5(b)',
 rec='"Hence solve 2cos3θ tan²3θ = 3(1 + cos3θ) … θ between 0° and 120°", DR: it is part (a) with x = 3θ. Solve for cos 3θ, then find ALL 3θ in 0° to 360° (3 × 120°) before dividing by 3.',
 plan=['Factorise 5c² + 3c − 2 = 0 with c = cos 3θ.', 'cos 3θ = 2/5 or −1.', 'List 3θ in (0°, 360°): 66.4°, 293.6°, 180°.', 'Divide by 3; give to 1 d.p.'],
 lines=[
  ('(5cos 3θ − 2)(cos 3θ + 1) = 0', 'M1', 'S-TRIG-011', 'Attempt to solve the three-term quadratic (by hand under DR).'),
  ('cos 3θ = 2/5 or cos 3θ = −1', 'A1', 'S-TRIG-011', 'Both values (may be implied).'),
  ('3θ = arccos(2/5) = 66.42…°, 360° − 66.42…° = 293.57…°; 3θ = arccos(−1) = 180°', 'M1', 'S-TRIG-014', 'Correct order: find 3θ first, then divide by 3 (or all three values of 3θ correct). cos is symmetric: cos(360° − α) = cos α gives the second value.'),
  ('θ = 60°', 'A1', 'S-TRIG-014', 'From 3θ = 180°.'),
  ('θ = 22.1°', 'A1', 'S-TRIG-014', 'Correct to at least 1 d.p.'),
  ('θ = 97.9°', 'A1', 'S-TRIG-014', 'Correct to at least 1 d.p. Any extra value in the range loses this final mark.')],
 ans='θ = 22.1°, 60°, 97.9°',
 dl=['Only searching 0°–120° for 3θ: misses 293.6° and so 97.9°.', 'Extra values in range (e.g. from 3θ = 426.4°, which gives 142.1° — out of range) lose the last A1.', 'Dividing by 3 before taking arccos.', 'DR: the factorisation must be written.'],
 chk='3 × 97.9 = 293.6 and cos 293.6° ≈ 0.4 ✓; 3 × 60 = 180, cos 180° = −1 ✓.'))
P.append(dict(q='6(a)',
 rec='"Determine the nature of this stationary point" given d²y/dx² = 3x² + 2: the second derivative test — d²y/dx² > 0 at a stationary point means a minimum. Here you do not even need the x-value.',
 plan=['Note 3x² ≥ 0, so 3x² + 2 > 0 for every x.', 'Conclude minimum.'],
 lines=[('3x² ≥ 0 so 3x² + 2 > 0 for all values of x; so d²y/dx² > 0 at the stationary point, which is therefore a minimum.', 'B1', 'S-CAL-015', 'Both the reason (positive for all x) and the conclusion (minimum).')],
 ans='Minimum, since d²y/dx² = 3x² + 2 > 0 for all x.',
 dl=['"Minimum" with no reason scores 0.'],
 chk='The stated sign holds for every x, so it holds at the (unknown) stationary point ✓.'))
P.append(dict(q='6(b)',
 rec='"Find the equation of C in the form y = f(x)" from d²y/dx²: integrate twice, needing two constants. The graph of dy/dx shows dy/dx = 0 at x = −1 (the stationary point) and dy/dx = 3 at x = 0; the point (−1, ¼) fixes the second constant.',
 plan=['Integrate 3x² + 2 to get dy/dx = x³ + 2x + k.', 'Use dy/dx = 0 at x = −1 → k = 3.', 'Integrate again: y = ¼x⁴ + x² + 3x + c.', 'Use (−1, ¼) → c = 2.'],
 lines=[
  ('dy/dx = ∫(3x² + 2) dx = x³ + 2x + k', 'M1*', 'S-CAL-021', 'Attempt to integrate, at least one x term correct (missing +k condoned for this mark).'),
  ('From the graph, dy/dx = 0 at x = −1: −1 − 2 + k = 0 ⇒ k = 3', 'M1dep*', 'S-CAL-025', 'Correct condition used to find k (or dy/dx = 3 at x = 0 read from the graph).'),
  ('y = ∫(x³ + 2x + 3) dx = ¼x⁴ + x² + 3x + c', 'M1', 'S-CAL-021', 'Integrates your dy/dx correctly.'),
  ('(−1, ¼): ¼ + 1 − 3 + c = ¼ ⇒ c = 2', 'M1', 'S-CAL-025', 'Uses the point to find c.'),
  ('y = ¼x⁴ + x² + 3x + 2', 'A1', 'S-CAL-025', 'cao, and it must start "y =".')],
 ans='y = ¼x⁴ + x² + 3x + 2',
 dl=['Only one constant of integration: each integration adds one.', 'Final answer without "y =" loses the A1.', 'Using (−1, ¼) in dy/dx instead of in y.'],
 chk='y(−1) = ¼ + 1 − 3 + 2 = ¼ ✓; y″ = 3x² + 2 ✓.'))
P.append(dict(q='7(a)',
 rec='"Find the coordinates of C" and "the exact radius" from x² + y² − 6x + 9y + 19 = 0: complete the square in x and in y to reach (x − a)² + (y − b)² = r².',
 plan=['x² − 6x = (x − 3)² − 9.', 'y² + 9y = (y + 9/2)² − 81/4.', 'Collect constants for r².'],
 lines=[
  ('(x − 3)² − 9 + (y + 9/2)² − 81/4 + 19 = 0 ⇒ (x − 3)² + (y + 9/2)² = 41/4', 'M1', 'S-COORD-013', 'Completing the square for both x and y: (x ± 3)² and (y ± 9/2)².'),
  ('C = (3, −9/2)', 'A1', 'S-COORD-013', 'cao.'),
  ('r = √(41/4) = √41/2', 'A1', 'S-COORD-013', 'cao, exact (oe).')],
 ans='C(3, −9/2); radius √41/2',
 dl=['A decimal radius (3.20) is not exact.', 'Sign error: (y + 9/2)² means centre y = −9/2.'],
 chk='9 + 81/4 − 19 = 41/4 > 0 ✓ (a real circle).'))
P.append(dict(q='7(b)',
 rec='"Determine the area of triangle OBD": D is where the tangent AB touches the circle. Find line AB from A(55/4, 0) and B(0, −11), meet it with the circle (a tangent gives a repeated root), then OB is a base on the y-axis and the height is D\'s x-coordinate.',
 plan=['Line AB: gradient 11/(55/4) = 4/5, y = (4/5)x − 11.', 'Substitute into the circle → quadratic with a repeated root → D.', 'Area = ½ × OB × (x-coordinate of D).'],
 lines=[
  ('Gradient AB = (0 − (−11))/(55/4 − 0) = 4/5, so y = (4/5)x − 11', 'B1', 'S-COORD-004', 'Equation of AB in any equivalent form.'),
  ('x² + ((4/5)x − 11)² − 6x + 9((4/5)x − 11) + 19 = 0', 'M1*', 'S-COORD-019', 'Substitute the line into the circle (alternative: radius CD has gradient −5/4 by m₁m₂ = −1, line y + 9/2 = −(5/4)(x − 3)).'),
  ('(41/25)x² − (82/5)x + 41 = 0 ⇒ x² − 10x + 25 = 0', 'M1dep*', 'S-COORD-019', 'Simplify to a three-term quadratic.'),
  ('(x − 5)² = 0 ⇒ x = 5, y = −7, so D = (5, −7)', 'A1', 'S-COORD-019', 'x-coordinate 5 (or y = −7); calculator allowed. A repeated root confirms tangency.'),
  ('Area OBD = ½ × OB × (horizontal distance of D from the y-axis) = ½(11)(5)', 'M1', 'S-COORD-022', 'OB = 11 lies on the y-axis, so the perpendicular height is D\'s x-coordinate (dependent on both previous M marks).'),
  ('= 27.5', 'A1', 'S-COORD-022', 'Correct area (square units).')],
 ans='27.5',
 dl=['Using |y_D| = 7 as the height: the base OB is vertical, so the height is horizontal (x = 5).', 'Arithmetic slips expanding ((4/5)x − 11)²: keep fractions, or multiply through by 25.'],
 chk='D(5, −7) is on the circle: 25 + 49 − 30 − 63 + 19 = 0 ✓ and on AB: 4 − 11 = −7 ✓.'))
P.append(dict(q='8(a)',
 rec='"l, which is the normal to the curve at (1, 6)", answer "ax + by = c" with integers: differentiate, gradient at x = 1, negative reciprocal, line through (1, 6).',
 plan=['Write 6/√x = 6x^(−½).', 'dy/dx = −1 − 3x^(−3/2).', 'At x = 1: −4; normal gradient ¼.', 'y − 6 = ¼(x − 1) → integer form.'],
 lines=[
  ('y = 1 − x + 6x^(−½) ⇒ dy/dx = −1 − 3x^(−3/2)', 'M1 A1', 'S-CAL-006', 'M1 for a derivative of the form −1 + kx^(−3/2); A1 correct.'),
  ('At x = 1: tangent gradient −1 − 3 = −4, normal gradient −1/(−4) = ¼', 'M1*', 'S-CAL-011', 'Substitute x = 1 into your derivative and use m × m′ = −1.'),
  ('y − 6 = ¼(x − 1)', 'M1dep*', 'S-CAL-011', 'Line through (1, 6) with the normal gradient.'),
  ('4y − 24 = x − 1 ⇒ −x + 4y = 23  (a = −1, b = 4, c = 23)', 'A1', 'S-COORD-005', 'Integer form ax + by = c (oe, e.g. x − 4y = −23).')],
 ans='−x + 4y = 23 (a = −1, b = 4, c = 23)',
 dl=['Writing 6/√x as 6x^½.', 'Leaving y = ¼x + 23/4 — not the requested form.'],
 chk='(1, 6): −1 + 24 = 23 ✓; gradient of l is ¼ and ¼ × (−4) = −1 ✓.'))
P.append(dict(q='8(b)',
 rec='"Verify that the curve intersects the x-axis at the point where x = 4": substitute x = 4 and show y = 0.',
 plan=['Substitute x = 4.', 'Conclude y = 0.'],
 lines=[('x = 4: y = 1 − 4 + 6/√4 = 1 − 4 + 3 = 0, so the curve meets the x-axis at x = 4.', 'B1', 'S-EXAM-002', 'AG: sufficient working and "= 0" must be seen, with the conclusion.')],
 ans='y = 1 − 4 + 3 = 0 at x = 4 (verified)',
 dl=['Writing only "y = 0" without the substituted terms.'],
 chk='√4 = 2, 6/2 = 3 ✓.'))
P.append(dict(q='8(c)',
 rec='"Determine the exact area of the shaded region enclosed between l, the curve, the x-axis and the y-axis", DR: the region\'s top edge changes at x = 1 — line l from x = 0 to 1, then the curve from x = 1 to 4 (where it meets the x-axis).',
 plan=['Integrate the curve from 1 to 4 (exactly, by hand).', 'Area under l from 0 to 1 is a trapezium: heights 23/4 (at x = 0) and 6 (at x = 1).', 'Add.'],
 lines=[
  ('∫(1 − x + 6x^(−½)) dx', 'M1*', 'S-CAL-021', 'Attempt to integrate with at least two terms correct.'),
  ('= x − ½x² + 12x^½', 'A1', 'S-CAL-021', 'Correct integral (6x^(−½) → 6x^½/(½) = 12√x).'),
  ('[x − ½x² + 12√x]₁⁴ = (4 − 8 + 24) − (1 − ½ + 12) = 20 − 12.5 = 7.5', 'M1dep*', 'S-CAL-026', 'Correct limits 1 and 4; 7.5 expected.'),
  ('Under l from x = 0 to 1: l meets the y-axis at y = 23/4, so trapezium = ½(23/4 + 6)(1) = 47/8', 'B1ft', 'S-CAL-030', 'Any correct numerical expression for the trapezium between x = 0 and x = 1 using your l.'),
  ('Total area = 15/2 + 47/8 = 107/8', 'A1', 'S-CAL-030', 'Exact (13.375 accepted as an exact equivalent).')],
 ans='107/8',
 dl=['Integrating the curve from 0: 6/√x is undefined at 0 and the curve is not the top edge there.', 'Forgetting the trapezium under the normal.', 'DR: the integral and limits must be written out, not just a calculator value.'],
 chk='107/8 = 13.375; rough check: the region is about 4 wide and up to 6 tall, so an area of about 13 is reasonable ✓.'))
P.append(dict(q='9',
 rec='"A body remains at rest" under horizontal and vertical forces: rest means equilibrium, so forces up = forces down and forces right = forces left ("resolving" = adding components in one direction).',
 plan=['Up: 3F₂ and 30; down: F₁.', 'Right: 2F₁ and F₂; left: 60 and 28.', 'Solve simultaneously.'],
 lines=[
  ('Resolve ↑: 3F₂ + 30 = F₁', 'M1', 'S-MECH-032', 'Attempt to resolve vertically and horizontally with at least one correct equation.'),
  ('Resolve →: 2F₁ + F₂ = 60 + 28 = 88', 'A1', 'S-MECH-032', 'Both equations correct.'),
  ('Substitute: 2(3F₂ + 30) + F₂ = 88 ⇒ 7F₂ = 28 ⇒ F₂ = 4, F₁ = 42', 'A1', 'S-MECH-032', 'Both values (calculator allowed).')],
 ans='F₁ = 42, F₂ = 4',
 dl=['Reading a force direction wrongly from the diagram (e.g. putting 28 N on the right).'],
 chk='Vertical: 12 + 30 = 42 ✓; horizontal: 84 + 4 = 88 ✓.'))
P.append(dict(q='10(a)',
 rec='"Sketch a velocity-time graph": three constant-acceleration stages, each a straight line: 0 → 6 in 25 s, 6 → 10 more gently, 10 → 0 ending at t = 150.',
 plan=['Line from (0, 0) to (25, 6).', 'Less steep line up to v = 10.', 'Line down to (150, 0).', 'Label axes v, t and the values 6, 10, 25, 150.'],
 lines=[
  ('[Sketch] three straight segments: O to (25, 6); a less steep segment up to v = 10; then down to v = 0 at t = 150', 'B1', 'S-MECH-008', 'Correct shape (each stage linear; second stage gentler than the first since 0.05 < 0.24).'),
  ('[Labels] axes v (m s⁻¹) and t (s); 6, 10, 25 and 150 marked', 'B1', 'S-MECH-008', 'All of v, t, 6, 10, 25, 150 seen; this mark needs the correct shape.')],
 ans='v–t graph: (0,0) → (25, 6) → (105, 10) → (150, 0), labelled.',
 dl=['Missing axis values loses the second B1.', 'Curved segments: constant acceleration means straight lines.'],
 chk='Gradients: first 0.24, second 0.05, third negative ✓.'))
P.append(dict(q='10(b)',
 rec='"Find the acceleration during the first 25 seconds": from rest to 6 m s⁻¹ at constant acceleration; acceleration = change in velocity ÷ time (the gradient).',
 plan=['a = (6 − 0)/25.'],
 lines=[('a = (6 − 0)/25 = 0.24 m s⁻²', 'B1', 'S-MECH-009', '0.24 (oe).')],
 ans='0.24 m s⁻²',
 dl=['Units missing are not penalised here but always write m s⁻².'],
 chk='v = u + at: 0 + 0.24 × 25 = 6 ✓.'))
P.append(dict(q='10(c)',
 rec='"Determine the value of T" (deceleration time): total time is 150 s, so T = 150 − (first stage) − (second stage). The second stage time comes from v = u + at.',
 plan=['Second stage: 10 = 6 + 0.05t₁ → t₁ = 80 s.', 'T = 150 − 25 − 80.'],
 lines=[
  ('Second stage: t₁ = (10 − 6)/0.05 = 80 s, so T = 150 − 25 − 80', 'M1', 'S-MECH-011', 'Complete method for T.'),
  ('T = 45', 'A1', 'S-MECH-011', 'Correct value.')],
 ans='T = 45',
 dl=['Forgetting to subtract the first 25 s (gives 70).'],
 chk='25 + 80 + 45 = 150 ✓.'))
P.append(dict(q='10(d)',
 rec='"Determine the average speed for the cyclist\'s journey": average speed = total distance ÷ total time, and distance = area under the v–t graph.',
 plan=['Areas: triangle ½(6)(25), trapezium ½(6 + 10)(80), triangle ½(10)(45).', 'Add for total distance.', 'Divide by 150.'],
 lines=[
  ('Distance = ½(6)(25) + ½(6 + 10)(80) + ½(10)(45) = 75 + 640 + 225 = 940 m', 'M1*', 'S-MECH-010', 'Complete method for the total distance as the area under the graph.'),
  ('Average speed = 940/150', 'M1dep*', 'S-MECH-012', 'Divide your distance by 150.'),
  ('= 6.27 m s⁻¹', 'A1', 'S-MECH-012', 'cao (exact 94/15).')],
 ans='6.27 m s⁻¹ (94/15)',
 dl=['Averaging speeds, e.g. (6 + 10)/2: average speed is not a mean of speeds.'],
 chk='6.27 is between 0 and the top speed 10 ✓.'))
P.append(dict(q='11(a)',
 rec='"Determine the time, in minutes, to travel between P and Q": constant acceleration with u = 15, a = 0.01, s = 12.95 km — suvat (the constant-acceleration equations). Convert km to m first; answer in minutes.',
 plan=['s = 12 950 m, u = 15, a = 0.01, t = ?', 's = ut + ½at² → quadratic in t.', 'Take the positive root and convert to minutes.'],
 lines=[
  ('s = ut + ½at²: 12950 = 15t + ½(0.01)t²', 'M1', 'S-MECH-004', 'Use of s = ut + ½at² with consistent units (metres and seconds).'),
  ('0.005t² + 15t − 12950 = 0 ⇒ t = 700 (or −3700, rejected as t > 0)', 'A1', 'S-MECH-005', 'Correct equation and attempt to solve.'),
  ('700 s = 700/60 min = 11.7 minutes', 'A1', 'S-MECH-001', 'cao in minutes (exact 11⅔).')],
 ans='11.7 minutes',
 dl=['Using s = 12.95 (km) with u in m s⁻¹ — inconsistent units.', 'Leaving the answer as 700 s when minutes were asked.'],
 chk='v at Q = 15 + 0.01 × 700 = 22; s = ½(15 + 22)(700) = 12 950 ✓.'))
P.append(dict(q='11(b)',
 rec='"The driving force of the engine": treat the whole train (engine + carriage) as one body; the coupling tension is internal and cancels. Track is horizontal, so weight and normal reaction do not enter.',
 plan=['Direction of motion positive.', 'N2L on the whole train: D − 9000 − 1250 = 70 000 × 0.01.'],
 lines=[
  ('Whole train, direction of motion positive, mass 70 000 kg: D − 9000 − 1250 = 70000(0.01)', 'M1', 'S-MECH-025', 'N2L on the whole system with the correct number of terms (driving force, both resistances, ma); sign errors allowed for M1.'),
  ('D = 700 + 10250 = 10 950 N', 'A1', 'S-MECH-025', 'cao.')],
 ans='10 950 N',
 dl=['Including only one resistance.', 'Using one body\'s mass with both resistances.'],
 chk='Resultant 10 950 − 10 250 = 700 N = 70 000 × 0.01 ✓.'))
P.append(dict(q='11(c)',
 rec='"The tension in the coupling between A and B": an internal force, so apply N2L to ONE vehicle. The carriage B is simplest: only the tension pulls it forward and 1250 N resists.',
 plan=['Carriage B, direction of motion positive: T − 1250 = 20 000 × 0.01.'],
 lines=[
  ('Carriage B: T − 1250 = 20000(0.01)  (or engine A: 10950 − 9000 − T = 50000(0.01))', 'M1', 'S-MECH-026', 'N2L applied correctly to A or B alone with the correct number of terms (sign errors allowed).'),
  ('T = 1450 N', 'A1', 'S-MECH-026', 'cao.')],
 ans='1450 N',
 dl=['Using the whole-train mass 70 000 in an equation for one vehicle.', 'Forgetting the coupling pulls the engine BACKWARDS (Newton\'s third law).'],
 chk='Engine: 10 950 − 9000 − 1450 = 500 = 50 000 × 0.01 ✓.'))
P.append(dict(q='12',
 rec='"Maximum velocity at time T", "distance travelled between t = 1 and t = T is 297 m", "determine the time when P is instantaneously at rest": variable acceleration, so use calculus, not suvat. Max velocity ⇒ a = dv/dt = 0; distance ⇒ integrate v; at rest ⇒ v = 0.',
 plan=['a = −6t + 24 = 0 ⇒ T = 4.', 'Integrate v and use limits 1 and 4 = 297 → k.', 'Solve v = 0; reject the negative root explicitly.'],
 lines=[
  ('a = dv/dt = −6t + 24 = 0', 'M1', 'S-MECH-018', 'Differentiate and set a = 0 (or complete the square −3(t − 4)² + …).'),
  ('T = 4', 'A1', 'S-MECH-018', 'Correct time of maximum velocity.'),
  ('s = ∫(−3t² + 24t + k) dt', 'M1*', 'S-MECH-016', 'Attempt to integrate v, at least two terms correct.'),
  ('= −t³ + 12t² + kt', 'A1', 'S-MECH-016', 'Correct integral.'),
  ('(−64 + 192 + 4k) − (−1 + 12 + k) = 297 ⇒ 117 + 3k = 297 ⇒ k = 60', 'M1dep*', 'S-MECH-016', 'Equation in k from 297 with limits t = 1 and your T, attempted solve. (v > 0 between t = 1 and 4, so distance = displacement here.)'),
  ('v = 0: −3t² + 24t + 60 = 0 ⇒ t² − 8t − 20 = 0 ⇒ (t − 10)(t + 2) = 0', 'M1', 'S-MECH-017', 'Set v = 0 and attempt to solve the three-term quadratic (dependent on both previous M marks).'),
  ('t ≥ 0 so t ≠ −2; t = 10 s', 'A1', 'S-MECH-017', 'The scheme demands an explicit rejection of the negative value.')],
 ans='t = 10 s',
 dl=['Giving t = 10 without explicitly rejecting t = −2 loses the A1.', 'Using limits 0 and 4 instead of 1 and 4.', 'Using suvat: a is not constant.'],
 chk='v(10) = −300 + 240 + 60 = 0 ✓; v(4) = −48 + 96 + 60 = 108 is the maximum ✓.'))

build('p2-nov2021', P)
