from common import *

S, C, T = (lambda a: math.sin(d(a))), (lambda a: math.cos(d(a))), (lambda a: math.tan(d(a)))
asin = lambda v: math.degrees(math.asin(v))
acos = lambda v: math.degrees(math.acos(v))
atan = lambda v: math.degrees(math.atan(v))
UNIT = "Definition (unit circle): for any angle θ, the point at angle θ anticlockwise from the positive x-axis on the circle x² + y² = 1 is (cos θ, sin θ), and tan θ = sin θ/cos θ."

# ---------------- TRIGONOMETRY ----------------
E('soh-cah-toa', [
  "Established result: triangles with the same angles are similar, so the ratios of their sides are equal.",
  "So in a right-angled triangle the ratio opposite/hypotenuse depends only on the angle θ, not on the triangle's size. Definition: sin θ = opp/hyp, cos θ = adj/hyp, tan θ = opp/adj.",
  "tan θ = opp/adj = (opp/hyp)/(adj/hyp) = sin θ/cos θ.",
  "Established result (Pythagoras, Euclid's Elements I.47): a² + b² = c², with c the hypotenuse.",
], "⚠ The triangle definitions only work for 0° < θ < 90°. For all other angles, sin and cos are defined by the unit circle (the point at angle θ is (cos θ, sin θ)); that definition is what the AS graphs, CAST and the symmetry rules use.",
  "A 5 m ladder makes 70° with level ground. How high up the wall does it reach (3 s.f.)? Then show that sin²70° + cos²70° = 1 follows from Pythagoras in this triangle.",
  "Height = 5 sin 70° = 4.70 m. Base = 5 cos 70°. Pythagoras: (5 sin 70°)² + (5 cos 70°)² = 5², and dividing by 25 gives sin²70° + cos²70° = 1.",
  lambda: r3(5*S(70)) == 4.70 and eq(S(70)**2+C(70)**2, 1))

E('exact-triangles', [
  "Half-square: a square of side 1 cut along a diagonal. The diagonal is √(1² + 1²) = √2 (Pythagoras), and the angles are 45°, 45°, 90°.",
  "Half-equilateral: an equilateral triangle of side 2 cut by its line of symmetry. The base becomes 1, the hypotenuse stays 2, and the height is √(2² − 1²) = √3.",
  "Its angles: 60° (an angle of the equilateral triangle), 30° (half of 60°) and 90°.",
  "Reading opp/hyp, adj/hyp and opp/adj from these two triangles gives every exact value for 30°, 45° and 60°.",
], None,
  "Use the half-equilateral triangle to prove that tan 60° = √3 and that sin 30° = cos 60°.",
  "At the 60° angle: opposite = √3, adjacent = 1, so tan 60° = √3. sin 30° and cos 60° are both (side of length 1)/(hypotenuse 2) = 1/2, because the side opposite 30° is the side adjacent to 60°.",
  lambda: eq(T(60), math.sqrt(3)) and eq(S(30), C(60)) and eq(S(30), 0.5))

E('exact-30', [
  "Use the half-equilateral triangle: sides 1, √3, 2, with the 30° angle opposite the side of length 1.",
  "sin 30° = opp/hyp = 1/2.",
  "cos 30° = adj/hyp = √3/2.",
  "tan 30° = opp/adj = 1/√3, and multiplying top and bottom by √3 gives √3/3.",
], None,
  "Without a calculator, show that 2 sin 30° cos 30° = sin 60°.",
  "2 × (1/2) × (√3/2) = √3/2, and sin 60° = √3/2.",
  lambda: eq(2*S(30)*C(30), S(60)) and eq(S(60), math.sqrt(3)/2))

E('exact-45', [
  "Use the half-square: sides 1, 1, √2, angles 45°, 45°, 90°.",
  "sin 45° = 1/√2 = √2/2 (rationalise by multiplying top and bottom by √2).",
  "cos 45° is the same, because the two shorter sides are equal.",
  "tan 45° = 1/1 = 1.",
], None,
  "Without a calculator, find the exact area of a triangle with sides 6 cm and 8 cm and an included angle of 45°.",
  "Area = ½ × 6 × 8 × sin 45° = 24 × √2/2 = 12√2 cm².",
  lambda: eq(0.5*6*8*S(45), 12*math.sqrt(2)))

E('exact-60', [
  "Use the half-equilateral triangle: at the 60° angle, opposite = √3, adjacent = 1, hypotenuse = 2.",
  "sin 60° = √3/2, cos 60° = 1/2.",
  "tan 60° = √3/1 = √3.",
], None,
  "Without a calculator, show that cos²60° − sin²60° = cos 120°.",
  "cos²60° − sin²60° = 1/4 − 3/4 = −1/2. cos 120° = −cos 60° = −1/2 (point at 120° is the reflection of the point at 60° in the y-axis).",
  lambda: eq(C(60)**2-S(60)**2, C(120)) and eq(C(120), -0.5))

E('exact-90', [
  UNIT,
  "At 0°, 90°, 180°, 270° the points are (1, 0), (0, 1), (−1, 0), (0, −1).",
  "Read cos θ as the x-coordinate and sin θ as the y-coordinate: sin = 0, 1, 0, −1 and cos = 1, 0, −1, 0.",
  "tan θ = sin θ/cos θ, which divides by zero at 90° and 270°, so tan is undefined there.",
], None,
  "Use tan θ = sin θ/cos θ to explain why tan 90° is undefined, and what tan θ does as θ increases towards 90°.",
  "At 90°, cos θ = 0, and division by 0 is undefined. Just below 90°, sin θ is close to 1 and cos θ is a small positive number, so tan θ becomes very large and positive (tan 89.9° ≈ 573): the graph has an asymptote at 90°.",
  lambda: r3(T(89.9)) == 573 and eq(C(90), 0))

E('exact-related', [
  "Use the unit circle symmetries (next three cards) to move each angle to an acute one, then attach the sign for its quadrant.",
  "sin 150° = sin(180° − 30°) = sin 30° = 1/2. cos 120° = −cos 60° = −1/2 (reflection in the y-axis changes the sign of x).",
  "tan 135° = −tan 45° = −1. sin 210° = −sin 30° = −1/2 (210° is in the third quadrant, where y < 0).",
  "cos 300° = cos(360° − 60°) = cos 60° = 1/2.",
], None,
  "Without a calculator, find sin 330°, cos 225° and tan 240°.",
  "sin 330° = −sin 30° = −1/2. cos 225° = −cos 45° = −√2/2. tan 240° = tan(180° + 60°) = tan 60° = √3.",
  lambda: eq(S(330), -0.5) and eq(C(225), -math.sqrt(2)/2) and eq(T(240), math.sqrt(3)))

E('sym-sin', [
  UNIT,
  "The point at 180° − θ is the reflection of the point at θ in the y-axis: (−cos θ, sin θ).",
  "Its y-coordinate is the same, so sin(180° − θ) = sin θ.",
  "So if α = sin⁻¹k, then 180° − α also has sine k: two solutions in [0°, 360°].",
], None,
  "Solve sin x = 0.6 for 0° ≤ x ≤ 360°, giving answers to 1 d.p.",
  "α = sin⁻¹0.6 = 36.9°. The second solution is 180° − 36.87° = 143.1°.",
  lambda: round(asin(0.6), 1) == 36.9 and round(180-asin(0.6), 1) == 143.1 and eq(S(180-asin(0.6)), 0.6))

E('sym-cos', [
  UNIT,
  "The point at −θ is the reflection of the point at θ in the x-axis: (cos θ, −sin θ). Same x-coordinate, so cos(−θ) = cos θ.",
  "A full turn is 360°, so −θ and 360° − θ give the same point: cos(360° − θ) = cos θ.",
  "So cos x = k gives α = cos⁻¹k and 360° − α in [0°, 360°].",
], None,
  "Solve cos x = −0.4 for 0° ≤ x ≤ 360°, to 1 d.p.",
  "α = cos⁻¹(−0.4) = 113.6°. Second solution 360° − 113.58° = 246.4°.",
  lambda: round(acos(-0.4), 1) == 113.6 and round(360-acos(-0.4), 1) == 246.4)

