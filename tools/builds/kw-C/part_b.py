from common import E, ML, P, L, RC

ITEMS = []

# ---------------------------------------------------------------- T-probability
ITEMS.append({
 "id": "T-probability", "name": "Probability calculations",
 "premises": [
  P("For equally likely choices, P(event) = (number of favourable choices)/(number of possible choices).", "definition"),
  P("Multiplication: the probability that two things both happen in sequence is P(first) × P(second, given the first happened). For independent events the second factor is just P(second).", "established result"),
  P("Addition: if outcomes are mutually exclusive, the probability of one or another is the sum.", "established result"),
  P("'Without replacement': once a person or object is chosen it cannot be chosen again, so both the numerator and the denominator of the next probability change.", "definition"),
  P("A Venn diagram shows overlapping events with counts or probabilities in each region; a two-way table shows counts for two categorisations at once; a tree diagram shows stages, with probabilities multiplied along branches.", "convention"),
  P("'Given that B' means we restrict attention to B: the denominator becomes the size (or probability) of B.", "definition")
 ],
 "concrete_case": "A group of 50 people: 30 like tea, 25 like coffee, 12 like both, so 30 + 25 − 12 = 43 like at least one and 7 like neither. Venn regions: tea only 18, both 12, coffee only 13, neither 7. P(tea) = 30/50 = 0.6, P(coffee) = 0.5, P(both) = 12/50 = 0.24. If tea and coffee liking were independent we would need 0.24 = 0.6 × 0.5 = 0.3, so they are not independent. Given a person likes coffee, P(tea) = 12/25 = 0.48, not 0.6: knowing about coffee changed the chance of tea.",
 "derivation": [
  "Without replacement from a group of N containing K 'successes': P(first is a success) = K/N; after removing one success, P(second is a success) = (K − 1)/(N − 1). Multiply: P(both) = K(K − 1)/(N(N − 1)).",
  "Order matters when the two picks are of different types: 'one of each' can happen as (A then B) or (B then A), each with probability (a/N)(b/(N − 1)), so P = 2ab/(N(N − 1)).",
  "Restricted group: if the choice is from 'those who passed at least one subject', the denominator is the size of that group, not the whole sample (P1 June 2023 9(b)).",
  "Overlapping events in sequence: split into mutually exclusive cases by the first choice (e.g. first is in H only, first is in H and G, …), because the first choice changes what is left for the second (P1 June 2019 12).",
  "Three independent values: list every ordered triple that satisfies the condition; each has probability equal to the product of three single probabilities (P1 Nov 2020 11(b)).",
  "Independence check: compute P(A ∩ B) and P(A)P(B) from the table; equal means independent."
 ],
 "statement": "Multiply along a sequence (using the updated numbers without replacement), add over mutually exclusive cases, restrict the denominator for 'given that', and count each order separately.",
 "beyond_as": [
  "⚠ Formal conditional probability P(A | B) = P(A ∩ B)/P(B) and tree diagrams with conditional notation are A level Year 2; the same reasoning is used informally at AS.",
  "⚠ Without replacement, successive picks are not independent; treating them as independent is an approximation that is good only when the group is large (links to S-binomial-conditions)."
 ],
 "history": "John Venn introduced his diagrams in 1880 to represent logical relations between classes; their use for probability came later.",
 "uses": [
  "Probabilities from Venn diagrams and two-way tables, including 'given that' and two chosen without replacement (template venn-two-way-conditional)",
  "Combinations of independent values from a discrete distribution (template discrete-distribution-combined)",
  "Completing a two-way table from totals (P1 Nov 2021 10(a))"
 ],
 "working": {
  "what_examiners_expect": [
   "Write each product of fractions before the answer (e.g. 20/45 × 19/44), with the reduced numerator and denominator for the second pick.",
   "When there are several mutually exclusive cases, write each product and add them.",
   "Multiply by 2 (or list both orders) when the two items are of different types.",
   "For 'given that', show the restricted denominator.",
   "Fractions or 3 s.f. decimals are fine; under DR or 'Determine' the working is required."
  ],
  "mark_lines": [
   ML("One correct product such as 25/100 × 36/99", "M1", "First case of the split.", 1, "jun2019", "12"),
   ML("Another correct product, e.g. 18/100 × 37/99", "M1", "Second case: the first student's subjects change what is left.", 1, "jun2019", "12"),
   ML("All correct terms combined = 87/550 (0.158)", "M1 A1", "Sum of all cases and the value.", 1, "jun2019", "12"),
   ML("Restricted total 45 and 20 passing Maths", "B1", "Using only those who passed at least one subject.", 1, "jun2023", "9(b)"),
   ML("20/45 × 19/44 = 19/99", "M1 A1", "Without replacement product.", 1, "jun2023", "9(b)"),
   ML("2 × 35/60 × 5/59 = 0.0989", "M1 A1", "Two orders, reduced denominator 59.", 1, "jun2024", "10(c)"),
   ML("55/120 for 'given from town A, adult'", "B1", "Denominator restricted to town A.", 1, "nov2021", "10(b)(ii)"),
   ML("Outcomes (1,1,3), (1,1,4), (1,2,4), (2,1,4) identified; products added = 9/125", "B1 M1 A1", "Systematic listing then products of three probabilities.", 1, "nov2020", "11(b)")
  ],
  "accepted_alternatives": [
   "Tree diagrams, if every relevant branch is included.",
   "Decimals (0.0989) or fractions (35/354).",
   "P(first two same) − P(all three same) as a route in June 2022 11(a)(ii)."
  ],
  "refused": [
   "With-replacement products such as 35/60 × 5/60 when choosing two different members (June 2024 10(c)).",
   "20/50 × 19/49 ignoring that only those passing at least one subject are chosen from (June 2023 9(b)).",
   "A single product ignoring overlap, e.g. 43/100 × 37/99 (June 2019 12).",
   "(1/5)³ for 'exactly 1 goal in total' (June 2022 11(a)(i)).",
   "Answer only where 'Determine' is used: SC B1 at most (June 2024 10(c))."
  ],
  "dr": "Nov 2020 11 carried DR: the list of outcomes and the products must be seen."
 },
 "worked_example": {
  "question": "ORIGINAL. In the group of 50 described above (18 tea only, 12 both, 13 coffee only, 7 neither), two different people are chosen at random from those who like at least one drink. (a) Find the probability that both like both drinks. (b) Find the probability that exactly one of the two likes tea only and the other likes coffee only. (c) Show that liking tea and liking coffee are not independent for a person chosen from all 50.",
  "lines": [
   L("Those who like at least one drink: 18 + 12 + 13 = 43", "B1", "Restricted group: the 7 who like neither cannot be chosen."),
   L("(a) 12/43 × 11/42 = 132/1806 = 22/301 ≈ 0.0731", "M1 A1", "Without replacement: one fewer in both numerator and denominator."),
   L("(b) 2 × 18/43 × 13/42 = 468/1806 = 78/301 ≈ 0.259", "M1 A1", "Two orders (tea-only first or coffee-only first)."),
   L("(c) P(T) = 30/50 = 0.6, P(C) = 25/50 = 0.5, P(T ∩ C) = 12/50 = 0.24", "M1", "Read the three probabilities from the diagram."),
   L("P(T) × P(C) = 0.3 ≠ 0.24, so not independent", "A1", "Compare and conclude explicitly.")
  ],
  "answer": "(a) 22/301 ≈ 0.0731; (b) 78/301 ≈ 0.259; (c) 0.6 × 0.5 = 0.3 ≠ 0.24, so not independent."
 },
 "traps": [
  "Using the whole sample (50) when the choice is from a sub-group.",
  "Keeping the same denominator on the second pick (with replacement by mistake).",
  "Forgetting the factor 2 for two different types.",
  "Counting people in the overlap twice when adding Venn regions.",
  "Missing outcomes when listing triples; list systematically by the first value."
 ],
 "reasoning_checks": [
  RC("A box has 5 red and 3 blue counters. Two are taken without replacement. Explain why P(second is red) = 5/8 even though the first is unknown.", "P(second red) = (5/8)(4/7) + (3/8)(5/7) = 20/56 + 15/56 = 35/56 = 5/8. By symmetry, before anything is seen each position is equally likely to hold any counter."),
  RC("In a two-way table, P(A ∩ B) = 0.12, P(A) = 0.3 and P(B) = 0.4. A student says A and B are mutually exclusive because 0.12 is small. Correct them.", "Mutually exclusive needs P(A ∩ B) = 0. Here 0.12 = 0.3 × 0.4, so A and B are independent, not mutually exclusive."),
  RC("Two members are chosen from 60 (40 juniors). Why is P(both junior) not (40/60)²?", "After choosing a junior, 39 juniors remain among 59 people: P = (40/60)(39/59) ≈ 0.441, slightly less than 0.444.")
 ]
})

