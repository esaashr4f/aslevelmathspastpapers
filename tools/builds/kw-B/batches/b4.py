from h import *

ITEMS = []

# ---------------------------------------------------------------- R-distance-midpoint
ITEMS.append({
"id": "R-distance-midpoint",
"name": "Distance and midpoint",
"premises": [
  P("Cartesian coordinates: a point is (x, y), its horizontal and vertical distances from the origin along perpendicular axes with the same unit length.", C),
  P("Pythagoras' theorem: in a right-angled triangle with legs p, q and hypotenuse r, r² = p² + q².", R),
  P("The midpoint of a segment AB is the point M on AB with AM = MB.", D),
  P("Position vectors: the point (x, y) has position vector xi + yj; AB = OB − OA.", D),
  P("Exact form: answers like √65 or 3√5 are exact; 8.06 is a rounded decimal.", C)
],
"concrete_case": "A(−2, 3), B(4, 11). Horizontal change 4 − (−2) = 6, vertical change 11 − 3 = 8. These are the legs of a right-angled triangle with hypotenuse AB, so AB = √(6² + 8²) = √100 = 10. Midpoint: half of each change from A: x = −2 + 3 = 1, y = 3 + 4 = 7, so M = (1, 7), which is also ((−2 + 4)/2, (3 + 11)/2). Check: AM = √(3² + 4²) = 5 = MB.",
"derivation": [
  "Step 1 (distance): draw the horizontal line through A and the vertical line through B; they meet at C(x₂, y₁) at a right angle.",
  "Step 2: AC = |x₂ − x₁| and CB = |y₂ − y₁|. Pythagoras: AB² = (x₂ − x₁)² + (y₂ − y₁)². Squaring removes the need for the absolute value signs.",
  "Step 3: AB = √[(x₂ − x₁)² + (y₂ − y₁)²].",
  "Step 4 (midpoint): M = A + ½AB as vectors: OM = OA + ½(OB − OA) = ½(OA + OB). In coordinates, M = ((x₁ + x₂)/2, (y₁ + y₂)/2): the average of each coordinate.",
  "Step 5 (uses): perpendicular bisector = line through M with gradient −1/m_AB; a circle's centre is the midpoint of a diameter and its radius is half the diameter's length; isosceles triangles have two equal distances."
],
"statement": "Distance AB = √[(x₂ − x₁)² + (y₂ − y₁)²]; midpoint M = ((x₁ + x₂)/2, (y₁ + y₂)/2).",
"beyond_as": [
  "⚠ The formula assumes perpendicular axes with equal scales. On non-perpendicular (oblique) axes, or on a curved surface such as the Earth, distance needs other formulas (the cosine rule, or great-circle distance).",
  "⚠ In 3D the same argument gives √(Δx² + Δy² + Δz²) (A-level Year 2 vectors)."
],
"history": "Descartes (La Géométrie, 1637) and Fermat (independently, 1630s) introduced coordinates, turning geometric facts like Pythagoras' theorem (known to Babylonian scribes c. 1800 BC and proved in Euclid's Elements, I.47) into algebraic formulas.",
"uses": [
  "Midpoint of a diameter as the centre of a circle (template circle-centre-radius).",
  "Lengths of sides of a triangle, then the cosine rule or a right-angle check (template coord-geometry-lines).",
  "Magnitude of a vector between points and midpoint position vectors (template vectors-coordinates).",
  "Radius from centre to a point of contact, for tangent problems (template circle-tangent-geometry)."
],
"working": {
  "what_examiners_expect": [
    "The distance formula with values substituted, often as a squared distance first.",
    "Exact values (surds) when 'show that' or exact answers are required.",
    "Midpoint as coordinates or as a position vector, exactly as the question asks.",
    "A conclusion sentence in 'show that' parts that refers to the calculations."
  ],
  "mark_lines": [
    ml("Midpoint: ((3 + 9)/2, (0 + 8)/2)", "M1", "Correct midpoint method for either coordinate.", 1, "specimen", "2(a)"),
    ml("Centre (6, 4)", "A1", "Both coordinates.", 1, "specimen", "2(a)"),
    ml("PQ² = 25, QR² = 162, RP² = 169", "A1", "Squared side lengths, then the cosine rule.", 1, "specimen", "3"),
    ml("AB = BC = √65", "A1", "Exact values; decimals lost the mark.", 2, "jun2023", "6(a)"),
    ml("AB² + BC² = 130 ≠ 180 = AC², so angle ABC is not 90°", "A1", "Calculation used in an explicit conclusion.", 2, "jun2023", "6(b)"),
    ml("Midpoint of AC = (3, 4)", "B1", "Common error (6, 3).", 2, "jun2023", "6(c)"),
    ml("OM = (4, 4), AM = (6, 3), |AM| = 3√5", "B1", "Midpoint as a position vector first.", 2, "specimen", "4(b)"),
    ml("0.5i + 4j", "B1", "A position vector, not coordinates.", 1, "jun2024", "2(a)"),
    ml("(5, (8 + p)/2)", "B1", "Midpoint with an unknown.", 2, "jun2024", "8(a)")
  ],
  "accepted_alternatives": [
    "Working with squared distances throughout (jun2023 6(a)).",
    "Gradients (product ≠ −1) or the cosine rule to show an angle is not 90° (jun2023 6(b)).",
    "6.71 for 3√5 when exact form is not required (specimen 4(b))."
  ],
  "refused": [
    "Coordinates (0.5, 4) when a position vector is asked (jun2024 2(a)).",
    "A column vector when the midpoint is asked in coordinate form (jun2024 8(a) report).",
    "AB = 65 instead of AB² = 65 (jun2023 6(a) report).",
    "A 'show that' without a conclusion referring to the calculation (jun2023 6(b))."
  ],
  "dr": "nov2020 Q6 and jun2023 Q8 were DR circle questions using distances: the point of contact and the radius had to be found with written working."
},
"worked_example": {
  "question": "A is (−2, 3) and B is (4, 11). (a) Find the exact length AB. (b) Find the midpoint M of AB. (c) Find the equation of the perpendicular bisector of AB in the form ax + by + c = 0.",
  "lines": [
    wl("AB² = (4 − (−2))² + (11 − 3)² = 36 + 64 = 100", "M1", "Distance formula, squared form."),
    wl("AB = 10", "A1", "Exact length."),
    wl("M = ((−2 + 4)/2, (3 + 11)/2) = (1, 7)", "B1", "Average of coordinates."),
    wl("Gradient AB = 8/6 = 4/3, so perpendicular gradient = −3/4", "M1", "Negative reciprocal."),
    wl("y − 7 = −¾(x − 1) ⇒ 4y − 28 = −3x + 3", "M1", "Line through M."),
    wl("3x + 4y − 31 = 0", "A1", "Required form.")
  ],
  "answer": "AB = 10; M = (1, 7); 3x + 4y − 31 = 0"
},
"traps": [
  "Subtracting coordinates for the midpoint (giving half of AB, not M).",
  "Sign errors with negative coordinates: 4 − (−2) = 6.",
  "Confusing the midpoint position vector with ½AB.",
  "Giving AB² as AB."
],
"reasoning_checks": [
  rc("Show that (x₁ + x₂)/2 is the same as x₁ + ½(x₂ − x₁), and explain the geometric meaning of the second form.", "x₁ + ½x₂ − ½x₁ = ½x₁ + ½x₂. The second form says: start at A and go half of the way to B."),
  rc("A(−3, 1), B(5, 0), C(9, 7). Is triangle ABC isosceles, and is angle ABC a right angle?", "AB² = 64 + 1 = 65, BC² = 16 + 49 = 65, so AB = BC: isosceles. AC² = 144 + 36 = 180 ≠ 65 + 65 = 130, so angle ABC is not 90° (it is obtuse because AC² > AB² + BC²)."),
  rc("Why does the distance formula not need absolute value signs?", "The differences are squared, and (x₂ − x₁)² = (x₁ − x₂)² ≥ 0 whatever the order.")
],
"questions": 15
})

