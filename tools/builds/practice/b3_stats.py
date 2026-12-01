from common import *
from scipy.stats import binom
from math import comb, sqrt

Q = []
T = 'scarce-template'

def p4(x):
    return f'{x:.4f}'

# ---------------------------------------------------------------- outliers-check
close(42.5 - 2 * 6.2, 30.1); close(42.5 + 2 * 6.2, 54.9)
assert 29 < 30.1 and 55 > 54.9
iqr = 31 - 18; lo, hi = 18 - 1.5 * iqr, 31 + 1.5 * iqr
close(lo, -1.5); close(hi, 50.5)
cl = [(0, 10, 4), (10, 20, 15), (20, 30, 22), (30, 40, 11), (40, 60, 6), (60, 100, 2)]
nn = sum(f for *_, f in cl)
mean = sum((a + b) / 2 * f for a, b, f in cl) / nn
sd = sqrt(sum(((a + b) / 2) ** 2 * f for a, b, f in cl) / nn - mean ** 2)
up = mean + 2 * sd; low = mean - 2 * sd
est = 6 * (60 - up) / 20 + 2
assert nn == 60 and sf(mean, 4) == '27.33' and sf(sd, 4) == '15.10' and sf(up, 3) == '57.5' and low < 0 and round(est) == 3
sd1 = sd * sqrt(60 / 59); up1 = mean + 2 * sd1
assert round(6 * (60 - up1) / 20 + 2) == 3

Q.append(q('outliers-check', 'graded', 1, 'P1',
  "A data set has mean 42.5 and standard deviation 6.2. An outlier is defined as a value more than 2 standard deviations from the mean.",
  [part('(a)', "Find the range of values that are not outliers.", "30.1 to 54.9", [
      ('M1', "42.5 ± 2 × 6.2", "", "Limits = mean ± 2 × sd = 42.5 ± 12.4"),
      ('A1', "30.1 and 54.9", "", "Lower limit 30.1, upper limit 54.9: values from 30.1 to 54.9 are not outliers")]),
   part('(b)', "The smallest value in the data is 29 and the largest is 55. State, with a reason, whether either of these is an outlier.", "Both are outliers", [
      ('B1', "Both: 29 < 30.1 and 55 > 54.9", "Both ends must be checked", "29 < 30.1, so 29 is an outlier; 55 > 54.9, so 55 is an outlier")])],
  "Using the rule stated in the question at BOTH ends. ER p1-jun2023 10(c) ('poor'): 'few used mean ± 2 standard deviations as instructed'; template has 3 real parts and 1 old-spec item.", T))

Q.append(q('outliers-check', 'exam', 2, 'P1',
  "The masses, in grams, of a sample of apples have lower quartile 118 g and upper quartile 131 g. The lightest apple has mass 103 g and the heaviest has mass 152 g. An outlier is defined as a value more than 1.5 × IQR below the lower quartile or above the upper quartile.",
  [part('(a)', "Determine whether there are any outliers.", "Limits 98.5 and 150.5: 152 is an outlier; 103 is not.", [
      ('B1', "IQR = 13", "", "IQR = 131 − 118 = 13"),
      ('M1', "Limits 118 − 1.5 × 13 and 131 + 1.5 × 13", "", "Lower limit 118 − 19.5 = 98.5; upper limit 131 + 19.5 = 150.5"),
      ('A1', "98.5 and 150.5", "", "98.5 and 150.5"),
      ('A1', "152 > 150.5 is an outlier; 103 > 98.5 is not", "Both ends must be checked with a conclusion", "152 > 150.5, so the heaviest apple is an outlier. 103 > 98.5, so there is no outlier at the lower end")]),
   part('(b)', "A student says the 152 g apple should be removed from the data. Give a reason why this may not be appropriate.", "It may be a genuine (correctly recorded) large apple; remove only if it is an error.", [
      ('E1', "Outliers should only be removed if they are errors; a 152 g apple is plausible", "Context required", "An apple of 152 g is quite possible, so the value is probably genuine. Only values known to be errors should be removed")])],
  "ER p1-jun2025 9(d) ('poor'): 'many used other outlier rules or a median-based variant, or checked only one data set or one end'.", T))

Q.append(q('outliers-check', 'exam', 3, 'P1',
  "The times, t minutes, that 60 customers spent in a shop are summarised below.\n0 ≤ t < 10: 4; 10 ≤ t < 20: 15; 20 ≤ t < 30: 22; 30 ≤ t < 40: 11; 40 ≤ t < 60: 6; 60 ≤ t < 100: 2.",
  [part('(a)', "Calculate estimates of the mean and the standard deviation of t.", "Mean ≈ 27.3, sd ≈ 15.1", [
      ('B1', "Mean 27.3", "Midpoints 5, 15, 25, 35, 50, 80; BC", "Using class midpoints 5, 15, 25, 35, 50, 80: mean = 1640/60 = 27.33…"),
      ('B1', "sd 15.1", "awrt 15.1; allow 15.2 (divisor n − 1)", "Σfx² = 58500, so sd = √(58500/60 − 27.33…²) = 15.10…")]),
   part('(b)', "An outlier is defined as a value more than 2 standard deviations from the mean. Use your answers to (a) to estimate the number of outliers in the data.", "About 3", [
      ('M1', "Limits mean ± 2 sd", "", "Limits: 27.33 ± 2 × 15.10 = −2.86 and 57.53"),
      ('A1', "No lower outliers since lower limit < 0", "", "The lower limit is negative and no time is negative, so there are no low outliers"),
      ('M1', "Proportion of 40–60 class above 57.5 (assuming values spread evenly) plus the 60–100 class", "", "Above 57.53: in 40 ≤ t < 60, (60 − 57.53)/20 × 6 = 0.74 customers; all 2 in 60 ≤ t < 100"),
      ('A1', "About 3 outliers", "Must give a whole-number estimate", "Estimated number ≈ 0.74 + 2 = 2.74, i.e. about 3 outliers")])],
  "Exactly the step ER p1-jun2023 10(c) says was missed: 'many correct limit-finders did not estimate the number of outliers'.", T))

