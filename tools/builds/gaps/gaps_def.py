# Gap definitions. m = match rules for "seen": "re:<regex on part text>", "need:<knowmap tag>", "spec:<code>"
G = []
def g(name, source, group, spec, what, check, answer, priority, m):
    G.append(dict(name=name, source=source, group=group, spec=spec, what=what, check=check,
                  answer=answer, priority=priority, m=m))

# ---------------- Proof ----------------
g("Logical connectives ⇒, ⇐, ⇔", "spec", "Proof", ["1.01b"],
  "P ⇒ Q means P implies Q; P ⇐ Q means Q implies P; P ⇔ Q (iff) needs both directions. Choose the strongest true connective and check the converse separately.",
  "Insert ⇒, ⇐ or ⇔: x² = 9 ___ x = 3.", "⇐ (x = 3 ⇒ x² = 9, but x² = 9 also allows x = −3).", "high",
  ["spec:1.01b", "need:V-logic"])
g("Proof by exhaustion", "spec", "Proof", ["1.01a"],
  "Split into a complete set of cases (e.g. n even/odd, n = 3k, 3k+1, 3k+2, or every value in a finite list), prove each, then state the conclusion covers all cases.",
  "Prove that n² + n is even for every integer n.",
  "n even: n = 2k gives 2k(2k+1), even. n odd: n = 2k+1 gives (2k+1)(2k+2) = 2(2k+1)(k+1), even. All integers covered, so n² + n is always even.", "high",
  ["need:T-proof-exhaustion", "re:exhaustion|every case|all cases"])
g("Disproof by counter-example", "spec", "Proof", ["1.01c"],
  "One specific value for which the hypothesis is true but the conclusion false disproves an 'if P then Q' claim. Show the calculation and state that it is a counter-example.",
  "Disprove: 'if n is prime then 2n + 1 is prime'.", "n = 7: 2(7) + 1 = 15 = 3 × 5, not prime, so the statement is false.", "medium",
  ["need:T-counter-example", "re:counter.?example"])
g("Number-set vocabulary", "spec", "Proof", ["1.01c"],
  "Know integer, natural number, rational (p/q with p, q integers, q ≠ 0), irrational (√2, π), real; prime (1 is not prime; 2 is the only even prime).",
  "Is √(49/4) rational? Is 1 prime?", "√(49/4) = 7/2, rational. 1 is not prime.", "medium",
  ["re:\\birrational\\b|\\brational\\b|\\bprime\\b"])
g("Algebraic forms of even, odd, consecutive", "gcse", "Proof", ["1.01a"],
  "Even 2n, odd 2n + 1, consecutive integers n, n + 1, n + 2, multiple of k as kn, consecutive odd numbers 2n + 1, 2n + 3. Factor out the required multiple to finish.",
  "Prove the sum of three consecutive integers is a multiple of 3.", "n + (n+1) + (n+2) = 3n + 3 = 3(n + 1), a multiple of 3.", "high",
  ["re:consecutive|\\b2n ?\\+ ?1\\b|\\b2k ?\\+ ?1\\b|multiple of"])
g("Identity vs equation, the ≡ symbol", "themes", "Proof", ["1.05j", "1.01a"],
  "An identity (≡) holds for all values; an equation holds for particular values. To prove an identity, start from one side and transform it to the other; do not work on both sides at once.",
  "Prove (x + 3)² − (x − 3)² ≡ 12x.", "LHS = x² + 6x + 9 − (x² − 6x + 9) = 12x = RHS.", "medium",
  ["re:≡|\\bidentity\\b|prove that"])
g("Critiquing a flawed argument", "themes", "Proof", ["1.01a"],
  "Find the error in a given solution: dividing by an expression that can be zero, squaring both sides (adds roots), losing a ± from a square root, or assuming what is to be proved.",
  "A student solves x² = 5x by dividing by x and gets x = 5. What is wrong?", "Dividing by x loses x = 0; factorise x(x − 5) = 0 to get x = 0 or x = 5.", "high",
  ["re:\\berror\\b|mistake|identify the (error|mistake)|student'?s? (claim|argument|method|solution|working)|critique|is (not )?correct\\b"])

# ---------------- Algebra ----------------
g("Fractional and negative indices", "spec", "Algebra", ["1.02a"],
  "x^(−a) = 1/x^a, x^(m/n) = (ⁿ√x)^m, x⁰ = 1. Evaluate root first, then power. Write 1/(2√x) as ½x^(−1/2) before differentiating or integrating.",
  "Evaluate 8^(−2/3) and write 3/(x√x) as a power of x.", "8^(−2/3) = 1/4; 3/(x√x) = 3x^(−3/2).", "medium",
  ["need:R-indices"])
g("Surds: simplify and rationalise", "spec", "Algebra", ["1.02b"],
  "√(ab) = √a√b; simplify √72 = 6√2. Rationalise 1/(a + √b) by multiplying top and bottom by a − √b (difference of two squares).",
  "Write 6/(3 − √3) in the form a + b√3.", "6(3 + √3)/(9 − 3) = 3 + √3.", "medium",
  ["need:R-surds"])
g("Quadratic formula must be recalled", "booklet", "Algebra", ["1.02f"],
  "x = (−b ± √(b² − 4ac))/(2a) is not in the AS formulae booklet. Exact roots (surd form) are often required.",
  "Solve x² − 4x + 1 = 0 exactly.", "x = 2 ± √3.", "high",
  ["need:R-quadratic-formula", "re:quadratic formula"])
g("Discriminant conditions", "spec", "Algebra", ["1.02d"],
  "b² − 4ac > 0 two distinct real roots; = 0 one repeated root; < 0 no real roots. 'Real roots' (not necessarily distinct) means ≥ 0. Rearrange to = 0 first.",
  "Find k so that x² + kx + 9 = 0 has a repeated root.", "k² − 36 = 0, so k = ±6.", "medium",
  ["need:R-discriminant"])
g("Completing the square when a ≠ 1", "spec", "Algebra", ["1.02e"],
  "Factor a out of the x terms: ax² + bx + c = a(x + b/2a)² + c − b²/4a. Vertex (−p, q), line of symmetry x = −p; q > 0 with a > 0 means no real roots.",
  "Write 2x² + 12x + 5 in the form a(x + p)² + q and give the turning point.", "2(x + 3)² − 13; turning point (−3, −13).", "medium",
  ["need:R-completed-square", "need:T-complete-square"])
g("Quadratics in a function of x", "spec", "Algebra", ["1.02f"],
  "Spot hidden quadratics: x⁴, x^(2/3) and x^(1/3), 2^(2x) and 2^x, x and √x. Substitute u, solve, convert back and reject impossible values (2^x > 0, √x ≥ 0).",
  "Solve 2^(2x) − 6·2^x + 8 = 0.", "u = 2^x: (u − 2)(u − 4) = 0, so 2^x = 2 or 4, giving x = 1 or x = 2.", "medium",
  ["re:let u|u ?= ?(x|2|3|e|√|sin|cos)|quadratic in|disguised|hidden quadratic"])
g("Linear–quadratic simultaneous equations", "gcse", "Algebra", ["1.02c"],
  "Rearrange the linear equation for one variable, substitute into the quadratic, solve, then find both coordinates of each solution pair, and pair them correctly.",
  "Solve y = x + 1 and x² + y² = 25.", "x² + (x+1)² = 25 gives x² + x − 12 = 0: (3, 4) and (−4, −3).", "medium",
  ["need:T-simultaneous"])
g("Quadratic inequalities: inside or outside", "spec", "Algebra", ["1.02g"],
  "Find critical values, sketch the parabola, read off: (x − a)(x − b) > 0 gives x < a or x > b; < 0 gives a < x < b. Never divide by an expression of unknown sign.",
  "Solve x² − x − 6 > 0.", "(x − 3)(x + 2) > 0: x < −2 or x > 3.", "medium",
  ["need:T-solve-inequality"])
g("Linear inequalities: flip on negatives", "gcse", "Algebra", ["1.02g"],
  "Multiplying or dividing an inequality by a negative number reverses the sign. Double inequalities: do the same to all three parts.",
  "Solve 10 < 3x + 1 < 16 and 5 − 2x ≥ 11.", "3 < x < 5; x ≤ −3.", "medium",
  ["need:R-inequality-rules"])
g("Set and interval notation", "spec", "Algebra", ["1.02h"],
  "{x : x < −2} ∪ {x : x > 3} for 'or'; {x : −2 ≤ x ≤ 4} or [−2, 4] for 'and'. Round brackets exclude endpoints, square include. ∩ is intersection, ∅ is the empty set.",
  "Write −1 < x ≤ 5 in interval notation, and 'x < 0 or x ≥ 2' in set notation.", "(−1, 5]; {x : x < 0} ∪ {x : x ≥ 2}.", "high",
  ["need:V-intervals", "spec:1.02h"])
g("Inequalities on graphs", "spec", "Algebra", ["1.02i"],
  "Represent y > x + 1 and y < ax² + bx + c as regions; strict inequality: dashed boundary, ≤/≥: solid. Read the question to see whether to shade the wanted or unwanted region.",
  "Which region satisfies y > x² and y < 4, and are the boundaries solid?", "The region above the parabola and below y = 4 (−2 < x < 2); both boundaries dashed (strict).", "medium",
  ["spec:1.02i", "re:shade|region"])
g("Factor theorem with (ax − b)", "spec", "Algebra", ["1.02j"],
  "f(b/a) = 0 ⇔ (ax − b) is a factor. Use it to find unknown coefficients or a first factor of a cubic, then divide or compare coefficients.",
  "Show (2x − 1) is a factor of 2x³ − x² + 4x − 2.", "f(1/2) = 1/4 − 1/4 + 2 − 2 = 0, so (2x − 1) is a factor.", "medium",
  ["need:R-factor-theorem"])
g("Factorising cubics by inspection", "spec", "Algebra", ["1.02j"],
  "After one factor (x − a), find the quadratic factor by division or by comparing coefficients; check the constant term. Know 'quadratic', 'cubic', 'parabola'.",
  "Given (x − 1) is a factor, factorise x³ − 3x² − 6x + 8 fully.", "(x − 1)(x² − 2x − 8) = (x − 1)(x + 2)(x − 4).", "low",
  ["need:T-poly-division"])
g("Plot vs sketch vs draw", "spec", "Algebra", ["1.02m"],
  "Plot: mark calculated points accurately. Sketch: correct shape with key features labelled (intercepts, turning points, asymptotes, end behaviour), not to scale. Draw: to appropriate accuracy.",
  "List the features a sketch of y = (x − 1)(x − 3) must show.", "U-shape, x-intercepts 1 and 3, y-intercept 3, minimum at (2, −1).", "medium",
  ["spec:1.02m", "re:\\bplot\\b"])
