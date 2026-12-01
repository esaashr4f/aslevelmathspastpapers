from common import *
import sympy as sp

Q = []
T = 'scarce-template'
x, y, t, k, h, n = sp.symbols('x y t k h n', real=True)

# ---------------------------------------------------------------- vectors-geometry-proof
# verify V1/V2/V3/V4 with symbolic vectors (a, c treated as independent basis vectors)
a1, a2, c1, c2 = sp.symbols('a1 a2 c1 c2')
a = sp.Matrix([a1, a2]); c = sp.Matrix([c1, c2])
O = sp.zeros(2, 1); A = a; C = c; B = a + c
M_BC = (B + C) / 2
assert sp.simplify(M_BC - (c + a / 2)) == sp.zeros(2, 1)
Xv = sp.Rational(2, 3) * ((A + B) / 2)          # OX = 2/3 OM, M midpoint of AB
assert sp.simplify((Xv - A) - (C - A) / 3) == sp.zeros(2, 1)
lam, mu = sp.symbols('lam mu')
sol = sp.solve(list(lam * (a + c) - (c + mu * (a / 2 - c))), [lam, mu], dict=True)[0]
assert sol[lam] == sp.Rational(1, 3) and sol[mu] == sp.Rational(2, 3)

Q.append(q('vectors-geometry-proof', 'graded', 1, 'P1',
  "OABC is a parallelogram. OA⃗ = a and OC⃗ = c. M is the midpoint of BC.",
  [part('(a)', "Express AC⃗ in terms of a and c.", "AC⃗ = c − a", [
      ('B1', "AC⃗ = c − a", "Allow −a + c. Not a − c. Vector notation not required in the answer line but the direction must be right.",
       "AC⃗ = AO⃗ + OC⃗ = −a + c = c − a")]),
   part('(b)', "Express OB⃗ in terms of a and c.", "OB⃗ = a + c", [
      ('B1', "OB⃗ = a + c", "oe", "OB⃗ = OA⃗ + AB⃗, and AB⃗ = OC⃗ = c because opposite sides of a parallelogram are equal and parallel, so OB⃗ = a + c")]),
   part('(c)', "Express OM⃗ in terms of a and c.", "OM⃗ = c + ½a", [
      ('M1', "Route OM⃗ = OC⃗ + CM⃗ with CM⃗ = ½CB⃗ (or OB⃗ + ½BC⃗)", "soi; CB⃗ = a must be used, not CB⃗ = −a",
       "OM⃗ = OC⃗ + CM⃗, and CM⃗ = ½CB⃗ = ½a since CB⃗ = OA⃗ = a"),
      ('A1', "OM⃗ = c + ½a", "oe, e.g. ½(a + 2c)", "OM⃗ = c + ½a")])],
  "Builds the 'write a route as a sum of known vectors' step on its own. ER p1-jun2018 7(a): notation 'often poor' and sign errors in route vectors; the template has only 5 real parts and no old-spec items, so this is the first graded rung.", T))

Q.append(q('vectors-geometry-proof', 'graded', 2, 'P1',
  "OABC is a parallelogram with OA⃗ = a and OC⃗ = c. M is the midpoint of AB. The point X lies on OM with OX⃗ = ⅔OM⃗.",
  [part('(a)', "Express OM⃗ in terms of a and c.", "OM⃗ = a + ½c", [
      ('M1', "OM⃗ = OA⃗ + AM⃗ with AM⃗ = ½AB⃗", "soi", "OM⃗ = OA⃗ + AM⃗, and AM⃗ = ½AB⃗ = ½c"),
      ('A1', "a + ½c", "oe", "OM⃗ = a + ½c")]),
   part('(b)', "Show that AX⃗ = ⅓(c − a).", "AX⃗ = ⅓(c − a)", [
      ('M1', "AX⃗ = OX⃗ − OA⃗ (or AO⃗ + OX⃗) with OX⃗ = ⅔(their OM⃗)", "soi", "OX⃗ = ⅔(a + ½c) = ⅔a + ⅓c, so AX⃗ = AO⃗ + OX⃗ = −a + ⅔a + ⅓c"),
      ('A1', "⅓(c − a) with an intermediate line seen", "AG; must see −⅓a + ⅓c or equivalent before the given answer", "AX⃗ = −⅓a + ⅓c = ⅓(c − a)  AG")]),
   part('(c)', "Hence show that X lies on the diagonal AC and find the ratio AX : XC.", "X lies on AC; AX : XC = 1 : 2", [
      ('M1', "AX⃗ = ⅓AC⃗ stated, so AX⃗ is a scalar multiple of AC⃗", "Must use AC⃗ = c − a; 'parallel' alone without the common point A is M1 only", "AC⃗ = c − a, so AX⃗ = ⅓AC⃗: AX⃗ and AC⃗ are parallel"),
      ('A1', "Common point A stated, so X lies on AC, and AX : XC = 1 : 2", "Ratio of lengths, not vectors. Not 1 : 3. Not ⅓ : ⅔ unless simplified", "AX⃗ and AC⃗ are parallel and share the point A, so A, X and C are collinear. AX = ⅓AC, so XC = ⅔AC and AX : XC = 1 : 2")])],
  "Rehearses the 'scalar multiple + common point' argument. ER p1-jun2025 7(b): many showed AQ⃗ + QC⃗ = AC⃗, 'which does not prove Q lies on AC'; ER p1-jun2023 misconception box: a ratio of lengths was wanted, not a ratio of vectors.", T))

Q.append(q('vectors-geometry-proof', 'exam', 2, 'P1',
  "OABC is any quadrilateral (not necessarily a parallelogram). The position vectors of A, B and C relative to O are a, b and c. P, Q, R and S are the midpoints of OA, AB, BC and CO respectively.",
  [part('(a)', "Express PQ⃗ and SR⃗ in terms of a, b and c.", "PQ⃗ = ½b, SR⃗ = ½b", [
      ('M1', "Position vectors of the midpoints: OP⃗ = ½a, OQ⃗ = ½(a + b), OR⃗ = ½(b + c), OS⃗ = ½c", "At least three correct soi", "OP⃗ = ½a, OQ⃗ = ½(a + b), OR⃗ = ½(b + c), OS⃗ = ½c (midpoint = average of the end points)"),
      ('M1', "PQ⃗ = OQ⃗ − OP⃗ (or SR⃗ = OR⃗ − OS⃗)", "Correct order of subtraction", "PQ⃗ = OQ⃗ − OP⃗ = ½(a + b) − ½a"),
      ('A1', "PQ⃗ = ½b", "cao", "PQ⃗ = ½b"),
      ('A1', "SR⃗ = ½b", "cao", "SR⃗ = OR⃗ − OS⃗ = ½(b + c) − ½c = ½b")]),
   part('(b)', "Hence prove that PQRS is a parallelogram.", "PQ⃗ = SR⃗, so PQ and SR are parallel and equal in length; a quadrilateral with one pair of opposite sides equal and parallel is a parallelogram.", [
      ('E1', "PQ⃗ = SR⃗ so PQ is parallel to SR and PQ = SR, hence PQRS is a parallelogram", "Must state both 'parallel' and 'equal length' (or 'equal vectors' with its meaning) and a conclusion. Do not accept a diagram or 'it looks like one'", "PQ⃗ = SR⃗ = ½b: the two opposite sides PQ and SR are parallel and equal in length, so PQRS is a parallelogram (for any quadrilateral OABC)")])],
  "Full vector proof with no scaffold on the conclusion. ER p1-jun2018 7(b) ('poor'): 'a large majority found this vector proof hard… many assumed the result'; only 5 real parts and 0 old-spec items exist. (Result: Varignon's theorem, published 1731.)", T))

