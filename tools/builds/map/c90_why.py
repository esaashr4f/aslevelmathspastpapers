"""'Why is it like that?' — proofs for rules that look arbitrary. Each step names the rule that justifies it."""
from lib import W

W("WHY-zero-power", "Why is a⁰ = 1 and not 0?",
  [("Powers with whole indices satisfy aᵐ × aⁿ = aᵐ⁺ⁿ, proved by counting factors.", "N-IND-multiply"),
   ("a⁰ has no 'counting' meaning, so we must choose it. If we want the law to survive, a³ × a⁰ = a³.", "F-POWER"),
   ("Dividing by a³ (a ≠ 0) forces a⁰ = 1. Choosing 0 would make a³ × a⁰ = 0 ≠ a³ and break the law.", "N-IND-zero"),
   ("Pattern check with 2: 2³ = 8, 2² = 4, 2¹ = 2 — each step divides by 2 — so the next is 2⁰ = 1, then 2⁻¹ = 1/2.", "N-IND-negative")],
  ["N-IND-zero"], chk="assert 2**0==1 and sp.Rational(2)**-1==sp.Rational(1,2)")

W("WHY-neg-neg", "Why is a negative times a negative positive?",
  [("Keep the distributive law a(b + c) = ab + ac for all numbers, including negatives.", "F-ARITHMETIC"),
   ("(−1)(1 + (−1)) = (−1) × 0 = 0.", "N-NUM-times-zero"),
   ("Expanding: (−1)(1) + (−1)(−1) = 0, so −1 + (−1)(−1) = 0.", "F-ARITHMETIC"),
   ("The only number that adds to −1 to give 0 is 1, so (−1)(−1) = 1. Any other choice destroys the distributive law.", "N-NUM-neg-times-neg")],
  ["N-NUM-neg-times-neg"], chk="assert (-1)*(-1)==1")

W("WHY-no-div-zero", "Why can't we divide by zero — why not say 1/0 = ∞?",
  [("Dividing by b means multiplying by the number 1/b with b × (1/b) = 1.", "F-ARITHMETIC"),
   ("But 0 × anything = 0, never 1.", "N-NUM-times-zero"),
   ("So no real number can be 1/0. If we invent a symbol ∞ with 0 × ∞ = 1, then 2 = 2 × (0 × ∞) = (2 × 0) × ∞ = 0 × ∞ = 1: arithmetic collapses.", "N-NUM-no-division-by-zero")],
  ["N-NUM-no-division-by-zero"])

W("WHY-ln-positive", "Why does ln x (or log x) need x > 0?",
  [("ln x is defined as the power y with eʸ = x.", "N-LOG-definition"),
   ("eʸ is positive for every real y (positive numbers, their roots and reciprocals stay positive).", "N-EXP-function"),
   ("So for x ≤ 0 there is no y at all: ln 0 and ln(−2) are not defined.", "N-LOG-domain")],
  ["N-LOG-domain"])

W("WHY-plus-360", "Why do trig equations have extra solutions at +360° (and 180° − α)?",
  [("sin θ is the height of a point on the unit circle at angle θ.", "F-UNITCIRCLE"),
   ("Turning one more full revolution returns to the same point, so sin(θ + 360°) = sin θ.", "N-TRIG-period"),
   ("A horizontal line at height k meets the circle at two points, at θ and at 180° − θ (mirror images in the y-axis).", "N-TRIG-symmetry"),
   ("So sin x = k has two solutions per turn, repeated every 360°: infinitely many in all, and the interval in the question picks out finitely many.", "N-TRIG-solve-basic")],
  ["N-TRIG-period", "N-TRIG-symmetry"])

W("WHY-plus-c", "Why does an indefinite integral need + c?",
  [("Integration asks: which functions have derivative f?", "F-INTEGRAL"),
   ("Adding a constant does not change a gradient: d/dx(F + c) = F′ + 0 = F′.", "N-DIFF-sum-multiple"),
   ("Conversely, suppose G is another answer. Then D = G − F has derivative f − f = 0 at every x.", "N-DIFF-sum-multiple"),
   ("A function whose gradient is 0 at every point of an interval is constant: if D(p) ≠ D(q), the graph would have to rise or fall somewhere between p and q, and there its gradient would not be 0. ⚠ Making this exact needs the mean value theorem, proved beyond AS; at AS it is taken as given.", "F-INTEGRAL"),
   ("So G = F + c for some constant c. The complete answer is the family F + c, and one extra fact (a point on the curve) picks out c.", "F-EQUALITY")],
  ["N-INT-plus-c"])

