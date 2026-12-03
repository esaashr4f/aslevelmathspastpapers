"""Part 3: probability, distributions and hypothesis tests plain layer."""
P = {}


def E(q, lines, a):
    return {"question": q, "lines": lines, "answer": a}


BIN = "from scipy.stats import binom\n"

P["N-PROB-addition"] = dict(
    intro="A probability is a number from 0 to 1 that measures how likely an event is: 0 means impossible and 1 means certain. "
          "Probability is defined by three rules. No probability is negative. The probability that one of all the possible outcomes happens is 1. "
          "For events that cannot happen together, probabilities add. "
          "The addition rule extends the last rule to events that can overlap, so that the overlap is not counted twice.",
    example=E("One card is drawn from a pack of 52. Find P(heart or king).",
              ["P(heart) = 13/52, because 13 of the 52 cards are hearts and each card is equally likely.",
               "P(king) = 4/52.",
               "One card is both: the king of hearts. P(heart and king) = 1/52.",
               "Adding 13/52 + 4/52 counts the king of hearts twice, so subtract it once: 13/52 + 4/52 − 1/52 = 16/52.",
               "Check by counting: 13 hearts plus the 3 other kings is 16 cards."],
              "P(heart or king) = 16/52 = 4/13."),
    statement="P(A ∪ B) = P(A) + P(B) − P(A ∩ B). If A and B are mutually exclusive, P(A ∩ B) = 0, so P(A ∪ B) = P(A) + P(B).",
    steps=["Split 'A or B' into two pieces that cannot both happen: A, and 'B but not A'.",
           "B itself splits into 'B and A' and 'B but not A', so P(B but not A) = P(B) − P(A ∩ B).",
           "Add the two pieces from the first step: P(A ∪ B) = P(A) + P(B) − P(A ∩ B)."],
    symbols=["P(A): the probability of the event A.",
             "event: a set of possible outcomes, such as 'the card is a heart'.",
             "A ∪ B: read 'A union B'. A happens, or B happens, or both.",
             "A ∩ B: read 'A intersection B'. A and B both happen.",
             "mutually exclusive: the events cannot both happen, so P(A ∩ B) = 0."],
    exam_plain="Show the method as well as the value. In P1 nov2021 13(b), the argument ½(1 − 0.02) = 0.49 earned a method mark (M1) and an accuracy mark (A1).",
    chk="assert sp.Rational(13,52)+sp.Rational(4,52)-sp.Rational(1,52)==sp.Rational(16,52)==sp.Rational(4,13) and 13+3==16\n"
        "assert abs((1-0.02)/2-0.49)<1e-12")

P["N-PROB-independence"] = dict(
    intro="Two events are independent when one happening does not change the probability of the other. "
          "The precise definition is P(A ∩ B) = P(A) × P(B). "
          "To test whether two events are independent, work out both sides and compare. "
          "Independent is a different idea from mutually exclusive, which means the events cannot both happen.",
    example=E("Roll a fair die. A = 'even', B = 'at most 2', C = 'at most 3'. Are A and B independent? Are A and C?",
              ["A = {2, 4, 6}, so P(A) = 3/6 = 1/2. B = {1, 2}, so P(B) = 2/6 = 1/3.",
               "A and B both happen only for a 2, so P(A ∩ B) = 1/6.",
               "P(A) × P(B) = 1/2 × 1/3 = 1/6, which equals P(A ∩ B). So A and B are independent.",
               "C = {1, 2, 3}, so P(C) = 1/2. A and C both happen only for a 2, so P(A ∩ C) = 1/6.",
               "P(A) × P(C) = 1/2 × 1/2 = 1/4, which is not 1/6. So A and C are not independent."],
              "A and B are independent. A and C are not."),
    statement="A and B are independent when P(A ∩ B) = P(A) × P(B): knowing one happened does not change the probability of the other. To test independence, work out both sides.",
    steps=["Independence is defined by the product rule P(A ∩ B) = P(A)P(B).",
           "When outcomes are equally likely, this says: the fraction of B's outcomes that are also in A equals the fraction of all outcomes that are in A. So knowing B happened does not change the chance of A.",
           "If A and B are mutually exclusive, P(A ∩ B) = 0. If both have non-zero probability, P(A)P(B) is not 0, so they cannot be independent."],
    symbols=["independent: P(A ∩ B) = P(A) × P(B).",
             "{2, 4, 6}: curly brackets list the outcomes that make up an event."],
    exam_plain="Find every combination of outcomes that gives the result, multiply the probabilities for each, then add them [P1 nov2021 13(a)].",
    chk="from fractions import Fraction as Fr\n"
        "A={2,4,6}; B={1,2}; C={1,2,3}; p=lambda s: Fr(len(s),6)\n"
        "assert p(A)==Fr(1,2) and p(B)==Fr(1,3) and p(A&B)==Fr(1,6)==p(A)*p(B)\n"
        "assert p(C)==Fr(1,2) and p(A&C)==Fr(1,6) and p(A)*p(C)==Fr(1,4)!=p(A&C)")

