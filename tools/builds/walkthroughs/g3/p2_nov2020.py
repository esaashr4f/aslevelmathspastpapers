import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1(a)',
 rec='"Calculate the length of the straight line AB" in a sector: AB is a chord, the third side of triangle OAB where you know two sides (both radii, 9.5) and the angle between them (25°). Two sides and the included angle → cosine rule.',
 plan=['Calculator in DEGREES (angle given in degrees).', 'Cosine rule in triangle OAB with OA = OB = 9.5 and angle O = 25°.', 'Square-root and round to 3 s.f.'],
 lines=[
  ('AB² = 9.5² + 9.5² − 2(9.5)(9.5)cos 25°', 'M1', 'S-TRIG-022', 'Cosine rule a² = b² + c² − 2bc cos A correctly applied (the side you want is opposite the 25° angle). The scheme also accepts 2 × 9.5 sin 12.5° or the sine rule, and the M1 can be for the AB² line.'),
  ('AB = 4.11 cm', 'A1', 'S-TRIG-022', '4.1123… rounded to 3 significant figures (s.f. = count digits from the first non-zero one). A correct bare answer scores 2, but a wrong bare answer scores 0, so write the line above.')],
 ans='AB = 4.11 cm',
 dl=['Calculator in radian mode gives a wrong value (cos 25 in radians is about 0.99) — check the DEG indicator.', 'Examiners saw 3 s.f. confused with 3 d.p.: 4.112 is not what was asked.', 'A wrong answer with no cosine-rule line scores 0, so always write the substitution.'],
 chk='AB must be shorter than the arc 2π(9.5)(25/360) ≈ 4.15 cm and only a little shorter, since the angle is small: 4.11 < 4.15 ✓.'))
P.append(dict(q='1(b)',
 rec='"Area of the segment shaded": a segment is the region between a chord and its arc, so it is the sector area minus the area of triangle OAB.',
 plan=['Sector area = (θ/360)πr² with θ in degrees.', 'Triangle area = ½ab sin C with a = b = 9.5, C = 25°.', 'Subtract, keeping full calculator values, and round to 3 s.f.'],
 lines=[
  ('Area = (25/360)π(9.5)² − ½(9.5)² sin 25°', 'M2', 'S-TRIG-027', 'M2 for the whole method: sector (θ/360)πr² minus triangle ½r² sin θ. If the method is not complete, a special-case SC B1 is given for either term correct on its own.'),
  ('= 19.689… − 19.070… = 0.619 cm²', 'A1', 'S-TRIG-027', 'The two areas are nearly equal, so round only at the very end: 0.6188… → 0.619. A correct bare answer scores 3, a wrong one 0.')],
 ans='0.619 cm²',
 dl=['Rounding the sector and triangle to 3 s.f. first (19.7 − 19.1 = 0.6) loses the A1: the subtraction magnifies rounding error.', 'Giving only the sector or only the triangle earns at most SC B1.', 'Radian mode for sin 25° gives nonsense.'],
 chk='The segment is a thin sliver, so a small answer (well under 1 cm²) is reasonable; it must be positive.'))
P.append(dict(q='2(a)',
 rec='"Sketch the curves on a single diagram": y = k/x with k > 0 is the reciprocal graph; y = ln x is the natural log graph. You are only asked for shapes, asymptotes and key points, not values.',
 plan=['Draw axes.', 'y = k/x: two branches, in quadrants 1 and 3, each getting ever closer to both axes without touching.', 'y = ln x: only for x > 0, crossing the x-axis at (1, 0), rising slowly, going down the y-axis as x → 0.', 'Make the two curves cross exactly once, in quadrant 1.'],
 lines=[
  ('[Sketch] y = k/x: branch in quadrant 1 and branch in quadrant 3, rotationally symmetric about O, approaching both axes (the asymptotes) and drawn right to the edges of the axes', 'B2', 'S-ALG-042', 'B2 needs: correct shape in both quadrants, not touching the axes, asymptotes clearly the axes, and curves extending to the ends of the axes (not stopping short). B1 only if just the shape in quadrants 1 and 3 is right. An asymptote is a line the curve gets arbitrarily close to but never reaches.'),
  ('[Sketch] y = ln x: in quadrants 1 and 4 only, through (1, 0), with the y-axis as asymptote (plunging down next to it), increasing slowly to the right', 'B1', 'S-EXPLOG-003', 'Correct ln x shape in quadrants 1 and 4 with the y-axis as its asymptote. For full marks the two curves meet only once, in quadrant 1.')],
 ans='Reciprocal curve in quadrants 1 and 3 asymptotic to both axes; ln x through (1, 0) in quadrants 1 and 4 asymptotic to the y-axis; the curves cross once in quadrant 1.',
 dl=['Examiners: gaps between curve and asymptote, curves drifting away from asymptotes, and curves that stop short all lost marks.', 'Drawing k/x in quadrant 1 only caps you at B1.', 'ln x must not touch or cross the y-axis, and must not appear for x < 0.', 'Curves drawn crossing twice lose the final mark (and spoil part (b)).'],
 chk='Count the crossings on your sketch: exactly one, at some x > 1 (ln x is negative for x < 1, where k/x is positive).'))