E('sym-tan', [
  UNIT,
  "The point at 180° + θ is opposite the point at θ through the origin: (−cos θ, −sin θ).",
  "tan(180° + θ) = (−sin θ)/(−cos θ) = sin θ/cos θ = tan θ. So tan repeats every 180°.",
  "So tan x = k gives α = tan⁻¹k and α + 180° (then add or subtract 180° to stay in the interval).",
], None,
  "Solve tan x = −2 for 0° ≤ x ≤ 360°, to 1 d.p.",
  "tan⁻¹(−2) = −63.4°, which is outside the interval. Add 180°: 116.6°. Add 180° again: 296.6°.",
  lambda: round(atan(-2)+180, 1) == 116.6 and round(atan(-2)+360, 1) == 296.6)

E('cast', [
  UNIT,
  "First quadrant: x > 0 and y > 0, so cos and sin are positive, and so is tan = y/x.",
  "Second: x < 0, y > 0: only sin is positive. Third: x < 0, y < 0: y/x > 0, so only tan is positive. Fourth: x > 0, y < 0: only cos is positive.",
  "Reading the positive function anticlockwise from the fourth quadrant spells C-A-S-T.",
], None,
  "Given sin θ = 3/5 and θ is obtuse, find cos θ and tan θ exactly, without a calculator.",
  "cos²θ = 1 − 9/25 = 16/25, so cos θ = ±4/5. Obtuse means second quadrant, where cos < 0: cos θ = −4/5. tan θ = (3/5)/(−4/5) = −3/4.",
  lambda: eq(C(180-asin(0.6)), -0.8) and eq(T(180-asin(0.6)), -0.75))

E('trig-period', [
  UNIT,
  "Adding 360° returns the point to the same place, so sin and cos repeat every 360°.",
  "Coordinates of a point on a circle of radius 1 lie between −1 and 1, so −1 ≤ sin x, cos x ≤ 1.",
  "tan repeats every 180° (previous card). It is undefined where cos x = 0, at x = 90° + 180°n; near those values |tan x| grows without limit, so tan takes every real value.",
], None,
  "How many solutions in 0° ≤ x ≤ 720° does tan x = 5 have? How many does sin x = 0.5 have?",
  "tan has period 180°, one solution per 180°: 720/180 = 4 solutions (78.7°, 258.7°, 438.7°, 618.7°). sin x = 0.5 has two solutions per 360°: 4 solutions (30°, 150°, 390°, 510°).",
  lambda: len([a for a in [atan(5)+180*m for m in range(-1, 5)] if 0 <= a <= 720]) == 4 and
          len([a for a in [30+360*m for m in range(3)]+[150+360*m for m in range(3)] if 0 <= a <= 720]) == 4)

E('trig-period-k', [
  "sin kx repeats when kx increases by 360°, that is when x increases by 360°/k. (Equivalently, x ↦ kx is a stretch of scale factor 1/k parallel to the x-axis.)",
  "tan kx repeats when kx increases by 180°, so its period is 180°/k.",
  "a sin x multiplies every height by a (stretch parallel to the y-axis). The heights −1 to 1 become −|a| to |a|; the amplitude (greatest distance from the centre line) is |a|.",
], None,
  "A tide model is h = 3 + 2 cos(30t)°, with h in metres and t in hours. Find the period and the greatest and least heights.",
  "Period 360°/30 = 12 hours. cos ranges from −1 to 1, so h ranges from 3 − 2 = 1 m to 3 + 2 = 5 m.",
  lambda: 360/30 == 12 and eq(3+2*C(30*0), 5) and eq(3+2*C(30*6), 1))

E('trig-graph-points', [
  UNIT,
  "At 0°, 90°, 180°, 270°, 360° the points are (1, 0), (0, 1), (−1, 0), (0, −1), (1, 0).",
  "So sin x (the y-coordinate) is 0, 1, 0, −1, 0, and cos x (the x-coordinate) is 1, 0, −1, 0, 1.",
  "Between these points the values change smoothly, giving the familiar wave shapes.",
], None,
  "Without a calculator, find the range of y = 4 − 3 sin x and the value of x in [0°, 360°] where its minimum occurs.",
  "sin x goes from −1 to 1, so 3 sin x goes from −3 to 3 and y from 1 to 7. The minimum y = 1 is when sin x = 1, at x = 90°.",
  lambda: eq(4-3*S(90), 1) and eq(4-3*S(270), 7))

E('trig-bounds', [
  UNIT,
  "A point on a circle of radius 1 has coordinates between −1 and 1, so −1 ≤ sin x ≤ 1 and −1 ≤ cos x ≤ 1 for every x.",
  "So an equation such as sin x = 1.5 asks for an impossible value: no solutions.",
  "In a model like A − B cos(kt) with B > 0, the greatest value comes from cos = −1 and the least from cos = 1.",
], None,
  "Find the greatest and least values of 15 − 14 cos(30t)°, and the first t > 0 at which the greatest value occurs.",
  "Greatest: cos = −1 gives 15 + 14 = 29, when 30t = 180, t = 6. Least: cos = 1 gives 15 − 14 = 1.",
  lambda: eq(15-14*C(30*6), 29) and eq(15-14*C(0), 1))

E('identity-tan', [
  UNIT,
  "So tan θ = y/x = sin θ/cos θ wherever cos θ ≠ 0. For acute angles this agrees with opp/adj (SOH CAH TOA card).",
  "It holds for every allowed θ, so it is an identity (≡).",
  "Use: if sin θ = k cos θ and cos θ ≠ 0, dividing by cos θ gives tan θ = k.",
], None,
  "Solve 3 sin x = 4 cos x for 0° ≤ x ≤ 360°. Explain why dividing by cos x does not lose a solution here.",
  "If cos x = 0 then 3 sin x = 0 too, but sin x and cos x cannot both be 0 (sin² + cos² = 1). So cos x ≠ 0 and we may divide: tan x = 4/3, x = 53.1° or 233.1°.",
  lambda: round(atan(4/3), 1) == 53.1 and round(atan(4/3)+180, 1) == 233.1 and eq(3*S(atan(4/3)+180), 4*C(atan(4/3)+180)))

E('identity-pyth', [
  UNIT,
  "The point (cos θ, sin θ) lies on x² + y² = 1, so cos²θ + sin²θ = 1 for every θ.",
  "For an acute angle the same follows from Pythagoras: (opp/hyp)² + (adj/hyp)² = (opp² + adj²)/hyp² = 1.",
  "Rearranging gives cos²θ = 1 − sin²θ and sin²θ = 1 − cos²θ, which turn a mixture of sin² and cos into one function.",
], None,
  "Solve 2 sin²x = 3 cos x for 0° ≤ x ≤ 360°.",
  "2(1 − cos²x) = 3 cos x gives 2cos²x + 3 cos x − 2 = 0, (2 cos x − 1)(cos x + 2) = 0. cos x = −2 is impossible (|cos x| ≤ 1). cos x = 1/2 gives x = 60° or 300°.",
  lambda: eq(2*S(60)**2, 3*C(60)) and eq(2*S(300)**2, 3*C(300)) and same(2*(1-y**2)-3*y, -(2*y-1)*(y+2)))

E('sine-rule', [
  "In triangle ABC (side a opposite A, and so on), drop the perpendicular h from C to the line AB.",
  "In the right-angled triangle containing A: h = b sin A. In the one containing B: h = a sin B.",
  "So a sin B = b sin A, which rearranges to a/sin A = b/sin B. Using another perpendicular brings in c/sin C.",
  "If B is obtuse the perpendicular falls outside, and the triangle contains 180° − B instead; sin(180° − B) = sin B, so the rule still holds.",
], None,
  "In triangle ABC, A = 40°, B = 65° and a = 8 cm. Find b to 3 s.f.",
  "b = a sin B/sin A = 8 sin 65°/sin 40° = 11.3 cm.",
  lambda: r3(8*S(65)/S(40)) == 11.3)