P["N-PROB-bounds-complement"] = dict(
    intro="The complement of an event A, written A′, is the event 'A does not happen'. "
          "Exactly one of A and A′ happens, so their probabilities add to 1. This gives P(A′) = 1 − P(A). "
          "It also shows that no probability can be more than 1. "
          "'At least one' questions are usually easiest as 1 − P(none).",
    example=E("A spinner lands on red with probability 0.35. Find P(not red). Then a fair coin is tossed 4 times: find P(at least one head).",
              ["P(not red) = 1 − 0.35 = 0.65, because the spinner either lands on red or it does not.",
               "The complement of 'at least one head' is 'no heads', which means four tails.",
               "The tosses do not affect each other, so P(four tails) = ½ × ½ × ½ × ½ = 1/16.",
               "P(at least one head) = 1 − 1/16 = 15/16."],
              "P(not red) = 0.65 and P(at least one head) = 15/16 = 0.9375."),
    statement="For every event A: P(A′) = 1 − P(A), and 0 ≤ P(A) ≤ 1. 'At least one' is usually easiest as 1 − P(none).",
    steps=["A and A′ cannot both happen, and one of them must happen: together they make up every possible outcome.",
           "By the rule for events that cannot happen together, P(A) + P(A′) = P(all outcomes) = 1.",
           "P(A′) is at least 0, so P(A) = 1 − P(A′) is at most 1.",
           "Separate rolls of a fair die do not affect each other, so their probabilities multiply: P(no six in 3 rolls) = (5/6)³."],
    symbols=["A′: read 'A dash' or 'not A'. It is the event that A does not happen.",
             "sample space: the set of all possible outcomes of the experiment.",
             "0 ≤ P(A) ≤ 1: the probability of A is between 0 and 1, including 0 and 1."],
    exam_plain="The complement route is accepted for full marks. In P1 jun2018 10(ii), 1 − (5/8)² = 39/64 earned both method marks (M1 M1) and the accuracy mark (A1).",
    chk="assert abs(1-0.35-0.65)<1e-12 and sp.Rational(1,2)**4==sp.Rational(1,16) and 1-sp.Rational(1,16)==sp.Rational(15,16)==sp.Rational(9375,10000)\n"
        "assert 1-sp.Rational(5,8)**2==sp.Rational(39,64) and 1-sp.Rational(5,6)**3==sp.Rational(91,216)")

P["N-PROB-diagrams"] = dict(
    intro="Tree diagrams, Venn diagrams and two-way tables organise the outcomes so you can find probabilities without missing or double-counting any. "
          "On a tree, each branch shows the probability of one stage, given what happened before it. "
          "Multiply along a route to get the probability of that route. Add the probabilities of the different routes that give the result you want.",
    example=E("A bag has 3 red and 5 blue counters. Two are taken out without replacement. Find P(both the same colour).",
              ["Route red then red: 3/8 for the first. Then 2 red are left out of 7, so 2/7. Multiply: 3/8 × 2/7 = 6/56.",
               "Route blue then blue: 5/8, then 4/7. Multiply: 5/8 × 4/7 = 20/56.",
               "These two routes cannot both happen, so add: 6/56 + 20/56 = 26/56.",
               "Simplify: 26/56 = 13/28."],
              "P(both the same colour) = 13/28 ≈ 0.464."),
    statement="Tree diagram: multiply along branches, where each branch probability is for that stage given what happened before. Add the results for different routes. "
              "Venn diagram or two-way table: fill in the overlap first, then the rest, so that the total is 1 (or the sample size).",
    steps=["Multiplying along a route uses the product rule for stages. Each later branch already uses the probability given what happened earlier.",
           "Different routes are different outcomes that cannot both happen, so their probabilities add."],
    symbols=["without replacement: an item taken out is not put back, so the next draw is from fewer items.",
             "two-way table: a table that counts items by two features at once.",
             "Venn diagram: overlapping circles inside a rectangle. The overlap shows A ∩ B, and the rectangle is the sample space."],
    exam_plain="Each correct product can earn its own method mark (M1) before you add them [P1 jun2019 12]. "
               "Note ⚠: a branch probability 'given the first draw' is a conditional probability. Its general formula, P(A | B) = P(A ∩ B)/P(B), is in Year 2.",
    chk="r=sp.Rational(3,8)*sp.Rational(2,7); b=sp.Rational(5,8)*sp.Rational(4,7)\n"
        "assert r==sp.Rational(6,56) and b==sp.Rational(20,56) and r+b==sp.Rational(26,56)==sp.Rational(13,28) and abs(float(sp.Rational(13,28))-0.464)<0.0005")