P.append(dict(q='2(b)',
 rec='"Explain how your diagram shows … exactly one real root": rearrange the equation so each side is one of the sketched curves, then count intersections.',
 plan=['Rearrange x ln x − k = 0 into ln x = k/x (divide by x, allowed as x > 0).', 'Say the roots are the x-coordinates where the curves meet.', 'Point to the single intersection.'],
 lines=[
  ('x ln x − k = 0 ⇔ x ln x = k ⇔ ln x = k/x  (x > 0)', 'B1', 'S-ALG-045', 'The link between the given equation and the two sketched curves, shown algebraically or explained in words. Examiners report this link was the part most often missing.'),
  ('So the roots are where y = ln x meets y = k/x. The curves intersect at exactly one point, so x ln x − k = 0 has exactly one real root.', 'B1 FT', 'S-ALG-045', 'Conclusion from the sketch: one intersection ⇒ one root. Follow-through from your own sketch if your curves meet only once.')],
 ans='x ln x − k = 0 rearranges to ln x = k/x; the two curves cross exactly once, so there is exactly one real root.',
 dl=['Looking for where something crosses the x-axis instead of where the two curves meet (a common error reported).', 'Saying "one intersection" without first showing the equation is ln x = k/x loses the first B1.'],
 chk='Does your sentence mention both the rearrangement and the number of intersections?'))
P.append(dict(q='3',
 rec='"Equation of the normal … at the point where x = 4", in integer form ax + by + c = 0, with "detailed reasoning" (DR = every step written, no calculator-only results). A normal is the line perpendicular to the tangent at that point.',
 plan=['Write 4√x as 4x^½ and differentiate.', 'Substitute x = 4 for the tangent gradient; normal gradient = −1/(that).', 'Find y at x = 4 from the curve.', 'y − y₁ = m(x − x₁), then rearrange to integers = 0.'],
 lines=[
  ('y = 4x^½ − 3x + 1', '', 'S-CAL-006', 'Rewrite the root as a power so the power rule can be used.'),
  ('dy/dx = 2x^(−½) − 3 = 2/√x − 3', 'M1 A1', 'S-CAL-006', 'M1 for an attempt giving the form k/√x − 3; A1 for the correct derivative. A "+ c" on a derivative loses the A1.'),
  ('At x = 4: dy/dx = 2/2 − 3 = −2', 'A1', 'S-CAL-008', 'Correct value of the gradient of the tangent.'),
  ('Gradient of normal = −1/(−2) = ½', 'B1 FT', 'S-CAL-011', 'Negative reciprocal of your gradient (m₁m₂ = −1 for perpendicular lines), processed correctly.'),
  ('At x = 4: y = 4(2) − 12 + 1 = −3', 'B1', 'S-CAL-011', 'Correct y-coordinate of the point.'),
  ('y + 3 = ½(x − 4)', 'M1', 'S-CAL-011', 'Straight line through (4, your y) with any non-zero gradient.'),
  ('2y + 6 = x − 4 ⇒ x − 2y − 10 = 0', 'A1', 'S-COORD-005', 'Required form with integer coefficients and "= 0" (any integer multiple accepted).')],
 ans='x − 2y − 10 = 0',
 dl=['Leaving y = ½x − 5: not the required form, A0.', 'Using the tangent gradient −2 instead of ½ for the normal.', 'Writing "+ c" after differentiating.', 'DR: the gradient and y-value must be shown worked, not just stated.'],
 chk='Substitute (4, −3): 4 − 2(−3) − 10 = 0 ✓, and the gradient of x − 2y − 10 = 0 is ½ = −1/(−2) ✓.'))