E('cosine-rule-side', [
  "Put A at the origin with AB along the x-axis: B = (c, 0) and C = (b cos A, b sin A) (unit circle, scaled by b).",
  "Distance formula: a² = BC² = (b cos A − c)² + (b sin A)².",
  "Expand: b²cos²A − 2bc cos A + c² + b²sin²A = b²(cos²A + sin²A) + c² − 2bc cos A.",
  "cos²A + sin²A = 1, so a² = b² + c² − 2bc cos A. At A = 90°, cos A = 0 and this is Pythagoras.",
], None,
  "In triangle ABC, b = 5, c = 7 and A = 60°. Find a exactly.",
  "a² = 25 + 49 − 2 × 5 × 7 × 1/2 = 74 − 35 = 39, so a = √39.",
  lambda: eq(25+49-70*C(60), 39))

E('cosine-rule-angle', [
  "Rearrange a² = b² + c² − 2bc cos A: 2bc cos A = b² + c² − a², so cos A = (b² + c² − a²)/(2bc).",
  "A triangle's angle is between 0° and 180°. In that range cos is positive for acute angles and negative for obtuse angles.",
  "cos⁻¹ gives exactly one angle in 0° to 180°, so (unlike the sine rule) there is no ambiguous case.",
], None,
  "A triangle has sides 5, 7 and 10. Is it acute, right-angled or obtuse? Find its largest angle to 1 d.p.",
  "The largest angle is opposite 10: cos θ = (25 + 49 − 100)/(2 × 5 × 7) = −26/70. Negative, so obtuse: θ = 111.8°.",
  lambda: round(acos(-26/70), 1) == 111.8)

E('sine-ambiguous', [
  "The sine rule gives sin B = k (some number between 0 and 1).",
  "In 0° to 180°, sin B = k has two solutions: B₁ = sin⁻¹k and B₂ = 180° − B₁ (sine symmetry card).",
  "Each gives a real triangle only if the angles add to less than 180°, i.e. A + B < 180°.",
  "If both pass, both triangles exist and both answers are valid.",
], None,
  "In triangle ABC, A = 30°, a = 6 and b = 10. Find the possible values of B (1 d.p.) and check both are valid.",
  "sin B = 10 sin 30°/6 = 5/6. B = 56.4° or 180° − 56.44° = 123.6°. 30° + 123.6° < 180°, so both are valid.",
  lambda: round(asin(5/6), 1) == 56.4 and round(180-asin(5/6), 1) == 123.6 and 30+180-asin(5/6) < 180)

E('triangle-area', [
  "Established result: area of a triangle = ½ × base × perpendicular height.",
  "Take side a (from C to B) as the base. The height from A to that line is b sin C (right-angled triangle with hypotenuse b and angle C).",
  "So area = ½ab sin C.",
  "If C is obtuse, the height uses 180° − C, and sin(180° − C) = sin C, so the formula is unchanged.",
], None,
  "A triangle has sides a = 6 and b = 10 and area 15. Find the possible values of the included angle C.",
  "½ × 6 × 10 × sin C = 15 gives sin C = 1/2, so C = 30° or C = 150°. Both give genuine triangles.",
  lambda: eq(0.5*6*10*S(30), 15) and eq(0.5*6*10*S(150), 15))

E('sector', [
  "A sector with angle θ° is the fraction θ/360 of the whole circle.",
  "By symmetry every equal-angle sector is identical, so area and arc length are shared out in proportion to the angle.",
  "Area = (θ/360) × πr² and arc length = (θ/360) × 2πr (the whole circle has area πr² and circumference 2πr).",
], "⚠ At A level angles are measured in radians (1 radian is the angle whose arc equals the radius). The formulas become area = ½r²θ and arc length = rθ. Radians are needed for calculus with trig functions.",
  "Find the exact perimeter of a sector with radius 6 cm and angle 120°.",
  "Arc = (120/360) × 2π × 6 = 4π. Perimeter = arc + two radii = 12 + 4π cm.",
  lambda: eq(120/360*2*math.pi*6, 4*math.pi))

E('segment', [
  "A segment is the region between a chord and the arc.",
  "It equals the sector minus the isosceles triangle formed by the two radii and the chord.",
  "Sector area = (θ/360)πr². Triangle area = ½ × r × r × sin θ (two sides r with included angle θ).",
  "So segment = (θ/360)πr² − ½r² sin θ.",
], None,
  "Find the exact area of the segment cut off by a chord that subtends 60° at the centre of a circle of radius 6 cm.",
  "Sector = (60/360)π × 36 = 6π. Triangle = ½ × 36 × sin 60° = 9√3. Segment = 6π − 9√3 ≈ 3.26 cm².",
  lambda: eq(60/360*math.pi*36-0.5*36*S(60), 6*math.pi-9*math.sqrt(3)) and r3(6*math.pi-9*math.sqrt(3)) == 3.26)

E('trig-eq-steps', [
  "Convention: sin⁻¹k gives one angle only, in −90° to 90° (the principal value). This restriction makes sin⁻¹ a function with one output.",
  "The sine symmetry gives the second solution 180° − α.",
  "sin repeats every 360°, so adding or subtracting 360° gives every other solution; keep those inside the interval.",
], "⚠ The principal ranges are conventions: sin⁻¹ and tan⁻¹ give −90° to 90°, cos⁻¹ gives 0° to 180°. The same ranges are used in radians at A level.",
  "Solve sin x = −0.3 for 0° ≤ x ≤ 360° (1 d.p.).",
  "sin⁻¹(−0.3) = −17.46°, outside the interval. Second solution 180° − (−17.46°) = 197.5°. Adding 360° to −17.46° gives 342.5°. So x = 197.5° or 342.5°.",
  lambda: round(180-asin(-0.3), 1) == 197.5 and round(360+asin(-0.3), 1) == 342.5)

E('trig-eq-multiple', [
  "If 0° ≤ x ≤ 360°, then 0° ≤ 2x ≤ 720°.",
  "So solve for u = 2x over 0° ≤ u ≤ 720°: twice as many solutions as over one turn.",
  "Each u gives x = u/2. Solving u only over 0° to 360° would lose half the answers.",
], None,
  "Solve cos 2x = 0.5 for 0° ≤ x ≤ 360°.",
  "2x in [0°, 720°]: 2x = 60°, 300°, 420°, 660°. So x = 30°, 150°, 210°, 330°.",
  lambda: all(eq(C(2*v), 0.5) for v in (30, 150, 210, 330)))

E('trig-no-divide', [
  "Dividing by cos θ assumes cos θ ≠ 0; any solution with cos θ = 0 is lost (flawed-argument card).",
  "Established result (null factor law): AB = 0 ⇔ A = 0 or B = 0.",
  "So move everything to one side and factorise; each factor gives its own set of solutions, and none are lost.",
], None,
  "Solve sin θ cos θ = ½ cos θ for 0° ≤ θ ≤ 360°.",
  "cos θ(sin θ − ½) = 0. cos θ = 0: θ = 90°, 270°. sin θ = ½: θ = 30°, 150°. Answer: 30°, 90°, 150°, 270°.",
  lambda: all(eq(S(v)*C(v), 0.5*C(v)) for v in (30, 90, 150, 270)))

# ---------------- EXPONENTIALS AND LOGARITHMS ----------------
E('log-def', [
  "For a > 0 and a ≠ 1, y = aˣ is always increasing (a > 1) or always decreasing (0 < a < 1), so each positive y comes from exactly one x.",
  "Definition: logₐ y is that x. So logₐ is the inverse of 'raise a to the power'.",
  "aˣ > 0 for every x, so logₐ y exists only for y > 0.",
  "a = 1 is excluded because 1ˣ = 1 for every x, so 'the power that gives y' would not be one number.",
  "History: John Napier published logarithms in 1614 and Henry Briggs produced base-10 tables (1617–1624). They turned multiplication into addition for astronomers and navigators.",
], None,
  "Without a calculator, find log₂ 32, log₃(1/9) and log₄ 8.",
  "2⁵ = 32, so log₂ 32 = 5. 3⁻² = 1/9, so log₃(1/9) = −2. 4^(3/2) = (√4)³ = 8, so log₄ 8 = 3/2.",
  lambda: eq(math.log(32, 2), 5) and eq(math.log(1/9, 3), -2) and eq(math.log(8, 4), 1.5))