P["N-DIST-discrete"] = dict(
    intro="A random variable is a quantity whose value is decided by chance, such as the score on a die. "
          "It is discrete if its possible values are separate and can be listed. "
          "Its probability distribution gives each possible value together with its probability. "
          "All these probabilities are 0 or more, and together they add up to 1.",
    example=E("P(X = x) = k(x + 1) for x = 0, 1, 2, 3. Find k and P(X ≤ 1).",
              ["Write the probabilities: k, 2k, 3k, 4k for x = 0, 1, 2, 3.",
               "They must add to 1: k + 2k + 3k + 4k = 10k = 1.",
               "So k = 1/10 = 0.1.",
               "P(X ≤ 1) = P(X = 0) + P(X = 1) = 0.1 + 0.2 = 0.3."],
              "k = 0.1 and P(X ≤ 1) = 0.3."),
    statement="A discrete random variable X takes values x₁, x₂, … with probabilities that are all at least 0 and add to 1. "
              "A table or a formula (such as P(X = x) = kx) defines it. Use 'the probabilities add to 1' to find unknown constants.",
    steps=["The values of X cannot happen together and between them cover every outcome, so their probabilities add to 1.",
           "That gives a linear equation in k; solve it.",
           "The probability that X is one of several values is the sum of their probabilities, since the values cannot happen together."],
    symbols=["random variable: a quantity whose value is decided by chance.",
             "X: a capital letter names the random variable. A small x stands for a particular value it can take.",
             "P(X = x): the probability that X takes the value x.",
             "P(X ≤ x): the probability that X is x or less.",
             "x₁, x₂, …: the first value, the second value, and so on."],
    exam_plain="Write the equation 'probabilities add to 1' for the method mark. In P1 jun2018 10(i) that was 3/8 + 5/16 + 5p = 1.",
    chk="k=sp.symbols('k')\n"
        "assert sp.solve(k+2*k+3*k+4*k-1,k)==[sp.Rational(1,10)] and sp.Rational(1,10)+sp.Rational(2,10)==sp.Rational(3,10)\n"
        "p=sp.symbols('p'); assert sp.solve(sp.Rational(3,8)+sp.Rational(5,16)+5*p-1,p)==[sp.Rational(1,16)]")

