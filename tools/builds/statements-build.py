import json

def R(paper, slug, q):
    return {"paper": paper, "slug": slug, "q": q}

def X(t, why):
    return {"t": t, "why": why}

items = []
def add(id, group, term, prompt, model, keys, refused, refs):
    items.append({"id": id, "group": group, "term": term, "prompt": prompt, "model": model,
                  "keys": keys, "refused": refused, "ms_refs": refs})

# ---------------------------------------------------------------- hypothesis
add("hyp-hypotheses", "hypothesis", "Stating H0 and H1 with p defined",
    "A town council believes 8% of adults use a new coffee shop. A researcher thinks the figure is higher. State suitable hypotheses for a test.",
    "H0: p = 0.08, H1: p > 0.08, where p is the proportion of all adults in the town who use the coffee shop.",
    [["H0: p = 0.08", "H₀: p = 0.08"], ["H1: p > 0.08", "H₁: p > 0.08"], ["where p is", "p is the", "p ="],
     ["proportion of all", "population proportion", "probability that a (randomly chosen)", "proportion of adults"]],
    [X("H0 = 0.08, H1 > 0.08 (no parameter written)", "Schemes give B0B0 when the hypotheses are not written in terms of a parameter (e.g. 'H0 = 0.08')."),
     X("H0: p = 0.08, H1: p > 0.08 with p never defined", "Undefined p loses the second B1 (B1B0) in every test since the specimen."),
     X("p = the proportion of the 150 adults sampled who use the shop", "Implying p is the sample proportion costs a mark (B1B0); p is a population parameter."),
     X("Hypotheses written in words only, or in terms of X or x without definition", "Listed as B0B0 in the 2024 and 2025 schemes."),
     X("H0: P(X = 0.097), H1: P(X > 0.097)", "Exemplar H in the June 2019 scheme scores B0B0."),
     X("p = the number of blue cars", "June 2026 scheme accepts proportion or probability, not 'number'.")],
    [R(1, "specimen", "12(a)"), R(1, "jun2018", "12"), R(1, "jun2019", "11(b)"), R(1, "nov2020", "10(a)"),
     R(1, "nov2021", "12(b)"), R(1, "jun2022", "9(b)"), R(1, "jun2024", "13(b)"), R(1, "jun2025", "12(a)"),
     R(1, "jun2026", "11(b)(i)")])

add("hyp-tails", "hypothesis", "One-tailed or two-tailed alternative",
    "Write H1 for each claim: (a) 'the new growing method reduces the 20% disease rate'; (b) 'test whether 20% of cars in the town are blue'.",
    "(a) H1: p < 0.2, one-tailed, because the claim names a direction (a reduction). (b) H1: p ≠ 0.2, two-tailed, because no direction is suggested.",
    [["p < 0.2", "one-tailed"], ["p ≠ 0.2", "two-tailed"]],
    [X("H1: p ≠ 0.2 when the question asks whether the rate has been reduced", "A two-tailed H1 for a directional claim scores B1B0, and the 2018/2019 schemes award no further marks after a 2-tail comparison."),
     X("H1: p < 0.2 when the question asks whether 20% are blue", "June 2026 lists '1-tail' as B1B0."),
     X("H1: p > 1/6 when testing whether a dice shows a 2 less often than expected", "November 2021: wrong direction is one error, B1B0.")],
    [R(1, "jun2018", "12"), R(1, "jun2019", "11(b)"), R(1, "nov2021", "12(b)"), R(1, "jun2022", "9(b)"),
     R(1, "jun2024", "13(b)"), R(1, "jun2025", "12(a)"), R(1, "jun2026", "11(b)(i)")])

add("hyp-two-tail-compare", "hypothesis", "Comparison in a two-tailed test",
    "Two-tailed test at the 5% level: H0: p = 0.2, H1: p ≠ 0.2, and P(X ≤ 6) = 0.0308. Write the comparison and the decision.",
    "0.0308 > 0.025 (each tail has half of the 5%), so do not reject H0.",
    [["0.025", "2.5%", "half of 0.05"], ["0.0308 > 0.025", "> 0.025"], ["do not reject H0", "not reject H0"]],
    [X("0.0308 < 0.05, so reject H0", "June 2026: a two-tailed test compared with the full 5% loses the comparison and the conclusion (B1B1M1A1A0M1A0)."),
     X("Writing H1: p ≠ 0.2 for a directional claim, then comparing 0.0139 with 0.01", "2018, 2019 and 2022 schemes: the halved comparison earns its A1, but no marks follow for the decision or conclusion.")],
    [R(1, "jun2026", "11(b)(i)"), R(1, "jun2018", "12"), R(1, "jun2019", "11(b)"), R(1, "jun2022", "9(b)")])

add("hyp-tail-probability", "hypothesis", "Which probability the test uses",
    "H0: p = 0.75, H1: p > 0.75, n = 60, observed X = 50. Kim compares P(X = 50) with 0.05. Explain why this is wrong.",
    "The test must use the probability of a result at least as extreme as the one observed, P(X ≥ 50) = 1 − P(X ≤ 49), not the probability of exactly 50.",
    [["P(X ≥ 50)", "1 − P(X ≤ 49)", "50 or more", "at least 50"]],
    [X("You should use a cumulative probability", "June 2023: 'do not accept just cumulative'; the correct tail P(X ≥ 50) must be identified."),
     X("P(X ≤ 50) or P(X > 50) for an upper-tail test", "Wrong or off-by-one tail probabilities lose the A1 (see the June 2019 exemplar solutions).")],
    [R(1, "jun2023", "11(a)")])

add("hyp-comparison", "hypothesis", "Explicit p-value comparison",
    "Upper-tail test at 5%: you find P(X ≥ 18) = 0.0551. Write the line that compares this with the significance level.",
    "0.0551 > 0.05",
    [["0.0551 > 0.05", "0.055 > 0.05", "0.0551 > 5%"]],
    [X("Going straight to 'do not reject H0' with no comparison written", "June 2022 requires an explicit comparison; June 2023 'must see the value being compared'."),
     X("Comparing with a level that does not match the test (e.g. 0.05 in a 2% test)", "The comparison A1 is for the level implied by the question and H1 (0.02 in June 2018; 0.025 for a two-tailed 5% test).")],
    [R(1, "specimen", "12(a)"), R(1, "jun2018", "12"), R(1, "jun2019", "11(b)"), R(1, "nov2020", "10(a)"),
     R(1, "jun2022", "9(b)"), R(1, "jun2023", "11(b)"), R(1, "jun2024", "13(b)"), R(1, "jun2025", "12(b)"),
     R(1, "jun2026", "11(b)(i)")])

add("hyp-decision", "hypothesis", "Decision about H0",
    "Your comparison is 0.0689 > 0.05. State the decision. Then state the decision if it had been 0.0402 < 0.05.",
    "0.0689 > 0.05: do not reject H0. 0.0402 < 0.05: reject H0.",
    [["do not reject H0", "not reject H0", "insufficient evidence to reject H0"], ["reject H0"]],
    [X("Reject H1", "Refused in June 2025 and June 2026 ('condone Accept H0 but not Reject H1'); only condoned in older schemes."),
     X("Do not reject H1", "June 2024: 'Condone Accept H1 but not Do not reject H1'."),
     X("Accept H0", "Only condoned, never the model wording; it wrongly suggests H0 has been shown true (June 2023 and June 2025 examiners).")],
    [R(1, "specimen", "12(a)"), R(1, "jun2018", "12"), R(1, "jun2019", "11(b)"), R(1, "nov2020", "10(a)"),
     R(1, "jun2022", "9(b)"), R(1, "jun2023", "11(b)"), R(1, "jun2024", "13(b)"), R(1, "jun2025", "12(b)"),
     R(1, "jun2026", "11(b)(i)")])

