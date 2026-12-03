import re
R='/home/user/aslevelmathspastpapers/tools/builds/map/'
def rep(f, old, new, count=1):
    p=R+f; s=open(p).read()
    n=s.count(old)
    assert n==count, (f, old[:60], n)
    s=s.replace(old,new); open(p,'w').write(s)

# --- c00 foundations ---
rep('c00_foundations.py', "differ by a constant (from the mean value theorem). ", "differ by a constant (this is proved beyond AS, at university). ")
rep('c00_foundations.py', "'Find' or 'calculate' needs a method. ", "'Find' or 'calculate': a correct answer alone can score, but show a method, because a wrong answer with no working scores 0. ")

# --- c01 ---
rep('c01_number_proof.py', 'notes="This is the first fact that is not one of the axioms.', 'notes="This is the first fact that is not one of the basic rules of arithmetic (the agreed starting rules, called axioms).')
rep('c01_number_proof.py', '"Suppose x − 3 ≠ 0. Then x − 3 has a reciprocal. Multiply both sides by it."', '"Suppose x − 3 ≠ 0. Then x − 3 has a reciprocal 1/(x − 3): the number that multiplies x − 3 to give 1. Multiply both sides by it."')
rep('c01_number_proof.py', '("Conversely suppose ab = 0 and a ≠ 0. Then a has a reciprocal 1/a.", "F-ARITHMETIC")', '("Conversely suppose ab = 0 and a ≠ 0. Then a has a reciprocal 1/a, the number that multiplies a to give 1.", "F-ARITHMETIC")')
rep('c01_number_proof.py', '''beyond=["⚠ This needs a field (every non-zero number has a reciprocal). In arithmetic of remainders mod 6, 2 × 3 = 0 although neither is 0; for matrices AB = 0 with A, B ≠ 0 is possible. So 'factorise and set each factor to 0' is a fact about real (and complex) numbers, not about all algebra."]''',
    '''beyond=["⚠ Beyond AS, some other number systems break this rule. On a 6-hour clock (count 0, 1, 2, 3, 4, 5, then back to 0), 2 × 3 = 6 lands on 0, yet neither 2 nor 3 is 0. So the rule depends on every non-zero number having a reciprocal. Real numbers have that property, so 'factorise and set each factor to 0' is safe at AS."]''')
rep('c01_number_proof.py', '("So (−a)b is a number that adds to ab to give 0. Negatives are unique (if x + y = 0 and x + z = 0, add z to the first: y = z), so (−a)b = −(ab).", "F-ARITHMETIC")',
    '("So (−a)b is a number that adds to ab to give 0. A number has only one negative: if x + y = 0 and x + z = 0, add z to both sides of the first to get x + y + z = z; regroup as (x + z) + y = z; since x + z = 0 this is y = z. So (−a)b = −(ab).", "F-ARITHMETIC")')
rep('c01_number_proof.py', '("Cancelling a factor that can be 0 changes the domain, so state the excluded values.", "N-NUM-no-division-by-zero")',
    '("Cancelling a factor that can be 0 changes which x values the expression allows (x/x has no value at x = 0, but 1 does), so state the excluded values.", "N-NUM-no-division-by-zero")')

# --- c02 surd product ---
rep('c02_indices_surds.py', '("√a √b ≥ 0, and the only non-negative number whose square is ab is √(ab).", "F-COMPLETENESS")',
    '("√a √b ≥ 0, and only one non-negative number has square ab. If u, v ≥ 0 and u² = v², then (u − v)(u + v) = 0, so u = v, or u + v = 0 which forces u = v = 0. So √a √b = √(ab).", "N-NUM-zero-product")')

# --- c03 ---
rep('c03_algebra_quadratics.py', '("Two polynomials are equal for all x exactly when their coefficients match, so p + q = b and pq = c.", "F-EQUALITY"),',
    '("We want (x + p)(x + q) and x² + bx + c to be the same expression. The x² terms already match. Choose p and q with p + q = b and pq = c: then the x terms and the number terms match too.", "N-ALG-expand"),\n   ("Conversely, if x² + (p + q)x + pq = x² + bx + c for every x, put x = 0 to get pq = c. Put x = 1 to get 1 + (p + q) + pq = 1 + b + c, so p + q = b.", "F-EQUALITY"),')