P["N-DIST-binomial-formula"] = dict(
    intro="Suppose X counts the successes in n trials that do not affect each other, each with success probability p. "
          "Then the probability of exactly r successes is ⁿCr pʳ(1 − p)ⁿ⁻ʳ. This is the binomial distribution, written X ~ B(n, p). "
          "The formula comes from two facts. One particular order of r successes and n − r failures has probability pʳ(1 − p)ⁿ⁻ʳ, and there are ⁿCr such orders.",
    example=E("X ~ B(4, 0.2). Find P(X = 1).",
              ["The orders with exactly one success are SFFF, FSFF, FFSF and FFFS: 4 orders, which is ⁴C₁ = 4.",
               "Each order has probability 0.2 × 0.8 × 0.8 × 0.8 = 0.2 × 0.8³ = 0.1024, multiplying because the trials do not affect each other.",
               "The orders cannot happen together, so add: 4 × 0.1024 = 0.4096.",
               "The formula gives the same: ⁴C₁ × 0.2¹ × 0.8³ = 4 × 0.2 × 0.512 = 0.4096."],
              "P(X = 1) = 0.4096."),
    statement="If X ~ B(n, p), then P(X = r) = ⁿCr pʳ(1 − p)ⁿ⁻ʳ for r = 0, 1, …, n.",
    steps=["One particular sequence with r successes and n − r failures has probability pʳ(1 − p)ⁿ⁻ʳ, multiplying because the trials are independent.",
           "The number of such sequences is the number of ways to choose which r of the n trials are successes: ⁿCr.",
           "The sequences cannot happen together, so add their probabilities: ⁿCr copies of pʳ(1 − p)ⁿ⁻ʳ."],
    symbols=["trial: one go at the experiment, ending in success or failure.",
             "B(n, p): the binomial distribution with n trials and success probability p.",
             "X ~ B(n, p): read 'X follows the binomial distribution with n trials and probability p'. The ~ means 'has the distribution'.",
             "ⁿCr: read 'n choose r'. The number of ways to choose r items from n when order does not matter.",
             "S, F: success, failure."],
    exam_plain="In a 'show that', write the formula with the numbers in for the first method mark (M1). "
               "In P1 specimen 10(c), the explanation mark (E1) needed both values shown and the conclusion stated.",
    chk=BIN + "assert sp.binomial(4,1)==4 and abs(0.2*0.8**3-0.1024)<1e-12 and abs(4*0.1024-0.4096)<1e-12 and abs(0.8**3-0.512)<1e-12\n"
        "assert abs(binom.pmf(1,4,0.2)-0.4096)<1e-12")

P["N-BIN-probability-link"] = dict(
    intro="The binomial expansion multiplies out (q + p)ⁿ. If p is the success probability and q = 1 − p is the failure probability, each term of that expansion is one binomial probability. "
          "The term containing pʳ is P(X = r). Because q + p = 1, all the terms add to 1ⁿ = 1, as the probabilities of all outcomes must.",
    example=E("X ~ B(3, 0.4). Expand (0.6 + 0.4)³ and match the terms to probabilities.",
              ["0.6³ = 0.216: no successes, so this is P(X = 0).",
               "3 × 0.6² × 0.4 = 0.432: one success, so this is P(X = 1).",
               "3 × 0.6 × 0.4² = 0.288: two successes, so this is P(X = 2).",
               "0.4³ = 0.064: three successes, so this is P(X = 3).",
               "Total: 0.216 + 0.432 + 0.288 + 0.064 = 1, which is (0.6 + 0.4)³ = 1³."],
              "The four terms are P(X = 0), P(X = 1), P(X = 2) and P(X = 3), and they add to 1."),
    statement="Let X ~ B(n, p) and q = 1 − p. Then the terms of (q + p)ⁿ = Σ ⁿCr qⁿ⁻ʳpʳ are exactly P(X = 0), P(X = 1), …, P(X = n). They add to (q + p)ⁿ = 1ⁿ = 1.",
    steps=["From the binomial distribution, P(X = r) = ⁿCr pʳqⁿ⁻ʳ.",
           "By the binomial theorem, the term of (q + p)ⁿ containing pʳ is ⁿCr qⁿ⁻ʳpʳ, which is that same probability.",
           "So the probabilities add to (q + p)ⁿ = 1ⁿ = 1, as the probabilities of all possible outcomes must."],
    symbols=["q: the failure probability, q = 1 − p.",
             "Σ: 'add up all of'. Here it adds the terms for r = 0, 1, …, n."],
    exam_plain="If asked which expansion gives the probabilities, write the whole bracket with its power: (0.92 + 0.08)¹⁵⁰ [P1 jun2022 9(a)(ii)]. The general-term formula alone was refused there.",
    chk=BIN + "t=[0.6**3,3*0.6**2*0.4,3*0.6*0.4**2,0.4**3]\n"
        "assert all(abs(a-b)<1e-12 for a,b in zip(t,[0.216,0.432,0.288,0.064])) and abs(sum(t)-1)<1e-12\n"
        "assert all(abs(binom.pmf(r,3,0.4)-t[r])<1e-12 for r in range(4)) and abs(0.92+0.08-1)<1e-12")

