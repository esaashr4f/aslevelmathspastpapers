# ---------------- Trigonometry ----------------
E("N-TRIG-right-triangle",
  "Sine and cosine are defined using the unit circle, the circle of radius 1 centred at the origin. "
  "Turn a line from the positive x-axis anticlockwise through an angle θ; it meets the circle at a point P. "
  "cos θ is defined as the x-coordinate of P, and sin θ as its y-coordinate. "
  "For angles between 0° and 90°, these definitions give the same values as the right-angled triangle ratios from GCSE (SOH CAH TOA).",
  "A ramp is 4 m long and rises at 30° to the ground. How high does it rise? Use sin 30° = 0.5.",
  ["In the unit circle, the point at 30° is (cos 30°, sin 30°). So the right-angled triangle with hypotenuse 1 has height sin 30°.",
   "The ramp's triangle has the same angles, so it is that triangle scaled up by a factor of 4.",
   "Every length scales by 4, so the height is 4 × sin 30° = 4 × 0.5 = 2.",
   "This matches opposite = hypotenuse × sin θ."],
  "2 m.",
  "For an angle θ between 0° and 90° in a right-angled triangle: sin θ = opposite ÷ hypotenuse, cos θ = adjacent ÷ hypotenuse, tan θ = opposite ÷ adjacent. These agree with the unit-circle definitions.",
  ["Place the triangle with the angle θ at the origin and the hypotenuse along the line at angle θ from the positive x-axis.",
   "It has the same angles as the triangle with hypotenuse 1 inside the unit circle, whose other sides are cos θ (across) and sin θ (up). So the two triangles are similar.",
   "Similar triangles have equal ratios of sides. So opposite ÷ hypotenuse = sin θ ÷ 1 = sin θ, and the same holds for cos and tan."],
  ["θ (theta): a Greek letter used as the name of an angle.",
   "unit circle: the circle of radius 1 centred at the origin (0, 0).",
   "sin θ: the y-coordinate of the point on the unit circle at angle θ.",
   "cos θ: the x-coordinate of that point.",
   "tan θ: sin θ ÷ cos θ.",
   "hypotenuse: the longest side of a right-angled triangle, opposite the right angle.",
   "opposite, adjacent: the side across from the angle θ, and the shorter side next to it."],
  None,
  "assert sp.sin(sp.pi/6)==sp.Rational(1,2) and 4*sp.Rational(1,2)==2")

E("N-TRIG-tan",
  "tan θ is defined as sin θ divided by cos θ. "
  "On the unit circle that is the y-coordinate of P divided by its x-coordinate, which is the gradient of the line from the origin to P. "
  "When cos θ = 0 that line is vertical, and tan θ does not exist, because you cannot divide by zero.",
  "The point P on the unit circle at angle θ is (0.6, 0.8). Find tan θ.",
  ["By definition, cos θ = 0.6 and sin θ = 0.8.",
   "tan θ = 0.8 ÷ 0.6 = 4/3.",
   "The line from the origin to P goes up 0.8 for 0.6 across, so its gradient is also 4/3.",
   "At 90°, P = (0, 1), so tan 90° would be 1 ÷ 0, which does not exist."],
  "tan θ = 4/3.",
  "tan θ = sin θ ÷ cos θ for every θ where cos θ ≠ 0, so θ is not 90°, 270°, and so on. It equals the gradient of the line from the origin at angle θ.",
  ["tan θ is defined as sin θ ÷ cos θ whenever cos θ ≠ 0. For angles between 0° and 90° this equals opposite ÷ adjacent.",
   "sin θ and cos θ are the y and x of P, so tan θ = y ÷ x. That is the gradient of the line from the origin to P.",
   "Division by 0 has no answer, so tan θ is undefined wherever cos θ = 0."],
  ["≡: 'is identically equal to'. It marks an identity, an equation true for every allowed value of the letter, not only some values.",
   "undefined: has no value."],
  None,
  "assert sp.Rational(6,10)**2+sp.Rational(8,10)**2==1 and sp.Rational(8,10)/sp.Rational(6,10)==sp.Rational(4,3) and sp.cos(sp.pi/2)==0")

