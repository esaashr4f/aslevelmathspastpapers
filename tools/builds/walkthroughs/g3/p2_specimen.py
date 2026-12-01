import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import build

P = []
P.append(dict(q='1(a)(i)',
 rec='"Draw the graph of y = f(x + 3)": replacing x by x + 3 is a translation by the vector (−3, 0) — every point moves 3 LEFT; y-values do not change.',
 plan=['Take the key points of y = f(x): (0, 0), (1, 2), (2, 0).', 'Move each 3 left: (−3, 0), (−2, 2), (−1, 0).', 'Join them with the same straight-line shape.'],
 lines=[
  ('[Graph] the same triangular shape moved horizontally only', 'M1', 'S-ALG-049', 'A horizontal translation only is seen (any horizontal shift earns the M1).'),
  ('[Graph] vertices at (−3, 0), (−2, 2) and (−1, 0)', 'A1', 'S-ALG-054', 'All three coordinates correct: the shift is 3 to the left.')],
 ans='Peak shape with vertices (−3, 0), (−2, 2), (−1, 0).',
 dl=['Moving the graph 3 RIGHT (the "+3" inside the bracket moves it left).', 'Moving it up.'],
 chk='f((−2) + 3) = f(1) = 2, so (−2, 2) is on the new graph ✓.'))
P.append(dict(q='1(a)(ii)',
 rec='"Describe fully the transformation" from y = f(x) to y = −f(x): every y-value changes sign, x unchanged — a reflection, and "fully" means naming the mirror line.',
 plan=['State: reflection in the x-axis.'],
 lines=[('Reflection in the x-axis', 'B1', 'S-ALG-051', 'Must be a complete statement: the word reflection AND the mirror line.')],
 ans='Reflection in the x-axis.',
 dl=['"Reflection" alone scores 0.', 'Saying "in the y-axis" (that is y = f(−x)).'],
 chk='(1, 2) ↦ (1, −2): same x, opposite y ✓.'))
P.append(dict(q='1(b)(i)',
 rec='"State the coordinates of its image" under y = 4g(x): multiplying the whole function by 4 is a stretch parallel to the y-axis, factor 4 — y is multiplied by 4, x unchanged.',
 plan=['(2, 3) ↦ (2, 4 × 3).'],
 lines=[('(2, 3) ↦ (2, 12)', 'B1', 'S-ALG-052', '(2, 12).')],
 ans='(2, 12)',
 dl=['Changing x as well.'],
 chk='y = 4g(2) = 4 × 3 = 12 ✓.'))
P.append(dict(q='1(b)(ii)',
 rec='"Image when y = g(x) is transformed to y = g(4x)": replacing x by 4x is a stretch parallel to the x-axis with factor ¼ — x is DIVIDED by 4.',
 plan=['The new graph reaches height 3 when 4x = 2, i.e. x = ½.'],
 lines=[('g(4x) = 3 when 4x = 2, so (2, 3) ↦ (½, 3)', 'B1', 'S-ALG-052', '(½, 3).')],
 ans='(½, 3)',
 dl=['(8, 3): multiplying x by 4 scores 0.'],
 chk='g(4 × ½) = g(2) = 3 ✓.'))