# ---------------------------------------------------------------- T-binomial-calc
ITEMS.append({
 "id": "T-binomial-calc", "name": "Binomial probability calculations",
 "premises": [
  P("X ~ B(n, p): n independent trials, each a success with probability p; X counts the successes (see F-binomial-dist).", "definition"),
  P("The calculator gives P(X = x) (Binomial PD) and the cumulative probability P(X ≤ x) (Binomial CD).", "convention"),
  P("X takes whole-number values only, so 'X < k' is the same event as 'X ≤ k − 1', and 'X ≥ k' is the complement of 'X ≤ k − 1'.", "established result"),
  P("P(not A) = 1 − P(A).", "established result")
 ],
 "concrete_case": "X ~ B(10, 0.35). 'At least 5' means X = 5, 6, …, 10. Its complement is X = 0, 1, 2, 3, 4, i.e. X ≤ 4. So P(X ≥ 5) = 1 − P(X ≤ 4). A common slip writes 1 − P(X ≤ 5), which wrongly removes X = 5 as well. Table of translations: P(X < 5) = P(X ≤ 4); P(X > 5) = 1 − P(X ≤ 5); P(3 ≤ X ≤ 6) = P(X ≤ 6) − P(X ≤ 2).",
 "derivation": [
  "Identify n (number of trials, fixed in advance) and p (probability of the outcome X counts) from the wording.",
  "Translate the words into an inequality: 'at least k' → X ≥ k; 'more than k' → X > k; 'at most k' → X ≤ k; 'fewer than k' → X < k.",
  "Convert to the form the calculator gives (P(X ≤ something)) using the whole-number property and complements.",
  "For a range a ≤ X ≤ b: P(X ≤ b) − P(X ≤ a − 1), because removing all values up to a − 1 leaves exactly a, …, b.",
  "Binomial of a binomial: if each week has probability q of a property (found from one binomial), then the number of such weeks out of m is a new binomial B(m, q) (P1 June 2018 11(iii)).",
  "Reasonableness check: the mean np shows where the probability is concentrated; a 'tail' probability far from np should be small."
 ],
 "statement": "P(X ≥ k) = 1 − P(X ≤ k − 1); P(X < k) = P(X ≤ k − 1); P(X > k) = 1 − P(X ≤ k); P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a − 1).",
 "beyond_as": [
  "⚠ For continuous distributions (A level Year 2, e.g. normal) P(X < k) = P(X ≤ k); the boundary adjustments here are specific to whole-number variables.",
  "⚠ The calculator value is exact for the model; the model itself is an approximation to reality."
 ],
 "history": None,
 "uses": [
  "Point and cumulative probabilities, and binomial of a binomial (template binomial-probability)",
  "Tail probabilities in hypothesis tests and boundary probabilities for critical regions (template ht-binomial-test)",
  "Stating the model B(n, p) (template binomial-model-validity) and reading it from an expansion (template binomial-expansion-distribution-link)"
 ],
 "working": {
  "what_examiners_expect": [
   "State the distribution with parameters, e.g. Y ~ B(6, 0.318).",
   "Write the probability statement in standard notation, including the complement step: P(Y ≥ 4) = 1 − P(Y ≤ 3) = 0.0854.",
   "Values by calculator ('BC') need no further working, but the event must be correct.",
   "Give 3 s.f. (2 s.f. tail probabilities have been accepted in tests).",
   "Never write calculator syntax such as 'BinomialCD(3,6,0.318)'."
  ],
  "mark_lines": [
   ML("Y ~ B(6, 0.318)", "M1", "Earlier answer used as the new p.", 1, "jun2018", "11(iii)"),
   ML("P(Y ≥ 4) = 1 − P(Y ≤ 3)", "M1", "Correct complement for 'at least 4'.", 1, "jun2018", "11(iii)"),
   ML("= 0.0854", "A1", "Value (0.0845 to 0.0875 allowed).", 1, "jun2018", "11(iii)"),
   ML("X ~ B(150, 0.08)", "B1", "Model with both parameters.", 1, "jun2022", "9(a)(i)"),
   ML("P(X ≤ 36) = 0.0139", "A1", "Lower-tail probability by calculator, cao.", 1, "jun2018", "12"),
   ML("P(X ≥ 51) = 0.138", "A1", "Upper tail, i.e. 1 − P(X ≤ 50).", 1, "jun2019", "11(b)"),
   ML("P(X ≤ 4) = 0.0643 and P(X ≤ 3) = 0.0238", "A1", "Both boundary probabilities for a rejection region.", 1, "nov2021", "12(c)")
  ],
  "accepted_alternatives": [
   "2 s.f. probabilities in tests (e.g. 0.14, 0.040).",
   "Probabilities given as 'P(X ≥ 51) = 0.138' without showing 1 − 0.862."
  ],
  "refused": [
   "P(X = 36) or P(X = 51) instead of the tail probability (a point probability scores A0).",
   "1 − P(X ≤ 51) for P(X ≥ 51) (off by one) (June 2019 examiners' report).",
   "Using a rounded value of p (e.g. 0.1 for 0.097) changes the distribution: June 2019 11(b) gave M0 for B(450, 0.1).",
   "Probability to 1 s.f. (June 2024 examiners' report)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. On each of the 5 working days of a week, the probability that a particular train is late is 0.2, independently. (a) Find the probability that the train is late on exactly one day in a week. (b) Over 4 weeks, find the probability that there are at least 3 weeks in which the train is late on exactly one day.",
  "lines": [
   L("X ~ B(5, 0.2), X = number of late days in a week", "—", "Define the variable and model."),
   L("P(X = 1) = ⁵C₁(0.2)(0.8)⁴ = 0.4096", "B1", "By formula or calculator."),
   L("Y ~ B(4, 0.4096), Y = number of weeks with exactly one late day", "M1", "The answer to (a) becomes the new success probability."),
   L("P(Y ≥ 3) = 1 − P(Y ≤ 2)", "M1", "Complement for 'at least 3'."),
   L("= 0.190 (3 s.f.)", "A1", "Calculator: P(Y ≤ 2) = 0.80956…, so 1 − 0.80956 = 0.19044.")
  ],
  "answer": "(a) 0.4096 (0.410 to 3 s.f.); (b) 0.190."
 },
 "traps": [
  "1 − P(X ≤ k) for 'at least k'.",
  "Using p for the wrong outcome (e.g. 'on time' instead of 'late').",
  "Rounding the first answer before using it as p in the second binomial.",
  "Writing calculator syntax instead of probability notation.",
  "Using n = 20 (days) in part (b) instead of 4 weeks."
 ],
 "reasoning_checks": [
  RC("X ~ B(20, 0.5). Without a calculator, explain why P(X ≥ 11) = P(X ≤ 9).", "With p = 0.5 the distribution is symmetric about 10: P(X = k) = P(X = 20 − k). So the events X ≥ 11 and X ≤ 9 have equal probability."),
  RC("Write P(4 < X ≤ 9) in terms of cumulative probabilities only.", "P(X ≤ 9) − P(X ≤ 4)."),
  RC("A student finds P(X ≥ 3) for X ~ B(8, 0.1) as 0.962. Why is this clearly wrong?", "The mean is 0.8, so 3 or more is far above the mean and should be unlikely. The true value is 1 − P(X ≤ 2) = 0.038; 0.962 is P(X ≤ 2).")
 ]
})

# ---------------------------------------------------------------- T-hypothesis-test
ITEMS.append({
 "id": "T-hypothesis-test", "name": "Binomial hypothesis test",
 "premises": [
  P("A population proportion p is the fraction of the whole population with a property (equivalently the probability that one randomly chosen member has it). It is a fixed but unknown number.", "definition"),
  P("The null hypothesis H₀ states a specific value p = p₀ (the 'no change' or claimed value). The alternative H₁ states the direction being looked for: p > p₀, p < p₀ (one-tailed) or p ≠ p₀ (two-tailed).", "definition"),
  P("Under H₀, the number X of successes in a sample of n is modelled by B(n, p₀).", "convention"),
  P("The significance level α is the probability of rejecting H₀ when H₀ is actually true. It is chosen before the data are seen (e.g. 5%).", "definition"),
  P("The p-value is the probability, assuming H₀, of a result at least as extreme as the one observed, in the direction of H₁.", "definition"),
  P("Decision rule: reject H₀ if the p-value ≤ α (for a two-tailed test, compare the one-tail probability with α/2).", "convention"),
  P("OCR mark schemes require: H₀ and H₁ in terms of p, p defined in context; distribution and observed value; the tail probability; explicit comparison; decision about H₀; non-definite conclusion in context.", "mark-scheme rule")
 ],
 "concrete_case": "A shop claims that 15% of items are returned. The manager thinks it is less. In a random sample of 80 items, 6 are returned (6/80 = 7.5%). Is 6 low enough to doubt 15%? If p really is 0.15, X ~ B(80, 0.15) has mean 12. The chance of getting 6 or fewer is P(X ≤ 6) = 0.0345. So if the claim were true, a result this low would happen only about 3.5% of the time. At the 5% level that is rare enough: reject H₀. Note we did not use P(X = 6) = 0.0205: the question is how surprising '6 or something even more extreme' is.",
 "derivation": [
  "Why a tail probability: any single value has a small probability when n is large (P(X = 6) is small, but so is P(X = 12), the most likely value). Surprise must be measured by the probability of the observed result or anything more extreme in the direction of H₁.",
  "Why α is the probability of wrongly rejecting H₀: we decide in advance to reject whenever the result falls in the most extreme tail whose total probability under H₀ is at most α. If H₀ is true, the chance the result lands there, i.e. the chance we reject a true H₀, is at most α. That is exactly what the significance level controls.",
  "So the p-value method and the critical-region method are the same rule: the p-value ≤ α exactly when the observed value lies in the critical region (see T-critical-region).",
  "Two-tailed tests: H₁: p ≠ p₀ allows extremes in either direction. To keep the total probability of wrongly rejecting at α, each tail gets α/2. So compare the tail probability on the side of the observed value with α/2 (P1 June 2026 11(b)(i)).",
  "Which tail: if the observed x is below the mean np₀, the relevant tail is P(X ≤ x); if above, P(X ≥ x) = 1 − P(X ≤ x − 1). For a one-tailed test, the tail is fixed by H₁.",
  "Not rejecting H₀ does not prove H₀: the data are merely consistent with it. Rejecting H₀ does not prove H₁: a rare event may have happened (probability at most α). Hence the non-definite wording 'evidence to suggest'."
 ],
 "statement": "Test of p: H₀: p = p₀, H₁: p < / > / ≠ p₀ with p defined; under H₀, X ~ B(n, p₀); find the tail probability of the observed x (or the critical region); compare with α (α/2 each tail if two-tailed); reject or do not reject H₀; conclude in context without certainty.",
 "beyond_as": [
  "⚠ 'Accept H₀' is condoned in some OCR schemes (June 2018, June 2023), but it is misleading: failing to find evidence against H₀ is not evidence for it. Write 'do not reject H₀'.",
  "⚠ The significance level is the probability of a Type I error (rejecting a true H₀). There is also a Type II error (not rejecting a false H₀), whose probability depends on the true p; this is beyond AS.",
  "⚠ The test assumes the sample behaves like independent trials with constant p (a random sample). If the sampling was biased, the conclusion is unreliable whatever the arithmetic says (P1 June 2025 12(c)).",
  "⚠ Because X is discrete, the actual probability of rejecting a true H₀ is usually less than the nominal α (see T-critical-region)."
 ],
 "history": "John Arbuthnot (1710) noted that male christenings exceeded female ones in London in each of 82 years; if each year were 50:50 the chance would be (1/2)⁸² ≈ 2 × 10⁻²⁵, so he rejected 'chance', an early significance test. R. A. Fisher's Statistical Methods for Research Workers (1925) popularised p-values and the 5% level; Neyman and Pearson (1933) added the explicit alternative hypothesis and error probabilities. The OCR procedure blends the two approaches.",
 "uses": [
  "Full one-tailed test with a p-value (template ht-binomial-test)",
  "Two-tailed test comparing with α/2 (template ht-binomial-test, P1 June 2026 11(b)(i))",
  "Stating hypotheses only (P1 Nov 2021 12(b), P1 June 2025 12(a))",
  "Explaining why a point probability is the wrong comparison (P1 June 2023 11(a))",
  "Criticising the sampling behind the test (templates binomial-model-validity, sampling-methods)"
 ],
 "working": {
  "what_examiners_expect": [
   "H₀: p = 0.3, H₁: p < 0.3, where p is the proportion of [population] who [property]. Use the decimal/fraction, the letter p, and define it as a population proportion.",
   "Write the model and observed value: X ~ B(50, 0.3), x = 9.",
   "Write the tail probability with its event: P(X ≤ 9) = 0.0402.",
   "Compare explicitly: 0.0402 < 0.05.",
   "Decision about H₀: 'Reject H₀' or 'Do not reject H₀'.",
   "Conclusion in context, non-definite: 'There is sufficient evidence to suggest that the proportion of students who think lunches are satisfactory is less than 0.3.'"
  ],
  "mark_lines": [
   ML("H₀: p = 0.3, where p is the proportion of students at the college who think lunches are satisfactory", "B1", "Null hypothesis in terms of the parameter, with p defined.", 1, "jun2024", "13(b)"),
   ML("H₁: p < 0.3", "B1", "Correct one-tailed alternative; a two-tailed H₁ or undefined p loses one B1.", 1, "jun2024", "13(b)"),
   ML("B(50, 0.3) and X = 9", "M1", "Correct distribution and observed value, stated or implied.", 1, "jun2024", "13(b)"),
   ML("P(X ≤ 9) = 0.0402", "A1", "Tail probability by calculator (2 s.f. allowed).", 1, "jun2024", "13(b)"),
   ML("0.0402 < 0.05", "A1FT", "Explicit comparison with the significance level.", 1, "jun2024", "13(b)"),
   ML("Reject H₀", "M1", "Correct decision from the comparison (dependent on a tail probability).", 1, "jun2024", "13(b)"),
   ML("Sufficient evidence that the proportion who think lunches are satisfactory is less than 0.3", "A1", "In context and not definite ('is < 0.3' or 'has decreased' alone is refused).", 1, "jun2024", "13(b)"),
   ML("H₁: p ≠ 0.2; P(X ≤ 6) = 0.0308 > 0.025, do not reject H₀", "B1 A1 A1FT M1", "Two-tailed: compare with 0.025, not 0.05.", 1, "jun2026", "11(b)(i)"),
   ML("'Need P(X ≥ 50), not P(X = 50)'", "B1", "The p-value is a tail probability.", 1, "jun2023", "11(a)")
  ],
  "accepted_alternatives": [
   "'Where p is the population proportion' wording; 'probability that a randomly chosen student …' in most schemes (but June 2024 refused bare 'probability').",
   "Comparing 1 − p-value with 0.95 (FT allowed in June 2024).",
   "5% for 0.05 (condoned).",
   "'Accept H₁' condoned in June 2024; 'Accept H₀' allowed in June 2018 and June 2023 schemes (but not recommended).",
   "Critical-region method instead of a p-value, if both boundary probabilities are shown."
  ],
  "refused": [
   "Undefined p, or hypotheses with X, x, or 'H₀ = 0.3' (B0 or B1B0) (June 2024 13(b)).",
   "p as a percentage (H₀: p = 20%) (June 2018 12).",
   "Point probability P(X = 9) instead of P(X ≤ 9).",
   "Comparing with 0.05 in a two-tailed 5% test (June 2026 11(b)(i)).",
   "'Do not reject H₁' (June 2024); 'Reject H₁' (June 2025, June 2026).",
   "Definite conclusions: 'the proportion has decreased', 'Dev is correct', 'proves'.",
   "Conclusions about the number rather than the proportion (June 2025 12(b))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A shop claims that 15% of the items it sells are returned. The manager believes that the proportion is lower. In a random sample of 80 items, 6 are returned. Test the manager's belief at the 5% significance level.",
  "lines": [
   L("H₀: p = 0.15, H₁: p < 0.15, where p is the proportion of all items sold by the shop that are returned", "B1 B1", "Hypotheses in terms of p, p defined as a population proportion, direction from 'lower'."),
   L("Under H₀, X ~ B(80, 0.15), where X is the number returned in the sample; observed x = 6", "M1", "Model and observed value."),
   L("P(X ≤ 6) = 0.0345", "A1", "Lower-tail p-value (calculator)."),
   L("0.0345 < 0.05", "A1", "Explicit comparison."),
   L("Reject H₀", "M1", "Decision about H₀."),
   L("There is sufficient evidence at the 5% level to suggest that the proportion of items returned is less than 0.15.", "A1", "Context, not definite.")
  ],
  "answer": "p-value 0.0345 < 0.05: reject H₀; there is evidence to suggest the proportion returned is lower than 15%."
 },
 "traps": [
  "Not defining p, or defining it as the sample proportion.",
  "Two-tailed H₁ for a one-sided claim (or the reverse).",
  "Using P(X = x) instead of the tail.",
  "P(X ≥ x) computed as 1 − P(X ≤ x).",
  "Two-tailed test compared with α instead of α/2.",
  "A decision that contradicts the comparison (e.g. rejecting when 0.055 > 0.05).",
  "'Proves', 'is', 'has decreased' in the conclusion.",
  "Using a rounded p₀ (0.1 for 0.097)."
 ],
 "reasoning_checks": [
  RC("A test at 5% has p-value 0.0544 (H₁: p > 0.25, n = 40, x = 15). A student writes 'reject H₀ because 0.0544 is very close to 0.05'. What is the correct decision and why does closeness not matter?", "Do not reject H₀: the rule fixed in advance is reject only if p-value ≤ 0.05. 0.0544 > 0.05. Changing the rule after seeing the data would change the probability of wrongly rejecting."),
  RC("Explain in one sentence why the significance level equals the probability of rejecting H₀ when it is true.", "We reject exactly when the result lands in the extreme region whose probability under H₀ is at most α, so if H₀ is true the chance of landing there, and hence of rejecting, is at most α."),
  RC("In a two-tailed test at 10%, the observed value is above the mean and P(X ≥ x) = 0.07. Decide.", "Compare 0.07 with 0.05 (half of 10%): 0.07 > 0.05, so do not reject H₀.")
 ]
})

# ---------------------------------------------------------------- T-critical-region
ITEMS.append({
 "id": "T-critical-region", "name": "Critical regions",
 "premises": [
  P("The critical (rejection) region is the set of values of the test statistic X for which H₀ is rejected.", "definition"),
  P("For a lower-tailed test at level α, it is X ≤ c, where c is the largest value with P(X ≤ c) ≤ α under H₀. For an upper tail, X ≥ c with c the smallest value having P(X ≥ c) ≤ α.", "convention"),
  P("For a two-tailed test, each tail is chosen with probability at most α/2.", "convention"),
  P("The actual significance level is the true probability of the critical region under H₀ (the sum of the tail probabilities); it is at most α.", "definition"),
  P("Mark schemes require both boundary probabilities to be seen: the one just inside α and the one just outside.", "mark-scheme rule")
 ],
 "concrete_case": "H₀: p = 0.25, H₁: p < 0.25, n = 30, 5% level. Under H₀, X ~ B(30, 0.25). P(X ≤ 3) = 0.0374 and P(X ≤ 4) = 0.0979. Including 4 would make the chance of wrongly rejecting 9.8% > 5%, so stop at 3: critical region X ≤ 3. The actual significance level is 3.74%, not 5%, because X jumps in whole numbers and no region has probability exactly 0.05.",
 "derivation": [
  "We want the most extreme values (in the direction of H₁) whose total probability under H₀ is as large as possible without exceeding α. Adding values one at a time from the extreme end increases the probability; stop just before it passes α.",
  "So you need the cumulative probability at the last included value (≤ α) and at the next value (> α). That pair proves you have the right boundary, which is why the scheme demands both.",
  "Upper tail: P(X ≥ c) = 1 − P(X ≤ c − 1). Tabulate P(X ≤ c − 1) for several c and find the smallest c with 1 − P(X ≤ c − 1) ≤ α.",
  "Two-tailed: do each tail separately with α/2. The actual significance level is the sum of the two tail probabilities.",
  "Equivalence with the p-value method: an observed x lies in the critical region exactly when its tail probability is ≤ α (because the region is built from tail probabilities)."
 ],
 "statement": "Lower tail: largest c with P(X ≤ c) ≤ α; upper tail: smallest c with P(X ≥ c) ≤ α; two-tailed: α/2 in each tail. Actual significance level = P(X in critical region | H₀) ≤ α.",
 "beyond_as": [
  "⚠ For continuous test statistics (A level Year 2 normal tests) the actual significance level equals α exactly; the gap here is a discreteness effect.",
  "⚠ Some textbooks define a two-tailed region by 'as close to α/2 as possible'; OCR uses 'not exceeding α/2' in each tail."
 ],
 "history": "The critical-region idea comes from Neyman and Pearson (1933), who framed a test as a rule fixed before sampling, with a controlled probability of wrongly rejecting H₀.",
 "uses": [
  "Finding a rejection region for a one-tailed test, showing both probabilities (template ht-binomial-test, P1 Nov 2021 12(c))",
  "Two-tailed regions and actual significance level (template ht-binomial-test)",
  "Checking an observed value against the region instead of using a p-value"
 ],
 "working": {
  "what_examiners_expect": [
   "State the distribution under H₀: X ~ B(50, 1/6).",
   "Show both boundary probabilities: P(X ≤ 4) = 0.0643 > 0.05 and P(X ≤ 3) = 0.0238 < 0.05.",
   "State the region in terms of X: X ≤ 3 (or X < 4).",
   "'Determine' means values must be shown; a region with no probabilities does not get full marks.",
   "If asked, give the actual significance level as a probability or percentage."
  ],
  "mark_lines": [
   ML("X ~ B(50, 1/6)", "B1", "Distribution under H₀, stated or implied.", 1, "nov2021", "12(c)"),
   ML("Attempt P(X ≤ a) for some a", "M1", "Cumulative probabilities being used.", 1, "nov2021", "12(c)"),
   ML("P(X ≤ 4) = 0.0643 and P(X ≤ 3) = 0.0238", "A1", "Both boundary probabilities must be seen.", 1, "nov2021", "12(c)"),
   ML("Rejection region X ≤ 3", "A1", "Region stated.", 1, "nov2021", "12(c)")
  ],
  "accepted_alternatives": [
   "X < 4 for X ≤ 3.",
   "An upper-tail region following through if H₁ was p > 1/6 in the previous part."
  ],
  "refused": [
   "Only one probability shown (Nov 2021 12(c) note: both must be seen).",
   "Giving a probability as the region (the region is a set of X values).",
   "Choosing the value whose probability is closest to α when it exceeds α."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. X ~ B(30, p). H₀: p = 0.25 is tested against H₁: p ≠ 0.25 at the 5% level. Determine the critical region and the actual significance level of the test.",
  "lines": [
   L("Under H₀, X ~ B(30, 0.25); each tail at most 0.025", "B1", "Two-tailed: α/2 per tail."),
   L("Lower: P(X ≤ 2) = 0.0106 < 0.025, P(X ≤ 3) = 0.0374 > 0.025", "M1 A1", "Both boundary probabilities for the lower tail."),
   L("Upper: P(X ≥ 13) = 1 − P(X ≤ 12) = 0.0216 < 0.025; P(X ≥ 12) = 1 − P(X ≤ 11) = 0.0507 > 0.025", "M1 A1", "Both boundary probabilities for the upper tail."),
   L("Critical region: X ≤ 2 or X ≥ 13", "A1", "Union of the two tails."),
   L("Actual significance level = 0.0106 + 0.0216 = 0.0322 (3.22%)", "B1", "Sum of the two tail probabilities.")
  ],
  "answer": "Critical region X ≤ 2 or X ≥ 13; actual significance level 0.0322 (about 3.2%)."
 },
 "traps": [
  "Using α instead of α/2 in each tail of a two-tailed test.",
  "Off-by-one in the upper tail (1 − P(X ≤ c) instead of 1 − P(X ≤ c − 1)).",
  "Showing only the probability inside the region.",
  "Including the first value whose probability exceeds α.",
  "Giving the actual significance level as α."
 ],
 "reasoning_checks": [
  RC("For the one-tailed test with region X ≤ 3 (X ~ B(30, 0.25)), what is the probability of wrongly rejecting H₀ if H₀ is true?", "P(X ≤ 3) = 0.0374, the actual significance level."),
  RC("Why can the actual significance level not be exactly 5% here?", "X takes whole-number values, so the cumulative probability jumps from 0.0374 (at 3) to 0.0979 (at 4); no region has probability exactly 0.05."),
  RC("The observed value is x = 3 with the one-tailed region X ≤ 3. What is the p-value and is it consistent with the region decision?", "p-value = P(X ≤ 3) = 0.0374 ≤ 0.05: reject H₀, consistent with x = 3 lying in the region.")
 ]
})

# ---------------------------------------------------------------- T-data-diagrams
ITEMS.append({
 "id": "T-data-diagrams", "name": "Reading statistical diagrams",
 "premises": [
  P("A box plot shows minimum, Q1, median, Q3 and maximum (outliers often plotted separately).", "definition"),
  P("In a histogram, area represents frequency (see R-histogram).", "definition"),
  P("A cumulative frequency graph plots, at each upper class boundary, the number of values up to that boundary; the median is read at n/2 and quartiles at n/4 and 3n/4.", "definition"),
  P("A scatter diagram plots pairs (x, y) for bivariate data; the pattern shows the relationship (see S-correlation).", "definition"),
  P("A comparison of two distributions needs a measure of location and a measure of spread, interpreted in context.", "convention"),
  P("When groups have different sizes, compare proportions, not numbers, unless the question is about numbers (e.g. demand).", "convention")
 ],
 "concrete_case": "Commute times (minutes). Town A: min 5, Q1 15, median 22, Q3 30, max 55. Town B: min 8, Q1 20, median 26, Q3 29, max 40. Location: B's median is 4 minutes higher, so B's commuters typically take longer. Spread: A's IQR is 15, B's is 9, so A's times are more variable. A's maximum 55 lies above A's upper fence 30 + 1.5 × 15 = 52.5, so it is an outlier. Every statement names the measure, compares both towns and says what it means for commuters.",
 "derivation": [
  "Read values carefully: find the scale on each axis first (e.g. radar diagrams with different scales, P1 June 2018 13).",
  "Box plot reading: median line, box ends Q1 and Q3, whiskers to extremes. IQR = box length.",
  "Histogram reading: frequency = k × area (never height alone when widths differ).",
  "Cumulative frequency reading: go across from n/2 (median), n/4, 3n/4 and down to the value axis; the number above a value = n − cumulative frequency at that value.",
  "Scatter reading: describe the direction (positive/negative), strength, any point that breaks the pattern, any sub-groups; identify points from their properties (e.g. the largest LA is the right-most point when x is population) (P1 Nov 2021 11(d)).",
  "Comparison: one location statement plus one spread statement, each with numbers and context; with different-sized groups use proportions."
 ],
 "statement": "To read a diagram: read the scale, extract the relevant values, then compare location and spread (or describe the pattern) in context, using proportions when group sizes differ.",
 "beyond_as": [
  "⚠ Values read from a diagram are approximate; mark schemes give tolerance ranges (e.g. 75 000 to 95 000 in June 2018 13(ii)).",
  "⚠ Interpolation in grouped data assumes values are spread evenly within classes."
 ],
 "history": "William Playfair invented the bar chart and line graph (1786) and the pie chart (1801); John Tukey introduced the box plot (1977).",
 "uses": [
  "Reading and comparing from LDS tables and charts (templates lds-table-claims, lds-age-cohort-projection)",
  "Frequencies from histograms (template histogram)",
  "Scatter diagrams: describe, identify and label points (template scatter-correlation)",
  "Plotting transformed data and drawing a line of best fit (template log-linearise-model)"
 ],
 "working": {
  "what_examiners_expect": [
   "Give values within the reading tolerance; show where they come from if it helps.",
   "Compare proportions when sizes differ: 'a larger proportion of Liverpool's population is aged 18–29 than Rutland's'.",
   "Make a comparison, not two separate descriptions.",
   "When asked for 'one word' or to 'circle/label', do exactly that, with no wrong extras.",
   "Plot points accurately (within half a small square) and draw a ruled line of best fit."
  ],
  "mark_lines": [
   ML("About 90 000 aged 45–59 in Liverpool", "B1", "Value within 75 000 to 95 000 read from the radar diagram.", 1, "jun2018", "13(ii)"),
   ML("'Liverpool has a larger proportion of 18–29s than Rutland'", "E1", "A valid comparison of proportions; comparing numbers is refused.", 1, "jun2018", "13(iii)"),
   ML("Advantage: proportions/profiles can be compared; disadvantage: actual numbers cannot easily be compared", "E1 E1", "One mark each for advantage and disadvantage of different scales.", 1, "jun2018", "13(i)"),
   ML("Three high-population, low-bus-use points ringed", "B1", "At least the three main exceptions with no wrong extras.", 1, "specimen", "11(a)"),
   ML("Right-most point labelled Medway", "B1", "Largest LA has the largest x-value.", 1, "nov2021", "11(d)"),
   ML("Points plotted within 0.1; reasonable line of best fit", "B1 B1ft", "Accurate plotting, then a line within the windows.", 1, "jun2022", "6(b)(ii)"),
   ML("'Fig. 1 positive, Fig. 2 negative'", "B1", "Both one-word descriptions.", 1, "jun2023", "12(a)"),
   ML("'Greenwich has a higher proportion aged 30–44 than Bexley'", "B1", "A comparative difference in proportion.", 1, "jun2026", "12(a)(ii)")
  ],
  "accepted_alternatives": [
   "A range answer for a read value if within tolerance (June 2018 13(ii)).",
   "'Number' instead of 'proportion' where the scheme allows it (June 2018 13(iv)), but proportion is safer.",
   "Plots implied by a correct line (June 2022 6(b)(ii))."
  ],
  "refused": [
   "Comparing numbers rather than proportions (June 2018 13(iii), June 2026 12(a)).",
   "Just 'different' with no direction (June 2026 12(a)(ii)).",
   "Vague 'easier to see results' (June 2018 13(i)).",
   "Including the right-most point among university LAs (Nov 2021 11(c)(i))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. Box plots summarise commute times (minutes) in two towns. Town A: 5, 15, 22, 30, 55 (min, Q1, median, Q3, max). Town B: 8, 20, 26, 29, 40. (a) Compare the commute times in the two towns. (b) Using the 1.5 × IQR rule, determine whether either town has an outlying maximum.",
  "lines": [
   L("Medians 22 (A) and 26 (B): commuters in B typically take about 4 minutes longer", "B1", "Location compared, with numbers and context."),
   L("IQRs 30 − 15 = 15 (A) and 29 − 20 = 9 (B): times in A are more variable", "B1", "Spread compared, with numbers and context."),
   L("A: upper fence 30 + 1.5 × 15 = 52.5; 55 > 52.5, so 55 is an outlier", "B1", "Fence written and compared."),
   L("B: upper fence 29 + 1.5 × 9 = 42.5; 40 < 42.5, so not an outlier", "B1", "Check both towns.")
  ],
  "answer": "B's commutes are typically longer (median 26 vs 22) but less variable (IQR 9 vs 15); A's maximum of 55 minutes is an outlier, B's maximum of 40 is not."
 },
 "traps": [
  "Describing each diagram separately instead of comparing.",
  "Using the range (affected by outliers) as the only spread measure when IQR is available.",
  "Ignoring different scales on two diagrams.",
  "Numbers instead of proportions for different-sized populations.",
  "Reading histogram heights as frequencies."
 ],
 "reasoning_checks": [
  RC("Two radar diagrams of age profile use different scales. What can you compare fairly, and what not?", "You can compare the shapes (proportions in each age group); you cannot compare actual numbers or total population sizes by eye."),
  RC("A box plot has median much closer to Q1 than Q3 and a long upper whisker. Describe the skew and say which is larger, mean or median, typically.", "Positive skew; the long upper tail usually pulls the mean above the median."),
  RC("A scatter of 'number of residents aged 18–19 in 2011' against 'number aged 8–9 in 2001' for LAs lies close to y = x except a few points well above the line. What might those LAs be?", "LAs that gained many 18–19-year-olds, e.g. university towns where students arrive.")
 ]
})

# ---------------------------------------------------------------- T-stats-calc
ITEMS.append({
 "id": "T-stats-calc", "name": "Calculating summary statistics",
 "premises": [
  P("Mean x̄ = Σx/n; from a frequency table x̄ = Σfx/Σf; grouped data use class midpoints for x.", "definition"),
  P("sd = √(Σfx²/Σf − x̄²) (divisor Σf), see F-sd.", "established result"),
  P("Median of n ordered raw values: the ((n + 1)/2)th value. For a frequency table of discrete values, find which value contains that position using cumulative frequencies.", "convention"),
  P("For grouped continuous data, the median is estimated at position n/2 by linear interpolation within the class containing it.", "convention"),
  P("Grouped estimates are estimates because the actual values in each class are unknown.", "established result")
 ],
 "concrete_case": "Masses of 50 apples: 100 ≤ m < 120 (6), 120–130 (14), 130–140 (18), 140–160 (12). Midpoints 110, 125, 135, 150. Σfx = 660 + 1750 + 2430 + 1800 = 6640, so mean = 6640/50 = 132.8 g. Σfx² = 6(12100) + 14(15625) + 18(18225) + 12(22500) = 889 400, variance = 889400/50 − 132.8² = 17788 − 17635.84 = 152.16, sd = 12.3 g. Median position 25: cumulative 6, 20, 38, so it lies in 130–140, 5 values into a class of 18: 130 + (5/18) × 10 = 132.8 g.",
 "derivation": [
  "Grouped mean: each class contributes f × (representative value); the midpoint is chosen as the representative because, with values spread evenly, it is their average.",
  "Grouped sd: same idea with Σfx², then the F-sd formula.",
  "Interpolated median: assume the 18 values of the 130–140 class are evenly spaced across its width 10; the 25th value overall is the 5th in this class, so it is 5/18 of the way across.",
  "Discrete frequency table median: with n = 29, the 15th value; read cumulative frequencies until they reach 15.",
  "IQR from raw data: find Q1 and Q3 by position, subtract.",
  "Unknown frequency from a given mean: write Σfx/Σf in terms of the unknown (see R-stats-measures)."
 ],
 "statement": "x̄ = Σfx/Σf; sd = √(Σfx²/Σf − x̄²); grouped data use midpoints and give estimates; the grouped median is found by interpolation at position n/2.",
 "beyond_as": [
  "⚠ Calculator quartiles for raw data may use a different convention from hand methods; small differences are normally accepted.",
  "⚠ Interpolation and midpoints both assume even spread within classes; the estimates can be biased for skewed data."
 ],
 "history": None,
 "uses": [
  "Mean, sd, median, IQR from raw, tabulated or grouped data (template summary-statistics)",
  "Frequencies from a histogram feeding a grouped mean/sd (template histogram)",
  "Mean and sd feeding an outlier check (template outliers-check)"
 ],
 "working": {
  "what_examiners_expect": [
   "If the question says 'Find' or 'Calculate', calculator values to 3 s.f. are enough, but writing Σfx/Σf with numbers earns the method mark if a slip happens.",
   "If it says 'using the formula' or 'Determine', show sums and substitution.",
   "State midpoints used for grouped data.",
   "Give the median as a value of the variable, not a position.",
   "Say 'estimate' for grouped results and be able to explain why."
  ],
  "mark_lines": [
   ML("Σfx/Σf with midpoints = 2.4", "M1 A1", "Grouped mean with the correct divisor.", 1, "jun2019", "9(a)"),
   ML("Median = 1", "B1", "Median of the data (not of the frequencies).", 1, "jun2019", "9(b)"),
   ML("Frequencies of the other classes found; mean 57.7, sd 6.20", "M1 A1 A1", "From the histogram, then calculator from midpoints.", 1, "jun2023", "10(b)(i)"),
   ML("Σfx/545 with midpoints = 62.6", "M1 A1", "Grouped mean using total 545.", 1, "jun2026", "10(b)"),
   ML("Median 26, IQR 13", "B1 B1", "From raw data.", 1, "jun2025", "9(c)"),
   ML("√(Σfx²/Σf − 3.4²) = √1.2 = 1.10", "M1 M1 A1", "Formula route when required.", 1, "jun2024", "11(a)(ii)")
  ],
  "accepted_alternatives": [
   "Mean 28.8 in June 2022 8(b) (scheme allowed).",
   "sd 6.2 (June 2023 10(b)(i)).",
   "End points or wrong midpoints still earn the M1 for a grouped mean (June 2019 9(a))."
  ],
  "refused": [
   "Dividing by the number of classes.",
   "Averaging midpoints without frequencies (June 2023 examiners' report).",
   "Sample sd (n − 1).",
   "Median of the frequencies (June 2019 9(b))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The masses of 50 apples are grouped: 100–120 g (6), 120–130 g (14), 130–140 g (18), 140–160 g (12). (a) Estimate the mean and standard deviation. (b) Estimate the median. (c) Explain why your answers are estimates.",
  "lines": [
   L("Midpoints 110, 125, 135, 150", "—", "Representative value of each class."),
   L("Σfx = 6640, Σf = 50, mean = 6640/50 = 132.8 g", "M1 A1", "Grouped mean."),
   L("Σfx² = 889 400; variance = 889400/50 − 132.8² = 152.16", "M1", "Formula with sums (or calculator 1-Var with frequency)."),
   L("sd = √152.16 = 12.3 g (3 s.f.)", "A1", "Population sd."),
   L("Median at position 25: cumulative 6, 20, 38 → class 130–140; 130 + (25 − 20)/18 × 10 = 132.8 g", "M1 A1", "Interpolation within the median class."),
   L("The actual masses within each class are not known; the calculation assumes they are at the midpoints / evenly spread.", "B1", "The accepted reason.")
  ],
  "answer": "Mean ≈ 132.8 g, sd ≈ 12.3 g, median ≈ 132.8 g; estimates because individual masses within classes are unknown."
 },
 "traps": [
  "Using class widths or end points instead of midpoints.",
  "Mixing conventions: (n + 1)/2 is the position for ordered raw data; for grouped continuous data the standard convention is position n/2 with interpolation.",
  "Rounding the mean before squaring it.",
  "Copying sx from the calculator."
 ],
 "reasoning_checks": [
  RC("If all apples in the 140–160 class actually weighed 141 g, would the true mean be higher or lower than the estimate 132.8 g? By how much?", "Lower: those 12 apples are 9 g below the midpoint 150, reducing Σfx by 108 and the mean by 108/50 = 2.16 g."),
  RC("Why does the interpolated median here (132.8 g) happen to equal the mean? Is that a coincidence?", "A coincidence of these numbers; in general they differ. Equal mean and median are consistent with roughly symmetric data but do not prove it."),
  RC("A frequency table has values 0–5 with Σf = 29. Which position is the median, and how do you find it from the table?", "The 15th value; add frequencies from the smallest value until the running total first reaches 15; that value is the median.")
 ]
})

# ---------------------------------------------------------------- T-sampling-select
ITEMS.append({
 "id": "T-sampling-select", "name": "Selecting samples",
 "premises": [
  P("A sampling frame is a list of every member of the population, each with an identifying number (see S-sampling-terms).", "definition"),
  P("A simple random sample of size n is chosen so that every possible group of n members is equally likely to be chosen.", "definition"),
  P("Random digits: each digit 0–9 equally likely and independent of the others; reading them in fixed-size blocks gives random numbers of that length.", "established result"),
  P("Numbers outside the range of the frame, and repeats (for sampling without replacement), are skipped; selection continues with the next block.", "convention"),
  P("AS requires carrying out simple random (and opportunity) sampling and describing/critiquing systematic, stratified, cluster and quota sampling.", "convention")
 ],
 "concrete_case": "A population of 350 people is numbered 001 to 350. Random digits read in threes: 812 047 350 047 000 291 563 118. Take 812? No, > 350: skip. 047: yes. 350: yes. 047: repeat, skip. 000: not a label, skip. 291: yes. 563: > 350, skip. 118: yes. First four selected: 047, 350, 291, 118.",
 "derivation": [
  "Why three digits: labels go up to 350 (three digits), so each block must be able to represent every label.",
  "Why skip numbers above 350 rather than, say, subtracting 350: skipping keeps every label equally likely. Subtracting would make labels 1–299 more likely (they could come from three different blocks, the rest from only two) and is not how the scheme expects you to proceed.",
  "Why skip repeats: in sampling without replacement a person cannot be in the sample twice.",
  "Overlapping blocks (e.g. reading digits 1–3, then 2–4) are not independent: consecutive numbers share digits, so the selection is not random (P1 Nov 2021 10(c)(i)).",
  "Systematic sampling: choose a random start in the first k, then every kth member (k = N/n). Stratified: split into groups (strata) and sample each in proportion to its size. These are described, not carried out, at AS."
 ],
 "statement": "To select a simple random sample: number the frame, read random digits in blocks of the label length, skip numbers out of range and repeats, continue until n members are chosen.",
 "beyond_as": [
  "⚠ Calculator or computer 'random' numbers are pseudo-random (generated by a formula), but adequate for sampling.",
  "⚠ A simple random sample can still be unrepresentative by chance; random selection removes selection bias, not sampling variation."
 ],
 "history": None,
 "uses": [
  "Selecting members with given random numbers (template sampling-methods, P1 specimen 8(b))",
  "Judging whether a selection method is random (template sampling-methods, P1 Nov 2021 10(c))"
 ],
 "working": {
  "what_examiners_expect": [
   "Write the selected labels in order, skipping invalid ones, and (if asked) say which were skipped and why.",
   "Keep leading zeros or not, consistently (073 or 73 both accepted).",
   "Explain an omission specifically: '859 is greater than 820, so there is no student with that number'.",
   "To judge randomness, give the reason (e.g. overlapping digits make numbers dependent)."
  ],
  "mark_lines": [
   ML("156 and 248", "B1", "First two valid numbers.", 1, "specimen", "8(b)"),
   ML("73 and 181 (965 discarded, repeat of 156 discarded)", "B1", "Out-of-range and repeat skipped.", 1, "specimen", "8(b)"),
   ML("'Kareem's: consecutive numbers share digits, so they are not independent'", "B1", "Identifies the non-random method with reason.", 1, "nov2021", "10(c)(i)"),
   ML("'859 > 820, so there is no such student'", "B1", "Out-of-range explanation.", 1, "nov2021", "10(c)(ii)")
  ],
  "accepted_alternatives": ["073 for 73 (specimen 8(b))."],
  "refused": ["Including 965 (out of range) or the repeat 156 (specimen 8(b))."],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The 350 members of a club are numbered 001 to 350. Use the random digits 812 047 350 047 000 291 563 118 to select a sample of four members, explaining any numbers you do not use.",
  "lines": [
   L("812: not used (greater than 350)", "—", "No member has this number."),
   L("047: selected; 350: selected", "B1", "First two valid labels."),
   L("047: not used (already chosen); 000: not used (no member 000)", "—", "Repeat and invalid label skipped."),
   L("291: selected; 563: not used (> 350); 118: selected", "B1", "Remaining two valid labels."),
   L("Sample: members 047, 350, 291, 118", "—", "State the sample clearly.")
  ],
  "answer": "Members 047, 350, 291 and 118 (812 and 563 too large, 047 repeated, 000 not a label)."
 },
 "traps": [
  "Keeping a number greater than the population size.",
  "Keeping a repeat.",
  "Reading blocks of the wrong length (two digits for a population of 350).",
  "Treating 000 as a valid label."
 ],
 "reasoning_checks": [
  RC("A population has 820 students. Why is it wrong to replace an out-of-range number like 859 by 859 − 820 = 39?", "Then label 39 could be produced by both 039 and 859, making it twice as likely as labels above 179 (which can arise only once), so the sample would not be simple random."),
  RC("Is choosing every 10th name on an alphabetical list a simple random sample? Explain.", "No. It is systematic: once the start is fixed, many groups (e.g. two adjacent names) can never be chosen, so not every group of n is equally likely."),
  RC("Why must random digits be read in non-overlapping blocks?", "Overlapping blocks share digits, so consecutive numbers are linked (dependent); the numbers are no longer independent random values.")
 ]
})