E("N-TRIG-symmetry",
  "Several angles share the same sine or cosine, because the unit circle is symmetric. "
  "Reflecting P in the y-axis keeps its height, so θ and 180° − θ have the same sine. "
  "Reflecting P in the x-axis keeps its x-coordinate, so θ and −θ have the same cosine. "
  "These facts are how you find the second solution of a trig equation.",
  "sin 30° = 0.5. Find another angle between 0° and 360° with sine 0.5, and another with the same cosine as 30°.",
  ["P at 30° has height 0.5.",
   "Reflect P in the y-axis: same height, at angle 180° − 30° = 150°. So sin 150° = 0.5.",
   "Reflect P in the x-axis: same x-coordinate, at angle −30° (30° clockwise).",
   "Turning −30° ends at the same place as turning 360° − 30° = 330°. So cos 330° = cos 30°."],
  "sin 150° = 0.5, and cos 330° = cos 30°.",
  "sin(180° − θ) = sin θ. cos(−θ) = cos θ, so cos(360° − θ) = cos θ. tan(180° + θ) = tan θ. From 0° to 90° all three are positive. From 90° to 180° only sin is positive, from 180° to 270° only tan, and from 270° to 360° only cos.",
  ["Reflecting P(cos θ, sin θ) in the y-axis gives (−cos θ, sin θ), the point at angle 180° − θ. So sin(180° − θ) = sin θ.",
   "Reflecting in the x-axis gives (cos θ, −sin θ), the point at angle −θ. So cos(−θ) = cos θ.",
   "Turning P through 180° gives (−cos θ, −sin θ). Both coordinates change sign, so tan = sin ÷ cos does not change.",
   "A horizontal line y = k with −1 < k < 1 meets the circle at exactly two points. So these are the only two solutions in one full turn."],
  ["quadrant: one of the four quarters of the plane made by the axes, numbered anticlockwise starting from the top right.",
   "−θ: the angle θ measured clockwise instead of anticlockwise."],
  None,
  "assert sp.sin(sp.pi/6)==sp.Rational(1,2)==sp.sin(sp.rad(150)) and sp.cos(sp.rad(330))==sp.cos(sp.pi/6) and 180-30==150 and 360-30==330")

E("N-TRIG-pythagorean",
  "For every angle θ, sin²θ + cos²θ = 1. "
  "This is Pythagoras' theorem on the unit circle: P = (cos θ, sin θ) is 1 unit from the origin. "
  "It is an identity, true for every θ. So you can always replace sin²θ by 1 − cos²θ, and the other way round.",
  "sin θ = 0.6 and θ is between 0° and 90°. Find cos θ.",
  ["cos²θ = 1 − sin²θ = 1 − 0.36 = 0.64.",
   "So cos θ = 0.8 or cos θ = −0.8.",
   "For an angle between 0° and 90°, P is in the top-right quarter, where x is positive.",
   "So cos θ = 0.8."],
  "cos θ = 0.8.",
  "sin²θ + cos²θ ≡ 1 for every angle θ. Here sin²θ means (sin θ)².",
  ["P = (cos θ, sin θ) lies on the unit circle, by the definition of sin and cos.",
   "Every point on the unit circle satisfies x² + y² = 1, because its distance from the origin is 1.",
   "Put x = cos θ and y = sin θ into x² + y² = 1."],
  ["sin²θ: (sin θ)², the sine of θ, squared. It does not mean sin(θ²)."],
  None,
  "assert 1-sp.Rational(6,10)**2==sp.Rational(64,100) and sp.sqrt(sp.Rational(64,100))==sp.Rational(8,10) and sp.Rational(6,10)**2==sp.Rational(36,100)")

E("N-TRIG-period",
  "A function is periodic if its values repeat after a fixed step, called the period. "
  "Turning a further 360° brings P back to the same point, so sin and cos repeat every 360°. tan repeats every 180°. "
  "This is why a trig equation has infinitely many solutions, and why questions give an interval to search in.",
  "Find every x with −360° ≤ x < 360° and sin x = sin 30°, using symmetry and the period.",
  ["Symmetry gives two angles in one turn: 30° and 180° − 30° = 150°.",
   "Subtract 360° from each: −330° and −210°. Both are in the interval.",
   "Adding 360° would give 390° and 510°, which are outside the interval."],
  "x = −330°, −210°, 30°, 150°.",
  "sin(θ + 360°) = sin θ and cos(θ + 360°) = cos θ, so their period is 360°. tan(θ + 180°) = tan θ, so its period is 180°. Adding or subtracting whole periods to one solution gives all the others.",
  ["Turning a further 360° brings P back to exactly the same point.",
   "So the coordinates of P, which are cos θ and sin θ, repeat every 360°.",
   "A half-turn changes the sign of both coordinates, which leaves tan unchanged. So tan repeats every 180°."],
  ["period: the length of the smallest step after which a function's values repeat.",
   "interval: a range of values, such as 0° ≤ x < 360°, meaning from 0° up to but not including 360°."],
  None,
  "assert all(sp.sin(sp.rad(a))==sp.Rational(1,2) for a in (30,150,-330,-210)) and 30-360==-330 and 150-360==-210 and 180-30==150")