P.append(dict(q='4(a)',
 rec='"Use the factor theorem to show that k = −37": the factor theorem says (2x − 1) is a factor exactly when f(½) = 0 (½ is the root of 2x − 1 = 0). The method is named, so you must use it.',
 plan=['Substitute x = ½ into f(x) and set it equal to 0.', 'Simplify each term and solve for k, showing a line before the given answer.'],
 lines=[
  ('(2x − 1) is a factor ⇒ f(½) = 0: 6(½)³ + k(½)² + 57(½) − 20 = 0', 'M1', 'S-ALG-034', 'Substitute x = ½ into f and set it equal to 0 (one slip allowed).'),
  ('3/4 + k/4 + 57/2 − 20 = 0 ⇒ k/4 + 37/4 = 0 ⇒ k = −37', 'A1', 'S-ALG-034', 'AG (answer given): f(½) = 0 and at least one line of intermediate working before k = −37. Examiners: "f(½) = 0 so k = −37" alone was not enough under DR.')],
 ans='k = −37 (shown)',
 dl=['Long division in this part scores 0 marks: the question names the factor theorem.', 'Jumping from f(½) = 0 straight to k = −37 without simplifying the terms loses the A1.'],
 chk='Put k = −37 back: 3/4 − 37/4 + 57/2 − 20 = −34/4 + 8.5 = −8.5 + 8.5 = 0 ✓.'))
P.append(dict(q='4(b)',
 rec='"Using this value of k, factorise f(x) completely" with DR: you know one factor (2x − 1), so find the quadratic factor by comparing coefficients (or division), then factorise that quadratic.',
 plan=['Write f(x) = (2x − 1)(3x² + bx + 20): x³ and constant terms fixed by 6 = 2×3 and −20 = −1×20.', 'Compare x² terms to find b.', 'Factorise the quadratic.'],
 lines=[
  ('6x³ − 37x² + 57x − 20 = (2x − 1)(3x² + bx + 20)', 'M1', 'S-ALG-035', 'Quadratic factor with correct x² coefficient (3) and constant (20); or, by division, 3x² and an x term; or a second root found by the factor theorem.'),
  ('x² terms: 2b − 3 = −37 ⇒ b = −17, so f(x) = (2x − 1)(3x² − 17x + 20)', 'A1', 'S-ALG-035', 'Correct quadratic factor. (Check x terms: −b + 40 = 17 + 40 = 57 ✓.)'),
  ('3x² − 17x + 20 = (3x − 5)(x − 4), so f(x) = (2x − 1)(3x − 5)(x − 4)', 'A1', 'S-ALG-036', 'Complete factorisation into three linear factors.')],
 ans='f(x) = (2x − 1)(3x − 5)(x − 4)',
 dl=['DR: quoting factors from the calculator polynomial solver earned no method mark (examiners).', 'Stopping at (2x − 1)(3x² − 17x + 20) is not "completely".'],
 chk='Roots ½, 5/3, 4: f(4) = 384 − 592 + 228 − 20 = 0 ✓.'))
P.append(dict(q='4(c)(i)',
 rec='"Hence" + 6e^(−3t) − 37e^(−2t) + 57e^(−t) − 20 = 0: this is f(x) = 0 with x = e^(−t), because e^(−3t) = (e^(−t))³ and e^(−2t) = (e^(−t))².',
 plan=['Let x = e^(−t); the equation becomes f(x) = 0.', 'Use the roots from (b): x = ½, 5/3, 4.', 'Take ln: −t = ln x, so t = −ln x.'],
 lines=[
  ('Let x = e^(−t): f(x) = 0 ⇒ e^(−t) = ½, 5/3 or 4', 'M1*', 'S-ALG-021', 'M1* (a "starred" mark: a later mark depends on it) for correctly relating e^(−t) to at least one root of f(x) = 0.'),
  ('t = −ln(½) = ln 2,  t = −ln(5/3) = ln(3/5),  t = −ln 4', 'A1', 'S-EXPLOG-007', 'Correctly takes logs and obtains all three values; any equivalent form, or decimals 0.693, −0.511, −1.39 (3 s.f. or better).')],
 ans='t = ln 2, ln(3/5), −ln 4',
 dl=['Setting e^t (not e^(−t)) equal to the roots gives the wrong signs.', 'Missing one of the three values loses the A1.', 'Do not reject negative t: no context restricts t here.'],
 chk='All three e^(−t) values are positive, so every root gives a real t ✓; e.g. t = −ln 4 gives e^(−t) = 4 ✓.'))