add("hyp-conclusion-reject", "hypothesis", "Conclusion in context when H0 is rejected",
    "H0: p = 0.3, H1: p < 0.3, where p is the proportion of students who think the lunches are satisfactory. H0 is rejected at the 5% level. Write the conclusion.",
    "There is sufficient evidence at the 5% level to suggest that the proportion of students who think the lunches are satisfactory is less than 0.3.",
    [["sufficient evidence", "enough evidence", "evidence"], ["suggest", "indicate", "support"],
     ["proportion", "probability"], ["less than 0.3", "< 0.3", "below 30%"], ["students", "lunches satisfactory"]],
    [X("The proportion who think lunches are satisfactory is less than 0.3", "Definite: June 2024 and November 2020 refuse conclusions that state the result as fact."),
     X("Dev is correct", "June 2024 accepts 'sufficient evidence to support Dev's claim' but not just 'Dev is correct'."),
     X("There is enough evidence that the alternative hypothesis is correct", "No context: June 2019 exemplar D scores A0.")],
    [R(1, "jun2018", "12"), R(1, "nov2020", "10(a)"), R(1, "jun2024", "13(b)")])

add("hyp-conclusion-not-reject", "hypothesis", "Conclusion in context when H0 is not rejected",
    "H0: p = 1/3, H1: p > 1/3, where p is the proportion of students buying lunch in the canteen. H0 is not rejected at 5%. Write the conclusion.",
    "There is insufficient evidence at the 5% level to suggest that the proportion of students buying lunch in the canteen has increased (from 1/3).",
    [["insufficient evidence", "not enough evidence", "no evidence"], ["suggest", "indicate", "that"],
     ["proportion", "probability", "percentage", "likelihood"], ["has increased", "is greater than 1/3", "more than 1/3"],
     ["students", "canteen"]],
    [X("The proportion buying lunch in the canteen is 1/3 / is the same", "Definite: June 2025 refuses it; not rejecting H0 does not prove H0."),
     X("The proportion who use the coffee shop has not increased", "Definite: refused in June 2022."),
     X("Insufficient evidence that the proportion has changed (after a one-tailed H1)", "Refused in June 2022, and June 2019 says 'NOT change': the conclusion must match the direction of H1."),
     X("The proportion experiencing side effects is not significantly greater", "Listed as NOT acceptable in June 2019."),
     X("The governors are wrong", "June 2025 accepts 'insufficient evidence to support the governors' claim' but not this."),
     X("Insufficient evidence that the number of students buying lunch has increased", "June 2025: A0 for 'number'; the parameter is a proportion."),
     X("This shows / proves that Hiro's belief is correct", "June 2026: 'do not accept Show or Prove'.")],
    [R(1, "specimen", "12(a)"), R(1, "jun2019", "11(b)"), R(1, "jun2022", "9(b)"), R(1, "jun2023", "11(b)"),
     R(1, "jun2025", "12(b)"), R(1, "jun2026", "11(b)(i)")])

add("hyp-critical-region", "hypothesis", "Critical (rejection) region",
    "X ~ B(50, 1/6), H1: p < 1/6, 5% level. Find the rejection region, showing the probabilities that justify it.",
    "P(X ≤ 3) = 0.0238 < 0.05 but P(X ≤ 4) = 0.0643 > 0.05, so the rejection region is X ≤ 3.",
    [["P(X ≤ 3) = 0.0238", "0.0238"], ["P(X ≤ 4) = 0.0643", "0.0643"], ["X ≤ 3", "rejection region is"]],
    [X("Rejection region X ≤ 3 with only P(X ≤ 3) shown", "November 2021: 'must see both probabilities correct' — the one either side of 5%.")],
    [R(1, "nov2021", "12(c)")])

add("hyp-significance-level", "hypothesis", "Meaning of the significance level and actual significance level",
    "Explain what a 5% significance level means, and why the actual significance level of a binomial test may be below 5%.",
    "The significance level is the probability of rejecting H0 when H0 is in fact true. Because X is discrete, the critical region is chosen so that P(X lies in the critical region) ≤ 5%; that probability (e.g. 0.0238) is the actual significance level.",
    [["probability"], ["rejecting H0", "incorrectly rejecting"], ["H0 is true", "when it is true"],
     ["≤", "less than or equal", "at most"], ["critical region"]],
    [X("The significance level is the probability that H0 is true", "Examiners' reports (June 2023, June 2025) flag treating test outcomes as proving or disproving H0."),
     X("Using the significance level as the value of p in H0", "Examiners' reports for June 2018 and June 2019 note confusion between the significance level and the population proportion.")],
    [])

# ---------------------------------------------------------------- binomial
add("bin-condition", "binomial", "Binomial condition in context",
    "X is the number of days in a week on which Sam sees a kingfisher. State one condition needed for X to have a binomial distribution.",
    "The probability of seeing a kingfisher is the same on each day; or whether Sam sees a kingfisher on one day is independent of whether he sees one on any other day.",
    [["same", "constant", "independent of"], ["each day", "other days", "every day"], ["kingfisher", "seeing"]],
    [X("The probability of seeing a kingfisher is independent", "June 2018 rejects this: independence belongs to events (days), not to a probability."),
     X("Probability of patients getting side effects is independent or random", "June 2019 'NOT' list."),
     X("Trials are independent / there are two outcomes / fixed number of trials", "Rote, context-free conditions scored nothing (June 2018 and June 2019 examiners' reports).")],
    [R(1, "jun2018", "11(i)"), R(1, "jun2019", "11(a)")])

add("bin-independence-fails", "binomial", "Why independence may fail",
    "450 patients on a new treatment all attended one hospital. Comment on the validity of the binomial model for the number with side effects.",
    "Patients at one hospital may be treated together, so whether one patient has side effects may not be independent of whether another does; the binomial model may not be valid.",
    [["not independent", "may not be independent"], ["patients", "friends", "packets", "groups"],
     ["model may not be valid", "not appropriate", "invalid"]],
    [X("Shoppers may not be independent", "June 2022: 'NOT just' this — a contextual reason is needed."),
     X("It is not random", "June 2022: 'NOT just Not random'."),
     X("The number of gifts in each box is not constant", "November 2020 'NOT' list: describes boxes, not the probability per packet.")],
    [R(1, "specimen", "12(b)"), R(1, "nov2020", "10(b)"), R(1, "jun2022", "9(c)")])

add("bin-constant-p-fails", "binomial", "Why the probability may not be constant",
    "Shoppers in a town were surveyed only on a Friday and a Saturday. Explain why this may invalidate the binomial assumptions.",
    "The probability that a person uses the coffee shop may be different on Fridays and Saturdays from other days (e.g. full-time workers shop on Saturdays), so p may not be constant and the sample may not represent all adults in the town.",
    [["probability", "proportion"], ["not constant", "may be different", "not the same"], ["Friday", "Saturday", "workers", "packet"]],
    [X("There may be more people in town on Friday and Saturday", "June 2022 'NOT': more people does not change the probability."),
     X("People in town may not live in the town", "June 2022 'NOT' list.")],
    [R(1, "jun2022", "9(c)"), R(1, "nov2020", "10(b)")])

add("bin-without-replacement", "binomial", "Sampling without replacement",
    "60 students are chosen, without replacement, from a large college. Explain whether this invalidates the binomial model.",
    "Strictly yes: after each student is chosen the probability that the next student's favourite is BR changes, so it is not constant (trials not independent). But the college is large, so the change is tiny and the binomial model is still a good approximation.",
    [["yes", "no"], ["probability", "P(success)"], ["changes", "not constant", "nearly constant"],
     ["student", "favourite", "opinion"]],
    [X("There is a risk of picking the same student again", "June 2023 'do not accept'."),
     X("Each student may not be independent from one another", "June 2024 B0: must refer to sample members' responses, not students in general."),
     X("Binomial needs replacement (with no explanation)", "June 2023 examiners' report: recital without the changing probability scored nothing.")],
    [R(1, "jun2023", "11(c)(ii)"), R(1, "jun2024", "13(c)")])