Q.append(q('vectors-geometry-proof', 'exam', 3, 'P1',
  "OABC is a parallelogram with OA⃗ = a and OC⃗ = c. M is the midpoint of OA. The line CM meets the diagonal OB at X.",
  [part('(a)', "By writing OX⃗ in two different ways, show that OX⃗ = ⅓OB⃗.", "OX⃗ = ⅓(a + c) = ⅓OB⃗", [
      ('M1', "OX⃗ = λOB⃗ = λ(a + c)", "Any letter for the scalar", "X is on OB, so OX⃗ = λOB⃗ = λ(a + c) for some scalar λ"),
      ('M1', "OX⃗ = OC⃗ + μCM⃗ with CM⃗ = ½a − c", "", "X is on CM, so OX⃗ = OC⃗ + μCM⃗ = c + μ(½a − c) = ½μa + (1 − μ)c"),
      ('M1', "Equate coefficients of a and of c", "Must have two different scalars. Justification that a and c are not parallel is expected for the final A1", "a and c are not parallel, so the coefficients must match: λ = ½μ and λ = 1 − μ"),
      ('A1', "μ = ⅔, λ = ⅓", "", "½μ = 1 − μ ⇒ μ = ⅔, so λ = ⅓"),
      ('A1', "OX⃗ = ⅓(a + c) = ⅓OB⃗ with conclusion", "AG; must have used both expressions, not assumed λ = ⅓", "OX⃗ = ⅓(a + c) = ⅓OB⃗  AG")]),
   part('(b)', "State the ratio CX : XM.", "2 : 1", [
      ('B1', "CX : XM = 2 : 1", "FT their μ: μ : (1 − μ)", "CX⃗ = μCM⃗ = ⅔CM⃗, so CX : XM = ⅔ : ⅓ = 2 : 1")])],
  "Two-parameter vector argument (beyond the parallelogram-midpoint case). Template traps: 'assuming the result' and 'no concluding statement' (ER p1-jun2018 7(b), p1-jun2025 7(b)).", T))

# ---------------------------------------------------------------- proof-deduction-algebraic
assert sp.expand(n + (n + 1) + (n + 2) - 3 * (n + 1)) == 0
assert sorted({(d * d) % 10 for d in range(10)}) == [0, 1, 4, 5, 6, 9]
assert all((m * m) % 10 == ((m % 10) ** 2) % 10 for m in range(1000))
xx, yy = sp.symbols('xx yy', real=True)
assert sp.expand((xx - yy) ** 2 - (xx ** 2 - 2 * xx * yy + yy ** 2)) == 0

Q.append(q('proof-deduction-algebraic', 'graded', 1, 'P1',
  "In this question you must show detailed reasoning.",
  [part('(a)', "Prove that the sum of any three consecutive integers is divisible by 3.", "n + (n + 1) + (n + 2) = 3(n + 1), and n + 1 is an integer, so the sum is a multiple of 3.", [
      ('M1', "Consecutive integers written as n, n + 1, n + 2 (n an integer) and added", "Numerical examples only score 0: examples are not a proof", "Let the integers be n, n + 1, n + 2, where n is an integer. Sum = 3n + 3"),
      ('A1', "3(n + 1)", "Or n − 1, n, n + 1 giving 3n", "3n + 3 = 3(n + 1)"),
      ('A1', "Conclusion: n + 1 is an integer, so 3(n + 1) is divisible by 3", "Must mention that the bracket is an integer", "n + 1 is an integer, so 3(n + 1) is a multiple of 3. Hence the sum of any three consecutive integers is divisible by 3")])],
  "Template trap list: 'numerical examples are not proof' and 'no statement that the bracket is an integer'. ER p1-jun2019 5(b): 'many lost the final mark by not justifying non-divisibility'; ER p1-jun2023 7(a)(ii) 'poor', with numerical examples used.", T))

Q.append(q('proof-deduction-algebraic', 'exam', 2, 'P1',
  "A student says: 'No square number ends in the digit 7.'",
  [part('(a)', "Explain why the final digit of n² depends only on the final digit of n.", "Write n = 10m + d with d the final digit; n² = 100m² + 20md + d² = 10(10m² + 2md) + d², so n² ends in the same digit as d².", [
      ('B1', "n = 10m + d leading to n² = 10(…) + d²", "Accept a clear explanation in words that the tens and higher digits only contribute multiples of 10", "n = 10m + d, so n² = 100m² + 20md + d² = 10(10m² + 2md) + d². The first part is a multiple of 10, so the final digit of n² is the final digit of d²")]),
   part('(b)', "Prove the student's statement by exhaustion.", "Squares of 0–9 end in 0, 1, 4, 9, 6, 5, 6, 9, 4, 1: never 7.", [
      ('M1', "Consider all ten possible final digits 0 to 9", "All ten cases needed for the A marks; considering only some digits is M0", "By (a), it is enough to square each possible final digit d = 0, 1, …, 9"),
      ('A1', "0, 1, 4, 9, 16, 25, 36, 49, 64, 81 (final digits 0, 1, 4, 9, 6, 5, 6, 9, 4, 1)", "All correct", "d² = 0, 1, 4, 9, 16, 25, 36, 49, 64, 81, with final digits 0, 1, 4, 9, 6, 5, 6, 9, 4, 1"),
      ('A1', "Conclusion: none of these is 7, so no square ends in 7", "Must refer back to all cases", "The possible final digits of a square are 0, 1, 4, 5, 6, 9. 7 is not among them, so no square number ends in 7")])],
  "Proof by exhaustion over cases. ER p1-jun2018 Q5 ('poor'): 'most considered only one form of N or worked backwards'; template poor-rate 0.6 and no old-spec practice.", T))

Q.append(q('proof-deduction-algebraic', 'exam', 3, 'P1',
  "x and y are real numbers.",
  [part('(a)', "Prove that x² + y² ≥ 2xy for all real x and y.", "(x − y)² ≥ 0 ⇒ x² − 2xy + y² ≥ 0 ⇒ x² + y² ≥ 2xy", [
      ('M1', "Start from (x − y)² ≥ 0 because a real square is never negative", "Starting from the result and working to a true statement is M0 unless every step is reversible and this is stated", "(x − y)² ≥ 0 for all real x and y, because the square of a real number is never negative"),
      ('A1', "Expand: x² − 2xy + y² ≥ 0", "", "x² − 2xy + y² ≥ 0"),
      ('A1', "Rearrange to x² + y² ≥ 2xy with conclusion", "AG", "Adding 2xy to both sides: x² + y² ≥ 2xy, for all real x, y  AG")]),
   part('(b)', "Hence prove that a + 1/a ≥ 2 for every positive real number a. State the value of a for which equality holds.", "Put x = √a, y = 1/√a: a + 1/a ≥ 2; equality when a = 1.", [
      ('M1', "Substitute x = √a and y = 1/√a (valid since a > 0)", "Must state why a > 0 matters (√a real) for full marks", "a > 0, so √a is a real number. Put x = √a and y = 1/√a in (a)"),
      ('A1', "a + 1/a ≥ 2·√a·(1/√a) = 2", "AG", "x² + y² = a + 1/a and 2xy = 2√a × 1/√a = 2, so a + 1/a ≥ 2"),
      ('B1', "Equality when a = 1", "Equality in (a) needs x = y, i.e. √a = 1/√a", "Equality needs (x − y)² = 0, i.e. √a = 1/√a, so a = 1")])],
  "Inequality proof by deduction from a known truth. ER p1-jun2023 7(a)(ii) ('poor'): 'very few were fully correct… assuming the result, failing to factorise to (a − b)², or using numerical examples'.", T))

# ---------------------------------------------------------------- disproof-counterexample
def isprime(m):
    return m > 1 and all(m % d for d in range(2, int(m ** .5) + 1))
assert [m for m in range(1, 10) if not isprime(m * m + m + 11)] == []
assert 10 * 10 + 10 + 11 == 121 == 11 * 11
assert all(isprime(m * m - m + 41) for m in range(1, 41)) and 41 * 41 - 41 + 41 == 1681 == 41 ** 2

Q.append(q('disproof-counterexample', 'graded', 1, 'P1',
  "Consider the statement: 'For every positive integer n, n² + n + 11 is prime.'",
  [part('(a)', "Show that the statement is true for n = 1, 2 and 3.", "13, 17, 23 are all prime", [
      ('B1', "13, 17 and 23 found and stated prime", "All three", "n = 1: 13; n = 2: 17; n = 3: 23. All three are prime")]),
   part('(b)', "Prove that the statement is false.", "n = 10 gives 121 = 11 × 11, which is not prime.", [
      ('M1', "A value of n giving a composite number, e.g. n = 10 (121) or n = 11 (143)", "Value must be evaluated", "Try n = 10: 10² + 10 + 11 = 121"),
      ('A1', "Factorisation shown (121 = 11 × 11) and conclusion that the statement is false", "A bare 'not prime' without a factor is A0 (ER p1-jun2019 5(a))", "121 = 11 × 11, so 121 is not prime. One counter-example is enough: the statement is false")]),
   part('(c)', "Explain why (a) does not prove the statement.", "Checking some cases cannot cover every positive integer.", [
      ('E1', "Checking particular values cannot show it holds for all n", "", "A statement about every positive integer is not proved by checking a few of them; (b) shows a case where it fails")])],
  "Counter-example with the factor shown. ER p1-jun2019 5(a): 'some only asserted that their number was not prime without showing a factor'. Template: 4 real parts, 0 old-spec items.", T))