# ---------------------------------------------------------------- sampling-methods
nums = [512, 907, 33, 846, 512, 271, 640, 118]
chosen = []
for v_ in nums:
    if 1 <= v_ <= 840 and v_ not in chosen:
        chosen.append(v_)
assert chosen[:5] == [512, 33, 271, 640, 118]
assert 600 * 0 == 0 and 50 * 360 // 600 == 30 and 50 * 240 // 600 == 20

Q.append(q('sampling-methods', 'graded', 1, 'P1',
  "A gym has 840 members, numbered 001 to 840. The manager wants a simple random sample of 5 members. She uses this list of random three-digit numbers, reading from the left: 512 907 033 846 512 271 640 118 395",
  [part('(a)', "Write down the member numbers of the five members selected.", "512, 033, 271, 640, 118", [
      ('M1', "Numbers above 840 ignored (907, 846)", "", "907 and 846 are greater than 840, so they do not correspond to a member: ignore them"),
      ('M1', "Repeat of 512 ignored", "", "The second 512 is a repeat; a member cannot be chosen twice, so ignore it"),
      ('A1', "512, 033, 271, 640, 118", "In this order", "Selected: 512, 033, 271, 640, 118")]),
   part('(b)', "Explain why this is a simple random sample.", "Every possible group of 5 members is equally likely to be chosen.", [
      ('E1', "Every member (every possible sample of 5) has the same chance of selection", "", "Each member is equally likely to be selected, and every possible set of 5 members has the same chance of being the sample")])],
  "ER p1-nov2021 10(c)(ii) (why a number was omitted) and template trap 'using out-of-range random numbers'. 7 real parts, 1 old-spec item.", T))

Q.append(q('sampling-methods', 'exam', 2, 'P1',
  "A sixth-form college has 600 students: 360 in Year 12 and 240 in Year 13. The principal wants to survey 50 students about a proposed change to the timetable for Year 13 study periods.",
  [part('(a)', "Find the number of Year 12 students in a stratified sample of 50, stratified by year group.", "30", [
      ('B1', "30", "Year 13: 20", "360/600 × 50 = 30 Year 12 students (and 240/600 × 50 = 20 Year 13)")]),
   part('(b)', "Give one advantage, in this context, of a stratified sample over a simple random sample.", "Guarantees both year groups are represented in proportion; their views on a Year-13 timetable change are likely to differ.", [
      ('E1', "Both year groups represented in proportion, AND reason linked to the context (Year 13 most affected / views differ by year)", "Generic 'more accurate/representative' alone scores E0", "A simple random sample might, by chance, contain few Year 13 students, but they are the ones most affected by the change. Stratifying guarantees 20 Year 13 students and 30 Year 12, in proportion")]),
   part('(c)', "A teacher suggests asking the first 50 students who arrive at the library. Explain why this sample is unlikely to be representative.", "Library users at that time are not typical (e.g. those with free study periods now, or more studious students); not every student has an equal chance.", [
      ('E1', "Specific reason in context", "Not just 'it is not random'", "Students in the library early are likely to be those with study periods or who study more, so their views on study periods may differ from other students; many students have no chance of being chosen")])],
  "ER p1-jun2018 9(i) ('poor'): answers 'too generic, such as more accurate or more representative, without reference to the context'; ER p1-jun2024 13(a): 'generic not random answers scored nothing'.", T))

Q.append(q('sampling-methods', 'exam', 2, 'P1',
  "A researcher wants to estimate the proportion of adults in a town who cycle to work. She stands outside the railway station between 7.30 am and 8.30 am on a Monday and asks every tenth adult who passes.",
  [part('(a)', "Explain why this sample is likely to be biased.", "People at the station at that time are mostly train commuters, so cyclists are under-represented (and home workers are excluded).", [
      ('E1', "Reason in context: station users are mainly commuting by train, so likely under-estimate cycling", "", "People passing the station in the morning rush are mostly travelling to work by train, so cyclists (and people who work at home) are likely to be under-represented")]),
   part('(b)', "Describe how she could obtain a simple random sample of 100 adults in the town.", "List all adults (e.g. electoral register), number them, choose 100 different numbers using random numbers, ignoring repeats/out-of-range.", [
      ('B1', "Sampling frame: a list of all adults (e.g. the electoral register), numbered", "", "Obtain a list of all adults in the town, such as the electoral register, and number them 1 to N"),
      ('B1', "Use random numbers to choose 100 different numbers; ignore repeats", "", "Use a random number generator to choose 100 different numbers between 1 and N, ignoring repeats, and survey those adults")])],
  "ER p1-jun2018 9(ii) ('poor'): 'many answers simply said the school may be unrepresentative without suggesting why'. Context links to the LDS travel-to-work variable.", T))

# ---------------------------------------------------------------- binomial-expansion-distribution-link
v1 = comb(6, 2) * 0.7 ** 4 * 0.3 ** 2
assert p4(v1) == '0.3241'
assert comb(10, 4) == comb(10, 6) == 210
v3 = 210 * 0.6 ** 6 * 0.4 ** 4
assert sf(v3) == '0.251'
assert abs(binom.pmf(4, 10, 0.4) - v3) < 1e-12 and abs(binom.pmf(6, 10, 0.6) - v3) < 1e-12
import sympy as sp
p = sp.symbols('p')
assert [s for s in sp.solve(4 * p ** 3 * (1 - p) - p ** 4, p) if s != 0] == [sp.Rational(4, 5)]

Q.append(q('binomial-expansion-distribution-link', 'graded', 1, 'P1',
  "The random variable X has the distribution B(6, 0.3).",
  [part('(a)', "Write down an expression of the form (a + b)ⁿ whose expansion has terms that give the probabilities P(X = 0), P(X = 1), …, P(X = 6).", "(0.7 + 0.3)⁶", [
      ('B1', "(0.7 + 0.3)⁶", "Accept (0.3 + 0.7)⁶", "The term in 0.3ʳ is ⁶Cᵣ 0.7^(6−r) 0.3ʳ = P(X = r), so use (0.7 + 0.3)⁶")]),
   part('(b)', "Write down the term of this expansion that gives P(X = 2), and evaluate it.", "⁶C₂ × 0.7⁴ × 0.3² = 0.324", [
      ('M1', "⁶C₂ 0.7⁴ 0.3²", "", "P(X = 2) = ⁶C₂ × 0.7⁴ × 0.3²"),
      ('A1', "0.324", "awrt 0.324", "= 15 × 0.2401 × 0.09 = 0.324135 ≈ 0.324")])],
  "ER p1-jun2022 9(a)(ii): some answers 'revealed no grasp of the link between binomial distribution and binomial expansion'. Template: 5 real parts, 0 old-spec items.", T))