P.append(dict(q='2',
 rec='"Solve 2cos²x = 2 − sin x for 0° ≤ x ≤ 180°" with DR: mixed cos² and sin, so use cos²x = 1 − sin²x to make an equation in sin x only. Factorise; never divide by sin x (you would lose the sin x = 0 roots).',
 plan=['2(1 − sin²x) = 2 − sin x.', 'Simplify: 2sin²x − sin x = 0.', 'Factorise: sin x(2sin x − 1) = 0.', 'sin x = 0: 0°, 180°; sin x = ½: 30°, 150°.'],
 lines=[
  ('2(1 − sin²x) = 2 − sin x ⇒ 2 − 2sin²x = 2 − sin x', 'M1', 'S-TRIG-009', 'Use cos²x = 1 − sin²x and simplify (one simplification step must be seen).'),
  ('2sin²x − sin x = 0', 'A1', 'S-TRIG-009', 'Correct two-term quadratic in sin x.'),
  ('sin x(2sin x − 1) = 0 ⇒ sin x = 0 or sin x = ½', 'M1', 'S-TRIG-012', 'Attempt to solve the two-term quadratic and invert correctly (must be seen — DR).'),
  ('sin x = ½: x = 30° or x = 180° − 30° = 150°', 'A1', 'S-TRIG-003', 'Both values (sin is symmetric about 90°).'),
  ('sin x = 0: x = 0° or x = 180°', 'A1', 'S-TRIG-012', 'Both values (the interval includes its end points).')],
 ans='x = 0°, 30°, 150°, 180°',
 dl=['Dividing by sin x loses 0° and 180°.', 'Missing 150° or 180°.', 'DR: the factorisation must be written.'],
 chk='x = 150°: 2(0.75) = 1.5 and 2 − 0.5 = 1.5 ✓; x = 180°: 2(1) = 2 = 2 − 0 ✓.'))
P.append(dict(q='3(a)',
 rec='"State what this model implies about the relationship between m and the rate of change of m": for m = 150e^(2t), dm/dt = 2 × 150e^(2t) = 2m, since d/dt e^(kt) = ke^(kt).',
 plan=['Differentiate: dm/dt = 300e^(2t) = 2m.', 'Say it in context.'],
 lines=[
  ('dm/dt = 2 × 150e^(2t) = 2m, so the rate of change of m is proportional to m', 'M1', 'S-EXPLOG-011', 'Uses gradient of e^(kx) = ke^(kx) (exponential model ⇒ rate proportional to amount).'),
  ('The number of members is growing at a rate (members per week) equal to twice the current number of members.', 'E1', 'S-EXPLOG-011', 'The relationship "rate of change = 2m" stated in context.')],
 ans='The rate of increase of membership is proportional to (twice) the membership: dm/dt = 2m.',
 dl=['Only "it increases exponentially" — the question asks about the RATE in relation to m.'],
 chk='At t = 0: dm/dt = 300 = 2 × 150 ✓.'))
P.append(dict(q='3(b)',
 rec='"Significance of the integer 150": put t = 0 (the launch); e⁰ = 1, so m = 150.',
 plan=['m(0) = 150.'],
 lines=[('At t = 0, m = 150e⁰ = 150: it is the number of members when the site is launched (the initial membership).', 'B1', 'S-EXPLOG-015', 'Initial membership.')],
 ans='The initial number of members (at launch, t = 0).',
 dl=['Calling it "the growth rate" (that is the 2).'],
 chk='e⁰ = 1 ✓.'))
P.append(dict(q='3(c)',
 rec='"Find the week in which the model predicts that the number of members first exceeds 60 000": solve 150e^(2t) = 60 000 with logs, then interpret t as a week (t = 2.99… lies in the 3rd week, between t = 2 and t = 3).',
 plan=['e^(2t) = 400.', '2t = ln 400.', 't = 2.995 ⇒ during week 3.'],
 lines=[
  ('150e^(2t) = 60000 ⇒ e^(2t) = 400', 'M1', 'S-EXPLOG-013', 'Correct equation and correct order of operations (divide by 150 before taking ln).'),
  ('2t = ln 400', 'A1', 'S-EXPLOG-013', 'Correct intermediate step (or ln 60000 = ln 150 + 2t).'),
  ('t = ½ln 400 = 2.995…, so the membership first exceeds 60 000 in week 3', 'A1', 'S-EXPLOG-013', 'Correct answer interpreted: t = 2.995 is just before the end of week 3.')],
 ans='Week 3 (t ≈ 2.995)',
 dl=['Stopping at t = 2.995 without naming the week.', 'Rounding to t = 3 and then saying week 4.', 'Taking ln before dividing by 150 (ln(150e^(2t)) is not 150 × 2t).'],
 chk='m(3) = 150e⁶ ≈ 60 514 > 60 000, and m(2.99) just below ✓.'))