Q.append(q('disproof-counterexample', 'exam', 2, 'P2',
  "",
  [part('(a)', "Prove that the following statement is false: 'The product of two irrational numbers is always irrational.'", "√2 × √2 = 2, and 2 is rational.", [
      ('M1', "Two irrational numbers with a rational product, e.g. √2 and √2, or √2 and √8", "Numbers must actually be irrational: √4 or 1/3 score M0", "√2 is irrational. Take both numbers as √2"),
      ('A1', "Product evaluated as a rational number and conclusion", "e.g. 2 = 2/1 is rational, so the statement is false", "√2 × √2 = 2 = 2/1, which is rational. So the product of two irrationals can be rational: the statement is false")]),
   part('(b)', "Give a counter-example to the statement: 'If x² > 4 then x > 2.'", "x = −3: x² = 9 > 4 but −3 < 2", [
      ('B1', "Any x < −2 with both facts checked", "", "x = −3: x² = 9 > 4, but x = −3 is not greater than 2. So the implication is false")])],
  "ER p2-jun2022 Q3 ('poor'): 'many did not understand irrational numbers, citing recurring decimals or square roots of squares, and fully correct answers were very rare'. Template trap: 'thinking √4 or 1/3 is irrational'.", T))

Q.append(q('disproof-counterexample', 'exam', 2, 'P1',
  "In 1772 Leonhard Euler noticed that the expression n² − n + 41 gives a prime number for every integer n from 1 to 40.",
  [part('(a)', "Without trying values of n one by one, find a value of n for which n² − n + 41 is clearly divisible by 41. Hence prove that the statement 'n² − n + 41 is prime for every positive integer n' is false.", "n = 41: 41² − 41 + 41 = 41² = 1681 = 41 × 41, not prime.", [
      ('M1', "Choose n = 41 (or another multiple of 41, or n = 42) so that every term has a factor 41", "Trial of values without a reason can still score M1 if a correct counter-example is found", "If n = 41, every term contains 41: 41² − 41 + 41"),
      ('A1', "41² − 41 + 41 = 1681 = 41 × 41", "", "= 41² = 1681 = 41 × 41"),
      ('A1', "Conclusion that 1681 is not prime so the statement is false", "", "1681 has factor 41 (other than 1 and itself), so it is not prime. The statement is false")]),
   part('(b)', "Explain why Euler's 40 prime values do not contradict your answer to (a).", "40 true cases do not prove a statement about all positive integers; one counter-example disproves it.", [
      ('E1', "Any number of true cases does not prove 'for every n'; one failure disproves it", "", "The statement claims 'every' positive integer. 40 cases that work do not cover all integers, and the single case n = 41 is enough to make the claim false")])],
  "Choosing a counter-example by reasoning rather than search, with the factor shown. Same evidence as above (p1-jun2019 5(a), p2-jun2022 Q3); provenance included per the learner profile.", T))

# ---------------------------------------------------------------- log-linearise-model
grad = (4.3 - 1.9) / (2.0 - 0.5); icpt = 1.9 - grad * 0.5
close(grad, 1.6); close(icpt, 1.1)
aLL2 = 10 ** 1.1
assert sf(aLL2) == '12.6'
kLL3 = 10 ** 2.35; aLL3 = 10 ** 0.21; tLL3 = (4 - 2.35) / 0.21
assert sf(kLL3) == '224' and sf(aLL3) == '1.62' and sf(tLL3) == '7.86'
import math as m_
nK = (m_.log10(11.86) - m_.log10(1.881)) / (m_.log10(5.203) - m_.log10(1.524))
aK = 1.881 / 1.524 ** nK
assert sf(nK) == '1.50' and sf(aK) == '1.00', (nK, aK)

Q.append(q('log-linearise-model', 'graded', 1, 'P1',
  "A quantity y is modelled by y = k × aˣ, where k and a are positive constants.",
  [part('(a)', "Show that log₁₀ y = x log₁₀ a + log₁₀ k.", "Take log₁₀ of both sides and use log(PQ) = log P + log Q and log(aˣ) = x log a.", [
      ('M1', "Take logs of both sides and use log(PQ) = log P + log Q", "Not log y = x log(ka)", "log₁₀ y = log₁₀(k × aˣ) = log₁₀ k + log₁₀(aˣ)"),
      ('A1', "Use log(aˣ) = x log a to reach the given form", "AG", "log₁₀(aˣ) = x log₁₀ a, so log₁₀ y = x log₁₀ a + log₁₀ k  AG")]),
   part('(b)', "Explain why the graph of log₁₀ y against x is a straight line, and state its gradient and its intercept on the vertical axis.", "Form Y = mX + c with Y = log₁₀ y, X = x; gradient log₁₀ a, intercept log₁₀ k.", [
      ('B1', "Compares with Y = mX + c: gradient log₁₀ a and intercept log₁₀ k, both constants", "Must identify which is gradient and which is intercept", "With Y = log₁₀ y and X = x, this is Y = (log₁₀ a)X + log₁₀ k: a straight line with constant gradient log₁₀ a and vertical intercept log₁₀ k")])],
  "ER p1-jun2022 6(b)(i): 'others used numbers or graphs, or misapplied log laws'; template trap 'log P = t log(ka)'. log-linearise-model has 0 old-spec items, so practice must be written.", T))

Q.append(q('log-linearise-model', 'graded', 2, 'P1',
  "Two variables Q and P are believed to satisfy Q = aPⁿ, where a and n are constants. A graph of log₁₀ Q against log₁₀ P is a straight line passing through the points (0.5, 1.9) and (2.0, 4.3).",
  [part('(a)', "Write log₁₀ Q in terms of log₁₀ P.", "log₁₀ Q = n log₁₀ P + log₁₀ a", [
      ('B1', "log₁₀ Q = log₁₀ a + n log₁₀ P", "", "log₁₀ Q = log₁₀(aPⁿ) = log₁₀ a + n log₁₀ P")]),
   part('(b)', "Find the values of n and a.", "n = 1.6, a = 10^1.1 ≈ 12.6", [
      ('M1', "Gradient of the line = n", "", "n = gradient = (4.3 − 1.9) / (2.0 − 0.5) = 2.4 / 1.5"),
      ('A1', "n = 1.6", "", "n = 1.6"),
      ('M1', "Intercept c found and a = 10^c", "Not a = c; not a = log c", "Intercept: 1.9 = 1.6 × 0.5 + c ⇒ c = 1.1 = log₁₀ a, so a = 10^1.1"),
      ('A1', "a = 12.6 (3 s.f.)", "awrt 12.6", "a = 10^1.1 = 12.589… ≈ 12.6")])],
  "Gradient and intercept from the LINE, then undo the log. ER p1-jun2022 6(b)(iii): candidates who 'solved simultaneous equations from table values, ignoring Hence… scored nothing'; template trap 'forgetting to undo the log (k = 10^intercept)'.", T))