g("Polynomial sketches with repeated roots", "spec", "Algebra", ["1.02n"],
  "A squared factor touches the x-axis; a cubed factor crosses with a flat inflection. Leading coefficient sign sets end behaviour; show y-intercept. Degree up to 4.",
  "Describe y = −(x + 1)²(x − 2) at x = −1 and for large positive x.", "Touches the axis at x = −1; y → −∞ as x → ∞ (negative leading coefficient).", "medium",
  ["need:T-sketch-curve"])
g("Reciprocal graphs a/x and a/x²", "spec", "Algebra", ["1.02o"],
  "y = a/x: two branches in opposite quadrants, asymptotes x = 0 and y = 0. y = a/x²: both branches on the same side (above for a > 0). Give asymptote equations after translation.",
  "State the asymptotes of y = 3/(x − 2)².", "x = 2 and y = 0; the curve lies entirely above the x-axis.", "high",
  ["spec:1.02o", "re:asymptote|1/x|/x²|/x\\^2"])
g("Direct and inverse proportion", "spec", "Algebra", ["1.02r"],
  "y ∝ x: y = kx (line through origin); y ∝ 1/x: y = k/x (reciprocal curve); y ∝ x², y ∝ √x etc. Find k from one pair, then use it.",
  "y is inversely proportional to x², and y = 4 when x = 3. Find y when x = 6.", "k = 36, y = 36/36 = 1.", "high",
  ["need:R-proportion", "spec:1.02r", "re:proportional|∝"])
g("Function notation used informally", "spec", "Algebra", ["1.02r"],
  "Read f(x + 2), f(3x), 2f(x), f(a) = 0, f′(x) and f″(x) fluently; substitute whole expressions into f.",
  "If f(x) = x² − 3x, find f(x + 1) simplified.", "(x + 1)² − 3(x + 1) = x² − x − 2.", "low",
  ["re:f\\(x ?[+−-] ?\\d\\)|f\\(\\dx\\)"])
g("Transformations: direction and factor", "spec", "Algebra", ["1.02w"],
  "y = f(x + a): translate −a in x; y = f(x) + a: +a in y; y = af(x): stretch parallel to y-axis factor a; y = f(ax): stretch parallel to x-axis factor 1/a. Translations as column vectors.",
  "Describe the transformation from y = f(x) to y = f(3x).", "Stretch parallel to the x-axis, scale factor 1/3.", "medium",
  ["need:R-transformations"])
g("Counting roots with intersecting graphs", "spec", "Algebra", ["1.02p", "1.02q"],
  "Solutions of f(x) = g(x) are x-coordinates where y = f(x) and y = g(x) meet; the number of intersections gives the number of real roots. Rearrange to recognisable graphs first.",
  "How many real solutions does 2^x = 3 − x have?", "One: 2^x is increasing and 3 − x is decreasing, so they meet exactly once (at x = 1).", "medium",
  ["spec:1.02q", "spec:1.02p", "need:T-intersections"])
g("Algebraic fractions", "gcse", "Algebra", ["1.02j"],
  "Factorise numerator and denominator before cancelling; only whole factors cancel. Use a common denominator to add. Split (x² + 3)/√x into separate powers before calculus.",
  "Simplify (x² − 9)/(x² + x − 6).", "(x − 3)(x + 3)/((x + 3)(x − 2)) = (x − 3)/(x − 2).", "high",
  ["need:T-simplify-fractions"])
g("Rearranging and changing the subject", "gcse", "Algebra", ["1.02c"],
  "Collect the subject's terms on one side, factorise it out, then divide. Essential for line equations, models and suvat.",
  "Make x the subject of y = (2x + 1)/(x − 3).", "xy − 3y = 2x + 1 ⇒ x(y − 2) = 3y + 1 ⇒ x = (3y + 1)/(y − 2).", "medium",
  ["re:rearrang|make .* the subject"])
g("Difference of two squares and factorising", "gcse", "Algebra", ["1.02j"],
  "a² − b² = (a − b)(a + b), including 4x² − 25 and x⁴ − 16. Take out common factors first.",
  "Factorise fully x⁴ − 16.", "(x − 2)(x + 2)(x² + 4).", "medium",
  ["need:T-expand-factorise"])

# ---------------- Coordinate geometry ----------------
g("Line forms and integer form", "spec", "Coordinate geometry", ["1.03a"],
  "Use y − y₁ = m(x − x₁) from a point and gradient. 'ax + by + c = 0' usually means integers a, b, c. Midpoint and distance between two points.",
  "Line through (2, −1) with gradient −2/3, in the form ax + by + c = 0.", "3y + 3 = −2x + 4 ⇒ 2x + 3y − 1 = 0.", "medium",
  ["need:R-line-equations"])
g("Perpendicular gradients and bisectors", "spec", "Coordinate geometry", ["1.03b"],
  "Parallel: m₁ = m₂. Perpendicular: m₁m₂ = −1. The perpendicular bisector of AB passes through the midpoint of AB with gradient −1/m_AB.",
  "Find the perpendicular bisector of A(1, 2), B(5, 4).", "Midpoint (3, 3), gradient −2: y = −2x + 9.", "medium",
  ["need:R-parallel-perp"])
g("Straight-line models and rates of change", "spec", "Coordinate geometry", ["1.03c"],
  "In a linear model, gradient = rate of change (with units) and intercept = initial value; average rate of change = change in y ÷ change in x. Comment on extrapolation.",
  "Cost C = 2.5n + 40 (£, n items). Interpret 2.5 and 40.", "Each extra item costs £2.50; £40 is a fixed cost when n = 0.", "medium",
  ["spec:1.03c", "re:rate of change|linear model|straight.?line model"])
g("Circle in expanded form", "spec", "Coordinate geometry", ["1.03e"],
  "Complete the square: x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f), radius √(g² + f² − c), and is a real circle only if g² + f² > c.",
  "Find the centre and radius of x² + y² − 6x + 4y − 12 = 0.", "(x − 3)² + (y + 2)² = 25: centre (3, −2), radius 5.", "medium",
  ["need:R-circle-equation"])
g("Circle theorems in coordinates", "gcse", "Coordinate geometry", ["1.03f"],
  "Angle in a semicircle = 90°; the perpendicular from the centre to a chord bisects it; tangent ⟂ radius at the point of contact. Not in the booklet.",
  "AB is a diameter of a circle and C lies on the circle. What is angle ACB, and how could you test it with gradients?", "90°; gradient AC × gradient BC = −1.", "high",
  ["need:R-circle-properties", "re:semicircle|perpendicular bisector|chord"])
g("Line–circle intersection via discriminant", "spec", "Coordinate geometry", ["1.03f"],
  "Substitute the line into the circle. Discriminant > 0: two points; = 0: tangent; < 0: no intersection.",
  "Does y = x + 6 meet x² + y² = 18?", "2x² + 12x + 18 = 0 ⇒ x² + 6x + 9 = 0, discriminant 0: tangent at (−3, 3).", "medium",
  ["need:T-line-circle"])
g("Two circles: touching or intersecting", "spec", "Coordinate geometry", ["1.03f"],
  "Compare d (distance between centres) with r₁ + r₂ and |r₁ − r₂|: d = r₁ + r₂ touch externally; d = |r₁ − r₂| touch internally; between them: two intersections.",
  "Circles centre (0, 0) r = 3 and centre (8, 6) r = 7: how do they meet?", "d = 10 = 3 + 7, so they touch externally.", "high",
  ["re:touching circles|two circles|r₁ ?\\+ ?r₂|circles (touch|intersect)"])
g("Point inside or outside a circle", "spec", "Coordinate geometry", ["1.03d"],
  "Compare the distance from the centre with r (or substitute into (x − a)² + (y − b)² and compare with r²).",
  "Is (4, 5) inside x² + y² = 40?", "16 + 25 = 41 > 40, so it is outside.", "low",
  ["re:inside the circle|outside the circle|lies (inside|outside|on)"])

# ---------------- Binomial expansion ----------------
g("nCr facts: 0!, symmetry, Pascal", "spec", "Algebra", ["1.04a"],
  "0! = 1, nC0 = nCn = 1, nCr = nC(n−r), rows of Pascal's triangle are binomial coefficients. Booklet gives nCr = n!/(r!(n−r)!) only.",
  "Write down row 5 of Pascal's triangle and the value of 10C7.", "1 5 10 10 5 1; 10C7 = 10C3 = 120.", "medium",
  ["re:pascal|0!|symmetry of binomial|ⁿcr = ⁿc\\(n−r\\)"])
g("Binomial expansion: brackets on negative terms", "spec", "Algebra", ["1.04a"],
  "Term in x^r of (a + bx)^n is nCr a^(n−r) (bx)^r: bracket the whole bx so its sign and power are both raised. 'Coefficient' means without x.",
  "Find the coefficient of x³ in (2 − 3x)⁵.", "10 × 2² × (−3)³ = −1080.", "medium",
  ["need:F-binomial-series"])
g("Binomial coefficients link to probability", "spec", "Probability", ["1.04b"],
  "Expanding (q + p)^n gives the binomial probabilities: the term nCr p^r q^(n−r) is P(X = r) for X ~ B(n, p).",
  "Which term of (0.7 + 0.3)⁶ gives P(X = 2) for X ~ B(6, 0.3), and its value?", "6C2 (0.3)²(0.7)⁴ = 0.324 (3 s.f.).", "high",
  ["spec:1.04b"])
g("Using an expansion to approximate", "spec", "Algebra", ["1.04a"],
  "Choose x so that (a + bx) equals the target number, then sum the first few terms; small x makes later terms negligible.",
  "Use the first three terms of (1 + x)⁸ to estimate 1.02⁸.", "1 + 8(0.02) + 28(0.02)² = 1.1712.", "medium",
  ["re:(approximat|estimate).{0,40}(expansion|1\\.0)|(expansion).{0,40}(approximat|estimate)"])

# ---------------- Trigonometry ----------------
g("Exact trig values", "spec", "Trigonometry", ["1.05f"],
  "Recall sin, cos, tan of 0°, 30°, 45°, 60°, 90°, 180° (e.g. sin 60° = √3/2, tan 30° = 1/√3); tan 90° undefined. Derive from the 45° and half-equilateral triangles. Not in the booklet.",
  "Give exact values of cos 30°, tan 60°, sin 135°.", "√3/2, √3, √2/2.", "high",
  ["need:R-trig-exact"])
g("Trig for all angles (CAST / symmetries)", "spec", "Trigonometry", ["1.05a"],
  "sin(180° − θ) = sin θ, cos(360° − θ) = cos θ, tan(180° + θ) = tan θ, cos(180° − θ) = −cos θ. Signs by quadrant; definitions via the unit circle.",
  "Given sin θ = 0.4 with θ obtuse, find cos θ exactly.", "cos θ = −√(1 − 0.16) = −√0.84 = −√21/5.", "high",
  ["spec:1.05a", "re:obtuse|cast|quadrant"])
