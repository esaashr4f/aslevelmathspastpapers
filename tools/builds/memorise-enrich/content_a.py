from common import *

# ---------------- PROOF ----------------
E('proof-forms', [
  "Definition: an integer m is even if m = 2n for some integer n.",
  "Established result (division by 2): every integer leaves remainder 0 or 1 when divided by 2. So an integer that is not even is 2n + 1 for some integer n.",
  "Definition: consecutive integers differ by 1, so starting from n they are n, n + 1, n + 2.",
  "Adding 1 to an odd number gives an even one, so the next odd number is 2 more: 2n + 1, 2n + 3.",
  "Two numbers that are not stated to be related need different letters (2m and 2n). Writing both as 2n forces them to be equal, so the proof covers only that special case.",
], None,
  "Show that the sum of any two consecutive odd numbers is a multiple of 4.",
  "Let the numbers be 2n + 1 and 2n + 3, n an integer. Sum = 4n + 4 = 4(n + 1). n + 1 is an integer, so the sum is a multiple of 4.",
  lambda: same((2*n+1)+(2*n+3), 4*(n+1)))

E('proof-mod3', [
  "Established result (division algorithm): for any integer n and positive integer d there are unique integers k and r with n = dk + r and 0 ≤ r < d. Here r is the remainder.",
  "With d = 3 the remainder r can only be 0, 1 or 2, so n = 3k, 3k + 1 or 3k + 2.",
  "'Unique' means no integer is in two cases. 'There are' means every integer is in some case, including 0 and negatives: −1 = 3(−1) + 2.",
  "So the three cases form a complete list, which is exactly what a proof by exhaustion needs.",
], None,
  "Prove that the square of any integer leaves remainder 0 or 1 when divided by 3 (never 2).",
  "(3k)² = 3(3k²), remainder 0. (3k + 1)² = 3(3k² + 2k) + 1, remainder 1. (3k + 2)² = 9k² + 12k + 4 = 3(3k² + 4k + 1) + 1, remainder 1. These cases cover every integer, so the remainder is never 2.",
  lambda: same((3*k)**2, 3*(3*k**2)) and same((3*k+1)**2, 3*(3*k**2+2*k)+1) and same((3*k+2)**2, 3*(3*k**2+4*k+1)+1)
          and all((m*m) % 3 in (0, 1) for m in range(-50, 51)))

E('proof-exhaustion', [
  "Definition: 'P(n) is true for all n in a set S' means P holds for every single member of S.",
  "Split S into cases whose union is all of S. Every member of S lies in at least one case.",
  "So if P is proved in each case, P is proved for every member of S.",
  "If a case is missing, the members in it are never checked, so nothing has been shown about them.",
  "The final sentence states step 3 explicitly: the cases cover S, so the result holds for all of S. Without it the logical link is left unsaid.",
], None,
  "A student 'proves' that n³ − n is even by checking n = 1, 2, 3, 4. Explain why this is not a proof, then give a proof by exhaustion with two cases.",
  "Four values do not cover all integers. Case n even, n = 2k: n³ − n = 2k(4k² − 1), even. Case n odd, n = 2k + 1: n³ − n = (2k + 1)(2k)(2k + 2), even. Every integer is even or odd, so n³ − n is even for all integers n.",
  lambda: same((2*k)**3-2*k, 2*k*(4*k**2-1)) and same((2*k+1)**3-(2*k+1), (2*k+1)*(2*k)*(2*k+2)) and all((m**3-m) % 2 == 0 for m in range(-100, 101)))

E('proof-counter', [
  "Definition: the claim 'for all x, if P(x) then Q(x)' is false exactly when there is at least one x for which P(x) is true and Q(x) is false.",
  "So a single such x is enough to make the claim false: a counter-example.",
  "Examples where the claim works only show it holds for those values. An untested value could still fail, so examples never prove a 'for all' claim.",
  "Showing the working proves that your value really does satisfy the condition and really does fail the conclusion.",
], None,
  "Disprove the claim 'n² + n + 41 is prime for every positive integer n'. (It is prime for n = 1 to 39, which shows why examples are not proof.)",
  "n = 40 gives 1600 + 40 + 41 = 1681 = 41 × 41, which is not prime. So the claim is false.",
  lambda: (40**2+40+41) == 41*41 and all(sp.isprime(m*m+m+41) for m in range(1, 40)) and not sp.isprime(1681))

E('logic-arrows', [
  "Definition: P ⇒ Q means 'whenever P is true, Q is true'.",
  "P ⇐ Q is the same statement as Q ⇒ P: the arrow points from the condition to what follows.",
  "Definition: P ⇔ Q means both P ⇒ Q and Q ⇒ P are true.",
  "A statement and its converse are separate claims. x = 3 ⇒ x² = 9 is true, but x² = 9 ⇒ x = 3 is false (x = −3), so only x² = 9 ⇐ x = 3 holds.",
], None,
  "For real x, insert the strongest correct symbol (⇒, ⇐ or ⇔): (a) x³ = 8 __ x = 2; (b) x > 2 __ x² > 4.",
  "(a) ⇔: x³ − 8 = (x − 2)(x² + 2x + 4) and x² + 2x + 4 = (x + 1)² + 3 > 0, so x = 2 is the only real solution. (b) ⇒ only: if x > 2 then x² > 4, but x = −3 gives x² = 9 > 4 without x > 2.",
  lambda: sp.solve(sp.Eq(x**3, 8), x) == [2] and same(x**3-8, (x-2)*(x**2+2*x+4)) and (-3)**2 > 4)

E('number-sets', [
  "Definition: a rational number can be written p/q with p, q integers and q ≠ 0 (division by zero is undefined). An irrational number is a real number that cannot.",
  "Established result: √2 is irrational. If √2 = p/q in lowest terms, then p² = 2q², so p is even; writing p = 2r gives q² = 2r², so q is even too: a contradiction with 'lowest terms'.",
  "Definition: a prime is a positive integer with exactly two positive factors, 1 and itself.",
  "1 has only one positive factor, so it is not prime. The definition is chosen this way so that every integer above 1 has only one prime factorisation (Fundamental Theorem of Arithmetic): if 1 were prime, 6 = 2 × 3 = 1 × 2 × 3 would be two factorisations.",
], "⚠ 'Prime' here means a positive integer. In more advanced algebra (rings), prime elements are defined for other number systems, and −2 counts as a prime element of the integers.",
  "Decide, with a reason, whether each is rational: (a) 0.142857142857… (b) √2 × √8 (c) √2 + √8.",
  "(a) Rational: 0.142857 repeating = 142857/999999 = 1/7. (b) Rational: √2 × √8 = √16 = 4. (c) Irrational: √2 + √8 = 3√2; if 3√2 = p/q then √2 = p/(3q) would be rational, a contradiction.",
  lambda: Fr(142857, 999999) == Fr(1, 7) and sp.sqrt(2)*sp.sqrt(8) == 4 and sp.simplify(sp.sqrt(2)+sp.sqrt(8)-3*sp.sqrt(2)) == 0)

E('identity', [
  "Definition: A ≡ B means A and B are equal for every allowed value of the variable. An equation A = B asks which values make them equal.",
  "To prove an identity you may not start by assuming it (that is circular). Transform one side, using steps that are true for all values, until it becomes the other side.",
  "Checking a few values does not prove an identity, but one value where the two sides differ disproves it.",
  "Established result: two polynomials of degree at most n that agree at n + 1 different values are identical. This is why comparing coefficients is valid for identities.",
], None,
  "Is (x + 3)² ≡ x² + 9? Find every x for which (x + 3)² = x² + 9.",
  "Not an identity: (x + 3)² − (x² + 9) = 6x, which is not 0 for all x. The equation holds only when 6x = 0, so x = 0.",
  lambda: same((x+3)**2-(x**2+9), 6*x) and sp.solve(sp.Eq((x+3)**2, x**2+9), x) == [0])