rep('c03_algebra_quadratics.py', '("Use the linear equation to get y: the quadratic one would give extra (wrong) pairs, because squaring is not reversible.", "N-PROOF-connectives")',
    '("Use the linear equation to get y. It gives exactly one y for each x, and that pair lies on both graphs. If the other equation contains y² (a circle, say), it gives two y values for each x, and one of them may not lie on the line.", "F-EQUALITY")')

# --- c04 ---
rep('c04_polynomials_graphs.py', '[("Write f(x) = (x − a)q(x) + r.", "N-POLY-division"),',
    '[("Divide f(x) by (x − a): f(x) = (x − a) × q(x) + r. Here q(x) is the result of the division (the quotient) and r is the number left over (the remainder).", "N-POLY-division"),')
rep('c04_polynomials_graphs.py', '"As x → 0, y grows without bound; as |x| grows, y → 0 but stays positive.",',
    '"As x gets closer to 0, y grows without limit. As x gets far from 0 (either sign), y gets closer to 0 but stays positive.",')
rep('c04_polynomials_graphs.py', '"y = 400, 4, 0.0004. As x → 0, y → ∞ (asymptote x = 0); as |x| → ∞, y → 0 from above (asymptote y = 0); the curve never meets either axis."',
    '"y = 400, 4, 0.0004. As x gets closer to 0, y grows without limit, so x = 0 is an asymptote. As x gets far from 0 in either direction, y gets closer to 0 but stays positive, so y = 0 is an asymptote. The curve never meets either axis."')

# --- c06 ---
rep('c06_binomial.py', '("The b\'s commute with the a\'s, so all those products are equal and collect into ⁿCr aⁿ⁻ʳbʳ.", "F-ARITHMETIC")',
    '("The order of multiplying does not change a product, so each of those products equals aⁿ⁻ʳbʳ. There are ⁿCr of them, and they collect into ⁿCr aⁿ⁻ʳbʳ.", "F-ARITHMETIC")')
rep('c06_binomial.py', 'beyond=["⚠ For negative or fractional n (Year 2) the expansion never ends and only converges for small x (|bx/a| < 1)."]',
    'beyond=["⚠ In the second year of A level, n can also be negative or a fraction. Then the expansion never ends: it has infinitely many terms. Adding them up gives a sensible value only when x is small enough, namely when bx/a lies between −1 and 1."]')

# --- c07 title ---
rep('c07_trig.py', 'N("N-TRIG-right-triangle", "SOH CAH TOA is the unit-circle definition for acute angles",',
    'N("N-TRIG-right-triangle", "SOH CAH TOA agrees with the unit-circle definition for angles between 0° and 90°",')

# --- c08 (first principles now lives here; log definition) ---
rep('c08_exp_log.py', '("The limit of a polynomial in h as h → 0 is its value at h = 0.", "F-DERIVATIVE")',
    '("After cancelling, what is left is a polynomial in h, which has a value at h = 0. Its limit as h → 0 equals that value. (Putting h = 0 into the chord gradient before cancelling gives 0/0, which has no value.)", "F-DERIVATIVE")')
rep('c08_exp_log.py', '(it is strictly increasing or decreasing and has no gaps)', '(as x increases, aˣ always gets bigger when a > 1 and always gets smaller when 0 < a < 1, and its graph has no gaps)')
rep('c16_more.py', '("aˣ is strictly increasing (or decreasing), so equal outputs need equal inputs.", "N-EXP-function")',
    '("As x increases, aˣ always gets bigger (or, for 0 < a < 1, always smaller), so two different powers never give the same output. Equal outputs need equal inputs.", "N-EXP-function")')

# --- c10 ---
rep('c10_integration.py', 'beyond=["⚠ The theorem needs f continuous on [a, b]. ∫₋₁¹ 1/x² dx is NOT [−1/x]₋₁¹ = −2: the integrand blows up at 0 (and is positive, so a negative answer is absurd)."]',
    'beyond=["⚠ The theorem needs the graph of f to have no breaks anywhere from x = a to x = b. ∫₋₁¹ 1/x² dx is NOT [−1/x]₋₁¹ = −2. The expression being integrated, 1/x², has no value at x = 0 and grows without limit near it. It is also positive everywhere, so a negative answer is impossible."]')