Q.append(q('log-linearise-model', 'exam', 2, 'P2',
  "The number N of bacteria in a culture t hours after the start of an experiment is modelled by N = k × aᵗ, where k and a are constants. A scientist records N at several times, plots log₁₀ N against t and draws a line of best fit. The equation of the line is log₁₀ N = 0.21t + 2.35.",
  [part('(a)', "Find the values of k and a, giving each to 3 significant figures.", "k ≈ 224, a ≈ 1.62", [
      ('M1', "log₁₀ N = t log₁₀ a + log₁₀ k compared with the line", "soi", "log₁₀ N = log₁₀ k + t log₁₀ a, so log₁₀ k = 2.35 and log₁₀ a = 0.21"),
      ('A1', "k = 10^2.35 = 224", "awrt 224", "k = 10^2.35 = 223.87… ≈ 224"),
      ('A1', "a = 10^0.21 = 1.62", "awrt 1.62", "a = 10^0.21 = 1.6218… ≈ 1.62")]),
   part('(b)', "Use the model to find the time at which N first reaches 10 000.", "t ≈ 7.86 hours", [
      ('M1', "log₁₀ 10 000 = 4 substituted into the line (or k aᵗ = 10 000 solved)", "", "N = 10 000 ⇒ log₁₀ N = 4, so 4 = 0.21t + 2.35"),
      ('A1', "t = 7.86 hours", "awrt 7.86; allow 7.85–7.87 from rounded k and a", "t = 1.65 / 0.21 = 7.857… ≈ 7.86 hours")]),
   part('(c)', "Give one reason why the model may not be suitable for predicting N when t = 48.", "Bacteria run out of food/space, so growth slows; t = 48 is far outside the data (extrapolation).", [
      ('E1', "Reason in context, e.g. limited nutrients/space so N cannot grow without limit; or extrapolation well beyond observed times", "Not just 'the model is not accurate'", "The model predicts N grows without limit, but a culture has limited nutrients and space, so growth will slow down. Also t = 48 is far beyond the times used to fit the line")])],
  "ER p2-specimen 5(c) and p1-jun2022 6(b)(iii); ER p1-jun2023 overview: 'Explain answers need to be specific to the question, often in context'.", T))

Q.append(q('log-linearise-model', 'exam', 3, 'P1',
  "In 1619 Johannes Kepler published a law connecting the time T (in years) that a planet takes to orbit the Sun with its mean distance R from the Sun (in astronomical units, AU). The law has the form T = aRⁿ. Data for two planets are: Mars, R = 1.524, T = 1.881; Jupiter, R = 5.203, T = 11.86.",
  [part('(a)', "Show that the model gives a straight line when log₁₀ T is plotted against log₁₀ R.", "log₁₀ T = n log₁₀ R + log₁₀ a: form Y = mX + c.", [
      ('M1', "Logs of both sides with log laws", "", "log₁₀ T = log₁₀(aRⁿ) = log₁₀ a + n log₁₀ R"),
      ('A1', "Compare with Y = mX + c, Y = log₁₀ T, X = log₁₀ R, gradient n, intercept log₁₀ a", "Must name the gradient and intercept", "With Y = log₁₀ T and X = log₁₀ R: Y = nX + log₁₀ a, a straight line with gradient n and intercept log₁₀ a")]),
   part('(b)', "Use the data for Mars and Jupiter to find the values of n and a, giving each to 3 significant figures.", "n ≈ 1.50, a ≈ 1.00", [
      ('M1', "Points (log 1.524, log 1.881) and (log 5.203, log 11.86) found", "awrt (0.183, 0.274) and (0.716, 1.074)", "Points: (log₁₀ 1.524, log₁₀ 1.881) = (0.1830, 0.2744) and (log₁₀ 5.203, log₁₀ 11.86) = (0.7162, 1.0741)"),
      ('M1', "Gradient calculated", "", "n = (1.0741 − 0.2744) / (0.7162 − 0.1830)"),
      ('A1', "n = 1.50", "awrt 1.50", "n = 1.4999… ≈ 1.50"),
      ('A1', "a = 1.00", "Via 10^intercept or a = 1.881 / 1.524ⁿ; awrt 1.00", "log₁₀ a = 0.2744 − 1.50 × 0.1830 ≈ 0, so a = 1.00")]),
   part('(c)', "Interpret the value of a in context.", "a is the orbital period (in years) of a planet at R = 1 AU, i.e. the Earth: 1 year.", [
      ('E1', "When R = 1, T = a: a planet at 1 AU (the Earth) has period 1 year, consistent with a = 1", "", "Putting R = 1 gives T = a. R = 1 AU is the Earth's distance and the Earth's period is 1 year, so a = 1 is exactly what we expect")])],
  "Applies log-linearising to real data (provenance per learner profile). Template has 8 real parts but 0 old-spec items; ER p1-jun2022 6(b)(i) 'mixed'.", T))

# ---------------------------------------------------------------- trig-model-context
c_ = math.degrees(math.acos(-0.4))
t1 = c_ / 15; t2 = (360 - c_) / 15
assert sf(c_, 4) == '113.6' and sf(t1, 3) == '7.57' and sf(t2, 3) == '16.4'
assert f"{int(t1):02d}:{round((t1 % 1) * 60):02d}" == '07:34' and f"{int(t2):02d}:{round((t2 % 1) * 60):02d}" == '16:26'
ang = math.degrees(math.acos(0.75)); tt1 = ang / 18; tt2 = (360 - ang) / 18
under = tt1 + (20 - tt2)
assert sf(ang, 3) == '41.4' and sf(tt1, 3) == '2.30' and sf(under, 3) == '4.60', (ang, tt1, under)
tmax = (360 - 40) / 29
assert sf(tmax, 4) == '11.03'
ang4 = math.degrees(math.acos(-1.5 / 3.2))
ta = (ang4 - 40) / 29; tb = (360 - ang4 - 40) / 29
assert sf(ang4, 4) == '118.0' and sf(ta, 3) == '2.69' and sf(tb, 3) == '6.97', (ang4, ta, tb)

Q.append(q('trig-model-context', 'graded', 1, 'P2',
  "The depth d metres of water at a harbour entrance t hours after midnight is modelled by d = 6 + 2.5 sin(30t)°.",
  [part('(a)', "State the greatest and the least depth of water predicted by the model.", "Greatest 8.5 m, least 3.5 m", [
      ('B1', "8.5 m", "", "−1 ≤ sin(30t)° ≤ 1. Greatest when sin = 1: d = 6 + 2.5 = 8.5 m"),
      ('B1', "3.5 m", "", "Least when sin = −1: d = 6 − 2.5 = 3.5 m")]),
   part('(b)', "Find the time between consecutive high tides predicted by the model.", "12 hours", [
      ('B1', "12 hours", "", "sin repeats every 360°; 30t increases by 360 when t increases by 360/30 = 12, so high tides are 12 hours apart")])],
  "Reading max/min/period from the model. ER p2-jun2023 3(a)(i): 'an incorrect answer of 15 m was not uncommon' (offset given instead of offset + amplitude). Template has 0 old-spec items.", T))

Q.append(q('trig-model-context', 'graded', 2, 'P2',
  "The temperature T °C in a greenhouse t hours after midnight is modelled by T = 12 − 5cos(15t)°, for 0 ≤ t < 24.",
  [part('(a)', "Determine the time of day at which the model predicts the greatest temperature.", "12:00 (t = 12)", [
      ('M1', "Greatest when cos(15t)° = −1, so 15t = 180", "'Determine': the 180° step must be seen; a bare answer scores M0", "T is greatest when cos(15t)° is least, i.e. cos(15t)° = −1, so 15t = 180"),
      ('A1', "t = 12, i.e. midday", "", "t = 12: the greatest temperature (17 °C) is at 12:00")]),
   part('(b)', "Find the two times of day at which the model predicts a temperature of 14 °C. Give your answers to the nearest minute.", "07:34 and 16:26", [
      ('M1', "Rearrange to cos(15t)° = −0.4", "", "14 = 12 − 5cos(15t)° ⇒ cos(15t)° = −0.4"),
      ('A1', "15t = 113.58°", "awrt 113.6", "15t = cos⁻¹(−0.4) = 113.578…°"),
      ('M1', "Second solution 360° − 113.58° = 246.42°", "Degree mode; within 0 ≤ 15t < 360", "Cosine is also −0.4 at 360° − 113.578° = 246.421…°"),
      ('A1', "t = 7.572 and t = 16.43, i.e. 07:34 and 16:26", "Both times needed to nearest minute", "t = 113.578/15 = 7.5719 h = 07:34; t = 246.421/15 = 16.428 h = 16:26")])],
  "ER p2-jun2024 7(a)(ii): under 'Determine' 'bare answers scored M0 and the 360° idea was not always shown'; ER p2-jun2023 3(c): 'many gave only one value of t'.", T))