# ---------------------------------------------------------------- R-triangle-area
ITEMS.append({
"id": "R-triangle-area",
"name": "Area of a triangle",
"premises": [
  P("Area of a triangle = ½ × base × perpendicular height.", R),
  P("Labelling convention: side a is opposite angle A, side b opposite B, side c opposite C; so sides a and b meet at angle C.", C),
  P("In a right-angled triangle, sin θ = opposite/hypotenuse; for obtuse angles sin θ = sin(180° − θ).", D),
  P("sin²θ + cos²θ = 1 for every angle θ.", R),
  P("A parallelogram is split by a diagonal into two congruent triangles.", R)
],
"concrete_case": "Sides 6 cm and 10 cm with included angle 150°. Take the 10 cm side as base. The perpendicular from the far end of the 6 cm side to the line of the base has length 6 sin(180° − 150°) = 6 sin 30° = 3 cm. Area = ½ × 10 × 3 = 15 cm². Formula: ½ × 6 × 10 × sin 150° = 30 × 0.5 = 15 cm².",
"derivation": [
  "Step 1: triangle ABC; take CB (length a) as base. Drop the perpendicular from A to the line CB, meeting it at D. Height h = AD.",
  "Step 2: in right-angled triangle ADC, sin C = h/b, so h = b sin C (acute C).",
  "Step 3: if C is obtuse, D lies on CB extended and the angle at C in triangle ADC is 180° − C; h = b sin(180° − C) = b sin C. Same formula.",
  "Step 4: area = ½ × a × h = ½ab sin C. Any two sides and the angle between them work.",
  "Step 5 (reverse use): if the area and two sides are known, sin C = 2 × Area/(ab). Because sin C = sin(180° − C), there are two possible angles (acute and obtuse) unless other information rules one out.",
  "Step 6 (exact cos from sin): cos C = ±√(1 − sin²C), + for acute, − for obtuse."
],
"statement": "Area = ½ab sin C, where C is the angle between sides a and b.",
"beyond_as": [
  "⚠ The angle must be the included angle (between the two sides used). Using a non-included angle gives a wrong area.",
  "⚠ Heron's formula (Area = √[s(s − a)(s − b)(s − c)], s = half the perimeter) gives the area from three sides; it is not on the AS specification but is equivalent to ½ab sin C with the cosine rule."
],
"history": "½ab sin C is the trigonometric form of Euclid's ½ base × height; Heron of Alexandria (c. 60 AD) gave the three-sides formula. The sine function in its modern form comes from Indian astronomers (Aryabhata, c. 500 AD) via Arabic scholars.",
"uses": [
  "Area from two sides and the included angle (template triangle-trig-rules).",
  "Unknown side or angle from a given area, including two possible angles (template triangle-trig-rules).",
  "Area of a segment = sector − triangle (template triangle-trig-rules).",
  "Area of a parallelogram = 2 × ½ab sin C (template triangle-trig-rules).",
  "Exact areas with surds via sin²C + cos²C = 1 (template triangle-trig-rules)."
],
"working": {
  "what_examiners_expect": [
    "The formula with values substituted: ½ × 3 × 4 × sin 30°.",
    "For reverse use, the equation written then solved (sin θ = …).",
    "Both possible angles or both signs of cos considered when the question allows (jun2024 P1 Q3).",
    "Exact values with surds when 'exact' is asked; decimals lose the final A mark.",
    "Accuracy as required (e.g. 1 d.p. angle; obtuse angle when the diagram says obtuse)."
  ],
  "mark_lines": [
    ml("½ × 3 × 4 × sin 30°", "M1", "Formula with values.", 1, "nov2021", "1(a)"),
    ml("Area = 3", "A1", "Exact value.", 1, "nov2021", "1(a)"),
    ml("½ × 20 × BC × sin 45° = 75√2", "M1", "Area equation with the unknown side.", 2, "jun2018", "1(ii)"),
    ml("½ × 3 × 5 × sin α = 5/2", "M1", "Area equation (M1*).", 1, "jun2024", "3"),
    ml("cos α = 2√2/3 and cos α = −2√2/3", "A1", "Both signs, exact (two A1s).", 1, "jun2024", "3"),
    ml("14 × 5 sin θ = 50, θ = 45.6°, so obtuse angle 134.4°", "A1", "Parallelogram area; obtuse angle required.", 2, "jun2024", "2(a)"),
    ml("2 × ½ × |OA| × |OB| × sin AOB = 22", "M1", "Parallelogram = two triangles.", 2, "jun2022", "7(c)"),
    ml("½ × 4 × 9 × sin CAB = 6√5", "A1", "Exact area (cao exact www).", 2, "jun2025", "3(c)"),
    ml("(½)xy sin 60° = (x + y)√3", "M1", "Area equation leading to 4x + 4y = xy.", 1, "jun2019", "6(a)")
  ],
  "accepted_alternatives": [
    "Angle between DA and the vertical using cos (jun2024 2(a)).",
    "Non-exact working for the M1 if the angle is acute (jun2025 3(c)).",
    "Verification by substituting 4x + 4y for xy (jun2019 6(a)).",
    "M without the ± sign in jun2024 Q3 (allowed for the method mark)."
  ],
  "refused": [
    "Using cos instead of sin, or omitting ½ (jun2024 P1 Q3 report).",
    "cos(sin⁻¹(1/3)) as a decimal when exact is required (jun2024 P1 Q3).",
    "Giving the acute angle when the angle is obtuse; 134° only (jun2024 P2 2(a)).",
    "|OA| × |OB| without sin, or not doubling (jun2022 7(c))."
  ],
  "dr": None
},
"worked_example": {
  "question": "Triangle PQR has PQ = 8 cm, PR = 5 cm and area 10√3 cm². Find the two possible values of angle QPR, and the exact length QR in the case where angle QPR is obtuse.",
  "lines": [
    wl("½ × 8 × 5 × sin P = 10√3", "M1", "Area formula with the included angle P."),
    wl("sin P = 10√3/20 = √3/2", "A1", "Solve for sin P."),
    wl("P = 60° or P = 180° − 60° = 120°", "A1", "Both angles, since sin(180° − θ) = sin θ."),
    wl("Obtuse: QR² = 8² + 5² − 2(8)(5) cos 120° = 64 + 25 + 40 = 129", "M1", "Cosine rule with cos 120° = −½."),
    wl("QR = √129 cm", "A1", "Exact length.")
  ],
  "answer": "60° or 120°; QR = √129 cm (≈ 11.4 cm) when the angle is 120°."
},
"traps": [
  "Using an angle that is not between the two given sides.",
  "Missing the obtuse solution of sin C = k.",
  "Using a decimal angle when an exact answer is needed.",
  "Forgetting the ½ (or forgetting to double for a parallelogram)."
],
"reasoning_checks": [
  rc("Why does the formula give the same area for included angles 30° and 150° with the same two sides? Draw the reasoning.", "The height is b sin C, and sin 150° = sin 30° = ½: in both triangles the far vertex is the same perpendicular distance from the base, so the areas are equal, although the triangles are different shapes."),
  rc("A triangle has sides 3 and 5 and area 5/2. Find the exact possible values of cos of the included angle.", "½ × 15 × sin α = 5/2 ⇒ sin α = 1/3. cos²α = 1 − 1/9 = 8/9, so cos α = ±2√2/3."),
  rc("Find the area of the segment cut off by a chord subtending 25° at the centre of a circle of radius 9.5 cm.", "Sector (25/360)π(9.5)² = 19.689…; triangle ½(9.5)² sin 25° = 19.070…; segment ≈ 0.619 cm².")
],
"questions": 8
})