# --- c11 ---
rep('c11_vectors.py', '[("Going from A to B can be done via O: AB = AO + OB = −a + b.", "F-VECTOR"),',
    '[("Going from A to B can be done via O: AB = AO + OB. AO is OA reversed, and reversing a movement changes the sign of each of its parts, so AO = −a. So AB = −a + b = b − a.", "F-VECTOR"),')

# --- c12 ---
rep('c12_sampling_data.py', '"Variance = Σ(x − x̄)²/n = Σx²/n − x̄²; standard deviation = √variance (same units as the data). OCR AS uses divisor n.",',
    '"Variance σ² = Σ(x − x̄)²/n = Σx²/n − x̄²; standard deviation σ = √variance (same units as the data). OCR AS uses divisor n.",')
rep('c12_sampling_data.py', 'beyond=["⚠ Calculators and later courses also show the n − 1 version (sx, sₙ₋₁). OCR AS uses ÷ n (σx): in P1 June 2022 8(b) only the ÷ n value 7.93 scored; 8.36 (÷ (n − 1)) did not."]',
    'beyond=["⚠ Your calculator shows two standard deviations. Use the one labelled σx, which divides by n. Ignore sx (also labelled sₙ₋₁), which divides by n − 1 and belongs to later courses. In P1 June 2022 8(b) only the ÷ n value 7.93 scored; 8.36 (÷ (n − 1)) did not."]')

# --- c13 ---
rep('c13_prob_dist_tests.py', '("With equally likely outcomes it matches intuition: of the outcomes in B, the fraction also in A equals the fraction of all outcomes in A.", "F-PROBABILITY")',
    '("Why this definition: with equally likely outcomes, P(A ∩ B)/P(B) is the fraction of B\'s outcomes that are also in A. Independence means knowing B happened does not change the chance of A, so this fraction equals P(A). Multiply both sides by P(B): P(A ∩ B) = P(A)P(B).", "F-PROBABILITY")')
rep('c13_prob_dist_tests.py', '[("Testing starts by fixing H₀, H₁ and α before the data.", "F-SIGNIFICANCE"),',
    '[("Testing starts by fixing H₀, H₁ and the significance level α (the cut-off probability, such as 5%) before the data.", "F-SIGNIFICANCE"),')

# --- c14 + c90: spell out Newton's laws ---
rep('c14_mechanics.py', '[("N2.", "F-NEWTON"),', '[("Newton\'s second law: the resultant force equals mass × acceleration.", "F-NEWTON"),')
for f in ('c14_mechanics.py',):
    p=R+f; s=open(p).read()
    names={'1':"Newton's first law",'2':"Newton's second law",'3':"Newton's third law"}
    s=re.sub(r'(?<![A-Za-z0-9-])N([123])(?![0-9A-Za-z-])', lambda m: names[m.group(1)], s)
    open(p,'w').write(s)

# --- c15 command words ---
rep('c15_lds_exam.py', "'Find' / 'calculate': show a method.", "'Find' / 'calculate': a correct answer alone can score, but show a method, because a wrong answer with no working scores 0.")

# --- U-shaped wording (∪ and ∩ are set symbols on the Map) ---
for f in ('c03_algebra_quadratics.py','c09_differentiation.py'):
    p=R+f; s=open(p).read(); s=s.replace('∪-shaped','U-shaped').replace('∩-shaped','upside-down U-shaped'); open(p,'w').write(s)

# --- c90 why entries ---
rep('c90_why.py', '''  [("Integration asks: which functions have derivative f?", "F-INTEGRAL"),
   ("Adding a constant does not change a gradient: d/dx(F + c) = F′.", "N-DIFF-power-rule"),
   ("Conversely any two answers differ by a constant (mean value theorem). So the complete answer is a family F + c, and an extra fact (a point on the curve) is needed to pick one.", "N-INT-plus-c")],''',
'''  [("Integration asks: which functions have derivative f?", "F-INTEGRAL"),
   ("Adding a constant does not change a gradient: d/dx(F + c) = F′ + 0 = F′.", "N-DIFF-sum-multiple"),
   ("Conversely, suppose G is another answer. Then D = G − F has derivative f − f = 0 at every x.", "N-DIFF-sum-multiple"),
   ("A function whose gradient is 0 at every point of an interval is constant: if D(p) ≠ D(q), the graph would have to rise or fall somewhere between p and q, and there its gradient would not be 0. ⚠ Making this exact needs the mean value theorem, proved beyond AS; at AS it is taken as given.", "F-INTEGRAL"),
   ("So G = F + c for some constant c. The complete answer is the family F + c, and one extra fact (a point on the curve) picks out c.", "F-EQUALITY")],''')