E('square-nonneg', [
  "Established result (sign rules): positive × positive and negative × negative are both positive.",
  "So for any real t ≠ 0, t² = t × t > 0, and 0² = 0. Hence t² ≥ 0 for every real t.",
  "Put t = x + p: (x + p)² ≥ 0 for all real x.",
  "Add q > 0: (x + p)² + q ≥ q > 0.",
  "So completing the square proves positivity: it writes a quadratic as (a square) + (a constant), and the constant is the least value.",
], "⚠ True only for real numbers. For complex numbers (A-level Further Maths) i² = −1, and complex numbers cannot be ordered, so 'a square is never negative' has no meaning there.",
  "Prove that x² − 6x + 10 > 0 for all real x, and state its least value and where it occurs.",
  "x² − 6x + 10 = (x − 3)² + 1. (x − 3)² ≥ 0, so the expression is ≥ 1 > 0. Least value 1, at x = 3.",
  lambda: same(x**2-6*x+10, (x-3)**2+1))

E('flawed-argument', [
  "Dividing both sides by E is valid only if E ≠ 0, because division by zero is undefined. If E = 0 at a solution, that solution is lost.",
  "Squaring: a = b ⇒ a² = b² is true, but a² = b² ⇒ a = b is false (a = −b also works). So squaring can add false solutions, which must be checked in the original.",
  "Definition: √(t²) = |t|, not t. So t² = c gives t = ±√c; keeping only + loses a root.",
  "Reversing an implication: P ⇒ Q does not give Q ⇒ P (see the logic arrows card).",
], None,
  "Solve √(x + 2) = x. A student squares, gets x² − x − 2 = 0 and answers x = 2 or x = −1. Find the error.",
  "Squaring can add solutions. Check in the original: x = 2 gives √4 = 2 ✓; x = −1 gives √1 = 1 ≠ −1 ✗. So the only solution is x = 2.",
  lambda: set(sp.solve(sp.Eq(sp.sqrt(x+2), x), x)) == {2})

# ---------------- ALGEBRA ----------------
E('ind-laws', [
  "Definition: for a positive integer m, aᵐ = a × a × … × a (m factors).",
  "aᵐ × aⁿ is m factors followed by n more: m + n factors, so aᵐ⁺ⁿ.",
  "aᵐ ÷ aⁿ (m > n, a ≠ 0): n factors cancel, leaving m − n, so aᵐ⁻ⁿ.",
  "(aᵐ)ⁿ is n groups of m factors: mn factors, so aᵐⁿ.",
  "Zero, negative and fractional powers are then defined so that these three laws stay true (see the next two cards).",
], "⚠ For non-integer powers the laws need a > 0. With a negative base they can fail: ((−1)²)^(1/2) = 1, but (−1)^(2 × 1/2) = −1.",
  "Without a calculator, show that 4^(x + 1) × 8ˣ ÷ 2^(3x) = 2^(2x + 2).",
  "Write each as a power of 2: 4^(x + 1) = 2^(2x + 2) and 8ˣ = 2^(3x). Then 2^(2x + 2) × 2^(3x) ÷ 2^(3x) = 2^(2x + 2 + 3x − 3x) = 2^(2x + 2).",
  lambda: all(eq(4**(v+1)*8**v/2**(3*v), 2**(2*v+2), 1e-6) for v in (-1.5, 0, 0.3, 2, 3.7)))

E('ind-zero-neg', [
  "Premise (established, previous card): aᵐ ÷ aⁿ = aᵐ⁻ⁿ when m > n.",
  "Definition chosen to keep that law true when m = n: aⁿ ÷ aⁿ = 1, and the law would give a⁰. So define a⁰ = 1 (a ≠ 0, because we divided by aⁿ).",
  "Similarly a⁰ ÷ aⁿ = 1/aⁿ, and the law would give a⁻ⁿ. So define a⁻ⁿ = 1/aⁿ.",
  "These are definitions, not discoveries: they are the only values that keep the index laws working for all integer powers.",
], "⚠ 0⁰ is left undefined here (a ≠ 0). In combinatorics and series (for example the binomial theorem at x = 0) the convention 0⁰ = 1 is used.",
  "Continue the pattern 2³ = 8, 2² = 4, 2¹ = 2 (each step divides by 2) to find 2⁰, 2⁻¹ and 2⁻². Then write 3/(4x⁻²) in the form kxⁿ.",
  "2⁰ = 1, 2⁻¹ = 1/2, 2⁻² = 1/4. 3/(4x⁻²) = (3/4) × 1/x⁻² = (3/4)x², so k = 3/4, n = 2.",
  lambda: 2**0 == 1 and Fr(2)**-1 == Fr(1, 2) and Fr(2)**-2 == Fr(1, 4) and same(3/(4*x**-2), sp.Rational(3, 4)*x**2))

E('ind-frac', [
  "Premise: keep the law (aᵐ)ⁿ = aᵐⁿ for fractional powers too.",
  "Then (a^(1/n))ⁿ = a¹ = a, so a^(1/n) must be a number whose nth power is a. Definition: a^(1/n) = ⁿ√a (the positive root when a > 0).",
  "So a^(m/n) = (a^(1/n))ᵐ = (ⁿ√a)ᵐ, and also a^(m/n) = (aᵐ)^(1/n) = ⁿ√(aᵐ).",
  "Example: 8^(2/3) = (∛8)² = 2² = 4. Taking the root first keeps the numbers small (∛64 gives the same 4).",
], "⚠ For a < 0, fractional powers are not well defined over the reals: (−8)^(1/3) = −2, but writing 1/3 as 2/6 gives ⁶√((−8)²) = 2. Beyond AS, a^(m/n) is used only with a > 0; complex powers are multi-valued.",
  "Without a calculator, find 27^(−2/3), and show that (16x⁴)^(3/4) = 8x³ for x > 0.",
  "27^(−2/3) = 1/(∛27)² = 1/3² = 1/9. (16x⁴)^(3/4) = 16^(3/4) × x^(4 × 3/4) = (⁴√16)³ x³ = 2³x³ = 8x³.",
  lambda: sp.Integer(27)**sp.Rational(-2, 3) == sp.Rational(1, 9) and all(eq((16*v**4)**0.75, 8*v**3, 1e-9) for v in (0.5, 1, 2.3)))

E('surd-rules', [
  "Definition: for a ≥ 0, √a is the non-negative number whose square is a.",
  "(√a × √b)² = (√a)² × (√b)² = ab, and √a × √b ≥ 0.",
  "So √a × √b is the non-negative number whose square is ab, which is √(ab) by definition. The same argument gives √(a/b) = √a/√b for b > 0.",
  "√a × √a = (√a)² = a, straight from the definition.",
  "√(a + b) ≠ √a + √b: squaring the right side gives a + b + 2√(ab), which is bigger than a + b unless a or b is 0.",
], "⚠ Needs a, b ≥ 0. With negative numbers (complex numbers, A-level Further Maths) √(ab) = √a√b fails: √(−1) × √(−1) = i² = −1, but √((−1)(−1)) = √1 = 1.",
  "Without a calculator, show that √18 × √8 = 12, and show by numbers that √9 + √16 ≠ √(9 + 16).",
  "√18 × √8 = √144 = 12. √9 + √16 = 3 + 4 = 7, but √25 = 5.",
  lambda: sp.sqrt(18)*sp.sqrt(8) == 12 and sp.sqrt(9)+sp.sqrt(16) == 7 and sp.sqrt(25) == 5)