# ---------------------------------------------------------------- R-units-si
ITEMS.append({
"id": "R-units-si",
"name": "SI units and conversions",
"premises": [
  P("SI base units used in AS mechanics: kilogram (kg) for mass, metre (m) for length, second (s) for time.", C),
  P("Derived units follow from definitions: velocity = displacement/time gives m s⁻¹; acceleration = change of velocity/time gives m s⁻²; force from F = ma gives kg m s⁻², called the newton (N).", D),
  P("Prefixes: kilo = 10³ (1 km = 1000 m), centi = 10⁻² (1 cm = 0.01 m), milli = 10⁻³; 1 hour = 3600 s, 1 minute = 60 s; 1 tonne = 1000 kg.", C),
  P("An equation between physical quantities must have the same units on both sides (dimensional consistency).", R)
],
"concrete_case": "A train travels at 54 km h⁻¹. In metres per second: 54 km h⁻¹ = 54 × 1000 m per 3600 s = 15 m s⁻¹ (divide km h⁻¹ by 3.6). It brakes uniformly to rest in 0.45 km = 450 m. v² = u² + 2as: 0 = 225 + 900a, so a = −0.25 m s⁻². Mixing units (u = 54, s = 0.45) would give a = −3240 'units', which is meaningless.",
"derivation": [
  "Step 1: before using any formula, convert every quantity to base SI units.",
  "Step 2: km h⁻¹ → m s⁻¹: multiply by 1000 (km → m) and divide by 3600 (h → s); net ÷ 3.6.",
  "Step 3: unit of the answer: substitute units into the formula, e.g. s = ut + ½at² gives m = (m s⁻¹)(s) + (m s⁻²)(s²): consistent.",
  "Step 4: convert the answer back if the question asks (e.g. time in minutes: seconds ÷ 60).",
  "Step 5: state units with every final answer in mechanics."
],
"statement": "Work in kg, m, s; 1 N = 1 kg m s⁻²; km h⁻¹ ÷ 3.6 = m s⁻¹; convert answers to the units asked.",
"beyond_as": [
  "⚠ There are seven SI base units (also ampere, kelvin, mole, candela). Since 2019 the kilogram is defined by fixing the Planck constant, not by a metal cylinder in Paris.",
  "⚠ Weight is a force (N), not a mass (kg); everyday 'weighs 70 kg' means 'has mass 70 kg'."
],
"history": "The metric system came from the French Revolution (1790s); the Système International was adopted in 1960. The newton was named in 1948 in honour of Isaac Newton.",
"uses": [
  "Unit conversion inside a suvat calculation, then answer in minutes (template suvat-constant-acceleration).",
  "Units on every mechanics answer; dimension checks of an equation (template suvat-constant-acceleration)."
],
"working": {
  "what_examiners_expect": [
    "All quantities converted to consistent SI units before substitution (nov2021 11(a): 'consistent units required').",
    "The final answer in the unit requested (minutes in nov2021 11(a)).",
    "Units written on mechanics answers (the examiners' reports note this advice has been taken on board)."
  ],
  "mark_lines": [
    ml("Uses s = ut + ½at² with s = 12 950 m", "M1", "km converted to m before substitution.", 2, "nov2021", "11(a)"),
    ml("12950 = 15t + 0.005t², attempts to solve", "A1", "Correct equation in consistent units.", 2, "nov2021", "11(a)"),
    ml("t = 700 s = 11.7 minutes", "A1", "Converted to the unit asked (cao).", 2, "nov2021", "11(a)")
  ],
  "accepted_alternatives": [
    "11⅔ minutes (exact) or 11.7 (nov2021 11(a))."
  ],
  "refused": [
    "Mixing km with m s⁻¹ in the same equation (nov2021 11(a): consistent units required).",
    "Answer in seconds when minutes were asked."
  ],
  "dr": None
},
"worked_example": {
  "question": "A train travelling at 54 km h⁻¹ brakes with constant deceleration and stops in a distance of 0.45 km. Find the deceleration in m s⁻² and the time taken in minutes.",
  "lines": [
    wl("u = 54 ÷ 3.6 = 15 m s⁻¹, s = 450 m, v = 0", "B1", "Convert to SI first."),
    wl("v² = u² + 2as: 0 = 15² + 2a(450)", "M1", "Suitable suvat equation in consistent units."),
    wl("a = −225/900 = −0.25, so deceleration 0.25 m s⁻²", "A1", "Deceleration given as a positive magnitude."),
    wl("v = u + at: 0 = 15 − 0.25t ⇒ t = 60 s", "M1", "Time."),
    wl("t = 1 minute", "A1", "Converted to the unit asked.")
  ],
  "answer": "0.25 m s⁻²; 1 minute"
},
"traps": [
  "Multiplying by 3.6 instead of dividing when converting km h⁻¹ to m s⁻¹.",
  "Leaving km in a formula with m s⁻¹.",
  "Not converting the final answer to minutes or hours.",
  "Grams in F = ma (mass must be in kg)."
],
"reasoning_checks": [
  rc("Show that s = ut + ½at² is dimensionally consistent.", "u t: (m s⁻¹)(s) = m. ½at²: (m s⁻²)(s²) = m. Both terms are metres, matching s."),
  rc("Is v² = u² + 2at dimensionally consistent?", "v² has units m² s⁻². 2at has (m s⁻²)(s) = m s⁻¹. They differ, so the equation is wrong (the correct one has 2as: (m s⁻²)(m) = m² s⁻²)."),
  rc("Convert 1 N into g cm s⁻².", "1 kg = 1000 g, 1 m = 100 cm: 1 N = 1000 × 100 g cm s⁻² = 10⁵ g cm s⁻².")
],
"questions": 1
})