E('log-special', [
  "Premise: logₐ y = x ⇔ aˣ = y (definition).",
  "a¹ = a, so logₐ a = 1. a⁰ = 1, so logₐ 1 = 0.",
  "The power that turns a into aˣ is x, so logₐ(aˣ) = x.",
  "logₐ x is the power that turns a into x, so raising a to it gives x: a^(logₐ x) = x (for x > 0).",
], None,
  "Without a calculator, simplify 10^(2 log₁₀ 3) and log₅ 125 − log₅ 1.",
  "10^(2 log 3) = 10^(log 9) = 9 (power law, then the inverse property). log₅ 125 − log₅ 1 = 3 − 0 = 3.",
  lambda: eq(10**(2*math.log10(3)), 9) and eq(math.log(125, 5)-math.log(1, 5), 3))

E('ln-def', [
  "Definition: e ≈ 2.71828 is the base for which the gradient of y = eˣ at (0, 1) is exactly 1; then the gradient of eˣ equals eˣ everywhere.",
  "Definition: ln x = logₑ x, the natural logarithm.",
  "e¹ = e and e⁰ = 1, so ln e = 1 and ln 1 = 0.",
  "ln and e^ are inverse functions, so e^(ln x) = x (x > 0) and ln(eˣ) = x.",
  "History: Leonhard Euler introduced the letter e in the 1720s–1730s and showed its central role in his 1748 Introductio.",
], None,
  "Solve e^(2x) = 7 exactly, and show without a calculator that ln(e³ × e⁴) = 7.",
  "Take ln: 2x = ln 7, so x = ½ ln 7. ln(e³ × e⁴) = ln(e⁷) = 7.",
  lambda: eq(math.exp(2*0.5*math.log(7)), 7) and eq(math.log(math.e**3*math.e**4), 7))

E('log-add', [
  "Let log a = p and log b = q, all in the same base c. By definition a = cᵖ and b = c^q.",
  "Multiply: ab = cᵖ × c^q = c^(p + q) (index law).",
  "So log(ab) = p + q = log a + log b. The log of a product is the sum of the logs, because powers add when numbers multiply.",
], None,
  "Without a calculator, show that log 8 + log 125 = 3 log 10 (any base), and hence that log₁₀ 8 + log₁₀ 125 = 3.",
  "log 8 + log 125 = log(8 × 125) = log 1000 = log 10³ = 3 log 10. In base 10, log₁₀ 10 = 1, so the sum is 3.",
  lambda: eq(math.log10(8)+math.log10(125), 3) and eq(math.log(8)+math.log(125), 3*math.log(10)))

E('log-sub', [
  "Let log a = p and log b = q (same base c), so a = cᵖ and b = c^q.",
  "Divide: a/b = cᵖ/c^q = c^(p − q).",
  "So log(a/b) = log a − log b.",
  "log a / log b is a different number: log 100 − log 10 = 1 in base 10, but log 100/log 10 = 2.",
], None,
  "Without a calculator, show that log₂ 40 − log₂ 5 = 3, and show that log₂ 40 / log₂ 5 is not 3.",
  "log₂ 40 − log₂ 5 = log₂(40/5) = log₂ 8 = 3. The ratio is ln 40/ln 5 ≈ 2.29, which is a different quantity.",
  lambda: eq(math.log2(40)-math.log2(5), 3) and r3(math.log2(40)/math.log2(5)) == 2.29)

E('log-power', [
  "Let log a = p (base c), so a = cᵖ.",
  "Raise to the power k: aᵏ = (cᵖ)ᵏ = c^(kp) (index law).",
  "So log(aᵏ) = kp = k log a.",
  "k = −1 gives log(1/a) = −log a; k = ½ gives log √a = ½ log a.",
  "This is the step that brings an unknown power down: log(aˣ) = x log a.",
], None,
  "Write 2 log 3 + ½ log 16 − log 6 as a single logarithm, and evaluate it in base 6.",
  "2 log 3 = log 9 and ½ log 16 = log 4. So log 9 + log 4 − log 6 = log(36/6) = log 6. In base 6 this is 1.",
  lambda: eq((2*math.log(3)+0.5*math.log(16)-math.log(6))/math.log(6), 1))

E('log-solve', [
  "Both sides of aˣ = b are positive, so take logs (any base): equal numbers have equal logs, and because log is one-to-one no solutions are lost or gained.",
  "Power law: x log a = log b.",
  "a ≠ 1, so log a ≠ 0, and we may divide: x = log b / log a.",
  "This is the same as logₐ b, which is the change-of-base rule.",
], None,
  "Solve 3^(2x − 1) = 20, showing the log step, and give x to 3 s.f.",
  "(2x − 1) ln 3 = ln 20, so 2x − 1 = ln 20/ln 3 = 2.7268…, x = 1.86.",
  lambda: r3((math.log(20)/math.log(3)+1)/2) == 1.86 and eq(3**(2*((math.log(20)/math.log(3)+1)/2)-1), 20, 1e-6))

E('log-invalid', [
  "logₐ y is defined only for y > 0, because aˣ is always positive (definition).",
  "Combining logs (log p + log q = log pq) produces an equation that only needs pq > 0, which is also true when p and q are both negative.",
  "So the combined equation can have roots that make an original log meaningless.",
  "Each root must therefore be checked in the original equation, and rejected if any log argument is ≤ 0.",
], "⚠ Beyond A level, logarithms of negative (and complex) numbers are defined using complex numbers, but they have infinitely many values. At AS and A level, log is defined only for positive real numbers.",
  "Solve log₂ x + log₂(x − 2) = 3.",
  "log₂(x(x − 2)) = 3, so x² − 2x = 8, x² − 2x − 8 = 0, (x − 4)(x + 2) = 0. x = −2 makes log₂ x undefined, so reject it. x = 4: log₂ 4 + log₂ 2 = 2 + 1 = 3 ✓.",
  lambda: set(sp.solve(x**2-2*x-8, x)) == {4, -2} and eq(math.log2(4)+math.log2(2), 3))

E('exp-graph', [
  "a⁰ = 1, so the curve passes through (0, 1).",
  "aˣ > 0 for every x: positive integer powers multiply positives, a⁻ⁿ = 1/aⁿ is positive, and fractional powers are defined as positive roots.",
  "If a > 1, increasing x by 1 multiplies y by a > 1, so the curve rises. As x → −∞, aˣ = 1/a^|x| → 0 without reaching it: asymptote y = 0.",
  "If 0 < a < 1, aˣ = (1/a)^(−x) is the reflection of an increasing curve in the y-axis, so it falls.",
], None,
  "Explain, without solving, why 2ˣ = −x has exactly one real solution, and that it lies between −1 and 0.",
  "Let f(x) = 2ˣ + x. Both 2ˣ and x increase, so f increases and can be 0 at most once. f(−1) = 0.5 − 1 = −0.5 < 0 and f(0) = 1 > 0, so the root is between −1 and 0 (x ≈ −0.641).",
  lambda: 2**-1-1 < 0 < 2**0+0 and r3(sp.nsolve(2**x+x, x, -0.5)) == -0.641)

E('ln-graph', [
  "y = ln x is the inverse of y = eˣ, and inverse functions swap x and y, so its graph is the reflection of y = eˣ in the line y = x.",
  "eˣ takes only positive values, so ln x is defined only for x > 0.",
  "(0, 1) on y = eˣ becomes (1, 0) on y = ln x; the asymptote y = 0 becomes x = 0.",
  "eˣ is increasing, so ln x is increasing. ln x < 0 for 0 < x < 1, because those x are e to a negative power.",
], None,
  "Explain why ln x = −x² has exactly one solution, and show that it lies between 0.5 and 1.",
  "For x > 0, ln x increases and −x² decreases, so they can meet at most once. At x = 0.5: ln 0.5 = −0.693 < −0.25. At x = 1: ln 1 = 0 > −1. The order swaps, so they meet in between (x ≈ 0.653).",
  lambda: math.log(0.5) < -0.25 and math.log(1) > -1 and r3(sp.nsolve(sp.log(x)+x**2, x, 0.7)) == 0.653)