P.append(dict(q='4(c)(ii)',
 rec='"Express the sum … as a single logarithm": add the three t values and combine with the log laws ln a + ln b = ln(ab), −ln a = ln(1/a).',
 plan=['Write the sum as −(ln ½ + ln 5/3 + ln 4).', 'Combine inside one log.', 'Simplify the number.'],
 lines=[
  ('Σt = −(ln ½ + ln(5/3) + ln 4) = −ln(½ × 5/3 × 4) = −ln(10/3)', 'M1dep*', 'S-EXPLOG-005', 'Correct use of log laws to add your three values (dependent on the M1* in (c)(i)).'),
  ('= ln(3/10)', 'A1', 'S-EXPLOG-005', 'cao (correct answer only): ln(3/10) or −ln(10/3).')],
 ans='ln(3/10)  (or −ln(10/3))',
 dl=['A decimal (−1.20) is not "a single logarithm".', 'Sign slips when combining the −ln terms.', 'If (c)(i) earned no M1*, this M1 cannot be given.'],
 chk='ln 2 + ln 0.6 − ln 4 ≈ 0.693 − 0.511 − 1.386 = −1.204 = ln 0.3 ✓.'))
P.append(dict(q='5(a)',
 rec='"State the values of b and c" for y = a(x + b)² + c with stationary point (−3, 2): in completed-square form the turning point is (−b, c), because (x + b)² is 0 at x = −b.',
 plan=['Match (−b, c) with (−3, 2).'],
 lines=[('Turning point is (−b, c) = (−3, 2) ⇒ b = 3, c = 2', 'B2', 'S-ALG-015', 'B2 for both values, B1 for one.')],
 ans='b = 3, c = 2',
 dl=['The sign trap: b = −3 is wrong — (x + 3)² is zero at x = −3.'],
 chk='y = a(x + 3)² + 2 at x = −3 gives y = 2 ✓ whatever a is.'))
P.append(dict(q='5(b)',
 rec='"Translated by (4, 0)" then "passes through (3, −18)", "Determine" (method must be shown). A translation by (4, 0) replaces x with (x − 4).',
 plan=['Replace x by x − 4: y = a(x − 4 + 3)² + 2 = a(x − 1)² + 2.', 'Substitute (3, −18).', 'Solve for a.'],
 lines=[
  ('Translated curve: y = a((x − 4) + 3)² + 2 = a(x − 1)² + 2', 'M1*', 'S-ALG-049', 'Translation applied to x only, in the right direction: y = a(x + (b − 4))² + c.'),
  ('−18 = a(3 − 1)² + 2 ⇒ 4a = −20', 'M1dep*', 'S-ALG-049', 'Substitute (3, −18) into the translated curve and find a value for a. (Alternative accepted: move (3, −18) back by (−4, 0) to (−1, −18) and use the original curve.)'),
  ('a = −5', 'A1', 'S-ALG-049', 'Correct value.')],
 ans='a = −5',
 dl=['Shifting the wrong way, (x + b + 4)².', 'Translating up by 4 instead of right.', 'Ignoring the translation altogether (examiners report this was common).'],
 chk='New turning point (1, 2); −5(3 − 1)² + 2 = −18 ✓.'))
P.append(dict(q='6',
 rec='"Tangent to a circle with centre (3, −2)", "Find an equation for the circle", DR. A tangent touches the circle at one point and is perpendicular to the radius there, so the radius runs along the perpendicular from the centre to the line.',
 plan=['Gradient of 3y + x = 7.', 'Perpendicular gradient; line through the centre.', 'Solve the two lines simultaneously BY HAND for the point of contact.', 'r² = distance² from centre to contact point.', 'Write (x − 3)² + (y + 2)² = r².'],
 lines=[
  ('3y + x = 7 ⇒ y = −⅓x + 7/3, gradient −⅓', 'B1', 'S-COORD-005', 'Correct gradient of the tangent.'),
  ('Radius through the point of contact is perpendicular: gradient 3', 'B1 FT', 'S-COORD-006', 'Uses m₁m₂ = −1 on your gradient.'),
  ('Line through centre: y + 2 = 3(x − 3), i.e. y = 3x − 11', 'M1*', 'S-COORD-017', 'Correct line form y + 2 = M(x − 3) with any non-zero M.'),
  ('Substitute: 3(3x − 11) + x = 7 ⇒ 10x = 40 ⇒ x = 4, y = 1', 'M1dep*', 'S-ALG-023', 'Solve the simultaneous equations to find the point of intersection. DR: M0 if no working is shown (examiners saw calculator-only solutions lose this).'),
  ('r² = (4 − 3)² + (1 + 2)² = 10', 'M1', 'S-COORD-018', 'Correct distance (or distance²) from the centre to the point of contact.'),
  ('(x − 3)² + (y + 2)² = 10', 'A1', 'S-COORD-012', 'Correct circle equation (oe). Alternative full scheme: substitute the line into (x − 3)² + (y + 2)² = r², get 10y² − 20y + (20 − r²) = 0, set discriminant = 0 → r² = 10.')],
 ans='(x − 3)² + (y + 2)² = 10',
 dl=['Using the tangent gradient −⅓ for the radius.', 'Writing "= 100" or "r = 10": the right side is r² = 10.', 'Solving the simultaneous equations only on the calculator under DR.'],
 chk='(4, 1) is on the line (3 + 4 = 7 ✓) and on the circle (1 + 9 = 10 ✓).'))
