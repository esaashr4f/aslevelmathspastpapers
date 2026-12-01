import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1',
 rec='"Has no real roots. Determine the set of possible values of k": a quadratic has no real roots exactly when its discriminant b² − 4ac (the part under the root in the quadratic formula) is negative. Here a = k, b = 3, c = k.',
 plan=['Write the discriminant on its own line: 9 − 4k².', 'Require 9 − 4k² < 0.', 'Critical values k = ±3/2; k² > 9/4 means outside them.'],
 lines=[
  ('Discriminant = 3² − 4(k)(k) = 9 − 4k²', 'B1', 'S-ALG-018', 'Correct discriminant of the given quadratic, written separately (not just inside the quadratic formula).'),
  ('No real roots: 9 − 4k² < 0 ⇒ k² > 9/4; critical values k = ±3/2', 'M1', 'S-ALG-027', 'Two critical values from your discriminant (or one correct inequality).'),
  ('k < −3/2 or k > 3/2', 'A1', 'S-ALG-028', 'Correct outside region (set notation {k : k < −3/2} ∪ {k : k > 3/2} also fine).')],
 ans='k < −3/2 or k > 3/2',
 dl=['Only the positive critical value 3/2.', 'Writing "k > ±3/2" or joining with "and".', 'Giving the inside region −3/2 < k < 3/2 (that is where there ARE real roots).', 'Using > 0 instead of < 0.'],
 chk='k = 2: Δ = 9 − 16 = −7 < 0, no real roots ✓; k = 1: Δ = 5 > 0, real roots, correctly excluded ✓.'))
P.append(dict(q='2',
 rec='"Solve the equation x√5 + 32 = x√45 + 2x" with DR, "in the form a√5 + b": the equation is LINEAR in x with surd coefficients. Collect the x terms, factorise x out, simplify √45, then rationalise.',
 plan=['√45 = 3√5.', 'Collect x terms: x(√5 − 3√5 − 2) = −32.', 'x = 16/(√5 + 1).', 'Multiply top and bottom by √5 − 1.'],
 lines=[
  ('√45 = √9 × √5 = 3√5', 'B1', 'S-ALG-003', 'Replacing √45 by 3√5 (could appear at any point).'),
  ('x√5 − 3√5x − 2x = −32 ⇒ x(−2√5 − 2) = −32 ⇒ x = 32/(2√5 + 2) = 16/(√5 + 1)', 'M1*', 'S-ALG-005', 'Rearranging and factorising out x.'),
  ('x = 16(√5 − 1)/((√5 + 1)(√5 − 1)) = 16(√5 − 1)/(5 − 1)', 'M1dep*', 'S-ALG-004', 'Correct rationalising: multiply by the conjugate (√5 − 1)/(√5 − 1); (√5 + 1)(√5 − 1) = 5 − 1 = 4.'),
  ('x = 4(√5 − 1) = 4√5 − 4', 'A1', 'S-ALG-005', 'cao, a = 4, b = −4, with correct working seen.')],
 ans='x = 4√5 − 4',
 dl=['Not factorising out x (examiners: the most common stall).', 'Jumping to 4√5 − 4 without the rationalising lines under DR.', 'A decimal answer (4.94) earns nothing under DR.', 'If you square both sides (alternative scheme: 16x² + 128x − 1024 = 0), you must keep only x = 4√5 − 4.'],
 chk='x = 4√5 − 4 ≈ 4.944: LHS 4.944 × 2.236 + 32 = 43.06; RHS 4.944 × 6.708 + 9.889 = 43.06 ✓.'))
P.append(dict(q='3(a)(i)',
 rec='"Write down the greatest height": h = 15 − 14cos(kt)°, and cos lies between −1 and 1, so h is largest when cos = −1.',
 plan=['cos(kt) = −1 ⇒ h = 15 + 14.'],
 lines=[('Greatest when cos(kt)° = −1: h = 15 + 14 = 29 m', 'B1', 'S-TRIG-017', '29.')],
 ans='29 m',
 dl=['15 m (the centre height) was a common wrong answer.'],
 chk='29 − 15 = 14 = the radius of the wheel ✓.'))
P.append(dict(q='3(a)(ii)',
 rec='"Write down the least height": smallest h when cos(kt)° = 1.',
 plan=['cos(kt) = 1 ⇒ h = 15 − 14.'],
 lines=[('Least when cos(kt)° = 1: h = 15 − 14 = 1 m', 'B1', 'S-TRIG-017', '1.')],
 ans='1 m',
 dl=['0 m (the seat never touches the ground in this model).'],
 chk='At t = 0 (lowest point), cos 0 = 1 gives h = 1 ✓.'))