Q.append(q('binomial-expansion-distribution-link', 'exam', 2, 'P1',
  "A biased coin shows heads with probability p, where 0 < p < 1, and tails with probability q = 1 − p. The coin is thrown 4 times.",
  [part('(a)', "Expand (q + p)⁴.", "q⁴ + 4q³p + 6q²p² + 4qp³ + p⁴", [
      ('B1', "q⁴ + 4q³p + 6q²p² + 4qp³ + p⁴", "", "(q + p)⁴ = q⁴ + 4q³p + 6q²p² + 4qp³ + p⁴")]),
   part('(b)', "Explain, with reference to your expansion, why the probabilities of 0, 1, 2, 3 and 4 heads add up to 1.", "The terms are these probabilities and their sum is (q + p)⁴ = 1⁴ = 1.", [
      ('E1', "The five terms are P(0 heads), …, P(4 heads) and sum to (q + p)⁴ = 1⁴ = 1", "Must use q + p = 1", "The term ⁴Cᵣ q^(4−r) pʳ is P(r heads). Their sum is (q + p)⁴, and q + p = 1, so the sum is 1⁴ = 1")]),
   part('(c)', "Given that the probability of exactly 3 heads is equal to the probability of 4 heads, find p.", "p = 0.8", [
      ('M1', "4qp³ = p⁴ with q = 1 − p", "", "4(1 − p)p³ = p⁴"),
      ('A1', "p = 0.8", "p = 0 rejected", "Divide by p³ (p ≠ 0): 4 − 4p = p ⇒ p = 0.8")])],
  "ER p1-jun2024 4(b)(i) ('mixed'): 'many treated it as a probability question and gave conditions such as independence' instead of a + b = 1.", T))

Q.append(q('binomial-expansion-distribution-link', 'exam', 3, 'P1',
  "The expression 210 × 0.6⁶ × 0.4⁴ is one term in the expansion of (a + b)¹⁰ and gives a probability for a random variable X with a binomial distribution.",
  [part('(a)', "State a condition that a and b must satisfy for the terms of (a + b)¹⁰ to be binomial probabilities.", "a + b = 1 (with a, b ≥ 0)", [
      ('B1', "a + b = 1", "Not 'trials independent' (that is a condition on the situation, not on a and b)", "a + b = 1 (and both are between 0 and 1), so the terms add to 1")]),
   part('(b)', "State a possible distribution for X, including its parameters, and the probability that the term represents.", "X ~ B(10, 0.4), P(X = 4) [or X ~ B(10, 0.6), P(X = 6)]", [
      ('B1', "B(10, 0.4) (or B(10, 0.6))", "", "210 = ¹⁰C₄ = ¹⁰C₆, so the term is ¹⁰C₄ 0.6⁶ 0.4⁴. Take X ~ B(10, 0.4)"),
      ('B1', "Consistent probability: P(X = 4) for B(10, 0.4), or P(X = 6) for B(10, 0.6)", "Must match the distribution chosen", "Then the term is P(X = 4). (Equally, with X ~ B(10, 0.6) it is P(X = 6).)")]),
   part('(c)', "Evaluate the term.", "0.251", [
      ('B1', "0.251", "awrt 0.251", "210 × 0.046656 × 0.0256 = 0.25082… ≈ 0.251")])],
  "ER p1-jun2024 4(b)(ii) ('poor'): 'relatively few gained both marks; many identified n = 12 but few found the probability correctly'.", T))

# ================================================================ HYPOTHESIS TESTS
H = 'binomial-ht'
P_ge10 = 1 - binom.cdf(9, 40, 0.15)
assert p4(P_ge10) == '0.0672' and P_ge10 > 0.05 and p4(binom.pmf(10, 40, 0.15)) == '0.0373'
P_le16 = binom.cdf(16, 25, 0.8)
assert p4(P_le16) == '0.0468' and P_le16 < 0.05
P_ge22 = 1 - binom.cdf(21, 60, 0.25)
assert p4(P_ge22) == '0.0298' and 0.025 < P_ge22 < 0.05
c7, c8 = binom.cdf(7, 30, 0.4), binom.cdf(8, 30, 0.4)
assert p4(c7) == '0.0435' and p4(c8) == '0.0940'
l5, l6 = binom.cdf(5, 20, 0.5), binom.cdf(6, 20, 0.5)
assert p4(l5) == '0.0207' and p4(l6) == '0.0577' and p4(2 * l5) == '0.0414'
e1 = binom.pmf(14, 25, 0.4); e2 = 1 - binom.cdf(13, 25, 0.4)
assert p4(e1) == '0.0434' and p4(e2) == '0.0778'
s11, s12 = binom.cdf(11, 60, 0.3), binom.cdf(12, 60, 0.3)
assert p4(s11) == '0.0295' and p4(s12) == '0.0568'

HYP_G = "Subtract B1 for each error: undefined p or 'probability' instead of 'population proportion'; hypotheses in words only; X or x used in hypotheses (B0B0); wrong tail"