add("bin-state-distribution", "binomial", "Stating a binomial model",
    "150 adults are chosen; 8% of all adults use a coffee shop. State the distribution of X, the number in the sample who use it.",
    "X ~ B(150, 0.08)",
    [["B(", "Binomial"], ["150", "n = 150"], ["0.08", "p = 0.08"]],
    [X("Binomial theorem", "June 2023 examiners: confusing the distribution with the expansion."),
     X("Binomial (no parameters)", "June 2023: must have all three (binomial, n, p)."),
     X("B(12, a) when the success probability is b", "June 2024 scores B1B0."),
     X("B ~ X(150, 0.08)", "Muddled notation noted in June 2022 examiners' report.")],
    [R(1, "jun2022", "9(a)(i)"), R(1, "jun2023", "11(c)(i)"), R(1, "jun2024", "4(b)(ii)")])

add("bin-expansion-link", "binomial", "Binomial expansion and binomial probabilities",
    "(a) State a, b, n so that the terms of (a + b)^n give the probabilities of B(150, 0.08). (b) A term of a binomial expansion in a and b is to be a binomial probability: state the condition a and b must satisfy.",
    "(a) (0.92 + 0.08)^150: a = 0.92, b = 0.08, n = 150. (b) a + b = 1.",
    [["0.92", "0.08"], ["n = 150", "150"], ["a + b = 1", "add up to 1"]],
    [X("a and b must be independent", "June 2024 examiners: answering as if about events, not the expansion."),
     X("Writing the P(X = x) formula or (1 − 0.08)^150 alone", "June 2022 examiners: did not connect the expansion with the distribution.")],
    [R(1, "jun2022", "9(a)(ii)"), R(1, "nov2021", "12(a)"), R(1, "jun2024", "4(b)(i)")])

# ---------------------------------------------------------------- sampling
add("samp-population-sample", "sampling", "Population, sample and sampling frame",
    "A survey asks students at a college about the canteen. Define the population, a sample and the sampling frame.",
    "Population: every student at the college (the whole group being studied). Sample: the subset of those students actually surveyed. Sampling frame: a list of all members of the population (e.g. the college register) from which the sample is chosen.",
    [["whole", "all", "every"], ["subset", "part of", "selection"], ["list"]],
    [],
    [])

add("samp-census", "sampling", "Census",
    "Define a census and give one advantage and one disadvantage.",
    "A census collects data from every member of the population. Advantage: the result describes the whole population exactly (no sampling variation). Disadvantage: expensive and time-consuming, and impossible if testing destroys the items.",
    [["every member", "whole population", "entire population"], ["exact", "accurate", "no sampling"],
     ["time", "cost", "expensive", "destroy"]],
    [],
    [])

add("samp-simple-random", "sampling", "Simple random sample with random numbers",
    "Members are numbered 1 to 253. Random 3-digit numbers are 156, 965, 248, 156, 073, 181. Choose four members and explain which numbers you skip; say what makes the sample random.",
    "Use 156, 248, 073 (= 73) and 181: ignore 965 because it is out of range (above 253) and ignore the repeated 156. In a simple random sample every member, and every possible sample of the required size, is equally likely to be chosen; numbers must come from independent random digits, not overlapping strings.",
    [["out of range", "greater than 253", "only 820"], ["repeat", "already chosen"], ["equally likely", "equal chance"]],
    [X("Including 965 or using 156 twice", "Specimen: '965 must be discarded' and a repeat of 156 is not accepted."),
     X("Making numbers by sliding along the digit string so consecutive numbers share digits", "November 2021: such a sample is not random because the numbers are not independent.")],
    [R(1, "specimen", "8(b)"), R(1, "nov2021", "10(c)(i)"), R(1, "nov2021", "10(c)(ii)")])

add("samp-systematic", "sampling", "Systematic sampling",
    "Describe systematic sampling and give one advantage and one disadvantage.",
    "From an ordered list of N members choose every k-th member (k = N/n), starting at a randomly chosen member among the first k. Advantage: quick and spreads the sample through the list. Disadvantage: needs a list, and is biased if the list has a pattern that repeats every k items.",
    [["every k-th", "every kth", "regular interval"], ["random start"], ["pattern", "periodic"]],
    [],
    [])

add("samp-stratified", "sampling", "Stratified sampling",
    "Give an advantage of a stratified sample over a simple random sample for a survey of students in a school.",
    "It ensures every year group is represented, in proportion to its size in the school.",
    [["year group", "group", "category", "strata"], ["represented", "in proportion", "proportions"]],
    [X("Gives a wider variety of results", "June 2018 'NOT' list."),
     X("More representative of the population (with no mention of groups)", "June 2018 'NOT' list: must mention categories or proportions."),
     X("More accurate / not biased / easier", "June 2018 examiners: generic answers scored nothing.")],
    [R(1, "jun2018", "9(i)")])

add("samp-opportunity", "sampling", "Opportunity (convenience) sampling and bias",
    "Sam surveys the first 50 students to arrive at the main entrance one morning. Give two reasons why this is not a random sample.",
    "Students who use the other entrances cannot be chosen; students who arrive later, or on other days, cannot be chosen (early arrivers may hold different views).",
    [["cannot be chosen", "not included", "excluded", "only"], ["other entrances", "one entrance", "later", "other days", "first 50", "at the meeting"]],
    [X("It is not random", "Specimen: 'Sample is not random B0'; a reason in context is required."),
     X("It doesn't include the entire population", "June 2024 B0."),
     X("Not everyone has an equal chance of being chosen", "June 2024 B0: true of the method but not specific."),
     X("The sample size is probably too small", "June 2024 B0."),
     X("Two reasons that make the same point", "June 2024: the two points must be distinct.")],
    [R(1, "specimen", "8(a)"), R(1, "jun2024", "13(a)")])

add("samp-quota", "sampling", "Quota sampling",
    "Describe quota sampling and give one advantage and one disadvantage.",
    "The interviewer is told how many people from each group to include (e.g. 20 men aged under 30) and chooses anyone who fits until each quota is full. Advantage: quick, cheap, no sampling frame needed. Disadvantage: not random, so the interviewer's choices can introduce bias.",
    [["quota", "how many from each group"], ["not random", "interviewer bias"], ["no sampling frame", "quick", "cheap"]],
    [],
    [])

add("samp-cluster", "sampling", "Cluster sampling",
    "Describe cluster sampling and give one advantage and one disadvantage.",
    "The population is split into naturally occurring groups (clusters, e.g. schools or streets); some clusters are chosen at random and members are sampled from those clusters only. Advantage: cheaper and practical when the population is spread out. Disadvantage: clusters may differ from each other, so the sample may be less representative.",
    [["clusters", "natural groups"], ["chosen at random", "randomly select clusters"], ["cheaper", "practical"], ["less representative", "clusters may differ"]],
    [],
    [])

add("samp-representative", "sampling", "Is the sample representative?",
    "A canteen survey was taken only on the last day of term. Suggest one reason why the conclusion may be unreliable.",
    "The last day of term may not be typical of other days (attendance and canteen use may differ), so the sample may not represent students' behaviour on other days.",
    [["not typical", "may differ", "not representative"], ["last day", "Saturday", "one school", "single day"]],
    [X("Yes, because it's Saturday", "June 2026: a reason why the day affects the variable is needed."),
     X("No, it is not representative of the UK", "June 2018 'NOT': a reason (e.g. local tastes differ) is required."),
     X("Generic sampling criticisms (sample too small, not random)", "June 2025 examiners: not credited.")],
    [R(1, "jun2018", "9(ii)"), R(1, "jun2025", "12(c)"), R(1, "jun2026", "11(b)(ii)")])