E("N-TRIG-solve-basic",
  "To solve sin x = k means to find every angle x in the given interval whose sine is k. "
  "The calculator's sin⁻¹ key gives only one of these, called the principal value. "
  "You find the rest with the symmetry of the circle and the period.",
  "Solve cos x = 0.5 for 0° ≤ x < 360°.",
  ["cos⁻¹(0.5) = 60°. This is the principal value.",
   "The same x-coordinate comes from reflecting in the x-axis, so the other angle is 360° − 60° = 300°.",
   "Adding or subtracting 360° to 60° or 300° goes outside the interval.",
   "Check: cos 300° = 0.5."],
  "x = 60° or x = 300°.",
  "Find the principal value α from the calculator. Then sin x = k gives x = α or 180° − α. cos x = k gives x = α or 360° − α. tan x = k gives x = α + 180° × any whole number. Add or subtract 360° (180° for tan) until every solution in the interval is found.",
  ["The calculator gives one angle, from a fixed range: −90° to 90° for sin⁻¹ and tan⁻¹, and 0° to 180° for cos⁻¹.",
   "The symmetry of the circle gives the second solution in each full turn.",
   "Adding or subtracting the period gives all the other solutions."],
  ["sin⁻¹ k: the angle between −90° and 90° whose sine is k (also called arcsin). It does not mean 1 ÷ sin k.",
   "cos⁻¹ k: the angle between 0° and 180° whose cosine is k.",
   "tan⁻¹ k: the angle between −90° and 90° whose tangent is k.",
   "principal value: the one angle the calculator gives."],
  "Give every solution in the interval, and none outside it. Answers that are not exact go to 3 significant figures; for angles in degrees, 1 decimal place is also accepted.",
  "assert sp.acos(sp.Rational(1,2))==sp.pi/3 and sp.cos(sp.rad(300))==sp.Rational(1,2) and 360-60==300")

E("N-TRIG-range",
  "sin θ and cos θ are coordinates of a point on a circle of radius 1. So they can never be bigger than 1 or smaller than −1. "
  "That means an equation such as cos x = −3 has no solutions. "
  "tan θ is a gradient, and it can be any number.",
  "Solve (cos x − 2)(2cos x − 1) = 0 for 0° ≤ x < 360°.",
  ["A product is zero only when one of its factors is zero. So cos x = 2 or cos x = 0.5.",
   "cos x = 2 is impossible, because cos x is never more than 1.",
   "cos x = 0.5 gives x = 60° and x = 360° − 60° = 300°."],
  "x = 60° or x = 300°.",
  "For every θ, −1 ≤ sin θ ≤ 1 and −1 ≤ cos θ ≤ 1. So equations such as sin x = 1.5 have no solutions. tan θ can take any value.",
  ["sin θ and cos θ are the coordinates of a point on the circle of radius 1.",
   "x² + y² = 1 and y² is never negative, so x² is at most 1. That means −1 ≤ x ≤ 1, and the same argument works for y.",
   "tan θ is the gradient of the line from the origin to P. As θ turns, this line takes every possible gradient."],
  ["≤: 'less than or equal to'. −1 ≤ sin θ ≤ 1 means sin θ is between −1 and 1, including both."],
  None,
  "assert sp.cos(sp.pi/3)==sp.Rational(1,2)==sp.cos(sp.rad(300)) and 360-60==300")