Q.append(q('ht-binomial-test', 'graded', 1, 'P1',
  "In the past, 15% of customers at a café bought a dessert. After a new menu was introduced, the manager believes the proportion has increased. She takes a random sample of 40 customers and records the number, X, who buy a dessert.",
  [part('(a)', "State suitable null and alternative hypotheses for a test of the manager's belief.", "H₀: p = 0.15, H₁: p > 0.15, p = population proportion of customers who buy a dessert", [
      ('B1', "H₀: p = 0.15 with p defined as the population proportion of customers who buy a dessert", HYP_G, "H₀: p = 0.15, where p is the proportion of ALL customers (the population) who buy a dessert"),
      ('B1', "H₁: p > 0.15", "One-tailed because she believes it has increased", "H₁: p > 0.15 (one-tailed: the claim is an increase)")]),
   part('(b)', "State the distribution of X if the null hypothesis is true.", "B(40, 0.15)", [
      ('B1', "X ~ B(40, 0.15)", "", "If H₀ is true, X ~ B(40, 0.15)")])],
  "Hypotheses alone. ER p1-jun2025 12(a): 'the commonest error was not defining the parameter'; ht-binomial-test is the biggest template (13 parts, 10 sessions).", H))

Q.append(q('ht-binomial-test', 'graded', 2, 'P1',
  "This question continues the café context: H₀: p = 0.15, H₁: p > 0.15, where p is the population proportion of customers who buy a dessert. In the random sample of 40 customers, 10 bought a dessert.",
  [part('(a)', "Carry out the test at the 5% significance level.", "P(X ≥ 10) = 0.0672 > 0.05: do not reject H₀; insufficient evidence that the proportion has increased.", [
      ('M1', "B(40, 0.15) and X = 10 used", "Correct distribution and value soi", "Under H₀, X ~ B(40, 0.15); observed x = 10"),
      ('A1', "P(X ≥ 10) = 0.0672", "BC; allow 2 s.f. 0.067. Not P(X = 10) (= 0.0373) and not P(X > 10)", "P(X ≥ 10) = 1 − P(X ≤ 9) = 1 − 0.9328 = 0.0672"),
      ('A1', "Comparison 0.0672 > 0.05", "Explicit comparison required", "0.0672 > 0.05"),
      ('M1', "Do not reject H₀", "Dependent on a tail probability. Not 'accept H₁'", "So do not reject H₀"),
      ('A1', "Insufficient evidence that the proportion of customers buying dessert has increased", "In context, non-definite: not 'the proportion has not increased' / 'is 0.15'", "There is insufficient evidence at the 5% level to suggest that the proportion of customers who buy a dessert has increased")])],
  "Non-rejection conclusion wording. ER p1-jun2022 9(b): marks lost for 'wrong tail or point probability, or a definite or reversed conclusion'.", H))

Q.append(q('ht-binomial-test', 'exam', 2, 'P1',
  "A seed company claims that 80% of its tomato seeds germinate. A gardener suspects the true proportion is lower. She plants a random sample of 25 seeds and 16 germinate.",
  [part('(a)', "Test, at the 5% significance level, whether the gardener's suspicion is justified.", "P(X ≤ 16) = 0.0468 < 0.05: reject H₀; sufficient evidence that the proportion is less than 0.8.", [
      ('B1', "H₀: p = 0.8 with p defined", HYP_G, "H₀: p = 0.8, where p is the population proportion of the company's tomato seeds that germinate"),
      ('B1', "H₁: p < 0.8", "", "H₁: p < 0.8"),
      ('M1', "B(25, 0.8) and X = 16", "", "Under H₀, X ~ B(25, 0.8), X = number germinating; x = 16"),
      ('A1', "P(X ≤ 16) = 0.0468", "BC; allow 0.047", "P(X ≤ 16) = 0.0468"),
      ('A1', "0.0468 < 0.05", "", "0.0468 < 0.05"),
      ('M1', "Reject H₀", "", "Reject H₀"),
      ('A1', "Sufficient evidence that fewer than 80% of seeds germinate", "In context, not definite (not 'the claim is wrong')", "There is sufficient evidence at the 5% level to suggest that the proportion of seeds that germinate is less than 0.8")])],
  "Lower-tail full test. ER p1-nov2020 10(a): 'common errors were undefined p, using P(X = 1) instead of P(X ≤ 1), and definite conclusions'.", H))

Q.append(q('ht-binomial-test', 'exam', 2, 'P1',
  "A spinner has four equal sectors, one of which is red. Ali thinks the spinner is biased, but he does not know whether red will come up more or less often than expected. He spins it 60 times and red comes up 22 times.",
  [part('(a)', "Test at the 5% significance level whether the spinner is biased with respect to red.", "Two-tailed: P(X ≥ 22) = 0.0298 > 0.025: do not reject H₀; insufficient evidence of bias.", [
      ('B1', "H₀: p = 0.25 with p defined", HYP_G, "H₀: p = 0.25, where p is the probability that the spinner lands on red"),
      ('B1', "H₁: p ≠ 0.25", "Two-tailed because the direction is not known", "H₁: p ≠ 0.25 (two-tailed)"),
      ('M1', "B(60, 0.25), X = 22, upper tail because 22 > 15 = expected", "", "Under H₀, X ~ B(60, 0.25); E(X) = 15 and 22 > 15, so use the upper tail"),
      ('A1', "P(X ≥ 22) = 0.0298", "BC", "P(X ≥ 22) = 1 − P(X ≤ 21) = 0.0298"),
      ('A1', "Compare with 0.025 (or 2 × 0.0298 = 0.0596 with 0.05)", "Comparing 0.0298 with 0.05 is A0 and leads to the wrong decision", "Two-tailed at 5%: compare with 2.5%. 0.0298 > 0.025"),
      ('M1', "Do not reject H₀", "", "Do not reject H₀"),
      ('A1', "Insufficient evidence that the spinner is biased (with respect to red)", "Non-definite", "There is insufficient evidence at the 5% level to suggest that the probability of red is not 0.25")])],
  "Two-tailed comparison with α/2. Template trap 'two-tailed test compared with α instead of α/2': here doing so would wrongly reject (0.0298 < 0.05).", H))