E('surd-simplify', [
  "Premise: √(ab) = √a√b for a, b ≥ 0 (previous card).",
  "Split each number as (largest square factor) × (what is left): 12 = 4 × 3, 20 = 4 × 5, 45 = 9 × 5, 50 = 25 × 2, 72 = 36 × 2.",
  "Then √(k²m) = √(k²)√m = k√m, giving 2√3, 2√5, 3√5, 5√2, 6√2.",
  "Use the largest square factor so nothing simplifies further: √72 = 2√18 is correct but not finished, since √18 = 3√2.",
], None,
  "Without a calculator, show that √75 − √27 + √12 = 4√3.",
  "√75 = 5√3, √27 = 3√3, √12 = 2√3. So 5√3 − 3√3 + 2√3 = 4√3.",
  lambda: sp.simplify(sp.sqrt(75)-sp.sqrt(27)+sp.sqrt(12)-4*sp.sqrt(3)) == 0)

E('surd-rationalise', [
  "Convention: give answers with an integer denominator. This makes the form unique, so two answers can be compared at a glance.",
  "Multiplying top and bottom by the same non-zero number does not change a fraction's value.",
  "√a × √a = a, so multiplying by √a/√a clears a single surd: 1/√a = √a/a.",
  "For a + √b, multiply by the conjugate a − √b. The difference of two squares gives (a + √b)(a − √b) = a² − (√b)² = a² − b, which has no surd.",
  "So 1/(a + √b) = (a − √b)/(a² − b), provided a² ≠ b.",
], None,
  "Write 6/(3 − √5) in the form p + q√5 with p, q rational.",
  "Multiply by (3 + √5)/(3 + √5): 6(3 + √5)/(9 − 5) = (18 + 6√5)/4 = 9/2 + (3/2)√5.",
  lambda: sp.simplify(6/(3-sp.sqrt(5)) - (sp.Rational(9, 2)+sp.Rational(3, 2)*sp.sqrt(5))) == 0)

E('diff-squares', [
  "Expand using the distributive law: (a − b)(a + b) = a² + ab − ab − b².",
  "The middle terms ab and −ab are equal and opposite, so they cancel: a² − b².",
  "Any expression that is 'square minus square' factorises this way, including surds: for x ≥ 0, x − 1 = (√x)² − 1² = (√x − 1)(√x + 1).",
], None,
  "Without a calculator, find 1001 × 999, and factorise x⁴ − 16 fully over the real numbers.",
  "1001 × 999 = (1000 + 1)(1000 − 1) = 1000² − 1 = 999 999. x⁴ − 16 = (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4); x² + 4 has no real factors because its discriminant is −16 < 0.",
  lambda: 1001*999 == 999999 and same(x**4-16, (x-2)*(x+2)*(x**2+4)))

E('quad-formula', [
  "Start from ax² + bx + c = 0 with a ≠ 0 (otherwise it is not a quadratic). Divide by a: x² + (b/a)x + c/a = 0.",
  "Complete the square (see the completing-the-square card): (x + b/(2a))² − b²/(4a²) + c/a = 0.",
  "Rearrange: (x + b/(2a))² = (b² − 4ac)/(4a²).",
  "Take the square root with both signs (a square root has two signs): x + b/(2a) = ±√(b² − 4ac)/(2a).",
  "So x = (−b ± √(b² − 4ac))/(2a). History: the completing-the-square method goes back to Babylonian tablets (about 1800 BC) and to al-Khwarizmi's algebra (about 820 AD), who did it geometrically with actual squares.",
], "⚠ When b² − 4ac < 0 the formula still works using complex numbers (A-level Further Maths): there are then two complex roots. 'No real roots' does not mean 'no roots'.",
  "Solve 2x² − 4x − 3 = 0 exactly, then check that the two roots add up to −b/a.",
  "x = (4 ± √(16 + 24))/4 = (4 ± 2√10)/4 = 1 ± (√10)/2. Sum = 2, and −b/a = 4/2 = 2 ✓.",
  lambda: set(sp.solve(2*x**2-4*x-3, x)) == {1+sp.sqrt(10)/2, 1-sp.sqrt(10)/2})

E('disc-cases', [
  "From the quadratic formula the roots are (−b ± √D)/(2a), where D = b² − 4ac is called the discriminant.",
  "D > 0: √D is a positive real number, so + and − give two different real roots.",
  "D = 0: both signs give −b/(2a), one repeated root.",
  "D < 0: no real number squares to a negative number (square card), so there is no real root.",
], "⚠ D < 0 means no real roots. Over the complex numbers (A-level Further Maths) every quadratic has two roots, counting a repeated root twice.",
  "Find the values of k for which x² + kx + 9 = 0 has a repeated root, and give the root in each case.",
  "Repeated root needs D = k² − 36 = 0, so k = 6 or k = −6. k = 6: (x + 3)² = 0, root x = −3. k = −6: (x − 3)² = 0, root x = 3.",
  lambda: set(sp.solve(k**2-36, k)) == {6, -6} and sp.solve(x**2+6*x+9, x) == [-3] and sp.solve(x**2-6*x+9, x) == [3])

E('disc-real', [
  "'Real roots' includes the case of one repeated root, so it combines D > 0 and D = 0.",
  "So the condition is b² − 4ac ≥ 0.",
  "'Distinct' (different) excludes the repeated case, so 'two distinct real roots' needs the strict inequality D > 0.",
], None,
  "Find the set of values of k for which kx² + 4x + 1 = 0 has real roots.",
  "If k ≠ 0 it is a quadratic: D = 16 − 4k ≥ 0, so k ≤ 4. If k = 0 the equation is 4x + 1 = 0, which has the real root x = −1/4. So every k ≤ 4 works; quote the quadratic condition k ≤ 4 with k ≠ 0 if the question says 'quadratic'.",
  lambda: sp.solve_univariate_inequality(16-4*k >= 0, k, relational=False) == sp.Interval(-sp.oo, 4) and sp.solve(4*x+1, x) == [sp.Rational(-1, 4)])

E('disc-tangent', [
  "A point on both graphs satisfies both equations. Substituting the line into the curve gives one equation whose roots are the x-coordinates of the meeting points.",
  "If that equation is quadratic, the discriminant gives the number of real roots, and so the number of meeting points.",
  "A tangent to a parabola or circle touches it at exactly one point, so the quadratic has one repeated root: b² − 4ac = 0.",
  "The repeated root records the line meeting the curve 'twice at the same point'.",
], "⚠ 'Exactly one meeting point' and 'tangent' are not the same in general. The vertical line x = 1 meets y = x² once but is not a tangent, and a tangent to a cubic can cross the curve again elsewhere. The D = 0 test works here because substitution gives a quadratic.",
  "Find c so that y = 2x + c is a tangent to y = x² + 4x + 5, and find the point of contact.",
  "x² + 4x + 5 = 2x + c gives x² + 2x + (5 − c) = 0. D = 4 − 4(5 − c) = 0 gives c = 4. Then x² + 2x + 1 = 0, x = −1, y = 2(−1) + 4 = 2. Contact point (−1, 2).",
  lambda: sp.solve(4-4*(5-k), k) == [4] and sp.solve(x**2+2*x+1, x) == [-1] and (-1)**2+4*(-1)+5 == 2)