g("Trig graphs and periods", "spec", "Trigonometry", ["1.05f"],
  "sin and cos period 360°, range −1 to 1; tan period 180°, asymptotes at 90° + 180°k. y = sin 2x has period 180°.",
  "State the period of y = cos(x/2) and the asymptotes of y = tan x for 0° ≤ x ≤ 360°.", "720°; x = 90° and x = 270°.", "medium",
  ["need:R-trig-graphs"])
g("Right-angled trig and Pythagoras", "gcse", "Trigonometry", ["1.05b", "3.03n"],
  "SOH CAH TOA and a² + b² = c² underlie vectors, resolving forces, circles and distance. Hypotenuse is opposite the right angle.",
  "A 13 m ladder has its foot 5 m from a wall. Find the height reached and the angle with the ground.", "12 m; cos⁻¹(5/13) = 67.4°.", "high",
  ["re:pythagoras|soh|cah|toa|hypotenuse|adjacent|opposite/"])
g("Sine and cosine rules (recall)", "booklet", "Trigonometry", ["1.05b"],
  "a/sin A = b/sin B; a² = b² + c² − 2bc cos A and cos A = (b² + c² − a²)/(2bc). Neither is in the AS booklet.",
  "Triangle with sides 5, 7, 8: find the angle opposite 7.", "cos θ = (25 + 64 − 49)/80 = 0.5, θ = 60°.", "high",
  ["need:R-sine-rule", "need:R-cosine-rule"])
g("Ambiguous case of the sine rule", "spec", "Trigonometry", ["1.05b"],
  "Finding an angle with the sine rule, sin⁻¹ gives θ but 180° − θ has the same sine; it is also valid if the angle sum stays under 180°. Check both.",
  "AB = 20, AC = 16, angle B = 45°. Find the possible values of angle C.", "sin C = 20 sin 45°/16 = 0.884: C = 62.1° or 117.9°.", "high",
  ["re:ambiguous|180 ?[−-] ?θ|two possible"])
g("Bearings", "gcse", "Trigonometry", ["1.05b"],
  "Bearings are measured clockwise from north, written with three figures (045°). Back bearing = bearing ± 180°. Draw a north line at each point.",
  "The bearing of B from A is 070°. What is the bearing of A from B?", "250°.", "high",
  ["re:bearing (of|from)|\\bbearings?\\b(?! of)"])
g("Area of a triangle ½ab sin C", "booklet", "Trigonometry", ["1.05c"],
  "Area = ½ab sin C uses two sides and the included angle. Not in the booklet.",
  "Find the area of a triangle with sides 6 and 9 enclosing 150°.", "½ × 6 × 9 × sin 150° = 13.5.", "medium",
  ["need:R-triangle-area"])
g("Identities tan = sin/cos and sin² + cos² = 1", "spec", "Trigonometry", ["1.05j"],
  "Use to convert equations into one function (e.g. 6 sin²θ + cos θ − 4 = 0 becomes a quadratic in cos θ) and in short proofs.",
  "Solve 2 sin²θ = 3 cos θ for 0° ≤ θ < 360°.", "2 − 2cos²θ = 3 cos θ ⇒ (2cos θ − 1)(cos θ + 2) = 0, cos θ = ½: θ = 60°, 300°.", "medium",
  ["need:R-trig-identities"])
g("Trig equations with multiple angles", "spec", "Trigonometry", ["1.05o"],
  "For sin kθ = c, widen the interval to k times the range, find all solutions there, then divide by k. Similarly shift for (θ − 30°).",
  "Solve tan 3θ = −1 for −180° < θ < 180°.", "3θ ∈ (−540°, 540°): 3θ = −405°, −225°, −45°, 135°, 315°, 495°, so θ = −135°, −75°, −15°, 45°, 105°, 165°.", "medium",
  ["re:(sin|cos|tan) ?[2-9]θ|(sin|cos|tan) ?[2-9]x|multiple.? (of the )?angle|θ ?[−-] ?\\d+°"])
g("Do not divide by a trig function", "themes", "Trigonometry", ["1.05o"],
  "In sin θ cos θ = ½ cos θ, factorise cos θ(sin θ − ½) = 0 rather than dividing by cos θ, or solutions where cos θ = 0 are lost.",
  "Solve sin θ cos θ = ½ cos θ for 0° ≤ θ ≤ 180°.", "cos θ = 0 or sin θ = ½: θ = 30°, 90°, 150°.", "medium",
  ["re:divid(e|ing) by (cos|sin|tan)|loses? (a |the )?(solution|root)"])
g("Degrees only at AS", "spec", "Exam technique", ["1.05f"],
  "AS Mathematics A uses degrees throughout (radians are A level). Keep the calculator in degree mode; give angles in degrees.",
  "Your calculator gives sin⁻¹(0.5) = 0.5236. What has gone wrong?", "It is in radian mode; in degrees sin⁻¹(0.5) = 30°.", "medium",
  ["re:degree mode|radian"])

# ---------------- Exponentials and logs ----------------
g("Graph of a^x", "spec", "Exponentials and logs", ["1.06a"],
  "y = a^x (a > 0) passes through (0, 1), is always positive, asymptote y = 0; increasing if a > 1, decreasing if 0 < a < 1. y = e^x has gradient 1 at (0, 1).",
  "Where does y = 3 × 0.5^x cross the y-axis, and what happens as x → ∞?", "(0, 3); y → 0 (decays towards the asymptote y = 0).", "high",
  ["spec:1.06a", "need:R-exp-graphs"])
g("Gradient of e^(kx) and why exponentials model growth", "spec", "Exponentials and logs", ["1.06b"],
  "d/dx e^(kx) = ke^(kx): the rate of change is proportional to the current amount, which is why e^(kx) suits populations, decay and interest.",
  "P = 200e^(0.03t). Find dP/dt when P = 500.", "dP/dt = 0.03P = 15.", "high",
  ["need:R-exp-derivative", "spec:1.06b"])
g("Definition of log and special values", "spec", "Exponentials and logs", ["1.06c"],
  "a = b^c ⇔ c = log_b a (for a > 0). log_a a = 1, log_a 1 = 0, log_a(a^x) = x.",
  "Find log₂ 32, log₉ 3 and log₅ 1.", "5, ½, 0.", "medium",
  ["need:R-log-definition"])
g("Graph of ln x", "spec", "Exponentials and logs", ["1.06d"],
  "y = ln x: defined only for x > 0, crosses x-axis at (1, 0), vertical asymptote x = 0, reflection of y = e^x in y = x. ln e = 1, ln 1 = 0.",
  "State the domain and the x-intercept of y = ln(x − 2).", "x > 2; (3, 0).", "high",
  ["spec:1.06d", "re:\\bln\\b.{0,30}(graph|curve|asymptote|sketch)"])
g("ln and e as inverses", "spec", "Exponentials and logs", ["1.06e"],
  "e^(ln x) = x and ln(e^x) = x. Solve e^(kx) = b by x = (ln b)/k; solve ln x = c by x = e^c.",
  "Solve 3e^(2x) = 12 exactly.", "e^(2x) = 4 ⇒ x = ½ ln 4 = ln 2.", "medium",
  ["spec:1.06e"])
g("Laws of logs incl. k = −1, ½", "spec", "Exponentials and logs", ["1.06f"],
  "log x + log y = log xy; log x − log y = log(x/y); k log x = log x^k, so −log x = log(1/x), ½ log x = log √x. Change of base is not required.",
  "Write 2 log 3 − ½ log 16 + log 2 as a single log.", "log(9 × 2/4) = log 4.5.", "medium",
  ["need:R-log-laws"])
g("Reject invalid log solutions", "spec", "Exponentials and logs", ["1.06f"],
  "log of zero or a negative number is undefined: check each root in the original equation, not the rearranged one.",
  "Solve log₂ x + log₂(x − 2) = 3.", "x(x − 2) = 8 ⇒ x = 4 or −2; reject −2, so x = 4.", "medium",
  ["re:reject|invalid|not valid|undefined"])
g("Solving a^x = b, including mixed bases", "spec", "Exponentials and logs", ["1.06g"],
  "Take logs of both sides: x log a = log b. For 2^x = 3^(2x−1), expand and collect x terms: x(log 2 − 2 log 3) = −log 3.",
  "Solve 2^x = 3^(2x − 1) to 3 s.f.", "x = log 3/(2 log 3 − log 2) = 0.730.", "medium",
  ["need:T-exp-equations"])
g("Log graphs for y = axⁿ and y = kbˣ", "spec", "Exponentials and logs", ["1.06h"],
  "y = axⁿ: log y = n log x + log a (plot log y against log x; gradient n). y = kbˣ: log y = x log b + log k (plot log y against x; gradient log b).",
  "A plot of log₁₀ y against x is a line with gradient 0.3 and intercept 0.6. Find k and b in y = kbˣ.", "k = 10^0.6 = 3.98, b = 10^0.3 = 2.00.", "high",
  ["spec:1.06h", "need:T-log-graph", "need:R-log-linear"])
g("Exponential model limitations", "spec", "Exponentials and logs", ["1.06i"],
  "Exponential growth is unbounded, so it fails long term (resources, saturation); decay models may not reach a realistic floor (room temperature). Suggest a refinement.",
  "Give one reason why P = 50e^(0.2t) is unsuitable for a rabbit population over 50 years.", "It predicts unlimited growth (about 1.1 × 10⁶ rabbits after 50 years); food and space would limit it.", "high",
  ["need:M-model-critique", "re:limitation|unrealistic|refine"])
g("Half-life and doubling time", "spec", "Exponentials and logs", ["1.06i"],
  "For N = N₀e^(−kt), half-life T satisfies e^(−kT) = ½, so k = (ln 2)/T. Doubling time for e^(kt) is (ln 2)/k.",
  "A substance has half-life 8 years. Find k in N = N₀e^(−kt).", "k = ln 2/8 = 0.0866.", "high",
  ["re:half.?life|doubl"])
g("Compound interest and percentage multipliers", "gcse", "Exponentials and logs", ["1.06i"],
  "Growth of r% per period: multiply by (1 + r/100)ⁿ; decay by (1 − r/100)ⁿ. Continuous compounding: A = Pe^(rt). Convert between them: e^k = multiplier.",
  "£500 grows at 4% per year compound. Find the value after 10 years, and k for the equivalent model 500e^(kt).", "£740.12; k = ln 1.04 = 0.0392.", "high",
  ["re:compound|interest|per cent|percent|multiplier"])
g("Exponential model: initial value and parameters", "spec", "Exponentials and logs", ["1.06i"],
  "In y = Ae^(kt), A is the value at t = 0 and k > 0 means growth. Find two parameters from two data points by dividing equations.",
  "y = Ae^(kt) with y = 20 at t = 0 and y = 50 at t = 5. Find A and k.", "A = 20; k = (ln 2.5)/5 = 0.183.", "medium",
  ["need:T-exp-modelling"])