# ---------------------------------------------------------------- statistics
add("stat-correlation-describe", "statistics", "Describing correlation in context",
    "A scatter diagram shows hours spent gaming and test marks for 12 students. Give two comments on the relationship.",
    "There is negative correlation: students who spend more hours gaming tend to get lower test marks. One student does not fit this pattern (an outlier).",
    [["negative correlation", "positive correlation"], ["more hours", "lower marks", "tend to"], ["except", "outlier", "one point", "anomaly"]],
    [X("Negative correlation (no context)", "June 2022: the first mark must be in context."),
     X("Hours and marks are inversely proportional", "June 2022 examiners: correlation is not proportionality."),
     X("Two comments that repeat the same point", "June 2025: 'do not accept repetition of either'.")],
    [R(1, "jun2022", "8(a)"), R(1, "jun2025", "9(a)")])

add("stat-correlation-reason", "statistics", "Explaining a correlation in context",
    "Across LAs, the proportion of 0–4 year olds is positively correlated with the proportion of 25–44 year olds. Suggest a reason.",
    "People aged 25–44 are the age group most likely to have young children, so LAs with a higher proportion of 25–44s tend to have a higher proportion of 0–4s.",
    [["proportion"], ["parents", "have children", "families"]],
    [X("There is positive correlation between the two variables", "June 2023: generic descriptions of the correlation are not accepted."),
     X("LAs with more 25–44 year olds have more 0–4 year olds", "June 2023: references to 'number' or 'amount' score at most 1 of 2.")],
    [R(1, "jun2023", "12(b)")])

add("stat-causation", "statistics", "Correlation is not causation",
    "Test marks fall as hours gaming rise. Suggest a reason for the pattern that does not mean gaming causes lower marks.",
    "A third factor could affect both variables, e.g. the more able students were away on a trip last week, so they had little time to play games.",
    [["third factor", "other factor", "another variable"], ["both"]],
    [X("There is not enough data", "June 2025 B0."),
     X("More hours gaming leads to less sleep or revision, which lowers scores", "June 2025 B0: this is a causal mechanism, not an alternative explanation."),
     X("Saying there is no link because correlation is not causation, when the context shows the same people are measured", "November 2021: the scheme required recognising there is a link (the 18–19s in 2011 are the 8–9s of 2001).")],
    [R(1, "jun2025", "9(b)"), R(1, "nov2021", "11(b)(ii)")])

add("stat-median-outlier", "statistics", "Choosing the median",
    "Days absent: one student is in the 21–30 class, the rest are 0–10. Give a reason for using the median rather than the mean.",
    "The median is less influenced than the mean by the one extreme value (the student in the 21–30 class).",
    [["less affected", "less influenced", "not affected"], ["21–30", "the one student", "that extreme value"]],
    [X("It's the same as the mode", "June 2019 'Not'."),
     X("The median is easier to calculate / is a whole number", "June 2019 examiners: spurious reasons."),
     X("The median is less affected by outliers (no outlier identified)", "June 2019: must clearly refer to the actual outlier.")],
    [R(1, "jun2019", "9(c)")])

add("stat-outliers", "statistics", "Outlier criterion and bivariate outliers",
    "Using Q1 − 1.5×IQR and Q3 + 1.5×IQR, neither the marks nor the hours contain outliers. Sacha says one point on the scatter diagram is an outlier. Comment.",
    "Neither variable has an outlier by the 1.5 × IQR rule (every value lies inside both fences), but the point is an outlier relative to the pattern (correlation) of the other points.",
    [["1.5 × IQR", "1.5IQR"], ["both fences", "each end", "for marks and hours"], ["pattern", "relationship", "correlation"]],
    [X("Sacha is wrong, there are no outliers", "June 2025 (e): an explanation referring to the pattern/correlation is required."),
     X("Using median ± 1.5 × IQR, or checking only one end or one variable", "June 2025 (d) requires 1.5 × IQR from the quartiles, seen for both data sets.")],
    [R(1, "jun2025", "9(d)"), R(1, "jun2025", "9(e)")])

add("stat-grouped-estimate", "statistics", "Why a grouped mean or sd is an estimate",
    "The mean mass was calculated from a grouped frequency table. Explain why it is only an estimate.",
    "The exact masses are not known: we do not know how the values are distributed within each class, so using the midpoint is only an approximation.",
    [["distribution", "spread", "exact values"], ["within each class", "in each interval"], ["unknown", "not known"]],
    [X("Because it is grouped data", "June 2026 B0."),
     X("There is no scale on the histogram", "June 2026 B0."),
     X("Because midpoints were used / actual masses not known", "Refused by June 2023 ('not just'); June 2026 accepted the midpoint answer, so give the full reason.")],
    [R(1, "jun2023", "10(b)(ii)"), R(1, "jun2026", "10(c)")])

add("stat-choosing-diagram", "statistics", "Histograms: when and why",
    "(a) Explain why a histogram cannot be drawn for data on method of travel to school. (b) Give one advantage of a histogram over a pie chart for boulder masses.",
    "(a) Method of travel is non-numerical (qualitative) data, so there is no numerical scale for the classes. (b) Actual frequencies can be read from a histogram (a pie chart shows only proportions), so the mean and sd can be estimated.",
    [["non-numerical", "qualitative", "categorical"], ["frequencies", "actual numbers"]],
    [X("No class boundaries / no class widths / not grouped data / need continuous data / no range", "June 2019 'NOT' list for (a)."),
     X("It shows the spread / is easier to read / is easier to see the distribution", "June 2023: not specific enough.")],
    [R(1, "jun2019", "8(b)"), R(1, "jun2023", "10(d)")])

add("stat-spread-reasoning", "statistics", "Reasoning about spread without calculating",
    "The scores in a table cluster around 3 and 4. Without calculating, say whether a fair dice would give a larger, smaller or similar standard deviation.",
    "Larger: the table's scores are concentrated towards the middle, whereas a fair dice spreads its scores evenly over 1 to 6.",
    [["larger"], ["evenly", "uniform"], ["concentrated", "middle"]],
    [X("Larger, as the data will be more spread", "June 2024 B0: no reason."),
     X("Because there are equal chances a number will roll", "June 2024 B0: must state the idea of even spread.")],
    [R(1, "jun2024", "11(b)")])

add("stat-compare-distributions", "statistics", "Comparing two distributions",
    "Compare daily rainfall in two towns given each town's median and IQR.",
    "On average Town A had more rain than Town B (median 3.1 mm against 2.4 mm), and Town A's rainfall was more variable (IQR 4.0 mm against 2.2 mm).",
    [["on average", "median", "mean"], ["IQR", "standard deviation", "more variable", "more consistent", "spread"], ["town", "rainfall"]],
    [],
    [])

add("stat-proportion-vs-number", "statistics", "Proportion versus number",
    "Charts show the percentage of residents in each age group for Bexley and Greenwich. State one similarity and one difference.",
    "Similarity: the two LAs have similar proportions aged 85 and over. Difference: Bexley has a higher proportion of residents aged 45–59 than Greenwich.",
    [["proportion", "percentage"], ["higher", "lower", "similar"]],
    [X("Bexley has more people aged 45–59", "June 2026: must refer to proportion, not number."),
     X("The age groups are different", "June 2026: must be a comparison (higher/lower)."),
     X("Liverpool has more 18–29s than Rutland", "June 2018 'NOT': diagrams show proportions."),
     X("Waverley had the largest increase in the number working from home", "November 2020: the data are proportions, so the number cannot be inferred.")],
    [R(1, "jun2018", "13(iii)"), R(1, "nov2020", "9(c)"), R(1, "jun2023", "12(c)"), R(1, "jun2025", "10(a)"),
     R(1, "jun2026", "12(a)(i)"), R(1, "jun2026", "12(a)(ii)")])