E('exp-gradient', [
  "Definition of e: the gradient of eˣ at x = 0 is 1, i.e. (eᵘ − 1)/u → 1 as u → 0.",
  "Chord gradient of e^(kx) from x to x + h: [e^(k(x + h)) − e^(kx)]/h = e^(kx) × k × (e^(kh) − 1)/(kh).",
  "As h → 0, kh → 0, so (e^(kh) − 1)/(kh) → 1.",
  "So d/dx e^(kx) = k e^(kx): the rate of change is k times the current value. That is why eˣ models growth and decay, where change is proportional to the amount present.",
], None,
  "N = 500e^(0.04t). Find dN/dt at the moment when N = 800, without finding t.",
  "dN/dt = 0.04 × 500e^(0.04t) = 0.04N. When N = 800, dN/dt = 32 per unit time.",
  lambda: eq(sp.diff(500*sp.exp(sp.Rational(4, 100)*t), t).subs(t, sp.log(sp.Rational(8, 5))/sp.Rational(4, 100)).evalf(), 32, 1e-9))

E('exp-model-initial', [
  "At t = 0, e^(k × 0) = e⁰ = 1, so N = A + B: the initial value.",
  "k > 0: e^(kt) grows, so N grows (for B > 0). k < 0: e^(kt) shrinks.",
  "With k < 0, e^(kt) → 0 as t → ∞ but never reaches 0, so N → A: the long-run value, approached but never reached.",
], None,
  "θ = 20 + 60e^(−0.05t) models the temperature (°C) of a drink after t minutes. State the initial and long-run temperatures, and find when θ = 50 (3 s.f.).",
  "Initial: 20 + 60 = 80 °C. Long run: 20 °C (room temperature). 60e^(−0.05t) = 30 gives e^(−0.05t) = 0.5, t = ln 2/0.05 = 13.9 minutes.",
  lambda: r3(math.log(2)/0.05) == 13.9 and eq(20+60*math.exp(-0.05*math.log(2)/0.05), 50))

E('half-life', [
  "Definition: the half-life T is the time for N to halve: N₀e^(−kT) = ½N₀.",
  "Cancel N₀: e^(−kT) = ½. Take ln: −kT = ln ½ = −ln 2, so T = ln 2/k.",
  "It does not depend on N₀ or on the start time: N(t + T) = N(t) × e^(−kT) = ½N(t). Every interval of length T halves the amount.",
  "Similarly, the doubling time of e^(kt) is ln 2/k.",
], None,
  "A substance has a half-life of 8 hours. Find k (3 s.f.) and the fraction remaining after 24 hours.",
  "k = ln 2/8 = 0.0866 per hour. 24 hours is 3 half-lives, so (½)³ = 1/8 remains.",
  lambda: r3(math.log(2)/8) == 0.0866 and eq(math.exp(-math.log(2)/8*24), 1/8))

E('compound', [
  "An increase of r% adds r/100 of the current amount, so the amount is multiplied by (1 + r/100).",
  "Each period multiplies the result of the one before, so n periods multiply by (1 + r/100)ⁿ.",
  "A decrease of r% multiplies by (1 − r/100) each period.",
  "History: Jacob Bernoulli (1683) asked what happens when interest is compounded more and more often; (1 + 1/m)ᵐ tends to e, which is how e was first met.",
], None,
  "£2000 is invested at 3% per year compound interest. After how many complete years does it first exceed £3000?",
  "2000 × 1.03ⁿ > 3000 gives 1.03ⁿ > 1.5, n > ln 1.5/ln 1.03 = 13.7. So 14 years (after 13 years it is £2937.07; after 14, £3025.18).",
  lambda: r3(math.log(1.5)/math.log(1.03)) == 13.7 and 2000*1.03**13 < 3000 < 2000*1.03**14 and round(2000*1.03**14, 2) == 3025.18 and round(2000*1.03**13, 2) == 2937.07)

E('loglin-power', [
  "Start from y = axⁿ and take logs: log y = log a + log(xⁿ) = log a + n log x.",
  "Let Y = log y and X = log x: Y = nX + log a.",
  "That is a straight line in X and Y: gradient n, intercept log a.",
  "So data from a power law plot as a straight line on log y against log x.",
], None,
  "Data obey y = axⁿ. The line of log₁₀ y against log₁₀ x passes through (0, 0.477) and (2, 3.477). Find n and a.",
  "Gradient n = (3.477 − 0.477)/2 = 1.5. Intercept log₁₀ a = 0.477, so a = 10^0.477 = 3.00 (3 s.f.).",
  lambda: eq((3.477-0.477)/2, 1.5) and r3(10**0.477) == 3.00)

E('loglin-exp', [
  "Start from y = kbˣ and take logs: log y = log k + x log b.",
  "Let Y = log y: Y = (log b)x + log k.",
  "That is a straight line against x (not log x): gradient log b, intercept log k.",
], None,
  "y = kbˣ. The graph of ln y against x has gradient 0.693 and intercept 1.609. Find b and k to 2 s.f.",
  "b = e^0.693 = 2.0 and k = e^1.609 = 5.0.",
  lambda: round(math.exp(0.693), 1) == 2.0 and round(math.exp(1.609), 1) == 5.0)

E('loglin-read', [
  "The intercept c is the value of log y where the horizontal variable is 0, and that equals log a (or log k).",
  "Undo the log: if log₁₀ a = c then a = 10ᶜ; if ln a = c then a = eᶜ.",
  "In the exponential model the gradient is log b, so b = 10^gradient (or e^gradient).",
  "Check which axes are logged: log y against log x is a power model, log y against x is exponential.",
], None,
  "log₁₀ P against t is a straight line with gradient −0.15 and intercept 2.3. Write P in the form P = A × bᵗ.",
  "A = 10^2.3 = 200 (3 s.f.) and b = 10^(−0.15) = 0.708. So P = 200 × 0.708ᵗ.",
  lambda: r3(10**2.3) == 200 and r3(10**-0.15) == 0.708)

E('exp-limits', [
  "For k > 0, e^(kt) grows without limit, so the model eventually predicts impossibly large values; real growth is limited by food, space or saturation.",
  "For k < 0, e^(kt) > 0 for all t, so the model never reaches zero, but real counts are whole numbers and can reach 0.",
  "The model assumes a constant growth rate k; in reality conditions change.",
  "History: Malthus (1798) argued populations grow exponentially; Verhulst (1838) added a limiting 'carrying capacity', giving the logistic model.",
], "⚠ A more realistic model is the logistic model (Verhulst, 1838): growth is exponential at first and then levels off at a carrying capacity. It comes from a differential equation, met at A level and beyond.",
  "A model for the number of rabbits on an island is P = 20e^(0.5t), t in years. Find what it predicts after 30 years, and explain what this shows.",
  "P = 20e^15 ≈ 6.5 × 10⁷ rabbits. An island cannot feed 65 million rabbits, so the model fails long term: growth is limited by food and space.",
  lambda: r3(20*math.exp(15)) == 6.54e7)