# ---------------- Calculus ----------------
g("Derivative as gradient and rate of change", "spec", "Calculus", ["1.07a", "1.07b"],
  "dy/dx and f′(x) are the same thing: the gradient of the tangent at a general point and the rate of change of y with respect to x. Units: y-units per x-unit.",
  "V (litres) after t minutes: dV/dt = −3 at t = 2. Interpret.", "At t = 2 the volume is decreasing at 3 litres per minute.", "high",
  ["spec:1.07a", "spec:1.07b", "re:rate of change"])
g("Chord gradient tends to tangent gradient", "spec", "Calculus", ["1.07b"],
  "Gradient of chord from (a, f(a)) to (a + h, f(a + h)) is [f(a + h) − f(a)]/h; as h → 0 it tends to f′(a).",
  "Find the gradient of the chord of y = x² from x = 3 to x = 3.1, and the limit.", "(9.61 − 9)/0.1 = 6.1; tends to 6.", "high",
  ["re:chord", "need:T-first-principles"])
g("First principles for x³ and x⁴", "spec", "Calculus", ["1.07g"],
  "Booklet gives f′(x) = lim (f(x + h) − f(x))/h. Expand (x + h)³ or (x + h)⁴ (binomial), cancel, divide by h, then let h → 0 with correct limit notation.",
  "Differentiate x³ from first principles.", "[(x + h)³ − x³]/h = 3x² + 3xh + h² → 3x² as h → 0.", "medium",
  ["need:F-first-principles", "spec:1.07g"])
g("Sketching the gradient function", "spec", "Calculus", ["1.07c"],
  "Stationary points of y = f(x) give x-intercepts of y = f′(x); where f increases, f′ > 0; points of inflection give turning points of f′.",
  "f(x) has a max at x = −1 and a min at x = 3. Where does y = f′(x) cross the x-axis, and is f′ positive for x > 3?", "x = −1 and x = 3; yes, f′ > 0 for x > 3.", "high",
  ["spec:1.07c", "re:gradient function|y ?= ?f′\\(x\\)"])
g("Second derivative notation", "spec", "Calculus", ["1.07d"],
  "f″(x) and d²y/dx² mean the same: differentiate twice. Not (dy/dx)².",
  "y = 4x³ − 2√x. Find d²y/dx².", "dy/dx = 12x² − x^(−1/2); d²y/dx² = 24x + ½x^(−3/2).", "medium",
  ["spec:1.07d", "re:second derivative|d²y|f″"])
g("Second derivative as rate of change of gradient", "spec", "Calculus", ["1.07e"],
  "f″ > 0: gradient increasing (minimum, concave up); f″ < 0: maximum. If f″ = 0 the test fails: use the sign of f′ either side.",
  "y = x⁴ has dy/dx = 0 and d²y/dx² = 0 at x = 0. What is the stationary point?", "f′ changes from negative to positive, so it is a minimum.", "high",
  ["spec:1.07e", "re:f″ ?\\(.*\\) ?= ?0|inconclusive|sign of (the )?(gradient|dy/dx|f′) (either|on each) side"])
g("Increasing and decreasing functions", "spec", "Calculus", ["1.07o"],
  "Increasing where f′(x) > 0 (≥ 0 allowed in some definitions), decreasing where f′(x) < 0. To prove 'increasing for all x', show f′(x) > 0, e.g. by completing the square.",
  "Show f(x) = x³ + 3x² + 5x is increasing for all x.", "f′(x) = 3x² + 6x + 5 = 3(x + 1)² + 2 > 0 for all x.", "high",
  ["spec:1.07o", "need:R-increasing", "re:increasing|decreasing"])
g("Rewrite before differentiating", "spec", "Calculus", ["1.07i"],
  "AS has no product/quotient/chain rules: expand brackets and split fractions into powers of x first. d/dx(kxⁿ) = knxⁿ⁻¹.",
  "Differentiate (x + 2)²/√x.", "x^(3/2) + 4x^(1/2) + 4x^(−1/2) ⇒ (3/2)x^(1/2) + 2x^(−1/2) − 2x^(−3/2).", "medium",
  ["need:R-power-rule-diff"])
g("Tangents and normals", "spec", "Calculus", ["1.07m"],
  "Tangent gradient = f′(a); normal gradient = −1/f′(a). Use y − y₁ = m(x − x₁) with the point on the curve.",
  "Find the normal to y = x² − 3x at x = 2.", "f′(2) = 1, point (2, −2): normal y = −x.", "medium",
  ["need:R-tangent-normal"])
g("Optimisation setup from geometry", "gcse", "Calculus", ["1.07n"],
  "Write the quantity in one variable using GCSE area/volume formulae and the constraint, differentiate, set to zero, then justify max/min.",
  "An open box with square base x and volume 32 cm³. Find x minimising surface area.", "A = x² + 128/x, A′ = 2x − 128/x² = 0 ⇒ x = 4 cm (A″ > 0, minimum).", "high",
  ["need:T-optimisation", "re:maximi|minimi|greatest possible|least possible"])
g("Fundamental theorem of calculus", "spec", "Calculus", ["1.08a"],
  "Integration reverses differentiation: ∫f(x) dx = F(x) + c ⇔ F′(x) = f(x). Know the terms 'indefinite' (+ c) and 'definite' (limits, number).",
  "Given d/dx(x³ + 2x) = 3x² + 2, write down ∫(6x² + 4) dx.", "2x³ + 4x + c.", "high",
  ["spec:1.08a", "re:reverse of differentiation|indefinite"])
g("Constant of integration from a point", "spec", "Calculus", ["1.08b"],
  "Indefinite integrals need + c; use a given point on the curve to find c. Forgetting + c loses the method.",
  "dy/dx = 2x + 1 and the curve passes through (−1, 2). Find y.", "y = x² + x + c, 2 = 1 − 1 + c ⇒ y = x² + x + 2.", "medium",
  ["need:T-integrate"])
g("Power rule fails for x⁻¹", "spec", "Calculus", ["1.08b"],
  "∫xⁿ dx = xⁿ⁺¹/(n + 1) + c for n ≠ −1 only. At AS you will not integrate 1/x; rewrite roots and fractions as powers first.",
  "Integrate 3/x² + √x.", "−3x⁻¹ + (2/3)x^(3/2) + c.", "low",
  ["need:R-power-rule-int"])
g("Areas below the x-axis", "spec", "Calculus", ["1.08e"],
  "A definite integral gives a negative value for area below the axis. Find roots, integrate each part separately and add magnitudes.",
  "Find the total area between y = x² − 4 and the x-axis for 0 ≤ x ≤ 3.", "|∫₀² | = 16/3, ∫₂³ = 7/3: total 23/3.", "medium",
  ["need:R-definite-area", "re:below the x.?axis|negative area"])
g("Combining integrals with triangles and trapezia", "gcse", "Calculus", ["1.08e"],
  "Areas between a line and a curve: subtract integrals, or add/subtract the area of a triangle or trapezium (½(a + b)h) found by GCSE geometry.",
  "Area of a trapezium with parallel sides 3 and 7 and width 4?", "½(3 + 7)(4) = 20.", "medium",
  ["re:trapezium|area of (a )?triangle|½ ?base|½bh"])

# ---------------- Vectors ----------------
g("Vector notation and scalar/vector distinction", "spec", "Vectors", ["1.10a"],
  "Write vectors as xi + yj, column vectors, AB with an arrow, or underlined a by hand. |a| is a scalar. Don't mix forms within a line.",
  "Write 3i − 4j as a column vector and give |3i − 4j|.", "(3, −4)ᵀ; 5.", "medium",
  ["spec:1.10a", "need:R-vector-magnitude"])
g("Direction of a vector: angle convention", "spec", "Vectors", ["1.10c"],
  "Direction is the angle anticlockwise from the positive x-direction, in 0° ≤ θ < 360°. Sketch the vector to choose the quadrant after tan⁻¹.",
  "Give the direction of −2i − 2j.", "225°.", "high",
  ["spec:1.10c", "re:direction"])
g("Unit vectors", "spec", "Vectors", ["1.10e"],
  "A unit vector has magnitude 1: â = a/|a|. A vector of magnitude k in the direction of a is k a/|a|.",
  "Find a vector of magnitude 10 in the direction of 3i + 4j.", "10(3i + 4j)/5 = 6i + 8j.", "high",
  ["re:unit vector|magnitude \\d+ in the direction"])
g("Parallel vectors and collinearity", "spec", "Vectors", ["1.10e"],
  "a ∥ b if a = λb. A, B, C collinear if AB = λBC (parallel and sharing B). Equal vectors have the same magnitude and direction.",
  "Are A(1, 2), B(3, 5), C(7, 11) collinear?", "AB = 2i + 3j, BC = 4i + 6j = 2AB, and they share B, so yes.", "medium",
  ["re:parallel|collinear|scalar multiple"])
g("Displacement AB = b − a", "spec", "Vectors", ["1.10e"],
  "With position vectors a, b: AB = b − a (end minus start). Distance AB = |b − a|.",
  "A has position vector 2i − j and B has 5i + 3j. Find AB and |AB|.", "3i + 4j; 5.", "medium",
  ["need:R-vector-geometry", "spec:1.10f"])
g("Dividing a line in a ratio", "gcse", "Vectors", ["1.10d"],
  "P divides AB in the ratio m : n means AP = m/(m + n) of AB, so OP = a + m/(m + n)(b − a). GCSE ratio work.",
  "P divides AB in ratio 1 : 3 with a = 4i, b = 8j. Find OP.", "4i + ¼(−4i + 8j) = 3i + 2j.", "high",
  ["re:\\bratio\\b"])
g("Vectors for forces: resultant and equilibrium", "spec", "Forces", ["1.10g", "3.03n"],
  "Resultant force = vector sum. In equilibrium the sum is 0, so a missing force is minus the sum of the others. F = ma also works in vector form.",
  "Forces 3i + 2j, −5i + j and F act on a particle in equilibrium. Find F.", "F = 2i − 3j.", "medium",
  ["spec:1.10g", "spec:3.03n", "spec:3.03d"])

# ---------------- Statistics ----------------
g("Population, sample, census, sampling frame", "spec", "Statistics", ["2.01a"],
  "Population: everything of interest; sample: a subset; census: data from the whole population; sampling frame: list of the population members. LDS data are a census of LAs.",
  "Why is the LDS travel-to-work data a census rather than a sample?", "It records every employed person in every LA of England and Wales (2011 Census).", "high",
  ["spec:2.01a", "need:S-sampling-terms", "re:\\bcensus\\b|sampling frame"])
g("Simple random sampling procedure", "spec", "Statistics", ["2.01c"],
  "Number the population (sampling frame), use a random number generator to choose numbers, ignore repeats and out-of-range numbers until n are chosen. Each sample of size n equally likely.",
  "Describe how to take a simple random sample of 20 from 348 LAs.", "Number LAs 1–348, generate random integers 1–348, ignore repeats, take the first 20 distinct LAs.", "high",
  ["need:T-sampling-select", "re:random number|simple random"])