rep('c90_why.py', '''  [("Every exponential aˣ has derivative proportional to itself: d/dx(aˣ) = (gradient at 0) × aˣ.", "N-EXP-e-derivative"),
   ("e is the one base for which that constant is 1, so d/dx(eˣ) = eˣ exactly.", "F-E"),
   ("Hence e^(kx) has derivative k e^(kx), the cleanest model for 'rate proportional to amount'.", "N-EXP-rate-proportional")],
  ["N-EXP-e-derivative"])''',
'''  [("The chord gradient of y = aˣ from x to x + h is (a^(x+h) − aˣ)/h = aˣ × (aʰ − 1)/h, because a^(x+h) = aˣ × aʰ.", "N-IND-multiply"),
   ("The factor (aʰ − 1)/h does not contain x. As h → 0 it tends to the gradient of aˣ at x = 0. So the gradient of aˣ at any x is (its gradient at 0) × aˣ.", "F-DERIVATIVE"),
   ("Short chords at 0 (h = 0.0001) give gradient about 0.693 for a = 2 and about 1.099 for a = 3. For h > 0 a bigger base gives a bigger aʰ, so a bigger gradient at 0. So exactly one base between 2 and 3 gives gradient 1 at 0. ⚠ That the gradient at 0 changes without jumps as a changes is taken as given; its proof is beyond AS.", "F-COMPLETENESS"),
   ("That base is called e. Trying a = 2.718 gives (2.718^0.0001 − 1)/0.0001 ≈ 1.000, so e ≈ 2.718. With gradient 1 at 0, the gradient of eˣ at any x is 1 × eˣ = eˣ.", "F-E"),
   ("Hence e^(kx) has derivative k e^(kx), the cleanest model for 'rate proportional to amount'.", "N-EXP-rate-proportional")],
  ["F-E", "N-EXP-e-derivative"],
  chk="f=lambda a:(a**0.0001-1)/0.0001\\nassert abs(f(2)-0.693)<0.001 and abs(f(3)-1.099)<0.001 and abs(f(2.718)-1)<0.0005 and f(2)<1<f(3)")''')
rep('c90_why.py', '("N2: mg = ma, and m cancels, so a = g whatever the mass (if air resistance is ignored).", "F-NEWTON")',
    '("Newton\'s second law says resultant force = mass × acceleration, so mg = ma. Divide by m: a = g whatever the mass (if air resistance is ignored).", "F-NEWTON")')
rep('c90_why.py', '''  [("Partly a definition: the newton is DEFINED as the force that gives 1 kg an acceleration of 1 m s⁻². Masses are compared by their accelerations under the same force.", "F-SI"),
   ("Partly empirical (found by experiment). Forces defined this way add as vectors. Two identical springs stretched by the same amount and pulling together give twice the acceleration of one. The same rule works for every body.", "F-NEWTON"),''',
'''  [("Definition: the newton is DEFINED as the force that gives 1 kg an acceleration of 1 m s⁻². Mass is DEFINED by comparison: if the same force gives an object half the acceleration it gives 1 kg, that object has mass 2 kg.", "F-SI"),
   ("Experiment: forces measured this way add as vectors. Two identical springs, stretched the same amount and pulling together, give twice the acceleration of one. The same rule works for every body.", "F-NEWTON"),''')

# --- c91 idea ---
rep('c91_ideas.py', '"From P ≥ 0, P(S) = 1 and additivity come the complement rule, the addition rule, ΣP = 1 for distributions and the bound P ≤ 1."',
    '"From the three axioms (every probability is at least 0; the probability that some outcome happens is 1; probabilities of events that cannot happen together add) come the complement rule P(not A) = 1 − P(A), the addition rule, the probabilities in a distribution adding to 1, and the fact that no probability is above 1."')
print('src ok')
