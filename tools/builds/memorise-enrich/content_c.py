from common import *
import random
import statistics as st

TRUE = lambda: True  # used only where the answer is a written argument with no number to compute

# ---------------- SAMPLING AND DATA ----------------
E('population', [
  "Definitions: the population is every item you want to know about; a sample is a subset of it; a census collects data on every member.",
  "A sampling frame is a list of the population members, needed so that members can be numbered and selected.",
  "Why sample at all: a census can be too slow or expensive, or impossible when testing destroys the item.",
  "The price of sampling is that a sample may not exactly match the population (sampling variation).",
], None,
  "A factory tests the lifetime of its light bulbs by running them until they fail. Explain why a census is unsuitable, and suggest a sampling frame.",
  "Testing destroys each bulb, so a census would leave nothing to sell. A suitable frame is a list of the serial numbers of the bulbs made in a given week.",
  TRUE)

E('srs', [
  "Definition: a simple random sample of size n is chosen so that every possible group of n members is equally likely to be the sample.",
  "Numbering the frame and using random numbers removes human choice, which is where bias would enter.",
  "Repeats are ignored because a member can be in the sample only once (sampling without replacement); out-of-range numbers match no member.",
], None,
  "A population of 650 is numbered 001 to 650. A random number generator gives 512, 871, 046, 512, 330, … . Which members form a sample of 3?",
  "512 (use), 871 (out of range, ignore), 046 (use), 512 (repeat, ignore), 330 (use). Sample: 512, 046, 330.",
  lambda: [v for i, v in enumerate([512, 871, 46, 512, 330]) if 1 <= v <= 650 and v not in [512, 871, 46, 512, 330][:i]][:3] == [512, 46, 330])

E('opportunity', [
  "Opportunity sampling takes whoever is available at a given time and place.",
  "The people available often share features (where they are, when they are free) that are linked to the thing being measured.",
  "So the sample differs from the population in a systematic way: it is biased, and no amount of extra data from the same place removes that.",
  "Its advantage is practical: quick, cheap and easy.",
], None,
  "A student asks people at a gym at 7 am how many hours a week they exercise, to estimate the town's average. Explain why the estimate is likely to be biased, and in which direction.",
  "People at a gym at 7 am are more likely than the average resident to exercise a lot, so the sample over-represents frequent exercisers. The estimate will probably be too high.",
  TRUE)