# ---------------- DIFFERENTIATION ----------------
E('diff-power', [
  "Definition: f′(x) is the limit, as h → 0, of [f(x + h) − f(x)]/h.",
  "For f(x) = xⁿ, n a positive integer, the binomial expansion gives (x + h)ⁿ = xⁿ + nxⁿ⁻¹h + (terms in h², h³, …).",
  "So [(x + h)ⁿ − xⁿ]/h = nxⁿ⁻¹ + (terms containing h), which tends to nxⁿ⁻¹.",
  "A constant k multiplies every chord gradient by k, and the limit of a sum is the sum of the limits, so sums are differentiated term by term.",
  "For other rational n the same rule holds (established result; its proof needs A-level methods).",
], "⚠ The rule holds for every real n (with x > 0 when n is not a whole number), but the AS proof covers only positive whole numbers. Products and quotients need the product and quotient rules at A level.",
  "Differentiate y = (x² + 3)/√x by first writing it as powers of x.",
  "y = x^(3/2) + 3x^(−1/2). dy/dx = (3/2)x^(1/2) − (3/2)x^(−3/2).",
  lambda: same(sp.diff((x**2+3)/sp.sqrt(x), x).subs(x, 2.7), (sp.Rational(3, 2)*x**sp.Rational(1, 2)-sp.Rational(3, 2)*x**sp.Rational(-3, 2)).subs(x, 2.7)))

E('diff-common', [
  "Write each as a power of x: √x = x^(1/2), 1/x = x⁻¹, 1/x² = x⁻².",
  "Apply d/dx(xⁿ) = nxⁿ⁻¹: (1/2)x^(−1/2), −x⁻², −2x⁻³.",
  "Rewrite: 1/(2√x), −1/x², −2/x³.",
], None,
  "Find the gradient of y = 4√x − 8/x at x = 4.",
  "dy/dx = 4 × 1/(2√x) + 8/x² = 2/√x + 8/x². At x = 4: 2/2 + 8/16 = 1.5.",
  lambda: eq(sp.diff(4*sp.sqrt(x)-8/x, x).subs(x, 4), 1.5))

E('diff-meaning', [
  "Definition: dy/dx at a point is the limit of the gradients of chords to that point (next card).",
  "The tangent is the straight line through the point with that gradient.",
  "Gradient means change in y per unit change in x, so dy/dx is the rate of change of y with respect to x at that point, in units of y per unit of x.",
  "History: Newton (1660s, 'fluxions') and Leibniz (published 1684, the dy/dx notation) developed calculus independently.",
], None,
  "The volume of a balloon after t seconds is V = 2t³ cm³. Find the rate at which V is increasing when t = 3, with units.",
  "dV/dt = 6t². At t = 3: 54 cm³ s⁻¹.",
  lambda: sp.diff(2*t**3, t).subs(t, 3) == 54)

E('diff-chord', [
  "A chord joins (a, f(a)) to (a + h, f(a + h)). Gradient = rise/run = [f(a + h) − f(a)]/h.",
  "As h gets smaller, the second point slides towards the first and the chord turns towards the tangent.",
  "Definition: f′(a) is the limit of the chord gradient as h → 0, when that limit exists.",
], None,
  "For f(x) = x², find the chord gradient from x = 3 to x = 3 + h for h = 0.1 and h = 0.01, and show algebraically that it equals 6 + h.",
  "h = 0.1: (9.61 − 9)/0.1 = 6.1. h = 0.01: (9.0601 − 9)/0.01 = 6.01. In general (9 + 6h + h² − 9)/h = 6 + h, which tends to 6 = f′(3).",
  lambda: eq((3.1**2-9)/0.1, 6.1) and eq((3.01**2-9)/0.01, 6.01) and same(((3+h)**2-9)/h, 6+h))

E('fp-expand', [
  "Expansions (binomial or Pascal rows 2 and 3): (x + h)² = x² + 2xh + h²; (x + h)³ = x³ + 3x²h + 3xh² + h³.",
  "Subtract f(x): the x² or x³ cancels, so every remaining term contains h.",
  "Divide by h. This is allowed because h ≠ 0 while we look at the chord.",
  "Now let h → 0: terms still containing h vanish, leaving the derivative.",
], "⚠ 'Let h → 0' is made precise by the ε–δ definition of a limit (Cauchy and Weierstrass, 19th century). Bishop Berkeley (The Analyst, 1734) criticised early calculus for dividing by h and then treating h as 0; the limit idea answers him.",
  "Prove from first principles that the derivative of x³ is 3x².",
  "[(x + h)³ − x³]/h = (3x²h + 3xh² + h³)/h = 3x² + 3xh + h². As h → 0 this tends to 3x².",
  lambda: same(((x+h)**3-x**3)/h, 3*x**2+3*x*h+h**2) and sp.limit(((x+h)**3-x**3)/h, h, 0) == 3*x**2)

E('diff-second', [
  "dy/dx is itself a function of x (the gradient at each point).",
  "Definition: d²y/dx² is the derivative of dy/dx, so it is the rate of change of the gradient.",
  "If d²y/dx² > 0 the gradient is increasing, so the curve bends upward (concave up); if < 0 it bends downward.",
], None,
  "For y = x³ − 6x², find where d²y/dx² = 0, and describe how the gradient behaves on each side.",
  "dy/dx = 3x² − 12x, d²y/dx² = 6x − 12 = 0 at x = 2. For x < 2 the gradient is decreasing; for x > 2 it is increasing. (2, −16) is where the bending changes direction (a point of inflection).",
  lambda: sp.solve(sp.diff(x**3-6*x**2, x, 2), x) == [2] and (2**3-6*4) == -16)

E('tangent', [
  "The tangent at x = a passes through the point (a, f(a)).",
  "Its gradient is the gradient of the curve there, f′(a) (definition of the derivative).",
  "A line through a point with a known gradient: y − f(a) = f′(a)(x − a) (line-equation card).",
], None,
  "Find the tangent to y = x³ − 2x at x = 1, and the other point where it meets the curve.",
  "f(1) = −1, f′(x) = 3x² − 2, f′(1) = 1. Tangent: y = x − 2. Meeting: x³ − 2x = x − 2 gives x³ − 3x + 2 = 0 = (x − 1)²(x + 2). The repeated root x = 1 is the tangent point; the other point is (−2, −4).",
  lambda: same(x**3-3*x+2, (x-1)**2*(x+2)) and (-2)**3-2*(-2) == -4 and -2-2 == -4)

E('normal', [
  "Definition: the normal at a point is the line perpendicular to the tangent there.",
  "Perpendicular gradients multiply to −1, so the normal's gradient is −1/f′(a).",
  "If f′(a) = 0 the tangent is horizontal and the normal is the vertical line x = a.",
], None,
  "Find the normal to y = x² at (1, 1), and where it meets the curve again.",
  "Tangent gradient 2, normal gradient −1/2: y − 1 = −½(x − 1), y = −x/2 + 3/2. Meeting: x² + x/2 − 3/2 = 0, 2x² + x − 3 = 0, (x − 1)(2x + 3) = 0. Other point x = −3/2, y = 9/4.",
  lambda: set(sp.solve(2*x**2+x-3, x)) == {1, sp.Rational(-3, 2)} and eq(-(-1.5)/2+1.5, 2.25))

E('stationary-def', [
  "Definition: a stationary point is where the gradient is zero, so the tangent is horizontal and y is momentarily not changing.",
  "dy/dx gives the gradient, so solve dy/dx = 0 for x.",
  "dy/dx gives gradients, not heights, so the y-coordinate comes from the original equation.",
], None,
  "Find the stationary points of y = x³ − 3x + 1.",
  "dy/dx = 3x² − 3 = 0, x = ±1. y(1) = −1, y(−1) = 3. Stationary points (1, −1) and (−1, 3).",
  lambda: set(sp.solve(sp.diff(x**3-3*x+1, x), x)) == {1, -1} and (1-3+1) == -1 and (-1+3+1) == 3)

E('stationary-nature', [
  "At a stationary point x = a, f′(a) = 0.",
  "If f″(a) > 0, f′ is increasing through a, so it goes from negative to zero to positive: the curve falls then rises, a minimum.",
  "If f″(a) < 0, f′ goes from positive to negative: a maximum.",
  "f″(a) = 0 gives no conclusion: y = x⁴ (minimum), y = −x⁴ (maximum) and y = x³ (inflection) all have f″(0) = 0.",
], None,
  "For y = x⁴, show that the second-derivative test fails at x = 0, and classify the point another way.",
  "dy/dx = 4x³, d²y/dx² = 12x² = 0 at x = 0: no conclusion. Sign test: dy/dx < 0 for x < 0 and > 0 for x > 0, so (0, 0) is a minimum.",
  lambda: sp.diff(x**4, x, 2).subs(x, 0) == 0 and sp.diff(x**4, x).subs(x, -0.1) < 0 < sp.diff(x**4, x).subs(x, 0.1))