P.append(dict(q='7(a)',
 rec='"Show that V = kx(300 − x²), where k = √a + b": a prism volume from a constraint (total surface area 600 of the FIVE faces). Classic optimisation set-up: write V and the area in x and y, eliminate y, then rationalise to reach the form.',
 plan=['V = (area of triangle ABC) × length = ½(2x)(x)y = x²y.', 'Slant edge AB = √(x² + x²) = x√2 (Pythagoras with half-base x, height x).', 'Area: base 2xy + two triangles 2x² + two sloping rectangles 2(x√2)y = 600.', 'Make y the subject, substitute into V.', 'Rationalise 1/(1 + √2) to get k = √2 − 1.'],
 lines=[
  ('V = ½(2x)(x) × y = x²y', 'B1', 'S-CAL-018', 'Correct simplified volume.'),
  ('AB = √(x² + x²) = x√2', 'B1', 'S-CAL-018', 'Slant height (√(2x²) allowed).'),
  ('S = 2xy + 2(½ × 2x × x) + 2(x√2)y = 2xy + 2x² + 2√2xy = 600', 'M1*', 'S-CAL-018', 'Surface area with at least three of the five faces correct (unsimplified is fine).'),
  ('y = (600 − 2x²)/(2x(1 + √2)) = (300 − x²)/(x(1 + √2)) ⇒ V = x²y = x(300 − x²)/(1 + √2)', 'M1dep*', 'S-CAL-018', 'Makes y the subject and substitutes to get V in x only.'),
  ('V = x(300 − x²) × (1 − √2)/((1 + √2)(1 − √2)) = x(300 − x²)(1 − √2)/(−1)', 'M1', 'S-ALG-004', 'Rationalises the denominator correctly: multiply top and bottom by the conjugate 1 − √2; (1 + √2)(1 − √2) = 1 − 2 = −1.'),
  ('V = (√2 − 1)x(300 − x²), so k = √2 − 1: a = 2, b = −1', 'A1', 'S-CAL-018', 'a = 2, b = −1 stated.')],
 ans='V = (√2 − 1)x(300 − x²); a = 2, b = −1',
 dl=['V = 2x²y (forgetting the ½ for the triangle) was common.', 'Including a face twice or missing one: there are five faces (base, two triangles, two sloping rectangles).', 'Not rationalising, so k is not in the form √a + b.'],
 chk='x = 10: y = 200/(10 × 2.414) = 8.28, and area 2(10)(8.28) + 200 + 2√2(10)(8.28) = 165.7 + 200 + 234.3 = 600 ✓.'))
P.append(dict(q='7(b)',
 rec='"Use differentiation to determine the value of x for which the volume is a maximum": differentiate V, set dV/dx = 0, solve, keep the positive root.',
 plan=['Expand V = k(300x − x³).', 'Differentiate.', 'Set equal to 0 and solve; reject x = −10.'],
 lines=[
  ('V = k(300x − x³) ⇒ dV/dx = k(300 − 3x²)', 'M1* A1', 'S-CAL-005', 'M1* for differentiating with both powers reduced by 1; A1 correct (k may stay as k; full marks follow through your a and b).'),
  ('k(300 − 3x²) = 0 ⇒ x² = 100 ⇒ x = 10 (x > 0, a length)', 'M1dep* A1', 'S-CAL-019', 'Sets dV/dx = 0 and attempts to solve for x; A1 for x = 10.')],
 ans='x = 10',
 dl=['Stopping after differentiating (examiners: many never solved).', 'Giving x = ±10: a length must be positive.', 'A second-derivative test is not required here and only wastes time.'],
 chk='d²V/dx² = −6kx = −60k < 0 at x = 10 (k > 0), so it is a maximum ✓.'))