Q.append(q('ht-binomial-test', 'exam', 2, 'P1',
  "Over many years, 40% of learners on a driving course have failed their first driving test. A new instructor claims that her method reduces this proportion. A test of H₀: p = 0.4 against H₁: p < 0.4 is to be carried out, where p is the population proportion of her learners who fail their first test. A random sample of 30 of her learners is taken and the number X who fail their first test is recorded.",
  [part('(a)', "Find the critical region for the test at the 5% significance level. Show the values of any relevant probabilities.", "X ≤ 7 (P(X ≤ 7) = 0.0435, P(X ≤ 8) = 0.0940)", [
      ('M1', "B(30, 0.4) and lower-tail cumulative probabilities near 0.05", "", "Under H₀, X ~ B(30, 0.4). Look for the largest c with P(X ≤ c) ≤ 0.05"),
      ('A1', "P(X ≤ 7) = 0.0435 and P(X ≤ 8) = 0.0940 both seen", "Both probabilities needed", "P(X ≤ 7) = 0.0435 ≤ 0.05 but P(X ≤ 8) = 0.0940 > 0.05"),
      ('A1', "Critical region X ≤ 7", "Not P(X ≤ 7); must be stated in terms of X", "Critical region: X ≤ 7 (i.e. {0, 1, …, 7})")]),
   part('(b)', "State the actual significance level of the test.", "0.0435 (4.35%)", [
      ('B1', "0.0435", "FT their critical region", "Actual significance level = P(X ≤ 7 | p = 0.4) = 0.0435 = 4.35%")]),
   part('(c)', "In the sample, 9 of her learners fail their first test. State the conclusion of the test in context.", "9 not in CR: do not reject H₀; insufficient evidence that her method reduces the proportion failing.", [
      ('M1', "9 is not in the critical region so do not reject H₀", "", "9 is not in the critical region X ≤ 7, so do not reject H₀"),
      ('A1', "Insufficient evidence that the proportion of her students who fail first time is less than 0.4", "In context; non-definite", "There is insufficient evidence at the 5% level to suggest that her students fail first time less often than 40%")])],
  "Critical region with both boundary probabilities and the actual significance level. ER p1-nov2021 12(c): find the rejection region 'showing probabilities'.", H))

Q.append(q('ht-binomial-test', 'exam', 3, 'P1',
  "A coin is to be tested for bias. It is thrown 20 times and the number of heads, X, is recorded. The hypotheses are H₀: p = 0.5 and H₁: p ≠ 0.5, where p is the probability that the coin shows heads. The significance level is 10%.",
  [part('(a)', "Find the critical region for the test.", "X ≤ 5 or X ≥ 15", [
      ('M1', "Each tail at most 0.05", "Two-tailed: 5% in each tail", "Two-tailed at 10%, so each tail has probability at most 0.05"),
      ('A1', "P(X ≤ 5) = 0.0207 and P(X ≤ 6) = 0.0577", "", "P(X ≤ 5) = 0.0207 ≤ 0.05, P(X ≤ 6) = 0.0577 > 0.05, so lower tail X ≤ 5"),
      ('A1', "By symmetry P(X ≥ 15) = 0.0207; P(X ≥ 14) = 0.0577", "", "B(20, 0.5) is symmetric: P(X ≥ 15) = 0.0207, P(X ≥ 14) = 0.0577, so upper tail X ≥ 15"),
      ('A1', "X ≤ 5 or X ≥ 15", "", "Critical region: X ≤ 5 or X ≥ 15")]),
   part('(b)', "Find the actual significance level of the test.", "0.0414", [
      ('B1', "0.0414", "", "P(X ≤ 5) + P(X ≥ 15) = 0.0207 + 0.0207 = 0.0414 = 4.14%")]),
   part('(c)', "Explain why the actual significance level is not equal to 10%.", "X is discrete, so the tail probabilities jump in steps and cannot be made exactly 0.05 each.", [
      ('E1', "X is discrete so tail probabilities cannot equal exactly 5%", "", "X can only take whole-number values, so the cumulative probabilities jump (0.0207 to 0.0577); no critical value gives exactly 0.05 in each tail")])],
  "Two-tailed critical region. Template variation 'critical/rejection region' plus 'two-tailed (compare with α/2)'.", H))

Q.append(q('ht-binomial-test', 'exam', 2, 'P1',
  "It is known that 40% of students at a large college walk to college. Mia believes the proportion is now higher. She asks 25 students and finds that 14 walk. She carries out a test of H₀: p = 0.4 against H₁: p > 0.4 at the 5% level. Her working is: 'P(X = 14) = 0.0434 < 0.05, so reject H₀. The proportion of students who walk has increased.'",
  [part('(a)', "Explain why Mia's probability calculation is not appropriate, and find the correct probability.", "Must use P(X ≥ 14) (the observed value or anything more extreme) = 0.0778.", [
      ('E1', "Should use P(X ≥ 14): probability of a result at least as extreme as that observed", "Not just 'use cumulative'; must name the correct inequality", "A single value has a small probability whatever happens. The test needs the probability of 14 or MORE, P(X ≥ 14)"),
      ('B1', "P(X ≥ 14) = 0.0778", "BC", "P(X ≥ 14) = 1 − P(X ≤ 13) = 0.0778")]),
   part('(b)', "State the correct conclusion.", "0.0778 > 0.05: do not reject H₀; insufficient evidence that the proportion has increased.", [
      ('B1', "Do not reject H₀ with insufficient evidence in context", "", "0.0778 > 0.05, so do not reject H₀: insufficient evidence at the 5% level that the proportion of students who walk is greater than 0.4")]),
   part('(c)', "Give two other criticisms of Mia's conclusion.", "Definite wording ('has increased') is never justified by a test; and the sample may not be random (e.g. her friends), so the test may not be valid.", [
      ('E1', "Conclusion should not be definite: a test gives evidence, not proof", "", "Even if H₀ were rejected, a test only gives evidence: say 'there is evidence to suggest…', not 'has increased'"),
      ('E1', "Sample must be random for the binomial model/test to be valid (e.g. friends who live nearby)", "Context needed", "If the 25 were, for example, her friends (who may live near each other), the sample is not random, so the conclusion may not be valid for the whole college")])],
  "ER p1-jun2023 11(a) ('mixed'): 'many did not spot the = instead of ≥ error'; ER p1-jun2025 12(b): 'many lost the final mark for definite or unsupported conclusions'.", H))