g("Opportunity sampling and bias", "spec", "Statistics", ["2.01c"],
  "Opportunity (convenience) sampling uses whoever is available: quick and cheap, but not random and likely biased; explain the bias in context.",
  "A student surveys people in the school library about reading habits. Name the method and a problem.", "Opportunity sampling; library users probably read more than the population.", "medium",
  ["re:opportunity|convenience"])
g("Systematic, stratified, cluster, quota", "spec", "Statistics", ["2.01d"],
  "Systematic: every kth from a list with random start. Stratified: random from each group in proportion. Cluster: randomly chosen groups. Quota: fill group quotas non-randomly. Critique, don't carry out.",
  "Population 600 men and 400 women; stratified sample of 50. How many women?", "50 × 400/1000 = 20.", "high",
  ["need:S-sampling-methods", "re:systematic|stratified|cluster|quota"])
g("Sample variability and sample size", "spec", "Statistics", ["2.01d", "2.01b"],
  "Different samples give different results; larger random samples are usually more reliable. Inferences from a sample are uncertain.",
  "Two random samples of 10 LAs give different mean ages. Is either wrong?", "No: sample results vary; a larger sample would be more reliable.", "medium",
  ["re:different samples|larger sample|sample size|more reliable"])
g("Frequency density and histogram area", "spec", "Statistics", ["2.02b"],
  "Frequency density = frequency ÷ class width; frequency ∝ area (check the scale, e.g. 1 cm² = 5 people). Unequal widths are common.",
  "A class 20 ≤ t < 35 has frequency 45. Find the frequency density.", "45/15 = 3.", "high",
  ["need:R-histogram", "re:frequency density|histogram"])
g("Estimating within a histogram class", "spec", "Statistics", ["2.02b"],
  "To estimate a count within part of a class, assume values are spread uniformly and take the proportional fraction of the area.",
  "Class 10–20 has frequency 30. Estimate how many values are between 16 and 20.", "30 × 4/10 = 12.", "medium",
  ["re:uniform(ly)? (distribut|spread)|partial class|linear interpolation"])
g("Cumulative frequency graphs", "gcse", "Statistics", ["2.02a"],
  "Plot cumulative frequency at the upper class boundary, join with a smooth curve or straight lines; read the median at n/2, quartiles at n/4 and 3n/4, and percentiles similarly.",
  "n = 80. At which cumulative frequencies do you read the median, LQ and 90th percentile?", "40, 20 and 72.", "high",
  ["re:cumulative frequency|percentile"])
g("Box plots", "gcse", "Statistics", ["2.02a"],
  "Box from LQ to UQ with median line; whiskers to the extreme non-outlier values; outliers marked separately. Compare medians and IQRs.",
  "A box plot has LQ 12, median 15, UQ 21, whiskers 5 and 33. Find the IQR and the range.", "IQR 9; range 28.", "medium",
  ["re:box.?(and.?whisker|plot)"])
g("Stem-and-leaf diagrams", "gcse", "Statistics", ["2.02a"],
  "Read using the key (e.g. 3|4 = 34); leaves are ordered, so find the median at position (n + 1)/2. Back-to-back diagrams compare two sets.",
  "A stem-and-leaf diagram holds 23 values. Which value is the median?", "The 12th value.", "medium",
  ["re:stem.?(and|&).?leaf"])
g("Class boundaries and rounding", "gcse", "Statistics", ["2.02a", "2.02b"],
  "Continuous data rounded to the nearest unit: '10–14' means 9.5 ≤ x < 14.5. Age groups like '20 to 24' mean 20 ≤ age < 25 (age at last birthday), width 5.",
  "LDS class 'Age 30 to 44': what are the class boundaries and width?", "30 ≤ age < 45, width 15 years.", "high",
  ["re:class (width|boundar)|age at last birthday|nearest (cm|mm|kg|g|whole)"])
g("Data types and choosing a diagram", "spec", "Statistics", ["2.02i"],
  "Qualitative (categorical) vs quantitative; discrete vs continuous. Bar/pie charts for categories; histograms, box plots, cumulative frequency for continuous; scatter for bivariate.",
  "Why can't a histogram show methods of travel to work?", "Method of travel is qualitative (categorical); histograms need continuous numerical data.", "high",
  ["need:S-diagram-choice", "spec:2.02i"])
g("Interpolation vs extrapolation; explanatory variable", "spec", "Statistics", ["2.02c"],
  "Explanatory (independent) variable on x-axis, response on y-axis. Predictions within the data range (interpolation) are more reliable than outside (extrapolation). Regression lines are given, not calculated.",
  "A regression line was fitted for x from 10 to 50. Is a prediction at x = 80 reliable?", "No: it is extrapolation beyond the data range.", "high",
  ["re:extrapolat|interpolat|regression line|explanatory|independent variable"])
g("Distinct sections in a scatter diagram", "spec", "Statistics", ["2.02c"],
  "Data may form separate groups (e.g. London vs non-London LAs) with different relationships; overall correlation can mislead. Identify the groups using context.",
  "A scatter of % cycling vs population shows a separate cluster of 3 high points. What might they be?", "Distinct LAs such as university cities (e.g. Cambridge, Oxford) with unusually high cycling.", "medium",
  ["re:subgroup|distinct (group|section)|two groups|cluster of"])
g("Correlation description and causation", "spec", "Statistics", ["2.02d", "2.02e"],
  "Describe correlation as positive/negative, strong/weak, in context. Correlation does not imply causation: a third factor may drive both. No calculation of r at AS.",
  "Ice-cream sales and sunburn cases correlate positively. Does one cause the other?", "No; both are likely caused by hot sunny weather.", "medium",
  ["need:S-correlation", "re:caus"])
g("Quartiles, percentiles and IQR from lists", "spec", "Statistics", ["2.02f"],
  "Order the data. Median at (n + 1)/2-th value; quartiles as medians of halves (OCR accepts sensible conventions); IQR = Q3 − Q1. Percentiles: the kth percentile has k% below.",
  "Find median and IQR of 3, 5, 7, 8, 9, 12, 15, 18.", "Median 8.5; Q1 = 6, Q3 = 13.5, IQR = 7.5.", "medium",
  ["re:interquartile|\\biqr\\b|quartile|median"])
g("Standard deviation and variance meaning", "spec", "Statistics", ["2.02f", "2.02g"],
  "sd is the root mean square deviation from the mean; variance = sd². Use Σx and Σx² summary statistics with the booklet formula.",
  "n = 10, Σx = 50, Σx² = 290. Find mean and sd.", "Mean 5; sd = √(29 − 25) = 2.", "medium",
  ["need:F-sd", "re:standard deviation|variance|σ"])
g("Calculator sd: σₙ not sₙ₋₁", "spec", "Statistics", ["2.02g"],
  "AS uses the divisor-n sd (σₓ or σₙ on calculators). Formal estimation with n − 1 is excluded, but know your calculator shows both and which symbol is which.",
  "For 2, 4, 4, 4, 5, 5, 7, 9 which is σₙ: 2 or 2.14?", "σₙ = 2 (sₙ₋₁ = 2.14).", "high",
  ["need:C-stats-mode", "re:σn|sn.?1|n ?− ?1"])
g("Grouped data mean and sd are estimates", "spec", "Statistics", ["2.02g"],
  "Use class midpoints with Σfx and Σfx²; results are estimates because exact values within classes are unknown.",
  "Groups 0–10 (f = 4), 10–20 (f = 6). Estimate the mean.", "(4 × 5 + 6 × 15)/10 = 11.", "medium",
  ["re:midpoint|grouped|estimate.{0,20}mean"])
g("Outlier rules", "spec", "Statistics", ["2.02j", "2.02h"],
  "Outlier if more than 1.5 × IQR beyond the nearer quartile, or more than 2 standard deviations from the mean. Use the rule the question gives.",
  "Q1 = 20, Q3 = 30. Is 47 an outlier by the IQR rule?", "Upper fence 30 + 15 = 45; 47 > 45, so yes.", "high",
  ["need:R-outliers", "re:outlier"])
g("Cleaning data", "spec", "Statistics", ["2.02j"],
  "Deal with missing values (e.g. '-'), impossible or erroneous entries, and outliers: remove only genuine errors; keep real extreme values but comment. State what was done.",
  "An LDS age entry shows a mean age of 4.2 for an LA. What should you do?", "It is almost certainly an error (impossible for a whole LA); exclude or correct it and say so.", "high",
  ["spec:2.02j", "re:clean|missing|error in the data|erroneous"])
g("Comparing distributions", "spec", "Statistics", ["2.02f"],
  "Compare one measure of location (median/mean) and one of spread (IQR/sd), each in context with values. Median and IQR resist outliers; mean and sd do not.",
  "Group A: median 42, IQR 10; group B: median 38, IQR 18. Compare.", "A's values are typically higher (median 42 vs 38) and less spread (IQR 10 vs 18).", "medium",
  ["re:compare|comparison", "need:R-stats-measures"])
g("Effect of adding or scaling data", "gcse", "Statistics", ["2.02f"],
  "Adding k to every value adds k to mean/median but leaves sd/IQR unchanged; multiplying by k multiplies both location and spread by k.",
  "Data have mean 12, sd 3. Each value is doubled then has 5 added. New mean and sd?", "Mean 29, sd 6.", "low",
  ["re:(add|added|increase).{0,20}(each|every) value|each value is"])

# ---------------- Probability ----------------
g("Mutually exclusive vs independent", "spec", "Probability", ["2.03a"],
  "Mutually exclusive: P(A ∩ B) = 0, P(A ∪ B) = P(A) + P(B). Independent: P(A ∩ B) = P(A)P(B). Test independence by checking the product.",
  "P(A) = 0.4, P(B) = 0.5, P(A ∩ B) = 0.2. Are A and B independent? Mutually exclusive?", "0.4 × 0.5 = 0.2: independent; not mutually exclusive (P(A ∩ B) ≠ 0).", "medium",
  ["re:mutually exclusive|independen"])
g("Addition rule and complements", "gcse", "Probability", ["2.03a"],
  "P(A ∪ B) = P(A) + P(B) − P(A ∩ B); P(A′) = 1 − P(A). 'At least one' = 1 − P(none).",
  "P(A) = 0.6, P(B) = 0.3, P(A ∩ B) = 0.1. Find P(A ∪ B) and P(neither).", "0.8 and 0.2.", "medium",
  ["need:R-prob-rules", "re:at least one|a′|complement"])
g("Tree diagrams incl. without replacement", "gcse", "Probability", ["2.03b"],
  "Multiply along branches, add between outcomes. Without replacement, the second-stage denominators drop by one.",
  "A bag has 5 red and 3 blue. Two taken without replacement. P(one of each)?", "2 × (5/8)(3/7) = 15/28.", "high",
  ["re:tree|without replacement|with replacement"])