# ---------------------------------------------------------------- R-weight
ITEMS.append({
"id": "R-weight",
"name": "Weight",
"premises": [
  P("Mass (kg) measures how much an object resists acceleration (inertial mass); it does not depend on location.", D),
  P("Weight is the gravitational force of the Earth on an object, measured in newtons, acting vertically downwards.", D),
  P("Experiment (Galileo; later precise tests): near the Earth's surface, all objects in free fall without air resistance have the same acceleration g.", R),
  P("Newton's second law F = ma (see R-newton-laws).", R),
  P("OCR uses g = 9.8 m s⁻² unless told otherwise.", C)
],
"concrete_case": "A 2.5 kg bag in free fall accelerates at 9.8 m s⁻². The only force is its weight W, so W = ma = 2.5 × 9.8 = 24.5 N. On the Moon (g = 1.62 m s⁻²) the same bag has the same mass 2.5 kg but weight 2.5 × 1.62 = 4.05 N. A 70 kg person in a lift accelerating upwards at 0.6 m s⁻²: R − 70g = 70 × 0.6, so the floor pushes up with R = 686 + 42 = 728 N, more than the weight 686 N.",
"derivation": [
  "Step 1: in free fall the only force on a body is its weight W, and its acceleration is g (experiment).",
  "Step 2: Newton's second law gives W = mg.",
  "Step 3: weight acts even when the body is not falling; then other forces (normal reaction, tension) balance it or combine with it.",
  "Step 4: in any equation, use the weight mg as a force (N) and the mass m as the multiplier of a. Never write 'mga'.",
  "Step 5: for a body resting on a horizontal floor with no other vertical forces, the normal reaction equals the weight (equilibrium). For a hanging particle at rest, the tension equals the weight."
],
"statement": "W = mg, acting vertically downwards, with g = 9.8 m s⁻² (unless told otherwise). Mass in kg; weight in N.",
"beyond_as": [
  "⚠ g is not constant: it varies from about 9.78 m s⁻² at the equator to 9.83 m s⁻² at the poles, and decreases with height (g = GM/r² from Newton's law of gravitation). Treating g as constant is a model assumption.",
  "⚠ That gravitational mass equals inertial mass (so all bodies fall alike) is an experimental fact, tested to about 1 part in 10¹⁵; Einstein made it the basis of general relativity (equivalence principle, 1907).",
  "⚠ Scales measure the normal reaction, not the weight: in an accelerating lift the reading differs from mg."
],
"history": "Galileo (Two New Sciences, 1638) argued that all bodies fall with the same acceleration in the absence of air resistance; the 'Leaning Tower of Pisa' story is probably a legend, but his inclined-plane experiments are documented. Newton (1687) explained weight as universal gravitation. The 1971 Apollo 15 hammer-and-feather drop on the Moon showed equal fall rates without air.",
"uses": [
  "Weights in connected-particle equations (template connected-particles-pulley).",
  "Normal reaction on a particle at rest on the floor (template string-breaks-then-suvat).",
  "Free motion under gravity with a = ±g after a string breaks (template string-breaks-then-suvat).",
  "Lift problems and loads in contact (template connected-bodies-in-line).",
  "Vertical suvat problems (template suvat-constant-acceleration)."
],
"working": {
  "what_examiners_expect": [
    "Weight written as mg (e.g. 3g, 2g) in force equations, with mass multiplying a.",
    "g = 9.8 used unless told otherwise; answers 'in terms of g' when asked.",
    "Correct identification of which weights act on which body."
  ],
  "mark_lines": [
    ml("T − 3g = 3a and 5g − T = 5a", "A1", "Weights 3g, 5g as forces; masses 3, 5 multiply a.", 2, "jun2018", "10(i)"),
    ml("Q: T − 2g = 2a", "A1", "Weight of hanging particle.", 2, "jun2019", "11(a)"),
    ml("Normal reaction on Q = 19.6 N", "B1", "R = 2g at rest on the floor.", 2, "jun2019", "11(e)"),
    ml("Normal reaction on Q in equilibrium = 2g = 19.6 N", "B1", "Not 6g (common error).", 2, "jun2022", "12(a)"),
    ml("N2L on whole system: 9500 − 885g = 885a", "M1", "Total weight as a force.", 2, "nov2020", "9(a)"),
    ml("3g − T = 3a and T − 2g = 2a; T = 23.52 N", "A1", "Weights in both equations.", 2, "jun2024", "10(a)"),
    ml("T_BC = 2.7g", "A1", "Answer in terms of g as asked.", 2, "jun2025", "11(a)"),
    ml("−2 = 3.5t − 4.9t²", "A1", "a = −g for free vertical motion.", 2, "jun2022", "10")
  ],
  "accepted_alternatives": [
    "15g/4 or 36.8 for 36.75 (jun2018 10(i)).",
    "2g for 19.6 N (jun2019 11(e)).",
    "27g/10 for 2.7g (jun2025 11(a))."
  ],
  "refused": [
    "Weight used for mass (e.g. 3g × a): M0 (jun2019 11(a), jun2022 12(b) 'M0 if mass includes g').",
    "'mga' terms and mass 5g for a system (jun2019 11(a)).",
    "a = g for a particle attached to a string, or for Q's descent before the string breaks (jun2018 10(ii), jun2024 10(b)).",
    "6g instead of 2g for the reaction (jun2022 12(a))."
  ],
  "dr": None
},
"worked_example": {
  "question": "A man of mass 70 kg stands on the floor of a lift. Find the normal reaction on the man when the lift is (a) moving up at constant speed, (b) accelerating upwards at 0.6 m s⁻². Take g = 9.8 m s⁻².",
  "lines": [
    wl("Forces on the man: R up, weight 70g = 686 N down", "B1", "Weight as mg."),
    wl("(a) Constant velocity ⇒ a = 0 ⇒ R − 70g = 0 ⇒ R = 686 N", "B1", "Newton's first law: equilibrium."),
    wl("(b) N2L upwards: R − 70g = 70 × 0.6", "M1", "Resultant force = mass × acceleration, correct number of terms."),
    wl("R = 686 + 42 = 728 N", "A1", "Reaction larger than weight.")
  ],
  "answer": "(a) 686 N; (b) 728 N"
},
"traps": [
  "Writing 3g a (weight times acceleration).",
  "Using g as the acceleration of a body that is attached to a string.",
  "Confusing kg and N in answers.",
  "Using 9.81 or 10 when 9.8 is specified (accuracy marks may be lost)."
],
"reasoning_checks": [
  rc("Particle Q (6 kg) rests on the floor. A light string over a smooth pulley joins Q to particle P (4 kg), which hangs freely, and the system is at rest. Find the normal reaction on Q and explain why 6g is wrong.", "P at rest: T = 4g. Q at rest: R + T = 6g, so R = 6g − 4g = 2g = 19.6 N. The answer 6g ignores the tension pulling Q upwards (the common error in jun2022 12(a))."),
  rc("Why can't you use W = mg to find the weight of an object on the Moon using g = 9.8?", "g is the gravitational field strength at the Earth's surface; on the Moon it is about 1.62 m s⁻². Mass stays the same; weight changes."),
  rc("A bag is dropped and a student writes 'the bag's weight makes it accelerate at g, so its weight is g'. Correct the reasoning.", "Weight is a force, W = mg (in N). g is the acceleration it produces (in m s⁻²); the two have different units.")
],
"questions": 18
})