E("N-TRIG-cosine-rule",
  "The cosine rule links the three sides of any triangle, not only right-angled ones, with one of its angles. "
  "It is Pythagoras' theorem with a correction term for when the angle is not 90°. "
  "You use it when you know two sides and the angle between them, or all three sides.",
  "A triangle has sides b = 3 and c = 5, and the angle A between them is 60°. Find side a. Use cos 60° = 0.5.",
  ["Cosine rule: a² = b² + c² − 2bc cos A.",
   "a² = 3² + 5² − 2 × 3 × 5 × 0.5.",
   "a² = 9 + 25 − 15 = 19.",
   "a = √19 ≈ 4.36."],
  "a = √19 ≈ 4.36.",
  "a² = b² + c² − 2bc cos A. Rearranged to find an angle: cos A = (b² + c² − a²) ÷ (2bc). When A = 90°, cos A = 0 and the rule becomes Pythagoras' theorem.",
  ["Put A at the origin and C at (b, 0). B is at distance c along the line at angle A, so B = (c cos A, c sin A).",
   "Side a is the distance from B to C. By the distance formula, a² = (c cos A − b)² + (c sin A)².",
   "Expanding gives c²cos²A − 2bc cos A + b² + c²sin²A, which is b² + c²(sin²A + cos²A) − 2bc cos A.",
   "sin²A + cos²A = 1, so a² = b² + c² − 2bc cos A. This holds for any angle A, whether it is less or more than 90°."],
  ["a, b, c and A, B, C: the usual labels in a triangle. Side a is opposite angle A, b is opposite B, and c is opposite C.",
   "obtuse angle: an angle between 90° and 180°."],
  "To find an angle, use cos A = (b² + c² − a²) ÷ (2bc), then cos⁻¹. A negative cosine means the angle is obtuse.",
  "assert 3**2+5**2-2*3*5*sp.Rational(1,2)==19 and 9+25-15==19 and round(float(sp.sqrt(19)),2)==4.36 and sp.cos(sp.pi/3)==sp.Rational(1,2)")

E("N-TRIG-area",
  "The area of a triangle is ½ × base × perpendicular height. "
  "If you know two sides and the angle between them, the height is one side times the sine of that angle. "
  "That gives area = ½ab sin C, with no need to find the height separately.",
  "Find the area of a triangle with sides 4 cm and 10 cm and the angle between them 30°. Use sin 30° = 0.5.",
  ["Area = ½ × 4 × 10 × sin 30°.",
   "= ½ × 4 × 10 × 0.5.",
   "= 10."],
  "10 cm².",
  "The area of a triangle with sides a and b and the angle C between them is ½ab sin C.",
  ["The area of a triangle is ½ × base × perpendicular height.",
   "Take side a as the base. The height from the opposite corner is b sin C, by the right-angled triangle meaning of sine.",
   "If C is obtuse, the height is b sin(180° − C), which equals b sin C. So the same formula works."],
  ["included angle: the angle between the two given sides."],
  None,
  "assert sp.Rational(1,2)*4*10*sp.sin(sp.pi/6)==10")

E("N-TRIG-multiple-angle",
  "Equations such as sin 2x = 0.5 involve the sine of a multiple of x. "
  "As x runs from 0° to 360°, 2x runs from 0° to 720°, which is two full turns, so there are twice as many solutions. "
  "The safe method is to call u = 2x, change the interval to match, solve for u, then convert back to x.",
  "Solve sin 2x = 0.5 for 0° ≤ x < 360°.",
  ["Let u = 2x. Since 0° ≤ x < 360°, the interval for u is 0° ≤ u < 720°.",
   "sin u = 0.5: the principal value is 30°, and symmetry gives 180° − 30° = 150°.",
   "Add 360° to each, staying below 720°: 390° and 510°.",
   "Halve each value of u to get x: 15°, 75°, 195°, 255°."],
  "x = 15°, 75°, 195°, 255°.",
  "To solve sin 2x = k for 0° ≤ x < 360°, let u = 2x, so 0° ≤ u < 720°. Find every u, then halve. For sin(x + 30°) = k, let u = x + 30°, so 30° ≤ u < 390°. Find every u, then subtract 30°.",
  ["Writing u = 2x turns the equation into a basic one in u.",
   "If 0 ≤ x < 360, multiplying by 2 gives 0 ≤ 2x < 720. Multiplying by a positive number keeps the order.",
   "Solve the basic equation over this wider interval, then convert each u back to x."],
  None, None,
  "assert all(abs(float(sp.sin(sp.rad(2*a)))-0.5)<1e-12 for a in (15,75,195,255)) and [u/2 for u in (30,150,390,510)]==[15,75,195,255] and 30+360==390 and 150+360==510")