P.append(dict(q='7(c)',
 rec='"Find the maximum volume … correct to the nearest integer": substitute x = 10 into V.',
 plan=['V = (√2 − 1)(10)(300 − 100) and round to the nearest whole number.'],
 lines=[('V = (√2 − 1)(10)(200) = 2000(√2 − 1) = 828.4… ⇒ V = 828 cm³', 'B1', 'S-CAL-019', 'cao: 828 cm³ to the nearest integer as asked.')],
 ans='828 cm³',
 dl=['Leaving 828.4 or 2000(√2 − 1): not to the nearest integer.', 'Leaving the part blank — examiners say it was commonly not attempted; it is one substitution.'],
 chk='2000 × 0.414 ≈ 828 ✓.'))
P.append(dict(q='7(d)',
 rec='"Explain why x must be less than a certain value": a modelling restriction — the volume (and the length y) must be positive.',
 plan=['Say V (or y) > 0 needs 300 − x² > 0.', 'Give x < √300.'],
 lines=[
  ('V (or y) must be positive, so 300 − x² > 0', 'M1', 'S-CAL-020', 'An explanation for the constraint on x.'),
  ('so x < √300 = 10√3 ≈ 17.3 cm', 'A1', 'S-CAL-020', 'Correct value; 17.3 or better accepted.')],
 ans='Volume must be positive so 300 − x² > 0, so x < √300 ≈ 17.3',
 dl=['Stating 17.3 with no reason loses the M1.', 'Using x < 300 (forgetting the square).'],
 chk='At x = √300, y = 0: the roof would be flat, so x must be strictly less ✓.'))
P.append(dict(q='8',
 rec='"A particle is in equilibrium under the action of the following three forces" in i, j form: equilibrium means the resultant (vector sum) is zero, so the i-components add to 0 and the j-components add to 0.',
 plan=['j-components: −4 + 5p − 6 = 0 → p.', 'i-components: 2p − 3q − 13 = 0 → q using p.'],
 lines=[
  ('j: −4 + 5p − 6 = 0 ⇒ p = 2', 'B1', 'S-MECH-033', 'Correct p = 2 stated.'),
  ('i: 2p − 3q − 13 = 0 ⇒ 4 − 3q − 13 = 0', 'M1', 'S-MECH-033', 'Equates i-components to zero and uses your numerical p to find q.'),
  ('q = −3', 'A1', 'S-MECH-033', 'Correct value.')],
 ans='p = 2, q = −3',
 dl=['Sign slip with −3q: −3q = 9 gives q = −3, not 3.'],
 chk='Forces (4i − 4j) + (9i + 10j) + (−13i − 6j) = 0i + 0j ✓.'))
P.append(dict(q='9(a)',
 rec='"Maximum acceleration with which the crate and car can be raised" with maximum tension 9500 N: treat crate + car as one body (they move together), so the contact force between them is internal and cancels. Newton\'s second law (N2L): resultant force = mass × acceleration.',
 plan=['Take upwards as positive; g = 9.8 m s⁻².', 'Forces on the whole system: tension 9500 N up, total weight 885g down.', 'N2L: 9500 − 885g = 885a.'],
 lines=[
  ('Whole system, upwards positive, mass 55 + 830 = 885 kg, g = 9.8:', '', 'S-MECH-025', 'State the body, the direction and g so the equation can be checked.'),
  ('9500 − 885(9.8) = 885a', 'M1', 'S-MECH-025', 'N2L with the correct number of terms (tension, weight, ma), weight and mass used correctly; sign errors condoned for M1.'),
  ('a = 827/885 = 0.934 m s⁻²', 'A1', 'S-MECH-025', '0.93446… to 3 s.f. (827/885 also accepted).')],
 ans='0.934 m s⁻²',
 dl=['9500 = 885a (leaving out the weight) — the most common error reported.', 'Writing 885 (a mass, kg) where a weight 885g (N) is needed.', 'Using g = 9.81 or 10: final answer must agree with g = 9.8.'],
 chk='Resultant 9500 − 8673 = 827 N up, which is positive, so the crate does accelerate upwards ✓.'))
P.append(dict(q='9(b)',
 rec='"Show on a clearly labelled diagram the forces acting on the crate": isolate the crate alone. The car rests on the crate floor, so by Newton\'s third law the car pushes DOWN on the crate.',
 plan=['Draw the crate as a box.', 'Tension T up (from the cable), weight 55g down, normal reaction R from the car down.'],
 lines=[('[Diagram of crate] T (or 9500 N) ↑; 55g ↓; R ↓ (contact force from the car)', 'B1', 'S-MECH-023', 'Exactly three forces, all labelled: tension up, weight of crate down, normal contact force down. No extra forces; values not needed but must be correct if given.')],
 ans='Crate: tension up, its weight 55g down, reaction from the car R down.',
 dl=['Drawing R upwards on the crate (that is the force on the car).', 'Adding the car\'s weight to the crate diagram — the car\'s weight acts on the car, not the crate.', 'Leaving out R (examiners: commonly omitted).'],
 chk='Every arrow on the diagram should be a force that something else exerts ON the crate.', skills=['S-MECH-023', 'S-MECH-037']))