Q.append(q('ht-binomial-test', 'exam', 3, 'P1',
  "Before a new spam filter was installed, 30% of the emails reaching a company's inboxes were spam. After installation, a random sample of 60 emails reaching inboxes is taken and the number X that are spam is counted. A test is carried out at the 5% significance level to see whether the proportion of spam has decreased.",
  [part('(a)', "State the hypotheses and find the critical region.", "H₀: p = 0.3, H₁: p < 0.3; CR X ≤ 11", [
      ('B1', "H₀: p = 0.3, H₁: p < 0.3, p = population proportion of emails reaching inboxes that are spam", HYP_G, "H₀: p = 0.3, H₁: p < 0.3, where p is the proportion of all emails reaching inboxes that are spam"),
      ('M1', "B(60, 0.3) with lower-tail probabilities", "", "Under H₀, X ~ B(60, 0.3)"),
      ('A1', "P(X ≤ 11) = 0.0295, P(X ≤ 12) = 0.0568", "", "P(X ≤ 11) = 0.0295 ≤ 0.05; P(X ≤ 12) = 0.0568 > 0.05"),
      ('A1', "X ≤ 11", "", "Critical region X ≤ 11")]),
   part('(b)', "In the sample, 12 emails are spam. Complete the test.", "12 not in CR: do not reject H₀; insufficient evidence of a decrease.", [
      ('M1', "12 not in critical region ⇒ do not reject H₀", "", "12 is not in X ≤ 11, so do not reject H₀"),
      ('A1', "Insufficient evidence that the proportion of spam has decreased", "Non-definite, in context", "There is insufficient evidence at the 5% level to suggest that the proportion of spam reaching inboxes has decreased")]),
   part('(c)', "The 60 emails were the first 60 to arrive on one morning. Explain why the binomial model might not be valid.", "Emails in one batch are not independent (e.g. one spam campaign sends many at once), and the probability may vary with time of day.", [
      ('E1', "In context: not independent (spam arrives in bursts from one sender) or p not constant across the day", "", "Spam is often sent in bursts from one sender, so whether one email is spam is not independent of whether the next is; also the proportion of spam may vary with time of day, so p may not be constant")])],
  "Combines critical region, decision near the boundary and validity. ER p1-jun2024 13(c) and template binomial-model-validity: independence must be argued in context.", H))

# ================================================================ LDS
L = 'lds'
lds = json.load(open(R + 'data/lds-guide.json'))['facts']
nt = {m['method']: m for m in lds['national_travel']['methods']}
dr, tr = nt['Driving a car or van'], nt['Train']
assert (tr['pct_2001'], tr['pct_2011'], tr['change_pp']) == (4.08, 4.99, 0.91)
assert (dr['number_2001'], dr['number_2011']) == (13050529, 14448767) and (dr['pct_2001'], dr['pct_2011']) == (55.23, 54.47)
inc = (dr['number_2011'] / dr['number_2001'] - 1) * 100
emp01 = dr['number_2001'] / dr['pct_2001'] * 100; emp11 = dr['number_2011'] / dr['pct_2011'] * 100
assert sf(emp01/1e6) == '23.6' and sf(emp11/1e6) == '26.5' and sf(inc) == '10.7' and sf((emp11 / emp01 - 1) * 100) == '12.3'
regs = {r['region']: r for r in lds['regions_travel']}
lon = regs['London']
assert (lon['driving_2011'], lon['public_transport_2011'], lon['driving_2001']) == (26.3, 48.3, 33.5)
assert any('59.5%' in s and '10.2%' in s for s in lds['regional_patterns'])
assert lds['national_travel']['public_transport_combined']['pct_2011'] == 15.9
e08 = [r for r in lds['types_travel'] if r['code'] == 'E08'][0]
assert (e08['bus_2001'], e08['bus_2011'], e08['driving_2001'], e08['driving_2011'], e08['passenger_2001'], e08['passenger_2011']) == (13.0, 11.3, 55.8, 57.3, 7.5, 6.2)
co = lds['cohorts']
assert co['national_ratios']['8to9_2001_to_18to19_2011'] == 1.07 and co['national_ratios']['65to74_2001_to_75to84_2011'] == 0.71
assert co['8to9_to_18to19_highest'][0] == {'la': 'Cambridge', 'ratio': 3.43}
ages = {c['class']: c for c in lds['national_age']['classes']}
r6575 = ages['75 to 84']['number_2011'] / ages['65 to 74']['number_2001']
assert (ages['65 to 74']['number_2001'], ages['75 to 84']['number_2011']) == (4367032, 3115552) and sf(r6575) == '0.713'
r014 = ages['10 to 14']['number_2011'] / ages['0 to 4']['number_2001']
assert (ages['0 to 4']['number_2001'], ages['10 to 14']['number_2011'], ages['0 to 4']['number_2011']) == (3094141, 3258677, 3496750)
assert sf(r014) == '1.05' and co['national_ratios']['0to4_2001_to_10to14_2011'] == 1.05
proj = ages['0 to 4']['number_2011'] * r014
assert sf(proj, 3) == '3680000' and sf((proj / ages['10 to 14']['number_2011'] - 1) * 100) == '13.0' and round(proj - ages['10 to 14']['number_2011'], -3) == 424000, (proj,)
cor = lds['correlations_2011']
assert cor['pct_0to4_vs_pct_65plus_all_LAs'] == -0.82 and cor['pct_0to4_vs_pct_25to44_all_LAs'] == 0.69
assert nt['Bicycle']['pct_2001'] == 2.76 and nt['Bicycle']['pct_2011'] == 2.79
assert any('Hackney 6.2% → 13.8%' in s for s in lds['ten_key_facts'])
bi = lds['travel_changes_2001_2011_pp']['bicycle']
assert bi['biggest_rises'][0] == {'la': 'Hackney', 'value': 7.6} and bi['biggest_falls'][0] == {'la': 'Boston', 'value': -3.7} and bi['las_with_rise'] == 87
ext = lds['travel_extremes_2011_percent']['bicycle']['highest']
assert ext[0] == {'la': 'Cambridge', 'value': 29.0} and ext[1] == {'la': 'Oxford', 'value': 17.1}

LDSWHY = "Large Data Set (2011/2001 census, travel to work and age). ER p1-jun2023 overview: 'few gained full marks on the Large Data Set question'; data/lds-guide.json answer_rules: compare proportions not numbers, quote figures, compare a change with the change in the total, give context-specific reasons, make a clear decision. "