g("Sample space diagrams", "gcse", "Probability", ["2.03b"],
  "List all equally likely outcomes in a grid (e.g. two dice: 36 outcomes) and count favourable ones.",
  "Two fair dice. P(sum = 8)?", "5/36.", "medium",
  ["re:sample space|dice|\\bdie\\b|spinner"])
g("Venn diagrams and 'given that' from tables", "gcse", "Probability", ["2.03b"],
  "Fill Venn regions from the intersection outwards. 'Given that B' restricts to B: P(A | B) = n(A ∩ B)/n(B) read from a table or Venn diagram.",
  "Of 40 students, 25 study French, 18 study Spanish, 8 both. P(French given Spanish)?", "8/18 = 4/9.", "high",
  ["re:venn|given that|two.?way table"])
g("Discrete distributions: Σp = 1", "spec", "Probability", ["2.04a"],
  "For a distribution table or formula, probabilities sum to 1; use this to find a constant k. Mean and variance of general random variables are not required.",
  "P(X = x) = kx² for x = 1, 2, 3. Find k and P(X ≥ 2).", "14k = 1, k = 1/14; P(X ≥ 2) = 13/14.", "medium",
  ["spec:2.04a"])
g("Expected frequency and relative frequency", "gcse", "Probability", ["2.04b", "2.01b"],
  "Expected number = n × p (np for binomial, given in booklet). Relative frequency from data (e.g. LDS proportions) estimates a probability; more trials give better estimates.",
  "Using an LDS proportion of 0.1 working from home, how many of 250 randomly chosen workers would you expect to work from home?", "25.", "medium",
  ["re:expected (number|frequency|value)|relative frequency|\\bnp\\b"])

# ---------------- Hypothesis testing / binomial ----------------
g("Binomial conditions vs assumptions", "spec", "Probability", ["2.04b", "2.04c"],
  "Conditions: fixed n, two outcomes, independent trials, constant p. In context, 'assumptions' are which of these may not hold (e.g. independence of friends' answers).",
  "30 people from one family are asked if they like a TV show. Which binomial condition is doubtful?", "Independence: family members are likely to influence each other.", "medium",
  ["need:S-binomial-conditions"])
g("Calculator cumulative binomial: P(X ≥ x)", "spec", "Probability", ["2.04c"],
  "Calculators give P(X ≤ x). So P(X ≥ x) = 1 − P(X ≤ x − 1); P(X < x) = P(X ≤ x − 1); P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a−1).",
  "X ~ B(20, 0.3). Find P(X ≥ 8).", "1 − P(X ≤ 7) = 0.228 (3 s.f.).", "high",
  ["need:C-binomial", "need:T-binomial-calc"])
g("Hypotheses with p defined", "spec", "Hypothesis testing", ["2.05a"],
  "H₀: p = p₀ and H₁: p < p₀, p > p₀ or p ≠ p₀, with 'p is the population proportion of …' stated in context. Never use the sample proportion in hypotheses.",
  "Write hypotheses: a coin is suspected of favouring heads.", "H₀: p = 0.5, H₁: p > 0.5, where p is the probability the coin shows heads.", "medium",
  ["need:S-hypothesis-language"])
g("Critical region and actual significance level", "spec", "Hypothesis testing", ["2.05a", "2.05c"],
  "The critical (rejection) region is the set of values with total probability ≤ α under H₀, as large as possible. The actual significance level is its exact probability (≤ α). Critical value = boundary.",
  "X ~ B(20, 0.5), H₁: p > 0.5, 5% level. Find the critical region and actual significance level.", "X ≥ 15; P(X ≥ 15) = 0.0207.", "high",
  ["need:T-critical-region", "re:critical region|rejection region|critical value|acceptance region"])
g("Two-tailed tests", "spec", "Hypothesis testing", ["2.05a"],
  "For H₁: p ≠ p₀, put α/2 in each tail: compare the tail probability of the observed value (in the direction observed) with α/2.",
  "X ~ B(25, 0.4) under H₀, 10% two-tailed test, observed x = 15. Conclusion?", "P(X ≥ 15) = 0.0344 < 0.05, so reject H₀.", "high",
  ["re:two.?tail|2.?tail|≠"])
g("Significance level = P(wrongly rejecting H₀)", "spec", "Hypothesis testing", ["2.05c"],
  "The significance level is the probability of rejecting H₀ when it is true. For discrete tests the actual probability is at most the nominal level.",
  "A 5% test has actual significance level 0.032. What does 0.032 mean?", "The probability of rejecting H₀ when it is in fact true is 0.032.", "high",
  ["spec:2.05c", "re:incorrectly reject|wrongly reject|reject.{0,20}when.{0,20}true|probability of (a )?type"])
g("p-value language", "spec", "Hypothesis testing", ["2.05a"],
  "The p-value is the probability, under H₀, of a result at least as extreme as observed. Reject H₀ if p-value < α (α/2 per tail for two-tailed).",
  "Observed x = 3 with X ~ B(30, 0.25) under H₀, H₁: p < 0.25. Find the p-value.", "P(X ≤ 3) = 0.0374.", "medium",
  ["re:p.?value"])
g("Non-definite conclusions in context", "spec", "Hypothesis testing", ["2.05a", "2.05b"],
  "Say 'There is (in)sufficient evidence at the α% level to reject H₀; it is likely/there is no evidence that …' in context. Never 'accept H₀' or claim proof.",
  "Rewrite: 'Accept H₀. The coin is fair.'", "'There is insufficient evidence at the 5% level to reject H₀; there is no evidence the coin is biased.'", "medium",
  ["need:T-hypothesis-test"])
g("Sample infers about population", "spec", "Hypothesis testing", ["2.05c"],
  "The test statistic is the number of successes in the sample; the conclusion is about the population proportion p, and the sample should be random for it to be valid.",
  "Why does a hypothesis test need a random sample?", "So the sample is representative and the binomial model (independence, constant p) is valid for inference about the population.", "medium",
  ["re:random sample|representative"])

# ---------------- Kinematics ----------------
g("SI base and derived units", "spec", "Kinematics", ["3.01a", "3.01b"],
  "Base: metre (m), second (s), kilogram (kg). Derived: velocity m s⁻¹, acceleration m s⁻², force and weight newton N = kg m s⁻². Give units with every answer.",
  "Express 1 N in base units and state the units of acceleration.", "1 N = 1 kg m s⁻²; m s⁻².", "high",
  ["spec:3.01a", "spec:3.01b", "need:R-units-si", "re:\\bunits\\b|kg m s"])
g("Unit conversions", "gcse", "Kinematics", ["3.01b"],
  "km h⁻¹ to m s⁻¹: × 1000 ÷ 3600 (÷ 3.6). g to kg ÷ 1000; cm to m ÷ 100; minutes to seconds × 60. Convert before using suvat or F = ma.",
  "Convert 72 km h⁻¹ to m s⁻¹, and 450 g to kg.", "20 m s⁻¹; 0.45 kg.", "high",
  ["re:km|mph|\\bgrams?\\b|\\d ?g\\b(?! ?=)|minutes|unit conversion|convert"])
g("Value of g and accuracy", "spec", "Kinematics", ["3.03g"],
  "Take g = 9.8 m s⁻² unless told otherwise; answers using g = 9.8 are usually given to 2 or 3 s.f. g is not a universal constant: it depends on location.",
  "Why is giving an answer as 14.7000 m inappropriate when g = 9.8 is used?", "g = 9.8 is only accurate to 2–3 s.f., so the answer should be 14.7 m (3 s.f.) or 15 m.", "high",
  ["spec:3.03g", "re:9\\.8|value of g|g = 9"])
g("Displacement vs distance, velocity vs speed", "spec", "Kinematics", ["3.02a"],
  "Displacement, velocity, acceleration are vectors (sign gives direction); distance and speed are scalars. Velocity −3 m s⁻¹ means speed 3 m s⁻¹ in the negative direction.",
  "A particle moves 5 m right then 8 m left. Displacement and distance?", "Displacement −3 m (3 m left); distance 13 m.", "high",
  ["spec:3.02a", "re:distance travelled|total distance|speed"])
g("Total distance when direction changes", "spec", "Kinematics", ["3.02a", "3.02f"],
  "Find where v = 0 inside the time interval; integrate each part separately and add magnitudes. A single integral gives displacement only.",
  "v = t² − 4 for 0 ≤ t ≤ 3. Find the total distance.", "∫₀² gives −16/3, ∫₂³ gives 7/3: distance 23/3 m.", "high",
  ["re:total distance|distance travelled|changes direction|instantaneous(ly)? at rest"])
g("Graph gradients and areas in kinematics", "spec", "Kinematics", ["3.02b", "3.02c"],
  "Gradient of displacement–time = velocity; gradient of velocity–time = acceleration; area under velocity–time = displacement (below axis negative). Use trapezium areas.",
  "A v–t graph rises from 0 to 12 m s⁻¹ in 4 s, stays 6 s, then falls to 0 in 2 s. Distance?", "24 + 72 + 12 = 108 m.", "medium",
  ["need:R-kin-graphs", "need:T-kin-graph"])
g("Deriving the suvat equations", "spec", "Kinematics", ["3.02d"],
  "Derive v = u + at by integrating constant a; s = ½(u + v)t from the trapezium area under a v–t graph; substitute one formula into another for the rest.",
  "Derive s = ut + ½at² from v = u + at and s = ½(u + v)t.", "s = ½(u + u + at)t = ut + ½at².", "high",
  ["re:derive|show that s ?= ?ut"])
g("suvat needs constant acceleration", "spec", "Kinematics", ["3.02d", "3.02f"],
  "Only use suvat when acceleration is constant; if a, v or s depends on t, use calculus: v = ds/dt, a = dv/dt, s = ∫v dt, v = ∫a dt (+ constant from initial conditions).",
  "a = 6t − 2 and v = 3 when t = 0. Find v at t = 2.", "v = 3t² − 2t + 3; at t = 2, v = 11 m s⁻¹.", "medium",
  ["need:R-kinematics-calculus", "need:T-variable-acceleration"])
g("Vertical motion under gravity", "spec", "Kinematics", ["3.02d", "3.03f"],
  "Choose a positive direction (e.g. up) and keep signs consistent: a = −9.8. At the top v = 0; time up equals time down to the same level.",
  "A ball is thrown up at 14.7 m s⁻¹. Find the greatest height and the time to return.", "h = 14.7²/(2 × 9.8) = 11.025 m (11.0 m); t = 3 s.", "medium",
  ["re:projected (vertically )?up|thrown (vertically )?up|greatest height|maximum height"])
g("Average speed", "gcse", "Kinematics", ["3.02a"],
  "Average speed = total distance ÷ total time (not the mean of the speeds).",
  "A car travels 30 km at 60 km h⁻¹ then 30 km at 30 km h⁻¹. Average speed?", "60 km in 1.5 h = 40 km h⁻¹.", "medium",
  ["re:average speed|average velocity"])