Q.append(q('trig-model-context', 'exam', 2, 'P2',
  "A point on the rim of a paddle wheel is h metres above the surface of a river, where h = 1.8 − 2.4cos(kt)° and t is the time in seconds. A negative value of h means the point is under the water. The wheel turns at a constant rate and completes one revolution every 20 seconds.",
  [part('(a)', "State the greatest height of the point above the water.", "4.2 m", [
      ('B1', "4.2 m", "", "Greatest when cos(kt)° = −1: h = 1.8 + 2.4 = 4.2 m")]),
   part('(b)', "Find the value of k.", "k = 18", [
      ('B1', "k = 18", "From 20k = 360", "One revolution in 20 s means kt goes from 0 to 360 when t goes from 0 to 20: 20k = 360, k = 18")]),
   part('(c)', "Find the length of time, in each revolution, for which the point is under the water. Give your answer to 3 significant figures.", "4.60 s", [
      ('M1', "h < 0 ⇒ cos(18t)° > 0.75 (or solve h = 0)", "", "Under water when 1.8 − 2.4cos(18t)° < 0, i.e. cos(18t)° > 0.75"),
      ('A1', "18t = 41.41° ⇒ t = 2.301", "awrt 2.30", "cos⁻¹(0.75) = 41.409…°, so 18t = 41.409 ⇒ t = 2.3005 s"),
      ('M1', "Use second solution 360 − 41.41 (t = 17.70) or symmetry (2 × 2.30)", "", "The other solution in one revolution: 18t = 318.59 ⇒ t = 17.699 s. Under water for 0 ≤ t < 2.3005 and 17.699 < t ≤ 20"),
      ('A1', "4.60 s", "awrt 4.60", "Time under water = 2.3005 + (20 − 17.699) = 4.601… ≈ 4.60 s")])],
  "ER p2-jun2023 3(b): 'mishandling cos(150k) = 1 as 150k = 0' and 3(c) 'many gave only one value of t'. Same skills, new context (0 old-spec items).", T))

Q.append(q('trig-model-context', 'exam', 3, 'P2',
  "The height H metres of the tide above a fixed mark is modelled by H = 4.5 + 3.2cos(29t + 40)°, where t is the number of hours after midnight, 0 ≤ t ≤ 24.",
  [part('(a)', "Determine the first time after midnight at which the model predicts a high tide. Give your answer in hours to 2 decimal places.", "t = 11.03 hours", [
      ('M1', "Greatest when 29t + 40 = 360", "Not 29t + 40 = 0 (gives negative t); must show the 360 step", "H is greatest when cos(29t + 40)° = 1. At t = 0 the angle is 40°, so the next time the cosine equals 1 is 29t + 40 = 360"),
      ('A1', "t = 11.03", "awrt 11.03", "t = 320/29 = 11.034… ≈ 11.03 hours")]),
   part('(b)', "Find the two values of t, in the interval 0 ≤ t ≤ 12, for which H = 3.", "t ≈ 2.69 and t ≈ 6.97", [
      ('M1', "cos(29t + 40)° = −1.5/3.2 = −0.46875", "", "3 = 4.5 + 3.2cos(29t + 40)° ⇒ cos(29t + 40)° = −0.46875"),
      ('A1', "29t + 40 = 117.95°", "awrt 118.0", "29t + 40 = cos⁻¹(−0.46875) = 117.95…°"),
      ('M1', "Second angle 360 − 117.95 = 242.05°", "Do not expand cos(29t + 40) as cos 29t + cos 40", "Also 29t + 40 = 360 − 117.95 = 242.05°"),
      ('A1', "t = 2.69 and 6.97", "awrt; both needed", "t = (117.95 − 40)/29 = 2.688 ≈ 2.69; t = (242.05 − 40)/29 = 6.967 ≈ 6.97")]),
   part('(c)', "In reality, the heights of high tides vary from day to day over a two-week cycle. State which constant in the model would need to change to allow for this, and explain why.", "The 3.2 (amplitude): the model gives every high tide the same height 4.5 + 3.2 = 7.7 m.", [
      ('E1', "Amplitude 3.2 is constant so every high tide is 7.7 m; it would need to vary with time", "Must identify the amplitude/3.2", "In the model every high tide has height 4.5 + 3.2 = 7.7 m because the amplitude 3.2 is fixed. To allow the heights to vary, the 3.2 would have to change with time")])],
  "ER p2-jun2024 7(b): 'cos 30x + cos 60 appeared again' and 'insufficient accuracy'; ER p2-jun2024 7(a)(ii): the 360° step under 'Determine'.", T))

# ---------------------------------------------------------------- pure-model-criticise
P = -20 * x ** 2 + 480 * x - 1600
assert sp.solve(sp.diff(P, x), x) == [12] and P.subs(x, 12) == 1280
assert sorted(sp.solve(P, x)) == [4, 20] and sorted(sp.solve(P + 1600, x)) == [0, 24]
Vexp = 18000 * 0.82 ** 5
assert sf(Vexp, 4) == '6673'

Q.append(q('pure-model-criticise', 'graded', 1, 'P2',
  "A gardener models the height h metres of a sunflower t days after planting by h = 0.02t.",
  [part('(a)', "Find the height predicted by the model when t = 200.", "4 m", [
      ('B1', "4 m", "", "h = 0.02 × 200 = 4 m")]),
   part('(b)', "Give a reason why the model is not suitable for large values of t.", "It predicts unlimited growth; real sunflowers stop growing (and die at the end of the season).", [
      ('E1', "Model predicts h increases without limit, but a sunflower stops growing", "Must refer to the model's prediction AND reality; not just 'it is unrealistic'", "The model says h keeps increasing for ever (e.g. 20 m after 1000 days), but a sunflower reaches a maximum height and stops growing")]),
   part('(c)', "Suggest how the model could be refined.", "Use a model whose growth rate decreases so that h approaches a maximum height (or restrict the domain of t).", [
      ('E1', "Specific refinement, e.g. growth rate decreasing so h tends to a maximum, or valid only for 0 ≤ t ≤ T", "Vague answers such as 'change the numbers' get E0", "Use a model in which h increases more slowly as t increases and levels off at a maximum height, or state that the model only applies for t up to the end of the growing season")])],
  "ER p1-nov2021 5(c)/(d) and template trap 'vague refinements (increase the constants)'. Template poor-rate 1.0, 0 old-spec items.", T))

Q.append(q('pure-model-criticise', 'exam', 3, 'P1',
  "The organiser of a concert models the profit £P made when tickets are priced at £x each by P = −20x² + 480x − 1600.",
  [part('(a)', "Find the ticket price that maximises the profit, and the maximum profit, according to the model.", "£12; £1280", [
      ('M1', "dP/dx = −40x + 480 = 0 (or complete the square)", "", "dP/dx = −40x + 480 = 0"),
      ('A1', "x = 12, P = 1280", "Both", "x = 12, P = −20(144) + 480(12) − 1600 = 1280: price £12, profit £1280")]),
   part('(b)', "Find the range of prices for which the model predicts a profit.", "4 < x < 20", [
      ('M1', "Solve P = 0: x² − 24x + 80 = 0", "", "−20x² + 480x − 1600 = 0 ⇒ x² − 24x + 80 = 0"),
      ('A1', "x = 4, x = 20", "", "(x − 4)(x − 20) = 0, x = 4 or 20"),
      ('A1', "4 < x < 20", "Strict inequalities (profit means P > 0)", "The parabola opens downwards, so P > 0 for 4 < x < 20")]),
   part('(c)', "The value P = −1600 when x = 0 represents fixed costs that must be paid even if no tickets are sold. Show that the model predicts a loss of more than £1600 for all prices above £24, and explain why this shows the model is unrealistic for these prices.", "P = −1600 at x = 24 and P < −1600 for x > 24; but the worst possible outcome (selling no tickets) only loses £1600.", [
      ('M1', "Solve P = −1600 ⇒ x(480 − 20x) = 0 ⇒ x = 24 (and P decreasing beyond)", "", "−20x² + 480x − 1600 = −1600 ⇒ −20x(x − 24) = 0 ⇒ x = 0 or 24. For x > 24, −20x(x − 24) < 0, so P < −1600"),
      ('E1', "If no-one buys a ticket the loss is only the £1600 fixed costs, so a loss bigger than £1600 is impossible", "Must compare with the £1600 bound", "At a high price, at worst nobody buys a ticket and the loss is the £1600 fixed cost. A loss greater than £1600 cannot happen, so the model is not valid for x > 24")])],
  "Quantitative criticism of a model. Template trap 'not comparing numbers before concluding'; ER p2-nov2020 7(d) ('poor', 'commonly not attempted').", T))