W("WHY-prob-le-1", "Why can a probability never exceed 1?",
  [("Axioms: P(A) ≥ 0 for every event, and P(S) = 1.", "F-PROBABILITY"),
   ("A and 'not A' are mutually exclusive and make up S, so P(A) + P(A′) = 1.", "N-PROB-bounds-complement"),
   ("P(A′) ≥ 0, so P(A) = 1 − P(A′) ≤ 1.", "F-ORDER")],
  ["N-PROB-bounds-complement"])

W("WHY-fma-definition", "Is F = ma a law of nature or a definition?",
  [("Definition: the newton is DEFINED as the force that gives 1 kg an acceleration of 1 m s⁻². Mass is DEFINED by comparison: if the same force gives an object half the acceleration it gives 1 kg, that object has mass 2 kg.", "F-SI"),
   ("Experiment: forces measured this way add as vectors. Two identical springs, stretched the same amount and pulling together, give twice the acceleration of one. The same rule works for every body.", "F-NEWTON"),
   ("The real content is that the resultant of ALL forces fixes the acceleration. Also, forces come from identifiable sources (weight, tension, contact). This is what makes problems solvable.", "N-FORCE-n2")],
  ["N-FORCE-n2"])

W("WHY-x2-nonneg", "Why is a square never negative?",
  [("If x > 0, then x × x > 0 (multiplying a positive by a positive).", "F-ORDER"),
   ("If x < 0, then x² = (−x)² and −x > 0.", "N-NUM-neg-times-neg"),
   ("So x² ≥ 0 always, with equality only at x = 0. This single fact powers the discriminant, completing the square and 'show it is always positive'.", "N-NUM-square-nonneg")],
  ["N-NUM-square-nonneg"])

W("WHY-ineq-flip", "Why does multiplying an inequality by a negative flip it?",
  [("3 < 5. Multiply both by −1: −3 and −5. On the number line −3 is to the right of −5, so −3 > −5.", "F-ORDER"),
   ("In general, from a < b subtract a and b from both sides: −b < −a.", "F-ORDER"),
   ("Multiplying by −c (c > 0) is multiplying by c then by −1, so the order reverses.", "N-NUM-inequality-flip")],
  ["N-NUM-inequality-flip"], chk="assert -3>-5")

W("WHY-negative-index", "Why is a⁻ⁿ = 1/aⁿ?",
  [("To keep aᵐ × aⁿ = aᵐ⁺ⁿ for all integers, a⁻ⁿ × aⁿ must equal a⁰.", "N-IND-multiply"),
   ("a⁰ = 1.", "N-IND-zero"),
   ("So a⁻ⁿ is the reciprocal of aⁿ.", "N-IND-negative")],
  ["N-IND-negative"])

W("WHY-half-power-root", "Why is a^(1/2) the square root?",
  [("Keep (aᵐ)ⁿ = aᵐⁿ: (a^(1/2))² = a¹ = a.", "N-IND-power-of-power"),
   ("So a^(1/2) must be a number whose square is a: a square root. We choose the positive one so that the value is unique.", "N-IND-fractional")],
  ["N-IND-fractional"])

W("WHY-zero-factorial", "Why is 0! = 1?",
  [("n! = n × (n − 1)! for n ≥ 2 follows from the counting definition.", "N-BIN-factorial"),
   ("Putting n = 1 forces 1! = 1 × 0!, so 0! = 1 if the rule is to hold.", "F-EQUALITY"),
   ("It also makes ⁿC₀ = n!/(0! n!) = 1, the correct count of ways to choose nothing.", "N-BIN-nCr")],
  ["N-BIN-factorial"])

W("WHY-perp-minus-one", "Why do perpendicular gradients multiply to −1?",
  [("A line of gradient m contains the step 'across 1, up m'.", "N-COORD-gradient"),
   ("Rotating that right-angled triangle by 90° swaps its legs and changes one sign: 'across −m, up 1'.", "F-EUCLID"),
   ("Gradient 1/(−m), and m × (−1/m) = −1.", "N-COORD-perpendicular")],
  ["N-COORD-perpendicular"])

W("WHY-sin-squared", "Why is sin²θ + cos²θ exactly 1 for every angle?",
  [("cos θ and sin θ are the coordinates of a point on the circle of radius 1 about the origin.", "F-UNITCIRCLE"),
   ("Every point (x, y) on that circle satisfies x² + y² = 1 (Pythagoras).", "N-CIRC-equation"),
   ("So it is not a coincidence of the triangle: it is the equation of the circle the functions are defined on.", "N-TRIG-pythagorean")],
  ["N-TRIG-pythagorean"])