P["N-DIST-cumulative"] = dict(
    intro="A cumulative probability is the probability of a value up to and including some number: P(X ≤ r). "
          "For a binomial X it is the sum P(X = 0) + P(X = 1) + … + P(X = r). Your calculator's cumulative binomial function adds these for you. "
          "Other questions, such as 'at least 3', are turned into this form using the complement.",
    example=E("X ~ B(10, 0.3). Find P(X ≤ 2), P(X ≥ 3) and P(2 ≤ X ≤ 4).",
              ["P(X = 0) ≈ 0.0282, P(X = 1) ≈ 0.1211 and P(X = 2) ≈ 0.2335, from the binomial formula.",
               "P(X ≤ 2) = 0.0282 + 0.1211 + 0.2335 ≈ 0.3828. The calculator's cumulative function gives this directly.",
               "'At least 3' is everything except 'at most 2', so P(X ≥ 3) = 1 − P(X ≤ 2) ≈ 1 − 0.3828 = 0.6172.",
               "'2 to 4' is 'at most 4' with 'at most 1' removed: P(X ≤ 4) − P(X ≤ 1) ≈ 0.8497 − 0.1493 = 0.7004."],
              "P(X ≤ 2) ≈ 0.3828, P(X ≥ 3) ≈ 0.6172 and P(2 ≤ X ≤ 4) ≈ 0.7004."),
    statement="P(X ≤ r) is the sum P(X = 0) + … + P(X = r); on the calculator this is the cumulative binomial function. "
              "Other forms convert. P(X ≥ r) = 1 − P(X ≤ r − 1). P(X > r) = 1 − P(X ≤ r). P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a − 1).",
    steps=["X can only be a whole number, so 'X ≥ 8' and 'X ≤ 7' cover every case without overlap. So P(X ≥ 8) = 1 − P(X ≤ 7).",
           "Each cumulative probability is a sum of single binomial probabilities from the formula.",
           "The calculator's cumulative function does the adding. Write down what you calculated, such as P(X ≤ 7) = 0.8982, so the examiner can see your method."],
    symbols=["P(X ≤ r): the cumulative probability that X is at most r.",
             "P(X ≥ r): the probability that X is at least r.",
             "cumulative binomial function: the calculator function that gives P(X ≤ r) for a binomial distribution."],
    exam_plain="Write the complement you are using. In P1 jun2018 11(iii), the method mark (M1) was for P(Y ≥ 4) = 1 − P(Y ≤ 3).",
    chk=BIN + "assert [round(binom.pmf(i,10,0.3),4) for i in range(3)]==[0.0282,0.1211,0.2335] and abs(0.0282+0.1211+0.2335-0.3828)<1e-9\n"
        "assert round(binom.cdf(2,10,0.3),4)==0.3828 and round(1-binom.cdf(2,10,0.3),4)==0.6172\n"
        "assert round(binom.cdf(4,10,0.3),4)==0.8497 and round(binom.cdf(1,10,0.3),4)==0.1493 and round(binom.cdf(4,10,0.3)-binom.cdf(1,10,0.3),4)==0.7004\n"
        "assert round(binom.cdf(7,20,0.25),4)==0.8982")

P["N-DIST-binomial-conditions"] = dict(
    intro="The binomial distribution B(n, p) is a model for counting successes. It applies only when four conditions hold. "
          "There is a fixed number n of trials. Each trial is a success or a failure. The trials are independent. The probability p of success is the same every time. "
          "Before using B(n, p), check which conditions are reasonable in the situation, and say which might fail and why.",
    example=E("10 seeds from one packet are planted in one tray. X is the number that germinate. Is B(10, p) a sensible model?",
              ["Fixed number of trials: yes, n = 10 seeds.",
               "Two outcomes: yes, each seed germinates or it does not.",
               "Independent: doubtful. All 10 seeds share the same tray, soil and watering, so if conditions are poor, many fail together.",
               "Same p: reasonable if the seeds come from the same packet, but less so if some are older or damaged."],
              "B(10, p) may not fit well, because the seeds in one tray may not germinate independently of each other."),
    statement="X ~ B(n, p) models the number of successes when four things hold. There is a fixed number n of trials, and each trial has two outcomes. The trials are independent, and p is the same for every trial. "
              "Criticise in context: say which condition might fail, and why.",
    steps=["Every binomial probability is calculated by multiplying probabilities for separate trials, which needs independence and the same p each time.",
           "A model is a simplified description built on assumptions, so it is judged by checking those assumptions against the real situation."],
    symbols=["model: a simplified mathematical description of a real situation, resting on stated assumptions.",
             "parameter: a number that fixes which member of a family of distributions you mean. Here they are n and p.",
             "germinate: a seed starts to grow."],
    exam_plain="Give reasons in context. 'Each patient has the same probability of side effects' scored in P1 jun2019 11(a), but 'the probability is independent' was refused.",
    chk="pass  # the only number is n = 10, read from the question")