Q.append(q('pure-model-criticise', 'exam', 2, 'P2',
  "The value £V of a car t years after it was bought new is modelled by V = 18000 − 2400t.",
  [part('(a)', "Find the value of the car after 5 years according to the model.", "£6000", [
      ('B1', "£6000", "", "V = 18000 − 2400 × 5 = 6000")]),
   part('(b)', "Explain why the model is not suitable when t is large.", "V becomes negative for t > 7.5, but a car cannot have a negative value.", [
      ('E1', "V < 0 for t > 7.5 with comment", "Must give the evidence (negative values) not just 'cars lose value'", "V = 0 when t = 7.5 and V < 0 after that, but a car always has a non-negative value (at least its scrap value)")]),
   part('(c)', "A second model is V = 18000 × 0.82ᵗ. The car was actually worth £6500 after 5 years. Determine which model fits this value better.", "Exponential model gives £6673 (error £173) vs £6000 (error £500): exponential is better.", [
      ('M1', "18000 × 0.82⁵ evaluated", "", "18000 × 0.82⁵ = 6673.3… ≈ £6673"),
      ('A1', "Compare both errors (173 and 500) and conclude the second model is better", "Numbers needed for the comparison", "|6673 − 6500| = 173 and |6000 − 6500| = 500, so the second (exponential) model fits better")])],
  "Comparing two models with numbers. ER p2-nov2021 3(b) (model vs data); template trap 'not comparing numbers before concluding'.", T))

# ---------------------------------------------------------------- inequality-region
assert sorted(sp.solve(x ** 2 - (x + 2), x)) == [-1, 2]
assert sorted(sp.solve(x ** 2 - 2 * x - 3 - (x + 1), x)) == [-1, 4]
pt = (2, 1); assert 2 ** 2 - 2 * 2 - 3 <= 1 <= 2 + 1
seg = 25 * math.pi / 4 - 12.5
assert sf(seg) == '7.13', seg

Q.append(q('inequality-region', 'graded', 1, 'P1',
  "The region R is enclosed by the curve y = x² and the line y = 4. The boundaries are included in R.",
  [part('(a)', "Write down two inequalities that together define R.", "y ≥ x² and y ≤ 4", [
      ('B1', "y ≥ x²", "Non-strict because the boundary is included", "R is above (or on) the curve: y ≥ x²"),
      ('B1', "y ≤ 4", "Allow x² ≤ y ≤ 4 as one statement for B1B1", "R is below (or on) the line: y ≤ 4")]),
   part('(b)', "Determine whether the point (1.5, 3) lies in R.", "Yes: 1.5² = 2.25 ≤ 3 ≤ 4", [
      ('B1', "Both inequalities checked and conclusion", "", "x² = 2.25 ≤ 3 and 3 ≤ 4, so both inequalities hold: (1.5, 3) is in R")])],
  "ER p2-jun2024 1(b) ('poor'): 'many gave only an x interval, used R in inequalities, or wrote inequalities reversed or strict'. 0 old-spec items for this template.", T))

Q.append(q('inequality-region', 'graded', 2, 'P2',
  "The region R lies in the first quadrant (x ≥ 0) and is bounded by the y-axis, the curve y = x² and the line y = x + 2. The boundaries are included in R.",
  [part('(a)', "Find the x-coordinate of the point where the curve meets the line in the first quadrant.", "x = 2", [
      ('M1', "x² = x + 2 solved", "", "x² = x + 2 ⇒ x² − x − 2 = 0 ⇒ (x − 2)(x + 1) = 0"),
      ('A1', "x = 2 (x = −1 rejected as not in the first quadrant)", "", "x = 2 (x = −1 is not in the first quadrant)")]),
   part('(b)', "Write down the inequalities that define R.", "x ≥ 0, y ≥ x², y ≤ x + 2", [
      ('B1', "y ≥ x²", "Equations of the boundaries, not labels such as 'C'", "R is above the curve: y ≥ x²"),
      ('B1', "y ≤ x + 2", "", "R is below the line: y ≤ x + 2"),
      ('B1', "x ≥ 0", "Penalise strict inequalities once only", "R is to the right of the y-axis: x ≥ 0")])],
  "ER p2-jun2023 7(b) ('poor'): 'x ≥ 1.25 often given alone, strict inequalities used, or labels instead of inequalities'.", T))

Q.append(q('inequality-region', 'exam', 2, 'P1',
  "The region R is the set of points satisfying both y ≥ x² − 2x − 3 and y ≤ x + 1.",
  [part('(a)', "In this question you must show detailed reasoning. Find the coordinates of the points where the boundaries of R meet.", "(−1, 0) and (4, 5)", [
      ('M1', "x² − 2x − 3 = x + 1 ⇒ x² − 3x − 4 = 0", "", "x² − 2x − 3 = x + 1 ⇒ x² − 3x − 4 = 0"),
      ('A1', "x = −1, x = 4", "Factorisation must be seen (DR)", "(x − 4)(x + 1) = 0 ⇒ x = −1 or x = 4"),
      ('A1', "(−1, 0) and (4, 5)", "", "y = x + 1 gives (−1, 0) and (4, 5)")]),
   part('(b)', "Describe R in words and state, with a reason, whether the boundaries are drawn as solid or broken lines.", "R is the region between the line (above) and the parabola (below), from x = −1 to x = 4; solid lines because both inequalities include equality.", [
      ('B1', "Region on or above the parabola and on or below the line, between x = −1 and x = 4", "", "R lies on or above the parabola and on or below the line; these overlap only between their intersections, x = −1 to x = 4"),
      ('B1', "Solid lines because ≥ and ≤ include the boundary", "", "Both inequalities are non-strict, so the boundary points belong to R: draw solid lines")]),
   part('(c)', "Determine whether the point (2, 1) lies in R.", "Yes", [
      ('B1', "Check both: −3 ≤ 1 and 1 ≤ 3 so in R", "", "x² − 2x − 3 = 4 − 4 − 3 = −3 ≤ 1 and x + 1 = 3 ≥ 1, so (2, 1) is in R")])],
  "ER p1-jun2022 3(c) ('poor'): 'very few shaded the correct region… on the wrong side of line or curve'.", T))

Q.append(q('inequality-region', 'exam', 3, 'P2',
  "The region R consists of the points inside or on the circle x² + y² = 25 that also lie on or above the line x + y = 5.",
  [part('(a)', "Write down two inequalities that define R.", "x² + y² ≤ 25 and x + y ≥ 5", [
      ('B1', "x² + y² ≤ 25", "", "Inside or on the circle: x² + y² ≤ 25"),
      ('B1', "x + y ≥ 5 (or y ≥ 5 − x)", "", "On or above the line: y ≥ 5 − x, i.e. x + y ≥ 5")]),
   part('(b)', "Show that the line meets the circle at (5, 0) and (0, 5).", "Substitute y = 5 − x: 2x² − 10x = 0 ⇒ x = 0, 5.", [
      ('M1', "Substitute y = 5 − x into the circle", "", "x² + (5 − x)² = 25 ⇒ 2x² − 10x + 25 = 25"),
      ('A1', "2x(x − 5) = 0 ⇒ x = 0, 5 giving (0, 5), (5, 0)", "AG", "2x² − 10x = 0 ⇒ 2x(x − 5) = 0 ⇒ x = 0 (y = 5) or x = 5 (y = 0)  AG")]),
   part('(c)', "Find the exact area of R and give its value to 3 significant figures.", "25π/4 − 25/2 ≈ 7.13", [
      ('M1', "Quarter circle minus right-angled triangle", "The radii to (5, 0) and (0, 5) are along the axes, so the angle at O is 90°", "The radii from O to (5, 0) and (0, 5) are perpendicular, so R = quarter of the circle minus triangle with vertices O, (5, 0), (0, 5)"),
      ('A1', "25π/4 − 25/2 ≈ 7.13", "Exact form and awrt 7.13", "Area = ¼π(5²) − ½(5)(5) = 25π/4 − 25/2 = 7.134… ≈ 7.13")])],
  "Region with a non-polynomial boundary and its area. Template evidence as above; ER p2-jun2024 1(b) 'very challenging with few fully correct'.", T))