add("stat-number-matters", "statistics", "When the number matters more than the proportion",
    "A care home will need places for people aged 80+ in 15 years. Which data should decide the LA, and why?",
    "The number of residents now aged 60–74: demand for places depends on how many people there will be, regardless of what proportion of the population they are.",
    [["number", "how many"], ["demand", "places", "capacity", "infrastructure"], ["60–74", "regardless of proportion"]],
    [X("Generic statements that number and proportion differ", "June 2025 B0: must be tied to planners' needs."),
     X("Bromley, because it has the largest elderly population", "June 2026: must name the 60–74 (or 60+) group."),
     X("Using proportions when demand depends on numbers", "June 2026 (b), (d): 'must not be referring to proportion'.")],
    [R(1, "jun2025", "10(b)"), R(1, "jun2026", "12(b)"), R(1, "jun2026", "12(d)")])

add("stat-cohort", "statistics", "Cohort reasoning with census data",
    "Why compare 8–9 year olds in 2001 with 18–19 year olds in 2011?",
    "They are largely the same people, ten years older; comparing them shows how many have moved in or out of the LA.",
    [["same people", "same cohort", "same group"], ["ten years later", "in 2011"]],
    [X("Because of an ageing population", "June 2022 (d) 'NOT any reference to an ageing population'."),
     X("Treating the 20–65 band as the same people in 2001 and 2011", "June 2022 examiners: an age band changes membership over ten years.")],
    [R(1, "nov2021", "11(a)"), R(1, "jun2022", "10(c)"), R(1, "jun2022", "10(d)")])

add("stat-lds-assumption", "statistics", "Assumption behind a population projection",
    "You predict demand in 15 years from today's age groups in an LA. State an assumption you have made.",
    "Few people move into or out of the LA (and few in the age group die) over that time, so today's residents in the age group will still be there.",
    [["move in", "move out", "migration", "movement"], ["few", "little", "no significant"]],
    [X("Every member of the population was included", "June 2024 B0."),
     X("The data are equally distributed within the classes", "June 2024 B0."),
     X("The number of residents remains constant", "June 2026: not accepted on its own."),
     X("Everyone over a certain age will need a care home", "June 2026 'do not accept'.")],
    [R(1, "jun2024", "12(d)"), R(1, "jun2026", "12(c)")])

add("stat-lds-limitation", "statistics", "Limitations of the Large Data Set",
    "LDS data on how employed residents of each LA travel to work are used to compare tram use. Give one disadvantage of using these data.",
    "The data record where people live, so people living outside the LA who use its tram system are not included (and residents far from any station are counted).",
    [["not included", "excluded", "counted"], ["live outside", "neighbouring LAs", "where people live"]],
    [X("London is not included", "June 2025 B0."),
     X("LAs without stations are not included", "June 2025 B0."),
     X("The data are out of date / the sample is too small", "June 2025 examiners: generic."),
     X("Not including London plus 'small sample'", "November 2020: an incorrect extra reason loses the mark.")],
    [R(1, "nov2020", "9(a)"), R(1, "jun2025", "10(d)")])

# ---------------------------------------------------------------- modelling
add("mod-particle", "modelling", "Modelling an object as a particle",
    "State what modelling a block (and a pulley) as a particle implies, and how it could explain why the block reaches the pulley when the model says it stops short.",
    "A particle has mass but negligible size, so the object's dimensions (and any rotation) are ignored. In reality the block and the pulley have size, so the block can reach the pulley sooner than the model predicts.",
    [["negligible size", "no dimensions", "point mass"], ["mass"], ["dimensions", "size"]],
    [X("The particle may be smooth", "June 2023 exemplar B0.")],
    [R(2, "jun2022", "12(d)"), R(2, "jun2023", "11(d)")])

add("mod-light-string", "modelling", "Light string",
    "What does 'light' mean for a string, and what does it let you assume?",
    "The string's mass is negligible, so its weight is ignored and the tension is the same throughout the string.",
    [["mass", "weight"], ["negligible", "ignored"], ["tension"], ["same throughout", "same at both ends"]],
    [],
    [R(2, "jun2022", "12(d)"), R(2, "jun2023", "11(d)")])

add("mod-inextensible", "modelling", "Inextensible string",
    "P and Q are connected by a string. State the implication for the accelerations if the string were not inextensible.",
    "An inextensible string does not stretch, so both particles have accelerations of equal magnitude. If it were not inextensible, the accelerations of P and Q would not be equal in magnitude (and need not be constant).",
    [["acceleration"], ["not equal", "different", "not constant", "vary"]],
    [X("The accelerations would be greater / would increase", "June 2024 appendix B0."),
     X("The accelerations would be lower / would decrease / would be less", "June 2024 appendix B0."),
     X("A correct answer plus an incorrect extra", "June 2024: 'B0 for any incorrect extras'.")],
    [R(2, "jun2024", "10(d)")])

add("mod-smooth-pulley", "modelling", "Smooth pulley",
    "State the effect on the tension in a string passing over pulley Q if the pulley is not smooth.",
    "A smooth pulley has no friction, so the tension is the same on both sides. If Q is not smooth, the tension would not be the same throughout the string.",
    [["tension"], ["not the same", "different", "not constant"], ["throughout", "both sides", "either side"]],
    [],
    [R(2, "jun2025", "11(c)")])

add("mod-smooth-rough-surface", "modelling", "Smooth or rough surface",
    "What does it mean to model a surface as smooth, and as rough?",
    "Smooth: no friction acts; the only contact force is the normal reaction, perpendicular to the surface. Rough: a frictional force acts along the surface, opposing motion or the tendency to move.",
    [["no friction"], ["normal reaction", "perpendicular"], ["friction", "opposes"]],
    [X("'The surface being smooth' as a reason the real motion differs, when friction was already in the model", "June 2023 Q11(d) exemplar B0.")],
    [])

add("mod-refinement-factor", "modelling", "Giving a factor that explains a discrepancy",
    "In practice Q travels less far than the model predicts. Give one modelling factor that could explain this.",
    "Air resistance was ignored in the model, but in reality it acts against the motion, so Q travels less far. (Friction at the pulley, or the string not being light or inextensible, would also do.)",
    [["air resistance", "friction at the pulley", "string not light", "string not inextensible", "not particles"]],
    [X("Use a more accurate value of g", "June 2022 B0."),
     X("Air resistance, when the real object went further than predicted", "June 2023 B0: the factor must explain the direction of the discrepancy."),
     X("Several factors, one of them wrong", "June 2022 and June 2023: B1 only if every factor given is acceptable.")],
    [R(2, "jun2022", "12(d)"), R(2, "jun2023", "11(d)")])

add("mod-constant-g", "modelling", "Constant g and improving a model",
    "State one way to improve a connected-particle model, and comment on 'use a more accurate value of g'.",
    "Improve the mathematical model: e.g. let the resistance vary instead of being constant, include friction at the pulley, or include the pulley's size. g = 9.8 is taken as constant; it varies slightly with location, so a more accurate g was accepted as an improvement (2019) but not as an explanation of a large discrepancy (2022).",
    [["variable resistance", "friction at the pulley", "dimension of the pulley", "more accurate value for g"], ["constant"]],
    [X("Make the surface smooth / use a stronger string / raise the pulley", "June 2019 examiners: changing the physical set-up is not improving the model."),
     X("Add other forces (unspecified)", "June 2019 examiners: too vague."),
     X("More accurate g to explain why Q travels less far", "June 2022 B0.")],
    [R(2, "jun2019", "11(f)"), R(2, "jun2022", "12(d)")])