P["N-HT-hypotheses"] = dict(
    intro="A hypothesis test uses a sample to judge a claim about a population. "
          "The claim is about a parameter, usually p: the proportion in the whole population, or the probability of success on each trial. "
          "The null hypothesis H₀ says p equals the old or standard value. The alternative hypothesis H₁ says how p differs, in the direction the claim suggests. "
          "Both are written down before looking at the data.",
    example=E("A coin is thought to be biased towards heads. Write the hypotheses for a test.",
              ["The parameter: p, the probability that the coin lands heads on a toss.",
               "H₀ is the standard value for a fair coin: p = 0.5.",
               "The claim is 'towards heads', so H₁ is one-tailed upwards: p > 0.5."],
              "H₀: p = 0.5, H₁: p > 0.5, where p is the probability that the coin shows heads."),
    statement="H₀: p = p₀, the 'no change' value, assumed true for the calculation. H₁: p < p₀ or p > p₀ (one-tailed), or p ≠ p₀ (two-tailed). Choose H₁ from the claim before seeing the data. "
              "p is the population proportion: define it in context. Do not use x̄ or the sample proportion.",
    steps=["By the agreed rules for a test, H₀, H₁ and the significance level are fixed before the data are seen.",
           "The hypotheses are about the population, not the sample. The sample's result is already known, so there is nothing to test about it."],
    symbols=["hypothesis: a statement about a population that a test checks against data.",
             "H₀: read 'H nought'. The null hypothesis, the value assumed true for the calculation.",
             "H₁: read 'H one'. The alternative hypothesis.",
             "p₀: the particular value of p stated in H₀.",
             "≠: not equal to.",
             "one-tailed: H₁ is p < p₀ or p > p₀. two-tailed: H₁ is p ≠ p₀.",
             "significance level: a threshold probability, such as 5%, fixed before the test."],
    exam_plain="Define p in context: 'where p is the probability that the dice shows 2' [P1 nov2021 12(b)]. "
               "There one error (p undefined, two tails, or the wrong direction) gave one mark out of two (B1 B0). Writing p as a percentage was refused in P1 jun2018 12.",
    chk="assert float(sp.Rational(1,2))==0.5")

P["N-HT-conclusion"] = dict(
    intro="A test ends with two sentences. First comes the decision about H₀: 'reject H₀' or 'do not reject H₀'. "
          "Then comes a conclusion about the real situation, in its own words, that is not definite. "
          "A sample can never prove anything about a population, so you write 'there is sufficient evidence to suggest…' or 'there is insufficient evidence to suggest…'.",
    example=E("H₀: p = 0.6, H₁: p > 0.6, where p is the proportion of customers who are satisfied. The test gives P(X ≥ 15) = 0.032 at the 5% significance level. Write the decision and conclusion.",
              ["Compare: 0.032 < 0.05.",
               "So the result is in the 5% tail: reject H₀.",
               "Write the conclusion about the population, in context, without certainty."],
              "0.032 < 0.05, so reject H₀. There is sufficient evidence to suggest that the proportion of customers who are satisfied is greater than 0.6."),
    statement="State the decision about H₀ ('reject H₀' or 'do not reject H₀'). Then give a conclusion in context that is not definite: 'there is sufficient evidence to suggest that…' or 'insufficient evidence'. "
              "Never write 'proves' or 'H₀ is true'.",
    steps=["A test only weighs evidence. Any result could happen by chance whichever hypothesis is true, so it never proves H₀ or H₁.",
           "The hypotheses are about the population parameter, so the conclusion must name it in the situation's own words."],
    symbols=["in context: using the words of the situation (customers, trains), not only symbols.",
             "reject H₀: decide the data are too unlikely if H₀ were true."],
    exam_plain="Match the direction of H₁. For a one-tailed test, 'the proportion has changed' was refused in P1 jun2022 9(b); say 'increased' or 'decreased'.",
    chk="assert 0.032<0.05 and abs(0.6-sp.Rational(3,5))<1e-12")