E('cts-form', [
  "Established result (expand): (x + p)² = x² + 2px + p².",
  "To match the x² + bx part we need 2p = b, so p = b/2.",
  "But (x + b/2)² = x² + bx + b²/4 has an extra b²/4.",
  "Subtract it again: x² + bx + c = (x + b/2)² − b²/4 + c.",
  "If the x² coefficient is a ≠ 1, take a out of the x terms first so that the bracket starts with x².",
], None,
  "Write 2x² − 12x + 7 in the form a(x + p)² + q and state its minimum value.",
  "2(x² − 6x) + 7 = 2[(x − 3)² − 9] + 7 = 2(x − 3)² − 11. Minimum value −11, at x = 3.",
  lambda: same(2*x**2-12*x+7, 2*(x-3)**2-11))

E('cts-vertex', [
  "(x + p)² ≥ 0, and it equals 0 only at x = −p.",
  "If a > 0, then a(x + p)² ≥ 0, so y ≥ q, with y = q only at x = −p: a minimum at (−p, q).",
  "If a < 0, then a(x + p)² ≤ 0, so y ≤ q: a maximum at (−p, q).",
  "Symmetry: x = −p + s and x = −p − s give (±s)², the same value, so the same y. The curve is symmetric about the line x = −p.",
], None,
  "For y = −3(x − 2)² + 5, state the turning point and its nature, and find the other x-value with the same y as x = −1.",
  "Turning point (2, 5), a maximum because a = −3 < 0. x = −1 is 3 to the left of the line x = 2, so its mirror image is x = 5 (both give y = −22).",
  lambda: (-3*(-1-2)**2+5) == (-3*(5-2)**2+5) == -22)

E('quad-shape', [
  "Completing the square: y = a(x + b/(2a))² + (c − b²/(4a)).",
  "The square is ≥ 0 and grows without limit away from the vertex. Multiplied by a > 0 the curve opens upward (∪); by a < 0 it opens downward (∩).",
  "Putting x = 0 gives y = c, the y-intercept.",
  "The x-intercepts are where y = 0, which are the roots of ax² + bx + c = 0.",
], None,
  "A quadratic y = ax² + bx + c has a < 0 and c > 0. Explain why it must have two real roots of opposite sign.",
  "At x = 0, y = c > 0, so the curve is above the axis there. It is ∩-shaped, so y becomes negative far to the left and far to the right: it crosses the x-axis once on each side of x = 0. (Algebraically: D = b² − 4ac > 0 because −4ac > 0, and the product of the roots c/a < 0.)",
  lambda: all((lambda r: len(r) == 2 and r[0]*r[1] < 0)(sp.solve(A*x**2+B*x+C, x)) for A, B, C in [(-1, 3, 2), (-2, -5, 1), (-0.5, 0, 4)]))

E('hidden-quad', [
  "If the equation contains some expression u (such as 2ˣ, √x, sin θ) and also u², substituting u gives au² + bu + c = 0.",
  "Solve that quadratic for u by any standard method.",
  "Convert back by solving u = (each value). Some values are impossible because u has a restricted range: 2ˣ > 0, eˣ > 0, √x ≥ 0, −1 ≤ sin θ ≤ 1.",
  "Reject u-values outside that range, and say why.",
], None,
  "Solve 4ˣ − 5 × 2ˣ − 24 = 0 exactly.",
  "4ˣ = (2ˣ)², so with u = 2ˣ: u² − 5u − 24 = 0, (u − 8)(u + 3) = 0. u = 8 gives 2ˣ = 8, x = 3. u = −3 is rejected because 2ˣ > 0 for all x. So x = 3.",
  lambda: [s for s in sp.solve(sp.Symbol('u')**2-5*sp.Symbol('u')-24) if s > 0] == [8] and 4**3-5*2**3-24 == 0)

E('factor-thm', [
  "Established result (polynomial division): f(x) = (x − a)q(x) + r, where the remainder r is a constant, because dividing by a degree-1 polynomial leaves a remainder of degree 0.",
  "Put x = a: f(a) = 0 × q(a) + r = r. So f(a) is the remainder (remainder theorem).",
  "(x − a) is a factor exactly when the remainder is 0, so (x − a) is a factor ⇔ f(a) = 0.",
  "Why try factors of the constant: if f has integer coefficients, leading coefficient 1 and an integer root a, comparing constant terms in f(x) = (x − a)(…) shows a divides the constant term.",
], None,
  "Show that (x − 2) is a factor of f(x) = x³ − 3x² − 4x + 12 and factorise f(x) fully.",
  "f(2) = 8 − 12 − 8 + 12 = 0, so (x − 2) is a factor. f(x) = (x − 2)(x² − x − 6) = (x − 2)(x − 3)(x + 2).",
  lambda: (2**3-3*4-8+12) == 0 and same(x**3-3*x**2-4*x+12, (x-2)*(x-3)*(x+2)))

E('factor-thm-ax', [
  "(ax − b) = a(x − b/a), and a is a non-zero constant.",
  "A constant multiplier does not affect whether something divides f(x) exactly, so (ax − b) is a factor ⇔ (x − b/a) is a factor.",
  "By the factor theorem, (x − b/a) is a factor ⇔ f(b/a) = 0.",
], None,
  "Given that (2x − 1) is a factor of 2x³ + kx² − 7x + 3, find k.",
  "f(1/2) = 2(1/8) + k/4 − 7/2 + 3 = 0, so 1/4 + k/4 − 1/2 = 0, k = 1. Check: 2x³ + x² − 7x + 3 = (2x − 1)(x² + x − 3).",
  lambda: sp.solve(2*sp.Rational(1, 8)+k/4-sp.Rational(7, 2)+3, k) == [1] and same(2*x**3+x**2-7*x+3, (2*x-1)*(x**2+x-3)))

E('ineq-negative', [
  "Definition: a < b means b − a > 0.",
  "Multiply by c < 0: (b − a)c is positive × negative, so (b − a)c < 0.",
  "Expand: bc − ac < 0, so ac > bc. The inequality sign has reversed.",
  "If the sign of the multiplier is unknown (such as x), you cannot know whether to reverse, so move everything to one side and study the sign instead.",
], None,
  "A student solves 3/x < 1 by multiplying both sides by x to get x > 3. Find the full correct solution set.",
  "3/x − 1 < 0 ⇔ (3 − x)/x < 0. This is negative when x < 0 (top positive, bottom negative) or x > 3 (top negative, bottom positive). So x < 0 or x > 3; the student lost x < 0 by multiplying by a possibly negative x.",
  lambda: sp.solve_univariate_inequality(3/x < 1, x, relational=False) == sp.Union(sp.Interval.open(-sp.oo, 0), sp.Interval.open(3, sp.oo)))

E('ineq-outside', [
  "Established result: a product of two real numbers is positive exactly when both have the same sign, and negative when the signs differ.",
  "With a < b: if x < a, both (x − a) and (x − b) are negative, so the product is positive. If x > b, both are positive, so it is positive.",
  "If a < x < b, (x − a) > 0 and (x − b) < 0, so the product is negative.",
  "So > 0 outside the roots and < 0 between them. The graph shows the same: y = (x − a)(x − b) is a ∪ shape crossing at a and b.",
], None,
  "Solve 12 + x − x² > 0.",
  "12 + x − x² = −(x² − x − 12) = −(x − 4)(x + 3). So −(x − 4)(x + 3) > 0 ⇔ (x − 4)(x + 3) < 0 ⇔ −3 < x < 4.",
  lambda: sp.solve_univariate_inequality(12+x-x**2 > 0, x, relational=False) == sp.Interval.open(-3, 4))