P.append(dict(q='3(b)',
 rec='"First returns to its lowest point after 150 seconds": one full turn takes 150 s, so the angle kt (in degrees) goes from 0 to 360 in that time.',
 plan=['h(150) = 1 ⇒ cos(150k)° = 1.', 'First positive solution: 150k = 360.'],
 lines=[
  ('15 − 14cos(150k)° = 1 ⇒ cos(150k)° = 1 ⇒ 150k = 360 (the first angle after 0 with cosine 1)', 'M1', 'S-TRIG-018', 'Setting h = least height at t = 150 and getting cos(150k) = 1, or stating 150k = 360. t = 150 must be used.'),
  ('k = 2.4', 'A1', 'S-TRIG-018', 'Correct value (a bare k = 2.4 earns M1 A1).')],
 ans='k = 2.4',
 dl=['cos(150k) = 1 ⇒ 150k = 0: that is the START, not the first return.', 'Treating cos(150k) as 150 cos k — the 150k is inside the cosine.', 'Radians: 150k = 2π gives the M1 only; the model uses degrees.'],
 chk='Period of cos(2.4t)° is 360/2.4 = 150 s ✓.'))
P.append(dict(q='3(c)',
 rec='"Determine for how long a seat is 20 metres or more above the ground during one complete revolution", to the nearest 0.1 s: solve h = 20 for the two times in one turn, then subtract.',
 plan=['15 − 14cos(2.4t) = 20 ⇒ cos(2.4t) = −5/14.', '2.4t = 110.92…° or 360° − 110.92…° = 249.08…°.', 't = 46.22… and 103.78…', 'Time above 20 m = 103.78 − 46.22.'],
 lines=[
  ('15 − 14cos(2.4t)° = 20 ⇒ cos(2.4t)° = −5/14', 'M1*', 'S-TRIG-019', 'An equation of the form cos(kt) = k₁ with −1 ≤ k₁ ≤ 1 (inequalities also fine).'),
  ('2.4t = 110.924…° ⇒ t = 46.2186…', 'M1dep*', 'S-TRIG-019', 'At least one value of t correct from your equation (calculator in DEGREES).'),
  ('second solution: 2.4t = 360° − 110.924…° = 249.075…° ⇒ t = 103.781…; time = 103.781… − 46.218… (or 150 − 2 × 46.218…)', 'M1', 'S-TRIG-019', 'Subtract your two positive values (dependent on the previous two M marks). The seat is high between these times (h is largest at t = 75, halfway).'),
  ('= 57.6 s', 'A1', 'S-TRIG-019', '57.5626… to 1 decimal place as asked; A0 if radians were used.')],
 ans='57.6 s',
 dl=['Finding only one time (46.2) — examiners: the commonest error.', 'Sign slip giving cos(kt) = +5/14.', 'Radian mode.', 'Not rounding to the nearest tenth.'],
 chk='The interval 46.2 to 103.8 is centred on t = 75, the top of the wheel ✓; 57.6 s is less than half of 150 s, sensible since 20 m is above the centre (15 m) ✓.'))
P.append(dict(q='4(a)',
 rec='"First three terms in the expansion, in ascending powers of x, of (2 + ⅓kx)⁶": binomial expansion (a + b)ⁿ = aⁿ + ⁿC₁aⁿ⁻¹b + ⁿC₂aⁿ⁻²b² + … from the formula booklet, with a = 2, b = ⅓kx, n = 6.',
 plan=['Write each term as coefficient × power of 2 × power of (⅓kx) in a bracket.', 'Simplify each coefficient fully.'],
 lines=[
  ('(2 + ⅓kx)⁶ = 2⁶ + ⁶C₁(2⁵)(⅓kx) + ⁶C₂(2⁴)(⅓kx)² + …', 'M1', 'S-BIN-003', 'At least two of these terms with correct binomial coefficients and correct powers of 2 and ⅓kx.'),
  ('= 64 + 64kx …', 'A1', 'S-BIN-003', '6 × 32 × ⅓ = 64.'),
  ('… + (80/3)k²x²', 'A1', 'S-BIN-003', '15 × 16 × (1/9) = 240/9 = 80/3 — the ⅓ AND the k are squared.')],
 ans='64 + 64kx + (80/3)k²x²',
 dl=['Unsimplified 240/9 k²x².', '80k²x², 80kx² or (80/3)kx²: forgetting to square ⅓ or k.', 'Writing terms in descending powers.', 'Using kx instead of ⅓kx is treated as a misread (−2).'],
 chk='k = 3, x = 0.01: (2.01)⁶ = 65.944…; 64 + 1.92 + 0.024 = 65.944 ✓.'))