g("Compound measures: speed, density, pressure", "gcse", "Kinematics", ["3.01b"],
  "speed = distance/time, density = mass/volume, pressure = force/area; track units.",
  "A 2 cm³ object has density 8 g cm⁻³. Find its weight in newtons.", "Mass 16 g = 0.016 kg; W = 0.016 × 9.8 = 0.157 N.", "low",
  ["re:density|pressure"])

# ---------------- Forces ----------------
g("Newton's first law", "spec", "Forces", ["3.03b"],
  "A particle at rest or moving with constant velocity has zero resultant force (and vice versa). Complete diagrams with the force needed for equilibrium.",
  "A car moves at constant 20 m s⁻¹ with driving force 800 N. What is the total resistance?", "800 N (resultant force is zero).", "high",
  ["spec:3.03b", "re:constant (speed|velocity)|first law"])
g("Newton's third law and whole-system modelling", "spec", "Forces", ["3.03h"],
  "Every action has an equal and opposite reaction on the other body. Bodies with no relative motion can be treated as one particle (internal forces cancel).",
  "A person stands in a lift. The floor pushes up on the person with R. What is the reaction to R?", "The person pushes down on the floor with a force R.", "high",
  ["spec:3.03h", "re:third law|equal and opposite|whole system|single particle"])
g("Normal reaction and losing contact", "spec", "Forces", ["3.03i"],
  "On a horizontal surface at rest, R = mg only if no other vertical forces. R = 0 means contact is lost. In a lift, R − mg = ma.",
  "A 60 kg person in a lift accelerating upwards at 0.5 m s⁻². Find R.", "R = 60(9.8 + 0.5) = 618 N.", "high",
  ["spec:3.03i", "re:normal (reaction|contact)|lift|contact is lost"])
g("Smooth contact model", "spec", "Forces", ["3.03j"],
  "Smooth means no friction; only a normal force acts. A smooth pulley gives equal tension on both sides. Real surfaces have friction, so speeds are overestimated.",
  "Give one limitation of modelling a table as smooth.", "Real tables exert friction, so the model overestimates acceleration/speed.", "medium",
  ["need:M-smooth-rough", "re:\\bsmooth\\b"])
g("Friction at AS", "spec", "Forces", ["3.03r"],
  "Friction acts along the surface opposing motion or the tendency to move. At AS its size is given (as a value or vector); F = μR is A level.",
  "A 5 kg box is pulled by 30 N against friction 12 N on a horizontal floor. Find a.", "a = (30 − 12)/5 = 3.6 m s⁻².", "medium",
  ["spec:3.03r", "re:friction|rough"])
g("Weight vs mass", "spec", "Forces", ["3.03f"],
  "Mass (kg) is the amount of matter; weight W = mg (N) is a force. Never put mass on a force diagram; use mg.",
  "What is the weight of a 3.5 kg mass?", "34.3 N.", "medium",
  ["need:R-weight"])
g("Forces as 2D vectors in F = ma", "spec", "Forces", ["3.03d"],
  "Resultant F = ma componentwise: F = m(a₁i + a₂j). Magnitude of acceleration via Pythagoras; direction via tan⁻¹.",
  "A 2 kg body accelerates at (4i − 3j) m s⁻². Find the force and its magnitude.", "(8i − 6j) N; 10 N.", "medium",
  ["spec:3.03d"])
g("Connected particles: tension rules", "spec", "Forces", ["3.03k"],
  "Light string: same tension throughout; inextensible: same acceleration magnitude; smooth pulley: tension equal both sides. Write F = ma for each particle and for the whole system.",
  "Masses 5 kg and 3 kg hang either side of a smooth pulley. Find a and T.", "a = 2g/8 = 2.45 m s⁻²; T = 3(9.8 + 2.45) = 36.75 N (36.8 N).", "medium",
  ["need:T-connected-particles", "need:M-string-pulley"])
g("Force on a pulley", "spec", "Forces", ["3.03k"],
  "A string over a pulley pulls on it with tension T along each straight part; vertical strings give 2T. Include the pulley's support force only if asked.",
  "Tension 30 N in a string hanging vertically over a fixed pulley on both sides. Force on the pulley?", "60 N downwards.", "low",
  ["re:force (exerted )?on the pulley|force on (the )?peg"])
g("When a string breaks or a particle lands", "spec", "Forces", ["3.03k"],
  "After the string goes slack (particle hits floor/string breaks), tension is zero: the other particle moves freely (under gravity, or decelerates by friction), starting with the speed at that instant.",
  "After P hits the floor, Q moves upward at 4 m s⁻¹ freely. How much further does Q rise?", "4²/(2 × 9.8) = 0.816 m.", "high",
  ["re:string (breaks|becomes slack|goes slack)|hits the (ground|floor)|after .* (lands|stops)|slack"])
g("Force diagrams", "spec", "Forces", ["3.03a"],
  "Show every force on the body (weight, normal reaction, tension, friction, driving force, resistance) as labelled arrows from the body; do not include ma or forces on other bodies.",
  "List the forces on a box pulled by a rope along a rough floor.", "Weight mg, normal reaction R, tension T, friction F.", "medium",
  ["need:T-force-diagram", "spec:3.03a"])
g("Resolving in two perpendicular directions", "spec", "Forces", ["3.03n"],
  "For equilibrium in 2D, resolve horizontally and vertically (sum = 0 each). AS forces are collinear, perpendicular or given as vectors.",
  "Forces 5 N east, 3 N north and P act in equilibrium. Find |P| and its bearing.", "P = −5i − 3j: |P| = 5.83 N, bearing 239°.", "medium",
  ["need:T-equilibrium"])
g("Modelling assumption vocabulary", "themes", "Forces", ["3.03k", "3.03j"],
  "Particle: mass at a point, no rotation or air resistance. Light: negligible mass. Inextensible: does not stretch. Smooth: no friction. Rigid: no bending. State what each implies.",
  "What does modelling a string as 'inextensible' let you assume?", "Both connected particles have the same magnitude of acceleration (and speed).", "medium",
  ["need:M-particle", "need:M-air-resistance", "re:modell(ed|ing) as|assumption"])
g("Refining a mechanics model", "themes", "Forces", ["3.03j"],
  "Refinements: include air resistance, friction, size/rotation of the object, variable resistance, a pulley with mass or friction, g varying. Say how the answer would change.",
  "A dropped ball is modelled as a particle with no air resistance. Suggest a refinement and its effect on the time to fall.", "Include air resistance; the time to fall increases.", "medium",
  ["need:M-model-critique", "re:refine|improve the model"])

# ---------------- GCSE geometry & number ----------------
g("Similar shapes: area and volume factors", "gcse", "Algebra", ["1.03a"],
  "If lengths scale by k, areas scale by k² and volumes by k³. Similar triangles have equal angles and proportional sides.",
  "Two similar jugs have heights 10 cm and 15 cm. The small one holds 400 ml. Capacity of the large one?", "400 × 1.5³ = 1350 ml.", "medium",
  ["re:similar (triangle|shape)|scale factor"])
g("Area and volume formulae not given", "gcse", "Calculus", ["1.07n"],
  "Recall: trapezium ½(a + b)h, circle πr², 2πr, cylinder πr²h and 2πr² + 2πrh, prism = cross-section × length. Sphere and cone formulas are not in the AS booklet (they will be given in the question if needed).",
  "Find the total surface area of a closed cylinder with r = 3, h = 5, in terms of π.", "2π(9) + 2π(3)(5) = 48π.", "high",
  ["re:volume|surface area|cylinder|cuboid|prism|πr"])
g("Sector area and arc length in degrees", "gcse", "Trigonometry", ["1.05c"],
  "Since AS uses degrees: arc length = (θ/360) × 2πr, sector area = (θ/360) × πr². Segment = sector − ½r² sin θ.",
  "Find the area of a sector with radius 6 cm and angle 40°, and the segment area.", "Sector 4π = 12.57 cm²; segment 12.57 − 18 sin 40° = 0.996 cm².", "high",
  ["re:sector|arc|segment"])
g("Angle facts for diagrams", "gcse", "Trigonometry", ["1.05b", "3.03n"],
  "Angles on a line 180°, around a point 360°, in a triangle 180°; alternate and corresponding angles on parallel lines; isosceles base angles equal. Used for bearings and resolving.",
  "Two angles of a triangle are 47° and 68°. The third angle?", "65°.", "medium",
  ["re:alternate|angles? (in|of) a triangle|isosceles|equilateral|angle sum"])
g("Ratio and percentage calculations", "gcse", "Statistics", ["2.02a", "2.01b"],
  "Percentage change = change/original × 100; reverse percentages divide by the multiplier; share in a ratio by total parts. LDS questions compare proportions and percentage changes.",
  "An LA had 12 000 cyclists in 2001 and 15 000 in 2011. Percentage increase? If a value after a 20% rise is 360, what was it?", "25%; 300.", "high",
  ["re:percentage|per cent|proportion of|%"])
g("Rounding and significant figures", "gcse", "Exam technique", ["1.02a"],
  "Final answers to 3 s.f. unless stated or exact; carry full accuracy through working (store in memory); premature rounding loses the final A mark.",
  "Round 0.0045678 to 3 s.f. and 34 562 to 2 s.f.", "0.00457; 35 000.", "high",
  ["need:V-accuracy", "re:3 ?s\\.?f|significant figure|premature|decimal place"])
g("Upper and lower bounds", "gcse", "Statistics", ["2.02b"],
  "A value rounded to the nearest unit lies within ± half a unit: 7.3 (1 d.p.) means 7.25 ≤ x < 7.35. Same idea gives class boundaries.",
  "A length is 12 cm to the nearest cm. Give the error interval.", "11.5 ≤ L < 12.5.", "low",
  ["re:upper bound|lower bound|error interval|to the nearest"])
g("Standard form", "gcse", "Exam technique", ["1.02a"],
  "a × 10ⁿ with 1 ≤ a < 10. Write it properly, not calculator notation such as 3.2E−4.",
  "Write 0.00032 and 4.5 million in standard form.", "3.2 × 10⁻⁴; 4.5 × 10⁶.", "low",
  ["re:standard form|×10|× 10\\^|e-0"])

# ---------------- Large Data Set ----------------
g("LDS: what it contains", "lds", "Large Data Set", ["2.02a"],
  "Four census tables for England and Wales by Local Authority: Method of Travel to Work 2001 and 2011, Age Structure 2001 and 2011; 348 LAs, each with region and geography code.",
  "Name the four LDS sheets and the census years.", "Method of travel to work 2001 and 2011; age structure 2001 and 2011 (censuses of 2001 and 2011).", "high",
  ["need:L-lds-structure"])