E('set-notation', [
  "Definition: {x : condition} is the set of all x that satisfy the condition.",
  "Definition: A ∪ B (union) contains everything in A or B or both. So 'or' becomes ∪.",
  "Definition: A ∩ B (intersection) contains only what is in both. So 'and' becomes ∩.",
  "No x satisfies both x < −2 and x > 3, so {x : x < −2} ∩ {x : x > 3} is the empty set ∅. That is why 'or' must be written with ∪.",
], None,
  "Write the solution of x² − x − 6 ≥ 0 in set notation, and explain why {x : x ≤ −2} ∩ {x : x ≥ 3} would be wrong.",
  "(x − 3)(x + 2) ≥ 0 gives x ≤ −2 or x ≥ 3: {x : x ≤ −2} ∪ {x : x ≥ 3}. The intersection would contain only numbers that are both ≤ −2 and ≥ 3: there are none, so it is the empty set.",
  lambda: sp.solve_univariate_inequality(x**2-x-6 >= 0, x, relational=False) == sp.Union(sp.Interval(-sp.oo, -2), sp.Interval(3, sp.oo)) and sp.Interval(-sp.oo, -2).intersect(sp.Interval(3, sp.oo)) == sp.EmptySet)

E('ineq-region', [
  "Convention: a solid line means the boundary points are included; a dashed line means they are excluded. The picture then records whether equality is allowed.",
  "So < and > (no equality) use dashed lines; ≤ and ≥ use solid lines.",
  "y > f(x) at a given x means the point's y-coordinate is greater than the curve's height there: the point is vertically above the curve.",
  "So y > f(x) is the region above the curve and y < f(x) is below it.",
], None,
  "Is the point (1, 3) in the region y > x² + 2? Is it in the region y ≥ x² + 2, and how is that boundary drawn?",
  "At x = 1 the curve has y = 1 + 2 = 3. For y > x² + 2 we need 3 > 3, which is false, so (1, 3) is not in the region (it lies on the dashed boundary). For y ≥ x² + 2, 3 ≥ 3 is true, so it is included, on a solid boundary.",
  lambda: (1**2+2) == 3 and not (3 > 3) and (3 >= 3))

E('proportion', [
  "Definition: y ∝ x means the ratio y/x is constant, so y = kx for a constant k ≠ 0. Its graph is a straight line through the origin.",
  "Definition: y ∝ 1/x means the product xy is constant, so y = k/x.",
  "y ∝ x² means y/x² is constant, so y = kx².",
  "There is one unknown, k, so one pair of values is enough to find it.",
], None,
  "y ∝ x². (a) If x is multiplied by 3, what happens to y? (b) If y = 20 when x = 2, find y when x = 5.",
  "(a) y = k(3x)² = 9kx², so y is multiplied by 9. (b) 20 = k × 4, k = 5, so y = 5 × 25 = 125.",
  lambda: same(k*(3*x)**2, 9*k*x**2) and Fr(20, 4)*25 == 125)

E('trans-translate', [
  "Let (x₀, y₀) be on y = f(x), so y₀ = f(x₀).",
  "y = f(x) + a: at the same x₀ the new height is y₀ + a. Every point moves up by a.",
  "y = f(x + a): the new curve reaches height y₀ where x + a = x₀, that is at x = x₀ − a. Every point moves left by a.",
  "This is why 'inside acts the wrong way': you are asking which new x feeds the old input.",
  "Translation by (p, q) sends (x, y) to (X, Y) = (x + p, y + q). Since y = f(x), Y − q = f(X − p), so Y = f(X − p) + q.",
], None,
  "y = x² is translated by the vector (3, −2). Write the new equation and vertex, and check that (4, −1) lies on it.",
  "y = (x − 3)² − 2, vertex (3, −2). At x = 4: (4 − 3)² − 2 = −1 ✓.",
  lambda: (4-3)**2-2 == -1)

E('trans-stretch-y', [
  "Let (x₀, y₀) be on y = f(x).",
  "y = af(x) at the same x₀ has height a × y₀. Every y-coordinate is multiplied by a; x-coordinates are unchanged.",
  "That is a stretch parallel to the y-axis with scale factor a.",
  "A root has y₀ = 0, and a × 0 = 0, so the x-intercepts do not move.",
], None,
  "y = f(x) has a maximum at (2, 5) and a root at x = 7. Find the corresponding points of y = 3f(x). What happens to the maximum for y = −3f(x)?",
  "3f(x): maximum at (2, 15), root still x = 7. −3f(x): the point becomes (2, −15) and, because the curve is also reflected in the x-axis, it is now a minimum.",
  lambda: 3*5 == 15 and -3*5 == -15)

E('trans-stretch-x', [
  "Let (x₀, y₀) be on y = f(x).",
  "y = f(ax) reaches height y₀ where ax = x₀, that is at x = x₀/a.",
  "So every x-coordinate is divided by a: a stretch parallel to the x-axis with scale factor 1/a.",
  "At x = 0 both curves give f(0), so the y-intercept does not move.",
], None,
  "y = sin x has period 360° and its first maximum at x = 90°. Use the stretch rule to find the period of y = sin 4x and its first maximum for x > 0.",
  "Scale factor 1/4 parallel to the x-axis: period 360°/4 = 90°, first maximum at 90°/4 = 22.5°. Check: sin(4 × 22.5°) = sin 90° = 1.",
  lambda: eq(math.sin(d(4*22.5)), 1) and eq(math.sin(d(4*(10+90))), math.sin(d(4*10))))

E('trans-reflect', [
  "Let (x₀, y₀) be on y = f(x).",
  "y = −f(x) has height −y₀ at x₀: the point (x₀, −y₀). That is a reflection in the x-axis.",
  "y = f(−x) reaches height y₀ where −x = x₀, that is at x = −x₀: the point (−x₀, y₀). That is a reflection in the y-axis.",
], None,
  "For f(x) = x³ − 4x, show that f(−x) = −f(x), and say what this means for the graph.",
  "f(−x) = −x³ + 4x = −(x³ − 4x) = −f(x). Reflecting in the y-axis gives the same curve as reflecting in the x-axis, so doing both returns the curve to itself: it has rotational symmetry of order 2 about the origin (an 'odd' function).",
  lambda: same((-x)**3-4*(-x), -(x**3-4*x)))

E('cubic-shape', [
  "For large |x| the leading term dominates: ax³ + bx² + cx + d = x³(a + b/x + c/x² + d/x³), and the bracket gets close to a.",
  "So for large |x| the sign of y is the sign of ax³ (cubic) or ax⁴ (quartic).",
  "x³ is negative for large negative x and positive for large positive x; x⁴ is positive at both ends. Multiplying by a < 0 flips both ends.",
  "Turning points are where dy/dx = 0. For a cubic dy/dx is a quadratic (at most 2 roots); for a quartic it is a cubic (at most 3).",
], "⚠ 'The curve goes from negative to positive, so it must cross the axis' uses the Intermediate Value Theorem, which needs the function to be continuous. It is proved in university analysis, not at AS.",
  "Explain why every cubic equation ax³ + bx² + cx + d = 0 (a ≠ 0) has at least one real root.",
  "The ends of a cubic point in opposite directions: y is negative at one end and positive at the other. A polynomial curve is continuous (no gaps), so it must cross the x-axis at least once.",
  lambda: all(any(abs(complex(r).imag) < 1e-9 for r in sp.Poly(p, x).nroots()) for p in [x**3+x+1, 2*x**3-x**2+5, -x**3+2*x**2-7*x+1]))