add("mod-domain", "modelling", "Why a model has a restricted domain",
    "Explain why a fuel-consumption model is limited to speeds up to 80 mph, and why using a model far beyond the data may be unreliable.",
    "Beyond 80 mph the model would eventually give negative fuel consumption (and cars do not drive that fast). Predicting outside the data is extrapolation: it assumes the model's assumptions keep holding in the long term, which may not be true.",
    [["negative", "impossible", "unrealistic", "maximum speed"], ["extrapolation", "beyond the data", "long term"]],
    [X("Giving the bound without a reason (e.g. just 'x < 17.3')", "November 2020 (d): the M1 is for the reason (V must be positive, so 300 − x² > 0).")],
    [R(1, "nov2021", "5(a)"), R(2, "nov2020", "7(d)"), R(2, "specimen", "5(c)")])

add("mod-criticise", "modelling", "Criticising a model's form",
    "Explain why adding a positive constant k to the model C = 12v/5 − 3v²/125 would be unsuitable.",
    "Then v = 0 would give C = k ≠ 0, but a car that is not moving uses no fuel.",
    [["v = 0", "not moving", "0 mph"], ["C = 0", "no fuel", "not zero"]],
    [],
    [R(1, "nov2021", "5(c)")])

add("mod-refine", "modelling", "Refining a model",
    "Suggest how to refine (a) the fuel model for a car that does more miles per gallon; (b) an exponential membership model that should level off at 60 000; (c) T = 25 + ae^{−kt} if the water starts cooling from a lower temperature.",
    "(a) Multiply the whole formula by a constant k > 1, i.e. scale both constants by the same factor. (b) Once m reaches 60 000, keep m constant at 60 000. (c) Decrease a (the initial excess temperature above the room).",
    [["same factor", "multiply", "k > 1"], ["constant", "levels off", "stays at 60 000"], ["decrease a"]],
    [X("Increase both constants (not by the same factor)", "November 2021 special case: B1B0.")],
    [R(1, "nov2021", "5(d)"), R(2, "specimen", "3(d)"), R(2, "jun2018", "6(v)")])

add("mod-test-against-data", "modelling", "Testing a model against data",
    "(a) A straight-line model gives V = 75t + 1925; the actual initial investment was £1900. Does this support the model? (b) A goals model has mean below 3; a team scored 31 goals in 10 matches. Comment.",
    "(a) At t = 0 the model gives £1925, close to the actual £1900, so it broadly supports the model. (b) The data show about 3 goals per match, but the model's mean is below 3 (it underestimates high scores), so the data cast doubt on the model.",
    [["t = 0", "model gives", "1925", "mean"], ["close to", "compare", "less than 3"], ["supports", "casts doubt"]],
    [X("P(X = 3) = 7/25 is too small", "June 2022 'NOT'."),
     X("(7/25)^10 is tiny", "June 2022 'NOT'."),
     X("3 is not the most likely number of goals / the highest probability is 2", "June 2022 'NOT'."),
     X("About 3 goals per match is unlikely under this model (no reason)", "June 2022 'NOT'.")],
    [R(2, "nov2021", "3(b)"), R(1, "jun2022", "11(b)")])

# ---------------------------------------------------------------- proof
add("proof-counterexample", "proof", "Disproof by counter-example",
    "Disprove: 'the sum of two irrational numbers is always irrational'.",
    "Take x = π + 4 and y = 4 − π, both irrational. Then x + y = 8, which is rational, so the statement is false.",
    [["both irrational", "e.g.", "take"], ["which is rational", "is even", "is not prime", "is false for"],
     ["so the statement is false", "disproved", "hence the suggestion is false"]],
    [X("x + y = 8 (with no comment)", "June 2022: must comment that the answer is rational (and so the statement is disproved)."),
     X("31 gives 3² + 1² = 10 (stopping there)", "Specimen: the E1 is for '10 is even and hence the suggestion is false'."),
     X("85 is not prime (no factor shown)", "June 2019 examiners: show the factor, e.g. 85 = 5 × 17.")],
    [R(2, "jun2022", "3"), R(2, "specimen", "6(a)"), R(1, "jun2019", "5(a)"), R(1, "nov2021", "8(a)")])

add("proof-why-counterexample", "proof", "Why one counter-example is enough",
    "Explain why one counter-example disproves a statement, but many examples cannot prove it.",
    "The statement claims something for all cases; one case where it fails shows the 'for all' is false. Any number of cases where it holds leaves the untested cases open, so examples alone never prove it.",
    [["all", "every"], ["one case", "single"], ["fails", "false"], ["examples", "not a proof"]],
    [X("Checking several numbers and concluding it is always true", "June 2019 5(b): 'Numerical examples: no marks'.")],
    [])

add("proof-exhaustion", "proof", "Proof by exhaustion: covering every case",
    "Prove n² + 1 is never a multiple of 4. State how your cases cover all integers.",
    "Every integer is either even, n = 2k, or odd, n = 2k + 1, where k is an integer. (2k)² + 1 = 4k² + 1 and (2k + 1)² + 1 = 4(k² + k) + 2; neither is a multiple of 4. The two cases cover all integers, so n² + 1 is never a multiple of 4.",
    [["k is an integer", "where k is an integer"], ["2k", "2k + 1", "3k + 1", "3k + 2"], ["both cases", "all integers", "every case"]],
    [X("Considering only N = 3k + 1 (or only odd n)", "June 2018 examiners: one case is not a proof."),
     X("Starting from N² = 3p + 1", "June 2018: max M0M1A1A1E0."),
     X("Numerical examples", "June 2019: no marks.")],
    [R(1, "jun2018", "5"), R(1, "jun2019", "5(b)")])

add("proof-divisibility", "proof", "Justifying divisibility",
    "You reach 4k² + 4k + 2. Write the sentence that shows it is not a multiple of 4.",
    "4k² + 4k + 2 = 4(k² + k) + 2, and k² + k is an integer, so it is 2 more than a multiple of 4 and is not a multiple of 4.",
    [["integer"], ["4(k² + k) + 2", "4 × integer + 2", "3(…) + 1", "remainder 2"], ["not a multiple", "cannot be divided"]],
    [X("This is not a multiple of 4", "June 2019: 'Not just this'."),
     X("This is a multiple of 2, not of 4", "June 2019 'Not'."),
     X("3(3k² + 2k) + 1 without saying 3k² + 2k is an integer", "June 2018: the E1 requires stating it is an integer.")],
    [R(1, "jun2018", "5"), R(1, "jun2019", "5(b)"), R(2, "specimen", "6(b)")])

add("proof-conclusion", "proof", "Concluding statement of a proof",
    "Prove that mn + 1 is the square of an even number when m and n are consecutive odd numbers. Write the final line.",
    "mn + 1 = n(n + 2) + 1 = (n + 1)²; n is odd so n + 1 is even, so mn + 1 is the square of an even number.",
    [["so", "hence", "therefore"], ["even number", "restates the claim", "diagonals bisect"]],
    [X("Stopping at (n + 1)²", "November 2021: the last two marks need 'n + 1 is even' and 'this is (even number)²'."),
     X("Stopping once OP = ½OB is shown", "June 2018 7(b): E1 for 'Hence the diagonals of the parallelogram bisect one another'."),
     X("(a − b)²/4 with no '≥ 0' statement", "June 2023 7(a)(ii): must see (a − b)²/4 and ≥ 0, true because (a − b)² ≥ 0.")],
    [R(1, "nov2021", "8(b)"), R(1, "jun2018", "7(b)"), R(1, "jun2023", "7(a)(ii)"), R(2, "specimen", "6(b)")])