P.append(dict(q='3(d)',
 rec='"The site only expects to attract 60 000 members. Suggest how the model could be refined": the exponential grows forever, so the refinement must stop it at 60 000.',
 plan=['Give one concrete change that caps m at 60 000.'],
 lines=[('Keep m = 150e^(2t) until m reaches 60 000, then model m as constant at 60 000 (the graph levels off).', 'B1', 'S-EXPLOG-016', 'A correct suggestion that limits the membership to 60 000.')],
 ans='e.g. once m reaches 60 000, take m = 60 000 (constant) from then on.',
 dl=['Vague "make it more accurate" with no mechanism.'],
 chk='Does your refined model ever exceed 60 000? It must not.'))
P.append(dict(q='4(a)',
 rec='"Find the position vector of the point D such that BC = AD" (vectors equal): AB means b − a (end minus start). So d − a = c − b.',
 plan=['BC = c − b = (4, −2).', 'd = a + BC.'],
 lines=[
  ('BC = c − b = (6, 3) − (2, 5) = (4, −2)', 'B1', 'S-VEC-002', 'Correct BC.'),
  ('AD = d − a, so d − (−2, 1) = (4, −2)', 'M1', 'S-VEC-007', 'Set d − a equal to BC (soi).'),
  ('OD = (2, −1)', 'A1', 'S-VEC-007', 'Correct position vector.')],
 ans='OD = (2, −1)',
 dl=['Using b − c (wrong direction) for BC.'],
 chk='BC = AD means ABCD is a parallelogram; check AD = (2 − (−2), −1 − 1) = (4, −2) = BC ✓.'))
P.append(dict(q='4(b)',
 rec='"Find the magnitude of AM", M the midpoint of BC: OM = ½(b + c); AM = m − a; magnitude by Pythagoras.',
 plan=['OM = ((2 + 6)/2, (5 + 3)/2) = (4, 4).', 'AM = (4, 4) − (−2, 1) = (6, 3).', '|AM| = √(36 + 9).'],
 lines=[
  ('OM = ½((2, 5) + (6, 3)) = (4, 4)', 'B1', 'S-VEC-005', 'Correct midpoint.'),
  ('AM = OM − OA = (4, 4) − (−2, 1) = (6, 3)', 'M1', 'S-VEC-002', 'Correct method for AM (soi).'),
  ('|AM| = √(6² + 3²) = √45 = 3√5', 'A1', 'S-VEC-003', '3√5 (6.71 accepted).')],
 ans='|AM| = 3√5 ≈ 6.71',
 dl=['Finding |OM| instead of |AM|.', 'Adding instead of subtracting OA.'],
 chk='3√5 = 6.708 and √45 = 6.708 ✓.'))
P.append(dict(q='5(a)',
 rec='"Show that this relationship may be expressed in the form log₁₀y = mx + c": take log₁₀ of y = pqˣ and use log(ab) = log a + log b and log(qˣ) = x log q. Then match to a straight line.',
 plan=['log y = log p + log qˣ = log p + x log q.', 'Compare with mx + c.'],
 lines=[
  ('log₁₀y = log₁₀(pqˣ) = log₁₀p + x log₁₀q', 'B1', 'S-EXPLOG-018', 'Correct use of the product and power laws.'),
  ('This is log₁₀y = mx + c with m = log₁₀q and c = log₁₀p', 'B1', 'S-EXPLOG-018', 'm and c identified.')],
 ans='log₁₀y = (log₁₀q)x + log₁₀p; m = log₁₀q, c = log₁₀p',
 dl=['Writing log(pqˣ) = log p × log qˣ.', 'Swapping m and c.'],
 chk='Gradient m < 0 is expected since y decreases, and log q < 0 ⇔ q < 1 ✓.'))
