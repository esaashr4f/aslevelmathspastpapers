from common import E, ML, P, L, RC

ITEMS = []

# ---------------------------------------------------------------- L-lds-structure
ITEMS.append({
 "id": "L-lds-structure", "name": "Structure of the Large Data Set",
 "premises": [
  P("OCR's Large Data Set (LDS) is census data for the 348 Local Authorities (LAs) of England and Wales, for 2001 and 2011: four sheets (method of travel to work 2011 and 2001; age structure 2011 and 2001) plus an Information sheet.", "definition"),
  P("Method of travel = the method used for the longest part, by distance, of the usual journey to work; it covers people in employment aged 16–74. 'Work mainly at or from home' counts as a method. The methods add up to 'All categories of people in employment'.", "definition"),
  P("Age classes have unequal widths (e.g. 0 to 4 is width 5, 15 is width 1, 30 to 44 is width 15); 'age a to b' means a ≤ age < b + 1.", "definition"),
  P("Geography codes: E06 unitary authority, E07 non-metropolitan district, E08 metropolitan borough, E09 London borough, W06 Welsh unitary authority. Nine unitary authorities created in 2009 (e.g. Cornwall, County Durham) have 2001 data summed from old districts.", "definition"),
  P("The two censuses are 10 years apart, so a group aged a to b in 2001 is aged a + 10 to b + 10 in 2011 (the same cohort, apart from deaths and migration).", "established result"),
  P("In the exam you are given extracts (tables or charts); you are expected to know what the variables mean, typical values, and the quirks, but never to recall exact numbers.", "convention")
 ],
 "concrete_case": "Nationally, 54.47% of workers drove to work in 2011 compared with 55.23% in 2001: the proportion fell. But the number of drivers rose from 13 050 529 to 14 448 767 (an increase of 1 398 238), because the number of people in employment rose from 23.6 million to 26.5 million. Whether 'driving increased' depends on whether you mean the number or the proportion, and the LDS structure (counts, with the total in a separate column) is why this distinction appears in almost every LDS question.",
 "derivation": [
  "Each row is one LA; each cell is a COUNT of people. Proportions must be calculated by dividing by the right total: people in employment for travel; all usual residents for age.",
  "Because LAs differ hugely in size (the Isles of Scilly vs Birmingham), comparisons between LAs should normally use proportions.",
  "Travel categories are exclusive (one per worker), so a fall in one category's share must be balanced by rises elsewhere (used in P1 Nov 2020 9(d)).",
  "'Passenger in a car or van' counts passengers, not cars: to estimate people in shared cars you need an assumption about occupancy (specimen 13(a)).",
  "Cohorts: 8–9-year-olds in 2001 are the 18–19-year-olds of 2011 (P1 Nov 2021 11(a)); a 20–65 band in 2011 contains people who were 10–55 in 2001 (P1 June 2022 10(c)).",
  "Selection: an extract may list only some LAs (e.g. excluding London), so 'largest in the table' need not mean 'largest in the country' (P1 Nov 2020 9(a)).",
  "LA-level data count people where they live, so users who live outside an LA but travel through it are missing (P1 June 2025 10(d))."
 ],
 "statement": "The LDS gives counts by LA (348 LAs, 2001 and 2011) for method of travel to work (employed 16–74) and age structure; compare with proportions of the correct total, use true class widths, track cohorts 10 years on, and read how any extract was selected.",
 "beyond_as": [
  "⚠ Census counts are themselves estimates (imputation for missing forms and invalid ages), not perfect counts.",
  "⚠ 'Method of travel' records only the longest leg of a journey, so multi-mode journeys are under-represented in the smaller categories."
 ],
 "history": "The census in England and Wales has been taken every ten years since 1801 (none in 1941). OCR chose the 2001 and 2011 census tables as its AS/A level Large Data Set.",
 "uses": [
  "Interpreting LDS tables and their selection (template lds-table-claims)",
  "Cohort reasoning across the 10-year gap (template lds-age-cohort-projection)",
  "Identifying sub-groups by LA type on scatters (template scatter-correlation)"
 ],
 "working": {
  "what_examiners_expect": [
   "Use LDS vocabulary correctly: LA, method of travel, people in employment, proportion.",
   "Say whether a figure is a number or a proportion/percentage, and reason accordingly.",
   "Use cohort shifts of exactly 10 years.",
   "Refer to how the data were selected or aggregated when commenting on a claim."
  ],
  "mark_lines": [
   ML("'Assumes each shared car has exactly two people (driver + one passenger)'", "B1", "Assumption behind doubling passengers.", 1, "specimen", "13(a)"),
   ML("'Subtract passengers from the driving figure'", "B1", "Further adjustment using the 'Driving a car or van' column.", 1, "specimen", "13(a)"),
   ML("'London LAs are excluded and may have larger decreases'", "B1", "Selection of the extract.", 1, "nov2020", "9(a)"),
   ML("'No: the data are percentage changes; a larger LA could have a bigger increase in number'", "A1", "Proportion vs number.", 1, "nov2020", "9(c)"),
   ML("'The 8–9s in 2001 are the same people as the 18–19s in 2011'", "B1", "Cohort across the 10-year gap.", 1, "nov2021", "11(a)"),
   ML("Ages 30–65 in 2011 were 20–55 in 2001: 35/45 ≈ 77.8%", "M1 A1", "Both 35 and 45 must be seen.", 1, "jun2022", "10(c)"),
   ML("'Metropolitan boroughs'", "B1", "LA type with metro/light rail.", 1, "jun2022", "10(a)"),
   ML("'People who live outside these LAs but use the system are excluded'", "B1", "Disadvantage of LA-level data.", 1, "jun2025", "10(d)")
  ],
  "accepted_alternatives": [
   "Code 08 for metropolitan (June 2022 10(a)).",
   "'Data does not show population sizes' (Nov 2020 9(c))."
  ],
  "refused": [
   "Comparing numbers where proportions are needed, and vice versa.",
   "Age widths of 4 for '0 to 4' (P1 June 2019 8(a)).",
   "Assuming an extract is a random sample (Nov 2020 9(a))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. In England and Wales, 13 050 529 of 23 627 753 people in employment drove to work in 2001, and 14 448 767 of 26 526 336 in 2011. (a) Did driving to work increase between 2001 and 2011? Answer in two ways. (b) A planner wants to know how many people aged 18–19 in 2011 were already living in an LA in 2001. Which 2001 column should she use, and why is the answer only an estimate?",
  "lines": [
   L("Number: 14 448 767 − 13 050 529 = 1 398 238 more drivers", "B1", "Count comparison."),
   L("Proportion: 13 050 529/23 627 753 = 55.2% in 2001; 14 448 767/26 526 336 = 54.5% in 2011, a fall of about 0.8 percentage points", "B1", "Divide by people in employment."),
   L("So more people drove, but a smaller share of workers drove", "E1", "Both answers stated with what each measures."),
   L("Use 'Age 8 to 9' in 2001: the same people are 18–19 ten years later", "B1", "Cohort shift of exactly 10 years."),
   L("Only an estimate because people move in and out of the LA (and a few die) between censuses", "B1", "Migration assumption.")
  ],
  "answer": "Number up by about 1.4 million, proportion down from 55.2% to 54.5%; use the 2001 '8 to 9' column, assuming little migration."
 },
 "traps": [
  "Comparing raw counts between LAs of different sizes.",
  "Wrong denominator (all residents instead of people in employment for travel).",
  "Shifting cohorts by the wrong amount.",
  "Forgetting that 'Driving' means the longest leg only."
 ],
 "reasoning_checks": [
  RC("Why can the proportion of workers who drive fall while the number who drive rises?", "If total employment rises faster than the number of drivers, drivers' share falls even though their number increases (2001 to 2011 nationally)."),
  RC("In 2011, which age column holds the people who were aged 0 to 4 in 2001?", "Ages 10 to 14 in 2011 (each person is 10 years older)."),
  RC("An extract lists the 15 LAs outside London with the biggest fall in driving. Can you conclude that one of them had the biggest fall in England?", "No: London LAs were excluded and might have bigger falls; the extract is a selection, not the whole population.")
 ]
})

# ---------------------------------------------------------------- L-lds-reasoning
ITEMS.append({
 "id": "L-lds-reasoning", "name": "Reasoning with the Large Data Set",
 "premises": [
  P("When places have different sizes, compare proportions; when the question is about demand or capacity (school places, care homes, trains), compare numbers.", "convention"),
  P("A change in one category should be compared with the change in the total (a rise in bus users may just reflect more workers).", "established result"),
  P("Context knowledge about kinds of LA matters: London and metropolitan boroughs have high public transport use; university towns gain 18–19-year-olds; coastal/rural areas have older populations.", "established result"),
  P("Age cohorts move up 10 years between censuses; projections assume little migration (and allow for deaths).", "established result"),
  P("Mark schemes: decisions must be clear (name the LA, agree/disagree), supported with figures or a data-based reason, and use non-assertive language for suggestions; generic statements earn nothing.", "mark-scheme rule")
 ],
 "concrete_case": "A table shows LA1's workers rising from 50 000 to 55 000 (10%) between 2001 and 2011, while bus users rose from 4000 to 4400 (10%). Does this show new bus routes were introduced? No: bus users grew in the same proportion as all workers (8% of workers in both years), so the rise is explained by more workers, not by more bus use per worker. That is the reasoning credited in P1 June 2019 10(b): compare a category's change with the total's change.",
 "derivation": [
  "Step 1: identify what the figures are (counts, percentages, percentage-point changes).",
  "Step 2: decide what the question needs: proportion (share, likelihood, 'success' of a policy) or number (capacity, demand).",
  "Step 3: compare like with like: both LAs, both years, the category against the total.",
  "Step 4: bring in context: the type of LA, its population (students, retirees, commuters), its transport infrastructure.",
  "Step 5: commit: a clear decision plus one data-based reason, in measured language ('suggests').",
  "Projection: a care home opening in 5 years, with demand judged 15 years after opening, serves people who are 80+ in 20 years' time, i.e. today's 60–74-year-olds (60 + 20 = 80); so demand is projected from current 60–74 numbers (P1 June 2026 12(b)), assuming little migration (12(c))."
 ],
 "statement": "Reason with LDS extracts by choosing proportion or number to fit the question, comparing changes with totals and both sides of a comparison, using knowledge of LA types and cohorts, and stating a clear, data-backed, non-assertive conclusion.",
 "beyond_as": [
  "⚠ Census snapshots ten years apart cannot show when or why a change happened; any explanation (a tram opening, a congestion charge) is a plausible suggestion, not a proven cause."
 ],
 "history": None,
 "uses": [
  "Using tables/charts to support or challenge claims (template lds-table-claims)",
  "Projecting future needs from age cohorts (template lds-age-cohort-projection)",
  "Explaining correlations and identifying points in context (template scatter-correlation)"
 ],
 "working": {
  "what_examiners_expect": [
   "Name the LA / category / decision first.",
   "Quote at least one figure or a specific comparison from the extract.",
   "Use 'proportion' or 'number' correctly for what the extract shows and what the question needs.",
   "Refer to both relevant columns or both LAs.",
   "Explain with LDS context (students, retirees, metro systems).",
   "Use 'suggests', 'likely', 'may'."
  ],
  "mark_lines": [
   ML("'LA4'", "B1", "The LA named.", 1, "jun2019", "10(a)"),
   ML("'because underground/tram users rose from 65 to 2495'", "B1", "Data reason (dependent on the right LA).", 1, "jun2019", "10(a)"),
   ML("'Total workers increased and bus users rose in proportion, so no reason to suggest new routes'", "B1 B1", "Compare with the total.", 1, "jun2019", "10(b)"),
   ML("'LA1: drivers fell despite an increase in total workers'", "B1 B1", "Decrease against a rising total.", 1, "jun2019", "10(c)"),
   ML("Home working and train, with totals 36 and 38.3 (or averages)", "B1 B1 B1", "Two categories plus figures as evidence.", 1, "nov2020", "9(d)"),
   ML("'Liverpool: similar number of users but a smaller employed population'", "B1 B1", "Proportion from number and total.", 1, "jun2025", "10(a)"),
   ML("'Planners need the number of passengers, not the proportion'", "B1", "Numbers matter for capacity.", 1, "jun2025", "10(b)"),
   ML("'Bromley: the largest number aged 60–74, who will be 80+ in about 20 years'", "B1 B1", "Numbers for demand; cohort reasoning.", 1, "jun2026", "12(b)"),
   ML("'Child-bearing ages are a large proportion in Liverpool and small in Rutland'", "E1 E1", "Identify the group, then compare both LAs.", 1, "jun2018", "13(iv)")
  ],
  "accepted_alternatives": [
   "Estimated fractions read from charts (June 2025 10(a)).",
   "Either Lichfield or Redditch with a specific age-range increase (June 2024 12(a)).",
   "Agree or disagree if the reason refers to the age ranges (June 2024 12(b))."
  ],
  "refused": [
   "'LA4 or LA1' (hedging) (June 2019 10(a)).",
   "'Bus growth greater than other forms' (June 2019 10(b)).",
   "Proportion arguments for demand questions (June 2026 12(b)); number arguments for proportion questions (June 2026 12(a)).",
   "Generic statements on number vs proportion without context (June 2025 10(b)).",
   "'Ageing population' as the reason in June 2022 10(d)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. Extract for two LAs in 2011. LA P: 40 000 workers, of whom 6 000 cycle. LA Q: 120 000 workers, of whom 9 000 cycle. (a) A cycling charity says Q is more successful at encouraging cycling. Comment. (b) The council must provide bike parking at stations. Which LA probably needs more spaces? (c) Suggest a type of LA that P might be, with a reason.",
  "lines": [
   L("Proportions: P 6000/40000 = 15%; Q 9000/120000 = 7.5%", "B1", "Divide by people in employment."),
   L("Q has more cyclists but a smaller proportion; P is more successful, so the charity's claim is not supported", "B1", "Decision based on proportion (success = share)."),
   L("Q: 9 000 cyclists versus 6 000, so Q is likely to need more spaces (demand depends on numbers)", "B1", "Number for capacity."),
   L("e.g. a small flat university city (like Cambridge or Oxford), where many workers live close to work and students and staff cycle", "B1", "Context from knowledge of LA types; phrased as a suggestion.")
  ],
  "answer": "P has the higher cycling proportion (15% vs 7.5%), so the claim is not supported; Q likely needs more spaces (9000 cyclists); P might be a university city."
 },
 "traps": [
  "Choosing number vs proportion by habit instead of by what the question needs.",
  "Describing only one LA in a comparison.",
  "Hedging ('LA1 or LA4').",
  "Generic reasons without figures or context.",
  "Definite causal claims from census changes."
 ],
 "reasoning_checks": [
  RC("A table shows bus users in an LA rose 20% while workers rose 25%. Has bus use 'grown'? Explain both ways.", "The number of bus users grew by 20%, but as a share of workers it fell (from b/w to 1.2b/1.25w = 0.96 of the old share)."),
  RC("A town's 18–19 count in 2011 is far higher than its 8–9 count in 2001. Suggest a reason and a type of LA.", "Many students moved in: a university town."),
  RC("Why does a projection of school places from the 0–9 age group assume little migration?", "It assumes today's 0–9s will be the town's future 10–19s; families moving in or out would change the numbers.")
 ]
})

# ---------------------------------------------------------------- C-binomial
ITEMS.append({
 "id": "C-binomial", "name": "Calculator binomial functions",
 "premises": [
  P("On the Casio fx-991CW: [HOME] → Distribution → Binomial PD gives P(X = x); Binomial CD gives P(X ≤ x). Choose Variable for one value or List for several; enter x, N (= n) and p, then Execute.", "convention"),
  P("Binomial CD gives only P(X ≤ x); other events are converted: P(X ≥ k) = 1 − P(X ≤ k − 1), P(X < k) = P(X ≤ k − 1), P(X > k) = 1 − P(X ≤ k).", "established result"),
  P("Mark schemes accept binomial probabilities 'BC' (by calculator) without working, but the probability statement must be correct and in standard notation, not calculator syntax.", "mark-scheme rule"),
  P("Specification: candidates should write down the values of parameters they input and use correct mathematical notation rather than calculator notation.", "convention")
 ],
 "concrete_case": "X ~ B(20, 0.35). Binomial PD with x = 7, N = 20, p = 0.35 shows 0.1844011864, so P(X = 7) = 0.184. Binomial CD with x = 5 shows 0.2453957451, so P(X ≤ 5) = 0.245. For P(X ≥ 10): Binomial CD with x = 9 gives 0.8782194136, then 1 − Ans = 0.1217805864, so P(X ≥ 10) = 0.122. Writing 'BinomialCD(9, 20, 0.35)' on the script would be calculator notation; write P(X ≥ 10) = 1 − P(X ≤ 9) = 0.122.",
 "derivation": [
  "What Binomial CD computes: the sum P(X = 0) + … + P(X = x) of formula values ⁿCₖpᵏ(1 − p)ⁿ⁻ᵏ. So it is the cumulative distribution, nothing more.",
  "Hence all other events must be translated into 'at most' form using the whole-number property and complements (see T-binomial-calc).",
  "List mode computes many cumulative values at once, ideal for critical regions: read down the P column to where it crosses α.",
  "Check: P(X ≤ x) increases with x and reaches 1 at x = n; a value above 1 or decreasing values means an input error (often N and p swapped, or p entered as a percentage).",
  "The calculator remembers N and p between PD and CD; check them each time."
 ],
 "statement": "Binomial PD → P(X = x); Binomial CD → P(X ≤ x). Translate every event to these, write the probability statement in standard notation with its value to 3 s.f.",
 "beyond_as": [
  "⚠ The same Distribution menu has Normal and Poisson options; Normal is A level Year 2, Poisson is not in H230."
 ],
 "history": None,
 "uses": [
  "Point and cumulative binomial probabilities (template binomial-probability)",
  "Tail probabilities and critical regions for tests (template ht-binomial-test)"
 ],
 "working": {
  "what_examiners_expect": [
   "Write the distribution: X ~ B(n, p).",
   "Write the event and value: P(X ≤ 9) = 0.0402; for upper tails show 1 − P(X ≤ k − 1).",
   "3 s.f. (2 s.f. accepted in tests).",
   "No calculator syntax."
  ],
  "mark_lines": [
   ML("P(X = 2) = 0.318", "B1", "BC; truncation 0.317 also allowed in this scheme but round properly.", 1, "jun2018", "11(ii)"),
   ML("P(X = 12) = 0.128", "B1", "awrt 0.128 by Binomial PD.", 1, "jun2026", "11(a)"),
   ML("P(X ≤ 36) = 0.0139", "A1", "Binomial CD, cao BC.", 1, "jun2018", "12"),
   ML("P(X ≥ 51) = 0.138", "A1", "1 − Binomial CD at 50, cao BC.", 1, "jun2019", "11(b)"),
   ML("P(X ≤ 4) = 0.0643 and P(X ≤ 3) = 0.0238", "A1", "List mode values for a rejection region.", 1, "nov2021", "12(c)"),
   ML("P(X ≥ 50) = 0.0859", "A1", "Upper tail via 1 − P(X ≤ 49).", 1, "jun2023", "11(b)"),
   ML("P(X ≤ 6) = 0.0308", "A1", "Binomial CD for a two-tailed test.", 1, "jun2026", "11(b)(i)")
  ],
  "accepted_alternatives": ["2 s.f. tail probabilities (e.g. 0.040 in June 2024 13(b))."],
  "refused": [
   "P(X = 1) = 0.0211 used as the test probability instead of P(X ≤ 1) = 0.0243 (Nov 2020 10(a)).",
   "1 − P(X ≤ 51) for P(X ≥ 51) (June 2019 examiners' report).",
   "Probabilities to 1 s.f. (June 2024 examiners' report)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. X ~ B(20, 0.35). Use your calculator to find (a) P(X = 7), (b) P(X ≤ 5), (c) P(X ≥ 10), (d) P(4 ≤ X ≤ 8). Show what you write on the script.",
  "lines": [
   L("(a) P(X = 7) = 0.184", "B1", "Binomial PD: x = 7, N = 20, p = 0.35 → 0.18440…"),
   L("(b) P(X ≤ 5) = 0.245", "B1", "Binomial CD: x = 5 → 0.24539…"),
   L("(c) P(X ≥ 10) = 1 − P(X ≤ 9) = 1 − 0.8782 = 0.122", "M1 A1", "Complement written in notation."),
   L("(d) P(4 ≤ X ≤ 8) = P(X ≤ 8) − P(X ≤ 3)", "M1", "Range via two cumulative values."),
   L("= 0.7624 − 0.0444 = 0.718", "A1", "Values from Binomial CD (List mode is quickest).")
  ],
  "answer": "(a) 0.184; (b) 0.245; (c) 0.122; (d) 0.718."
 },
 "traps": [
  "Using PD when the event is cumulative.",
  "1 − P(X ≤ k) for 'at least k'.",
  "Entering p as 35 instead of 0.35, or swapping N and p.",
  "Writing calculator syntax.",
  "Not resetting x when switching from PD to CD."
 ],
 "reasoning_checks": [
  RC("Binomial CD for x = 9, N = 20, p = 0.35 gives 0.878. Without recomputing, find P(X > 9) and P(X ≥ 9)? Which needs another calculator value?", "P(X > 9) = 1 − 0.878 = 0.122 directly. P(X ≥ 9) = 1 − P(X ≤ 8) needs P(X ≤ 8)."),
  RC("A List-mode table shows P(X ≤ x) = 0.0024, 0.0095, 0.0294, 0.0736 for x = 3, 4, 5, 6 under H₀ (n = 25, p = 0.4). State the 5% lower-tail critical region and the two probabilities you would quote.", "X ≤ 5, quoting P(X ≤ 5) = 0.0294 < 0.05 and P(X ≤ 6) = 0.0736 > 0.05."),
  RC("A student's calculator shows P(X ≤ 4) = 1.37. What has gone wrong?", "A probability cannot exceed 1: a wrong input (e.g. p entered as a percentage) or the wrong function/mode.")
 ]
})

# ---------------------------------------------------------------- C-stats-mode
ITEMS.append({
 "id": "C-stats-mode", "name": "Calculator statistics mode",
 "premises": [
  P("fx-991CW: [HOME] → Statistics → 1-Variable opens the editor; [TOOLS] → Frequency → On adds a Freq column (changing it clears the data). Enter values (midpoints for grouped data) and frequencies, then [OK] → 1-Var Results.", "convention"),
  P("The results list shows x̄, Σx, Σx², σ²x, σx, s²x, sx, n, min, Q1, Med, Q3, max. σx uses divisor n; sx uses n − 1.", "convention"),
  P("OCR uses the divisor-n standard deviation σx (P1 June 2022 8(b): only 7.93 accepted).", "mark-scheme rule"),
  P("'Find'/'Calculate' allow calculator-only answers; 'use the formula'/'Determine' require the sums and substitution (P1 June 2024 11(a)(ii): answer only SC B1).", "mark-scheme rule")
 ],
 "concrete_case": "Data 12, 15, 9, 20, 14, 17, 11. Enter in 1-Variable: x̄ = 14, σx = 3.4641…, sx = 3.7417… . The correct OCR sd is 3.46 (σx). Copying sx = 3.74 would be marked wrong. Σx = 98 and Σx² = 1456 are also displayed, so you can write the formula check: √(1456/7 − 14²) = √12 = 3.46.",
 "derivation": [
  "What the calculator stores: n, Σx (or Σfx), Σx² (or Σfx²). Every displayed statistic is computed from these, using the formulas in F-sd.",
  "So σx = √(Σx²/n − x̄²), sx = √((Σx² − n x̄²)/(n − 1)); the two differ by the factor √(n/(n − 1)).",
  "For a frequency table, the Freq column multiplies each value's contribution: Σfx, Σfx².",
  "For grouped data, entering midpoints computes the midpoint-based estimates.",
  "Checking: repeat the entry (examiners advise doing a calculator 'short cut' twice); the min and max shown confirm no typing errors."
 ],
 "statement": "1-Variable statistics (with Freq on for tables) gives x̄ and σx (use σx for OCR), plus Σx and Σx² for writing a formula-based answer.",
 "beyond_as": [
  "⚠ The calculator's quartiles use one particular convention; for small raw data sets hand methods may differ slightly."
 ],
 "history": None,
 "uses": [
  "Mean and sd from raw or tabulated data (template summary-statistics)",
  "Grouped estimates from histogram frequencies (template histogram)",
  "x̄ ± 2σx limits for outliers (template outliers-check)"
 ],
 "working": {
  "what_examiners_expect": [
   "For 'Find', state x̄ and σx to 3 s.f.",
   "For 'use the formula'/'Determine', write Σfx, Σfx², the substitution and the square root; the calculator is a check.",
   "State midpoints when using grouped data.",
   "Do the entry twice as a check."
  ],
  "mark_lines": [
   ML("mean = 28.9, sd = 7.93", "B1 B1", "Calculator values; sd must be σx.", 1, "jun2022", "8(b)"),
   ML("mean 57.7, sd 6.20 from midpoints", "A1 A1", "BC after finding class frequencies.", 1, "jun2023", "10(b)(i)"),
   ML("Σfx/Σf = 2.4", "M1 A1", "Grouped mean (calculator or by hand).", 1, "jun2019", "9(a)"),
   ML("Σfx/545 = 62.6", "M1 A1", "awrt 62.6.", 1, "jun2026", "10(b)"),
   ML("√(Σfx²/Σf − 3.4²) = 1.10 written out", "M1 M1 A1", "Calculator-only answer gets SC B1 when the formula is required.", 1, "jun2024", "11(a)(ii)")
  ],
  "accepted_alternatives": ["Mean 28.8 (June 2022 8(b)); sd 6.2 (June 2023 10(b)(i))."],
  "refused": [
   "sx (n − 1) values.",
   "Calculator-only work where the formula is demanded (June 2024 11(a)(ii))."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The numbers of goals x scored in 30 matches are: x = 0, 1, 2, 3, 4 with frequencies 5, 9, 8, 5, 3. (a) Use your calculator to find the mean and standard deviation. (b) Show how the standard deviation follows from the sums displayed.",
  "lines": [
   L("1-Variable, Frequency On; x: 0, 1, 2, 3, 4; Freq: 5, 9, 8, 5, 3", "—", "Data entry (not written on the script beyond the values)."),
   L("x̄ = 1.73 (52/30), σx = 1.21", "B1 B1", "Read σx, not sx."),
   L("Display: n = 30, Σx = 52, Σx² = 134", "—", "These are Σf, Σfx, Σfx²."),
   L("sd = √(134/30 − (52/30)²) = √(4.4667 − 3.0044) = √1.4622 = 1.21", "M1 A1", "Formula with the sums, as required when told to 'use the formula'.")
  ],
  "answer": "Mean 1.73 goals, sd 1.21 goals."
 },
 "traps": [
  "Copying sx.",
  "Forgetting to switch the Freq column on (each value counted once).",
  "Entering class boundaries instead of midpoints.",
  "Changing the Frequency setting after entering data (it clears the data)."
 ],
 "reasoning_checks": [
  RC("For 7 values σx = 3.464. Without re-entering the data, find sx.", "sx = σx × √(7/6) = 3.464 × 1.0801 = 3.742."),
  RC("You enter a frequency table without switching Freq on, typing each value once. What do the mean and sd now describe?", "The five distinct values treated as equally frequent, not the actual data; the answers are wrong unless all frequencies were equal."),
  RC("The calculator shows n = 29 but the table total is 30. What does that tell you?", "A frequency was mistyped (or a row omitted); correct the entry before using the results.")
 ]
})

# ---------------------------------------------------------------- C-equation-solver
ITEMS.append({
 "id": "C-equation-solver", "name": "Solving and checking with the calculator",
 "premises": [
  P("fx-991CW Equation app: Polynomial (ax² + bx + c = 0, ax³ + … = 0) gives roots (and for a quadratic the turning point); Simul Equation solves linear systems; Solver finds a numerical root of a general equation.", "convention"),
  P("Table app: tabulates f(x) (and g(x)) over a chosen range, useful to check sketches, roots and all trig solutions in an interval.", "convention"),
  P("Under 'In this question you must show detailed reasoning', calculator solving is not accepted as method; the calculator may only check or evaluate (see V-detailed-reasoning).", "convention"),
  P("'Determine' and 'Show that' also remove 'answer implies method', so solver output alone does not earn method marks.", "convention"),
  P("Complex roots: set [TOOLS] → Complex Roots → Off so a quadratic with no real roots shows 'No Real Roots' (complex numbers are not AS content).", "convention")
 ],
 "concrete_case": "Solve 3x² − 5x − 1 = 0 under DR. Written: x = [5 ± √(25 + 12)]/6 = (5 ± √37)/6, so x = 1.85 or −0.180 (3 s.f.). The Equation app then shows x₁ = 1.8471…, x₂ = −0.18046…, confirming both values. If you wrote only the app's values, a DR question would give 0 for that step: in P2 June 2024 11(b), solving the cubic on the calculator without showing the factorisation earned no method mark (that part is indexed to other items, cited here for context).",
 "derivation": [
  "What the app does: numerical (or exact for quadratics) root finding. It gives answers but no argument, so it cannot show method.",
  "Use 1 — checking: after factorising or using the formula, the app confirms the roots; a mismatch tells you to look for a slip before moving on.",
  "Use 2 — finding the turning point of a quadratic: the app displays the vertex, checking a completed square.",
  "Use 3 — Table: confirm that every trig solution in the interval has been found (the sign changes of f(x) − k) and that a sketch has the right shape.",
  "Use 4 — when the question does not ask for method ('Find' a numerical answer in a mechanics context), the app's answer is acceptable, but writing the equation you solved still protects method marks."
 ],
 "statement": "Use the equation solver and table only to check working (or to evaluate where no method is demanded); under DR, 'Determine' and 'Show that', the analytic method must be written.",
 "beyond_as": [
  "⚠ Numerical solvers can miss roots or converge to the wrong one depending on the starting value; an analytic method shows that all roots have been found."
 ],
 "history": None,
 "uses": [
  "Checking roots of quadratics and cubics after the factor theorem (templates cubic-factor-theorem, polynomial-in-disguise)",
  "Checking all solutions of trig equations in an interval (templates trig-equation-basic, trig-multiple-angle)",
  "Checking completed-square vertices (template complete-the-square)",
  "Solving equations in mechanics 'Find' questions where method is not demanded (template suvat-constant-acceleration)"
 ],
 "working": {
  "what_examiners_expect": [
   "Write the factorisation, formula with values, or completed square; then the roots.",
   "Use the app afterwards as a check, not as the method.",
   "Write roots in mathematical notation (x = (5 ± √37)/6), never 'x1 = …'.",
   "Reject impossible roots in words even if the app gives them."
  ],
  "mark_lines": [
   ML("x = [5 ± √(25 + 12)]/6", "M1", "Formula with values substituted is the method under DR (no past-paper part in the knowledge index is tagged with this item; the rule is the DR/Determine instruction in every H230 mark scheme).", None, None, None),
   ML("x = (5 ± √37)/6 = 1.85 or −0.180", "A1", "Values follow from the shown method; app output alone would not earn the M1.", None, None, None)
  ],
  "accepted_alternatives": [
   "Completing the square instead of the formula.",
   "App values written after a complete analytic method."
  ],
  "refused": [
   "Roots from the equation app with no working under DR/Determine (P2 June 2024 11(b) and P1 June 2022 2(b) schemes; those parts are indexed to V-detailed-reasoning).",
   "Calculator notation such as 'x1 = 1.847'."
  ],
  "dr": "Under DR the solver is a check only."
 },
 "worked_example": {
  "question": "ORIGINAL. In this question you must show detailed reasoning. Solve 3x² − 5x − 1 = 0, giving your answers in exact form and to 3 significant figures. State how you would check your answers with the calculator.",
  "lines": [
   L("a = 3, b = −5, c = −1; b² − 4ac = 25 + 12 = 37", "M1", "Discriminant computed: part of the analytic method."),
   L("x = (5 ± √37)/6", "A1", "Exact roots."),
   L("x = 1.85 or x = −0.180 (3 s.f.)", "A1", "Decimal values evaluated from the exact form."),
   L("Check: Equation → Polynomial → ax² + bx + c with 3, −5, −1 gives x₁ = 1.8471…, x₂ = −0.18046… ✓", "—", "A check only: it earns nothing by itself under DR.")
  ],
  "answer": "x = (5 ± √37)/6, i.e. 1.85 or −0.180."
 },
 "traps": [
  "Writing only app roots under DR.",
  "Complex roots shown because Complex Roots is On.",
  "Rounding app values and losing exactness when 'exact' is asked.",
  "Trusting a Solver root without checking whether other roots exist."
 ],
 "reasoning_checks": [
  RC("Why can a calculator's Solver not prove that x³ − 6x² + 11x − 6 = 0 has exactly three roots, while factorising can?", "Solver returns one numerical root near a starting value; it does not show there are no others. Factorising as (x − 1)(x − 2)(x − 3) shows exactly the roots 1, 2, 3."),
  RC("Under DR you solve 2 sin²x + 3 sin x − 2 = 0. Which calculator uses are legitimate?", "Evaluating sin⁻¹(0.5) and checking the solutions in Table mode are legitimate; solving the quadratic in sin x by the app is not (show the factorisation)."),
  RC("The app shows 'No Real Roots' for 2x² − 4x + 3 = 0. What would you write in a DR answer?", "b² − 4ac = 16 − 24 = −8 < 0, so there are no real roots.")
 ]
})