add("proof-connectives", "proof", "Implies, implied by, if and only if",
    "Choose ⇒, ⇐ or ⇔: (a) P: x⁵ − 32 = 0 (x real), Q: x = 2. (b) P: ln y < 0, Q: y < 1. (c) P: y = 3x⁵ − 4x² + 12x, Q: dy/dx = 15x⁴ − 8x + 12.",
    "(a) P ⇔ Q: for real x each implies the other (x⁵ − 32 = 0 if and only if x = 2). (b) P ⇒ Q only: ln y < 0 means 0 < y < 1, but y < 1 includes y ≤ 0, where ln y is undefined. (c) P ⇒ Q only: the derivative does not fix the constant of integration.",
    [["⇔", "if and only if"], ["⇒", "implies"], ["converse", "not conversely"]],
    [X("P ⇔ Q for ln y < 0 and y < 1", "June 2018 examiners: commonest error, ignores y ≤ 0."),
     X("Using each symbol once across the three parts", "June 2018 examiners: symbols may repeat."),
     X("P ⇔ Q for a function and its derivative", "Ignores the constant of integration.")],
    [R(2, "jun2018", "3(i)"), R(2, "jun2018", "3(ii)"), R(2, "jun2018", "3(iii)")])

add("proof-factor-theorem", "proof", "Factor theorem conclusion",
    "Show that (2x + 1) is a factor of f(x) = 2x³ − 3x² + 4x + 3.",
    "f(−½) = 2(−⅛) − 3(¼) + 4(−½) + 3 = −¼ − ¾ − 2 + 3 = 0, therefore (2x + 1) is a factor of f(x).",
    [["f(−½) = 0", "f(½) = 0"], ["therefore", "so", "hence"], ["is a factor"]],
    [X("f(−½) = 0 with no conclusion", "June 2025: answer given, so the conclusion must be stated; specimen E1 for 'therefore (2x − 1) is a factor'."),
     X("f(−½) = 0 with no intermediate arithmetic (DR)", "Specimen: an intermediate line of reasoning is required.")],
    [R(2, "jun2025", "4(b)"), R(1, "specimen", "6(a)")])

add("proof-collinear", "proof", "Showing a point lies on a line (collinearity)",
    "OA = a, OC = c and OQ = ¾a + ¼c. Show that Q lies on AC.",
    "AQ = ¾a + ¼c − a = ¼(c − a) = ¼AC, so AQ is a multiple of (parallel to) AC; AQ and AC share the point A, so Q lies on AC.",
    [["multiple of", "parallel", "= ¼AC", "BC = 2AB"], ["common point", "share the point", "A"], ["lies on", "collinear", "straight line"]],
    [X("Q, A, C are collinear (unjustified)", "June 2025: 'may see collinear but must be justified'."),
     X("AQ + QC = AC, so Q is on AC", "June 2025 examiners: a vector sum does not prove collinearity.")],
    [R(1, "jun2023", "2(a)(i)"), R(1, "jun2025", "7(b)"), R(1, "jun2018", "7(b)")])

add("proof-nature-stationary", "proof", "Justifying the nature of a stationary point",
    "y has a stationary point at x = ½ and d²y/dx² = 8 + 2x⁻³. Determine its nature.",
    "At x = ½, d²y/dx² = 24 > 0, so the stationary point is a minimum.",
    [["d²y/dx²"], ["> 0", "< 0", "positive", "negative"], ["minimum", "maximum"]],
    [X("Minimum (with no sign of d²y/dx² stated)", "June 2024 and June 2023: need both the sign statement and the conclusion."),
     X("Setting d²y/dx² = 0 to classify", "June 2024 examiners.")],
    [R(1, "jun2024", "5(b)"), R(1, "jun2023", "6(c)"), R(2, "nov2021", "6(a)")])

# ---------------------------------------------------------------- interpretation
add("int-initial-value", "interpretation", "Meaning of an initial value",
    "Membership is modelled by m = 150e^{2t}. Explain the meaning of 150.",
    "150 is the initial number of members, when the site launched (t = 0).",
    [["initial", "at the start", "when t = 0"], ["members", "membership"]],
    [],
    [R(2, "specimen", "3(b)")])

add("int-long-term-value", "interpretation", "Meaning of a limiting value",
    "Water temperature is modelled by T = 25 + ae^{−kt}. Explain what 25 represents.",
    "25 °C is the temperature the water approaches after a long time: the temperature of the room (ambient temperature).",
    [["room temperature", "ambient", "surroundings", "minimum"], ["approaches", "long time", "tends to"]],
    [X("The initial temperature", "June 2018 'Not'."),
     X("The horizontal asymptote (no context)", "June 2018 examiners: geometric, not in context.")],
    [R(2, "jun2018", "6(ii)")])

add("int-rate-proportional", "interpretation", "Rate of change in an exponential model",
    "State what m = 150e^{2t} implies about the rate of change of m.",
    "dm/dt = 300e^{2t} = 2m: the rate of increase of membership is proportional to (twice) the current membership.",
    [["rate of change", "rate of increase", "dm/dt"], ["proportional to m", "2m"], ["members", "membership"]],
    [X("Membership increases (without proportionality)", "Specimen: the E1 needs the rate as 2m in context.")],
    [R(2, "specimen", "3(a)")])

add("int-parameters", "interpretation", "Interpreting parameters of linear and exponential models",
    "(a) V = 75t + 1925, V in £, t in months: interpret 75. (b) P = ka^t with a = 1.06, t in years: interpret k and a.",
    "(a) The value increases by £75 per month. (b) k is the value of P when t = 0; a = 1.06 means P is multiplied by 1.06 each year (6% growth per year); a < 1 would mean decay.",
    [["per month", "each year", "for every"], ["increase", "multiplied by"], ["when t = 0", "initial"]],
    [],
    [])

add("int-log-graphs", "interpretation", "Straight-line graphs from logarithms",
    "(a) y = pq^x: what straight line do you get and what do the gradient and intercept mean? (b) Q = aP^n: what should be plotted, and how do you find n?",
    "(a) log y = log p + x log q: plotting log y against x gives a straight line with gradient log q and intercept log p. (b) log Q = log a + n log P: plot log Q against log P; it is a straight line Y = mX + c with gradient n.",
    [["log y against x", "log Q against log P"], ["gradient"], ["log q", "n"], ["intercept", "log p", "log a"]],
    [X("Stating 'gradient is n' without saying which log is on which axis", "November 2021: the A1 needs Y = log Q and X = log P made clear.")],
    [R(2, "specimen", "5(a)"), R(1, "nov2021", "7(a)"), R(1, "nov2021", "7(b)")])

add("int-tangent", "interpretation", "Geometric meaning of a repeated root",
    "Substituting y = mx into a circle's equation gives a quadratic; when m = 2 it has a repeated root. Interpret this geometrically.",
    "When m = 2 the quadratic has a repeated root (x = 1), so the line y = 2x meets the circle at exactly one point: it is a tangent.",
    [["repeated root", "discriminant = 0", "only one intersection"], ["tangent"]],
    [X("x = 1 (without noting the root is repeated)", "June 2022 examiners."),
     X("The line meets the circle", "Tangency is the required interpretation.")],
    [R(1, "jun2022", "7(b)")])

add("int-stretch", "interpretation", "Describing a stretch",
    "Describe the single transformation mapping y = 2/(3 + x) onto y = 5/(3 + x).",
    "A stretch, scale factor 5/2, parallel to the y-axis.",
    [["stretch"], ["scale factor 5/2", "factor 5/2", "sf 5/2"], ["parallel to the y-axis", "in the y-direction", "vertically"]],
    [X("Stretch in / on / along / across / up the y-axis", "June 2018 and June 2023: not accepted."),
     X("Scale factor 5/2 units", "Not accepted (2018, 2023)."),
     X("Enlarge by scale factor 5/2 / translate by scale factor", "June 2018: the word 'stretch' is required."),
     X("Two transformations", "June 2018: B0B0."),
     X("In the positive y direction", "Refused in 2018 though allowed in 2023: say 'parallel to the y-axis'.")],
    [R(2, "jun2018", "2(ii)"), R(2, "jun2023", "5(a)")])