P.append(dict(q='9(c)',
 rec='"Determine the magnitude of the reaction force between the crate and the car" at maximum acceleration: the reaction is internal to the system, so use N2L on ONE body (crate or car) with its own mass and its own forces.',
 plan=['Choose the car (simplest: only two forces).', 'Upwards positive: R − 830g = 830a with a from (a).', 'Solve for R.'],
 lines=[
  ('Car alone, upwards positive: forces R up (from crate floor), 830g down', '', 'S-MECH-037', 'Newton\'s third law: the crate floor pushes the car up with the same R that the car pushes down on the crate.'),
  ('R − 830(9.8) = 830 × 0.93446…', 'M1 A1ft', 'S-MECH-026', 'M1: N2L for crate or car with the correct number of terms (sign errors accepted). A1ft: correct equation with your a. Crate version: 9500 − 55g − R = 55a.'),
  ('R = 8134 + 775.6… = 8910 N', 'A1', 'S-MECH-026', '8909.6… to 3 s.f.; keep a unrounded so the answer is accurate.')],
 ans='8910 N',
 dl=['Using 885 (the total mass) in an equation for one body — examiners report this was common.', 'Wrong direction of R in the chosen body\'s equation.', 'Using a rounded a = 0.93 gives 8908 — store the full value.'],
 chk='Crate check: 9500 − 55(9.8) − 8909.6 = 51.4 = 55 × 0.934 ✓.'))
P.append(dict(q='10(a)',
 rec='"Find the deceleration of P when t = 4" with v given as a function of t: acceleration a = dv/dt. Deceleration is the size of a negative acceleration, stated as a positive number.',
 plan=['Expand v = −2t² + 5t + 3.', 'Differentiate: a = 5 − 4t.', 'At t = 4, a = −11, so deceleration = 11 m s⁻².'],
 lines=[
  ('v = (2t + 1)(3 − t) = −2t² + 5t + 3 ⇒ dv/dt = 5 − 4t; at t = 4, dv/dt = −11', 'B1', 'S-MECH-015', 'Value of dv/dt at t = 4 is −11 (calculator allowed, BC = "by calculator"). Alternative scheme: M1 for dv/dt = 5 − 4t evaluated at t = 4.'),
  ('Deceleration of P is 11 m s⁻²', 'B1', 'S-MECH-003', 'Correct POSITIVE value, with units.')],
 ans='11 m s⁻²',
 dl=['"Deceleration −11" contradicts itself: deceleration is the positive magnitude.', 'Missing units m s⁻² loses the second B1.'],
 chk='5 − 4(4) = −11 is negative, so the acceleration is 11 m s⁻² in the negative direction and the positive number 11 is what is written ✓.'))
P.append(dict(q='10(b)',
 rec='"Instantaneously at rest" means v = 0. The factorised v gives the roots directly.',
 plan=['Solve (2t + 1)(3 − t) = 0 and keep the positive root.'],
 lines=[('(2t + 1)(3 − t) = 0 ⇒ t = −½ (reject, t ≥ 0) or t = 3; so t = 3 s', 'B1', 'S-MECH-017', 't = 3; if −½ appears it must be rejected.')],
 ans='t = 3',
 dl=['Leaving t = −½ alongside t = 3 without rejecting it.'],
 chk='v(3) = 7 × 0 = 0 ✓.'))
P.append(dict(q='10(c)',
 rec='"Total distance … between t = 0 and t = 4" when P stops at t = 3 (from (b)): P reverses, so distance ≠ displacement. Split the integral at t = 3 and add the sizes.',
 plan=['∫₀³ v dt (forward displacement).', '∫₃⁴ v dt (negative: moving back).', 'Total distance = first + |second|.'],
 lines=[
  ('∫₀³ (−2t² + 5t + 3) dt = [−⅔t³ + 5t²/2 + 3t]₀³ = −18 + 22.5 + 9 = 27/2', 'B1', 'S-MECH-019', 'Correct 27/2 (calculator allowed).'),
  ('∫₃⁴ (−2t² + 5t + 3) dt = (−128/3 + 40 + 12) − 27/2 = 28/3 − 27/2 = −25/6', 'B1', 'S-MECH-019', 'Correct −25/6: the negative sign shows P moving back towards its start.'),
  ('Total distance = 27/2 + 25/6 = 53/3 = 17.7 m', 'B1', 'S-MECH-019', 'Exact 53/3 or 17.7 (at least 3 s.f.).')],
 ans='53/3 m ≈ 17.7 m',
 dl=['One integral from 0 to 4 gives 28/3 = 9.33 (the displacement), the most common error; it earns only SC B1.', 'Subtracting 25/6 instead of adding its size.'],
 chk='Distance (17.7) ≥ |displacement| (9.33) ✓, and 27/2 − 25/6 = 28/3 ✓.'))