W("WHY-n-minus-one-excluded", "Why does ∫xⁿ dx = xⁿ⁺¹/(n + 1) fail for n = −1?",
  [("The formula divides by n + 1, which is 0 when n = −1.", "N-NUM-no-division-by-zero"),
   ("No power of x has derivative x⁻¹: d/dx(xᵏ) = kxᵏ⁻¹ would need k = 0, but then the derivative is 0.", "N-DIFF-power-rule"),
   ("⚠ The antiderivative is a new function, ln|x| (Year 2) — the logarithm appears precisely to fill this gap.", "N-INT-power-rule")],
  ["N-INT-power-rule"])

W("WHY-e-special", "What is special about e?",
  [("The chord gradient of y = aˣ from x to x + h is (a^(x+h) − aˣ)/h = aˣ × (aʰ − 1)/h, because a^(x+h) = aˣ × aʰ.", "N-IND-multiply"),
   ("The factor (aʰ − 1)/h does not contain x. As h → 0 it tends to the gradient of aˣ at x = 0. So the gradient of aˣ at any x is (its gradient at 0) × aˣ.", "F-DERIVATIVE"),
   ("Short chords at 0 (h = 0.0001) give gradient about 0.693 for a = 2 and about 1.099 for a = 3. For h > 0 a bigger base gives a bigger aʰ, so a bigger gradient at 0. So exactly one base between 2 and 3 gives gradient 1 at 0. ⚠ That the gradient at 0 changes without jumps as a changes is taken as given; its proof is beyond AS.", "F-COMPLETENESS"),
   ("That base is called e. Trying a = 2.718 gives (2.718^0.0001 − 1)/0.0001 ≈ 1.000, so e ≈ 2.718. With gradient 1 at 0, the gradient of eˣ at any x is 1 × eˣ = eˣ.", "F-E"),
   ("Hence e^(kx) has derivative k e^(kx), the cleanest model for 'rate proportional to amount'.", "N-EXP-rate-proportional")],
  ["F-E", "N-EXP-e-derivative"],
  chk="f=lambda a:(a**0.0001-1)/0.0001\nassert abs(f(2)-0.693)<0.001 and abs(f(3)-1.099)<0.001 and abs(f(2.718)-1)<0.0005 and f(2)<1<f(3)")

W("WHY-histogram-area", "Why do histograms use area, not height?",
  [("If classes have different widths, a wide class can collect many values only because it is wide.", "F-DATA"),
   ("Using height = frequency/width (density) makes area = frequency, so the eye compares amounts fairly.", "N-DATA-histogram")],
  ["N-DATA-histogram"])

W("WHY-never-accept-h0", "Why do we say 'do not reject H₀' instead of 'accept H₀'?",
  [("The test calculates how unlikely the data would be IF H₀ were true.", "F-SIGNIFICANCE"),
   ("A result that is not unusual under H₀ is also not unusual under values of p close to p₀, so it cannot single out p₀.", "N-HT-p-value-test"),
   ("So failing to reject means only 'insufficient evidence against H₀', hence the tentative wording.", "N-HT-conclusion")],
  ["N-HT-conclusion"])

W("WHY-area-under-vt", "Why is the area under a velocity–time graph the displacement?",
  [("v = ds/dt, so s is an antiderivative of v.", "N-KIN-calculus"),
   ("The fundamental theorem says ∫ v dt from t₁ to t₂ = s(t₂) − s(t₁): the change in displacement.", "F-INTEGRAL"),
   ("For constant velocity this is the rectangle 'speed × time'; the theorem extends it to changing velocity.", "N-KIN-graphs")],
  ["N-KIN-graphs"])

W("WHY-sqrt-sum", "Why is √(a + b) not √a + √b?",
  [("√a √b = √(ab) because powers spread over products.", "N-SURD-product"),
   ("Powers do not spread over sums: (√a + √b)² = a + b + 2√(ab), which is bigger than a + b when a, b > 0.", "N-ALG-expand"),
   ("Counter-example: √9 + √16 = 7 but √25 = 5.", "N-PROOF-counterexample")],
  ["N-SURD-product"], chk="assert sp.sqrt(9)+sp.sqrt(16)==7 and sp.sqrt(25)==5")

W("WHY-g-same", "Why do heavy and light objects fall with the same acceleration?",
  [("Weight is proportional to mass: W = mg.", "N-FORCE-weight"),
   ("Newton's second law says resultant force = mass × acceleration, so mg = ma. Divide by m: a = g whatever the mass (if air resistance is ignored).", "F-NEWTON"),
   ("Air resistance does not scale with mass, which is why a feather falls slowly in air but not in a vacuum.", "F-MODEL")],
  ["N-FORCE-weight"])