add("int-translation-reflection", "interpretation", "Describing a translation or reflection",
    "(a) Describe the single transformation mapping y = x² + 1 onto y = x² − 6x + 8. (b) Describe the transformation from y = f(x) to y = −f(x).",
    "(a) Translation by the vector (3, −2): 3 units in the positive x-direction and 2 units in the negative y-direction. (b) Reflection in the x-axis.",
    [["translation", "translate"], ["vector", "positive x-direction", "parallel to the x-axis"], ["reflection in the x-axis"]],
    [X("Shift / move / transform", "June 2025: not accepted ('translate' is condoned)."),
     X("'To the right' only, or 'down' only", "June 2025: direction must be stated precisely."),
     X("in / on / along / through the axes", "June 2025: not accepted."),
     X("Reflection (no mirror line)", "Specimen: 'must be a complete statement'.")],
    [R(2, "jun2025", "6(b)"), R(2, "specimen", "1(a)(ii)")])

# ---------------------------------------------------------------- mechanics
add("mech-first-law", "mechanics", "Newton's first law and resultant force",
    "A ship is moving due east. The forces from two tugs and the water resistance have a positive resultant in the i (east) direction and zero resultant in the j (north) direction. Explain why the ship keeps moving due east.",
    "A body stays at rest or keeps a constant velocity unless a resultant force acts. The resultant has zero j-component, so there is no north–south acceleration; its i-component is positive, so the ship keeps moving east.",
    [["resultant force"], ["zero", "no resultant"], ["j-direction", "north", "south"], ["positive", "east"]],
    [X("Mentioning only the i-component", "Specimen: one E1 for each direction.")],
    [R(2, "specimen", "11(a)")])

add("mech-second-law", "mechanics", "Newton's second law for one body",
    "A lift car of mass 55 kg carries a crate of mass 830 kg; the cable tension is 9500 N and the lift accelerates upwards. State the equation of motion for the crate alone.",
    "For the crate: resultant force = mass × acceleration, with every force on the crate and its mass, e.g. R − 830g = 830a.",
    [["F = ma", "resultant force"], ["for the crate", "each particle", "for P"], ["mass", "weight mg"]],
    [X("Using weight where mass is needed (or mass where weight is needed)", "November 2020: N2L must use weight and mass correctly."),
     X("Missing a force or including a force acting on another body", "November 2020: correct number of terms needed for M1.")],
    [R(2, "nov2020", "9(c)")])

add("mech-third-law", "mechanics", "Newton's third law",
    "State Newton's third law and apply it to a crate resting on the floor of a lift.",
    "Every action has an equal and opposite reaction: the force of the crate on the floor equals in magnitude, and is opposite in direction to, the force of the floor on the crate. The two forces act on different bodies.",
    [["equal"], ["opposite"], ["different bodies", "on the floor", "on the crate"]],
    [],
    [])

add("mech-equilibrium", "mechanics", "Equilibrium",
    "(a) Forces F1, F2 and F3 keep a particle in equilibrium; state the equation. (b) Block B stays at rest on a rough surface with string tensions 3g and 2g. Find the friction, with justification.",
    "(a) The resultant is zero: F1 + F2 + F3 = 0, so the i- and j-components each sum to zero. (b) For B to stay in equilibrium the friction must balance the difference of the tensions: F = 3g − 2g = g N.",
    [["resultant is zero", "= 0", "sum to zero"], ["equilibrium"], ["tension", "3g − 2g"]],
    [X("F = g (no justification)", "June 2025 (e): must mention the tensions in both strings or the weights of the other masses."),
     X("Using F = μR for friction at rest", "June 2025 (d) 'do not allow F = μR'.")],
    [R(2, "jun2024", "9(a)"), R(2, "nov2020", "8"), R(2, "jun2025", "11(e)")])

add("mech-instantaneous-rest", "mechanics", "Instantaneously at rest",
    "v = 2t² − 5t − 3. State the time when P is instantaneously at rest.",
    "Instantaneously at rest means v = 0: (2t + 1)(t − 3) = 0, so t = 3; t = −½ is rejected because t ≥ 0.",
    [["v = 0"], ["reject", "t ≥ 0", "t cannot be negative"]],
    [X("t = 3 or t = −½ (negative root left in)", "November 2020: −½ 'must be rejected'; November 2021: 'must see explicit rejection of negative value'."),
     X("Setting a = 0", "That gives maximum or minimum velocity, not rest.")],
    [R(2, "nov2020", "10(b)"), R(2, "jun2023", "10(b)"), R(2, "nov2021", "12")])

add("mech-max-velocity", "mechanics", "Maximum velocity",
    "P reaches its maximum velocity at time T. State the acceleration then, and how you find T.",
    "At maximum velocity the acceleration is zero: set dv/dt = 0 and solve, then justify the root (e.g. from the sketch T > 3, so T = 6, not 4/3).",
    [["a = 0", "dv/dt = 0", "acceleration is zero"], ["reason", "from the sketch", "reject"]],
    [X("T = 6 with no reason for rejecting 4/3", "June 2022 (b): the A1 needs a reason.")],
    [R(2, "jun2022", "11(a)"), R(2, "jun2022", "11(b)"), R(2, "nov2021", "12")])

add("mech-max-displacement", "mechanics", "Greatest displacement and return to start",
    "s = 9t² − 1.5t³ for a boomerang thrown from O. Interpret s = 0 at t = 6, and state when it is furthest from O.",
    "s = 0 at t = 6 means the boomerang is back at O (she catches it). It is furthest from O when v = 0 (it stops moving away): v = 18t − 4.5t² = 0 gives t = 4, s = 48 m.",
    [["s = 0", "back at O", "returns"], ["v = 0"], ["furthest", "greatest distance"]],
    [],
    [R(2, "specimen", "10(a)"), R(2, "specimen", "10(b)")])

add("mech-distance-displacement", "mechanics", "Distance travelled versus displacement",
    "v changes sign at t = 1.5. Explain how to find the total distance travelled from t = 0 to t = 3.",
    "Displacement is the signed area under the v–t graph; distance adds magnitudes. Split the integral at t = 1.5, where v = 0 and the direction changes, and add the absolute values: 45/8 + 9/8 = 6.75 m.",
    [["v = 0", "changes direction"], ["separate", "split", "two integrals"], ["magnitude", "add"]],
    [X("Integrating from 0 to 3 in one go", "That gives the displacement, not the distance (June 2023, June 2022 schemes mark the two integrals separately)."),
     X("Distance > displacement without numbers", "Specimen 9(b): 'must see relevant comparison'.")],
    [R(2, "specimen", "9(b)"), R(2, "jun2023", "10(c)"), R(2, "jun2022", "11(c)")])

note = ("Statements and wording drill for OCR AS Level Mathematics A (H230). Each item is a written statement "
        "where the exact wording decides the mark. The student reads 'prompt' and writes an answer from memory; "
        "it is then checked against 'keys' (each inner list is one required idea, and any one of its alternatives "
        "satisfies it) and against 'refused' (wordings the mark schemes refuse or penalise, with the reason). "
        "'model' is a full-mark answer, paraphrased from the schemes. 'ms_refs' lists the exam parts where the mark "
        "scheme marks this specific statement; each was checked by hand against the scheme text. Items never "
        "asked directly in the papers have empty ms_refs. 'why' cites the scheme (or, where marked, the examiners' "
        "report) behind each refused wording.")

json.dump({"note": note, "items": items}, open("/home/user/aslevelmathspastpapers/data/statements.json", "w"),
          ensure_ascii=False, indent=1)
print(len(items))