P.append(dict(q='11(a)',
 rec='"Determine the two values of t at which the car and motorcycle are the same distance from the traffic lights": two bodies, each with its own displacement expression measured from the lights, the motorcycle starting 1.5 s later. Equate them.',
 plan=['Car: u = 0, a = 4, s = ut + ½at² = 2t².', 'Motorcycle: constant 16 m s⁻¹ for (t − 1.5) s: s = 16(t − 1.5).', 'Equate → quadratic → solve.'],
 lines=[
  ('Car (u = 0, a = 4): s = 0 × t + ½(4)t² = 2t²', 'M1* A1', 'S-MECH-013', 'M1* for attempting the motion of one vehicle (motorcycle with a = 0, s = 16t allowed for this mark, or car with u = 0); A1 car s = 2t².'),
  ('Motorcycle (a = 0) has been moving for (t − 1.5) s: s = 16(t − 1.5)', 'A1', 'S-MECH-013', 'Correct, including the 1.5 s delay.'),
  ('2t² = 16(t − 1.5) ⇒ 2t² − 16t + 24 = 0 ⇒ t² − 8t + 12 = 0', 'M1dep*', 'S-MECH-013', 'Equate to obtain a three-term quadratic in t.'),
  ('(t − 2)(t − 6) = 0', 'M1', 'S-MECH-005', 'Attempt to solve the quadratic ("Determine": show the method); must give two positive values.'),
  ('t = 2 and t = 6', 'A1', 'S-MECH-005', 'Both values.')],
 ans='t = 2 and t = 6',
 dl=['s = 16t (ignoring the delay) gives 2t² = 16t and the impossible "meeting" at t = 0 — reported as common.', 'Using t + 1.5 instead of t − 1.5.', '"Determine": a calculator-only solution of the quadratic risks the M mark.'],
 chk='t = 2: car 8 m, motorcycle 16(0.5) = 8 m ✓; t = 6: car 72 m, motorcycle 16(4.5) = 72 m ✓.'))
P.append(dict(q='11(b)',
 rec='"Describe the relative positions … when t₁ < t < t₂": between the two meeting times, who is further from the lights?',
 plan=['Test t = 4: car 32 m, motorcycle 40 m.'],
 lines=[('The motorcycle is ahead of the car (further from the lights).', 'B1', 'S-MECH-021', 'The motorcycle is ahead of the car.')],
 ans='The motorcycle is ahead of the car.',
 dl=['Saying the car is ahead (it is only ahead before t = 2 and after t = 6).'],
 chk='At t = 4: 16(2.5) = 40 > 2(16) = 32 ✓.'))
P.append(dict(q='11(c)',
 rec='"Maximum distance between the car and the motorcycle when t₁ < t < t₂": the separation is a quadratic in t; maximise it.',
 plan=['Separation d = 16(t − 1.5) − 2t² = −2t² + 16t − 24.', 'Its maximum is midway between the zeros 2 and 6, at t = 4 (or set dd/dt = 0).', 'Evaluate.'],
 lines=[
  ('d = 16(t − 1.5) − 2t² = −2(t − 2)(t − 6); maximum midway between the roots, t = 4  (or dd/dt = 16 − 4t = 0 ⇒ t = 4)', 'B1ft', 'S-MECH-014', 'Maximum at t = 4, the midpoint of your two times.'),
  ('d(4) = 16(4) − 24 − 2(4)²', 'M1', 'S-MECH-014', 'Method for the maximum separation: evaluate the difference of the two displacements at that t.'),
  ('= 8 m', 'A1', 'S-MECH-014', 'Correct with units.')],
 ans='8 m',
 dl=['Evaluating only one vehicle\'s position (40 m or 32 m) instead of the difference.', 'Examiners: most made no progress because they never wrote the separation as a function of t.'],
 chk='40 − 32 = 8 ✓.'))

build('p2-nov2020', P)