E('stationary-sign', [
  "Definition: a local maximum is a point higher than all nearby points.",
  "If dy/dx > 0 just before and < 0 just after, the curve rises to the point and then falls: a maximum. − then + gives a minimum.",
  "If the sign is the same on both sides, the curve keeps rising (or falling) through a flat point: a stationary point of inflection, not a turning point.",
], None,
  "Classify the stationary point of y = x³ − 3x² + 3x using the sign of dy/dx.",
  "dy/dx = 3x² − 6x + 3 = 3(x − 1)², which is 0 at x = 1 and positive on both sides. So (1, 1) is a stationary point of inflection.",
  lambda: same(sp.diff(x**3-3*x**2+3*x, x), 3*(x-1)**2) and (1-3+3) == 1)

E('increasing', [
  "f′(x) is the gradient of the tangent; f′ > 0 means the curve slopes upward there.",
  "Established result (Mean Value Theorem): if f′(x) > 0 at every point of an interval, then f is increasing on that interval.",
  "To prove 'increasing for all x', show f′(x) > 0 for every x, for example by completing the square.",
], "⚠ f′ > 0 is enough for increasing but not necessary: x³ is increasing everywhere though f′(0) = 0. Some books call f increasing when f′(x) ≥ 0 and strictly increasing when f′(x) > 0; the H230 specification (1.07o) only asks you to use the sign of dy/dx. The Mean Value Theorem is proved in university analysis.",
  "Show that f(x) = x³ + 3x² + 6x − 1 is increasing for all x.",
  "f′(x) = 3x² + 6x + 6 = 3(x + 1)² + 3. (x + 1)² ≥ 0, so f′(x) ≥ 3 > 0 for all x. So f is increasing for all x.",
  lambda: same(sp.diff(x**3+3*x**2+6*x-1, x), 3*(x+1)**2+3))

E('gradient-sketch', [
  "f′(x) is the gradient of y = f(x) at x, so the height of the f′ graph is the steepness of f.",
  "Where f has a stationary point, f′ = 0: an x-intercept of the f′ graph.",
  "Where f is increasing, f′ > 0 (above the axis); where f is decreasing, f′ < 0 (below).",
], None,
  "y = f(x) is a cubic with positive x³ coefficient, a maximum at x = −1 and a minimum at x = 3. Describe y = f′(x).",
  "f′ is a ∪-shaped quadratic crossing the x-axis at −1 and 3: positive for x < −1 (f rising), negative between (f falling), positive for x > 3. Its lowest point is at x = 1, halfway between, where f is falling most steeply. Example: f′(x) = 3(x + 1)(x − 3).",
  lambda: sp.solve(sp.diff(3*(x+1)*(x-3), x), x) == [1])

E('optimisation', [
  "A greatest or least value of a smooth function inside an interval occurs where the gradient is zero (a stationary point).",
  "Differentiation needs a function of one variable, so use the constraint to remove the other variables first.",
  "Set the derivative to zero and solve. Use d²/dx² (or the sign test) to show it is a maximum or minimum.",
  "Reject impossible values (negative lengths) and answer the question asked (often the maximum value, not x).",
], None,
  "A rectangle has perimeter 40 cm. Find the dimensions that give the largest area, and prove it is a maximum.",
  "Sides x and 20 − x, so A = x(20 − x) = 20x − x². dA/dx = 20 − 2x = 0 gives x = 10. d²A/dx² = −2 < 0, so a maximum. A 10 cm × 10 cm square, area 100 cm².",
  lambda: sp.solve(sp.diff(x*(20-x), x), x) == [10] and sp.diff(x*(20-x), x, 2) == -2)

E('mensuration', [
  "Definition: π = circumference/diameter, so circumference = 2πr.",
  "Circle area = πr²: Archimedes showed the circle has the same area as a triangle with base equal to the circumference and height r: ½ × 2πr × r.",
  "Trapezium: a diagonal splits it into triangles of areas ½ah and ½bh, total ½(a + b)h.",
  "Prism: volume = cross-section area × length (stacking equal slices); a cylinder is a prism, πr²h. Its curved surface unrolls into a rectangle 2πr by h.",
], None,
  "A closed cylinder has volume 250π cm³ and radius 5 cm. Find its total surface area exactly.",
  "πr²h = 250π gives 25h = 250, h = 10. Surface area = 2πr² + 2πrh = 50π + 100π = 150π cm².",
  lambda: eq(250/25, 10) and eq(2*math.pi*25+2*math.pi*5*10, 150*math.pi))

# ---------------- INTEGRATION ----------------
E('int-power', [
  "Integration reverses differentiation (fundamental theorem card).",
  "d/dx[xⁿ⁺¹/(n + 1)] = (n + 1)xⁿ/(n + 1) = xⁿ, so xⁿ⁺¹/(n + 1) is an antiderivative of xⁿ.",
  "d/dx(constant) = 0, so adding any constant gives another antiderivative: + c.",
  "n = −1 would mean dividing by n + 1 = 0, so the rule cannot apply there.",
], "⚠ ∫x⁻¹ dx = ln|x| + c (A level). So n = −1 is not a gap in mathematics; it just needs the logarithm function.",
  "Find ∫(6x² − 4/x³) dx and check by differentiating.",
  "6x³/3 − 4x⁻²/(−2) + c = 2x³ + 2x⁻² + c. Check: d/dx = 6x² − 4x⁻³ ✓.",
  lambda: same(sp.diff(2*x**3+2*x**-2, x), 6*x**2-4/x**3))

E('int-common', [
  "Rewrite as powers: √x = x^(1/2), 1/x² = x⁻², 1/√x = x^(−1/2).",
  "Add 1 to each power and divide by the new power: x^(3/2)/(3/2), x⁻¹/(−1), x^(1/2)/(1/2).",
  "Tidy: (2/3)x^(3/2) + c, −1/x + c, 2√x + c.",
], None,
  "Evaluate ∫₁⁴ 1/√x dx exactly.",
  "[2√x] from 1 to 4 = 2 × 2 − 2 × 1 = 2.",
  lambda: sp.integrate(1/sp.sqrt(x), (x, 1, 4)) == 2)

E('int-constant', [
  "Every antiderivative is F(x) + c for some constant c (they differ only by a constant, since their derivatives agree).",
  "So knowing dy/dx gives a whole family of curves, each a vertical shift of the others.",
  "One known point (x, y) picks out one curve: substitute it to find c.",
], None,
  "A curve has dy/dx = 3x² − 4 and passes through (2, 5). Find its equation.",
  "y = x³ − 4x + c. At (2, 5): 8 − 8 + c = 5, c = 5. So y = x³ − 4x + 5.",
  lambda: (2**3-4*2+5) == 5 and same(sp.diff(x**3-4*x+5, x), 3*x**2-4))

E('ftc', [
  "Let A(x) be the area under y = f(x) from a to x (f continuous and positive).",
  "Increasing x by h adds a thin strip: A(x + h) − A(x) lies between h × (smallest f on the strip) and h × (largest f on the strip).",
  "Divide by h and let h → 0: both bounds tend to f(x), so A′(x) = f(x). A is an antiderivative of f.",
  "So A(x) = F(x) + c. A(a) = 0 gives c = −F(a), hence the area from a to b is F(b) − F(a).",
  "History: Newton and Leibniz (late 1600s) made this link the centre of calculus; Isaac Barrow had a geometric version earlier.",
], "⚠ The theorem needs f to be continuous on [a, b]. The strip argument is made rigorous with Riemann sums (Riemann, 1854) in university analysis.",
  "Use the fundamental theorem to find the area under y = 2x from x = 0 to x = 3, and confirm it with the triangle formula.",
  "∫₀³ 2x dx = [x²]₀³ = 9. Triangle: base 3, height 6, area ½ × 3 × 6 = 9 ✓.",
  lambda: sp.integrate(2*x, (x, 0, 3)) == 9 == 0.5*3*6)