P.append(dict(q='5(b)',
 rec='"Estimate the values of p and q" from the plotted points of log₁₀y against x: draw a best-fit line; its gradient is log₁₀q and its intercept on the vertical axis (x = 0) is log₁₀p. Undo the logs with 10^( ).',
 plan=['Read two points on your line, e.g. (1, 2.37) and (5, 1.58).', 'Gradient ≈ −0.2 = log q ⇒ q = 10^(−0.2).', 'Intercept ≈ 2.5–2.6 = log p ⇒ p = 10^(intercept).'],
 lines=[
  ('Gradient = (1.58 − 2.37)/(5 − 1) ≈ −0.2 = log₁₀q', 'M1', 'S-EXPLOG-020', 'Gradient measured from the graph and identified as log q.'),
  ('q = 10^(−0.2) ≈ 0.63', 'A1', 'S-EXPLOG-020', 'q in [0.6, 0.7].'),
  ('Intercept log₁₀p ≈ 2.57 (line extended to x = 0), so p = 10^2.57 ≈ 370', 'B1', 'S-EXPLOG-020', 'p in [300, 400] (the scheme reads log p ≈ 2.5, p ≈ 320).')],
 ans='q ≈ 0.63, p ≈ 370 (any p in 300–400, q in 0.6–0.7)',
 dl=['Taking the gradient as q itself, or the intercept as p without 10^( ).'],
 chk='x = 1: 370 × 0.63 ≈ 233, close to the data value 235 ✓.'))
P.append(dict(q='5(c)',
 rec='"Use the model to predict when the number of missed appointments will fall below 20. Explain why this answer may not be reliable": y < 20 ⇔ log₁₀y < log₁₀20 ≈ 1.30; read x from the line. Then criticise extrapolation (going beyond the data, weeks 1–5).',
 plan=['log₁₀20 = 1.30.', '2.57 − 0.2x < 1.30 ⇒ x > 6.35 ⇒ week 7.', 'Reason: extrapolation.'],
 lines=[
  ('log₁₀20 = 1.30; line: 2.57 − 0.2x < 1.30 ⇒ x > 6.35, so in week 7', 'B1', 'S-EXPLOG-022', 'log 20 ≈ 1.3 used, giving week 7.'),
  ('This uses the model beyond the data (weeks 1–5): extrapolation assumes the same trend continues in the long term, which may not happen.', 'E1', 'S-EXPLOG-022', 'One valid explanation of unreliability.')],
 ans='Week 7; unreliable because it extrapolates beyond the observed weeks.',
 dl=['Giving x = 6.35 without saying the week.', 'A reason not tied to the model or data, e.g. "the data is wrong".'],
 chk='With the scheme\'s p = 320, q = 0.63: 320 × 0.63⁶ = 20.007 (just above 20) and 320 × 0.63⁷ = 12.6, so the first whole week below 20 is week 7 ✓.'))
P.append(dict(q='6(a)',
 rec='"Show by counter example that this suggestion is false": find ONE prime between 20 and 40 whose digit squares add to an even number, and say why it disproves the claim.',
 plan=['Primes 20–40: 23, 29, 31, 37.', '31: 3² + 1² = 10, even.'],
 lines=[
  ('31 is prime, and 3² + 1² = 9 + 1 = 10', 'M1', 'S-PROOF-005', 'A valid counter-example worked (37: 9 + 49 = 58 also works).'),
  ('10 is even, so the suggestion is false.', 'E1', 'S-PROOF-005', 'Conclusion: the sum is even, hence the statement is false.')],
 ans='31: 3² + 1² = 10, which is even, so the suggestion is false.',
 dl=['No conclusion sentence loses the E1.', 'Using a non-prime (e.g. 33).'],
 chk='31 has no factors other than 1 and 31 ✓; 10 = 2 × 5 is even ✓.'))