P.append(dict(q='4(b)',
 rec='"In the expansion of (3 − 4x)(2 + ⅓kx)⁶, the constant term is equal to the coefficient of x²": multiply out only the terms that give x⁰ and x², then write the stated condition as an equation.',
 plan=['Constant term: 3 × 64 = 192.', 'x² coefficient: 3 × (80/3)k² + (−4) × 64k = 80k² − 256k.', 'Set equal: 80k² − 256k = 192 → 5k² − 16k − 12 = 0.', 'Quadratic formula; keep the positive root, exact.'],
 lines=[
  ('(3 − 4x)(64 + 64kx + (80/3)k²x² + …): x² coefficient = 3(80/3)k² − 4(64k) = 80k² − 256k; constant = 192', 'M1*', 'S-BIN-006', 'Two products from (a) combined to give the x² coefficient (the cross term −4x × 64kx is essential).'),
  ('80k² − 256k = 192 ⇒ 5k² − 16k − 12 = 0 ⇒ k = (16 ± √(256 + 240))/10', 'M1dep*', 'S-BIN-007', 'Forming the three-term quadratic using 3 × (your constant term) and solving.'),
  ('k = (16 + √496)/10 = (8 + 2√31)/5  (k > 0)', 'A1', 'S-ALG-012', 'Exact positive root only (√496 = 4√31).')],
 ans='k = (8 + 2√31)/5',
 dl=['Setting the x² coefficient equal to k or 0 instead of the constant term.', 'Missing the −4x × 64kx term.', 'A decimal (3.83) is not exact.', 'Offering the negative root as well.'],
 chk='k = 3.827: 80k² − 256k = 1171.8 − 979.8 = 192 ✓.'))
P.append(dict(q='5(a)',
 rec='"Give details of the stretch" taking y = 2³ˣ to y = 2³ˣ⁺²: by the index law aᵐ⁺ⁿ = aᵐaⁿ, 2³ˣ⁺² = 2² × 2³ˣ = 4 × 2³ˣ, so every y-value is multiplied by 4.',
 plan=['Rewrite 2³ˣ⁺² = 4 × 2³ˣ.', 'y = 4f(x) is a stretch parallel to the y-axis, scale factor 4.'],
 lines=[
  ('2³ˣ⁺² = 2² × 2³ˣ = 4 × 2³ˣ, so it is a stretch with scale factor 4 …', 'B1', 'S-ALG-001', '"Scale factor 4" (or "factor 4"), not just "4" or "4 units". The comment must refer to a stretch.'),
  ('… parallel to the y-axis', 'B1', 'S-ALG-053', 'Direction: "parallel to the y-axis", "in the y-direction" or "vertically" — not "along/on/in the y-axis" or just "upwards".')],
 ans='Stretch, scale factor 4, parallel to the y-axis.',
 dl=['Scale factor 2 or ½ (examiners).', '"In the y-axis" or "along the y-axis" is refused wording.', 'If both marks are lost, rewriting as y = 4(2³ˣ) gets SC B1 only.'],
 chk='x = 0: 2⁰ = 1 becomes 2² = 4 = 4 × 1 ✓.', skills=['S-ALG-001', 'S-ALG-050', 'S-ALG-053']))
P.append(dict(q='5(b)',
 rec='"AB parallel to the y-axis", "difference between the y-coordinates … is 36", answer as m log₂ n: A and B share the same x, so 2³ˣ⁺² − 2³ˣ = 36. Use the index law first, THEN take logs.',
 plan=['2³ˣ⁺² − 2³ˣ = 36.', '4 × 2³ˣ − 2³ˣ = 3 × 2³ˣ = 36 ⇒ 2³ˣ = 12.', '3x = log₂12 ⇒ x = ⅓log₂12.'],
 lines=[
  ('2³ˣ⁺² − 2³ˣ = 36', 'B1', 'S-EXPLOG-007', 'Correct equation in x (or 4y_A − y_A = 36).'),
  ('4 × 2³ˣ − 2³ˣ = 36 ⇒ 3 × 2³ˣ = 36 ⇒ 2³ˣ = 12 ⇒ 3x = log₂12', 'M1', 'S-ALG-001', 'Simplify to 2³ˣ = k with k > 0, then take logs (any base).'),
  ('x = ⅓log₂12', 'A1', 'S-EXPLOG-007', 'm = ⅓, n = 12 (oe, e.g. log₂(12^⅓)).')],
 ans='x = ⅓ log₂ 12',
 dl=['Taking logs of 2³ˣ⁺² − 2³ˣ directly: log(a − b) is not log a − log b (examiners: very common).', 'A decimal (1.19) instead of the m log₂ n form.'],
 chk='2³ˣ = 12 ⇒ y_A = 12, y_B = 48, difference 36 ✓.'))
