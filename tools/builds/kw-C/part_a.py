from common import E, ML, P, L, RC

ITEMS = []

# ---------------------------------------------------------------- F-sd
ITEMS.append({
 "id": "F-sd", "name": "Standard deviation formulae",
 "premises": [
  P("The mean of n data values x₁, …, xₙ is x̄ = Σx/n (the total shared equally). For a frequency table it is x̄ = Σfx/Σf, because the value x occurs f times.", "definition"),
  P("A deviation is x − x̄: how far one value sits from the mean (negative if below). The deviations always add to 0, because Σ(x − x̄) = Σx − n·x̄ = Σx − Σx = 0. So the plain average deviation is useless as a measure of spread.", "established result"),
  P("Variance = the mean of the squared deviations: Σ(x − x̄)²/n. Squaring makes every deviation count positively and weights big deviations more. Standard deviation (sd) = √variance, which puts the spread back into the units of the data.", "definition"),
  P("OCR AS uses divisor n (the 'population' form, σ on the calculator, shown as σx). The formula booklet gives sd = √(Σ(x − x̄)²/n) = √(Σx²/n − x̄²) and the frequency versions √(Σf(x − x̄)²/Σf) = √(Σfx²/Σf − x̄²).", "convention"),
  P("For grouped data the true values inside each class are unknown, so each class is represented by its midpoint; the mean and sd are then estimates.", "convention"),
  P("Algebra of sums: Σ(a + b) = Σa + Σb, and a constant c comes out of a sum: Σcx = cΣx; Σc (n terms) = nc.", "established result")
 ],
 "concrete_case": "Data: 4, 7, 7, 9, 13 (n = 5). Mean x̄ = 40/5 = 8. Deviations: −4, −1, −1, 1, 5 (they add to 0). Squared deviations: 16, 1, 1, 1, 25, total 44. Variance = 44/5 = 8.8, sd = √8.8 = 2.97 (3 s.f.). Second route: Σx² = 16 + 49 + 49 + 81 + 169 = 364, so Σx²/n − x̄² = 72.8 − 64 = 8.8, the same variance. Both routes must agree, and the derivation below shows why they always do.",
 "derivation": [
  "Start from the definition: n × variance = Σ(x − x̄)². Expand each bracket: (x − x̄)² = x² − 2x̄x + x̄².",
  "Sum term by term (premise: sums split): Σ(x − x̄)² = Σx² − 2x̄Σx + Σx̄². x̄ is a constant, so it comes out of the sum, and Σx̄² over n terms is n·x̄².",
  "Replace Σx by n·x̄ (definition of the mean): Σ(x − x̄)² = Σx² − 2x̄(n x̄) + n x̄² = Σx² − n x̄².",
  "Divide by n: variance = Σx²/n − x̄². In words: variance = (mean of the squares) − (square of the mean). Take the square root for the sd.",
  "Frequency version: a value x that occurs f times contributes f·x to Σx and f·x² to Σx². So replace Σx by Σfx, Σx² by Σfx² and n by Σf: variance = Σfx²/Σf − x̄². This is the same formula written for a table, not a new fact.",
  "Consequence (P1 June 2023 Q7): variance is a mean of squares, so it can never be negative. Therefore Σx²/n ≥ x̄² always: the mean of the squares is at least the square of the mean, with equality only when every value equals the mean (zero spread).",
  "Why the second form is useful: you need only two running totals (Σx and Σx², or Σfx and Σfx²), not every deviation. That is what the calculator stores, and what a question that says 'use the formula' expects you to show."
 ],
 "statement": "sd = √(Σ(x − x̄)²/n) = √(Σx²/n − x̄²); for a frequency table sd = √(Σfx²/Σf − x̄²) with x̄ = Σfx/Σf. Variance = sd² ≥ 0.",
 "beyond_as": [
  "⚠ When a sample is used to estimate the spread of a larger population, statisticians usually divide by n − 1 (the calculator's sx) because dividing by n slightly underestimates the population variance on average (Bessel's correction). OCR AS uses divisor n: in P1 June 2022 8(b) only 7.93 (σx) scored; the n − 1 value is treated as an error.",
  "⚠ A grouped-data sd is only an estimate: it assumes every value sits at its class midpoint, which ignores the spread inside each class.",
  "⚠ sd is affected by outliers (squares magnify large deviations); the IQR is a more resistant measure of spread."
 ],
 "history": "Squared-error measures go back to Gauss and Legendre's least squares (1805–1809). The name 'standard deviation' was introduced by Karl Pearson in 1893–94; before that people spoke of the 'mean error' or 'probable error'.",
 "uses": [
  "Mean and sd from raw data or a frequency table, usually by calculator (template summary-statistics)",
  "sd by the given formula when the question says 'use the formula' or 'Determine' (template summary-statistics, P1 June 2024 11(a)(ii))",
  "Estimating the grouped-data mean and sd from a histogram, then using mean ± 2sd for outliers (templates histogram, outliers-check)",
  "Interpreting what Σx²/n − x̄² ≥ 0 means about variance (template proof-deduction-algebraic)"
 ],
 "working": {
  "what_examiners_expect": [
   "If the question just says 'Find' (no 'use the formula', no DR), a correct calculator value scores full marks: write mean = …, sd = … to 3 s.f.",
   "Use σx (divisor n), not sx. Check which number you copied.",
   "If told to use a formula or the command word is 'Determine', write the formula with your sums substituted: √(Σfx²/Σf − x̄²) = √(…/… − …²) = √… = … . Answer only scores at most a special-case mark.",
   "For grouped data, write the midpoints you used; state the estimate to 3 s.f.",
   "Explaining a result: 'variance (= mean of squares − square of mean) is never negative' is what earns the mark, not a restatement of the inequality."
  ],
  "mark_lines": [
   ML("Σfx²/Σf − x̄² with the frequencies included (e.g. Σx²f/Σf − 3.4²)", "M1", "First method mark is for the correct structure of the variance formula with Σfx² (not Σx²) over Σf.", 1, "jun2024", "11(a)(ii)"),
   ML("sd = √(their variance), e.g. √1.2", "M1", "Dependent method mark for square-rooting the variance found by the formula.", 1, "jun2024", "11(a)(ii)"),
   ML("sd = 1.10", "A1", "Correct value (1.1 or 1.095 allowed). Answer only scores SC B1 because the question demanded the formula.", 1, "jun2024", "11(a)(ii)"),
   ML("mean = 28.9, sd = 7.93", "B1", "Each value a B1 by calculator; sd cao as the divisor-n value.", 1, "jun2022", "8(b)"),
   ML("grouped estimate: mean = 57.7, sd = 6.20 (by calculator from midpoints)", "A1", "After the M1 for finding the class frequencies from the histogram, each of mean and sd earns an A1; 6.2 allowed.", 1, "jun2023", "10(b)(i)"),
   ML("'Σx²/n − x̄² is the variance, so it is never negative'", "B1", "Linking the expression to the variance and stating variance ≥ 0 is the mark.", 1, "jun2023", "7(b)")
  ],
  "accepted_alternatives": [
   "√(Σf(x − x̄)²/Σf) instead of the Σfx² form, if fully shown.",
   "2 s.f. values where the scheme lists them (1.1 in June 2024 11(a)(ii); 6.2 in June 2023 10(b)(i)).",
   "'never negative' or 'positive' for variance ≥ 0 (June 2023 7(b))."
  ],
  "refused": [
   "Sample sd (divisor n − 1, e.g. sx) where the population sd is required (June 2022 8(b)).",
   "Σx²/Σf − x̄² with the f missing from the numerator, or assuming Σf = number of rows (June 2024 11(a)(ii) examiners' report).",
   "A calculator-only value where the question says to use the formula: SC B1 at most."
  ],
  "dr": "Not usually DR, but 'use the formula' / 'Determine' removes 'answer implies method': every sum must be visible."
 },
 "worked_example": {
  "question": "ORIGINAL. A spinner is spun 20 times. The scores x and frequencies f are: x = 1, 2, 3, 4, 5 with f = 1, 4, 8, 5, 2. Using the formula sd = √(Σfx²/Σf − x̄²), determine the mean and the standard deviation of the scores.",
  "lines": [
   L("Σf = 1 + 4 + 8 + 5 + 2 = 20", "—", "Total frequency first: the divisor is Σf, not the number of rows (5)."),
   L("Σfx = 1 + 8 + 24 + 20 + 10 = 63, so x̄ = 63/20 = 3.15", "B1", "Mean from Σfx/Σf (a mark of this kind is given when a mean is required)."),
   L("Σfx² = 1(1) + 4(4) + 8(9) + 5(16) + 2(25) = 1 + 16 + 72 + 80 + 50 = 219", "—", "Each square is multiplied by its frequency: f·x², not (fx)²."),
   L("variance = 219/20 − 3.15² = 10.95 − 9.9225 = 1.0275", "M1", "The formula with your sums substituted: this is the method mark (as in June 2024 11(a)(ii))."),
   L("sd = √1.0275 = 1.01 (3 s.f.)", "M1 A1", "Square root (dependent M1) and the correct value (A1)."),
   L("Check: calculator 1-Var stats with the frequency column gives x̄ = 3.15, σx = 1.0137 ✓", "—", "A check only: the calculator is not the method here.")
  ],
  "answer": "Mean 3.15, standard deviation 1.01 (3 s.f.)."
 },
 "traps": [
  "Using sx (n − 1) instead of σx: OCR wants σx. Know which line of the calculator display you are copying.",
  "Writing Σx²/Σf instead of Σfx²/Σf, or squaring Σfx.",
  "Dividing by the number of classes instead of Σf.",
  "Rounding x̄ before squaring it: 3.2² = 10.24 would make the variance 0.71, a large error. Keep full values.",
  "Using class end points instead of midpoints for grouped data.",
  "Giving only the calculator answer when the question says 'use the formula' or 'Determine'."
 ],
 "reasoning_checks": [
  RC("Every value in a data set is increased by 10. Using the definition Σ(x − x̄)²/n, explain what happens to the sd.", "The mean also increases by 10, so every deviation x − x̄ is unchanged. The squared deviations, their mean and therefore the sd are unchanged."),
  RC("A student gets a variance of −2.3 from Σx²/n − x̄². What must have gone wrong, and why can you be sure?", "Variance is the mean of squared deviations, so it is ≥ 0. A negative result means an arithmetic or copying error (e.g. rounded x̄, Σx² wrong, f missing)."),
  RC("Two data sets have the same mean 5. Set A: 5, 5, 5, 5. Set B: 2, 8, 2, 8. Without a calculator, find both sds and say which formula form you used.", "A: every deviation is 0 so sd = 0. B: every deviation is ±3, squared 9, mean 9, sd = 3. (Check with Σx²/n − x̄²: (4 + 64 + 4 + 64)/4 − 25 = 34 − 25 = 9.)")
 ]
})