# ---------------------------------------------------------------- gradient-function-graph
f = x + 4 / x
assert sp.simplify(sp.diff(f, x) - (1 - 4 / x ** 2)) == 0 and sp.solve(sp.diff(f, x), x) == [-2, 2]
fp = 6 - 2 * x
F_ = sp.integrate(fp, x) + 1
assert F_ == 6 * x - x ** 2 + 1

Q.append(q('gradient-function-graph', 'graded', 1, 'P1',
  "The curve y = f(x), where f is a cubic function with a positive coefficient of x³, has a maximum point at (−1, 4) and a minimum point at (2, −3).",
  [part('(a)', "State the x-coordinates of the points where the graph of y = f′(x) meets the x-axis.", "x = −1 and x = 2", [
      ('B1', "−1 and 2", "", "f′(x) = 0 at stationary points, so y = f′(x) meets the x-axis at x = −1 and x = 2 (directly below the turning points)")]),
   part('(b)', "State the set of values of x for which f′(x) < 0.", "−1 < x < 2", [
      ('B1', "−1 < x < 2", "Strict", "f is decreasing between the maximum and the minimum, so f′(x) < 0 for −1 < x < 2")]),
   part('(c)', "Describe the shape of the graph of y = f′(x).", "A ∪-shaped parabola crossing the x-axis at −1 and 2, with its minimum at x = 0.5.", [
      ('B1', "Quadratic, ∪-shaped (positive x² coefficient), roots −1 and 2, vertex at x = ½", "", "f is cubic so f′ is quadratic; the x³ coefficient is positive so f′ has a positive x² coefficient: a ∪-shape through (−1, 0) and (2, 0), symmetric about x = ½")])],
  "ER p1-jun2023 3(a): sketches of f′ 'often curved, modulus-shaped, wrongly signed'; template trap 'root of f′ not directly below the turning point'. 0 old-spec items.", T))

Q.append(q('gradient-function-graph', 'exam', 2, 'P2',
  "The curve C has equation y = x + 4/x for x > 0.",
  [part('(a)', "Find dy/dx.", "1 − 4/x²", [
      ('B1', "dy/dx = 1 − 4x⁻²", "", "y = x + 4x⁻¹ ⇒ dy/dx = 1 − 4x⁻²")]),
   part('(b)', "Describe the key features of the graph of the gradient function y = 1 − 4/x² for x > 0.", "Crosses the x-axis at (2, 0); tends to −∞ as x → 0⁺ (vertical asymptote x = 0); tends to 1 as x → ∞ (horizontal asymptote y = 1); always increasing.", [
      ('B1', "Crosses x-axis at x = 2 only", "", "1 − 4/x² = 0 ⇒ x² = 4 ⇒ x = 2 (x > 0)"),
      ('B1', "Asymptotes x = 0 (going to −∞) and y = 1 (approached from below)", "Both needed", "As x → 0⁺, 4/x² → ∞ so the gradient → −∞; as x → ∞, 4/x² → 0 so the gradient → 1 from below")]),
   part('(c)', "Explain what the point where the graph of the gradient function crosses the x-axis tells you about C.", "C has a stationary point at x = 2; the gradient changes from negative to positive, so it is a minimum (at (2, 4)).", [
      ('E1', "Stationary point at x = 2, gradient changes − to +, so a minimum", "Must give the sign change (or equivalent) for 'minimum'", "At x = 2 the gradient of C is 0, so C has a stationary point there. Just left of 2 the gradient is negative and just right it is positive, so it is a minimum, at (2, 4)")])],
  "ER p2-jun2022 5(b) ('poor'): 'too many vague answers; credit needed… focus on it not meeting the x-axis'. This rehearses linking a gradient-graph feature to the curve.", T))

Q.append(q('gradient-function-graph', 'exam', 2, 'P1',
  "The graph of y = f′(x) is a straight line passing through (0, 6) and (3, 0).",
  [part('(a)', "State the gradient of the graph of y = f″(x).", "0", [
      ('B1', "0", "Not −2: −2 is the value of f″(x), and its graph is a horizontal line", "f′(x) = 6 − 2x, so f″(x) = −2 for every x. The graph of y = f″(x) is the horizontal line y = −2, whose gradient is 0")]),
   part('(b)', "State the x-coordinate of the stationary point of y = f(x) and determine its nature.", "x = 3, maximum", [
      ('B1', "x = 3", "", "f′(x) = 0 at x = 3"),
      ('E1', "Maximum, because f′ changes from positive to negative (or f″ = −2 < 0)", "Reason required", "f″(3) = −2 < 0 (equivalently f′ goes from + to −), so it is a maximum")]),
   part('(c)', "Given also that f(0) = 1, find f(x).", "f(x) = 6x − x² + 1", [
      ('M1', "Integrate 6 − 2x", "", "f(x) = ∫(6 − 2x) dx = 6x − x² + c"),
      ('A1', "c = 1", "", "f(0) = 1 ⇒ c = 1, so f(x) = 6x − x² + 1")])],
  "ER p1-jun2023 3(b): ''2' was common, from the second derivative itself rather than the gradient of that horizontal line'.", T))

# ---------------------------------------------------------------- proportion-model
kT = 2.2 / math.sqrt(1.2)
close(kT * math.sqrt(0.3), 1.1)
L3 = (3.0 / kT) ** 2
assert sf(L3) == '2.23'
assert sf((3.0 / 2.01) ** 2) == '2.23'  # even with rounded k the 3 s.f. answer holds; show premature rounding effect below
assert sf((3.0 / 2.0) ** 2) == '2.25'

Q.append(q('proportion-model', 'graded', 1, 'P1',
  "y is directly proportional to x². When x = 2, y = 12.",
  [part('(a)', "Find an equation connecting y and x.", "y = 3x²", [
      ('M1', "y = kx²", "", "y ∝ x² means y = kx² for a constant k"),
      ('A1', "k = 3", "", "12 = k × 4 ⇒ k = 3, so y = 3x²")]),
   part('(b)', "Find y when x = 5.", "75", [
      ('B1', "75", "FT their k", "y = 3 × 25 = 75")])],
  "Template proportion-model has a single real part (p1-nov2021 Q6) and no old-spec items: this is the first graded rung.", T))

Q.append(q('proportion-model', 'graded', 2, 'P1',
  "The intensity I of light from a lamp is inversely proportional to the square of the distance d from the lamp. When d = 1.5, I = 80.",
  [part('(a)', "Find the value of d when I = 20.", "d = 3", [
      ('M1', "I = k/d²", "", "I = k/d²"),
      ('A1', "k = 180", "", "80 = k/2.25 ⇒ k = 180"),
      ('A1', "d = 3", "Reject d = −3 (a distance)", "20 = 180/d² ⇒ d² = 9 ⇒ d = 3 (distance is positive)")]),
   part('(b)', "State the effect on I of doubling d.", "I is divided by 4", [
      ('B1', "I becomes ¼ of its value", "", "k/(2d)² = ¼ × k/d²: I is divided by 4")])],
  "Inverse-square proportion: on the specification (1.02r, proportional relationships) but not yet in a real H230 paper.", T))

Q.append(q('proportion-model', 'exam', 2, 'P1',
  "The time T seconds for one swing of a pendulum is proportional to the square root of its length L metres. A pendulum of length 1.2 m has T = 2.2.",
  [part('(a)', "Find T when L = 0.3.", "1.1 s", [
      ('M1', "T = k√L and k found", "k = 2.2/√1.2 = 2.008…; keep the exact value", "T = k√L, so k = 2.2/√1.2 = 2.0083…"),
      ('A1', "1.1", "Or by ratio: L is ¼, so T is halved", "T = 2.0083… × √0.3 = 1.1 (exactly, since √(0.3/1.2) = ½)")]),
   part('(b)', "Find the length of a pendulum with T = 3.0. Give your answer to 3 significant figures.", "2.23 m", [
      ('M1', "L = (3/k)² with unrounded k", "Using k = 2 gives 2.25: premature rounding, A0", "√L = 3.0/k ⇒ L = (3.0/2.0083…)²"),
      ('A1', "2.23 m", "awrt 2.23", "L = 2.2314… ≈ 2.23 m")])],
  "ER p1-nov2021 Q6 template trap: 'premature rounding of k'. Here k = 2 would give 2.25 instead of 2.23.", T))