P.append(dict(q='6(a)',
 rec='"Show that AB = BC": use the distance formula √((x₂ − x₁)² + (y₂ − y₁)²) for both, exactly.',
 plan=['AB² = (−3 − 5)² + (1 − 0)².', 'BC² = (5 − 9)² + (0 − 7)².', 'Both √65.'],
 lines=[
  ('AB = √((−3 − 5)² + (1 − 0)²) = √(64 + 1), BC = √((5 − 9)² + (0 − 7)²) = √(16 + 49)', 'M1', 'S-COORD-003', 'Correct distance formula for AB or BC (or the squares); 3 of 4 values right.'),
  ('AB = √65 = BC', 'A1', 'S-COORD-003', 'Exact values shown equal, with a conclusion.')],
 ans='AB = BC = √65 (shown)',
 dl=['Comparing decimals (8.06 = 8.06) — exact values needed.', 'Writing AB = 65 when you mean AB².'],
 chk='64 + 1 = 65 and 16 + 49 = 65 ✓.'))
P.append(dict(q='6(b)',
 rec='"Show that angle ABC is not a right angle": if it were, Pythagoras would hold: AB² + BC² = AC². Show it does not, then conclude.',
 plan=['AC² = (−3 − 9)² + (1 − 7)² = 180.', 'AB² + BC² = 130 ≠ 180.', 'Conclude.'],
 lines=[
  ('AC² = (−3 − 9)² + (1 − 7)² = 144 + 36 = 180', 'M1', 'S-COORD-007', 'Attempt AC (or AC²); alternatively gradients m_AB = −1/8 and m_BC = 7/4.'),
  ('AB² + BC² = 65 + 65 = 130 ≠ 180 = AC², so Pythagoras does not hold and angle ABC is not a right angle.', 'A1', 'S-COORD-007', 'The calculation used in an explicit conclusion (or (−1/8)(7/4) = −7/32 ≠ −1, or cos ABC = −5/13 ≠ 0).')],
 ans='AB² + BC² = 130 ≠ 180 = AC², so ABC is not 90°.',
 dl=['A conclusion that does not refer to the calculation.'],
 chk='cos ABC = (65 + 65 − 180)/(2 × 65) = −50/130 = −5/13 ≠ 0 ✓.'))
P.append(dict(q='6(c)',
 rec='"Find the coordinates of the midpoint of AC": average the coordinates.',
 plan=['((−3 + 9)/2, (1 + 7)/2).'],
 lines=[('M = ((−3 + 9)/2, (1 + 7)/2) = (3, 4)', 'B1', 'S-COORD-002', '(3, 4).')],
 ans='(3, 4)',
 dl=['(6, 3) — subtracting instead of adding, a reported error.'],
 chk='M is halfway: from A, +6 across, +3 up reaches (3, 4), and the same again reaches C ✓.'))
P.append(dict(q='6(d)',
 rec='"Equation of the line of symmetry of the triangle", form px + qy = r: AB = BC, so ABC is isosceles with apex B; its line of symmetry joins B to the midpoint M(3, 4) of AC.',
 plan=['Gradient BM = (4 − 0)/(3 − 5) = −2.', 'y − 0 = −2(x − 5).', 'Rearrange to integers.'],
 lines=[
  ('Line through B(5, 0) and M(3, 4): (y − 0)/(4 − 0) = (x − 5)/(3 − 5) ⇒ y = −2(x − 5)', 'M1', 'S-COORD-004', 'Correct method for the line through B and your midpoint of AC.'),
  ('2x + y = 10', 'A1', 'S-COORD-005', 'Required form px + qy = r (oe integers).')],
 ans='2x + y = 10',
 dl=['Using line AC instead of BM.', 'Gradient as Δx/Δy.', 'Leaving y = −2x + 10 — not the requested form.'],
 chk='B: 10 + 0 = 10 ✓; M: 6 + 4 = 10 ✓.'))
P.append(dict(q='6(e)',
 rec='"Equation of the circle with centre A which passes through B": radius = AB, so r² = 65.',
 plan=['(x + 3)² + (y − 1)² = AB².'],
 lines=[
  ('(x + 3)² + (y − 1)²', 'B1', 'S-COORD-012', 'Correct left-hand side for centre (−3, 1); must be part of an equation.'),
  ('= 65', 'B1FT', 'S-COORD-012', 'Right-hand side = your AB² (not AB).')],
 ans='(x + 3)² + (y − 1)² = 65',
 dl=['= √65 on the right (that is r, not r²).', 'Sign errors: centre (−3, 1) gives (x + 3) and (y − 1).'],
 chk='B(5, 0): 64 + 1 = 65 ✓.'))