E('systematic', [
  "With N members and a sample of n, take every kth member, k = N/n, so the sample is spread evenly through the list.",
  "A random start between 1 and k gives every member the same chance, 1/k, of being chosen.",
  "If the list has a pattern that repeats every k items, every chosen member sits at the same point in the pattern, so the sample can be badly biased.",
], None,
  "From 1200 houses listed in order, a systematic sample of 40 is needed. Find k, list the first three and the last house chosen if the random start is 17, and explain a risk if every 30th house on the list is a corner house.",
  "k = 1200/40 = 30. Houses 17, 47, 77, …, 1187 (17 + 39 × 30). If the pattern of corner houses also repeats every 30, the sample is either all corner houses or none.",
  lambda: 1200//40 == 30 and 17+39*30 == 1187 and len(range(17, 1201, 30)) == 40)

E('stratified', [
  "Split the population into groups (strata) that differ in a way that matters, for example year group.",
  "Take from each stratum the same fraction of its members: stratum size/population × sample size.",
  "Then each group's share of the sample equals its share of the population, so the sample matches the population on that feature.",
  "Choosing randomly within each stratum keeps the selection free of personal choice.",
], None,
  "A school has 420 students in Year 12 and 280 in Year 13. How many from each year should be in a stratified sample of 50?",
  "Year 12: 420/700 × 50 = 30. Year 13: 280/700 × 50 = 20.",
  lambda: Fr(420, 700)*50 == 30 and Fr(280, 700)*50 == 20)

E('cluster-quota', [
  "Cluster: the population is already divided into natural groups (streets, schools). Choose some groups at random and sample within them. This saves travel and cost.",
  "Members of one cluster are often similar to each other, so a few clusters may not represent the whole population.",
  "Quota: the interviewer must fill a set number in each category (e.g. 20 men, 20 women) but chooses who to ask.",
  "Because the interviewer chooses, quota sampling is not random and can be biased.",
], None,
  "A council surveys households about bin collections using whole streets as clusters. Give one advantage over a simple random sample of households, and one disadvantage.",
  "Advantage: interviewers visit only a few streets, so it is quicker and cheaper. Disadvantage: households on one street tend to be alike (same housing, same collection day), so the sample may not represent the whole area.",
  TRUE)

E('sample-size', [
  "Different random samples give different results; this is called sampling variation.",
  "Established result: the spread of the mean of a random sample of size n is proportional to 1/√n.",
  "So larger random samples give results that vary less and are more reliable.",
  "Size does not fix a biased method: a large biased sample is still biased.",
], "⚠ A larger sample only reduces random variation (by a factor of √n); it does not remove bias. In 1936 the Literary Digest poll had about 2.4 million replies from a biased list and still predicted the wrong US election winner.",
  "By what factor must the size of a random sample increase to halve the typical spread of the sample mean? Check by simulation.",
  "Spread ∝ 1/√n, so halving it needs √n to double, which means n × 4. (Simulation: sample means of size 25 and 100 from the same population have spreads in ratio about 2 : 1.)",
  lambda: (lambda s25, s100: 1.8 < s25/s100 < 2.2)(
      *(lambda rng: [st.pstdev([st.mean(rng.gauss(0, 1) for _ in range(m)) for _ in range(4000)]) for m in (25, 100)])(random.Random(1))))

E('histogram', [
  "With unequal class widths, bar height = frequency would make wide classes look too big.",
  "Convention: in a histogram the area of each bar represents its frequency.",
  "Area = width × height, so the height must be frequency ÷ class width. This height is called the frequency density.",
  "So areas can be compared directly, and a scale such as '1 cm² = 5 people' converts area to frequency.",
], None,
  "On a histogram, a bar 4 cm wide and 3 cm high represents 30 people. Another bar is 2 cm wide and 5 cm high. How many people does it represent?",
  "12 cm² ↔ 30 people, so 1 cm² = 2.5 people. The second bar has area 10 cm², so 25 people.",
  lambda: Fr(30, 12)*10 == 25)

E('histogram-part', [
  "A histogram bar only tells you how many values are in the class, not where they are within it.",
  "The flat top of the bar corresponds to assuming the values are spread evenly across the class.",
  "Under that assumption, a part of the class contains the same fraction of the frequency as its fraction of the width.",
], None,
  "The class 20 ≤ t < 30 has frequency 40. Estimate how many values lie in 20 ≤ t < 24.",
  "The part is 4/10 of the class width, so about 4/10 × 40 = 16 values.",
  lambda: Fr(4, 10)*40 == 16)

E('class-boundaries', [
  "A value recorded to the nearest unit as 10 could be anything from 9.5 up to (not including) 10.5.",
  "So the class '10–14' contains true values from 9.5 up to 14.5: width 5.",
  "Ages are not rounded but truncated (you are 24 until your 25th birthday), so '20–24' means 20 ≤ a < 25.",
], None,
  "Masses are recorded to the nearest 10 g. State the class boundaries and width of the class '50–80'.",
  "The recorded values 50, 60, 70, 80 cover true masses from 45 g up to 85 g. Boundaries 45 ≤ m < 85, width 40 g.",
  lambda: (50-5, 80+5, 85-45) == (45, 85, 40))

E('median-pos', [
  "Definition: the median is the middle value of the ordered data, with as many values below it as above.",
  "With n values, (n − 1)/2 lie on each side, so the median is in position (n − 1)/2 + 1 = (n + 1)/2.",
  "If (n + 1)/2 is not a whole number, take the mean of the two values either side.",
  "The quartiles split each half in the same way, giving the 25% and 75% points.",
], "⚠ There are several conventions for quartiles (for example (n + 1)/4 positions, or medians of the halves), and calculators and software can differ slightly. The median itself is the same under all of them.",
  "For 3, 5, 7, 8, 9, 12, 15, 20 find the median and the quartiles (medians of the halves).",
  "n = 8, median position 4.5: (8 + 9)/2 = 8.5. Lower half 3, 5, 7, 8: Q1 = 6. Upper half 9, 12, 15, 20: Q3 = 13.5.",
  lambda: st.median([3, 5, 7, 8, 9, 12, 15, 20]) == 8.5 and st.median([3, 5, 7, 8]) == 6 and st.median([9, 12, 15, 20]) == 13.5)

E('iqr-range', [
  "Definition: range = largest − smallest. It uses only the two most extreme values.",
  "Definition: IQR = Q3 − Q1, the spread of the middle half of the data.",
  "So one extreme value can change the range a lot but leaves the IQR almost unchanged.",
], None,
  "For 2, 4, 4, 5, 6, 7, 9, 40 find the range and IQR (medians of the halves). What happens to each if 40 is changed to 10?",
  "Range 38. Q1 = 4, Q3 = (7 + 9)/2 = 8, IQR = 4. With 10 instead of 40: range 8, but Q3 is still (7 + 9)/2 = 8, so IQR is still 4.",
  lambda: (40-2) == 38 and st.median([2, 4, 4, 5]) == 4 and st.median([6, 7, 9, 40]) == 8 and st.median([6, 7, 9, 10]) == 8)

E('mean', [
  "Definition: mean = total of the values ÷ number of values, x̄ = Σx/n.",
  "In a frequency table each value x appears f times, contributing fx to the total; the number of values is Σf. So x̄ = Σfx/Σf.",
  "For grouped data the exact values are unknown, so each class is represented by its midpoint. This assumes the values in a class average to its centre, so the result is an estimate.",
], None,
  "Estimate the mean of: 0 ≤ x < 10, f = 4; 10 ≤ x < 20, f = 10; 20 ≤ x < 40, f = 6.",
  "Midpoints 5, 15, 30. Σfx = 20 + 150 + 180 = 350, Σf = 20. Estimated mean 17.5.",
  lambda: Fr(5*4+15*10+30*6, 20) == Fr(35, 2))

E('variance', [
  "Definition: variance = mean of the squared deviations from the mean, Σ(x − x̄)²/n. Squaring stops positive and negative deviations cancelling.",
  "Expand: Σ(x² − 2x x̄ + x̄²)/n = Σx²/n − 2x̄(Σx/n) + x̄².",
  "Σx/n = x̄, so this is Σx²/n − 2x̄² + x̄² = Σx²/n − x̄²: mean of the squares minus the square of the mean.",
  "The standard deviation is √variance, which is back in the original units.",
], "⚠ When a sample is used to estimate a population's variance, statisticians usually divide by n − 1 (Bessel's correction, shown as sₙ₋₁ on calculators) to remove a bias. AS uses the divisor n, as on this card.",
  "For 2, 4, 4, 4, 5, 5, 7, 9 find the mean and standard deviation using both Σ(x − x̄)²/n and Σx²/n − x̄².",
  "Mean 40/8 = 5. Σ(x − 5)² = 9 + 1 + 1 + 1 + 0 + 0 + 4 + 16 = 32, so variance 4. Σx² = 232, 232/8 − 25 = 4 as well. Standard deviation 2.",
  lambda: st.pvariance([2, 4, 4, 4, 5, 5, 7, 9]) == 4 and sum(v*v for v in [2, 4, 4, 4, 5, 5, 7, 9]) == 232)

E('outlier-iqr', [
  "Convention: the fences Q1 − 1.5 × IQR and Q3 + 1.5 × IQR were proposed by John Tukey (Exploratory Data Analysis, 1977). They are a rule of thumb, not a law.",
  "Why 1.5: for normally distributed data the fences fall about 2.7 standard deviations from the mean, so only about 0.7% of values are flagged.",
  "A value beyond a fence is unusual enough to investigate; it is not automatically an error.",
], None,
  "Q1 = 18 and Q3 = 30. Is 49 an outlier? Is 0?",
  "IQR = 12, 1.5 × 12 = 18. Fences 0 and 48. 49 > 48, so 49 is an outlier. 0 is not below 0, so it is not an outlier (it sits exactly on the fence).",
  lambda: (18-1.5*12, 30+1.5*12) == (0, 48) and round(2*(1-st.NormalDist().cdf(0.6745+1.5*1.349)), 3) == 0.007)

E('outlier-sd', [
  "Convention: a value more than 2 standard deviations from the mean is called an outlier.",
  "Reason: for roughly normal (bell-shaped) data about 95% of values lie within 2 standard deviations of the mean, so values outside are uncommon.",
  "Questions may give a different rule; use the one given.",
], None,
  "Data have mean 52 and standard deviation 6. Which of 39, 63 and 65 are outliers?",
  "x̄ ± 2σ = 40 to 64. 39 and 65 are outside, so outliers; 63 is not.",
  lambda: (52-12, 52+12) == (40, 64))

E('resistant', [
  "The mean uses the size of every value, so one extreme value pulls it towards itself. The standard deviation and range also use extreme values directly.",
  "The median depends only on which value is in the middle position, not on how far away the extremes are.",
  "The quartiles are also positional, so the IQR is resistant too.",
  "So with outliers or skewed data, the median and IQR describe the typical value and spread better.",
], None,
  "Salaries (£ thousand) in a small firm: 22, 24, 25, 27, 30, 250. Find the mean and median, and say which better describes a typical salary.",
  "Mean = 378/6 = 63. Median = (25 + 27)/2 = 26. Five of the six earn under £31k, so the median (£26k) is more typical; the mean is pulled up by the one salary of £250k.",
  lambda: st.mean([22, 24, 25, 27, 30, 250]) == 63 and st.median([22, 24, 25, 27, 30, 250]) == 26)

E('compare', [
  "Two distributions can have the same centre but different spreads, or the same spread but different centres.",
  "So one measure alone cannot describe how they differ: compare one measure of location and one of spread.",
  "Quote the values so the comparison can be checked, and interpret in context so it means something about the situation.",
], None,
  "Class A has median 62 and IQR 8; class B has median 58 and IQR 15. Write two comparisons in context.",
  "On average class A scored higher than class B (median 62 compared with 58). Class A's scores were more consistent than class B's (IQR 8 compared with 15).",
  lambda: 62 > 58 and 8 < 15)

E('cleaning', [
  "Data cleaning means finding and dealing with missing values, impossible or mistyped entries, and outliers before analysis.",
  "A genuine error (wrong units, impossible value) would distort every result, so correct it or remove it, and say why.",
  "A real but extreme value is part of the population, so removing it would misrepresent the data; keep it unless there is evidence it is wrong.",
], None,
  "Recorded heights of adult women (cm) include 165, 172, 1.68, 158 and 210. Which would you correct or remove, which keep, and why?",
  "1.68 is clearly in metres: correct it to 168 cm (or remove it). 210 cm is extreme but possible for a person, so keep it unless there is evidence it is a mistake. The rest are ordinary.",
  TRUE)

E('correlation', [
  "Correlation measures how closely two variables move together (direction: positive or negative; strength: strong or weak).",
  "It says nothing about why. Causation needs a mechanism or a controlled experiment.",
  "A third factor (a confounding variable) can make both variables rise together without either causing the other.",
], None,
  "Across towns, the number of doctors is strongly positively correlated with the number of deaths per year. Explain why this does not show that doctors cause deaths.",
  "Both depend on a third factor, the size of the town's population: bigger towns have more doctors and more deaths. The correlation comes from population size, not from doctors causing deaths.",
  TRUE)

E('extrapolation', [
  "A model is fitted using data inside a certain range, so it has only been tested there.",
  "Outside that range nothing checks the model, and the relationship may change. So extrapolation is unreliable, while interpolation is reasonable.",
  "Convention: the explanatory (independent) variable, which is controlled or comes first, goes on the x-axis, and the response goes on the y-axis.",
], None,
  "For children aged 2 to 10, height is modelled by h = 6a + 80 (h in cm, a in years). Predict the height at age 40 and comment.",
  "h = 6 × 40 + 80 = 320 cm, which is impossible. Age 40 is far outside the data range: children stop growing, so the linear model fails (extrapolation).",
  lambda: 6*40+80 == 320)

# ---------------- PROBABILITY ----------------
E('prob-sum', [
  "Axiom (Kolmogorov, 1933): the probability that some outcome in the whole sample space happens is 1.",
  "The values in a probability distribution are mutually exclusive (only one happens) and exhaustive (one must happen).",
  "So adding their probabilities gives the probability of the whole space: 1.",
], None,
  "P(X = x) = kx for x = 1, 2, 3, 4. Find k and P(X ≥ 3).",
  "k(1 + 2 + 3 + 4) = 1, so k = 0.1. P(X ≥ 3) = 0.3 + 0.4 = 0.7.",
  lambda: Fr(1, 10)*(1+2+3+4) == 1 and Fr(3, 10)+Fr(4, 10) == Fr(7, 10))

E('complement', [
  "A and 'not A' (A′) cannot both happen, and one of them must happen.",
  "So P(A) + P(A′) = 1, giving P(A′) = 1 − P(A).",
  "'At least one' is exactly the opposite of 'none', so P(at least one) = 1 − P(none). This is usually far quicker than adding every case.",
], None,
  "A fair die is rolled 4 times. Find P(at least one six).",
  "P(no six) = (5/6)⁴ = 625/1296. P(at least one six) = 1 − 625/1296 = 671/1296 ≈ 0.518.",
  lambda: 1-Fr(5, 6)**4 == Fr(671, 1296) and r3(671/1296) == 0.518)

E('addition-rule', [
  "P(A) counts every outcome in A; P(B) counts every outcome in B.",
  "Outcomes in both A and B are counted twice in P(A) + P(B).",
  "Subtract them once: P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
], None,
  "In a class of 30, 18 study French, 12 study Spanish and 5 study both. Find the probability that a randomly chosen student studies neither.",
  "n(F ∪ S) = 18 + 12 − 5 = 25. Neither: 30 − 25 = 5, so P = 5/30 = 1/6.",
  lambda: Fr(30-(18+12-5), 30) == Fr(1, 6))

E('mutually-exclusive', [
  "Definition: A and B are mutually exclusive if they cannot happen together, so P(A ∩ B) = 0.",
  "Put that into the addition rule: P(A ∪ B) = P(A) + P(B) − 0.",
], None,
  "P(A) = 0.5, P(B) = 0.4 and P(A ∪ B) = 0.9. Are A and B mutually exclusive? Could they be independent?",
  "P(A ∩ B) = 0.5 + 0.4 − 0.9 = 0, so they are mutually exclusive. Independence would need P(A ∩ B) = 0.5 × 0.4 = 0.2 ≠ 0, so they are not independent.",
  lambda: eq(0.5+0.4-0.9, 0) and eq(0.5*0.4, 0.2))

E('independent', [
  "Definition: A and B are independent if knowing that B happened does not change the probability of A: P(A | B) = P(A).",
  "P(A | B) = P(A ∩ B)/P(B), so P(A ∩ B)/P(B) = P(A).",
  "Multiply by P(B): P(A ∩ B) = P(A) × P(B). Test independence by computing both sides.",
  "Mutually exclusive events (with non-zero probabilities) are never independent: if one happens, the other cannot.",
], None,
  "P(A) = 0.3, P(B) = 0.5 and P(A ∪ B) = 0.65. Are A and B independent?",
  "P(A ∩ B) = 0.3 + 0.5 − 0.65 = 0.15, and P(A) × P(B) = 0.15. Equal, so independent.",
  lambda: eq(0.3+0.5-0.65, 0.3*0.5))

E('conditional', [
  "Given that B happened, only the outcomes in B are still possible: B becomes the new whole.",
  "Of those, the ones where A also happens are in A ∩ B.",
  "So P(A | B) = P(A ∩ B)/P(B), or n(A ∩ B)/n(B) when counting equally likely items.",
], "⚠ P(A | B) and P(B | A) are usually different; confusing them is the 'prosecutor's fallacy'. Bayes' theorem (A level) connects them.",
  "Of 200 people, 80 smoke. 30 smokers and 20 non-smokers have a cough. Find P(cough | smoker) and P(smoker | cough).",
  "P(cough | smoker) = 30/80 = 0.375. P(smoker | cough) = 30/(30 + 20) = 0.6. Different, because the 'given' group is different.",
  lambda: Fr(30, 80) == Fr(3, 8) and Fr(30, 50) == Fr(3, 5))

E('tree', [
  "Following a path means both stages happen: P(A and then B) = P(A) × P(B | A), from the definition of conditional probability.",
  "So multiply along a path.",
  "Different paths cannot happen together (mutually exclusive), so add the probabilities of the paths you want.",
  "Without replacement, the first item is removed, so the second stage has one fewer item of that kind and one fewer in total.",
], None,
  "A bag has 5 red and 3 blue counters. Two are taken without replacement. Find P(one of each colour).",
  "P(R then B) = 5/8 × 3/7 = 15/56. P(B then R) = 3/8 × 5/7 = 15/56. Total 30/56 = 15/28.",
  lambda: Fr(5, 8)*Fr(3, 7)+Fr(3, 8)*Fr(5, 7) == Fr(15, 28))

E('expected-freq', [
  "In many repeats, the proportion of trials that succeed settles near p (that is what the probability means).",
  "So in n trials about np succeed on average.",
  "Established result: for X ~ B(n, p), E(X) = np (each trial adds p to the expected total).",
  "It is an average, not a prediction of the exact count.",
], None,
  "A spinner lands on red with probability 0.35. In 240 spins how many reds are expected? Is exactly that number likely?",
  "240 × 0.35 = 84. But P(X = 84) for B(240, 0.35) is only about 0.054, so getting exactly 84 is unlikely; values near 84 are typical.",
  lambda: eq(240*0.35, 84) and r3(binom.pmf(84, 240, 0.35)) == 0.0539)

E('binomial-conditions', [
  "The formula P(X = r) = ⁿCr pʳqⁿ⁻ʳ is derived (binomial-link card) using four facts.",
  "A fixed number of trials n, so that the sequences can be counted with ⁿCr.",
  "Two outcomes per trial, so that every trial is a success (p) or a failure (q).",
  "Independent trials and constant p, so that the probability of a sequence is p × p × … × q, the same factor each time.",
  "If any of these fails, the derivation fails, so the model may give wrong probabilities.",
], None,
  "Five cards are drawn without replacement from a standard pack of 52, and X is the number of hearts. Which binomial condition fails, and why?",
  "The probability is not constant and the trials are not independent: P(heart) is 13/52 on the first draw, but 12/51 on the second if a heart was drawn and 13/51 if not.",
  lambda: Fr(13, 52) != Fr(12, 51) and Fr(12, 51) != Fr(13, 51))

E('binom-ge', [
  "X takes whole-number values only.",
  "So 'X ≥ x' and 'X ≤ x − 1' are complementary: every value is in exactly one of them.",
  "Hence P(X ≥ x) = 1 − P(X ≤ x − 1), which uses the calculator's cumulative function.",
], None,
  "X ~ B(20, 0.3). Given P(X ≤ 7) = 0.7723, find P(X ≥ 8).",
  "P(X ≥ 8) = 1 − P(X ≤ 7) = 1 − 0.7723 = 0.2277.",
  lambda: round(binom.cdf(7, 20, 0.3), 4) == 0.7723 and round(binom.sf(7, 20, 0.3), 4) == 0.2277)

E('binom-lt', [
  "X takes whole-number values, so X < x means X ≤ x − 1.",
  "P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a − 1): the values up to b, minus those below a.",
  "Subtracting P(X ≤ a) instead would wrongly remove X = a.",
], None,
  "X ~ B(15, 0.4). Write P(4 < X < 9) using cumulative probabilities and evaluate it.",
  "4 < X < 9 means 5 ≤ X ≤ 8. P = P(X ≤ 8) − P(X ≤ 4) = 0.9050 − 0.2173 = 0.6877.",
  lambda: round(binom.cdf(8, 15, 0.4), 4) == 0.9050 and round(binom.cdf(4, 15, 0.4), 4) == 0.2173 and round(binom.cdf(8, 15, 0.4)-binom.cdf(4, 15, 0.4), 4) == 0.6877)

# ---------------- HYPOTHESIS TESTING ----------------
E('hyp-hypotheses', [
  "The question is about the whole population, so the hypotheses are about the population proportion p (a parameter), not about the sample, whose result is already known.",
  "H₀ gives p one exact value p₀, so that the distribution of X can be calculated.",
  "H₁ states the change being looked for: p < p₀, p > p₀ or p ≠ p₀.",
  "Defining p in context says exactly which proportion is being tested; the mark schemes withhold a mark for an undefined p (e.g. Paper 1, June 2018, Q12).",
], None,
  "A coin is suspected of being biased towards heads. It is tossed 30 times. Write H₀ and H₁, defining the parameter.",
  "H₀: p = 0.5, H₁: p > 0.5, where p is the probability that this coin lands heads.",
  TRUE)

E('hyp-tails', [
  "H₁ comes from the claim being investigated, decided before seeing the data.",
  "If the claim has a direction (increased, decreased), only results in that direction count as evidence: a one-tailed test.",
  "If the claim is only 'changed' or 'different', results in either direction count: a two-tailed test.",
], None,
  "A drug company claims a cure rate of 70%. A doctor thinks the true rate is lower; a regulator only wants to know if it is different. Write H₁ for each.",
  "Doctor: H₁: p < 0.7 (one-tailed). Regulator: H₁: p ≠ 0.7 (two-tailed). Both have H₀: p = 0.7.",
  TRUE)

E('hyp-dist', [
  "X counts the successes in a sample of n.",
  "If H₀ is true, each trial succeeds with probability p₀, and (assuming the binomial conditions) X ~ B(n, p₀).",
  "Every probability in the test is calculated from this distribution, which is why H₀ must give one exact value.",
], None,
  "Under H₀: p = 0.25 with a sample of 40, find the expected number of successes and P(X ≥ 16).",
  "X ~ B(40, 0.25). E(X) = 40 × 0.25 = 10. P(X ≥ 16) = 1 − P(X ≤ 15) = 0.0262.",
  lambda: eq(40*0.25, 10) and round(binom.sf(15, 40, 0.25), 4) == 0.0262)

E('pvalue', [
  "With many possible values, any single exact value can be unlikely even when H₀ is true, so P(X = observed) does not measure surprise.",
  "Instead ask: how likely is a result at least this extreme, in the direction of H₁, if H₀ is true?",
  "Definition: that tail probability is the p-value. A small p-value means the data would be surprising if H₀ were true.",
], "⚠ A p-value is not the probability that H₀ is true. The American Statistical Association's 2016 statement on p-values warns against that reading.",
  "Under H₀, X ~ B(20, 0.5), with H₁: p > 0.5. The observed value is 15. Find the p-value, and compare it with P(X = 15).",
  "p-value = P(X ≥ 15) = 1 − P(X ≤ 14) = 0.0207. P(X = 15) = 0.0148 is smaller but is the wrong quantity: it ignores the even more extreme results 16 to 20.",
  lambda: round(binom.sf(14, 20, 0.5), 4) == 0.0207 and round(binom.pmf(15, 20, 0.5), 4) == 0.0148)

E('hyp-compare', [
  "The significance level α is fixed in advance as the 'surprise threshold'.",
  "If, assuming H₀, a result this extreme or more has probability below α, the data are too surprising under H₀, so reject H₀.",
  "In a two-tailed test the α is shared equally between the two tails, so each tail gets α/2: compare the tail probability on the observed side with α/2.",
], None,
  "A two-tailed test at the 5% level has H₀: p = 0.3, n = 25. The observed value is 13. Should H₀ be rejected?",
  "Expected value 7.5, so 13 is in the upper tail. P(X ≥ 13) = 0.0175 < 0.025, so reject H₀: there is evidence that p has changed.",
  lambda: round(binom.sf(12, 25, 0.3), 4) == 0.0175 and binom.sf(12, 25, 0.3) < 0.025)

E('hyp-conclusion', [
  "Even if H₀ is true, an extreme result can happen, with probability up to α. So a test gives evidence, never proof.",
  "So the conclusion must be non-definite ('there is sufficient evidence to suggest…'). Mark schemes remove the final mark for a definite conclusion (e.g. Paper 1, June 2019, Q11(b)).",
  "It must also be in context, about the population proportion, so that it answers the original question.",
], None,
  "A test at the 5% level has H₁: p > 0.4, where p is the proportion of customers who prefer brand A. P(X ≥ 12) = 0.068. Write the conclusion.",
  "0.068 > 0.05, so do not reject H₀. There is insufficient evidence at the 5% level to suggest that the proportion of customers who prefer brand A is greater than 0.4.",
  lambda: 0.068 > 0.05)

E('critical-region', [
  "Definition: the critical region is the set of values of X for which H₀ is rejected.",
  "X is discrete, so tail probabilities jump in steps and usually cannot equal α exactly.",
  "Choose the largest tail whose probability is still ≤ α, so the chance of wrongly rejecting a true H₀ stays within α.",
  "The actual significance level is that tail probability.",
], None,
  "X ~ B(20, 0.5), H₁: p > 0.5, α = 5%. Find the critical region and the actual significance level.",
  "P(X ≥ 14) = 0.0577 > 0.05, P(X ≥ 15) = 0.0207 ≤ 0.05. Critical region X ≥ 15; actual significance level 2.07%.",
  lambda: round(binom.sf(13, 20, 0.5), 4) == 0.0577 and round(binom.sf(14, 20, 0.5), 4) == 0.0207)

E('sig-level', [
  "H₀ is rejected exactly when X falls in the critical region.",
  "If H₀ is true, the probability of that is the tail probability of the critical region.",
  "So the significance level is the probability of rejecting H₀ when it is actually true: the risk of a false alarm that the tester accepts.",
], "⚠ For a discrete distribution the actual probability of rejecting a true H₀ is the critical region's tail probability, usually less than the nominal α. The nominal α is an upper bound.",
  "With critical region X ≥ 15 for B(20, 0.5), what is the probability of rejecting H₀ when H₀ is true? What is the probability of rejecting H₀ if in fact p = 0.7?",
  "If H₀ is true: P(X ≥ 15) = 0.0207. If p = 0.7: P(X ≥ 15) = 0.416. So even when H₀ is false, this test misses the change more often than not.",
  lambda: round(binom.sf(14, 20, 0.5), 4) == 0.0207 and r3(binom.sf(14, 20, 0.7)) == 0.416)

E('hyp-inference', [
  "A test uses one sample to infer something about the population proportion p.",
  "A different random sample from the same population could give a different count (sampling variation).",
  "So a different sample could lead to a different conclusion; the test controls how often that misleads us, it does not remove it.",
], None,
  "Two researchers each test H₀: p = 0.5 against H₁: p > 0.5 at the 5% level, with samples of 20 from the same population. One gets 15 successes, the other 13. Do they agree?",
  "15: P(X ≥ 15) = 0.0207 < 0.05, reject H₀. 13: P(X ≥ 13) = 0.1316 > 0.05, do not reject. Same population, different conclusions, because the samples differ.",
  lambda: round(binom.sf(14, 20, 0.5), 4) == 0.0207 and round(binom.sf(12, 20, 0.5), 4) == 0.1316)

# ---------------- UNITS AND KINEMATICS ----------------
E('si-derived', [
  "Convention (SI, 1960): the base units are the kilogram (mass), metre (length) and second (time).",
  "Velocity = displacement ÷ time, so m s⁻¹. Acceleration = change of velocity ÷ time, so m s⁻².",
  "The newton is defined by F = ma: 1 N is the force that gives 1 kg an acceleration of 1 m s⁻², so 1 N = 1 kg m s⁻².",
  "Weight is a force (N); mass is an amount of matter (kg).",
], None,
  "Use units to check that s = ut + ½at² is consistent.",
  "ut: m s⁻¹ × s = m. at²: m s⁻² × s² = m. Every term is in metres, matching s.",
  TRUE)

E('convert', [
  "1 km = 1000 m and 1 h = 3600 s.",
  "So 1 km h⁻¹ = 1000 m/3600 s = 1/3.6 m s⁻¹: divide km h⁻¹ by 3.6.",
  "Convert before using suvat, so that every quantity is in m, s and kg.",
], None,
  "Convert 72 km h⁻¹ to m s⁻¹, and 9.8 m s⁻² to km h⁻².",
  "72/3.6 = 20 m s⁻¹. 9.8 m s⁻² = 9.8 × 3600² / 1000 km h⁻² = 127 008 km h⁻².",
  lambda: 72/3.6 == 20 and eq(9.8*3600**2/1000, 127008, 1e-6))

E('g-value', [
  "Empirical: objects near the Earth's surface fall with acceleration about 9.81 m s⁻² (it varies slightly from place to place).",
  "Convention: OCR uses g = 9.8 m s⁻² unless told otherwise.",
  "9.8 is given to 2 significant figures, so answers that use it are only reliable to about 2 or 3 s.f.",
], "⚠ g is not truly constant: it is about 9.78 m s⁻² at the equator and 9.83 m s⁻² at the poles, and it decreases with height (Newton's inverse-square law). 'Constant g' is part of the model.",
  "A stone falls from rest for 3 s. Find the distance fallen with g = 9.8 and with g = 9.81, and explain why answers are given to 2 or 3 s.f.",
  "s = ½gt²: 44.1 m with g = 9.8, 44.145 m with g = 9.81. The answers differ in the fourth figure, so giving more than 3 s.f. would claim precision the value of g does not have.",
  lambda: eq(0.5*9.8*9, 44.1) and eq(0.5*9.81*9, 44.145))

E('vector-scalar', [
  "Definition: displacement is the change in position (size and direction), a vector. Distance is the total length of path travelled, a scalar.",
  "Velocity = rate of change of displacement (a vector); speed = rate of change of distance (a scalar) = |velocity|.",
  "In one dimension the sign of a vector gives its direction.",
], None,
  "A runner completes one 400 m lap of a track in 80 s. Find the average speed and the average velocity.",
  "Average speed = 400/80 = 5 m s⁻¹. She ends where she started, so displacement is 0 and average velocity is 0 m s⁻¹.",
  lambda: 400/80 == 5)

E('kin-diff', [
  "Definition: velocity is the rate of change of displacement with time.",
  "A rate of change is a derivative (differentiation card), so v = ds/dt.",
  "Acceleration is the rate of change of velocity: a = dv/dt = d²s/dt².",
], None,
  "s = t³ − 6t² + 9t. Find when the particle is at rest and its acceleration at those times.",
  "v = 3t² − 12t + 9 = 3(t − 1)(t − 3), so at rest at t = 1 and t = 3. a = 6t − 12: −6 m s⁻² at t = 1 and 6 m s⁻² at t = 3.",
  lambda: set(sp.solve(sp.diff(t**3-6*t**2+9*t, t), t)) == {1, 3} and sp.diff(t**3-6*t**2+9*t, t, 2).subs(t, 1) == -6)

E('kin-int', [
  "a = dv/dt and v = ds/dt (previous card).",
  "Integration reverses differentiation, so v = ∫a dt and s = ∫v dt.",
  "Each integration adds a constant, because many functions have the same derivative. The initial conditions (e.g. at rest at the origin when t = 0) fix the constants.",
], None,
  "A particle has a = 6t − 4 and starts from rest at the origin. Find its displacement when t = 3.",
  "v = 3t² − 4t + c; v(0) = 0 gives c = 0. s = t³ − 2t² + d; s(0) = 0 gives d = 0. s(3) = 27 − 18 = 9 m.",
  lambda: sp.integrate(sp.integrate(6*t-4, (t, 0, t)), (t, 0, 3)) == 9)

E('kin-rest', [
  "'At rest' means not moving at that instant: v = 0.",
  "Maximum or minimum velocity is a stationary point of v, so dv/dt = 0, which is a = 0.",
  "'Returns to the start' means the displacement from the start is zero: s = 0.",
], None,
  "v = 12t − 3t² for t ≥ 0. Find the maximum velocity, and when the particle is next at rest after t = 0.",
  "a = 12 − 6t = 0 at t = 2, v = 24 − 12 = 12 m s⁻¹ (a maximum, since a changes from + to −). v = 3t(4 − t) = 0 at t = 4.",
  lambda: sp.solve(sp.diff(12*t-3*t**2, t), t) == [2] and (12*2-3*4) == 12 and set(sp.solve(12*t-3*t**2, t)) == {0, 4})

E('kin-distance', [
  "∫v dt gives the change in displacement.",
  "If v changes sign, motion one way and motion back partly cancel in that integral.",
  "Distance counts every metre travelled, so split the interval where v = 0, integrate each piece, and add the sizes.",
], None,
  "v = t² − 4t + 3 for 0 ≤ t ≤ 3. Find the displacement and the distance travelled.",
  "v = (t − 1)(t − 3), zero at t = 1. ∫₀¹ v dt = 4/3, ∫₁³ v dt = −4/3. Displacement 0 m; distance 8/3 m.",
  lambda: sp.integrate(t**2-4*t+3, (t, 0, 1)) == sp.Rational(4, 3) and sp.integrate(t**2-4*t+3, (t, 1, 3)) == sp.Rational(-4, 3))

E('suvat-when', [
  "The suvat equations are derived from a straight-line velocity–time graph (see the derivation card).",
  "A straight v–t line has constant gradient, which means constant acceleration.",
  "If a changes with time, the v–t graph is curved and the derivation fails, so use calculus instead.",
], None,
  "a = 2t m s⁻², starting from rest. A student uses v = u + at with a = 6 (the value at t = 3) and gets v = 18 m s⁻¹ at t = 3. Find the correct value.",
  "v = ∫2t dt = t² (v = 0 at t = 0), so v(3) = 9 m s⁻¹. The student assumed a stayed at 6 all the time, but it grew from 0 to 6.",
  lambda: sp.integrate(2*t, (t, 0, 3)) == 9)

E('vertical', [
  "Model: the only force is weight, so the acceleration is g downwards and constant, and suvat applies.",
  "Choose one direction as positive and keep it: with up positive, a = −9.8 m s⁻² throughout, both going up and coming down.",
  "At the highest point the velocity changes from upward to downward, so it is momentarily 0.",
], None,
  "A ball is thrown vertically upwards at 14.7 m s⁻¹ from ground level. Find the greatest height and the time until it lands.",
  "v² = u² + 2as: 0 = 14.7² − 2 × 9.8 × s, s = 11.025 ≈ 11.0 m. Landing: s = 0 = 14.7t − 4.9t², t = 3 s.",
  lambda: eq(14.7**2/(2*9.8), 11.025) and eq(14.7/4.9, 3))

E('st-graph', [
  "The gradient of a graph is the rate of change of the vertical quantity with respect to the horizontal one.",
  "For displacement against time this is ds/dt, which is velocity.",
  "A horizontal line has gradient 0: the particle is at rest.",
], None,
  "A displacement–time graph is a straight line from (0, 20) to (5, 0), with s in metres and t in seconds. Describe the motion.",
  "Gradient = (0 − 20)/5 = −4: the particle moves at constant velocity −4 m s⁻¹, heading back towards the origin, which it reaches at t = 5.",
  lambda: Fr(0-20, 5) == -4)

E('vt-gradient', [
  "The gradient of a velocity–time graph is dv/dt, which is acceleration.",
  "A straight line has constant gradient, so constant acceleration.",
], None,
  "A velocity–time graph is a straight line from (0, 3) to (4, 11). Find the acceleration and check with v = u + at.",
  "a = (11 − 3)/4 = 2 m s⁻². Check: 3 + 2 × 4 = 11 ✓.",
  lambda: Fr(11-3, 4) == 2 and 3+2*4 == 11)

E('vt-area', [
  "Over a short time Δt the displacement is about v × Δt, a thin strip of area under the v–t graph.",
  "Adding the strips gives the area: displacement = ∫v dt.",
  "Where v < 0 the strip is below the axis and counts as negative displacement; distance adds every area as positive.",
], None,
  "A v–t graph rises in a straight line from 0 to 8 m s⁻¹ over 4 s, stays at 8 m s⁻¹ until t = 10 s, then falls in a straight line to 0 at t = 12 s. Find the distance travelled.",
  "Triangle ½ × 4 × 8 = 16, rectangle 6 × 8 = 48, triangle ½ × 2 × 8 = 8. Total 72 m.",
  lambda: 0.5*4*8+6*8+0.5*2*8 == 72)

E('avg-speed', [
  "Definition: average speed = total distance ÷ total time.",
  "The mean of the speeds treats each speed equally, but more time is spent at the lower speed, so the lower speed should count more.",
  "So the two are generally different.",
], None,
  "A car travels 60 km at 30 km h⁻¹ and then 60 km at 60 km h⁻¹. Find the average speed.",
  "Times: 2 h and 1 h. Average speed = 120/3 = 40 km h⁻¹, not the mean 45.",
  lambda: 120/(60/30+60/60) == 40)

E('suvat-derive', [
  "Premise: constant acceleration a, so the v–t graph is a straight line from u (at time 0) to v (at time t).",
  "Gradient = acceleration: a = (v − u)/t, so v = u + at.",
  "Area under the graph = displacement: a trapezium with parallel sides u and v and width t, so s = ½(u + v)t.",
  "Substitute t = (v − u)/a into s = ½(u + v)t: s = (v² − u²)/(2a), so v² = u² + 2as. Substituting v = u + at instead gives s = ut + ½at².",
  "History: Nicole Oresme (14th century) used the area idea for uniformly changing speed; Galileo (Two New Sciences, 1638) showed experimentally that falling distance grows as t².",
], None,
  "Derive v² = u² + 2as from v = u + at and s = ½(u + v)t, then check it with u = 3 m s⁻¹, a = 2 m s⁻², t = 4 s.",
  "t = (v − u)/a, so s = ½(u + v)(v − u)/a = (v² − u²)/(2a). Check: v = 11, s = ½ × 14 × 4 = 28; 11² = 121 = 9 + 2 × 2 × 28 ✓.",
  lambda: 3+2*4 == 11 and 0.5*(3+11)*4 == 28 and 11**2 == 3**2+2*2*28)

# ---------------- FORCES AND NEWTON'S LAWS ----------------
E('n1', [
  "Empirical law (Newton, Principia, 1687, Law I, building on Galileo's experiments with inclined planes): with no resultant force, an object's velocity does not change.",
  "So at rest stays at rest, and moving means constant speed in a straight line.",
  "Equivalently, constant velocity (including rest) ⇔ zero resultant force; a non-zero resultant force is needed to accelerate.",
], "⚠ Newton's laws hold only in a non-accelerating (inertial) frame of reference; in a turning car loose objects seem to accelerate with no force. They also fail at speeds near light (special relativity) and on atomic scales (quantum mechanics).",
  "A car moves at a constant 20 m s⁻¹ along a straight level road with a driving force of 800 N. Find the total resistance.",
  "Constant velocity means zero resultant force, so resistance = driving force = 800 N.",
  lambda: 800-800 == 0)

E('n2', [
  "Empirical law (Newton's second law): the acceleration of an object is proportional to the resultant force and inversely proportional to its mass.",
  "Convention: the newton is chosen so that the constant of proportionality is 1, giving F = ma.",
  "F is the resultant (vector sum) of all the forces, and a is in the same direction as F.",
], "⚠ F = ma assumes constant mass and speeds far below the speed of light. The general form is: resultant force = rate of change of momentum (A-level Physics).",
  "A 1200 kg car accelerates uniformly from rest to 15 m s⁻¹ in 10 s against a resistance of 400 N. Find the driving force.",
  "a = 15/10 = 1.5 m s⁻². D − 400 = 1200 × 1.5 = 1800, so D = 2200 N.",
  lambda: 1200*1.5+400 == 2200)

E('n3', [
  "Empirical law (Newton's third law): forces come in pairs. If A pushes or pulls B, then B pushes or pulls A with an equal and opposite force.",
  "The two forces act on different objects and are of the same type (both gravitational, both contact).",
  "So they never cancel each other in the equation for one object.",
], None,
  "A book of weight 20 N rests on a table. Name the third-law partner of the book's weight, and explain why the normal reaction on the book (also 20 N) is not that partner.",
  "The partner is the book's gravitational pull on the Earth: 20 N upwards, acting on the Earth. The normal reaction acts on the book, like the weight, so it cannot be its partner; it equals 20 N because the book is in equilibrium (first law). Its own partner is the book's 20 N push down on the table.",
  TRUE)

E('weight', [
  "Definition: weight is the gravitational force of the Earth on an object.",
  "In free fall weight is the only force and the acceleration is g.",
  "Newton's second law: W = m × g, acting vertically downwards. Mass stays the same everywhere; weight depends on g.",
], None,
  "Find the weight of a 65 kg person on Earth (g = 9.8 m s⁻²) and on the Moon (g = 1.6 m s⁻²). What is the mass in each place?",
  "Earth: 65 × 9.8 = 637 N. Moon: 65 × 1.6 = 104 N. Mass is 65 kg in both places.",
  lambda: eq(65*9.8, 637) and eq(65*1.6, 104))

E('equilibrium', [
  "Definition: a particle is in equilibrium when it is at rest or moving with constant velocity.",
  "Then its acceleration is 0, so by Newton's second law the resultant force is 0.",
  "A vector is zero only if every component is zero, so the forces balance in every direction.",
], None,
  "Forces (3i + 4j) N, (−5i + 2j) N and F act on a particle in equilibrium. Find F and its magnitude.",
  "F = −[(3 − 5)i + (4 + 2)j] = 2i − 6j N. |F| = √(4 + 36) = √40 = 2√10 ≈ 6.32 N.",
  lambda: (-(3-5), -(4+2)) == (2, -6) and eq(math.hypot(2, -6), 2*math.sqrt(10)))

E('resultant-vec', [
  "Definition: the resultant is the single force with the same effect as all the forces together, their vector sum.",
  "Vectors add component by component, so add the i parts and the j parts separately.",
  "Magnitude by Pythagoras; direction from tan θ = (j part)/(i part), checking the quadrant.",
], None,
  "Find the resultant of (2i − 3j) N and (4i + 11j) N, its magnitude and its direction from i.",
  "R = 6i + 8j N. |R| = 10 N. tan θ = 8/6, θ = 53.1° anticlockwise from i.",
  lambda: math.hypot(6, 8) == 10 and round(math.degrees(math.atan2(8, 6)), 1) == 53.1)

E('n2-vector', [
  "F = ma is a vector equation: force and acceleration point the same way.",
  "Two vectors are equal only if their components are equal, so F = ma holds separately in the i and j directions.",
  "So a = F/m component by component, and |a| = √(a₁² + a₂²).",
], None,
  "A 4 kg particle has resultant force (12i − 16j) N. Find its acceleration vector and the magnitude of the acceleration.",
  "a = (12i − 16j)/4 = 3i − 4j m s⁻². |a| = 5 m s⁻².",
  lambda: (12/4, -16/4) == (3, -4) and math.hypot(3, -4) == 5)

E('normal-reaction', [
  "The normal reaction R is the contact force from a surface, perpendicular to it.",
  "Vertically, Newton's second law (up positive): R − mg = ma. So R = mg only when a = 0 and no other vertical forces act.",
  "A surface can push but not pull, so R ≥ 0. R = 0 means the object is about to lose contact.",
], None,
  "A 70 kg person stands in a lift that is accelerating downwards at 1.2 m s⁻². Find R. What acceleration would make R = 0?",
  "Down positive: 70g − R = 70 × 1.2, so R = 70(9.8 − 1.2) = 602 N. R = 0 when the downward acceleration is g = 9.8 m s⁻² (free fall).",
  lambda: eq(70*(9.8-1.2), 602))

E('friction', [
  "Friction is the part of the contact force that acts along the surface.",
  "It opposes the motion, or the motion that would happen without it.",
  "At AS its size is given or found from Newton's second law; it is then treated like any other force.",
], "⚠ At A level friction is modelled by F ≤ μR, with F = μR when sliding (μ is the coefficient of friction). That model, from Amontons (1699) and Coulomb (1785), is itself an empirical approximation.",
  "A 5 kg box is pulled across a rough horizontal floor by a horizontal 30 N force and accelerates at 2 m s⁻². Find the friction force.",
  "30 − F = 5 × 2, so F = 20 N, acting opposite to the motion.",
  lambda: 30-5*2 == 20)

E('connected', [
  "An inextensible string keeps a fixed length, so the two particles move the same distance in the same time: same speed and same acceleration (derivatives of equal distances).",
  "A light string has no mass, so the resultant force on any piece of it is 0 × a = 0: the tension is the same all along it.",
  "A smooth pulley adds no friction, so the tension is the same on both sides.",
  "Then write F = ma for each particle separately, with the same a and T.",
], None,
  "Particles of mass 3 kg and 5 kg hang on either side of a smooth pulley, joined by a light inextensible string. Find the acceleration and the tension (g = 9.8 m s⁻²).",
  "5 kg: 5g − T = 5a. 3 kg: T − 3g = 3a. Add: 2g = 8a, a = 2.45 m s⁻². T = 3(9.8 + 2.45) = 36.75 ≈ 36.8 N.",
  lambda: eq(2*9.8/8, 2.45) and eq(3*(9.8+2.45), 36.75) and eq(5*9.8-36.75, 5*2.45))

E('whole-system', [
  "Write Newton's second law for each part: for the car D − R₁ − T = m₁a, for the trailer T − R₂ = m₂a.",
  "The tension appears with opposite signs (Newton's third law), so adding the equations cancels it: D − R₁ − R₂ = (m₁ + m₂)a.",
  "So the whole system behaves like one body with only external forces, giving a without knowing T.",
  "Then use one part alone to find T.",
], None,
  "A 1000 kg car tows a 400 kg trailer. The driving force is 2500 N; resistances are 300 N on the car and 100 N on the trailer. Find the acceleration and the tension in the tow bar.",
  "Whole system: 2500 − 400 = 1400a, a = 1.5 m s⁻². Trailer: T − 100 = 400 × 1.5, T = 700 N.",
  lambda: eq((2500-400)/1400, 1.5) and 400*1.5+100 == 700 and eq(2500-300-700, 1000*1.5))

E('string-slack', [
  "A string can only pull, and only while it is taut.",
  "Once it breaks, or goes slack (for example when one particle hits the floor), the tension is 0.",
  "So the other particle now moves under its remaining forces only, with a new acceleration, and its speed at that moment is the starting speed for the next stage.",
], None,
  "A particle on a rough horizontal surface is moving at 6 m s⁻¹ when the string pulling it breaks. Friction then gives a deceleration of 2 m s⁻². How far does it travel before stopping?",
  "v² = u² + 2as: 0 = 36 − 4s, s = 9 m.",
  lambda: 36/4 == 9)

E('model-light', [
  "If a string had mass m_s, the resultant force on it would be m_s × a, so the tensions at its two ends would differ (unless a = 0).",
  "Model 'light': the mass is negligible, so the tension is the same throughout.",
  "Model 'inextensible': the length does not change, so connected particles share the same speed and acceleration.",
], None,
  "A rope of mass 0.5 kg drags a 2 kg block across a smooth floor. A 5 N force pulls the front of the rope. Find the tension at the block end, and explain why 'light' is needed for equal tensions.",
  "Whole system: 5 = 2.5a, a = 2 m s⁻². Block: T = 2 × 2 = 4 N. The front tension is 5 N; the 1 N difference accelerates the rope's own mass (0.5 × 2). With a light rope the difference would be 0.",
  lambda: 5/2.5 == 2 and 2*2 == 4 and 0.5*2 == 1)

E('model-smooth', [
  "Model 'smooth': no friction acts on the surface or pulley.",
  "So on a smooth surface the contact force is only the normal reaction, and on a smooth pulley the tension is the same either side.",
  "Real surfaces and pulleys have some friction, so smooth-model predictions are idealised (usually overestimating speeds and distances).",
], None,
  "A 2 kg block slides on a horizontal surface with initial speed 4 m s⁻¹. How far does it travel in 3 s if the surface is smooth? How far if a friction force of 3 N acts?",
  "Smooth: no horizontal force, constant speed, 12 m. Friction: a = −1.5 m s⁻², it stops when t = 4/1.5 = 8/3 s < 3 s, so it travels 4²/(2 × 1.5) = 16/3 ≈ 5.33 m and then stays at rest.",
  lambda: 4*3 == 12 and eq(4/1.5, 8/3) and eq(16/3, 4**2/(2*1.5)))

E('model-air', [
  "Model 'particle': the object's mass acts at a single point, so its size, shape and rotation are ignored.",
  "Ignoring air resistance and treating g as constant means the only force in flight is weight, so the acceleration is g throughout.",
  "Air resistance acts against motion, so a real object falling has a smaller acceleration and reaches lower speeds than the model predicts.",
], None,
  "A ball is dropped from 20 m. Find the speed at which it hits the ground under the model, and say whether a real ball would be faster or slower, and why.",
  "v² = 0 + 2 × 9.8 × 20 = 392, v = 19.8 m s⁻¹. A real ball would be slower: air resistance opposes the motion, so its acceleration is less than g.",
  lambda: r3(math.sqrt(2*9.8*20)) == 19.8)

E('model-refine', [
  "Every model leaves things out to make the mathematics manageable.",
  "Refining a model means putting back one ignored feature that matters in the context: air resistance, friction, size or rotation, variable forces, a more accurate g, or a pulley with mass or friction.",
  "A good refinement is specific to the situation and says what it would change.",
], None,
  "A sprinter is modelled as a particle with constant acceleration 2 m s⁻² over 100 m from rest. What finishing speed does the model predict? Explain why it is unrealistic and suggest a refinement.",
  "v² = 2 × 2 × 100 = 400, v = 20 m s⁻¹. Elite sprinters reach only about 12 m s⁻¹: acceleration falls as speed rises. Refinement: let the acceleration decrease with time (a variable-acceleration model).",
  lambda: math.sqrt(2*2*100) == 20)

# ---------------- EXAM CONVENTIONS ----------------
E('exact', [
  "Convention: 'exact' means no rounding, so surds, fractions, π, e and ln stay as symbols.",
  "Reason: a decimal is rounded and has lost information, and the error grows in later steps. √2 ≈ 1.414 but 1.414² = 1.999396, not 2.",
  "Exact forms also keep the structure visible (2√3 shows a factor of √3), which later parts often need.",
  "Mark-scheme evidence: Paper 1 Nov 2020 Q6(c) says 'must be exact' and rejects a decimal answer only; the June 2022 Paper 2 examiners' report notes many candidates gave decimal sines where an exact value was requested.",
], None,
  "Show that using 1.41 for √2 when finding (√2)⁴ gives an error, and find the exact value.",
  "1.41⁴ = 3.953 (to 4 s.f.), but (√2)⁴ = ((√2)²)² = 2² = 4 exactly. The rounding error of 0.004 in √2 grew to about 0.05.",
  lambda: round(1.41**4, 3) == 3.953 and (sp.sqrt(2))**4 == 4)

E('accuracy', [
  "Convention: non-exact answers are given to 3 significant figures unless the question says otherwise (angles often to 1 d.p.).",
  "Reason for keeping full accuracy until the end: rounding early introduces an error, and later steps (especially subtracting close numbers) can magnify it.",
  "Mark-scheme evidence: Paper 2 Nov 2020 Q1(b) notes that premature rounding gives an answer that is wrong at 3 s.f.; the Nov 2020 Paper 2 examiners' report says 2 s.f. answers lost accuracy marks.",
], None,
  "An intermediate result is 2.346 (to 4 s.f.). The next step is 100(x − 2.3). Compare the answer using 2.346 with the answer after rounding x to 3 s.f. first.",
  "With 2.346: 100 × 0.046 = 4.6. With 2.35: 100 × 0.05 = 5.0. Rounding early changed the answer by about 9%, because subtracting nearly equal numbers magnifies the rounding error.",
  lambda: eq(100*(2.346-2.3), 4.6) and eq(100*(2.35-2.3), 5.0))

E('dr', [
  "Convention: 'detailed reasoning' (DR) means the mark is for the method, not just the answer.",
  "Reason: a calculator can solve many equations directly, so a bare answer shows nothing about the candidate's mathematics.",
  "Mark-scheme evidence: Paper 1 June 2018 Q1(i) says 'if no intermediate step is seen, M0 A0'; Paper 1 June 2019 Q3(a)(ii) gives calculator roots without factorisation only a special-case B1.",
], None,
  "Under 'detailed reasoning', which would score full marks for solving 2x² − 3x − 5 = 0: (a) 'x = 2.5 or x = −1', or (b) '(2x − 5)(x + 1) = 0, so x = 2.5 or x = −1'? Check the factorisation.",
  "(b): it shows the method. (a) is exactly what a calculator gives, so it shows no reasoning. Check: (2x − 5)(x + 1) = 2x² + 2x − 5x − 5 = 2x² − 3x − 5 ✓.",
  lambda: same((2*x-5)*(x+1), 2*x**2-3*x-5))

E('show-that', [
  "Convention: in 'show that' the answer is printed, so the marks are for a complete, correct argument that reaches it.",
  "Reason: an argument that skips steps could hide an error, and working backwards from the answer proves nothing.",
  "So every step must be visible and the result reached exactly, often with a closing statement.",
  "Mark-scheme evidence: Paper 1 June 2023 Q1(a) gives A0 if the line before the given answer is not shown; the June 2024 Paper 2 examiners' report says working that reached the given answer with sign errors did not earn full marks.",
], None,
  "Show that the roots of x² − 6x + 7 = 0 are 3 ± √2. Which line must appear between the formula and the answer?",
  "x = (6 ± √(36 − 28))/2 = (6 ± √8)/2. The needed line is √8 = 2√2, giving (6 ± 2√2)/2 = 3 ± √2.",
  lambda: set(sp.solve(x**2-6*x+7, x)) == {3+sp.sqrt(2), 3-sp.sqrt(2)} and sp.sqrt(8) == 2*sp.sqrt(2))

E('hence', [
  "Convention: 'Hence' means the method must use the result just found; 'hence or otherwise' allows any valid method.",
  "Reason: the question is testing a particular chain of reasoning, and the earlier part is the intended first link.",
  "Mark-scheme evidence: the June 2022 Paper 1 examiners' report says candidates who ignored 'Hence' and solved from the raw table values scored nothing; the June 2025 Paper 2 report notes the 'Hence' link to (2x + 1) was often missing.",
], None,
  "(a) Show that (x − 1) is a factor of f(x) = x³ − 7x + 6. (b) Hence solve f(x) = 0.",
  "(a) f(1) = 1 − 7 + 6 = 0. (b) Using the factor: f(x) = (x − 1)(x² + x − 6) = (x − 1)(x − 2)(x + 3), so x = 1, 2, −3.",
  lambda: (1-7+6) == 0 and same(x**3-7*x+6, (x-1)*(x-2)*(x+3)))

E('command-words', [
  "Convention: OCR's command words tell you how much working is expected.",
  "'Find' or 'Calculate': working may be needed. 'Determine': the answer must be justified, so method must be shown. 'State' or 'Write down': the answer can be given without working.",
  "Mark-scheme evidence: Paper 1 Nov 2020 Q2(b) says 'Determine: answer must follow from correct working seen'; Paper 1 June 2019 Q7(c) was changed from 'Find' to 'Determine' by erratum, so working had to be shown.",
], None,
  "'Determine whether the line y = 2x + 1 meets the curve y = x² + 4.' What must the answer contain?",
  "A justified method: x² + 4 = 2x + 1 gives x² − 2x + 3 = 0, discriminant 4 − 12 = −8 < 0, so no real roots and the line does not meet the curve. A bare 'no' would not be enough.",
  lambda: (4-12) == -8 and sp.solve(x**2-2*x+3, x) == [])

E('sketch-plot', [
  "Convention: a sketch shows the correct shape and labels the key features (intercepts, turning points, asymptotes); a plot marks calculated points accurately; a drawing is accurate, using a ruler.",
  "Reason: a sketch is for showing understanding of the shape and where it meets the axes, not for reading off values.",
  "Examiners' evidence: the June 2018 Paper 1 report criticises sketches with tails veering away from the axes or branches in the wrong quadrants.",
], None,
  "What key features must a sketch of y = (x − 2)(x + 1)(x − 3) show? Find them.",
  "Positive cubic shape (bottom-left to top-right), x-intercepts at −1, 2 and 3, and the y-intercept (0 − 2)(0 + 1)(0 − 3) = 6.",
  lambda: (0-2)*(0+1)*(0-3) == 6 and set(sp.solve((x-2)*(x+1)*(x-3), x)) == {-1, 2, 3})

E('in-context', [
  "Convention: 'in context' means using the situation's words: say what the variable measures and give units.",
  "Reason: a statement such as 'the gradient is 45' could describe anything; the mark is for showing what it means here.",
  "Mark-scheme evidence: Paper 1 June 2018 Q11(i) requires the binomial condition 'in context' and lists a condition stated without context as the error; Paper 1 June 2022 Q8(a) says 'first mark must be in context'.",
], None,
  "For C = 45d + 30 (C in £, d in days), a student writes 'the gradient is 45 and the intercept is 30'. Rewrite this in context.",
  "'Each extra day of hire costs £45, and there is a fixed charge of £30.'",
  TRUE)

E('notation', [
  "Convention: write results in mathematical notation, for example P(X ≤ 4) = 0.630 where X ~ B(10, 0.4), and 2.1 × 10⁻³.",
  "Reason: calculator syntax (binomcdf(…), 2.1E−3) is not mathematics and does not say which probability was found; the notation shows the examiner the correct tail.",
  "Mark-scheme evidence: in hypothesis tests using P(X = 36) instead of P(X ≤ 36) loses marks (Paper 1 June 2018 Q12), so the probability must be identified; Paper 1 June 2026 Q5(b) requires 'lim h → 0' to be written.",
], None,
  "Rewrite 'binomcdf(20, 0.3, 7) = 0.772' and '3.2E−4' in proper notation, and check the probability.",
  "P(X ≤ 7) = 0.772, where X ~ B(20, 0.3). 3.2 × 10⁻⁴.",
  lambda: round(binom.cdf(7, 20, 0.3), 3) == 0.772)