P.append(dict(q='6(b)',
 rec='"Prove that the sum of the squares of any three consecutive positive integers cannot be divided by 3": general proof by algebra — write the integers as n, n + 1, n + 2, expand, and show the sum is 3 × (integer) + 2.',
 plan=['n² + (n + 1)² + (n + 2)².', 'Expand: 3n² + 6n + 5.', 'Write as 3(n² + 2n + 1) + 2 and conclude.'],
 lines=[
  ('Let the integers be n, n + 1, n + 2. Sum of squares = n² + (n + 1)² + (n + 2)²', 'M1', 'S-PROOF-001', 'Valid general expressions for three consecutive integers, squared and added.'),
  ('= n² + n² + 2n + 1 + n² + 4n + 4 = 3n² + 6n + 5', 'A1FT', 'S-PROOF-002', 'Correct simplification (ft your expressions).'),
  ('= 3(n² + 2n + 1) + 2. Since n² + 2n + 1 is an integer, the sum is a multiple of 3 plus 2, so it leaves remainder 2 when divided by 3 and cannot be divided by 3.', 'E1', 'S-PROOF-003', 'The 3(…) + 2 structure AND the conclusion in words.')],
 ans='Sum = 3(n² + 2n + 1) + 2, remainder 2 on division by 3, so never divisible by 3.',
 dl=['Testing a few numbers is not a proof.', 'Stopping at 3n² + 6n + 5 without the "3(…) + 2" step and conclusion.'],
 chk='n = 1: 1 + 4 + 9 = 14 = 3(4) + 2 ✓.'))
P.append(dict(q='7',
 rec='"Differentiate f(x) = x⁴ from first principles": use f′(x) = lim_{h→0} [f(x + h) − f(x)]/h from the formula booklet, expanding (x + h)⁴ with the binomial expansion.',
 plan=['Expand (x + h)⁴.', 'Subtract x⁴, divide by h.', 'Let h → 0 and say why the h terms vanish, with correct notation.'],
 lines=[
  ('f(x + h) = (x + h)⁴ = x⁴ + 4x³h + 6x²h² + 4xh³ + h⁴', 'M1', 'S-CAL-002', 'Attempted expansion: powers of x and h in each term add to 4, coefficients attempted.'),
  ('[f(x + h) − f(x)]/h = (4x³h + 6x²h² + 4xh³ + h⁴)/h', 'M1', 'S-CAL-001', 'Forms [f(x + h) − f(x)]/h (at most two errors).'),
  ('= 4x³ + 6x²h + 4xh² + h³', 'A1', 'S-CAL-002', 'All terms correct after dividing by h.'),
  ('As h → 0, the terms 6x²h, 4xh² and h³ all tend to 0, leaving 4x³', 'A1', 'S-CAL-003', 'Some indication that the h terms vanish in the limit.'),
  ('f′(x) = lim_{h→0} [f(x + h) − f(x)]/h = lim_{h→0} (4x³ + 6x²h + 4xh² + h³) = 4x³', 'E1', 'S-CAL-003', 'Good use of limit and function notation throughout (needs both M1s).')],
 ans='f′(x) = 4x³',
 dl=['Writing "h = 0" instead of a limit.', 'Dropping "lim" or "f′(x) =" — the E1 is for the notation.', 'Expansion errors in (x + h)⁴: use the binomial coefficients 1, 4, 6, 4, 1.'],
 chk='Power rule: d/dx x⁴ = 4x³ ✓.'))