P.append(dict(q='6(f)',
 rec='"Find the coordinates of this second point" where the circle meets the line of symmetry: substitute y = 10 − 2x into the circle; one root is B (x = 5).',
 plan=['Substitute y = 10 − 2x: (x + 3)² + (9 − 2x)² = 65.', '5x² − 30x + 25 = 0 ⇒ x² − 6x + 5 = 0 ⇒ x = 1 or 5.', 'x = 1 gives y = 8.'],
 lines=[('(x + 3)² + (9 − 2x)² = 65 ⇒ 5x² − 30x + 25 = 0 ⇒ (x − 1)(x − 5) = 0; x = 5 is B, so x = 1, y = 10 − 2 = 8: (1, 8)', 'B1', 'S-COORD-023', '(1, 8).')],
 ans='(1, 8)',
 dl=['Long simultaneous working with slips — knowing one root is x = 5 lets you factorise quickly.'],
 chk='(1 + 3)² + (8 − 1)² = 16 + 49 = 65 ✓ and 2 + 8 = 10 ✓.'))
P.append(dict(q='7(a)',
 rec='"l₁ is the normal to C at (½, 3)", answer "ax + by + c = 0" with integers: gradient of curve at x = ½, negative reciprocal, line through the point.',
 plan=['dy/dx = 8x − 10.', 'At x = ½: −6; normal gradient 1/6.', 'y − 3 = (1/6)(x − ½); multiply by 12.'],
 lines=[
  ('dy/dx = 8x − 10', 'B1', 'S-CAL-005', 'Correct derivative.'),
  ('At x = ½: dy/dx = 4 − 10 = −6, so normal gradient = 1/6', 'M1*', 'S-CAL-011', 'Substitute x = ½ into your derivative and use m₁m₂ = −1.'),
  ('y − 3 = (1/6)(x − ½)', 'M1dep*', 'S-CAL-011', 'Line through (½, 3) with your normal gradient (not the tangent gradient).'),
  ('12y − 36 = 2x − 1 ⇒ 2x − 12y + 35 = 0', 'A1', 'S-COORD-005', 'Integer coefficients and "= 0".')],
 ans='2x − 12y + 35 = 0',
 dl=['Using 8 (the derivative\'s coefficient) or 10/8 (from setting dy/dx = 0) as the gradient.', 'x − 6y + 17.5 = 0 is not integer form.'],
 chk='(½, 3): 1 − 36 + 35 = 0 ✓.'))
P.append(dict(q='7(b)',
 rec='"Determine the inequalities that define the shaded region, including its boundaries": three boundaries — l₂ (the normal at the minimum is VERTICAL, since the tangent there is horizontal), the curve C, and l₁. "Including boundaries" → ≤, ≥.',
 plan=['Minimum: 8x − 10 = 0 ⇒ x = 1.25, so l₂ is x = 1.25; region to its right.', 'Region above C.', 'Region below l₁: 12y ≤ 2x + 35, i.e. 2x − 12y + 35 ≥ 0.'],
 lines=[
  ('x ≥ 1.25', 'B1', 'S-ALG-031', 'l₂ is x = 1.25 (normal to a horizontal tangent); region to the right.'),
  ('y ≥ 4x² − 10x + 7', 'B1', 'S-ALG-031', 'Above the curve.'),
  ('2x − 12y + 35 ≥ 0', 'B1FT', 'S-ALG-031', 'Below l₁ (oe y ≤ (2x + 35)/12), follow-through your l₁. Special case: all correct but strict or mixed signs scores B2.')],
 ans='x ≥ 1.25, y ≥ 4x² − 10x + 7, 2x − 12y + 35 ≥ 0',
 dl=['Giving only x ≥ 1.25.', 'Strict inequalities when boundaries are included.', 'Writing inequalities in labels (l₁, C) instead of equations.', 'Wrong direction for l₁: test a point.'],
 chk='Test a point inside the shading, (2, 3.1): 2 ≥ 1.25 ✓; curve at x = 2 is 3, so 3.1 ≥ 3 ✓; 4 − 37.2 + 35 = 1.8 ≥ 0 ✓.'))