E("N-TRIG-sine-rule",
  "The sine rule says that in any triangle, each side divided by the sine of the opposite angle gives the same number. "
  "You use it when you know two angles and a side, or two sides and an angle that is not between them.",
  "In triangle ABC, a = 4, b = 6 and angle A = 30°. Find sin B, and B if B is acute. Use sin 30° = 0.5.",
  ["Sine rule: b/sin B = a/sin A.",
   "a/sin A = 4 ÷ 0.5 = 8, so 6/sin B = 8.",
   "So sin B = 6 ÷ 8 = 0.75.",
   "B = sin⁻¹(0.75) ≈ 48.6°."],
  "sin B = 0.75; B ≈ 48.6°. (B ≈ 131.4° is also possible here: see the ambiguous case.)",
  "In any triangle with sides a, b, c opposite angles A, B, C: a/sin A = b/sin B = c/sin C.",
  ["Drop a perpendicular of height h from C to the line AB. The two right-angled triangles give h = b sin A and h = a sin B.",
   "If B is obtuse, h = a sin(180° − B), which equals a sin B. So the same equation holds.",
   "So b sin A = a sin B. Divide both sides by sin A × sin B to get a/sin A = b/sin B. A perpendicular from A gives the third ratio the same way."],
  ["acute angle: an angle between 0° and 90°."],
  None,
  "B=float(sp.deg(sp.asin(sp.Rational(3,4)))); assert 4/sp.Rational(1,2)==8 and sp.Rational(6,8)==sp.Rational(3,4) and round(B,1)==48.6 and round(180-B,1)==131.4")

E("N-TRIG-axes",
  "At 0°, 90°, 180° and 270°, the point P on the unit circle sits on an axis, so its coordinates are 0, 1 or −1. "
  "You can read sin and cos straight off these points instead of memorising a table.",
  "Find sin 90°, cos 90°, sin 180° and cos 180°.",
  ["At 90°, P is straight up at (0, 1). So cos 90° = 0 and sin 90° = 1.",
   "At 180°, P is on the left at (−1, 0). So cos 180° = −1 and sin 180° = 0.",
   "tan 180° = 0 ÷ (−1) = 0, but tan 90° = 1 ÷ 0 is undefined."],
  "sin 90° = 1, cos 90° = 0, sin 180° = 0, cos 180° = −1.",
  "sin 0° = 0, sin 90° = 1, sin 180° = 0, sin 270° = −1. cos 0° = 1, cos 90° = 0, cos 180° = −1, cos 270° = 0. tan 0° = tan 180° = 0, and tan 90° and tan 270° are undefined.",
  ["Read the coordinates of P at each quarter turn: (1, 0), (0, 1), (−1, 0) and (0, −1).",
   "tan = sin ÷ cos, which is undefined where cos = 0, at 90° and 270°."],
  None, None,
  "assert (sp.cos(sp.pi/2),sp.sin(sp.pi/2))==(0,1) and (sp.cos(sp.pi),sp.sin(sp.pi))==(-1,0) and sp.tan(sp.pi)==0")

E("N-TRIG-identity-quadratic",
  "Some trig equations mix sin and cos, such as 2sin²x + cos x − 1 = 0. "
  "Using sin²x = 1 − cos²x, you rewrite everything in terms of cos x alone. "
  "The result is a quadratic equation in cos x, which you solve and then turn back into angles.",
  "Solve 2sin²x + cos x − 1 = 0 for 0° ≤ x < 360°.",
  ["Replace sin²x with 1 − cos²x: 2(1 − cos²x) + cos x − 1 = 0.",
   "Expand and tidy: 2 − 2cos²x + cos x − 1 = 0, so 2cos²x − cos x − 1 = 0.",
   "Factorise, treating cos x as one unknown: (2cos x + 1)(cos x − 1) = 0.",
   "cos x = −1/2 or cos x = 1. Both lie between −1 and 1, so both are possible.",
   "cos x = 1 gives x = 0°. cos x = −1/2 gives x = 120° and 360° − 120° = 240°."],
  "x = 0°, 120°, 240°.",
  "If an equation contains sin²x and cos x (or cos²x and sin x), replace the square using sin²x = 1 − cos²x (or cos²x = 1 − sin²x). This gives a quadratic in one trig function. Solve it, reject values outside −1 to 1, then solve each basic equation.",
  ["cos²x = 1 − sin²x is true for every x, so substituting it does not change the solutions.",
   "The equation is now a quadratic in one unknown, s = sin x.",
   "Reject any value of s outside −1 to 1, because sin x can never take it.",
   "Solve each remaining equation of the form sin x = k."],
  None, None,
  "c=sp.symbols('c'); assert sp.expand(2*(1-c**2)+c-1)==-2*c**2+c+1 and set(sp.solve(2*c**2-c-1,c))=={sp.Rational(-1,2),1} and all(abs(float(2*sp.sin(sp.rad(a))**2+sp.cos(sp.rad(a))-1))<1e-12 for a in (0,120,240)) and 360-120==240")