P.append(dict(q='8',
 rec='"Normal … parallel to 2x + 3y = 0", "Show that k = ½", "Find the equation of the circle" centre P with radius PQ: chain — gradient of the line = normal gradient ⇒ tangent gradient ⇒ k; then P, the normal, Q on the x-axis, PQ², circle.',
 plan=['2x + 3y = 0 has gradient −⅔, so the normal has gradient −⅔ and the tangent ³⁄₂.', 'dy/dx = ³⁄₂kx^½; at x = 4: 3k = ³⁄₂ ⇒ k = ½.', 'P = (4, ½ × 8) = (4, 4); normal y − 4 = −⅔(x − 4); y = 0 ⇒ Q(10, 0).', 'PQ² = 6² + 4² = 52; circle (x − 4)² + (y − 4)² = 52.'],
 lines=[
  ('2x + 3y = 0 ⇒ y = −⅔x, gradient −⅔ (so the normal at P has gradient −⅔)', 'M1', 'S-COORD-005', 'Gradient of the line identified (sign slip allowed).'),
  ('Tangent gradient = −1 ÷ (−⅔) = ³⁄₂', 'A1FT', 'S-COORD-006', 'm₁m₂ = −1 used on your gradient.'),
  ('y = kx^(3/2) ⇒ dy/dx = ³⁄₂kx^½', 'M1 A1', 'S-CAL-006', 'M1 attempt to differentiate (power decreases); A1 correct.'),
  ('At x = 4: dy/dx = ³⁄₂k(4)^½ = 3k, and this equals the tangent gradient ³⁄₂', 'M1', 'S-CAL-009', 'Substitute x = 4 and equate to the tangent gradient (or −1/(3k) = −⅔ using normals).'),
  ('3k = ³⁄₂ ⇒ k = ½', 'E1', 'S-CAL-009', 'AG: fully shown.'),
  ('P: y = ½(4)^(3/2) = ½ × 8 = 4, so P = (4, 4); normal: y − 4 = −⅔(x − 4)', 'M1', 'S-CAL-011', 'Coordinates of P and the normal equation with your values.'),
  ('y = 0: −4 = −⅔(x − 4) ⇒ x − 4 = 6 ⇒ Q = (10, 0)', 'A1', 'S-CAL-011', 'x = 10.'),
  ('PQ² = (10 − 4)² + (0 − 4)² = 36 + 16 = 52', 'M1', 'S-COORD-018', 'Pythagoras for PQ².'),
  ('(x − 4)² + (y − 4)² = 52', 'A1FT', 'S-COORD-012', 'Circle with centre P and r² = 52 (equivalent forms; ft your P and Q).')],
 ans='k = ½ (shown); (x − 4)² + (y − 4)² = 52',
 dl=['Using −⅔ as the TANGENT gradient: the normal is parallel to the line, the tangent is perpendicular.', 'Writing the right-hand side as 52² or √52: it is r² = 52.', 'Not showing 3k = ³⁄₂ before k = ½ (given answer).'],
 chk='Q(10, 0) is on the circle: 36 + 16 = 52 ✓; gradient PQ = −4/6 = −⅔, parallel to 2x + 3y = 0 ✓.'))
P.append(dict(q='9(a)',
 rec='"Calculate the acceleration of the car at t = 6": acceleration is the gradient of the v–t graph; t = 6 lies on the straight segment from (5, 4) to (8, 0).',
 plan=['Gradient = (0 − 4)/(8 − 5).'],
 lines=[
  ('a = (0 − 4)/(8 − 5)', 'M1', 'S-MECH-009', 'Gradient calculation with at most one error (or v = u + at with v = 0, u = 4, t = 3).'),
  ('a = −4/3 m s⁻²', 'A1', 'S-MECH-009', '−4/3 (or equivalent, −1.33).')],
 ans='−4/3 m s⁻²',
 dl=['Dropping the minus sign (the car is slowing down then, so the acceleration is negative).', 'Reading the wrong segment.'],
 chk='4 − (4/3)(3) = 0 at t = 8 ✓.'))
P.append(dict(q='9(b)',
 rec='"Give evidence to support Jasmit\'s statement" about distance (total path length) vs displacement (signed position from A) over 20 s: distance = total area between graph and t-axis; displacement = area above − area below.',
 plan=['Area above the axis (0 to 8 s): trapezium ½(5 + 8)(4) = 26.', 'Area below (8 to 20 s): triangle ½(12)(3) = 18.', 'Distance 44; displacement 26 − 18 = 8; compare 44 with 5 × 8 = 40.'],
 lines=[
  ('Distance = ½(5 + 8)(4) + ½(12)(3) = 26 + 18 = 44 m', 'M1', 'S-MECH-010', 'Attempt at both areas: the trapezium and the triangle.'),
  ('Displacement = 26 − 18 = 8 m', 'A1', 'S-MECH-010', 'Either the distance or the displacement correct.'),
  ('5 × 8 = 40 and 44 > 40, so the distance travelled is more than five times the displacement.', 'E1', 'S-MECH-010', 'A relevant explicit comparison (44 with 40).')],
 ans='Distance 44 m > 5 × 8 m = 40 m, so Jasmit is right.',
 dl=['No explicit comparison with 40.', 'Counting the area below the axis as positive in the displacement.'],
 chk='Displacement 8 m is positive: the car ends 8 m past A, and distance ≥ |displacement| ✓.'))