P.append(dict(q='8',
 rec='"Given that ∫₄ᵃ (4/√x + 3) dx = 7, find the value of a", DR: integrate, substitute the limits, and you get an equation containing a and √a — a quadratic in disguise in √a.',
 plan=['4/√x = 4x^(−½); integral 8x^½ + 3x.', '(8√a + 3a) − (16 + 12) = 7.', '3a + 8√a − 35 = 0: quadratic in √a.', 'Factorise, reject √a = −5 explicitly, square.'],
 lines=[
  ('∫(4x^(−½) + 3) dx', 'M1*', 'S-CAL-022', 'Either term integrated correctly.'),
  ('= 8x^½ + 3x', 'A1', 'S-CAL-022', 'Both terms correct (4x^½/(½) = 8x^½).'),
  ('(8√a + 3a) − (8 × 2 + 12) = 7', 'M1dep*', 'S-CAL-027', 'Correct limits substituted and equated to 7 (one substitution error allowed).'),
  ('3a + 8√a − 35 = 0', 'M1', 'S-ALG-021', 'A three-term quadratic in √a (a = (√a)²).'),
  ('(3√a − 7)(√a + 5) = 0', 'M1', 'S-ALG-021', 'Correct method to solve for √a, by hand (DR); dependent on all previous M marks.'),
  ('√a ≠ −5 since √a cannot be negative, so √a = 7/3', 'A1', 'S-ALG-022', 'Explicit rejection of −5 (no specific justification needed, but write it).'),
  ('a = 49/9', 'A1', 'S-ALG-022', 'Correct value only. (Squaring route: 9a² − 274a + 1225 = 0, reject a = 25 explicitly.)')],
 ans='a = 49/9',
 dl=['Writing 4/√x as 4x^(−1) or 4x^½.', 'Integral 2x^½ + 3x (dividing instead of multiplying by 2).', 'Giving a = 7/3 (that is √a).', 'Not explicitly rejecting −5.', 'Calculator-only solving of the quadratic under DR.'],
 chk='[8√x + 3x] from 4 to 49/9: (56/3 + 49/3) − 28 = 35 − 28 = 7 ✓.'))
P.append(dict(q='9(a)',
 rec='"Find the time … for which the cyclist is decelerating": constant deceleration 0.3 from 15 m s⁻¹ to 0. v = u + at.',
 plan=['0 = 15 − 0.3t.'],
 lines=[('0 = 15 − 0.3t ⇒ t = 15/0.3 = 50 s', 'B1', 'S-MECH-004', '50.')],
 ans='50 s',
 dl=['Using a = +0.3 with u = 15, v = 0 gives a negative time — deceleration means a = −0.3.'],
 chk='0.3 × 50 = 15 ✓.'))
P.append(dict(q='9(b)',
 rec='"Sketch a velocity-time graph" (no scale or values needed): three straight stages — accelerate, constant speed, decelerate — a trapezium.',
 plan=['Line up from O, horizontal line at 15, line down to v = 0.', 'Make the first slope steeper than the last (20 s vs 50 s for the same 15 m s⁻¹ change).'],
 lines=[('[Sketch] straight line from O rising to a horizontal section, then a straight line down to the t-axis; the rising line steeper than the falling one', 'B1', 'S-MECH-008', 'Correct (t, v) shape; no values required. Examiners wanted the gradients to reflect the given information.')],
 ans='Trapezium-shaped v–t graph: steep rise, horizontal, gentler fall to 0.',
 dl=['Drawing the deceleration steeper than the acceleration (it takes longer: 50 s > 20 s).'],
 chk='Accelerating gradient 15/20 = 0.75 > 0.3 ✓.'))
P.append(dict(q='9(c)',
 rec='"Total distance … 1950 m. Find the time … at constant velocity": distance = area under the v–t graph. Two triangles plus a rectangle of unknown width T.',
 plan=['Triangle ½(15)(20) = 150, rectangle 15T, triangle ½(15)(50) = 375.', 'Sum = 1950; solve for T.'],
 lines=[
  ('½(15)(20) + 15T + ½(15)(50) = 1950', 'M1', 'S-MECH-011', 'Correct area equation using your 50 s (may not be earned until e.g. 1425/15 is seen).'),
  ('150 + 15T + 375 = 1950 ⇒ 15T = 1425 ⇒ T = 95 s', 'A1', 'S-MECH-011', '95.')],
 ans='95 s',
 dl=['Rectangles 15 × 20 and 15 × 50 for the sloping stages: while accelerating the cyclist is NOT at 15 m s⁻¹ all the time.', 'T = 1950/15 = 130 (ignoring the sloping stages).', 'Giving the total journey time instead of the constant-speed time.'],
 chk='Total time 20 + 95 + 50 = 165 s; average speed 1950/165 ≈ 11.8 < 15 ✓.'))
P.append(dict(q='10(a)',
 rec='"Find an expression for v": a is given as a function of t (variable acceleration), so v = ∫a dt plus a constant, fixed by v = 2 at t = 1.',
 plan=['v = 2t² − 9t + c.', 'Use t = 1, v = 2.'],
 lines=[
  ('v = ∫(4t − 9) dt = 2t² − 9t + c', 'M1*', 'S-MECH-016', 'Integrate with at least one term correct (+c not needed for this mark).'),
  ('t = 1, v = 2: 2 = 2 − 9 + c ⇒ c = 9', 'M1dep*', 'S-MECH-016', 'Using the given condition to find c.'),
  ('v = 2t² − 9t + 9', 'A1', 'S-MECH-016', 'Correct (missing "v =" condoned).')],
 ans='v = 2t² − 9t + 9',
 dl=['Omitting + c.', 'v = (4t − 9)t — multiplying by t is not integrating; it scored nothing.'],
 chk='dv/dt = 4t − 9 ✓; v(1) = 2 − 9 + 9 = 2 ✓.'))