# ---------------------------------------------------------------- R-newton-laws
ITEMS.append({
"id": "R-newton-laws",
"name": "Newton's laws",
"premises": [
  P("Force: a push or pull, a vector quantity measured in newtons; forces on a body add as vectors to give the resultant force.", D),
  P("Newton's first law: a body stays at rest or moves with constant velocity unless a resultant force acts on it.", R),
  P("Newton's second law: resultant force = mass × acceleration, F = ma (vectors: F and a in the same direction).", R),
  P("Newton's third law: if body A exerts a force on body B, then B exerts a force on A of equal magnitude and opposite direction, of the same type, along the same line.", R),
  P("Inertial frame: a reference frame in which the first law holds (the ground is treated as one in AS problems).", D),
  P("Equilibrium: resultant force zero (so a = 0).", D)
],
"concrete_case": "A ship of mass 100 000 kg is pushed east by forces of 350 N and 250 N and resisted by 200 N. Resultant: 350 + 250 − 200 = 400 N east. a = F/m = 400/100 000 = 0.004 m s⁻². Vector case: a 3 kg particle acted on by (4i − 2j) N and (5i + 8j) N: resultant (9i + 6j) N, so a = (3i + 2j) m s⁻², magnitude √13 ≈ 3.61 m s⁻².",
"derivation": [
  "Step 1 (status of N1): it is a law about which frames are 'inertial': it says there exist frames in which force-free bodies do not accelerate. It is consistent with N2 (F = 0 ⇒ a = 0) but not merely a special case of it.",
  "Step 2 (status of N2): F = ma does two jobs. Partly a definition: it defines the unit of force (1 N gives 1 kg an acceleration of 1 m s⁻²) and, given a standard mass, a way to measure force. Partly empirical: experiment shows that the same force gives accelerations inversely proportional to mass, that masses add, and that forces combine as vectors. Mach and Poincaré debated how much is definition; the predictive content is real because the same forces (gravity, tension) give consistent results across many situations.",
  "Step 3 (using N2): choose a body; draw all forces on it; pick a positive direction (usually the direction of acceleration); write (sum of forces in that direction) = m × a.",
  "Step 4 (vectors): resolve into components; F = ma holds separately for i and j components.",
  "Step 5 (N3): forces between connected bodies come in pairs (e.g. reaction between crate and car floor, tension at each end of a string). They act on different bodies, so they never cancel in one body's equation.",
  "Step 6 (whole system): for connected bodies with the same acceleration, internal pairs cancel when the bodies are combined, giving one equation for the system; then a single-body equation finds the internal force."
],
"statement": "N1: zero resultant ⇔ constant velocity. N2: F_resultant = ma. N3: interaction forces are equal and opposite on the two bodies.",
"beyond_as": [
  "⚠ Newton's laws hold in inertial frames only. In an accelerating or rotating frame (e.g. a turning car) fictitious forces appear.",
  "⚠ F = ma requires constant mass; Newton's own statement was force = rate of change of momentum, which handles rockets losing mass.",
  "⚠ For speeds near the speed of light, special relativity replaces Newtonian mechanics; for atoms, quantum mechanics.",
  "⚠ AS problems treat bodies as particles, so forces act at a point and rotation is ignored."
],
"history": "Galileo identified inertia (1630s). Newton's Principia (1687) stated the three laws; his second law read 'change of motion is proportional to the motive force impressed', i.e. momentum. The form F = ma was written by Euler (1750). The laws held without exception for 200 years until Mercury's orbit (explained by general relativity, 1915) and high-speed and atomic physics showed their limits.",
"uses": [
  "Forces as vectors: equilibrium (sum zero) and F = ma in i, j form (template vector-forces-equilibrium-n2l).",
  "Connected particles over a pulley: N2L for each particle (template connected-particles-pulley).",
  "Bodies in a line: whole system then one body (template connected-bodies-in-line).",
  "Explaining motion from the resultant force direction (template vector-forces-equilibrium-n2l)."
],
"working": {
  "what_examiners_expect": [
    "N2L for a named body with the correct number of terms: every force on that body and no forces on other bodies.",
    "Mass (not weight) multiplying a.",
    "Vectors kept as vectors: F + (3i + 2j) = 4(−2i + 3j); magnitudes only when a magnitude is asked.",
    "Equilibrium as 'sum of forces = 0' in each direction.",
    "Explanations using the resultant force: 'the j-component of the resultant is zero, so no acceleration north–south'."
  ],
  "mark_lines": [
    ml("Resultant in i-direction positive, so the ship accelerates east", "E1", "Explain via the resultant.", 2, "specimen", "11(a)"),
    ml("Zero resultant in j-direction, so no north/south motion", "E1", "Second E1: initially moving east with no j acceleration.", 2, "specimen", "11(a)"),
    ml("350 + 250 − 200 = 100 000a", "M1", "F = ma with all forces.", 2, "specimen", "11(b)"),
    ml("F + (3i + 2j) = 4(−2i + 3j)", "M1", "Vector N2L.", 2, "jun2022", "9"),
    ml("F = −11i + 10j", "A1", "cao.", 2, "jun2022", "9"),
    ml("N2L for the whole system with the correct number of terms", "M1", "Lift cable 9500 N, total mass 885 kg.", 2, "nov2020", "9(a)"),
    ml("Tension up, crate weight down, reaction from car down", "B1", "Only forces acting on the crate.", 2, "nov2020", "9(b)"),
    ml("R = 8910 N from N2L for one body", "A1", "Internal force from a single-body equation.", 2, "nov2020", "9(c)"),
    ml("36(2T − 5)² = 36 ⇒ T = 2, 3", "M1", "Magnitude of the force vector via Pythagoras (F = ma with |a|).", 2, "jun2018", "9")
  ],
  "accepted_alternatives": [
    "Column vectors instead of i, j (jun2022 Q9).",
    "Whole-system equation first (jun2019 11(a): M1 A2 for 40 − 8 − 2g = 5a).",
    "Either body for the internal force (nov2020 9(c)).",
    "Isw if a magnitude is found after the correct vector (jun2022 Q9, jun2024 9(b))."
  ],
  "refused": [
    "9500 = 885a: forces missing (nov2020 9(a) report).",
    "Using the car's mass in the crate's equation (nov2020 9(c) report).",
    "Equating a scalar force to a vector, or ignoring the mass (jun2018 Q9 report).",
    "8i + j = 2.5a using one force instead of the resultant (jun2024 9(b))."
  ],
  "dr": None
},
"worked_example": {
  "question": "A particle of mass 3 kg is acted on by two forces, (4i − 2j) N and (5i + 8j) N, and no others. (a) Find the acceleration as a vector and its magnitude. (b) A third force F is added so that the particle moves with constant velocity. Find F.",
  "lines": [
    wl("Resultant = (4 + 5)i + (−2 + 8)j = 9i + 6j N", "M1", "Add the force vectors."),
    wl("9i + 6j = 3a ⇒ a = 3i + 2j m s⁻²", "A1", "Vector N2L."),
    wl("|a| = √(3² + 2²) = √13 ≈ 3.61 m s⁻²", "A1", "Magnitude by Pythagoras."),
    wl("Constant velocity ⇒ resultant 0 (Newton's first law): (9i + 6j) + F = 0", "M1", "Equilibrium condition."),
    wl("F = −9i − 6j N", "A1", "Required force.")
  ],
  "answer": "(a) a = (3i + 2j) m s⁻², |a| = √13 ≈ 3.61 m s⁻²; (b) F = (−9i − 6j) N"
},
"traps": [
  "Leaving out a force, or including a force that acts on another body.",
  "Using a magnitude in a vector equation.",
  "Thinking third-law pairs cancel within one body's equation.",
  "'Constant velocity' needs zero resultant, not zero velocity."
],
"reasoning_checks": [
  rc("A horse pulls a cart. The cart pulls back on the horse with an equal force (N3). Explain why they can still accelerate.", "The equal and opposite forces act on different bodies. The cart accelerates because the horse's pull on it exceeds the resistance on the cart; the horse accelerates because the ground's forward friction on its hooves exceeds the cart's backward pull. Each body's N2L uses only forces on that body."),
  rc("Forces (7, −6) N, (2, 5) N and F keep a particle in equilibrium. Find F.", "Sum = 0: F = −(9, −1) = (−9, 1) N."),
  rc("A lift cable has tension 9500 N and lifts a total mass of 885 kg. Find the acceleration and explain each term.", "Upwards: 9500 − 885g = 885a. Weight 885 × 9.8 = 8673 N, so a = 827/885 ≈ 0.934 m s⁻². Tension and weight are the only external forces; the internal reaction between crate and car cancels for the system.")
],
"questions": 23
})