# ---------------------------------------------------------------- optimisation-context
A_ = x * (120 - 2 * x)
assert sp.solve(sp.diff(A_, x), x) == [30] and A_.subs(x, 30) == 1800
r = sp.symbols('r', positive=True)
S = 2 * sp.pi * r ** 2 + 660 / r
rs = sp.solve(sp.diff(S, r), r)[0]
rv = float(rs); Sv = float(S.subs(r, rs))
assert sf(rv) == '3.74' and round(Sv) == 264, (rv, Sv)
assert sp.simplify(rs ** 3 - 165 / sp.pi) == 0
V = x * (30 - 2 * x) ** 2
assert sp.expand(V) == 4 * x ** 3 - 120 * x ** 2 + 900 * x
assert sorted(sp.solve(sp.diff(V, x), x)) == [5, 15] and V.subs(x, 5) == 2000
v = sp.symbols('v', positive=True)
C = 3840 / v + 0.6 * v
vs = sp.solve(sp.diff(C, v), v)[0]
close(float(vs), 80); close(float(C.subs(v, 80)), 96)

Q.append(q('optimisation-context', 'graded', 1, 'P1',
  "A farmer has 120 m of fencing. She uses it to make three sides of a rectangular pen; the fourth side is an existing wall. The two sides perpendicular to the wall each have length x metres.",
  [part('(a)', "Show that the area A m² of the pen is given by A = 120x − 2x².", "Side parallel to wall = 120 − 2x; A = x(120 − 2x)", [
      ('B1', "Side parallel to the wall is 120 − 2x", "", "Fencing used: x + x + (third side) = 120, so the third side is 120 − 2x"),
      ('B1', "A = x(120 − 2x) = 120x − 2x²", "AG", "A = x(120 − 2x) = 120x − 2x²  AG")]),
   part('(b)', "Use calculus to find the maximum area of the pen.", "1800 m² (when x = 30)", [
      ('M1', "dA/dx = 120 − 4x", "", "dA/dx = 120 − 4x"),
      ('M1', "Set dA/dx = 0 and solve", "", "120 − 4x = 0"),
      ('A1', "x = 30", "", "x = 30"),
      ('A1', "Maximum area 1800 m²", "Units required", "A = 120(30) − 2(30²) = 3600 − 1800 = 1800 m². (d²A/dx² = −4 < 0 confirms a maximum.)")])],
  "Building the expression is where marks are lost: ER p2-nov2020 7(a) ('poor'): 'volume often wrong and the surface area result commonly incorrect'; template trap 'wrong expression… loses everything after'.", T))

Q.append(q('optimisation-context', 'exam', 3, 'P2',
  "A closed cylindrical can has radius r cm and height h cm. Its volume is 330 cm³. The total surface area of the can is S cm².",
  [part('(a)', "Show that S = 2πr² + 660/r.", "h = 330/(πr²); S = 2πr² + 2πrh = 2πr² + 660/r", [
      ('B1', "h = 330/(πr²)", "", "Volume: πr²h = 330 ⇒ h = 330/(πr²)"),
      ('M1', "S = 2πr² + 2πrh with their h substituted", "Two circular ends and the curved surface", "S = 2πr² (two ends) + 2πrh (curved surface)"),
      ('A1', "S = 2πr² + 660/r", "AG", "2πr × 330/(πr²) = 660/r, so S = 2πr² + 660/r  AG")]),
   part('(b)', "Use calculus to find the value of r for which S is a minimum, and find this minimum surface area to the nearest cm².", "r ≈ 3.74 cm, S ≈ 264 cm²", [
      ('M1', "Differentiate: dS/dr = 4πr − 660r⁻²", "", "dS/dr = 4πr − 660r⁻²"),
      ('A1', "Correct derivative", "", "dS/dr = 4πr − 660/r²"),
      ('M1', "Set to 0 and solve for r", "", "4πr = 660/r² ⇒ r³ = 165/π"),
      ('A1', "r = 3.74", "awrt 3.74", "r = (165/π)^(1/3) = 3.744… cm"),
      ('A1', "S = 264 cm²", "Nearest cm²", "S = 2π(3.744…)² + 660/3.744… = 264.1… ≈ 264 cm²")]),
   part('(c)', "Show that this value of S is a minimum.", "d²S/dr² = 4π + 1320/r³ > 0", [
      ('M1', "d²S/dr² found and sign considered", "", "d²S/dr² = 4π + 1320r⁻³"),
      ('A1', "Positive (for r > 0) so minimum", "", "At r = 3.744…, d²S/dr² = 4π + 1320/52.5… ≈ 37.7 > 0, so S is a minimum")])],
  "Full optimisation in context. ER p2-nov2020 7(b),(c) ('poor', '(c) commonly not attempted'); template poor-rate 1.0.", T))

Q.append(q('optimisation-context', 'exam', 2, 'P1',
  "An open box is made from a square sheet of card of side 30 cm by cutting a square of side x cm from each corner and folding up the sides.",
  [part('(a)', "Show that the volume V cm³ of the box is given by V = 4x³ − 120x² + 900x.", "V = x(30 − 2x)²", [
      ('B1', "Base side 30 − 2x and V = x(30 − 2x)²", "", "The base is a square of side 30 − 2x and the height is x, so V = x(30 − 2x)²"),
      ('B1', "Expanded to the given form", "AG", "x(900 − 120x + 4x²) = 4x³ − 120x² + 900x  AG")]),
   part('(b)', "Find the maximum volume of the box.", "2000 cm³", [
      ('M1', "dV/dx = 12x² − 240x + 900", "", "dV/dx = 12x² − 240x + 900"),
      ('M1', "Set = 0 and solve", "", "12(x² − 20x + 75) = 0 ⇒ 12(x − 5)(x − 15) = 0"),
      ('A1', "x = 5", "", "x = 5 or x = 15"),
      ('A1', "V = 2000 cm³", "", "V = 5 × 20² = 2000 cm³")]),
   part('(c)', "Explain why the value x = 15 must be rejected.", "x = 15 means cutting the whole sheet: base side 0, so V = 0 (a minimum, not a box).", [
      ('E1', "At x = 15 the base side 30 − 2x is 0 so there is no box (V = 0)", "", "At x = 15, 30 − 2x = 0: the base has zero width and V = 0, so this gives the least volume, not the greatest; also 0 < x < 15 is needed for a box")])],
  "Template traps: 'skipping the x-value and quoting the optimum' and units; ER p2-nov2020 7(b).", T))

Q.append(q('optimisation-context', 'exam', 2, 'P1',
  "The cost £C of a 240 km lorry journey at a constant speed v km h⁻¹ is modelled by C = 3840/v + 0.6v. The first term is the driver's wages; the second is the fuel.",
  [part('(a)', "Find the speed that minimises C and the minimum cost.", "v = 80 km/h, C = £96", [
      ('M1', "dC/dv = −3840v⁻² + 0.6", "", "dC/dv = −3840/v² + 0.6"),
      ('M1', "Set to 0 and solve", "", "0.6 = 3840/v² ⇒ v² = 6400"),
      ('A1', "v = 80", "Reject v = −80 (speed)", "v = 80 km h⁻¹ (v > 0)"),
      ('A1', "C = 96", "", "C = 3840/80 + 0.6 × 80 = 48 + 48 = £96")]),
   part('(b)', "Show that this gives a minimum value of C.", "d²C/dv² = 7680/v³ > 0", [
      ('M1', "Second derivative", "", "d²C/dv² = 7680/v³"),
      ('A1', "Positive at v = 80, so minimum", "", "At v = 80, 7680/512000 = 0.015 > 0, so minimum")]),
   part('(c)', "Give one reason why the lorry may not be driven at this speed in practice.", "e.g. legal speed limits, traffic, fuel cost per km actually depends on speed in a more complicated way.", [
      ('E1', "Reason in context", "", "Speed limits, traffic and hills mean the lorry cannot hold a constant 80 km h⁻¹ for the whole journey")])],
  "Template trap 'unnecessary or unsupported second derivative'; ER p1-nov2021 5(b) (speed for maximum).", T))