P.append(dict(q='10(b)',
 rec='"Instantaneously at rest when t = t₁ and t = t₂": solve v = 0.',
 plan=['2t² − 9t + 9 = 0 ⇒ (2t − 3)(t − 3) = 0.'],
 lines=[
  ('2t² − 9t + 9 = 0 ⇒ (2t − 3)(t − 3) = 0', 'M1', 'S-MECH-017', 'Set your quadratic v = 0 and solve.'),
  ('t₁ = 1.5, t₂ = 3', 'A1', 'S-MECH-017', 'Both values (calculator allowed).')],
 ans='t₁ = 1.5, t₂ = 3',
 dl=['Swapping t₁ and t₂ (t₁ < t₂).'],
 chk='v(1.5) = 4.5 − 13.5 + 9 = 0 ✓.'))
P.append(dict(q='10(c)',
 rec='"Total distance travelled … between t = 0 and t = t₂": P stops and reverses at t = 1.5, so split the integral there and add sizes.',
 plan=['∫₀^1.5 v dt.', '∫_1.5^3 v dt (negative).', 'Add magnitudes.'],
 lines=[
  ('∫₀^1.5 (2t² − 9t + 9) dt = [⅔t³ − 4.5t² + 9t]₀^1.5 = 2.25 − 10.125 + 13.5 = 45/8', 'B1FT', 'S-MECH-019', 'Correct value for ∫₀^t₁ v dt (calculator allowed).'),
  ('∫_1.5^3 (2t² − 9t + 9) dt = (18 − 40.5 + 27) − 45/8 = 4.5 − 5.625 = −9/8', 'B1FT', 'S-MECH-019', 'Correct value for ∫_t₁^t₂ v dt; negative, so P is moving backwards.'),
  ('Total distance = 45/8 + 9/8 = 6.75 m', 'B1', 'S-MECH-019', 'cao.')],
 ans='6.75 m',
 dl=['Limits 0 to 3 in one go gives 4.5 (displacement) and scored nothing — the same error as in 2022.', 'Subtracting 9/8 instead of adding its size.'],
 chk='45/8 − 9/8 = 36/8 = 4.5 = ∫₀³ v dt ✓, and 6.75 > 4.5 ✓.'))
P.append(dict(q='11(a)',
 rec='"By considering the motion of P, find the tension in the string connecting P and Q": P is on the rough horizontal table; horizontally only the tension (towards the pulley) and friction 4.5 N (opposing) act. Apply N2L to P alone.',
 plan=['Direction of motion (towards the pulley) positive.', 'T₁ − 4.5 = 0.6 × 3.5.'],
 lines=[
  ('P, towards the pulley positive: T₁ − 4.5 = 0.6 × 3.5', 'M1', 'S-MECH-024', 'N2L for P with the correct number of terms, dimensionally consistent (sign confusion allowed). P\'s weight is vertical, so it does not appear.'),
  ('T₁ = 2.1 + 4.5 = 6.6 N', 'A1', 'S-MECH-024', 'Correct tension.')],
 ans='6.6 N',
 dl=['Putting 0.6g into a horizontal equation.', 'Bringing Q\'s mass 0.4 into P\'s equation.'],
 chk='Resultant on P: 6.6 − 4.5 = 2.1 = 0.6 × 3.5 ✓.'))