P.append(dict(q='10(a)',
 rec='"Determine what happens at t = 6" for s = 9t² − (3/2)t³ (displacement from O): substitute and interpret s.',
 plan=['s(6) = 324 − 324 = 0.', 'Interpret: back at O — the student catches it.'],
 lines=[
  ('s(6) = 9(36) − (3/2)(216) = 324 − 324 = 0', 'M1', 'S-MECH-021', 'Substitute t = 6.'),
  ('s = 0, so the boomerang is back at O, where the student catches it.', 'E1', 'S-MECH-021', 'Interpretation in context.')],
 ans='s = 0: the boomerang has returned to O and is caught.',
 dl=['Stating s = 0 with no interpretation loses the E1.'],
 chk='The model\'s domain ends at t = 6 — consistent with the catch ✓.'))
P.append(dict(q='10(b)',
 rec='"Find the greatest displacement of the boomerang from O": s is greatest where ds/dt = v = 0 (a turning point); v is found by differentiating s.',
 plan=['v = 18t − (9/2)t².', 'v = 0 ⇒ t = 0 or 4.', 't = 0 gives s = 0 (the throw), so the maximum is at t = 4: s = 48.'],
 lines=[
  ('v = ds/dt = 18t − (9/2)t²', 'M1', 'S-MECH-015', 'Differentiate s.'),
  ('Greatest displacement when v = 0: 18t − (9/2)t² = 0 ⇒ (9/2)t(4 − t) = 0', 'M1', 'S-MECH-018', 'Deduce that the greatest displacement is where v = 0, and solve.'),
  ('t = 0 or t = 4', 'A1', 'S-MECH-018', 'Both values.'),
  ('At t = 0, s = 0 (the throw), so the greatest displacement is at t = 4: s = 9(16) − (3/2)(64) = 144 − 96 = 48 m', 'E1', 'S-MECH-018', 'Reason for rejecting t = 0 and the value 48 m.')],
 ans='48 m (at t = 4)',
 dl=['Not explaining why t = 0 is not the answer.', 'Giving t = 4 instead of the displacement.'],
 chk='s(3) = 81 − 40.5 = 40.5 < 48 and s(5) = 225 − 187.5 = 37.5 < 48 ✓.'))
P.append(dict(q='10(c)',
 rec='"Find the velocity … 1 second before the student catches it": the catch is at t = 6, so use t = 5 in v.',
 plan=['t = 5.', 'v(5) = 90 − 112.5.'],
 lines=[
  ('Catch at t = 6, so t = 5', 'B1', 'S-MECH-021', 'Correct time t = 5.'),
  ('v(5) = 18(5) − (9/2)(25) = 90 − 112.5 = −22.5 m s⁻¹', 'B1', 'S-MECH-015', '−22.5: negative because the boomerang is moving back towards O.')],
 ans='−22.5 m s⁻¹',
 dl=['Using t = 1.', 'Dropping the sign (the question asks for velocity, not speed).'],
 chk='After t = 4 the boomerang returns, so v < 0 at t = 5 ✓.'))
P.append(dict(q='10(d)',
 rec='"Find the acceleration … 1 second before the student catches it": a = dv/dt at t = 5.',
 plan=['a = 18 − 9t.', 'a(5).'],
 lines=[
  ('a = dv/dt = 18 − 9t', 'M1', 'S-MECH-015', 'Differentiate v.'),
  ('a(5) = 18 − 45 = −27 m s⁻²', 'A1', 'S-MECH-015', '−27.')],
 ans='−27 m s⁻²',
 dl=['Substituting into v or s instead of a.'],
 chk='v is becoming more negative after t = 4, consistent with a < 0 ✓.'))