P["N-HT-p-value-test"] = dict(
    intro="A test asks: if H₀ were true, how surprising is this result? "
          "The p-value is the probability, assuming H₀ is true, of a result at least as extreme as the one observed, in the direction of H₁. "
          "If that probability is at most the significance level α, the result is too unlikely under H₀, so you reject H₀. Otherwise you do not reject H₀.",
    example=E("H₀: p = 0.25, H₁: p > 0.25. In 12 trials there are 6 successes. Test at the 5% significance level.",
              ["If H₀ is true, X ~ B(12, 0.25).",
               "H₁ says p is larger, so 'at least as extreme' means 6 or more: find P(X ≥ 6).",
               "P(X ≥ 6) = 1 − P(X ≤ 5) ≈ 1 − 0.9456 = 0.0544.",
               "Compare with α: 0.0544 > 0.05, so do not reject H₀."],
              "Do not reject H₀. There is insufficient evidence to suggest that p is greater than 0.25."),
    statement="Assume H₀, so X ~ B(n, p₀). Find the probability of the observed value or anything more extreme in the direction of H₁. That is P(X ≥ x) for H₁: p > p₀, and P(X ≤ x) for H₁: p < p₀. "
              "If it is at most α, reject H₀. Otherwise do not reject H₀.",
    steps=["The decision rule is an agreed convention: reject H₀ when the p-value is less than or equal to α.",
           "For a binomial test, the p-value is a cumulative (tail) probability, found on the calculator.",
           "'At least as extreme in the direction of H₁' means the tail beyond the observed value on H₁'s side: P(X ≥ x) when H₁ is p > p₀."],
    symbols=["p-value: the probability, if H₀ is true, of a result at least as extreme as the one observed. It is a different thing from the parameter p.",
             "α: the Greek letter alpha. It stands for the significance level, such as 5% = 0.05.",
             "x: the observed number of successes.",
             "tail: the values at one end of the distribution, beyond a given value."],
    exam_plain="In P1 jun2024 13(b) there was a method mark (M1) for B(50, 0.3) with X = 9, and an accuracy mark (A1) for P(X ≤ 9) = 0.0402. "
               "A further A1FT (an accuracy mark that follows through from your earlier value) was for the explicit comparison 0.0402 < 0.05.",
    chk=BIN + "assert round(binom.cdf(5,12,0.25),4)==0.9456 and round(1-binom.cdf(5,12,0.25),4)==0.0544 and 0.0544>0.05\n"
        "assert round(binom.cdf(9,50,0.3),4)==0.0402 and 0.0402<0.05")

P["N-HT-critical-region"] = dict(
    intro="Instead of finding a p-value for one result, you can list in advance every result that would lead you to reject H₀. "
          "That list is the critical region, also called the rejection region. It is made of the most extreme values whose tail probability is at most α. "
          "The actual significance level is the probability, if H₀ is true, of landing in the critical region. It is usually a little below α.",
    example=E("H₀: p = 0.4, H₁: p > 0.4, n = 20, α = 5%. Find the critical region and the actual significance level.",
              ["If H₀ is true, X ~ B(20, 0.4). Large values of X support H₁, so look at upper tails.",
               "P(X ≥ 12) = 1 − P(X ≤ 11) ≈ 1 − 0.9435 = 0.0565. This is more than 0.05, so 12 is not in the region.",
               "P(X ≥ 13) = 1 − P(X ≤ 12) ≈ 1 − 0.9790 = 0.0210. This is at most 0.05, so 13 is in the region.",
               "The critical region is X ≥ 13. Its probability under H₀ is 0.0210."],
              "Critical region X ≥ 13. Actual significance level ≈ 0.0210 (2.1%)."),
    statement="The critical region is the set of values of X for which H₀ would be rejected: the most extreme values whose tail probability is at most α. "
              "Show the two boundary probabilities. The actual significance level is the probability of landing in the critical region when H₀ is true.",
    steps=["You reject H₀ exactly when the tail probability is at most α, so the critical region is the set of values where that happens.",
           "Tail probabilities grow as the boundary moves towards the middle, so find the two neighbouring boundaries either side of α.",
           "The probability of rejecting H₀ when it is true is the probability of the critical region, worked out assuming H₀."],
    symbols=["critical region (rejection region): the set of values of X that lead to rejecting H₀.",
             "critical value: the boundary value of the critical region, here 13.",
             "actual significance level: the true probability of the critical region if H₀ is true."],
    exam_plain="Show both boundary probabilities. In P1 nov2021 12(c), the accuracy mark (A1) needed both P(X ≤ 4) = 0.0643 and P(X ≤ 3) = 0.0238 to be seen.",
    chk=BIN + "assert round(binom.cdf(11,20,0.4),4)==0.9435 and round(1-binom.cdf(11,20,0.4),4)==0.0565 and 0.0565>0.05\n"
        "assert round(binom.cdf(12,20,0.4),4)==0.9790 and round(1-binom.cdf(12,20,0.4),4)==0.0210 and 0.0210<=0.05\n"
        "assert round(binom.cdf(4,50,1/6),4)==0.0643 and round(binom.cdf(3,50,1/6),4)==0.0238")