E("N-TRIG-exact-30-60",
  "sin, cos and tan of 30° and 60° have exact values involving √3. You can derive them by cutting an equilateral triangle in half. "
  "Exact means written with fractions and square roots, not a rounded decimal. "
  "When a question says 'give the exact value', a calculator decimal will not do.",
  "Find sin 60°, cos 60° and tan 30° from an equilateral triangle with sides of length 2.",
  ["Cut it from one corner to the middle of the opposite side. This makes a right-angled triangle with angles 30°, 60° and 90°.",
   "Its hypotenuse is 2 and its shortest side is half of 2, which is 1.",
   "The third side, by Pythagoras: √(2² − 1²) = √3.",
   "sin 60° = opposite ÷ hypotenuse = √3/2, and cos 60° = 1/2.",
   "tan 30° = opposite ÷ adjacent = 1/√3."],
  "sin 60° = √3/2, cos 60° = 1/2, tan 30° = 1/√3.",
  "sin 30° = 1/2, cos 30° = √3/2, tan 30° = 1/√3. sin 60° = √3/2, cos 60° = 1/2, tan 60° = √3.",
  ["An equilateral triangle has three 60° angles. The line from a corner to the midpoint of the opposite side cuts that angle in half (30°) and meets the side at 90°.",
   "Pythagoras gives the third side: √(4 − 1) = √3.",
   "Read off the ratios of opposite, adjacent and hypotenuse."],
  ["exact value: a value written with fractions and roots, such as √3/2, not a rounded decimal.",
   "equilateral triangle: a triangle with all three sides equal, so all three angles are 60°."],
  None,
  "assert sp.sqrt(2**2-1**2)==sp.sqrt(3) and sp.sin(sp.pi/3)==sp.sqrt(3)/2 and sp.cos(sp.pi/3)==sp.Rational(1,2) and sp.tan(sp.pi/6)==1/sp.sqrt(3)")

E("N-TRIG-tan-form",
  "An equation such as 3 sin x = 4 cos x has sin and cos but no squares. "
  "Dividing both sides by cos x turns it into tan x = a number, because sin x ÷ cos x = tan x. "
  "That division is safe here, because no solution has cos x = 0.",
  "Solve sin x = cos x for 0° ≤ x < 360°.",
  ["Divide both sides by cos x: tan x = 1.",
   "tan⁻¹(1) = 45°.",
   "tan repeats every 180°: 45° + 180° = 225°.",
   "Check that cos x = 0 gives no solution: then sin x = 1 or −1, and the equation would say ±1 = 0, which is false."],
  "x = 45° or x = 225°.",
  "If a sin x = b cos x with a ≠ 0, divide by a cos x to get tan x = b/a. Dividing by cos x is safe, because cos x = 0 would force sin x = 0 too, which never happens.",
  ["sin x ÷ cos x = tan x.",
   "If cos x = 0, then sin x = 1 or −1. In 3 sin x = 4 cos x that would read ±3 = 0, which is false. So no solution is lost by dividing by cos x.",
   "Solve tan x = b/a as a basic equation."],
  None, None,
  "assert sp.atan(1)==sp.pi/4 and sp.tan(sp.rad(225))==1 and 45+180==225")

E("N-TRIG-triangle-strategy",
  "Three tools find missing sides, angles and areas in any triangle: the sine rule, the cosine rule and ½ab sin C. "
  "Each one needs a particular set of known facts. "
  "Choosing the right one means matching it to what you know.",
  "A triangle has sides 3 and 8 with an angle of 60° between them. Find the third side and the area. Use cos 60° = 1/2 and sin 60° = √3/2.",
  ["You know two sides and the angle between them, so use the cosine rule for the third side.",
   "Third side² = 3² + 8² − 2 × 3 × 8 × cos 60° = 9 + 64 − 24 = 49.",
   "Third side = √49 = 7.",
   "Area = ½ × 3 × 8 × sin 60° = 12 × √3/2 = 6√3 ≈ 10.4."],
  "Third side 7; area 6√3 ≈ 10.4.",
  "Two angles and a side, or two sides and an angle not between them: sine rule. Two sides and the angle between them, or three sides: cosine rule. Area from two sides and the angle between them: ½ab sin C. Keep unrounded values for later steps.",
  ["Each rule needs specific known values. The sine rule needs a side together with the angle opposite it.",
   "The cosine rule works with two sides and the included angle, or with all three sides.",
   "The area formula needs two sides and the included angle.",
   "Rounding early changes later answers. So keep full calculator values and round only at the end, to 3 significant figures unless told otherwise."],
  ["SAS: two sides and the included angle are known.",
   "SSS: all three sides are known."],
  None,
  "assert 3**2+8**2-2*3*8*sp.cos(sp.pi/3)==49 and 9+64-24==49 and sp.sqrt(49)==7 and sp.Rational(1,2)*3*8*sp.sin(sp.pi/3)==6*sp.sqrt(3) and round(float(6*sp.sqrt(3)),1)==10.4")