E('repeated-root', [
  "Near x = a write y = (x − a)ⁿ g(x) with g(a) ≠ 0. Close to a, g(x) has the same sign as g(a), so the sign of y is decided by (x − a)ⁿ.",
  "n even (for example squared): (x − a)² ≥ 0 on both sides, so y has the same sign on both sides. The curve touches the axis and turns back.",
  "n odd (for example cubed): (x − a)³ changes sign at a, so the curve crosses the axis.",
  "dy/dx contains the factor (x − a)ⁿ⁻¹, which is 0 at a when n ≥ 2. So the curve is flat there; for n = 3 it crosses while flat, a stationary point of inflection.",
], None,
  "For y = (x − 1)²(x + 2), say where the curve touches and where it crosses the x-axis, and find the y-intercept.",
  "Touches at x = 1 (squared factor), crosses at x = −2 (single factor). y-intercept: (0 − 1)²(0 + 2) = 2.",
  lambda: ((0-1)**2*(0+2)) == 2 and sp.diff((x-1)**2*(x+2), x).subs(x, 1) == 0 and sp.diff((x-1)**2*(x+2), x).subs(x, -2) != 0)

E('recip-shape', [
  "At x = 0, k/x would divide by zero, so there is no point on the y-axis.",
  "As x → 0 from the right, k/x grows without limit; from the left it goes to −∞ (k > 0). So x = 0 is a vertical asymptote.",
  "As |x| grows, k/x → 0 but never equals 0 (k ≠ 0). So y = 0 is a horizontal asymptote.",
  "If k > 0, x and y have the same sign: quadrants 1 and 3. If k < 0, opposite signs: quadrants 2 and 4.",
], None,
  "Show that y = 4/x and y = x − 3 meet at two points, and find them.",
  "4/x = x − 3 gives x² − 3x − 4 = 0 (x ≠ 0), (x − 4)(x + 1) = 0. Points (4, 1) and (−1, −4).",
  lambda: set(sp.solve(sp.Eq(4/x, x-3), x)) == {4, -1})

E('recip2-shape', [
  "x² > 0 for every x ≠ 0, so k/x² > 0 when k > 0: the whole curve is above the x-axis and never touches it.",
  "(−x)² = x², so the value at −x equals the value at x: the curve is symmetric in the y-axis.",
  "x = 0 is excluded (division by zero) and k/x² grows without limit near 0: asymptote x = 0.",
  "As |x| grows, k/x² → 0 but never equals 0: asymptote y = 0.",
], None,
  "Use the graphs of y = 1/x² and y = x + 1 to decide how many solutions 1/x² = x + 1 has, then confirm.",
  "For x < −1 the line is negative and the curve positive: no meeting. For −1 ≤ x < 0 the line is at most 1 but 1/x² > 1: no meeting. For x > 0 the line rises from 1 and the curve falls from +∞ towards 0: exactly one meeting. So one solution. Confirm: x³ + x² − 1 = 0 has one real root, x ≈ 0.755.",
  lambda: sum(1 for r in sp.Poly(x**3+x**2-1, x).nroots() if abs(complex(r).imag) < 1e-9) == 1 and eq(r3([complex(r).real for r in sp.Poly(x**3+x**2-1, x).nroots() if abs(complex(r).imag) < 1e-9][0]), 0.755))

E('intersections', [
  "A point (x, y) on both graphs has y = f(x) and y = g(x), so f(x) = g(x).",
  "Conversely, each solution x of f(x) = g(x) gives a common point (x, f(x)).",
  "So solutions of f(x) = g(x) and intersection points match one-to-one, and counting intersections counts real solutions.",
], None,
  "Rearrange x³ − x − 1 = 0 as x³ − x = 1, and use the graphs of y = x³ − x and y = 1 to show it has exactly one real root.",
  "y = x³ − x crosses the axis at −1, 0, 1, has a local maximum at x = −1/√3 of height 2/(3√3) ≈ 0.385 and a local minimum below the axis. The line y = 1 is above the local maximum, so it misses the left part of the curve and meets the rising right-hand branch once. So exactly one real root, x ≈ 1.32.",
  lambda: sum(1 for r in sp.Poly(x**3-x-1, x).nroots() if abs(complex(r).imag) < 1e-9) == 1 and eq(r3([complex(r).real for r in sp.Poly(x**3-x-1, x).nroots() if abs(complex(r).imag) < 1e-9][0]), 1.32))

# ---------------- COORDINATE GEOMETRY ----------------
E('line-gradient', [
  "Definition: gradient = change in y per unit change in x.",
  "A straight line has the same gradient everywhere: any two points on it form similar right-angled triangles, so rise/run is the same.",
  "From (x₁, y₁) to (x₂, y₂) the rise is y₂ − y₁ and the run is x₂ − x₁, so m = (y₂ − y₁)/(x₂ − x₁).",
  "Swapping the two points negates top and bottom, so m is unchanged. If x₂ = x₁ the line is vertical and has no gradient.",
], None,
  "Show, using gradients, that A(1, 2), B(4, 8) and C(−2, −4) all lie on one line through the origin O.",
  "Gradient OA = 2/1 = 2, OB = 8/4 = 2, OC = −4/−2 = 2. All three lines from O have the same gradient and share the point O, so they are the same line.",
  lambda: Fr(2, 1) == Fr(8, 4) == Fr(-4, -2) == 2)

E('line-point', [
  "A point (x, y) other than (x₁, y₁) lies on the line exactly when the gradient from (x₁, y₁) to (x, y) is m: (y − y₁)/(x − x₁) = m.",
  "Multiply by (x − x₁): y − y₁ = m(x − x₁).",
  "This form also includes the point (x₁, y₁) itself (both sides 0), so it describes the whole line.",
], None,
  "Find the equation of the line through (−2, 5) with gradient −3/4, in the form ax + by + c = 0 with integers a, b, c.",
  "y − 5 = −(3/4)(x + 2). Multiply by 4: 4y − 20 = −3x − 6, so 3x + 4y − 14 = 0. Check: 3(−2) + 4(5) − 14 = 0 ✓.",
  lambda: 3*(-2)+4*5-14 == 0 and Fr(-3, 4) == Fr(-3, 4))

E('line-forms', [
  "In y = mx + c, increasing x by 1 increases y by m (gradient), and x = 0 gives y = c (intercept).",
  "Rearrange ax + by + c = 0 with b ≠ 0: y = (−a/b)x − c/b. So the gradient is −a/b and the y-intercept is −c/b.",
  "Convention: 'the form ax + by + c = 0' means integer a, b, c. Clearing fractions gives a form that is easy to check and compare.",
], None,
  "Find the gradient and both intercepts of 3x − 5y + 15 = 0.",
  "y = (3/5)x + 3: gradient 3/5, y-intercept 3. Setting y = 0: 3x + 15 = 0, x-intercept −5.",
  lambda: Fr(-3, -5) == Fr(3, 5) and sp.solve(3*x+15, x) == [-5] and sp.solve(-5*y+15, y) == [3])

E('line-perp', [
  "A line with gradient m runs in the direction of the vector (1, m).",
  "Rotating any vector (p, q) by 90° gives (−q, p). So the perpendicular direction is (−m, 1).",
  "Its gradient is 1/(−m) = −1/m, so m₁m₂ = −1.",
  "Parallel lines point in the same direction, so they have equal gradients.",
], "⚠ m₁m₂ = −1 fails for a horizontal line (m = 0) and a vertical line (no gradient), which are still perpendicular. The general test, used at A level with vectors, is that the scalar (dot) product is zero.",
  "Show that the triangle with vertices A(1, 1), B(5, 3) and C(3, 7) has a right angle, and say where it is.",
  "Gradient AB = 2/4 = 1/2. Gradient BC = 4/(−2) = −2. (1/2) × (−2) = −1, so AB ⊥ BC: the right angle is at B.",
  lambda: Fr(2, 4)*Fr(4, -2) == -1)

