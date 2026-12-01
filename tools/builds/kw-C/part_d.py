from common import E, ML, P, L, RC

ITEMS = []

# ---------------------------------------------------------------- S-sampling-terms
ITEMS.append({
 "id": "S-sampling-terms", "name": "Population and sample vocabulary",
 "premises": [
  P("Population: the whole set of people or items about which we want to draw conclusions.", "definition"),
  P("Census: data collected from every member of the population.", "definition"),
  P("Sample: a subset of the population from which data are actually collected.", "definition"),
  P("Sampling unit: one member that can be chosen; sampling frame: the list of all sampling units from which the sample is drawn (ideally the whole population).", "definition"),
  P("Statistic vs parameter: a sample proportion (or mean) is a statistic calculated from data; the population proportion is a parameter, usually unknown.", "definition"),
  P("Informal inference: a sample statistic is used as an estimate of the population parameter; the conclusion is only as good as how representative the sample is.", "established result")
 ],
 "concrete_case": "A school has 820 students. The head wants to know what proportion would join a new club. Population: all 820 students. A census would ask all 820. Instead a random sample of 40 is asked; 14 say yes. Sample proportion 14/40 = 0.35. Informal inference: about 35% of the school, roughly 0.35 × 820 ≈ 287 students, might join. Applying 0.35 to all UK students would be a different population: this school may not represent the UK (location, age range, existing clubs) (P1 June 2018 9(ii)).",
 "derivation": [
  "Why sample at all: a census is costly, slow, sometimes impossible (testing destroys items, or the population is very large or unbounded).",
  "What a sample buys: an estimate of a parameter, with some uncertainty, at much lower cost.",
  "Why the frame matters: anyone not on the frame can never be selected, so if the frame misses a group, the sample misses it however randomly you choose.",
  "Representativeness: conclusions extend only to the population the sample was drawn from. A sample from one school informs about that school, not about the UK.",
  "Language: 'population' in statistics need not be people (all bulbs made in a day; all days in a year)."
 ],
 "statement": "Population (everything of interest) ⊇ sampling frame (the list) ⊇ sample (those measured); a census measures the whole population. Sample statistics estimate population parameters only for the population sampled.",
 "beyond_as": [
  "⚠ The size of the uncertainty in an estimate (standard error, confidence intervals) is beyond AS; the hypothesis test is the AS tool for formal inference.",
  "⚠ A larger sample reduces random variation but does not remove bias from a poor frame or method."
 ],
 "history": "The UK has held a full census every ten years since 1801 (except 1941); the 2001 and 2011 England and Wales censuses are the source of OCR's Large Data Set.",
 "uses": [
  "Using a sampling frame with random numbers (template sampling-methods, P1 specimen 8(b))",
  "Judging whether a sample's results extend to a wider population (template sampling-methods, P1 June 2018 9(ii))",
  "Defining p as a population proportion in hypothesis tests (template ht-binomial-test)"
 ],
 "working": {
  "what_examiners_expect": [
   "Answer yes/no first, then give a contextual reason why the sample may not represent the stated population.",
   "Name the group that the sample would miss or over-represent.",
   "Use the vocabulary precisely: 'population of all UK students', 'sample from one school'."
  ],
  "mark_lines": [
   ML("'No: students at one school may not be representative of all UK students, e.g. local tastes differ'", "E1", "Decision with a reason why the sample is unrepresentative.", 1, "jun2018", "9(ii)"),
   ML("Members numbered from the list (frame), random numbers 156, 248, 73, 181 selected", "B1 B1", "Selection from the numbered frame; invalid numbers skipped.", 1, "specimen", "8(b)")
  ],
  "accepted_alternatives": ["Any specific, plausible reason the school differs from the UK population."],
  "refused": ["'Not representative of the UK' with no reason (June 2018 9(ii))."],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A school of 820 students keeps an alphabetical list of all students. A random sample of 40 is asked whether they would join a chess club; 14 say yes. (a) State the population and the sampling frame. (b) Estimate the number of students in the school who would join. (c) A newspaper uses these results to claim that 35% of all UK students would join a chess club. Comment.",
  "lines": [
   L("Population: all 820 students at the school", "B1", "The whole group of interest."),
   L("Sampling frame: the alphabetical list of all students", "B1", "The list from which the sample is drawn."),
   L("Sample proportion 14/40 = 0.35; estimate 0.35 × 820 = 287 students", "B1", "Informal inference from statistic to population."),
   L("The claim is not justified: the sample comes only from this school, whose students may differ from UK students (e.g. it may already have a strong chess culture)", "E1", "Decision plus a contextual reason.")
  ],
  "answer": "Population: the 820 students; frame: the list; estimate about 287; the UK claim extends results beyond the population sampled."
 },
 "traps": [
  "Confusing sample and population (e.g. defining p as the sample proportion in a test).",
  "Assuming a big sample is automatically representative.",
  "Generic 'not representative' without saying why."
 ],
 "reasoning_checks": [
  RC("Why is a census impossible for 'the lifetime of all light bulbs made by a factory this year'?", "Measuring lifetime destroys the bulb (and the year's output is not all available); you must sample."),
  RC("A survey's frame is the list of people with landline phones. Who is systematically missed and why does random selection not fix it?", "People without landlines (often younger people); they are not on the frame, so no random choice from the frame can reach them."),
  RC("In a hypothesis test about a school, is p the proportion in the sample of 50 or in the whole school? Why does it matter?", "The whole school: hypotheses are about the unknown population parameter; the sample proportion is known and needs no test.")
 ]
})