P.append(dict(q='11(b)',
 rec='"Hence determine the value of m" to 3 s.f.: Q and R hang below the pulley and move DOWN with the same acceleration 3.5 m s⁻². Q feels T₁ up, its weight 0.4g down and the lower string T₂ pulling it down; R feels T₂ up and mg down.',
 plan=['g = 9.8, downwards positive for Q and R.', 'Q: 0.4g + T₂ − T₁ = 0.4 × 3.5.', 'R: mg − T₂ = 3.5m.', 'Add to eliminate T₂, solve for m.'],
 lines=[
  ('Q (down positive): T₂ + 0.4g − 6.6 = 0.4 × 3.5', 'M1', 'S-MECH-027', 'N2L for Q with a = 3.5, correct number of terms (sign confusion allowed).'),
  ('R (down positive): mg − T₂ = 3.5m', 'M1', 'S-MECH-027', 'N2L for R with a = 3.5. (Q and R together, (0.4 + m)g − T₁ = (0.4 + m)(3.5), scores M2 A1.)'),
  ('Both correct; add: (0.4 + m)(9.8) − 6.6 = (0.4 + m)(3.5) ⇒ 6.3(0.4 + m) = 6.6', 'A1', 'S-MECH-027', 'Both equations correct (with your T₁ from (a)).'),
  ('0.4 + m = 6.6/6.3 ⇒ m = 0.648', 'A1', 'S-MECH-028', '3 s.f. required (0.647619… = 68/105).')],
 ans='m = 0.648',
 dl=['Putting T₁ (not T₂) in R\'s equation — R is attached only to the lower string.', 'Missing T₂ in Q\'s equation, or adding extra terms.', 'Not giving 3 s.f.'],
 chk='From R: T₂ = m(9.8 − 3.5) = 0.6476 × 6.3 = 4.08 N; then Q: 4.08 + 3.92 − 6.6 = 1.4 = 0.4 × 3.5 ✓.'))
P.append(dict(q='11(c)',
 rec='"Show that, according to the model, P does not reach the pulley" after the lower string breaks at t = 0.4 s: two stages. Stage 1 (a = 3.5) gives distance and speed at the break. Stage 2: only P and Q are connected; recompute a (it becomes a deceleration), then find how far P slides before stopping. Compare the total with 2 m.',
 plan=['Stage 1: s = ½(3.5)(0.4)² = 0.28 m; v = 3.5 × 0.4 = 1.4 m s⁻¹.', 'Stage 2, towards pulley positive: P: T − 4.5 = 0.6a; Q: 0.4g − T = 0.4a.', 'Add: a = 0.4g − 4.5 = −0.58.', '0 = 1.4² + 2(−0.58)s ⇒ s = 1.69 m.', 'Total 1.97 m < 2 m.'],
 lines=[
  ('Before the break: s = ut + ½at² = 0 + ½(3.5)(0.4)² = 0.28 m', 'B1', 'S-MECH-004', 'Correct (unsimplified) expression for the distance in stage 1.'),
  ('Speed at the break: v = u + at = 3.5 × 0.4 = 1.4 m s⁻¹', 'B1', 'S-MECH-004', 'Correct (unsimplified) expression.'),
  ('After the break (towards the pulley / downwards positive): P: T − 4.5 = 0.6a; Q: 0.4g − T = 0.4a', 'M1* A1', 'S-MECH-030', 'M1* N2L for both P and Q after the break (correct number of terms, sign confusion allowed); A1 both correct. Adding: a = 3.92 − 4.5 = −0.58 m s⁻² (P is slowing down). M0 later if 3.5 is still used.'),
  ('0 = 1.4² + 2(−0.58)s ⇒ s = 1.96/1.16 = 1.6897… m', 'M1dep*', 'S-MECH-004', 'v² = u² + 2as with v = 0 and your u and a.'),
  ('Total = 0.28 + 1.6897… = 1.9697… m < 2 m, so P does not reach the pulley.', 'A1', 'S-MECH-031', 'AG: total distance compared explicitly with 2 m and the conclusion stated.')],
 ans='Total distance 0.28 + 1.69 = 1.97 m < 2 m, so P stops before the pulley.',
 dl=['Using a = 3.5 after the break (M0), or a = g, or keeping the old tension 6.6.', 'Assuming P stops when the string breaks (only 0.28 m).', 'Forgetting to add the 0.28 m.', 'No comparison with 2 m.'],
 chk='Q still pulls P with 0.4g = 3.92 N but friction 4.5 N is bigger, so P must decelerate ✓.'))
P.append(dict(q='11(d)',
 rec='"Identify one factor in the modelling that could account for" P reaching the pulley in reality: P fell short by only 0.03 m, so anything that makes the true distance a little longer — e.g. P and the pulley are not points.',
 plan=['Name one modelling assumption and its effect in a full sentence.'],
 lines=[('P and the pulley are modelled as having no size, but in reality P has dimensions, so its front edge reaches the pulley before its centre has moved 2 m.', 'B1', 'S-MECH-040', 'An answer referring to the dimensions of P and/or the pulley. Also accepted: friction not constant, string not light, string not inextensible/elastic, "friction". Refused: air resistance, surface smooth, particle smooth, friction on the pulley.')],
 ans='e.g. P (and the pulley) are not particles: their size means P reaches the pulley sooner.',
 dl=['Air resistance (it would make P stop sooner, not reach further) — B0.', 'Giving several factors when one is unacceptable.'],
 chk='Does the factor you named make P travel FURTHER (or the gap smaller)? Size of P: yes ✓.'))

build('p2-jun2023', P)