# ---------------------------------------------------------------- F-binomial-dist
ITEMS.append({
 "id": "F-binomial-dist", "name": "Binomial distribution",
 "premises": [
  P("A trial is one repetition of an experiment with exactly two outcomes, called success (probability p) and failure (probability 1 − p).", "definition"),
  P("Events are independent if the probability that both happen is the product of their probabilities. For independent trials, the probability of a particular sequence (e.g. S F S) is the product p(1 − p)p.", "definition"),
  P("Mutually exclusive outcomes: if two sequences cannot both happen, the probability that one or the other happens is the sum of their probabilities.", "established result"),
  P("ⁿCₓ = n!/(x!(n − x)!) counts the ways to choose which x of n positions hold the successes.", "established result"),
  P("X ~ B(n, p) means X is the number of successes in n independent trials, each with success probability p. n and p are the parameters.", "definition"),
  P("The formula booklet gives P(X = x) = ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ, mean np and variance np(1 − p).", "convention")
 ],
 "concrete_case": "Four independent free throws, each scored with probability 0.3. Let X = number scored. P(exactly 2): one way is S S F F with probability 0.3 × 0.3 × 0.7 × 0.7 = 0.0441. But the two successes could be in any 2 of the 4 positions: SSFF, SFSF, SFFS, FSSF, FSFS, FFSS, which is ⁴C₂ = 6 sequences, each with the same probability 0.0441, and they are mutually exclusive. So P(X = 2) = 6 × 0.0441 = 0.2646. The full table: P(X = 0, 1, 2, 3, 4) = 0.2401, 0.4116, 0.2646, 0.0756, 0.0081, which add to 1.",
 "derivation": [
  "Fix x successes in n trials. Any one particular sequence has x factors p and n − x factors (1 − p), so (by independence) its probability is pˣ(1 − p)ⁿ⁻ˣ, whatever the order.",
  "The number of different sequences is the number of ways to choose the x positions of the successes: ⁿCₓ.",
  "Different sequences are mutually exclusive, so add: P(X = x) = ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ.",
  "Link to the binomial expansion: (q + p)ⁿ with q = 1 − p expands to Σ ⁿCₓ pˣ qⁿ⁻ˣ, so the probabilities are exactly the terms of (q + p)ⁿ. Since q + p = 1, they sum to 1ⁿ = 1. This is why a term aˣbʸ ⁿCₓ is a binomial probability only if a + b = 1 (P1 June 2024 4(b)(i)).",
  "Mean: one trial contributes 1 success with probability p and 0 otherwise, so its average is p. n trials contribute np on average. (Check with the table above: 0(0.2401) + 1(0.4116) + 2(0.2646) + 3(0.0756) + 4(0.0081) = 1.2 = 4 × 0.3.)",
  "Variance: one trial has values 0 and 1, mean p, mean of squares p, so variance p − p² = p(1 − p). For independent trials variances add, giving np(1 − p). (Check: Σx²P − 1.2² = 2.28 − 1.44 = 0.84 = 4 × 0.3 × 0.7.)",
  "When P(X = r) = P(X = r + 1): divide successive terms, P(r + 1)/P(r) = [(n − r)/(r + 1)] × p/(1 − p). Equal neighbours mean this ratio is 1."
 ],
 "statement": "If X ~ B(n, p) then P(X = x) = ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ for x = 0, 1, …, n; E(X) = np; Var(X) = np(1 − p). The probabilities are the terms of ((1 − p) + p)ⁿ.",
 "beyond_as": [
  "⚠ The proofs of E(X) = np and Var(X) = np(1 − p) use expectation algebra (sums of independent random variables), which is full A level/further study; at AS you use the booklet results.",
  "⚠ Real situations are rarely exactly binomial: independence and constant p are modelling assumptions (see S-binomial-conditions).",
  "⚠ For large n the binomial is approximated by the normal distribution (A level Year 2); at AS you always use exact binomial values from the calculator."
 ],
 "history": "Counting with ⁿCₓ was developed in the Pascal–Fermat letters of 1654. Jacob Bernoulli analysed repeated independent trials in Ars Conjectandi (published 1713, after his death), which is why such trials are called Bernoulli trials; he also proved the first law of large numbers for them.",
 "uses": [
  "Single binomial probabilities P(X = x) and cumulative P(X ≤ x) (template binomial-probability)",
  "Binomial of a binomial: the answer to one binomial question becomes p for another (template binomial-probability, P1 June 2018 11(iii))",
  "Identifying the distribution and its parameters, including from (a + b)ⁿ (templates binomial-expansion-distribution-link, binomial-model-validity)",
  "The model under H₀ in every hypothesis test (template ht-binomial-test)",
  "Show-that questions about binomial terms (P1 specimen 10(c))"
 ],
 "working": {
  "what_examiners_expect": [
   "State the distribution in full with both parameters: X ~ B(150, 0.08). 'Binomial' alone, or the mean, does not score.",
   "For a numerical probability, write the event and the value: P(X = 2) = 0.318. 'BC' (by calculator) values are accepted without working.",
   "Round correctly to 3 s.f.; do not truncate (0.3176… is 0.318, not 0.317, though 0.317 was allowed in June 2018 11(ii)).",
   "In a show-that, write the formula with numbers for each probability and an explicit concluding statement.",
   "From (a + b)ⁿ: n is the power, p is the term whose power counts the successes; a + b = 1 is the condition."
  ],
  "mark_lines": [
   ML("P(L = k) = ⁷Cₖ(3/8)ᵏ(5/8)⁷⁻ᵏ used for k = 2 and k = 3", "M1", "The binomial formula with the right parameters is the first method mark in a show-that.", 1, "specimen", "10(c)"),
   ML("Both probabilities equal 21 × 3² × 5⁵/8⁷, 'so P(L = 2) = P(L = 3)'", "E1", "Both values shown and an explicit conclusion are needed for the E mark.", 1, "specimen", "10(c)"),
   ML("P(X = 2) = 0.318", "B1", "By calculator; 0.32 or 0.317 also allowed.", 1, "jun2018", "11(ii)"),
   ML("Y ~ B(6, 0.318)", "M1", "Using the earlier answer as the new success probability.", 1, "jun2018", "11(iii)"),
   ML("P(Y ≥ 4) = 1 − P(Y ≤ 3)", "M1", "Correct tail for 'at least 4'.", 1, "jun2018", "11(iii)"),
   ML("= 0.0854", "A1", "Value in range 0.0845 to 0.0875.", 1, "jun2018", "11(iii)"),
   ML("X ~ B(150, 0.08)", "B1", "Distribution with both parameters.", 1, "jun2022", "9(a)(i)"),
   ML("X ~ B(12, b)", "B2", "Read n and p from the expansion; B(12, a) scores B1 only.", 1, "jun2024", "4(b)(ii)")
  ],
  "accepted_alternatives": [
   "'n = 150, p = 0.08' instead of B(150, 0.08) (June 2022 9(a)(i)).",
   "(0.08 + 0.92)¹⁵⁰ in either order (June 2022 9(a)(ii)).",
   "2 s.f. or a stated range where the scheme allows (June 2018 11(iii): 0.0845 to 0.0875)."
  ],
  "refused": [
   "Muddled notation such as B ~ X(150, 0.08), or giving the mean 12 instead of the distribution (June 2022 examiners' report).",
   "'Binomial theorem' or no parameters for 'state the model' (June 2023 11(c)(i)).",
   "Writing the general-term formula when (a + b)ⁿ is asked for (June 2022 9(a)(ii)).",
   "Independence-type conditions when the question asks for the condition on a and b (June 2024 4(b)(i) wants a + b = 1)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. L ~ B(9, 0.4). (a) Show that P(L = 3) = P(L = 4). (b) Find P(L ≤ 4).",
  "lines": [
   L("P(L = 3) = ⁹C₃ (0.4)³(0.6)⁶ = 84 × 0.064 × 0.046656", "M1", "Formula with n = 9, p = 0.4, x = 3 written out."),
   L("P(L = 4) = ⁹C₄ (0.4)⁴(0.6)⁵ = 126 × 0.0256 × 0.07776", "M1", "Second probability attempted the same way."),
   L("Both equal 0.250822656 (exactly 489888/1953125)", "—", "Showing full values, not 3 s.f., makes the equality convincing."),
   L("So P(L = 3) = P(L = 4).", "E1", "An explicit conclusion is required for the final mark."),
   L("(Reason: ratio P(4)/P(3) = (6/4) × (0.4/0.6) = 1.)", "—", "Optional insight; it explains why the two are equal."),
   L("(b) P(L ≤ 4) = 0.733 (Binomial CD, x = 4, N = 9, p = 0.4)", "B1", "By calculator; write the event, not keystrokes.")
  ],
  "answer": "(a) Both probabilities are 0.2508…, so they are equal. (b) P(L ≤ 4) = 0.733 (3 s.f.)."
 },
 "traps": [
  "Forgetting ⁿCₓ and giving the probability of one sequence only (June 2018 examiners' report).",
  "Using P(X = x) when the question says 'at least' or 'at most'.",
  "In a 'binomial of a binomial', using the original p or n instead of the new ones.",
  "Truncating instead of rounding.",
  "Swapping p and 1 − p: p is the probability of the thing X counts."
 ],
 "reasoning_checks": [
  RC("For X ~ B(9, 0.4), without computing all values, use the ratio P(r + 1)/P(r) to decide which value of X is most likely.", "Ratio = (9 − r)/(r + 1) × 2/3. It is > 1 while (9 − r)·2 > 3(r + 1), i.e. r < 3, equal to 1 at r = 3, and < 1 after. So P rises to r = 3, P(3) = P(4), then falls: 3 and 4 are joint modes."),
  RC("The terms of (a + b)¹² are binomial probabilities for B(12, p) where X counts the outcome with probability b. What are a, b and the condition they satisfy, and which term is P(X = 5)?", "a = 1 − p, b = p, so a + b = 1. P(X = 5) = ¹²C₅ b⁵a⁷."),
  RC("A student says B(4, 0.3) has mean 1.2 so P(X = 1.2) is the largest probability. What is wrong?", "X only takes whole numbers; the mean is an average over many repetitions, not a possible value. The largest probability is P(X = 1) = 0.4116.")
 ]
})

# ---------------------------------------------------------------- R-prob-rules
ITEMS.append({
 "id": "R-prob-rules", "name": "Probability rules",
 "premises": [
  P("A sample space is the set of all possible outcomes. An event is a set of outcomes. For equally likely outcomes, P(A) = (number of outcomes in A)/(total number of outcomes).", "definition"),
  P("Probabilities of all the separate outcomes of an experiment add to 1, and 0 ≤ P(A) ≤ 1.", "established result"),
  P("A′ (not A) is everything outside A, so P(A′) = 1 − P(A).", "established result"),
  P("A ∪ B ('A or B or both') and A ∩ B ('A and B').", "definition"),
  P("A and B are mutually exclusive if they cannot both happen: P(A ∩ B) = 0.", "definition"),
  P("A and B are independent if P(A ∩ B) = P(A) × P(B): knowing one happened does not change the chance of the other.", "definition"),
  P("For a discrete random variable, the table of values and probabilities is its probability distribution; the probabilities must add to 1.", "definition")
 ],
 "concrete_case": "Roll a fair dice. A = 'even' = {2, 4, 6}, B = 'more than 3' = {4, 5, 6}. P(A) = 3/6, P(B) = 3/6. A ∩ B = {4, 6}, so P(A ∩ B) = 2/6. A ∪ B = {2, 4, 5, 6}, so P(A ∪ B) = 4/6. Adding P(A) + P(B) = 6/6 counts 4 and 6 twice; subtracting P(A ∩ B) once corrects it: 3/6 + 3/6 − 2/6 = 4/6 ✓. Are A and B independent? P(A)P(B) = 1/4 but P(A ∩ B) = 1/3, so no.",
 "derivation": [
  "Addition rule: the outcomes in A ∪ B are those in A plus those in B, except that outcomes in both are counted twice. Removing one copy: P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
  "If A and B are mutually exclusive, the overlap is empty, so the rule becomes P(A ∪ B) = P(A) + P(B).",
  "Complement: A and A′ are mutually exclusive and together cover everything, so P(A) + P(A′) = 1. 'At least one' is usually quickest as 1 − P(none).",
  "Independence is a definition, tested by checking whether P(A ∩ B) equals P(A)P(B). For physically separate experiments (two spins, two dice) we assume independence, so P(first = a and second = b) = P(a)P(b).",
  "Unknown probability in a table: write 'sum of probabilities = 1' as an equation and solve (e.g. 3/8 + 5/16 + 5p = 1 gives p = 1/16, P1 June 2018 10(i)).",
  "Symmetry trick for two independent copies X₁, X₂ of the same distribution: P(X₁ > X₂) = P(X₂ > X₁), and the three cases >, <, = cover everything, so P(X₁ > X₂) = ½(1 − P(X₁ = X₂)) (P1 Nov 2021 13(b), specimen 9)."
 ],
 "statement": "P(A ∪ B) = P(A) + P(B) − P(A ∩ B); mutually exclusive ⇔ P(A ∩ B) = 0; independent ⇔ P(A ∩ B) = P(A)P(B); P(A′) = 1 − P(A); the probabilities in a distribution sum to 1.",
 "beyond_as": [
  "⚠ Conditional probability P(A | B) = P(A ∩ B)/P(B) and the formal test P(A | B) = P(A) are A level Year 2. At AS you meet 'given that' only as restricting the denominator in a table or Venn diagram (P1 Nov 2021 10(b)(ii)).",
  "⚠ Mutually exclusive and independent are different ideas: two mutually exclusive events with non-zero probabilities can never be independent (P(A ∩ B) = 0 ≠ P(A)P(B)).",
  "⚠ Independence of real repeated events is an assumption, not a fact (e.g. a player's successive shots)."
 ],
 "history": "Kolmogorov (1933) built probability on three axioms: probabilities are non-negative, the whole sample space has probability 1, and probabilities of mutually exclusive events add. The rules here all follow from those axioms.",
 "uses": [
  "Find an unknown in a probability distribution, then probabilities for two or three independent values (template discrete-distribution-combined)",
  "Probabilities from Venn diagrams and two-way tables, including 'given that' (template venn-two-way-conditional)",
  "Condition a + b = 1 for binomial terms (template binomial-expansion-distribution-link)",
  "Deciding whether winning is 'more likely than not' (P1 June 2025 11)"
 ],
 "working": {
  "what_examiners_expect": [
   "Write the equation 'sum of probabilities = 1' when finding an unknown.",
   "List every outcome that satisfies the event (a grid or list), then write the sum of products before the value.",
   "Count orders: (2, 3) and (3, 2) are different outcomes of two spins.",
   "When the command word is 'Determine' or 'Show', the products must be visible; answer only gets at most a special-case mark.",
   "When asked to decide, finish with an unambiguous statement (e.g. 'P(win) = 1/2, so winning is not more likely than not; Zayn is wrong')."
  ],
  "mark_lines": [
   ML("3/8 + 5/16 + 5p = 1 (probabilities sum to 1)", "M1", "Equation from the sum rule.", 1, "jun2018", "10(i)"),
   ML("1 − (5/8)² = 39/64 for P(product 0)", "M1 M1 A1", "Complement route accepted for both method marks; or list the three cases.", 1, "jun2018", "10(ii)"),
   ML("Probabilities sum to 1, giving p = 1/6", "M1 A1", "Method then value.", 1, "nov2021", "13(a)"),
   ML("Pairs (2,3), (3,2), (3,3) identified; products added = 5/12", "M1 M1 A1", "Identify all qualifying pairs, then multiply and add.", 1, "nov2021", "13(a)"),
   ML("½(1 − 0.02) = 0.49", "M1 A1", "Symmetry argument: the equal case removed, the rest split equally.", 1, "nov2021", "13(b)"),
   ML("P(win) = 1/2, so Zayn is incorrect", "A1FT", "A clear conclusion follows the probability.", 1, "jun2025", "11"),
   ML("a + b = 1", "B1", "The probabilities of success and failure in one trial must add to 1.", 1, "jun2024", "4(b)(i)")
  ],
  "accepted_alternatives": [
   "Fractions or decimals (39/64 or 0.609).",
   "Working via the complement (P(lose) with all its terms, June 2025 11).",
   "Listing all cases instead of a structured method (June 2022 11(a)(ii) allowed listing 20 cases)."
  ],
  "refused": [
   "(1/5)³ for 'a total of exactly 1 goal in 3 matches' (June 2022 11(a)(i)): it ignores which match scores and the factor 3.",
   "An ambiguous final statement when a decision is asked for (June 2025 11).",
   "Doubling X-values instead of using the distribution (June 2026 9(c))."
  ],
  "dr": "Some of these questions carry DR (Nov 2020 11): the outcomes and products must be written; a bare answer scores 0."
 },
 "worked_example": {
  "question": "ORIGINAL. A discrete random variable X has P(X = x) = kx for x = 1, 2, 3, 4. (a) Find k. (b) Two independent values X₁ and X₂ are taken. Determine P(X₁ + X₂ = 5) and P(X₁ > X₂).",
  "lines": [
   L("k(1 + 2 + 3 + 4) = 1, so 10k = 1, k = 1/10", "M1 A1", "Sum of probabilities = 1 written as an equation."),
   L("P(X = 1, 2, 3, 4) = 0.1, 0.2, 0.3, 0.4", "—", "Write the table so later work is easy to follow."),
   L("Sum 5 from (1,4), (4,1), (2,3), (3,2)", "B1", "All four ordered outcomes listed."),
   L("P(X₁ + X₂ = 5) = 2(0.1 × 0.4) + 2(0.2 × 0.3) = 0.08 + 0.12 = 0.2", "M1 A1", "Products by independence, added because the outcomes are mutually exclusive."),
   L("P(X₁ = X₂) = 0.1² + 0.2² + 0.3² + 0.4² = 0.30", "M1", "The 'equal' case."),
   L("P(X₁ > X₂) = ½(1 − 0.30) = 0.35", "A1", "By symmetry, 'greater' and 'less' share the rest equally.")
  ],
  "answer": "k = 1/10; P(X₁ + X₂ = 5) = 0.2; P(X₁ > X₂) = 0.35."
 },
 "traps": [
  "Missing the reversed order (3,2) when (2,3) is listed.",
  "Adding probabilities of events that must happen together (they multiply).",
  "Treating mutually exclusive as independent.",
  "Not using P(A′) = 1 − P(A) when 'at least one' would need many cases.",
  "Forgetting to check the found value of k (or a frequency) is valid: probabilities must lie between 0 and 1."
 ],
 "reasoning_checks": [
  RC("P(A) = 0.4, P(B) = 0.5 and P(A ∪ B) = 0.7. Are A and B independent? Are they mutually exclusive?", "P(A ∩ B) = 0.4 + 0.5 − 0.7 = 0.2 = 0.4 × 0.5, so independent. Not mutually exclusive because P(A ∩ B) ≠ 0."),
  RC("Why can two events with P(A) = 0.3 and P(B) = 0.8 never be mutually exclusive?", "If they were, P(A ∪ B) = 1.1 > 1, impossible. So they must overlap by at least 0.1."),
  RC("A fair dice is rolled twice. Using the symmetry argument, find P(first > second) without listing.", "P(equal) = 6/36 = 1/6, so P(first > second) = ½(1 − 1/6) = 5/12.")
 ]
})

# ---------------------------------------------------------------- R-stats-measures
ITEMS.append({
 "id": "R-stats-measures", "name": "Measures of location and spread",
 "premises": [
  P("Measures of location (averages): mean x̄ = Σx/n; median = the middle value when the data are in order; mode = the most common value (or modal class).", "definition"),
  P("Quartiles split ordered data into quarters: Q1 (lower), Q2 = median, Q3 (upper). Interquartile range IQR = Q3 − Q1 (spread of the middle half). Range = max − min.", "definition"),
  P("Variance = Σx²/n − x̄² and sd = √variance (see F-sd).", "definition"),
  P("A measure is resistant if one extreme value hardly changes it. Median and IQR are resistant; mean, sd and range are not.", "established result"),
  P("Coding: if every value is transformed y = ax + b, the mean transforms the same way, while spread (sd, IQR, range) is multiplied by |a| and unaffected by b.", "established result"),
  P("For grouped data the actual values within classes are unknown, so any mean or sd calculated from midpoints is an estimate.", "convention")
 ],
 "concrete_case": "Days absent for 7 pupils: 3, 5, 6, 6, 8, 9, 40. Mean = 77/7 = 11; median = 6 (4th value); mode = 6. The value 40 drags the mean above six of the seven values, while the median stays in the middle. Remove 40: mean becomes 37/6 = 6.17, median becomes 6. One value moved the mean by almost 5 but the median by 0. This is the reason 'use the median because of the extreme value in the 21–30 class' scored in P1 June 2019 9(c).",
 "derivation": [
  "Mean of coded data: if y = ax + b then Σy = aΣx + nb, so ȳ = ax̄ + b (divide by n).",
  "Spread of coded data: y − ȳ = a(x − x̄). Adding b moves every value and the mean equally, so deviations are unchanged; multiplying by a multiplies every deviation by a, so sd multiplies by |a| (variance by a²). Median and quartiles transform like the values themselves, so IQR also multiplies by |a|.",
  "Resistance: the median depends only on the order, not on how far the extreme value is. The mean uses every value's size, so one large value changes it a lot.",
  "Choosing a measure: use median and IQR when there are extreme values or skew; mean and sd when the data are roughly symmetric and every value should count.",
  "Variance is never negative because it is an average of squares; so Σx²/n ≥ x̄² (P1 June 2023 7).",
  "Spread of equally likely outcomes: a fair dice puts probability on 1 and 6 as much as on 3 and 4, so values are spread across the range; a dice biased towards the middle values has smaller sd (P1 June 2024 11(b))."
 ],
 "statement": "Location: mean, median, mode. Spread: range, IQR, variance, sd. Median and IQR resist extreme values; mean and sd do not. Under y = ax + b: ȳ = ax̄ + b, sd_y = |a| sd_x.",
 "beyond_as": [
  "⚠ There are several conventions for quartiles of raw data (positions (n + 1)/4, n/4 rounded, the calculator's method). They can give slightly different values; mark schemes allow the standard ones.",
  "⚠ For grouped data the median and quartiles are estimated by linear interpolation, which assumes values are spread evenly within a class.",
  "⚠ 'Average' in everyday speech usually means mean; in statistics it can be any measure of location.",
  "⚠ Coding (y = ax + b) is not named in the H230 specification; useful for understanding, not examined as such."
 ],
 "history": "The arithmetic mean was used by astronomers (e.g. Tycho Brahe) to combine repeated measurements. Francis Galton popularised the median and quartiles in the 1870s–1880s for describing data such as heights.",
 "uses": [
  "Finding a mean, median, IQR, or an unknown frequency from a given mean (template summary-statistics)",
  "Choosing and justifying median versus mean (template summary-statistics, June 2019 9(c))",
  "Explaining why a grouped mean is only an estimate (June 2023 10(b)(ii), June 2026 10(c))",
  "Comparing spread without calculation (June 2024 11(b))",
  "Using measures as the basis of outlier rules (template outliers-check)"
 ],
 "working": {
  "what_examiners_expect": [
   "For an unknown frequency: write the mean as Σfx/Σf in terms of the unknown with the correct total, set equal to the given mean, solve, and check the result is a whole number.",
   "When asked why the median is better, name the specific extreme value or class in this data set.",
   "For 'why is it only an estimate', say the actual values within each class are not known (so midpoints are assumed); 'because midpoints were used' alone has been rejected.",
   "In comparisons, give a measure of location and a measure of spread, each in context.",
   "Explain without calculation by reasoning about where the probability or data lie."
  ],
  "mark_lines": [
   ML("(73 + 6a)/(23 + a)", "M1", "Mean in terms of a with the correct Σf.", 1, "jun2024", "11(a)(i)"),
   ML("(73 + 6a)/(23 + a) = 3.4", "M1", "Equated to the given mean (dependent).", 1, "jun2024", "11(a)(i)"),
   ML("a = 2", "A1", "Correct value.", 1, "jun2024", "11(a)(i)"),
   ML("Σfx/Σf using midpoints = 2.4", "M1 A1", "Grouped mean: midpoints, divide by total frequency (not number of classes).", 1, "jun2019", "9(a)"),
   ML("'The median is less affected by the extreme value(s) in the 21–30 class'", "B1", "Must clearly refer to the actual extreme value.", 1, "jun2019", "9(c)"),
   ML("'Actual values within each class are unknown'", "B1", "The reason a grouped mean/sd is an estimate.", 1, "jun2023", "10(b)(ii)"),
   ML("Median 26, IQR 13", "B1 B1", "One mark each.", 1, "jun2025", "9(c)"),
   ML("'Larger: a fair dice spreads the scores evenly over 1 to 6'", "B1", "Conclusion with the reason about uniform spread.", 1, "jun2024", "11(b)")
  ],
  "accepted_alternatives": [
   "Trial and improvement for an unknown frequency if correct and clear (condoned in June 2024 11(a)(i)), though algebra is safer.",
   "End points or wrong midpoints still earn the M1 in a grouped mean (June 2019 9(a)), but not the A1.",
   "'Exact values unknown / midpoints' for June 2026 10(c)."
  ],
  "refused": [
   "Dividing by the number of classes (7) instead of Σf (June 2019 9(a)).",
   "'The median equals the mode' or 'it is easier' as a reason to prefer the median (June 2019 9(c)).",
   "'Because midpoints are used' alone, or 'grouped data' alone (June 2023 10(b)(ii), June 2026 10(c)).",
   "'More spread' with no reason (June 2024 11(b)).",
   "((a + b)/2)² written as (a + b)²/2 for the square of the mean (June 2023 7(a)(i))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A survey records the number of pets x in some households: x = 0, 1, 2, 3, 4 with frequencies 6, 9, a, 4, 1. The mean number of pets is 1.5. (a) Find a. (b) Find the median. (c) It is then found that the household recorded as having 4 pets actually has 14. Without recalculating everything, state the effect on the mean and on the median.",
  "lines": [
   L("Σf = 20 + a; Σfx = 0 + 9 + 2a + 12 + 4 = 25 + 2a", "M1", "Mean written in terms of a with the correct total frequency."),
   L("(25 + 2a)/(20 + a) = 1.5", "M1", "Set equal to the given mean."),
   L("25 + 2a = 30 + 1.5a ⇒ 0.5a = 5 ⇒ a = 10", "A1", "Solve; a is a whole number, as a frequency must be."),
   L("n = 30; cumulative frequencies 6, 15, 25, 29, 30", "—", "Find where the middle lies."),
   L("Median = mean of 15th and 16th values = (1 + 2)/2 = 1.5", "B1", "The 15th value is 1 and the 16th is 2."),
   L("(c) Σfx rises by 10 (from 45 to 55), so the mean becomes 55/30 = 1.83 (3 s.f.)", "B1", "One value changes the total, and the mean is total ÷ 30."),
   L("The 15th and 16th values are still 1 and 2, so the median stays 1.5", "B1", "The median depends only on the order of the middle values, not on how big the largest value is.")
  ],
  "answer": "a = 10; median 1.5 pets; after the correction the mean rises to 1.83 but the median stays 1.5, showing the median resists an extreme value."
 },
 "traps": [
  "Using Σf = number of classes, or forgetting that the unknown frequency is part of Σf.",
  "Accepting a non-integer frequency without question.",
  "Generic reasons ('median is better with outliers') without naming the outlier.",
  "Median of the frequencies instead of the median of the data (June 2019 examiners' report).",
  "Thinking that adding a constant changes the sd."
 ],
 "reasoning_checks": [
  RC("Temperatures in °C have mean 12 and sd 5. Convert to °F with F = 1.8C + 32. Find the new mean and sd, and explain why the 32 affects only one of them.", "Mean 1.8 × 12 + 32 = 53.6 °F; sd 1.8 × 5 = 9 °F. Adding 32 shifts all values and the mean equally, so deviations (and sd) are unchanged."),
  RC("A data set of 9 values has median 20. The largest value is increased from 30 to 300. What happens to the median, the IQR and the mean?", "The median and IQR are unchanged (order and middle values are the same). The mean rises by 270/9 = 30."),
  RC("Dice A is fair. Dice B shows 3 or 4 with probability 0.4 each and 1, 2, 5, 6 with probability 0.05 each. Which has the larger sd, and why, without calculation?", "Dice A: its probability is spread evenly to the extremes 1 and 6; B concentrates 80% on the two middle values near the mean 3.5, so B has smaller sd.")
 ]
})

# ---------------------------------------------------------------- R-outliers
ITEMS.append({
 "id": "R-outliers", "name": "Outliers",
 "premises": [
  P("An outlier is a value that is unusually far from the rest of the data. There is no single mathematical definition; a rule must be chosen.", "definition"),
  P("IQR rule (fences): a value is an outlier if it is less than Q1 − 1.5 × IQR or greater than Q3 + 1.5 × IQR.", "convention"),
  P("Mean ± 2 sd rule: a value is an outlier if it lies more than 2 standard deviations from the mean, i.e. outside (x̄ − 2σ, x̄ + 2σ).", "convention"),
  P("In bivariate data, a point can be an outlier from the pattern (far from the trend of the scatter) without being an outlier in either variable alone.", "definition"),
  P("OCR mark schemes credit only the rule the question specifies: in P1 June 2023 10(c) only mean ± 2sd scored; in P1 June 2025 9(d) only the 1.5 × IQR fences.", "mark-scheme rule")
 ],
 "concrete_case": "Test marks: Q1 = 42, median 51, Q3 = 58, smallest 12, largest 85, mean 50.2, sd 13.1. IQR rule: IQR = 16, 1.5 × 16 = 24, fences 42 − 24 = 18 and 58 + 24 = 82. Since 12 < 18 and 85 > 82, both are outliers. Mean ± 2sd: 50.2 ± 26.2 gives 24.0 and 76.4; again 12 and 85 lie outside. Here the two rules agree, but they need not: they are different conventions measuring 'far' with different rulers.",
 "derivation": [
  "Why a fence at 1.5 × IQR? The middle half of the data lies between Q1 and Q3. A value more than one and a half 'middle-half widths' beyond the box is far from where most data lie. The 1.5 is a chosen convention (Tukey), not a theorem.",
  "Why mean ± 2 sd? For roughly bell-shaped data about 95% of values lie within 2 sd of the mean, so a value outside is unusual. This depends on the shape; for skewed data it is less meaningful.",
  "Resistance: the IQR rule uses quartiles, which outliers hardly move. The mean ± 2sd rule uses mean and sd, which are themselves pulled by the outlier, so it can 'mask' an outlier.",
  "With grouped data you cannot see individual values: estimate how many lie beyond a limit by assuming values are spread evenly in the class (interpolation), e.g. limit 45.3 inside a class of width 5 (P1 June 2023 10(c)).",
  "Check both ends and both variables when asked about 'either variable' (P1 June 2025 9(d)): four fences in total.",
  "Bivariate: a point can fit within the range of each variable yet lie far from the trend line, so it is an outlier relative to the correlation (P1 June 2025 9(e))."
 ],
 "statement": "Outlier rules (use the one the question names): x < Q1 − 1.5·IQR or x > Q3 + 1.5·IQR; or |x − x̄| > 2σ. A bivariate outlier is a point far from the pattern.",
 "beyond_as": [
  "⚠ 'Outlier' is a judgement, not a property defined once and for all; different rules give different answers.",
  "⚠ An outlier should be investigated, not deleted automatically: it may be a recording error (remove) or a genuine extreme value (keep).",
  "⚠ The 95% figure behind mean ± 2sd is a property of the normal distribution (A level Year 2)."
 ],
 "history": "John Tukey introduced the box plot and the 1.5 × IQR fences in Exploratory Data Analysis (1977).",
 "uses": [
  "Applying a stated rule to decide whether values are outliers (template outliers-check)",
  "Estimating how many grouped values are outliers using mean ± 2sd from a histogram (templates histogram, outliers-check)",
  "Commenting on an outlying point on a scatter diagram (template scatter-correlation)",
  "Justifying the median over the mean (template summary-statistics)"
 ],
 "working": {
  "what_examiners_expect": [
   "Use the rule the question names. Write the fences as numbers: Q1 − 1.5 × IQR = …, Q3 + 1.5 × IQR = … (or x̄ − 2σ = …, x̄ + 2σ = …).",
   "Compare the data with both fences and conclude clearly ('no values lie outside, so there are no outliers').",
   "For 'how many outliers' in grouped data, give a number, not only the limits.",
   "For a bivariate point, say it is unusual relative to the pattern/trend, not in either variable separately.",
   "When asked why the median is preferred, refer to the actual extreme value."
  ],
  "mark_lines": [
   ML("x̄ − 2σ = 57.7 − 2 × 6.20 = 45.3", "M1", "Mean ± 2sd computed from the earlier estimates.", 1, "jun2023", "10(c)"),
   ML("so about 4 boulders are outliers", "A1ft", "Limit and an estimated number, following through the earlier values.", 1, "jun2023", "10(c)"),
   ML("Marks: fences 0.5 and 52.5; hours: −22.5 and 45.5; no values outside, so no outliers", "B1FT", "1.5 × IQR must be seen used at least twice, with the conclusion.", 1, "jun2025", "9(d)"),
   ML("'The point is an outlier relative to the correlation/pattern, not in either variable'", "B1FT", "Must mention the pattern/relationship.", 1, "jun2025", "9(e)"),
   ML("'Median is less influenced by the extreme value in the 21–30 class'", "B1", "Reference to the actual extreme value.", 1, "jun2019", "9(c)")
  ],
  "accepted_alternatives": [
   "Counting whole classes or interpolating for the number beyond the limit (June 2023 10(c)).",
   "Follow-through of earlier quartiles or mean/sd."
  ],
  "refused": [
   "Using the IQR rule when mean ± 2sd was required (June 2023 10(c): IQR methods scored nothing), or other rules when IQR was required (June 2025 9(d)).",
   "Median-based fences such as median ± 1.5 × IQR (June 2025 examiners' report).",
   "Checking only one end or only one variable.",
   "'Sasha is wrong, there are no outliers' with no reference to the pattern (June 2025 9(e))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The waiting times (minutes) of 60 patients have Q1 = 14, Q3 = 26, mean 21.5, sd 7.0. The shortest time is 2 and the longest is 52. (a) Using the 1.5 × IQR rule, determine whether either extreme is an outlier. (b) Would the mean ± 2sd rule give the same decision?",
  "lines": [
   L("IQR = 26 − 14 = 12; 1.5 × 12 = 18", "—", "Compute the step once."),
   L("Lower fence 14 − 18 = −4; upper fence 26 + 18 = 44", "B1", "Both fences as numbers (the rule used explicitly)."),
   L("2 > −4, so 2 is not an outlier; 52 > 44, so 52 is an outlier", "B1", "Compare each extreme with its fence and conclude."),
   L("(b) 21.5 − 14 = 7.5 and 21.5 + 14 = 35.5", "M1", "Mean ± 2sd limits."),
   L("2 < 7.5 so 2 IS an outlier by this rule; 52 > 35.5 so 52 is an outlier", "A1", "The rules disagree about 2."),
   L("So no: the rules disagree about the time of 2 minutes.", "—", "Different conventions; this is why you must use the one named.")
  ],
  "answer": "(a) Fences −4 and 44: 52 is an outlier, 2 is not. (b) Limits 7.5 and 35.5: both 2 and 52 are outliers, so the decisions differ for the 2-minute wait."
 },
 "traps": [
  "Using the rule you prefer instead of the one in the question.",
  "Forgetting the lower fence (or a negative fence that cannot be reached, which still must be stated).",
  "Stopping at the limits without giving the number of outliers.",
  "Calling a point an outlier on a scatter diagram 'because it is the biggest x' rather than because it breaks the pattern."
 ],
 "reasoning_checks": [
  RC("Why can a single huge value hide itself under the mean ± 2sd rule but not under the IQR rule?", "The huge value raises the mean and greatly increases the sd, widening the limits so the value may fall inside. Quartiles barely move, so the IQR fences stay put."),
  RC("Data: Q1 = 10, Q3 = 16. Find the smallest whole-number value that would be an outlier at the top.", "Upper fence 16 + 1.5 × 6 = 25. A value must be greater than 25, so 26."),
  RC("On a scatter diagram of height against arm span, one person has average height and average arm span but the point is far below the line. Is it an outlier? Explain.", "Not in either variable, but yes relative to the bivariate pattern: for that height the arm span is far below what the trend predicts.")
 ]
})

# ---------------------------------------------------------------- R-histogram
ITEMS.append({
 "id": "R-histogram", "name": "Histograms",
 "premises": [
  P("Continuous data are grouped into classes; class width = upper boundary − lower boundary.", "definition"),
  P("In a histogram the AREA of each bar is proportional to the frequency of its class. Frequency density = frequency ÷ class width is plotted as the height so that height × width = frequency (or k × frequency).", "definition"),
  P("The scale may be given (e.g. '1 cm represents 1000 units of frequency density'), or found from one class whose frequency is known.", "convention"),
  P("Ages 'a to b' in years mean a ≤ age < b + 1, so 'age 0 to 4' has width 5.", "convention"),
  P("Values within a class are assumed spread evenly when estimating a frequency for part of a class.", "convention")
 ],
 "concrete_case": "Times (minutes): 0–10 (24 people), 10–15 (30), 15–20 (40), 20–40 (30). If you plotted frequency as height, the 20–40 bar (30) would look as important as the 10–15 bar (30) and twice as wide, so its area would suggest twice as many people. Frequency densities: 24/10 = 2.4, 30/5 = 6, 40/5 = 8, 30/20 = 1.5. Now each area equals the frequency. Estimate the number between 12 and 18 minutes: (15 − 12) × 6 = 18 from the 10–15 class and (18 − 15) × 8 = 24 from the 15–20 class, total 42.",
 "derivation": [
  "Goal: a picture where the eye's sense of 'how much' (area) matches 'how many'. For equal widths, height ∝ frequency already does this; for unequal widths it does not.",
  "Set area = width × height ∝ frequency. Then height ∝ frequency/width, which is frequency density.",
  "If a known class has frequency f₀ and area A₀ (in squares or cm²), then each unit of area represents f₀/A₀ people; any other class has frequency (its area) × f₀/A₀. Equivalently: frequency = k × area with k found from the known class.",
  "Total frequency = k × total area, so the frequency of one class = total × (its area/total area) (P1 June 2023 10(a)).",
  "Part of a class: assume uniform spread, so the frequency between two values inside a class is (length of the part) × frequency density.",
  "Categorical data (e.g. method of travel) have no numerical scale, so no class widths: a histogram cannot be drawn (P1 June 2019 8(b))."
 ],
 "statement": "Frequency density = frequency ÷ class width; frequency ∝ area of bar (frequency = k × area).",
 "beyond_as": [
  "⚠ The 'evenly spread within a class' assumption is a modelling choice; real data may cluster.",
  "⚠ Open-ended classes (e.g. '90 and over') have no defined width; a histogram needs an assumed upper limit.",
  "⚠ In some books the vertical axis is plotted as relative frequency density so that total area = 1; this foreshadows probability density functions (beyond AS)."
 ],
 "history": "Karl Pearson introduced the word 'histogram' in his lectures of the early 1890s (published 1895), for diagrams of grouped frequency.",
 "uses": [
  "Frequencies from bar areas, including scaling from one known class (template histogram)",
  "Bar height from a frequency with a given scale (template histogram, P1 June 2019 8(a))",
  "Estimating frequencies over part of a class (template histogram, P1 Nov 2020 8(b))",
  "Frequencies from a histogram feeding a grouped mean/sd and outlier estimate (templates summary-statistics, outliers-check)",
  "Judging when a histogram is suitable (data type) (S-diagram-choice)"
 ],
 "working": {
  "what_examiners_expect": [
   "Show frequency ÷ width with the true width (watch age classes).",
   "Apply any stated scale and give the height with units (cm) when asked for the height on the diagram.",
   "When scaling from a known class, write the scale factor (e.g. 30 worms ↔ that bar's area) and then the calculation for the required class.",
   "For part of a class, show the fraction or the density × length for each class used, then add.",
   "In a 'show that' (given total), show each class frequency and the final subtraction leading to the given value."
  ],
  "mark_lines": [
   ML("2143/5 = 428.6", "M1", "Frequency density with class width 5 for 'age 0 to 4'.", 1, "jun2019", "8(a)"),
   ML("height = 0.429 cm", "A1", "Scaled by 1 cm = 1000 units; unscaled 428.6 scores M1 A0.", 1, "jun2019", "8(a)"),
   ML("Scale by area, e.g. 30 × 2 × 8/30 = 16", "M1 A1", "Use the known class's frequency to scale areas.", 1, "nov2020", "8(a)"),
   ML("Frequency 4–5 is 24 (or 5–6 is 12)", "B1", "A class frequency from the histogram.", 1, "nov2020", "8(b)"),
   ML("½ × 24 + ½ × 12 = 18", "M1 A1", "Half of each adjacent class.", 1, "nov2020", "8(b)"),
   ML("120 × (area of block/total area) = 30", "M1 A1", "Total frequency 120 shared in proportion to area.", 1, "jun2023", "10(a)"),
   ML("Frequencies 125, 125, 100 (from 150 in the 50–60 class); 545 − 500 = 45", "M1 M1 A1", "Scale from the known class, then subtract from the total to reach the given 45.", 1, "jun2026", "10(a)")
  ],
  "accepted_alternatives": [
   "Working with frequency density directly for part-class estimates (Nov 2020 8(b)).",
   "Height without 'cm' (June 2019 8(a)).",
   "M1 for wrong widths 4 or 4.5 in June 2019 8(a) (but A0)."
  ],
  "refused": [
   "Class width 4 for 'age 0 to 4' (A0) (June 2019 8(a)).",
   "Leaving 428.6 unscaled when the height in cm is asked.",
   "A proportion of the area without multiplying by the total 120 (June 2023 10(a)).",
   "'No class widths' or 'data is discrete' as the reason a histogram cannot be drawn for categorical data (June 2019 8(b))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A histogram shows journey times. The 10–15 minute bar has height 6 cm and represents 30 people. The 0–10 bar has height 2.4 cm, the 15–20 bar 8 cm and the 20–40 bar 1.5 cm. (a) Find the scale (people per cm²) and the frequency of each class. (b) Estimate the number of people whose time was between 12 and 18 minutes.",
  "lines": [
   L("Area of 10–15 bar = 5 × 6 = 30 cm² ↔ 30 people, so 1 cm² ↔ 1 person", "M1", "Scale from the known class (width on the time axis taken as 1 cm per minute)."),
   L("0–10: 10 × 2.4 = 24; 15–20: 5 × 8 = 40; 20–40: 20 × 1.5 = 30", "A1", "Each frequency = area × scale."),
   L("12 to 15: 3 × 6 = 18 people (from the 10–15 class)", "M1", "Part of a class: length × frequency density, assuming even spread."),
   L("15 to 18: 3 × 8 = 24 people (from the 15–20 class)", "—", "Same for the next class."),
   L("Estimate = 18 + 24 = 42 people", "A1", "Add; it is an estimate because of the even-spread assumption.")
  ],
  "answer": "Frequencies 24, 30, 40, 30 (1 cm² ↔ 1 person); about 42 people took between 12 and 18 minutes."
 },
 "traps": [
  "Plotting frequency instead of frequency density with unequal widths.",
  "Width 4 for 'age 0 to 4' (it is 5).",
  "Reading the height as the frequency.",
  "Forgetting to apply the diagram scale (cm) when the height on paper is asked.",
  "Stating a part-class estimate as exact."
 ],
 "reasoning_checks": [
  RC("Two classes, 0–5 and 5–20, each contain 30 values. Which bar is taller and by what factor? What would a frequency-height bar chart wrongly suggest?", "Densities 6 and 2, so the 0–5 bar is 3 times as tall. Equal heights would make the 5–20 bar 3 times the area, suggesting three times as many values."),
  RC("A histogram's total area is 80 cm² for 200 people. A bar has area 12 cm². How many people does it represent, and what principle are you using?", "200 × 12/80 = 30. Frequency is proportional to area."),
  RC("Why can a pie chart of 'method of travel to work' not be turned into a histogram?", "Method of travel is categorical: there is no numerical scale, so no class boundaries, widths or frequency densities.")
 ]
})