E("N-TRIG-identity-proof",
  "An identity is an equation that is true for every allowed value of the letter, such as sin²x + cos²x ≡ 1. "
  "To prove one, start with one side and change it, one justified step at a time, until it becomes the other side. "
  "You may not start by assuming the two sides are equal.",
  "Prove that sin x tan x + cos x ≡ 1/cos x.",
  ["Start with the left-hand side (LHS): sin x tan x + cos x.",
   "Replace tan x with sin x/cos x: sin²x/cos x + cos x.",
   "Write cos x as cos²x/cos x so both parts have the same bottom: (sin²x + cos²x)/cos x.",
   "sin²x + cos²x = 1, so this is 1/cos x, which is the right-hand side (RHS)."],
  "LHS ≡ RHS, for every x with cos x ≠ 0.",
  "To prove A ≡ B, start from one side, usually the more complicated one. Change it step by step, using known identities and algebra, until it becomes the other side. Do not work on both sides at once.",
  ["A proof is a chain of equal expressions from the left-hand side to the right-hand side, with each step justified.",
   "Replace 1 − cos²x with sin²x, using sin²x + cos²x = 1.",
   "Cancel only factors that multiply the whole top and the whole bottom of a fraction.",
   "Replace sin x ÷ cos x with tan x."],
  ["LHS, RHS: the left-hand side and the right-hand side of the identity.",
   "proof: a chain of statements, each following from earlier ones or known results, ending at what you wanted to show."],
  "Write each line as LHS = … and finish with = RHS. Working on both sides at once and reaching something true, such as 0 = 0, is not a valid proof unless every step can be reversed.",
  "x=sp.symbols('x'); assert sp.simplify(sp.sin(x)*sp.tan(x)+sp.cos(x)-1/sp.cos(x))==0")

E("N-TRIG-models",
  "A trigonometric model uses a sine or cosine to describe something that rises and falls in a repeating cycle, such as the depth of a tide. "
  "In h = p + q sin(kt)°, the sine swings between −1 and 1, so h swings between p − q and p + q. "
  "The period, the time one full cycle takes, is 360 ÷ k.",
  "The temperature T (°C) in a room t hours after noon is modelled by T = 20 + 4 sin(15t)°. Find the greatest and least temperatures, when the greatest first happens, and the period.",
  ["sin(15t)° is at most 1, so the greatest T is 20 + 4 × 1 = 24.",
   "sin u = 1 first when u = 90°, so 15t = 90 and t = 6.",
   "sin repeats when its angle grows by 360°. 15t grows by 360 when t grows by 360 ÷ 15 = 24.",
   "sin(15t)° is at least −1, so the least T is 20 − 4 = 16."],
  "Greatest 24 °C, first at t = 6 (6 pm). Least 16 °C. Period 24 hours.",
  "A model h = p + q sin(kt)° swings between p − q and p + q, with period 360/k. The maximum is where sin(kt)° = 1 and the minimum where sin(kt)° = −1. 'When does h equal a value?' means solving a trig equation.",
  ["−1 ≤ sin ≤ 1, so the model stays between p − q and p + q.",
   "sin u = 1 first at u = 90°.",
   "sin(kt) repeats when kt increases by 360°, which is when t increases by 360/k.",
   "To find when h takes a given value, solve a trig equation in kt over the widened interval.",
   "A model is a simplification, so check whether a perfectly repeating cycle is realistic."],
  None, None,
  "assert 20+4*sp.sin(sp.rad(15*6))==24 and sp.Rational(360,15)==24 and 20-4==16 and 15*6==90")