E('distance', [
  "Between (x₁, y₁) and (x₂, y₂) the horizontal gap is |x₂ − x₁| and the vertical gap is |y₂ − y₁|.",
  "These two gaps are perpendicular, so they are the two shorter sides of a right-angled triangle whose hypotenuse joins the points.",
  "Pythagoras (established result): distance² = (x₂ − x₁)² + (y₂ − y₁)². Squaring removes the need for the absolute values.",
], None,
  "Show that P(1, 2), Q(4, 6) and R(8, 3) form an isosceles right-angled triangle.",
  "PQ² = 3² + 4² = 25, QR² = 4² + 3² = 25, PR² = 7² + 1² = 50. PQ = QR (isosceles), and PQ² + QR² = 50 = PR², so by the converse of Pythagoras the angle at Q is 90°.",
  lambda: (3**2+4**2) == 25 and (4**2+(-3)**2) == 25 and (7**2+1**2) == 50)

E('midpoint', [
  "The midpoint is halfway along in x and halfway along in y (similar triangles: halfway along the hypotenuse is halfway along each perpendicular side).",
  "Halfway in x: x₁ + ½(x₂ − x₁) = (x₁ + x₂)/2. Same for y.",
  "So the midpoint is the average of the coordinates.",
], None,
  "AB is a diameter of a circle, with A(−1, 4) and B(5, −4). Find the centre and the radius.",
  "Centre = midpoint = ((−1 + 5)/2, (4 − 4)/2) = (2, 0). Radius = half of AB = ½√(6² + 8²) = ½ × 10 = 5.",
  lambda: ((-1+5)/2, (4-4)/2) == (2, 0) and math.hypot(6, 8)/2 == 5)

E('line-model', [
  "In y = mx + c, increasing x by 1 increases y by m. So m is the change in y per unit of x, with units (units of y) per (unit of x).",
  "Setting x = 0 gives y = c: the value of y when the input is zero.",
  "c only has a sensible meaning if x = 0 is inside, or close to, the range of the data; otherwise using it is extrapolation.",
], None,
  "A model for the cost £C of hiring a van for d days is C = 45d + 30. Interpret 45 and 30, and find the cost for a week.",
  "45: each extra day costs £45. 30: a fixed charge of £30 (the cost when d = 0). One week: 45 × 7 + 30 = £345.",
  lambda: 45*7+30 == 345)

E('collinear', [
  "Equal gradients AB and BC mean that line AB and line BC are parallel.",
  "Through a given point there is exactly one line with a given gradient (line equation card).",
  "Lines AB and BC both pass through B with the same gradient, so they are the same line: A, B and C are collinear.",
  "Without the shared point, equal gradients only show two separate parallel lines.",
], None,
  "Find k so that (1, 3), (3, 7) and (6, k) are collinear.",
  "Gradient of the first two points: (7 − 3)/(3 − 1) = 2. The third point needs gradient 2 from (3, 7): (k − 7)/3 = 2, so k = 13.",
  lambda: Fr(7-3, 3-1) == 2 and sp.solve((k-7)/3-2, k) == [13])

E('circle-eq', [
  "Definition: a circle with centre (a, b) and radius r is the set of all points at distance r from (a, b).",
  "Distance formula: √((x − a)² + (y − b)²) = r.",
  "Both sides are non-negative, so squaring adds no false points: (x − a)² + (y − b)² = r².",
  "The right-hand side is r², so the radius is its square root.",
], None,
  "Is the point (6, 1) inside, on or outside the circle (x − 2)² + (y + 2)² = 30?",
  "(6 − 2)² + (1 + 2)² = 16 + 9 = 25. The squared distance from the centre, 25, is less than r² = 30, so the point is inside.",
  lambda: (6-2)**2+(1+2)**2 == 25 < 30)

E('circle-expanded', [
  "Complete the square in x: x² + 2gx = (x + g)² − g². In y: y² + 2fy = (y + f)² − f².",
  "Substitute: (x + g)² + (y + f)² = g² + f² − c.",
  "Compare with (x − a)² + (y − b)² = r²: centre (−g, −f), r² = g² + f² − c.",
  "A real circle needs r² > 0, so g² + f² − c > 0.",
], None,
  "Find the centre and radius of x² + y² − 6x + 4y − 12 = 0. For which k is x² + y² − 6x + 4y + k = 0 a circle?",
  "(x − 3)² + (y + 2)² = 9 + 4 + 12 = 25: centre (3, −2), radius 5. In general r² = 9 + 4 − k = 13 − k > 0, so k < 13.",
  lambda: same(x**2+y**2-6*x+4*y-12, (x-3)**2+(y+2)**2-25))

E('circle-semicircle', [
  "Let O be the centre, AB a diameter and P a point on the circle. By definition OA = OB = OP = r.",
  "Triangle OAP is isosceles, so ∠OAP = ∠OPA; call it α. Triangle OBP is isosceles, so ∠OBP = ∠OPB; call it β.",
  "Angles in triangle APB: α + β + (α + β) = 180°, so α + β = 90°.",
  "∠APB = α + β = 90°. This is Thales' theorem (Thales of Miletus, about 600 BC; Euclid's Elements, Book III, Proposition 31).",
], None,
  "A(−3, 0), B(3, 0) and P(1, √8). Show that P lies on the circle with diameter AB, and check ∠APB = 90° using gradients.",
  "Centre (0, 0), radius 3: 1² + (√8)² = 9 ✓. Gradient AP = √8/4, gradient BP = √8/(−2). Product = −8/8 = −1, so AP ⊥ BP ✓.",
  lambda: 1+8 == 9 and sp.simplify(sp.sqrt(8)/4*sp.sqrt(8)/(-2)) == -1)

E('circle-chord', [
  "Let O be the centre, AB a chord and M the foot of the perpendicular from O to AB.",
  "OA = OB (radii), OM is shared, and both triangles OMA and OMB have a right angle at M.",
  "So the triangles are congruent (RHS), giving AM = MB: M is the midpoint.",
  "Hence the perpendicular bisector of any chord passes through the centre, and two such bisectors meet at the centre.",
], None,
  "A chord of length 16 cm is 6 cm from the centre of a circle. Find the radius.",
  "The perpendicular from the centre bisects the chord: half-chord 8 cm. r² = 8² + 6² = 100, r = 10 cm.",
  lambda: math.hypot(8, 6) == 10)

E('circle-tangent', [
  "A tangent touches the circle at P only, so every other point Q of the tangent is outside the circle: OQ > OP.",
  "So P is the point of the tangent closest to the centre O.",
  "Established result: the shortest distance from a point to a line is along the perpendicular. Hence OP ⊥ the tangent.",
  "So tangent gradient = −1/(gradient of OP), by the perpendicular-gradients card.",
], None,
  "Find the equation of the tangent to x² + y² = 25 at (3, 4).",
  "Radius gradient 4/3, so tangent gradient −3/4. y − 4 = −(3/4)(x − 3), which gives 3x + 4y = 25.",
  lambda: 3*3+4*4 == 25 and Fr(4, 3)*Fr(-3, 4) == -1)