Q.append(q('lds-table-claims', 'graded', 1, 'P1',
  "The table shows information from the Large Data Set about people in employment in England and Wales who travel to work by train or by driving a car or van.\nTrain: 4.08% (2001), 4.99% (2011).\nDriving a car or van: 55.23% (2001), 54.47% (2011); number of drivers 13 050 529 (2001), 14 448 767 (2011).",
  [part('(a)', "Find the change, in percentage points, in the proportion travelling by train.", "+0.91 percentage points", [
      ('B1', "0.91", "Percentage points, not 'percent'", "4.99 − 4.08 = 0.91 percentage points (an increase)")]),
   part('(b)', "Calculate the percentage increase in the number of people driving to work.", "10.7%", [
      ('B1', "10.7%", "awrt 10.7", "(14 448 767 − 13 050 529)/13 050 529 × 100 = 10.7%")]),
   part('(c)', "Explain how the number of people driving to work increased even though the percentage who drove fell.", "The total number in employment grew (by about 12%), faster than the number of drivers.", [
      ('E1', "The total in employment increased by more than 10.7%", "Must refer to the total, not just 'more people'", "The percentage is drivers ÷ all people in employment. The total in employment rose by about 12.3% (from about 23.6 million to 26.5 million), faster than the 10.7% rise in drivers, so the percentage fell")])],
  LDSWHY + "Rule 'compare a change with the change in the total' (ER p1-jun2019 10(b) 'poor').", L))

Q.append(q('lds-table-claims', 'exam', 2, 'P1',
  "Figures from the Large Data Set for 2011 (percentages of people in employment):\nLondon: driving a car or van 26.3%, public transport (underground/metro/light rail/tram, train, bus) 48.3%.\nEngland and Wales excluding London: driving 59.5%, public transport 10.2%.\nEngland and Wales overall: driving 54.5%, public transport 15.9%.\nIn London, driving fell from 33.5% in 2001 to 26.3% in 2011.",
  [part('(a)', "A student says 'In England and Wales more people use public transport than drive to work.' Explain whether the data support this claim.", "No: overall 54.5% drive vs 15.9% public transport; only London has more public transport than driving.", [
      ('E1', "Clear decision 'no' with both overall figures quoted, and London identified as the exception", "Decision and figures required", "No. Overall 54.5% drive and only 15.9% use public transport. Public transport is more common than driving only in London (48.3% vs 26.3%)")]),
   part('(b)', "Suggest a reason for the fall in driving in London between 2001 and 2011.", "e.g. the London congestion charge (introduced 2003) and extended rail/underground services.", [
      ('E1', "Context-specific reason", "Generic 'more people used public transport' is not a reason", "The congestion charge introduced in central London in 2003 made driving more expensive, and rail/underground use rose (public transport 42.1% → 48.3%)")]),
   part('(c)', "In metropolitan boroughs (code E08), bus use fell from 13.0% to 11.3% and driving rose from 55.8% to 57.3% between 2001 and 2011. A councillor says this proves that bus users switched to cars. Explain why the data cannot show this.", "The census gives two snapshots of different people; it does not track individuals. Other changes (e.g. passengers 7.5% → 6.2%, people moving) could explain the figures.", [
      ('E1', "Data are aggregate percentages at two dates; they do not follow individuals", "", "The figures are percentages for the whole population at two dates; they do not follow individual people, and the workforce in 2011 is not the same people as in 2001"),
      ('E1', "Another explanation from the data, e.g. car passengers fell from 7.5% to 6.2%", "Must quote a figure", "Car passengers also fell (7.5% → 6.2%), so some new drivers may have been former passengers; people may also have moved in or out")])],
  LDSWHY + "ER p1-jun2023 misconception box: 'a question asking for an answer in context gets no credit without context'.", L))

Q.append(q('lds-age-cohort-projection', 'exam', 2, 'P1',
  "In the Large Data Set, people aged 8 to 9 in 2001 would be aged 18 to 19 in 2011 if they stayed in the same local authority (LA) and survived. For England and Wales, the ratio (number aged 18 to 19 in 2011)/(number aged 8 to 9 in 2001) is 1.07. For Cambridge the same ratio is 3.43.",
  [part('(a)', "Interpret the value 3.43 for Cambridge, and suggest a reason for it.", "There were 3.43 times as many 18–19-year-olds in 2011 as 8–9-year-olds in 2001: young people moved in, mainly university students.", [
      ('B1', "3.43 times as many people aged 18–19 in 2011 as aged 8–9 in 2001", "", "Cambridge had 3.43 times as many 18–19-year-olds in 2011 as it had 8–9-year-olds in 2001"),
      ('E1', "Many moved in at 18–19: university students", "Context needed", "Far more people of this age moved in than left or died: Cambridge is a university town and students arrive at 18 or 19")]),
   part('(b)', "The national numbers aged 65 to 74 in 2001 and aged 75 to 84 in 2011 were 4 367 032 and 3 115 552. Calculate the ratio for this cohort and explain why it is less than 1.", "0.713; deaths over the ten years (older people).", [
      ('B1', "0.713", "awrt 0.713", "3 115 552 / 4 367 032 = 0.713"),
      ('E1', "Many of this cohort died between 2001 and 2011", "", "About 29% of the cohort is missing; at ages 65–84 the main reason is death (migration abroad is small)")]),
   part('(c)', "Explain why the cohort aged 65 to 74 in 2001 can be matched exactly with an age class in 2011, but the cohort aged 30 to 44 in 2001 cannot.", "65–74 + 10 years = 75–84 exactly; 30–44 + 10 = 40–54, which is not a class in the LDS.", [
      ('E1', "Adding 10 years to 65–74 gives 75–84 exactly; 30–44 becomes 40–54, which spans two LDS classes", "", "Ten years later, everyone aged 65–74 is aged 75–84, which is exactly an LDS class. People aged 30–44 become 40–54, which is split across the classes 30–44 and 45–59, so no exact match exists")])],
  LDSWHY + "Template lds-age-cohort-projection: 14 real parts, 0 old-spec items (the LDS did not exist in the old spec).", L))