P.append(dict(q='11(a)',
 rec='"Explain why the ship continues to move directly east": add the forces as vectors. The j-components (north) cancel; the i-component (east) is positive. It is already moving east, so with no north–south force it gains no north–south velocity.',
 plan=['Tug forces: (350 + 250)i + (400 − 400)j = 600i.', 'Resistance 200 N acts west (against the eastward motion).', 'Resultant 400i: no j-component.'],
 lines=[
  ('Total tug force = (350i + 400j) + (250i − 400j) = 600i N; with resistance 200 N westward the resultant is 400i N, positive in the i (east) direction, so the ship keeps moving (and accelerating) east.', 'E1', 'S-MECH-035', 'The resultant force in the i direction is positive, so motion east.'),
  ('The j-components cancel (400 − 400 = 0), so there is zero resultant force north–south; the ship starts moving east with no north–south velocity, so it does not move north or south.', 'E1', 'S-MECH-036', 'Zero resultant in the j direction, so no north–south motion.')],
 ans='Resultant force 400i N: positive east, zero north–south, and initial velocity east, so it moves directly east.',
 dl=['Mentioning only the i-component (loses one E1).', 'Forgetting the ship is ALREADY moving east (no j-velocity to start with).'],
 chk='j-component of the resultant: 400 − 400 = 0 ✓.'))
P.append(dict(q='11(b)',
 rec='"Find the acceleration of the ship": N2L along the east direction (the line of motion), resultant = ma with m = 100 000 kg. No weight needed: the motion is horizontal.',
 plan=['East positive: 350 + 250 − 200 = 100 000a.'],
 lines=[
  ('East positive: 350 + 250 − 200 = 100000a', 'M1', 'S-MECH-024', 'F = ma with the i-components of the tug forces and the resistance (sign errors and one missing force allowed for M1).'),
  ('a = 400/100000 = 0.004 m s⁻²', 'A1', 'S-MECH-024', '0.004.')],
 ans='0.004 m s⁻²',
 dl=['Including the j-components (they cancel).', 'Adding the resistance instead of subtracting it.'],
 chk='100 000 × 0.004 = 400 = 600 − 200 ✓.'))
P.append(dict(q='11(c)',
 rec='"Find the time which the ship takes to move 400 m … Find its speed after moving that distance": constant acceleration, so suvat with u = 1.5, a = 0.004, s = 400. Time: s = ut + ½at² (a quadratic). Speed: v² = u² + 2as.',
 plan=['400 = 1.5t + 0.002t².', 'Solve; discard the negative root.', 'v² = 1.5² + 2(0.004)(400).'],
 lines=[
  ('s = ut + ½at²: 400 = 1.5t + ½(0.004)t²', 'M1', 'S-MECH-004', 'Use s = ut + ½at² with u = 1.5 and your a.'),
  ('0.002t² + 1.5t − 400 = 0', 'A1', 'S-MECH-005', 'Correct quadratic (any equivalent form).'),
  ('t = (−1.5 ± √(2.25 + 3.2))/0.004 = (−1.5 ± √5.45)/0.004', 'M1', 'S-MECH-005', 'Any method to solve your quadratic (calculator allowed).'),
  ('t = 208.63… ≈ 209 s (t = −958.6 rejected, since t > 0)', 'A1', 'S-MECH-005', '209 s (better accuracy fine, but NOT the truncated 208); the negative root must be clearly discarded.'),
  ('v² = u² + 2as = 1.5² + 2(0.004)(400) = 5.45', 'M1', 'S-MECH-004', 'v² = u² + 2as with your a (or v = u + at with your a and t).'),
  ('v = 2.33 m s⁻¹', 'A1', 'S-MECH-004', '2.3345… to 3 s.f.')],
 ans='209 s; 2.33 m s⁻¹',
 dl=['Truncating to 208 s.', 'Leaving the negative root un-discarded.', 'Using the rounded t in v = u + at too early (gives a slightly different v).'],
 chk='v = u + at: 1.5 + 0.004 × 208.63 = 2.3345 ✓, matching v² = 5.45 ✓.'))

build('p2-specimen', P)