# ---------------------------------------------------------------- S-sampling-methods
ITEMS.append({
 "id": "S-sampling-methods", "name": "Sampling methods and their critique",
 "premises": [
  P("Simple random sampling: every possible sample of size n is equally likely (needs a frame).", "definition"),
  P("Systematic: every kth member from a list after a random start (k = N/n).", "definition"),
  P("Stratified: the population is split into non-overlapping groups (strata) and a random sample taken from each, in proportion to stratum size.", "definition"),
  P("Quota: the interviewer fills a fixed number from each group, choosing people non-randomly.", "definition"),
  P("Opportunity (convenience): whoever is available at the time and place.", "definition"),
  P("Cluster: the population is split into groups (e.g. schools, streets); some groups are chosen at random and members within them are sampled.", "definition"),
  P("A method is biased if it systematically over- or under-represents part of the population. Mark schemes need the specific group affected, in context; 'not random' alone scores nothing.", "mark-scheme rule")
 ],
 "concrete_case": "Survey of lunch satisfaction at a college. Opportunity method: interview the first 50 students through the main gate at 8:30 on Monday. Who is missed: students using other entrances (perhaps from a different area or year group), and students who arrive later (perhaps those with later lessons). If those groups differ in their views of lunch, the sample proportion will be biased. That is exactly the two-reason answer credited in P1 June 2024 13(a).",
 "derivation": [
  "Random selection protects against selection bias because no human choice decides who is included; every member has a known, equal chance.",
  "Stratification guarantees each subgroup is represented in proportion; if subgroups differ (year groups, regions), this reduces variation and avoids an unlucky unbalanced sample.",
  "Systematic sampling is easy but can align with a pattern in the list (e.g. every 10th house is a corner house).",
  "Quota and opportunity samples are quick and cheap, but the interviewer's choices and who happens to be available create bias.",
  "Cluster sampling is cheaper when the population is spread out, but members within a cluster tend to be similar, so it can be less representative.",
  "Critique recipe: name the method, say who is likely to be under/over-represented, and why that group's answers might differ."
 ],
 "statement": "Random methods (simple random, systematic with random start, stratified, cluster) reduce selection bias; non-random methods (opportunity, quota) are quicker but risk bias. Any critique must name the affected group in context.",
 "beyond_as": [
  "⚠ Even a random sample can be unrepresentative by chance; and non-response (people refusing) can bias any method.",
  "⚠ Proportional stratified sampling needs stratum sizes; in practice rounding means sample sizes are approximately proportional.",
  "⚠ You won't be asked to carry out stratified sampling (spec 2.01d: candidates critique it but are not required to carry it out); knowing the proportional idea for a comment is fine."
 ],
 "history": "In 1936 the Literary Digest mailed 10 million ballots (drawn largely from telephone directories and car registrations) and, from about 2.4 million replies, predicted that Landon would beat Roosevelt; Roosevelt won by a landslide. A much smaller quota sample by George Gallup predicted correctly. Jerzy Neyman's 1934 paper set out the theory of stratified random sampling.",
 "uses": [
  "Explaining bias in a sampling method (template sampling-methods)",
  "Advantages of stratified sampling (template sampling-methods, P1 June 2018 9(i))",
  "Why sampling choices undermine a binomial model or a test conclusion (template binomial-model-validity)"
 ],
 "working": {
  "what_examiners_expect": [
   "Give the specific reason in context (which people, which time or place).",
   "When asked for two reasons, make them genuinely different (place vs time).",
   "For stratified: 'ensures each year group is represented in proportion to its size'.",
   "Avoid generic phrases: 'not random', 'more accurate', 'more representative', 'too small'."
  ],
  "mark_lines": [
   ML("'Members at one meeting may be a particular type; those absent cannot be chosen'", "B1", "Valid contextual reason for bias.", 1, "specimen", "8(a)"),
   ML("'Stratified ensures each year group is represented in proportion'", "E1", "Mentions categories/proportions.", 1, "jun2018", "9(i)"),
   ML("'Only one entrance is used' and 'only early arrivals on one morning'", "B1 B1", "Two distinct reasons.", 1, "jun2024", "13(a)"),
   ML("'The last day of term may be untypical'", "B1", "Specific to the day sampled.", 1, "jun2025", "12(c)"),
   ML("'Friday/Saturday shoppers may be more likely to use the coffee shop, so p not constant; friends visit together, so not independent'", "B1", "Contextual reason linked to the model.", 1, "jun2022", "9(c)"),
   ML("'Kareem's numbers share digits, so they are not independent'", "B1", "Method not random, with reason.", 1, "nov2021", "10(c)(i)"),
   ML("'Yes: Saturday parkers (shoppers) may not be typical' (or 'No: car colour is independent of the day')", "B1", "Clear decision with contextual reason.", 1, "jun2026", "11(b)(ii)")
  ],
  "accepted_alternatives": [
   "Either decision when the reason is sound (June 2026 11(b)(ii)).",
   "BOD-type answers like 'a particular year group might prefer one gate' (June 2024 13(a))."
  ],
  "refused": [
   "'Sample is not random' alone (specimen 8(a)).",
   "'Wider variety of results', 'more representative' alone (June 2018 9(i)).",
   "'Not whole population', 'sample too small' (June 2024 13(a)).",
   "'More people in town on Friday and Saturday' (June 2022 9(c)).",
   "'Yes because it's Saturday' (June 2026 11(b)(ii))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A college has 800 students: Year 1 200, Year 2 160, Year 3 160, Year 4 120, Year 5 160. A stratified sample of 40 is to be taken by year. (a) Give one advantage of this over a simple random sample. (b) Instead, a student asks the first 40 people in the library at lunchtime. Give two distinct reasons why this may be biased.",
  "lines": [
   L("It guarantees every year group is represented in proportion to its size", "E1", "Specific advantage referring to year groups: this is the examinable answer."),
   L("(Side illustration, not required at AS: you will only describe or critique stratified sampling. 'In proportion' means 40/800 = 1/20 of each year: 10, 8, 8, 6, 8.)", "—", "Shows what 'in proportion' means; spec 2.01d does not ask you to carry it out."),
   L("Only students who use the library are included; they may study more than others", "B1", "Place: a group systematically excluded, with why it matters."),
   L("Only students free at lunchtime on that day are included; e.g. those with lunchtime activities are missed", "B1", "Time: a second, different reason.")
  ],
  "answer": "Every year group is represented in proportion to its size; library-only and lunchtime-only selection may bias the sample."
 },
 "traps": [
  "Generic criticisms ('not random', 'too small').",
  "Two reasons that are really the same point.",
  "Confusing stratified (random within groups) with quota (non-random within groups).",
  "Confusing cluster (sample whole groups) with stratified (sample from every group)."
 ],
 "reasoning_checks": [
  RC("A town is split into 50 streets; 5 streets are chosen at random and everyone on them is surveyed. Name the method and give one weakness.", "Cluster sampling; people on the same street tend to be similar (income, age), so 5 streets may not represent the whole town."),
  RC("Why is quota sampling not random even though it fixes the number from each group?", "Within each group the interviewer chooses whom to ask, so not every member has a known equal chance; their choices can be biased."),
  RC("Every 10th name is taken from an alphabetical register starting at a random number from 1 to 10. Is each student equally likely to be chosen? Is every sample of the same size equally likely?", "Each student has probability 1/10, yes. But only 10 different samples are possible, so not every sample of that size is equally likely: it is not simple random.")
 ]
})

# ---------------------------------------------------------------- S-binomial-conditions
ITEMS.append({
 "id": "S-binomial-conditions", "name": "Conditions for a binomial model",
 "premises": [
  P("B(n, p) requires: a fixed number n of trials; each trial has two outcomes (success/failure); the trials are independent; the probability of success p is the same for every trial.", "definition"),
  P("Independence (of trials): the outcome of one trial does not change the probability of the outcome of another.", "definition"),
  P("Sampling without replacement from a finite population changes the composition after each choice, so strictly the probability changes and trials are not independent; when the population is large compared with the sample, the change is negligible.", "established result"),
  P("Mark schemes want the condition stated IN CONTEXT; 'independent trials' or 'fixed number of trials' with no context scores 0, and the phrase 'the probability is independent' is refused (P1 June 2018 11(i), June 2019 11(a)).", "mark-scheme rule")
 ],
 "concrete_case": "A gift is put in some cereal packets. X = number of packets with a gift among 20 bought. Binomial needs: whether one packet has a gift does not affect whether another does (independence), and every packet has the same chance of a gift (constant p). If gifts were packed so that each box of 20 has exactly 5 gifts, then packets in the same box are not independent: knowing 5 gifts have already appeared means the rest have none. That is the reason credited in P1 Nov 2020 10(b).",
 "derivation": [
  "Where the conditions come from: the formula P(X = x) = ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ multiplied probabilities along a sequence (needs independence) and used the same p in every factor (needs constant p) (see F-binomial-dist).",
  "So if either fails, the formula's probabilities are wrong, and so is any test based on it.",
  "Without replacement: from 1000 students of whom 300 say yes, P(first yes) = 300/1000 = 0.3; given the first said yes, P(second yes) = 299/999 = 0.2993. Strictly different, practically the same. From a class of 20 with 6 yes, it changes from 0.3 to 5/19 = 0.263, a real change.",
  "Typical contextual threats: people in groups (friends answer alike: not independent); sampling on an unusual day or place (p for those sampled differs from the population p); items from the same batch (correlated defects).",
  "How to write it: '[whether one X happens] is independent of [whether another X happens]' or 'the probability that [a person does X] is the same for every [person]'."
 ],
 "statement": "Binomial conditions in context: fixed n; two outcomes; outcomes independent of each other; same probability for every trial. Sampling without replacement breaks independence strictly, but negligibly if the population is large.",
 "beyond_as": [
  "⚠ The exact model for sampling without replacement is the hypergeometric distribution (beyond A level); the binomial is its approximation for large populations.",
  "⚠ 'Two outcomes' and 'fixed n' are rarely what fails in practice; mark schemes want independence or constant probability."
 ],
 "history": None,
 "uses": [
  "Stating an assumption in context (template binomial-model-validity)",
  "Judging whether a sampling method invalidates the model (templates binomial-model-validity, sampling-methods)",
  "Commenting on the validity of a test conclusion (template ht-binomial-test)"
 ],
 "working": {
  "what_examiners_expect": [
   "One condition, in the words of the context, using the correct grammar: outcomes are independent; the probability is constant.",
   "For 'does sampling without replacement matter?': say yes or no clearly, then the reason (probability changes / large population so nearly constant).",
   "For a sampling choice: explain HOW it makes p not constant or outcomes not independent, in context."
  ],
  "mark_lines": [
   ML("'The probability of seeing a kingfisher is the same on each day' or 'whether one sees a kingfisher on one day is independent of other days'", "B1", "Constant probability or independence, in context.", 1, "jun2018", "11(i)"),
   ML("'Each patient has the same probability of side effects' or 'patients' side effects are independent'", "B1", "In context; 'probability is independent' refused.", 1, "jun2019", "11(a)"),
   ML("'Patients from one hospital may not be independent or representative, so the model may not be valid'", "B1", "Must comment on the appropriateness of the model.", 1, "specimen", "12(b)"),
   ML("'Gifts are not independent between packets in a box' / 'probability differs between boxes'", "B1", "Failure of independence or constant p in context.", 1, "nov2020", "10(b)"),
   ML("'Without replacement the probability changes as students are chosen, so trials are not independent'", "B1", "Must be in context.", 1, "jun2023", "11(c)(ii)"),
   ML("'Yes, responses not independent' or 'No, the school is large so p is nearly constant'", "B1", "A valid argument either way.", 1, "jun2024", "13(c)"),
   ML("'Friends shop together, so choices are not independent'", "B1", "Contextual reason, not just 'not independent'.", 1, "jun2022", "9(c)")
  ],
  "accepted_alternatives": [
   "'Gifts not distributed randomly' (Nov 2020 10(b)).",
   "'Random sample' as the assumption (June 2019 11(a))."
  ],
  "refused": [
   "'Repeated trials', 'two outcomes', 'fixed number of trials' (June 2018 11(i) examiners' report).",
   "'The probability of side effects is independent' (June 2019 11(a)).",
   "'Might pick the same student again' (June 2023 11(c)(ii)).",
   "'Number of gifts per box not constant' (Nov 2020 10(b)).",
   "Just 'not independent' or 'not random' with no context (June 2022 9(c))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. An inspector takes 25 bolts from a batch of 2000 without replacement and counts the number X that are faulty. (a) State two conditions, in context, for X to be modelled by a binomial distribution. (b) Explain whether sampling without replacement invalidates the model. (c) The 25 bolts all come from the end of the production run, when the machine is hottest. Explain how this might affect the model's validity.",
  "lines": [
   L("Whether one bolt is faulty is independent of whether any other bolt is faulty", "B1", "Independence, in context."),
   L("Each bolt has the same probability of being faulty", "B1", "Constant probability, in context."),
   L("Strictly yes: removing a bolt changes the proportion of faulty bolts left, so the probability changes slightly", "B1", "The principle."),
   L("but with 2000 bolts and only 25 taken the change is negligible, so the binomial model is still reasonable", "—", "Judgement using the population size."),
   L("Bolts made when the machine is hot may be more (or less) likely to be faulty, so p for these bolts may differ from the batch's p (not representative), and faults may come in runs (not independent)", "B1", "Contextual effect on constant p or independence.")
  ],
  "answer": "Independence and constant probability in context; without replacement barely matters for 25 out of 2000; sampling only hot-machine bolts may change p and create dependence."
 },
 "traps": [
  "Listing textbook conditions without context.",
  "Saying 'the probability is independent' (probabilities are constant; outcomes are independent).",
  "Saying sampling without replacement 'means you might pick the same one' (it means you cannot).",
  "Giving no clear yes/no when asked whether you agree."
 ],
 "reasoning_checks": [
  RC("A class of 20 has 6 left-handed students. Two students are chosen without replacement. Compare P(second is left-handed | first is) with P(first is). What does this say about independence?", "6/20 = 0.3 versus 5/19 = 0.263: noticeably different, so the outcomes are not independent; a binomial model would be poor for a small population."),
  RC("Why does 'the number of sixes in 10 rolls of a fair dice' satisfy the binomial conditions, while 'the number of rolls until the first six' does not?", "The first has a fixed n = 10 trials. The second has no fixed number of trials (it is geometric)."),
  RC("A survey asks 50 people from 10 households (5 per household) whether they recycle. Which condition is most at risk and why?", "Independence: people in the same household tend to recycle (or not) together.")
 ]
})

# ---------------------------------------------------------------- S-hypothesis-language
ITEMS.append({
 "id": "S-hypothesis-language", "name": "Hypothesis test language",
 "premises": [
  P("Hypotheses are statements about a population parameter p, never about X, the sample or the observed proportion.", "definition"),
  P("H₀ contains '=' with a specific value; H₁ contains '<', '>' or '≠' according to the claim being investigated ('increased' >, 'decreased' <, 'changed/different' ≠).", "convention"),
  P("p must be defined in context as the population proportion (or probability for a randomly chosen member).", "mark-scheme rule"),
  P("The decision is about H₀ ('reject H₀' / 'do not reject H₀'); the conclusion is about the claim, in context, with non-definite wording ('there is (in)sufficient evidence to suggest…').", "mark-scheme rule"),
  P("Significance level α: the probability of rejecting H₀ when it is true; the p-value is compared with α (α/2 per tail if two-tailed).", "definition")
 ],
 "concrete_case": "A council claims 40% of residents recycle glass. A campaigner thinks the figure is different. In a sample of 50, 13 recycle. H₀: p = 0.4, H₁: p ≠ 0.4, where p is the proportion of all residents of the town who recycle glass. Under H₀, X ~ B(50, 0.4); P(X ≤ 13) = 0.0280. Two-tailed at 5%: compare with 0.025. 0.0280 > 0.025, so do not reject H₀. Conclusion: 'There is insufficient evidence at the 5% level to suggest that the proportion of residents who recycle glass is different from 0.4.' A one-tailed reader comparing with 0.05 would have reached the opposite decision: the language of H₁ decides the comparison.",
 "derivation": [
  "Why p, not X: X is a random count from one sample; we already know its value. The unknown we want to learn about is the population proportion.",
  "Why define p: 'p = 0.4' is meaningless unless we know proportion of what, in which population.",
  "Why non-definite: the test controls the probability of wrongly rejecting H₀ (at most α), but it cannot make it zero. So 'evidence suggests' is the honest statement; 'proves' would claim certainty that the method cannot deliver.",
  "Why not 'accept H₀': not rejecting means the data are consistent with H₀, not that H₀ is true (many other values of p would also be consistent).",
  "Why decide about H₀, not H₁: the probability calculation assumes H₀; the test asks whether the data are surprising under H₀."
 ],
 "statement": "H₀: p = p₀, H₁: p < / > / ≠ p₀, where p is the proportion of [population] who [property]. Decision: reject / do not reject H₀. Conclusion: 'There is (in)sufficient evidence (at the α% level) to suggest that the proportion of [population] who [property] is [less than / greater than / different from] p₀.'",
 "beyond_as": [
  "⚠ OCR sometimes condones 'accept H₀' or 'accept H₁' in schemes; it is statistically misleading and other schemes refuse 'reject H₁'. Use 'reject H₀' / 'do not reject H₀' only.",
  "⚠ A significant result is not necessarily an important one: with huge samples, tiny differences become significant."
 ],
 "history": "The terms 'null hypothesis' (Fisher, 1935, The Design of Experiments) and 'alternative hypothesis' (Neyman and Pearson, 1933) come from two rival schools whose ideas the standard procedure combines.",
 "uses": [
  "Writing hypotheses with p defined (template ht-binomial-test)",
  "Writing the decision and contextual conclusion (template ht-binomial-test)",
  "Explaining what a significance level or p-value means (P1 June 2023 11(a))"
 ],
 "working": {
  "what_examiners_expect": [
   "Letter p, value as a decimal or fraction (not %), direction matching the claim.",
   "'Where p is the proportion of …' after the hypotheses.",
   "Decision about H₀ only.",
   "Conclusion naming the population and property, non-definite, matching the direction of H₁."
  ],
  "mark_lines": [
   ML("H₀: p = 1/6, H₁: p < 1/6, where p is the probability that the dice shows 2", "B1 B1", "One error (undefined p, two-tail, wrong direction) gives B1B0.", 1, "nov2021", "12(b)"),
   ML("H₀: p = 1/3, H₁: p > 1/3", "B1 B1", "Direction from 'increased'.", 1, "jun2025", "12(a)"),
   ML("H₀: p = 0.2 with p defined, H₁: p < 0.2", "B1 B1", "p as a percentage refused; two-tailed H₁ B0.", 1, "jun2018", "12"),
   ML("'Insufficient evidence to reject H₀'", "M1", "Decision; 'reject H₁' condoned here only.", 1, "jun2019", "11(b)"),
   ML("Conclusion in context, not definite", "A1", "'Proportion has changed' refused for a one-tailed test.", 1, "jun2022", "9(b)"),
   ML("'Need P(X ≥ 50), not P(X = 50)'", "B1", "The p-value is the probability of a result at least as extreme.", 1, "jun2023", "11(a)"),
   ML("H₁: p ≠ 0.2 with p defined; compare with 0.025", "B1 A1FT", "Two-tailed claim.", 1, "jun2026", "11(b)(i)")
  ],
  "accepted_alternatives": [
   "0.167 or 0.17 for 1/6 (Nov 2021 12(b)).",
   "'Possibility' or 'proportion' (June 2018 12).",
   "'Sufficient evidence to support Dev's claim' (June 2024 13(b))."
  ],
  "refused": [
   "H₀ = 0.2, H₀: X = 0.3, hypotheses in words only.",
   "p as the sample proportion.",
   "'Reject H₁' (June 2025, June 2026); 'do not reject H₁' (June 2024).",
   "'Not significantly greater' (June 2019 11(b)).",
   "Definite conclusions; conclusions about the number rather than proportion (June 2025 12(b))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A council claims that 40% of residents recycle glass. A campaigner believes the proportion is different. In a random sample of 50 residents, 13 recycle glass. Test at the 5% level.",
  "lines": [
   L("H₀: p = 0.4, H₁: p ≠ 0.4, where p is the proportion of all residents of the town who recycle glass", "B1 B1", "Two-tailed because 'different'; p defined."),
   L("Under H₀, X ~ B(50, 0.4); x = 13", "M1", "Model and observed value."),
   L("P(X ≤ 13) = 0.0280", "A1", "13 is below the mean 20, so the lower tail."),
   L("0.0280 > 0.025", "A1", "Compare with half of 5%."),
   L("Do not reject H₀", "M1", "Decision about H₀."),
   L("There is insufficient evidence at the 5% level to suggest that the proportion of residents who recycle glass is different from 0.4.", "A1", "Context, non-definite, matches H₁.")
  ],
  "answer": "0.0280 > 0.025: do not reject H₀; insufficient evidence that the proportion differs from 40%."
 },
 "traps": [
  "Comparing with 0.05 in a two-tailed test.",
  "'Accept H₀' / 'H₀ is true' / 'the proportion is 0.4'.",
  "'Reject H₁'.",
  "Writing hypotheses about the sample.",
  "Conclusion direction not matching H₁ (e.g. 'has decreased' for a ≠ test)."
 ],
 "reasoning_checks": [
  RC("Why is 'the proportion is 0.4' an incorrect conclusion after not rejecting H₀?", "The data are consistent with 0.4 but also with many nearby values (e.g. 0.35); failing to find evidence against H₀ is not evidence that it is exactly true."),
  RC("A claim says 'at least 30% of students like the canteen'. A manager suspects fewer. Write the hypotheses.", "H₀: p = 0.3, H₁: p < 0.3, where p is the proportion of all students who like the canteen (H₀ uses the boundary value 0.3)."),
  RC("What exactly is the probability that a 5% test rejects H₀ when H₀ is true, for a binomial test with actual significance level 3.7%?", "3.7%: the probability, under H₀, of the observed value falling in the critical region.")
 ]
})

# ---------------------------------------------------------------- S-correlation
ITEMS.append({
 "id": "S-correlation", "name": "Correlation and association",
 "premises": [
  P("Bivariate data: pairs of values (x, y) measured on the same individuals or places.", "definition"),
  P("Positive correlation: larger x tends to go with larger y; negative: larger x tends to go with smaller y; no correlation: no linear tendency. Strength describes how close the points are to a straight line.", "definition"),
  P("Correlation describes association only. A causal link needs extra reasoning or a controlled experiment; a third (confounding) variable can cause both.", "established result"),
  P("Interpolation (predicting within the range of the data) is more reliable than extrapolation (outside it), because the pattern is only observed inside the range.", "established result"),
  P("An outlier from the pattern can strongly affect the apparent correlation; sub-groups can show different relationships.", "established result"),
  P("Mark schemes require the relationship described in context and, when asked, a third factor (not a causal mechanism) for 'not causation' questions (P1 June 2025 9(b)).", "mark-scheme rule")
 ],
 "concrete_case": "Ten students: weekly hours gaming vs test mark. Nine points slope downward (more gaming, lower marks), one student gamed 20 hours and scored 80. Description: negative correlation: students who game more tend to score lower, except for one student who does not fit the pattern. Does gaming cause low marks? Not shown: a third factor, such as how organised a student is, could both reduce gaming and raise marks. The mark scheme for June 2025 9(b) rewards exactly that 'third factor' answer and refuses 'gaming leaves less time to revise'.",
 "derivation": [
  "Describing: direction (positive/negative), strength (strong/weak), form (linear?), unusual points, sub-groups; each in terms of the two variables.",
  "Why correlation ≠ causation: if Z affects both X and Y, X and Y move together even if neither affects the other. Example: across LAs the proportion aged over 60 and the proportion aged 0–4 are negatively correlated, not because older residents prevent births, but because the type of area (coastal and rural areas attract retirees; cities attract young families) affects both: the type of area is the third factor.",
  "Same individuals over time: when y is the number of 18–19-year-olds in 2011 and x the number of 8–9-year-olds in 2001 in the same LA, they are largely the same people, so x does largely determine y (P1 Nov 2021 11(b)(ii)).",
  "Sub-populations: different types of LA (metropolitan vs rural) can show different relationships; combining them can hide or create a correlation (specimen 11(b)).",
  "Extrapolation risk: a linear pattern observed for x between 2 and 10 may not continue at x = 30."
 ],
 "statement": "Describe correlation by direction and strength in context; note outliers and sub-groups; correlation does not by itself imply causation (consider a third factor); trust interpolation more than extrapolation.",
 "beyond_as": [
  "⚠ The product moment correlation coefficient r and hypothesis tests for correlation are A level Year 2; AS describes correlation informally.",
  "⚠ Zero correlation means no LINEAR relationship; there could still be a strong curved relationship."
 ],
 "history": "Francis Galton introduced 'co-relation' (1888) while studying heredity; Karl Pearson gave the correlation coefficient its modern form (1896). G. Udny Yule warned about 'nonsense correlations' between time series in 1926.",
 "uses": [
  "Describe correlation in context and note outliers (template scatter-correlation)",
  "Suggest a contextual or third-factor reason (template scatter-correlation)",
  "LDS scatters: sub-groups, cohorts (templates lds-age-cohort-projection, lds-table-claims)",
  "Outlier relative to a bivariate pattern (template outliers-check)"
 ],
 "working": {
  "what_examiners_expect": [
   "Name both variables: 'students who study more hours tend to earn less'.",
   "When asked for two comments, make them distinct (direction; an outlier / small sample / strength).",
   "For a one-word answer, write one word.",
   "For 'why if not causation', give a third factor affecting both.",
   "Use proportions when the data are proportions (LDS)."
  ],
  "mark_lines": [
   ML("'Negative correlation: the more hours studied, the less earned'", "B1", "In context.", 1, "jun2022", "8(a)"),
   ML("'But one student does not fit / only 10 students'", "B1", "Caution: outlier or small sample.", 1, "jun2022", "8(a)"),
   ML("'Negative correlation' and 'except for one point'", "B1 B1", "Two distinct comments.", 1, "jun2025", "9(a)"),
   ML("'A third factor, e.g. ability, could affect both'", "B1", "Not a causal mechanism.", 1, "jun2025", "9(b)"),
   ML("'Fig. 1 positive, Fig. 2 negative'", "B1", "Both one-word answers.", 1, "jun2023", "12(a)"),
   ML("'25–44s are the parents of 0–4s' and 'areas with more over-60s have fewer young families'", "B1 B1", "Contextual reasons referring to proportions.", 1, "jun2023", "12(b)"),
   ML("'No: they are the same people ten years later, so x largely determines y'", "B1", "Link between x and y in context.", 1, "nov2021", "11(b)(ii)"),
   ML("Two sub-populations identified by LA type, one with positive correlation", "B1 E1 E1", "Uses the LDS structure.", 1, "specimen", "11(b)")
  ],
  "accepted_alternatives": [
   "'Poor correlation because of an outlier' for both marks (June 2022 8(a)).",
   "'Children' for 0–4s, 'elderly' for over-60s (June 2023 12(b))."
  ],
  "refused": [
   "'Inverse proportion' for negative correlation (June 2022 examiners' report).",
   "Causal mechanisms ('gaming reduces revision time') or 'not enough data' for June 2025 9(b).",
   "Numbers instead of proportions (June 2023 12(b)).",
   "Weak correlation stated without reason (Nov 2020 9(e))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. For 10 students, x = hours of gaming per week and y = test mark (%): (2, 78), (4, 74), (5, 70), (6, 66), (8, 63), (9, 58), (11, 55), (12, 50), (14, 47), (20, 80). (a) Give two comments on the relationship. (b) A teacher says 'gaming causes lower marks'. Suggest why the pattern could occur even if this is false. (c) Explain why using the pattern to predict the mark of a student who games 30 hours a week is unreliable.",
  "lines": [
   L("Negative correlation: students who game more tend to get lower marks", "B1", "Direction, in context."),
   L("Except for one student (20 hours, 80%) who does not fit the pattern", "B1", "A distinct second comment: the outlier."),
   L("A third factor, such as how organised a student is, might both reduce gaming and increase marks", "B1", "Confounding variable, not a mechanism."),
   L("30 hours is outside the observed range (2 to 20), so this is extrapolation; the pattern may not continue (and the outlier shows high gamers vary)", "B1", "Reason in context.")
  ],
  "answer": "Negative correlation with one outlier; a third factor could explain the association; 30 hours requires extrapolation."
 },
 "traps": [
  "Describing correlation without naming the variables.",
  "Claiming causation, or giving a causal mechanism when asked for a non-causal explanation.",
  "Two comments that say the same thing.",
  "Treating an outlier from the pattern as an outlier in a single variable."
 ],
 "reasoning_checks": [
  RC("Ice-cream sales and drowning incidents are positively correlated over a year. Suggest a third factor.", "Hot weather: it increases both ice-cream sales and swimming."),
  RC("Removing one point changes a scatter from looking like 'no correlation' to strong positive correlation. What does that tell you about the point?", "It is an influential outlier lying far from the pattern of the others; it should be investigated."),
  RC("Data for x between 10 and 50 show strong positive correlation. Which prediction is more reliable: x = 30 or x = 80? Why?", "x = 30 (interpolation, inside the observed range); x = 80 is extrapolation, where the relationship has not been observed.")
 ]
})

# ---------------------------------------------------------------- S-diagram-choice
ITEMS.append({
 "id": "S-diagram-choice", "name": "Data types and diagram suitability",
 "premises": [
  P("Categorical (qualitative) data are labels (e.g. method of travel); numerical (quantitative) data are numbers, either discrete (counts, separate values) or continuous (measurements on a scale).", "definition"),
  P("Bar charts and pie charts suit categorical data; histograms, box plots and cumulative frequency graphs need numerical data on a scale; scatter diagrams need paired numerical data.", "convention"),
  P("A histogram needs a numerical scale with class boundaries, because bar widths and frequency densities are calculated from it.", "established result"),
  P("A pie chart shows proportions of a whole but not actual frequencies; two pies of different totals can mislead about numbers.", "established result"),
  P("Mark schemes want the specific comparison: what information one diagram gives that the other does not (P1 June 2023 10(d)).", "mark-scheme rule")
 ],
 "concrete_case": "Method of travel to work (car, bus, train, foot, …) is categorical: there is no number line under the categories, no class widths, so no frequency density and no histogram. A bar or pie chart works. Masses of boulders are continuous: a histogram works, and from it you can recover class frequencies and estimate a mean and sd; a pie chart of mass classes would show the proportions but lose the scale (widths), so you could not estimate the mean or see the shape against a scale.",
 "derivation": [
  "First classify the data: categorical / discrete / continuous; univariate / bivariate.",
  "Match the diagram to the structure: categories → bar or pie; scale → histogram, box plot, cumulative frequency; pairs → scatter.",
  "Ask what the reader needs: proportions (pie, radar with different scales) or actual numbers (bar chart, histogram with frequency); comparing shapes of different-sized populations (proportions) vs sizes (numbers).",
  "Different scales on two diagrams make profiles comparable but hide absolute differences (P1 June 2018 13(i)).",
  "Misleading features: unequal widths with frequency heights, truncated axes, 3D effects, different scales side by side."
 ],
 "statement": "Choose a diagram by data type and purpose: categorical → bar/pie; continuous grouped → histogram; distribution summary → box plot/cumulative frequency; paired → scatter. Histograms cannot represent categorical data.",
 "beyond_as": [
  "⚠ Ordinal categories (e.g. age bands) sit between categorical and numerical; whether a histogram makes sense depends on whether the bands have numerical boundaries."
 ],
 "history": "William Playfair (1786, 1801) introduced the bar chart, line graph and pie chart; Florence Nightingale's 1858 polar-area ('coxcomb') diagrams showed that diagram choice can change policy.",
 "uses": [
  "Why a histogram cannot be drawn (template histogram, P1 June 2019 8(b))",
  "Advantage of one diagram over another (template histogram, P1 June 2023 10(d))",
  "Advantages and disadvantages of different scales on LDS charts (template lds-table-claims, P1 June 2018 13(i))"
 ],
 "working": {
  "what_examiners_expect": [
   "Name the data type explicitly ('non-numerical/categorical data').",
   "Compare specifically what each diagram shows or hides.",
   "One-line answers; extra wrong statements can cost the mark."
  ],
  "mark_lines": [
   ML("'The data are not numerical (categorical)'", "B1", "Why a histogram cannot be drawn.", 1, "jun2019", "8(b)"),
   ML("'From the histogram you can obtain actual frequencies (to estimate the mean/sd); the pie chart gives only proportions'", "B1", "Specific advantage.", 1, "jun2023", "10(d)"),
   ML("Advantage: proportions/profiles can be compared; disadvantage: numbers cannot easily be compared", "E1 E1", "Different scales on two radar diagrams.", 1, "jun2018", "13(i)")
  ],
  "accepted_alternatives": ["'Qualitative' for categorical."],
  "refused": [
   "'No class boundaries', 'no class widths', 'need continuous data', 'not grouped data' (June 2019 8(b)).",
   "'Shows spread', 'easier to read' (June 2023 10(d)).",
   "'Easier to see results', 'can't compare results' (June 2018 13(i))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. For each data set choose a suitable diagram and give a reason: (a) favourite sport of 120 students; (b) times taken by 200 runners to finish a 10 km race; (c) height and arm span of 30 people. (d) Give one disadvantage of using pie charts to compare favourite sports at two schools of very different sizes.",
  "lines": [
   L("(a) Bar chart or pie chart: the data are categorical (sports have no numerical scale)", "B1", "Type then diagram."),
   L("(b) Histogram (or box plot / cumulative frequency): times are continuous numerical data", "B1", "Scale-based diagram."),
   L("(c) Scatter diagram: paired numerical data, to show any relationship", "B1", "Bivariate."),
   L("(d) Pie charts show only proportions, so the actual numbers choosing each sport cannot be compared between schools of different sizes", "B1", "Specific: proportions vs numbers.")
  ],
  "answer": "Bar/pie; histogram; scatter; pies hide the actual numbers when totals differ."
 },
 "traps": [
  "Saying a histogram cannot be drawn because the data are 'discrete' (the real reason for travel data is that they are categorical).",
  "Generic advantages ('clearer', 'easier').",
  "Forgetting that a pie chart of two different totals hides sizes."
 ],
 "reasoning_checks": [
  RC("Shoe sizes (discrete numbers) are collected. Can a histogram be used? What adjustment would make it sensible?", "Yes, treating sizes as values on a scale with class boundaries (e.g. 5.5–6.5 for size 6); a bar chart (vertical line chart) is also natural for discrete data."),
  RC("Two radar diagrams show the age profiles of a city and a village using different scales. What question can they answer and what question can they not?", "They can answer 'which has a larger proportion of 18–29s?' but not 'which has more 18–29s?'"),
  RC("Age data are grouped 0–4, 5–9, 10–19, 20–59. Why does a pie chart misrepresent the shape of the age distribution while a histogram does not?", "The pie's angles show each class's share of people but ignore class widths: the 20–59 slice looks huge partly because it covers 40 years. A histogram divides by width (frequency density), so bar heights show how crowded each age range really is.")
 ]
})

# ---------------------------------------------------------------- M-model-critique
ITEMS.append({
 "id": "M-model-critique", "name": "Criticising and refining models",
 "premises": [
  P("A mathematical model is a simplified mathematical description of a real situation, built on assumptions, used to explain or predict.", "definition"),
  P("A model is valid only within a range: outside it (extrapolation), predictions can become unrealistic (negative lengths, unbounded growth).", "established result"),
  P("Criticism compares the model's predictions or assumptions with known facts about the context (a stationary car uses no fuel; membership cannot exceed the population).", "convention"),
  P("A refinement changes the model to remove a specific weakness (cap growth, change a starting value, include friction).", "definition"),
  P("Mark schemes need the criticism tied to the specific model and context (e.g. P1 Nov 2021 5(c): 'at v = 0, C = k not 0'), and refinements stated precisely ('multiply by a constant greater than 1').", "mark-scheme rule")
 ],
 "concrete_case": "A car's value is modelled by V = 12000 − 1500t (£, t years). V(4) = 6000, V(8) = 0, V(10) = −3000. A negative value is impossible, so the model is only valid for 0 ≤ t < 8 (and probably less). Also, real cars lose most value early, so a straight line is a poor shape. Refinement: V = 12000 × 0.85ᵗ, which never becomes negative and falls fastest at the start; it predicts V(10) ≈ £2360.",
 "derivation": [
  "Test the model at the edges: t = 0 (does it give the right starting value?), large t (does it stay realistic?), boundary values (does a stationary car have zero mpg?).",
  "Check the model's form against the mechanism: constant rate (linear) vs proportional rate (exponential) vs levelling off (capped or logistic).",
  "Find the domain where the model makes sense: impose physical conditions (V > 0, length > 0) to get bounds, e.g. 300 − x² > 0 ⇒ x < √300 (P2 Nov 2020 7(d)).",
  "Compare with data: a model value 1925 at t = 0 versus an actual 1900 is close, so broadly supports the model (P2 Nov 2021 3(b)).",
  "Mechanics: name a neglected factor (air resistance, friction at the pulley, extensible string, size of the particle) and its effect.",
  "Refine by changing exactly the feature that failed, and state how (which parameter, in which direction)."
 ],
 "statement": "Criticise a model by testing its predictions and assumptions against the real context, identifying its valid range, and refine it by changing the specific feature that fails.",
 "beyond_as": [
  "⚠ 'All models are wrong, but some are useful' (George Box, 1976): criticism is about fitness for purpose, not perfection.",
  "⚠ Logistic (levelling-off) growth and differential-equation models are beyond AS, though AS questions ask for simple refinements in words."
 ],
 "history": "George Box's remark (1976, 1979) that all models are wrong but some are useful summarises the modelling attitude the specification asks for.",
 "uses": [
  "Criticise/refine exponential models (template exponential-model-context)",
  "Criticise pure models: domain, boundary behaviour, refinement (template pure-model-criticise)",
  "Extrapolation from log-linear models (template log-linearise-model)",
  "Mechanics assumptions and their effects (template mechanics-model-assumptions)",
  "Distribution models vs data (template discrete-distribution-combined)",
  "LDS projections that assume no migration (template lds-age-cohort-projection)"
 ],
 "working": {
  "what_examiners_expect": [
   "Tie the criticism to a specific value or feature of the model (e.g. 'when v = 0, C = k ≠ 0').",
   "State the refinement precisely (what changes and in which direction).",
   "For an upper bound, give the condition and the value.",
   "For mechanics, name one valid factor; if you give several, all must be acceptable."
  ],
  "mark_lines": [
   ML("'At v = 0, C = k ≠ 0, but a stationary car travels no miles'", "B1", "Specific failure of the modified model.", 1, "nov2021", "5(c)"),
   ML("'Multiply the formula by a constant k > 1'", "B1 B1", "Precise refinement: constant multiplier, greater than 1.", 1, "nov2021", "5(d)"),
   ML("'V must be positive so 300 − x² > 0, x < √300 ≈ 17.3'", "M1 A1", "Bound from a physical condition.", 2, "nov2020", "7(d)"),
   ML("'Week 7; extrapolation beyond the data assumes the model holds'", "B1 E1", "Prediction then reason it may be unreliable.", 2, "specimen", "5(c)"),
   ML("'Make m constant once it reaches 60 000'", "B1", "Refinement to level off.", 2, "specimen", "3(d)"),
   ML("Model gives 1925 at t = 0; close to 1900 so broadly supports", "B1ft B1ft", "Compare model with data and comment.", 2, "nov2021", "3(b)"),
   ML("'Air resistance' (or pulley friction, string not light/inextensible)", "B1", "A valid neglected factor; 'more accurate g' refused.", 2, "jun2022", "12(d)"),
   ML("'Little migration in or out of these LAs'", "B1", "Assumption behind cohort projections.", 1, "jun2024", "12(d)")
  ],
  "accepted_alternatives": [
   "Either conclusion with a sensible comparison (Nov 2021 3(b)).",
   "(1 + k)(…) with k > 0 (Nov 2021 5(d)).",
   "Several mechanics factors if all are valid."
  ],
  "refused": [
   "Generic 'the model is unrealistic' without a specific reason.",
   "'More accurate value of g' as an explanation for distance (June 2022 12(d)).",
   "'Surface smooth', 'air resistance' for P2 June 2023 11(d) where they do not explain the outcome.",
   "'Data equally distributed in classes' as the LDS assumption (June 2024 12(d))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The value £V of a car t years after purchase is modelled by V = 12000 − 1500t. (a) Find the value predicted after 10 years and comment. (b) State the range of t for which the model could be valid. (c) Suggest a refined model that keeps the initial value and explain one advantage.",
  "lines": [
   L("V(10) = 12000 − 15000 = −3000", "B1", "Substitute."),
   L("A negative value is impossible, so the model fails for t = 10", "E1", "Criticism tied to the prediction."),
   L("V > 0 ⇒ 12000 − 1500t > 0 ⇒ t < 8, so at most 0 ≤ t < 8", "M1 A1", "Bound from a physical condition."),
   L("e.g. V = 12000 × 0.85ᵗ", "B1", "Precise refinement with the same initial value."),
   L("It never becomes negative, and it loses value fastest in the early years, as real cars do; it predicts V(10) ≈ £2360", "E1", "Advantage in context.")
  ],
  "answer": "−£3000 is impossible; valid only for t < 8; e.g. V = 12000(0.85)ᵗ, always positive with faster early depreciation."
 },
 "traps": [
  "Generic criticism with no link to the model.",
  "Refinement too vague ('use a better model').",
  "Forgetting the lower bound or physical constraints (t ≥ 0).",
  "Listing several mechanics factors including a wrong one."
 ],
 "reasoning_checks": [
  RC("A model for a club's membership is m = 150e^(2t) (t in weeks). Without calculation, give one reason it cannot be valid for large t.", "It grows without limit, but membership cannot exceed the number of people available (e.g. the town's population)."),
  RC("A model for the height of a ball is h = 20t − 5t². For which t does it make sense, and why?", "0 ≤ t ≤ 4: h = 0 at t = 0 and t = 4; after 4 s the model gives negative height (the ball has landed)."),
  RC("Why does an LDS projection of 'number aged 80+ in 15 years' from today's 65–74-year-olds need an assumption about migration and deaths?", "The projection assumes today's 65–74s are the future 80+s in the same LA; people moving in or out, or dying, change the numbers.")
 ]
})