Q.append(q('lds-age-cohort-projection', 'exam', 3, 'P1',
  "Large Data Set figures for England and Wales: number aged 0 to 4 in 2001: 3 094 141; aged 10 to 14 in 2011: 3 258 677; aged 0 to 4 in 2011: 3 496 750.",
  [part('(a)', "Calculate the ratio (number aged 10 to 14 in 2011)/(number aged 0 to 4 in 2001).", "1.05", [
      ('B1', "1.05", "awrt 1.053", "3 258 677 / 3 094 141 = 1.053")]),
   part('(b)', "A planner assumes the same ratio applies from 2011 to 2021. Estimate the number of children aged 10 to 14 in 2021.", "≈ 3 680 000", [
      ('M1', "3 496 750 × their ratio", "", "3 496 750 × 1.0532 …"),
      ('A1', "≈ 3 680 000", "Allow 3 670 000 from 1.05", "= 3 682 695 ≈ 3 680 000")]),
   part('(c)', "Hence comment on whether the number of school places for children aged 10 to 14 will need to change between 2011 and 2021. State one assumption you have made.", "Increase of about 13% (≈ 424 000 places) needed; assumes migration and mortality patterns stay the same as 2001–2011.", [
      ('M1', "Compare projection with the 2011 number of 10–14-year-olds", "Numbers, not percentages, because places are about demand", "Projected 3.68 million vs 3.26 million in 2011: an increase of about 424 000, i.e. 13.0%"),
      ('A1', "Clear decision: more places needed", "", "So about 13% more places for 10–14-year-olds will be needed"),
      ('E1', "Assumption: net migration (and survival) for this age group same as 2001–2011", "", "Assumption: the balance of children moving in and out (and births/deaths) between ages 0–4 and 10–14 is the same in 2011–2021 as it was in 2001–2011")])],
  LDSWHY + "ER p1-jun2024 12(b) ('poor'): 'most did not give a clear yes/no supported by correctly explained data'. answer_rules: use NUMBERS for demand/capacity questions.", L))

Q.append(q('scatter-correlation', 'graded', 2, 'P1',
  "Using the 2011 data for all local authorities (LAs) in the Large Data Set, the correlation coefficient between the percentage of residents aged 0 to 4 and the percentage aged 65 and over is −0.82. The correlation between the percentage aged 0 to 4 and the percentage aged 25 to 44 is 0.69.",
  [part('(a)', "Describe the correlation between the percentage aged 0 to 4 and the percentage aged 65 and over, in context.", "Strong negative: LAs with a higher percentage of over-65s tend to have a lower percentage of young children.", [
      ('B1', "Strong negative, in context", "Context required", "Strong negative correlation: LAs with a higher percentage of people aged 65+ tend to have a lower percentage of children aged 0 to 4")]),
   part('(b)', "A student says 'This shows that having many older people in an area causes there to be fewer babies.' Explain why the student is wrong, using the other correlation.", "Correlation does not imply causation; the third factor is the proportion of adults of parenting age (25–44): retirement areas have few such adults.", [
      ('E1', "Correlation does not show causation", "", "Correlation alone cannot show that one variable causes the other"),
      ('E1', "Third factor: % of young adults (25–44) — positively correlated (0.69) with % aged 0–4; retirement areas have few young adults", "Must use the 0.69 / 25–44 idea", "The % aged 0–4 is linked to the % aged 25–44 (r = 0.69), the age at which most people have children. Areas popular with retired people (e.g. coastal towns) have few 25–44-year-olds, so few babies")])],
  LDSWHY + "ER p1-jun2025 9(b): 'many… proposed a causal mechanism or generic sample-size remarks instead of a third factor'.", L))

Q.append(q('lds-table-claims', 'exam', 3, 'P1',
  "Large Data Set figures for cycling to work (percentage of people in employment):\nEngland and Wales: 2.76% (2001), 2.79% (2011).\nHackney (inner London): 6.2% (2001), 13.8% (2011).\nBoston (Lincolnshire): fell by 3.7 percentage points between 2001 and 2011.\nCambridge: 29.0% (2011); Oxford: 17.1% (2011).\nCycling share rose in 87 of the 348 LAs.",
  [part('(a)', "A journalist writes 'Cycling to work hardly changed anywhere in England and Wales between 2001 and 2011.' Explain whether the data support this.", "Nationally true (+0.03 pp), but not 'anywhere': Hackney +7.6 pp, Boston −3.7 pp; rises in some LAs cancelled falls in others.", [
      ('E1', "National change only 0.03 percentage points so true overall", "Figures needed", "Nationally the share changed by only 2.79 − 2.76 = 0.03 percentage points"),
      ('E1', "But large local changes in both directions (Hackney +7.6, Boston −3.7), so 'anywhere' is wrong", "Must quote LA figures and make a decision", "But it changed a lot in some places: Hackney rose by 13.8 − 6.2 = 7.6 points while Boston fell by 3.7 points. Rises and falls cancel out nationally, so the claim is false for individual LAs")]),
   part('(b)', "Suggest a reason why cycling rates in Cambridge and Oxford are much higher than nationally.", "University towns: many students, compact flat cities, short journeys, restricted car access.", [
      ('E1', "Context-specific: university towns with many students and short journeys (and flat terrain)", "", "Both are university towns with many young people and students who live close to where they study or work, and the cities are compact (Cambridge is flat), so cycling is practical")]),
   part('(c)', "Explain why, for Hackney, it is better to compare percentages than numbers of cyclists between 2001 and 2011.", "The number in employment in Hackney changed (London grew fast), so numbers would partly reflect the change in workforce.", [
      ('E1', "Workforce size changed, so numbers reflect population growth; percentages allow a fair comparison", "", "The number of people in employment in Hackney changed between 2001 and 2011 (inner London grew fast), so the number of cyclists could rise just because there were more workers, even if cycling did not become more popular. The percentage removes the effect of size")])],
  LDSWHY + "ER p1-jun2018 13(iii) ('poor'): 'comparing numbers instead of proportions was not accepted'.", L))