E('circle-line', [
  "Substituting the line into the circle gives one equation whose roots are the x-coordinates of the meeting points.",
  "The line is y = mx + c, so substitution gives a quadratic in x.",
  "Discriminant > 0: two real roots, two meeting points. = 0: one repeated root, a tangent. < 0: no real roots, no meeting.",
], None,
  "Find the values of c for which y = x + c is a tangent to x² + y² = 8.",
  "x² + (x + c)² = 8 gives 2x² + 2cx + c² − 8 = 0. D = 4c² − 8(c² − 8) = 64 − 4c² = 0, so c = ±4. (Check: distance from O to the line is |c|/√2 = 2√2 = radius.)",
  lambda: set(sp.solve(4*k**2-8*(k**2-8), k)) == {4, -4} and eq(4/math.sqrt(2), math.sqrt(8)))

E('circles-two', [
  "Let the centres be C₁, C₂ with d = C₁C₂. A common point P has PC₁ = r₁ and PC₂ = r₂.",
  "Established result (triangle inequality): in triangle PC₁C₂, |r₁ − r₂| ≤ d ≤ r₁ + r₂.",
  "Equality happens only when P is on the line C₁C₂ (a flat 'triangle'): the circles touch, externally if d = r₁ + r₂, internally if d = |r₁ − r₂|.",
  "With strict inequalities a genuine triangle exists on each side of C₁C₂, giving two meeting points. Outside the range no P exists.",
], None,
  "Circle 1 has centre (0, 0), radius 3; circle 2 has centre (8, 6), radius 7. How do they meet? If they touch, find the point.",
  "d = √(64 + 36) = 10 = 3 + 7, so they touch externally. The contact point is 3/10 of the way from (0, 0) to (8, 6): (2.4, 1.8).",
  lambda: math.hypot(8, 6) == 10 and eq(math.hypot(2.4, 1.8), 3) and eq(math.hypot(8-2.4, 6-1.8), 7))

# ---------------- BINOMIAL ----------------
E('ncr-facts', [
  "Definition: ⁿCr is the number of ways to choose r objects from n, ignoring order.",
  "There is exactly one way to choose none and one way to choose all, so ⁿC₀ = ⁿCₙ = 1. There are n ways to choose one, so ⁿC₁ = n.",
  "The formula n!/(r!(n − r)!) gives ⁿC₀ = n!/(0! × n!), which equals 1 only if 0! = 1.",
  "Also n! = n × (n − 1)! gives 1! = 1 × 0!, so 0! = 1. The convention 0! = 1 is the one value consistent with both.",
], "⚠ The gamma function (university level) extends factorials to non-integers, with Γ(n + 1) = n!. At A level the binomial expansion is extended to non-integer powers n, where n(n − 1)…/r! replaces counting.",
  "Use n! = n × (n − 1)! to explain why 0! = 1, but (−1)! cannot be defined in the same way.",
  "Put n = 1: 1! = 1 × 0!, so 0! = 1. Put n = 0: 0! = 0 × (−1)!, so 1 = 0 × (−1)!, which no number satisfies.",
  lambda: math.factorial(0) == 1 and math.comb(7, 0) == math.comb(7, 7) == 1 and math.comb(7, 1) == 7)

E('ncr-sym', [
  "Choosing r objects to include is the same act as choosing n − r objects to leave out.",
  "So each choice of r matches exactly one choice of n − r: the counts are equal, ⁿCr = ⁿC₍ₙ₋ᵣ₎.",
  "Algebraically, n!/(r!(n − r)!) is unchanged when r and n − r swap.",
], None,
  "Given ¹⁵C₄ = 1365, write down ¹⁵C₁₁, and find ¹⁵C₅ using ⁿC₍ᵣ₊₁₎ = ⁿCr × (n − r)/(r + 1).",
  "¹⁵C₁₁ = ¹⁵C₄ = 1365 (11 = 15 − 4). ¹⁵C₅ = 1365 × 11/5 = 3003.",
  lambda: math.comb(15, 11) == 1365 and math.comb(15, 5) == 1365*11//5 == 3003)

E('pascal', [
  "Each entry is the sum of the two above it: ⁿCr = ⁿ⁻¹C₍ᵣ₋₁₎ + ⁿ⁻¹Cr.",
  "Reason: to choose r from n, fix one object. Either it is chosen (choose r − 1 from the other n − 1) or it is not (choose r from the other n − 1).",
  "Equivalently, (a + b)ⁿ = (a + b)ⁿ⁻¹(a + b), so each coefficient collects two coefficients from the row before.",
  "History: the triangle was known to al-Karaji (about 1000 AD) and Yang Hui (1261) centuries before Pascal's treatise of 1654.",
], None,
  "Build row 7 of Pascal's triangle from row 6, and check that its entries add up to 2⁷.",
  "Row 6: 1 6 15 20 15 6 1. Row 7: 1 7 21 35 35 21 7 1. Sum = 128 = 2⁷ (set a = b = 1 in (a + b)⁷).",
  lambda: [math.comb(7, r) for r in range(8)] == [1, 7, 21, 35, 35, 21, 7, 1] and sum(math.comb(7, r) for r in range(8)) == 128)

E('binom-term', [
  "(a + bx)ⁿ is n copies of the bracket multiplied together.",
  "A term in xʳ comes from taking bx from r of the brackets and a from the other n − r.",
  "There are ⁿCr ways to choose which r brackets give bx, and each choice gives aⁿ⁻ʳ(bx)ʳ.",
  "So the term is ⁿCr aⁿ⁻ʳ(bx)ʳ, and its coefficient ⁿCr aⁿ⁻ʳbʳ includes the sign and power of b.",
], "⚠ For n not a positive integer (A level), the expansion never stops (infinite series) and is valid only when |bx/a| < 1.",
  "Find the coefficient of x³ in (2 − 3x)⁵.",
  "⁵C₃ × 2² × (−3)³ = 10 × 4 × (−27) = −1080.",
  lambda: sp.Poly(sp.expand((2-3*x)**5), x).coeff_monomial(x**3) == -1080)

E('binom-approx', [
  "(1 + 2x)⁶ = 1 + 12x + 60x² + 160x³ + … .",
  "With x = 0.01 the terms are 1, 0.12, 0.006, 0.00016, …: each is much smaller than the one before, because each contains another factor of the small number x.",
  "So the first few terms already give the value to several decimal places; the rest change only the later digits.",
], None,
  "Use the first three terms of (1 + 2x)⁶ to estimate 1.02⁶, and find the error.",
  "x = 0.01: 1 + 0.12 + 0.006 = 1.126. True value 1.126162…, so the error is about 0.00016 (the size of the next term, 160x³ = 0.00016).",
  lambda: eq(1+12*0.01+60*0.0001, 1.126) and eq(1.02**6-1.126, 0.000162419264, 1e-12))

E('binom-prob-link', [
  "X is the number of successes in n independent trials, each with P(success) = p and P(failure) = q = 1 − p.",
  "One particular order with r successes has probability pʳqⁿ⁻ʳ (independent events multiply).",
  "There are ⁿCr different orders (choose which trials succeed). They cannot happen together, so add: P(X = r) = ⁿCr pʳqⁿ⁻ʳ.",
  "This is exactly the term of (q + p)ⁿ containing pʳ. All terms add to (q + p)ⁿ = 1ⁿ = 1.",
], None,
  "X ~ B(4, 0.3). Use the expansion of (0.7 + 0.3)⁴ to find P(X = 2) and P(X ≥ 1).",
  "P(X = 2) = ⁴C₂(0.3)²(0.7)² = 6 × 0.09 × 0.49 = 0.2646. P(X ≥ 1) = 1 − P(X = 0) = 1 − 0.7⁴ = 1 − 0.2401 = 0.7599.",
  lambda: eq(binom.pmf(2, 4, 0.3), 0.2646) and eq(1-binom.pmf(0, 4, 0.3), 0.7599))