P["N-HT-two-tailed"] = dict(
    intro="A two-tailed test is used when the claim is only that p has changed, without saying which way. "
          "Then H₁ is p ≠ p₀, and results that are extreme in either direction count as evidence. "
          "The significance level α is split equally between the two tails. So you compare the tail probability on the side of your result with α/2.",
    example=E("H₀: p = 0.4, H₁: p ≠ 0.4, n = 25, observed x = 4, α = 10%. Carry out the test.",
              ["If H₀ is true, X ~ B(25, 0.4), and the expected number is np = 25 × 0.4 = 10.",
               "4 is below 10, so use the lower tail: P(X ≤ 4) ≈ 0.0095.",
               "Two tails share the 10%, so each tail gets 5%: compare with 0.05.",
               "0.0095 < 0.05, so reject H₀."],
              "Reject H₀. There is sufficient evidence to suggest that p is not 0.4."),
    statement="For H₁: p ≠ p₀, compare the tail probability on the side of the observed value with α/2 (or double it and compare with α). The critical region has two parts, each with probability at most α/2.",
    steps=["'≠' counts extremes in both directions, so the total α is shared: α/2 for each tail.",
           "Each tail probability is a cumulative binomial probability.",
           "The decision rule is the same as for one tail: reject H₀ if the tail probability is at most the share of α given to that tail."],
    symbols=["α/2: half the significance level.",
             "np: the expected number of successes, n × p, if H₀ is true. It tells you which tail the result is in."],
    exam_plain="Compare with half the significance level. In P1 jun2026 11(b)(i), a two-tailed 5% test had to be compared with 0.025, not 0.05.",
    chk=BIN + "assert 25*0.4==10 and round(binom.cdf(4,25,0.4),4)==0.0095 and 0.10/2==0.05 and 0.0095<0.05 and 0.05/2==0.025")

P["N-HT-meaning"] = dict(
    intro="The significance level is the probability of rejecting H₀ when H₀ is in fact true. "
          "The decision rule is built so that this probability is at most α. "
          "Because the conclusion rests on one sample, it can be wrong in either direction: rejecting a true H₀, or failing to reject a false one.",
    example=E("A test of H₀: p = 0.4 against H₁: p > 0.4 with n = 20 has critical region X ≥ 13. If H₀ is true, what is the probability that the test wrongly rejects it?",
              ["Wrongly rejecting means H₀ is true but X lands in the critical region.",
               "If H₀ is true, X ~ B(20, 0.4), so this probability is P(X ≥ 13).",
               "P(X ≥ 13) = 1 − P(X ≤ 12) ≈ 0.0210."],
              "About 0.0210 (2.1%). This is the actual significance level, below the 5% limit."),
    statement="The significance level is the probability of rejecting H₀ when H₀ is actually true. The actual level is the probability of the critical region under H₀. "
              "A sample is used to make an inference about the population, so the conclusion can be wrong either way.",
    steps=["The decision rule rejects only when the tail probability is at most α, so the probability of wrongly rejecting a true H₀ is at most α.",
           "The critical region is built from those tail probabilities, so its probability under H₀ is exactly that chance.",
           "Sample results vary by chance, so a correctly carried-out test can still give a wrong conclusion."],
    symbols=["P(X ≥ 9 | H₀): read 'the probability that X ≥ 9, given that H₀ is true'. The | means 'given'."],
    exam_plain="Not examined on its own. It explains why the significance level matters and why conclusions are written without certainty.",
    chk=BIN + "assert round(1-binom.cdf(12,20,0.4),4)==0.0210 and 0.0210<0.05")