g("LDS: geography codes and LA types", "lds", "Large Data Set", ["2.02a"],
  "E06 unitary authority, E07 non-metropolitan district, E08 metropolitan borough, E09 London borough, W06 Welsh unitary authority. 'Local Authority' covers all types. 9 English regions plus Wales.",
  "What type of LA has a code starting E09, and how many are there?", "London borough; 33 (including the City of London).", "high",
  ["re:metropolitan|unitary|london borough|e0[6-9]|type of la|la type"])
g("LDS: travel-to-work categories", "lds", "Large Data Set", ["2.02a"],
  "Method = the mode used for the longest part (by distance) of the usual journey; only people in employment. Categories: work mainly at/from home, underground/metro/light rail/tram, train, bus, taxi, motorcycle, driving, passenger, bicycle, on foot, other.",
  "A worker drives to a station then takes a long train journey. Which category?", "Train (longest part by distance).", "high",
  ["re:method of travel|travel to work|travel-to-work"])
g("LDS: national travel headline figures", "lds", "Large Data Set", ["2.02a"],
  "2011 England and Wales: driving ≈ 54%, work from home ≈ 10%, on foot ≈ 10%, bus ≈ 7%, train ≈ 5%, passenger ≈ 5%, underground/tram ≈ 4%, bicycle ≈ 3%. 2001→2011: home, train, metro up; passengers, bus, motorcycle down.",
  "Roughly what proportion drove to work in 2011, and which category fell most between 2001 and 2011 (in percentage points)?", "About 54%; car/van passenger fell most (≈ 6.3% to 5.0%).", "high",
  ["need:L-lds-reasoning", "re:driving|bus|train|cycl|bicycle|work(ing)? (mainly )?(at|from) home"])
g("LDS: London is different", "lds", "Large Data Set", ["2.02a", "2.02c"],
  "London boroughs have very high underground/train use (up to ~38% metro in Newham) and very low driving (City of London ≈ 3%, Islington ≈ 9%), and young populations (Tower Hamlets mean age 30.9).",
  "Why might London LAs form a separate group on a scatter diagram of % driving vs % train?", "London has much higher rail/underground use and much lower driving than elsewhere, so its points form a distinct cluster.", "high",
  ["re:london|underground|metro|tram"])
g("LDS: tiny and unusual LAs", "lds", "Large Data Set", ["2.02h", "2.02j"],
  "Isles of Scilly (2203 residents; 33% work from home; '-' missing value in 2001 underground) and City of London (7375 residents; 46% walk) are extreme outliers; Cambridge (29% cycle) and Oxford stand out for cycling.",
  "Which two LAs have by far the smallest populations, and why might you exclude them?", "Isles of Scilly and City of London; tiny populations make their proportions extreme/unrepresentative outliers.", "high",
  ["re:scilly|city of london|cambridge|oxford"])
g("LDS: age-structure classes", "lds", "Large Data Set", ["2.02a", "2.02b"],
  "Age at last birthday in unequal groups: 0–4, 5–7, 8–9, 10–14, 15, 16–17, 18–19, 20–24, 25–29, 30–44, 45–59, 60–64, 65–74, 75–84, 85–89, 90+. Widths vary, so use frequency density; 90+ is open-ended.",
  "Find the frequency density for the LDS class 'Age 5 to 7' with 3790 people.", "Width 3 years (5 ≤ age < 8): 3790/3 ≈ 1263 per year.", "high",
  ["re:age (structure|group|profile|class)|aged? \\d+ ?(to|–|-) ?\\d+|0 to 4"])
g("LDS: mean and median age columns", "lds", "Large Data Set", ["2.02f"],
  "Only the 2011 age sheet has mean and median age per LA (2001 omits them). Mean ages range ≈ 31 (Tower Hamlets) to ≈ 48 (West Somerset); median of LA means ≈ 40.",
  "Which LDS sheet lets you compare mean ages of LAs directly?", "The 2011 age structure sheet (2001 has no mean/median columns).", "medium",
  ["re:mean age|median age"])
g("LDS: cohort reasoning across censuses", "lds", "Large Data Set", ["2.01b", "2.02c"],
  "People aged x in 2001 are aged x + 10 in 2011 (same cohort), changed by migration and deaths. Comparisons and projections assume little migration.",
  "Which 2011 age group mainly contains the people aged 8–9 in 2001?", "18–19 (ten years older).", "high",
  ["re:cohort|same (people|group of people)|ten years (later|older)|migrat|move (in|out)"])
g("LDS: university towns and retirement areas", "lds", "Large Data Set", ["2.02c", "2.02h"],
  "University cities (Oxford, Cambridge, Nottingham, Manchester) have high 18–24 proportions (≈ 18–20%) and high cycling/walking; coastal or rural areas (Christchurch, West Somerset, North Norfolk) have ≈ 29% aged 65+.",
  "An LA has 20% of residents aged 18–24 and high cycling. Suggest a type of place.", "A university city such as Oxford or Cambridge.", "medium",
  ["re:universit|student|retire|elderly|coastal"])
g("LDS: number vs proportion", "lds", "Large Data Set", ["2.02a", "2.01b"],
  "LAs differ hugely in size (Birmingham ≈ 1.07 million vs Isles of Scilly 2203), so compare proportions to judge behaviour but numbers for demand (buses, school places).",
  "LA A has 6000 cyclists, LA B 3000. Can you say A has the higher cycling rate?", "No: need the totals in employment; compare proportions.", "high",
  ["re:proportion|number(s)? (rather than|versus|vs|not)|percentage"])
g("LDS: 2009 unitary authority mergers", "lds", "Large Data Set", ["2.02j"],
  "Several UAs (e.g. County Durham, Northumberland, Cornwall, Wiltshire, Shropshire, Cheshire East/West) were formed in 2009; their 2001 figures were summed from former districts so both censuses use the same 348 areas.",
  "Why can County Durham be compared between 2001 and 2011 even though it did not exist as a UA in 2001?", "Its former districts' 2001 data were summed to match the 2011 boundary.", "low",
  ["re:merg|amalgamat|county durham|cornwall|wiltshire"])
g("LDS: limitations of LA-level data", "lds", "Large Data Set", ["2.02j", "2.01a"],
  "Data are aggregated by LA of residence: variation within an LA is hidden, people working outside their LA are counted where they live, and the census is only every 10 years.",
  "Give one limitation of using LA totals to judge where a new railway station is needed.", "LA totals hide where within the LA people live and travel; LA boundaries don't match station catchments.", "medium",
  ["re:disadvantage|limitation|outside (the|their|those) la|within (an|the) la"])
g("LDS: no printout in the exam", "lds", "Exam technique", ["2.02a"],
  "You will not have the LDS in the exam; extracts, summaries or diagrams are given. Familiarity with contexts and typical values lets you spot errors and interpret quickly.",
  "An exam table shows 85% walking to work in a rural LA. What should you suspect?", "An error or unusual value: typical LAs have about 5–20% walking.", "medium",
  ["re:large data set|\\blds\\b"])

# ---------------- Exam technique / themes ----------------
g("Command words: find, determine, show, state", "spec", "Exam technique", ["1.01a"],
  "Find/Solve/Calculate: working may be needed but calculator allowed. Determine: full justification. Show that: every step to the given answer. Write down/State: no working required.",
  "What must you add when asked to 'determine' rather than 'find' a stationary point?", "Justification: the derivative, solving dy/dx = 0 and working for y (and nature if asked).", "medium",
  ["need:V-determine", "need:V-show-that"])
g("'Show detailed reasoning'", "spec", "Exam technique", ["1.02f"],
  "Full analytical method required: calculator solve/integral functions alone score nothing. Show the integral's antiderivative and substitution, the factorisation, or the log steps.",
  "Under DR, evaluate ∫₁³ (2x + 1) dx.", "[x² + x]₁³ = (9 + 3) − (1 + 1) = 10.", "medium",
  ["need:V-detailed-reasoning"])
g("'Hence', 'hence or otherwise', 'you may use the result'", "spec", "Exam technique", ["1.01a"],
  "'Hence' requires using the previous result; 'hence or otherwise' allows other methods; 'you may use the result' gives an unfamiliar fact you may use but need not.",
  "Part (a) shows f(x) = (x − 1)(x² + 2). Part (b) says 'Hence solve f(x) = 0'. What is expected?", "Use the factorisation: x = 1 only (x² + 2 = 0 has no real roots).", "medium",
  ["need:V-hence", "re:you may use"])
g("Proper notation, not calculator notation", "spec", "Exam technique", ["2.04c"],
  "Write P(X ≤ 4) = 0.630, ∫…dx, 2.1 × 10⁻³, not 'binomcdf(10,0.4,4)' or '2.1E−3'. Write down any expression you evaluate on the calculator and its parameters.",
  "Rewrite 'Bcd(4,10,0.4) = 0.6331' correctly.", "X ~ B(10, 0.4): P(X ≤ 4) = 0.633.", "medium",
  ["need:C-binomial", "re:calculator notation|notation"])
g("Calculator features to use", "spec", "Exam technique", ["2.02g", "2.04c"],
  "Expected features: statistics mode (mean, σ, Σx, Σx²), binomial pdf/cdf, table mode, equation solver and ANS key. Use them to check algebra, but show method.",
  "Which calculator mode quickly checks a mean and sd of a frequency table?", "Statistics mode with a frequency column (1-variable stats).", "medium",
  ["need:C-equation-solver", "need:C-stats-mode", "need:C-binomial"])
g("Exact answers", "spec", "Exam technique", ["1.02b"],
  "'Exact' means surds, fractions, π, ln or e forms, not decimals. Keep exact through working; simplify final answers even if not told to.",
  "Give the exact solution of e^(2x) = 5.", "x = ½ ln 5.", "medium",
  ["need:V-exact"])
g("Interpret in context with units", "themes", "Exam technique", ["2.05b", "1.03c"],
  "Translate answers back into the situation (OT2.3/OT3.3): say what the number means, with units and sensible rounding (e.g. whole people).",
  "A model gives n = 12.4 buses needed. What should the answer be?", "13 buses (round up: 12 would not be enough).", "medium",
  ["need:V-context"])
g("Evaluate reasonableness and accuracy", "themes", "Exam technique", ["1.06i"],
  "OT2.5: check answers against estimates and reality; comment on accuracy of data, modelling and rounding; note when a model gives impossible values (negative times, masses).",
  "A model of height h = 20t − 4.9t² is used for t = 5. Comment.", "h = −22.5, negative, so the model is not valid then (the ball has landed).", "medium",
  ["re:reasonable|sensible|realistic|valid"])
g("Unstructured multi-step problems", "themes", "Exam technique", ["1.03d"],
  "OT2.2/OT2.6: with no scaffolding, plan the route (what is needed, which results link), draw a diagram, label unknowns, and keep working legible so method marks can be awarded.",
  "First step for 'Find the area of the triangle formed by the tangent at P and the axes'?", "Find the gradient at P, form the tangent equation, then its intercepts with both axes.", "medium",
  ["re:unstructured|choose-method"])