E('definite', [
  "By the fundamental theorem, ∫ₐᵇ f(x) dx = [F(x) + c] at b minus [F(x) + c] at a.",
  "(F(b) + c) − (F(a) + c) = F(b) − F(a): the constant cancels, so no + c is written.",
  "Order matters: upper limit minus lower limit.",
], None,
  "Find k > 0 such that ∫₀ᵏ (3x² + 2x) dx = 12.",
  "[x³ + x²]₀ᵏ = k³ + k² = 12. k = 2 works (8 + 4 = 12), and k³ + k² increases for k > 0, so k = 2 is the only positive solution.",
  lambda: [s for s in sp.solve(k**3+k**2-12, k) if s.is_real and s > 0] == [2])

E('area-above', [
  "Fundamental theorem: the area under a positive curve from a to b is F(b) − F(a) = ∫ₐᵇ y dx.",
  "Find the limits from the question, or from where the curve meets the x-axis.",
  "Check the curve really is above the axis between the limits (a sketch); otherwise see the next card.",
], None,
  "Find the area enclosed by y = 4 − x² and the x-axis.",
  "Roots x = ±2, and y > 0 between them. ∫₋₂² (4 − x²) dx = [4x − x³/3] = (8 − 8/3) − (−8 + 8/3) = 32/3.",
  lambda: sp.integrate(4-x**2, (x, -2, 2)) == sp.Rational(32, 3))

E('area-below', [
  "Where y < 0, each thin strip contributes y × (width), a negative amount, so the integral is negative: it measures signed area.",
  "Area is never negative, so take the size: area = |∫ y dx|.",
  "Across a root, positive and negative parts cancel, so split the integral at the roots and add the sizes.",
], None,
  "Find the total area between y = x(x − 2) and the x-axis from x = 0 to x = 3, and compare it with ∫₀³ y dx.",
  "∫₀² (x² − 2x) dx = −4/3 (below the axis). ∫₂³ (x² − 2x) dx = 4/3. Total area 4/3 + 4/3 = 8/3. But ∫₀³ y dx = 0, because the two parts cancel.",
  lambda: sp.integrate(x**2-2*x, (x, 0, 2)) == sp.Rational(-4, 3) and sp.integrate(x**2-2*x, (x, 2, 3)) == sp.Rational(4, 3) and sp.integrate(x**2-2*x, (x, 0, 3)) == 0)

E('area-between', [
  "At each x the vertical gap between the curves is (upper − lower), which is positive.",
  "Adding the same constant to both curves does not change the gap, so it does not matter whether they are above or below the x-axis.",
  "Area = ∫ (upper − lower) dx between the x-values where they meet. Alternatively, integral of the curve ± a triangle or trapezium.",
], None,
  "Find the area enclosed between y = x² and y = 2x.",
  "They meet where x² = 2x: x = 0 and x = 2. On 0 < x < 2, 2x > x². Area = ∫₀² (2x − x²) dx = 4 − 8/3 = 4/3.",
  lambda: sp.integrate(2*x-x**2, (x, 0, 2)) == sp.Rational(4, 3))

# ---------------- VECTORS ----------------
E('vec-mag', [
  "xi + yj means x units in the i-direction and y units in the j-direction, at right angles.",
  "The vector is the hypotenuse of a right-angled triangle with sides |x| and |y|.",
  "Pythagoras: magnitude = √(x² + y²). It is a length, so a scalar with no direction.",
], None,
  "Find the possible values of k if |ki − 2kj| = √45.",
  "√(k² + 4k²) = √(5k²) = √45, so 5k² = 45, k² = 9, k = 3 or k = −3.",
  lambda: set(sp.solve(5*k**2-45, k)) == {3, -3})

E('vec-dir', [
  "The vector xi + yj forms a right-angled triangle with sides x (along i) and y (along j).",
  "tan θ = opposite/adjacent = y/x gives the angle with the i-direction.",
  "tan⁻¹ only returns angles from −90° to 90°, so for vectors pointing left (x < 0) add 180°. A sketch shows the right quadrant.",
], None,
  "Find the direction of −3i + 4j as an angle measured anticlockwise from i (1 d.p.).",
  "tan⁻¹(4/−3) = −53.1°, but the vector points up and left (second quadrant). So θ = 180° − 53.13° = 126.9°.",
  lambda: round(math.degrees(math.atan2(4, -3)), 1) == 126.9)

E('vec-components', [
  "A vector of length r at angle θ to i is the hypotenuse of a right-angled triangle.",
  "Adjacent side (along i) = r cos θ; opposite side (along j) = r sin θ.",
  "With the unit-circle definition of sin and cos this works for any θ, with the signs coming out automatically.",
], None,
  "A force of 10 N acts at 210° anticlockwise from i. Write it in i, j form exactly.",
  "10 cos 210° = −5√3 and 10 sin 210° = −5. Force = (−5√3 i − 5j) N.",
  lambda: eq(10*C(210), -5*math.sqrt(3)) and eq(10*S(210), -5))

E('vec-AB', [
  "To go from A to B you can go A → O → B.",
  "A → O is −a (the reverse of a) and O → B is b.",
  "So AB = −a + b = b − a: end minus start.",
], None,
  "A(2, −1) and B(7, 11). Find AB and its length.",
  "AB = (7 − 2)i + (11 + 1)j = 5i + 12j. |AB| = √(25 + 144) = 13.",
  lambda: math.hypot(5, 12) == 13)

E('vec-mid', [
  "To reach the midpoint M of AB: go to A, then half of AB.",
  "OM = a + ½(b − a).",
  "= ½a + ½b = ½(a + b).",
], None,
  "M is the midpoint of AB, with a = 3i − 2j and m = i + 4j. Find b.",
  "m = ½(a + b), so b = 2m − a = (2 − 3)i + (8 + 2)j = −i + 10j.",
  lambda: (2*1-3, 2*4-(-2)) == (-1, 10))

E('vec-ratio', [
  "P divides AB in the ratio m : n, so AP is m parts of the m + n equal parts of AB.",
  "So AP = (m/(m + n))AB = (m/(m + n))(b − a).",
  "OP = OA + AP = a + (m/(m + n))(b − a).",
], None,
  "A(1, 2) and B(10, 8). Find the point P that divides AB in the ratio 2 : 1.",
  "AB = (9, 6). OP = (1, 2) + (2/3)(9, 6) = (1, 2) + (6, 4) = (7, 6).",
  lambda: (1+Fr(2, 3)*9, 2+Fr(2, 3)*6) == (7, 6))

E('vec-parallel', [
  "Multiplying a vector by a scalar λ multiplies its length by |λ| and keeps its direction (λ > 0) or reverses it (λ < 0).",
  "So λb lies along the same line as b: a = λb means a and b are parallel.",
  "Conversely, parallel vectors have components in the same ratio, so one is a multiple of the other.",
], None,
  "Find t such that (t + 1)i + 6j is parallel to 2i + 3j.",
  "6 = 2 × 3, so λ = 2 and t + 1 = 2 × 2 = 4, t = 3.",
  lambda: sp.solve((t+1)/2-sp.Rational(6, 3), t) == [3])

E('vec-unit', [
  "Definition: a unit vector has magnitude 1.",
  "Dividing a by the positive number |a| scales its length to |a|/|a| = 1 and keeps its direction.",
  "Multiplying the unit vector by k gives magnitude k in the same direction: k a/|a|.",
], None,
  "Find the vector of magnitude 15 in the direction of 4i − 3j.",
  "|4i − 3j| = 5. Unit vector (4i − 3j)/5. Times 15: 12i − 9j (check: √(144 + 81) = 15).",
  lambda: math.hypot(12, -9) == 15 and (15*4/5, 15*-3/5) == (12, -9))