E("N-TRIG-exact-45",
  "sin 45°, cos 45° and tan 45° have exact values. You find them from a right-angled triangle whose two shorter sides are equal. "
  "Because those two sides are equal, sin 45° and cos 45° are equal too.",
  "Find sin 45°, cos 45° and tan 45° from a right-angled triangle whose two shorter sides are both 1.",
  ["The two shorter sides are equal, so the two other angles are equal. They add to 90°, so each is 45°.",
   "Hypotenuse by Pythagoras: √(1² + 1²) = √2.",
   "sin 45° = opposite ÷ hypotenuse = 1/√2, and cos 45° = adjacent ÷ hypotenuse = 1/√2.",
   "Multiply top and bottom by √2: 1/√2 = √2/2 ≈ 0.707.",
   "tan 45° = 1 ÷ 1 = 1."],
  "sin 45° = cos 45° = √2/2; tan 45° = 1.",
  "sin 45° = cos 45° = 1/√2 = √2/2, and tan 45° = 1.",
  ["A right-angled triangle with two equal sides has two equal angles that add to 90°, so both are 45°.",
   "Pythagoras gives the hypotenuse: √(1 + 1) = √2.",
   "Read off the ratios from the triangle.",
   "1/√2 = √2/2, by multiplying top and bottom by √2 (rationalising the denominator)."],
  ["rationalise the denominator: rewrite a fraction so there is no square root on the bottom."],
  None,
  "assert sp.sqrt(1**2+1**2)==sp.sqrt(2) and 1/sp.sqrt(2)==sp.sqrt(2)/2 and sp.sin(sp.pi/4)==sp.sqrt(2)/2==sp.cos(sp.pi/4) and round(float(sp.sqrt(2)/2),3)==0.707 and sp.tan(sp.pi/4)==1")

E("N-TRIG-sine-rule-ambiguous",
  "When the sine rule gives you sin B, there are usually two angles between 0° and 180° with that sine: one angle and 180° minus it. "
  "If both still fit in the triangle, whose angles must add to 180°, then two different triangles match the information. "
  "This is called the ambiguous case.",
  "In triangle ABC, a = 4, b = 6 and A = 30°. Find the possible values of B. Use sin 30° = 0.5.",
  ["Sine rule: sin B = b sin A ÷ a = 6 × 0.5 ÷ 4 = 0.75.",
   "sin⁻¹(0.75) ≈ 48.6°.",
   "The other angle with the same sine is 180° − 48.6° = 131.4°.",
   "Check there is room: 30° + 131.4° = 161.4°, which is less than 180°. So this triangle exists too."],
  "B ≈ 48.6° or B ≈ 131.4°: two different triangles.",
  "When the sine rule gives sin B = k with 0 < k < 1, B could be α or 180° − α. Both are valid if the angles still add to less than 180°, and then two different triangles fit the data.",
  ["The sine rule gives sin B.",
   "sin B = k (with 0 < k < 1) has two solutions between 0° and 180°: α and 180° − α.",
   "A triangle's angles add to 180°, so keep a solution only if A + B < 180°."],
  ["ambiguous: having more than one possible meaning or answer."],
  None,
  "B=float(sp.deg(sp.asin(sp.Rational(3,4)))); assert 6*sp.Rational(1,2)/4==sp.Rational(3,4) and round(B,1)==48.6 and round(180-B,1)==131.4 and 30+(180-B)<180 and round(30+180-B,1)==161.4")

E("N-TRIG-graphs",
  "The graph of y = sin x plots the height of P as the angle x turns. "
  "It is a wave: 0 at 0°, up to 1 at 90°, back to 0 at 180°, down to −1 at 270°, and 0 again at 360°. Then it repeats. "
  "y = cos x plots the x-coordinate of P, which is the same wave shifted 90° to the left. "
  "y = tan x has vertical asymptotes where cos x = 0.",
  "Use the graph of y = sin x to find how many solutions sin x = 0.3 has for 0° ≤ x ≤ 720°.",
  ["Between 0° and 180°, the wave rises above 0.3 and comes back down, crossing the height 0.3 twice.",
   "Between 180° and 360°, the wave is below 0, so it never reaches 0.3.",
   "The graph repeats from 360° to 720°, giving 2 more crossings.",
   "Total: 4 solutions (about 17.5°, 162.5°, 377.5° and 522.5°)."],
  "4 solutions.",
  "y = sin x is a wave through (0, 0), with maximum 1 at 90°, minimum −1 at 270° and period 360°. y = cos x is the same wave shifted 90° left, starting at (0, 1). y = tan x passes through (0, 0), has period 180°, and has vertical asymptotes at x = 90°, 270°, and so on.",
  ["Plot the y-coordinate of P (for sin) or the x-coordinate (for cos) as θ turns.",
   "Draw one turn using the symmetries, then repeat it every period.",
   "tan x = sin x ÷ cos x, so it has vertical asymptotes where cos x = 0."],
  ["asymptote: a line that a graph gets closer and closer to but never reaches."],
  None,
  "import math; a=math.degrees(math.asin(0.3)); sols=[a,180-a,a+360,540-a]; assert all(0<=s<=720 and abs(math.sin(math.radians(s))-0.3)<1e-12 for s in sols) and len(sols)==4 and [round(s,1) for s in sols]==[17.5,162.5,377.5,522.5]")
