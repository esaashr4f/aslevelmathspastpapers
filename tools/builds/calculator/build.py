import json, sys

M = "https://support.casio.com/global/en/calc/manual/fx-570CW_991CW_en/"
UK = "Casio UK fx-991CW Interactive Manual (education.casio.co.uk/resources/manuals/classwiz-fx-991cw-interactive-manual/)"

def S(keys, screen, verified=True, check=None):
    d = {"keys": keys, "screen": screen, "verified": verified}
    if check:
        d["check"] = check
    return d

def R(paper, slug, q):
    return {"paper": paper, "slug": slug, "q": q}

lessons = []

# 1 ---------------------------------------------------------------------------
lessons.append({
 "id": "exam-setup",
 "title": "Set up for the exam: Degree mode, MathI/MathO, reset, exact vs decimal",
 "when": {
  "text": "Before every paper. Every trig question on both papers is in degrees; examiners repeatedly saw answers computed in radian mode. MathI/MathO gives the exact fractions and surds that 'exact' and DR questions need, and the FORMAT menu (or [SHIFT][EXE] for ≈) gives the decimal when a question wants 3 s.f.",
  "refs": [R(1, "nov2021", "1(a)"), R(2, "nov2020", "1(a)"), R(2, "jun2023", "3(c)"), R(1, "jun2018", "3(ii)")]
 },
 "steps": [
  S("[HOME], move to the Calculate icon with the cursor keys, [OK]", "The Calculate app opens. SETTINGS only works from inside an app: pressing [SETTINGS] on the HOME screen shows the Get Started screen instead."),
  S("[SETTINGS] > Reset > Settings & Data > Yes", "Restores all default settings (Degree, MathI/MathO, Norm 1) and returns to the HOME screen. Variables and Ans are kept; use Reset > Initialize All to clear everything as well."),
  S("[SETTINGS] > Calc Settings > Angle Unit > Degree, then [AC]", "A small D appears in the status bar at the top of the screen (R = Radian, G = Gradian). Check for the D before every trig calculation."),
  S("[SETTINGS] > Calc Settings > Input/Output > MathI/MathO, then [AC]", "Natural textbook input; results shown as fractions, surds and π where possible. MathI/DecimalO is the alternative if you want decimals by default (useful for long chains of decimals)."),
  S("[SETTINGS] > Calc Settings > Number Format > Norm 1 (default)", "Leave on Norm. Fix/Sci round every displayed result; it is easy to forget and then copy rounded values."),
  S("After any result: [FORMAT], choose Decimal (or Standard), [OK]", "Converts the displayed answer between exact (Standard) and decimal. This replaces the S⇔D key of older Casio models — there is no S⇔D key on the fx-991CW."),
  S("Type the calculation, then [SHIFT][EXE] (≈) instead of [EXE]", "Gives the result directly as a decimal."),
  S("[FORMAT] > Improper Fraction / Mixed Fraction / Sexagesimal / Prime Factor", "Other conversions offered when they apply to the displayed result (the menu only lists what is possible)."),
 ],
 "example": {
  "problem": "Show the value of π ÷ 6 exactly and as a decimal.",
  "keystrokes": "[SHIFT][7](π) ÷ 6 [EXE] ; then [FORMAT] > Decimal > [OK] ; [FORMAT] > Standard > [OK] to go back",
  "display": "π/6 (Standard) and 0.5235987756 (Decimal)",
  "write_down": "π/6 exactly, or 0.524 (3 s.f.) if a decimal is asked for."
 },
 "pitfalls": [
  "Radian mode (R in the status bar) gives sin 30 = −0.988… — check for D before trig.",
  "Reset > Settings & Data does not clear variables A–F, x, y, z or Ans; Reset > Variable Memory does.",
  "Changing Input/Output clears the calculation history and the f(x)/g(x) definitions.",
  "Fix/Sci display settings round what you see, not what is stored; leave Norm 1 on so you can copy enough figures."
 ],
 "source": [M + "calculator_apps_and_menus/using_the_settings_menu.html", M + "before_using_the_calculator/initializing_the_calculator.html", M + "before_using_the_calculator/getting_started.html (Indicators)", M + "changing_calculation_result_format/standard_and_decimal_conversion.html", M + "changing_calculation_result_format/using_the_format_menu.html", M + "frequently_asked_questions/frequently.html (S⇔D question)"]
})

# 2 ---------------------------------------------------------------------------
lessons.append({
 "id": "exact-fractions-surds",
 "title": "Fractions and surds in exact form",
 "when": {
  "text": "Surd and rationalising questions (almost always DR on H230). The calculator can tell you the target answer, but under DR the algebra must be written: examiners report that '6 + 2√3 straight from the calculator without showing rationalisation' lost the method and accuracy marks.",
  "refs": [R(2, "jun2025", "2"), R(2, "jun2023", "2"), R(1, "jun2018", "1(ii)"), R(2, "jun2019", "1"), R(1, "jun2026", "1(b)")]
 },
 "steps": [
  S("[□/□] numerator [▼] denominator [▶]", "Fraction template: type the numerator, move down to the denominator, then [▶] to leave the fraction (or type the numerator first, then [□/□])."),
  S("[SHIFT][□/□] whole [▶] numerator [▼] denominator", "Mixed-number template (needs MathI input)."),
  S("[√] number [▶]", "Square-root template; [▶] moves out of the root before you type the next term."),
  S("[SHIFT][√] n [▶] number", "nth root, e.g. cube root."),
  S("[SHIFT][x^□] (x⁻¹)", "Reciprocal of the value before it."),
  S("[EXE]", "In MathI/MathO the result is shown as a reduced fraction or in √ form when it fits Casio's √-form range; otherwise a decimal."),
  S("[FORMAT] > Decimal > [OK]", "Converts the exact result to a decimal for a quick size check."),
 ],
 "example": {
  "problem": "Express 2/(3 − √5) in the form a + b√5.",
  "keystrokes": "[□/□] 2 [▼] 3 [−] [√] 5 [EXE]",
  "display": "An exact √5 form equal to 3/2 + (1/2)√5; [FORMAT] > Decimal gives 2.618033989",
  "write_down": "2/(3 − √5) × (3 + √5)/(3 + √5) = 2(3 + √5)/(9 − 5) = (3 + √5)/2, so a = 3/2, b = 1/2. Write the conjugate step — the calculator value is only your check."
 },
 "pitfalls": [
  "The exact layout the CW chooses for a combined surd (e.g. (3+√5)/2 versus 3/2 + √5/2) varies; compare decimals if in doubt.",
  "Forgetting [▶] after √ or a fraction puts the next term inside the root or denominator.",
  "Results with too many digits, or outside the √-form range, come out as decimals — that does not mean there is no exact answer.",
  "Under DR or 'exact', a decimal answer scores 0 for the final mark."
 ],
 "source": [M + "basic_calculations/fraction_calculations.html", M + "basic_calculations/powers_power_roots_and_reciprocals.html (√ Form Calculation Range)", M + "changing_calculation_result_format/using_the_format_menu.html"]
})
lessons[-1]["steps"][-2] = S("[EXE]", "In MathI/MathO the result is shown as a reduced fraction or in √ form when it fits the √-form range; otherwise a decimal.")
lessons[-1]["example"]["display"] = "An exact √5 form equal to (3 + √5)/2; [FORMAT] > Decimal gives 2.618033989"
lessons[-1]["example"]["verified_note"] = "The decimal 2.618033989 is certain; the exact layout of the √ form on screen was not checked on a real unit."

# 3 ---------------------------------------------------------------------------
lessons.append({
 "id": "ans-iteration",
 "title": "The Ans key: chaining calculations and iterating",
 "when": {
  "text": "Any multi-step numerical answer where a rounded intermediate value would spoil the 3 s.f. final answer (examiners in June 2018 Paper 1 reported widespread over-rounding). Iteration x(n+1) = g(x(n)) is not an AS topic, but the same key sequence evaluates any recurrence quickly.",
  "refs": [R(2, "nov2020", "1(b)"), R(2, "jun2018", "6(iv)"), R(1, "jun2019", "7(c)")]
 },
 "steps": [
  S("Finish any calculation with [EXE]", "The result is stored in Ans automatically (Ans survives [AC] and switching off)."),
  S("Start the next line with an operator, e.g. [÷] 30 [EXE]", "The calculator inserts Ans before the operator: Ans÷30."),
  S("[Ans] anywhere in an expression", "Inserts the previous result, e.g. 789 − Ans."),
  S("Iteration: type the start value, [EXE]; type the formula using [Ans] for x(n), [EXE]; then keep pressing [EXE]", "Each [EXE] re-runs the formula on the latest Ans and shows the next term (Casio UK's manual shows x(n+1) = 1 + 1/x(n), x1 = 2, with [EXE] pressed three times)."),
  S("For iteration, set [SETTINGS] > Calc Settings > Input/Output > MathI/DecimalO first", "Every term is then shown as a decimal. In MathI/MathO the first term may appear as a surd (√5 here).", verified=False, check="Advice, not a manual procedure: confirm on your unit that repeated [EXE] in MathI/MathO keeps iterating after a surd result; MathI/DecimalO avoids the question."),
 ],
 "example": {
  "problem": "x(n+1) = √(2x(n) + 3), x(0) = 1. Find x(1) to x(4).",
  "keystrokes": "1 [EXE] ; [√] 2 [Ans] + 3 [EXE] ; [EXE] ; [EXE] ; [EXE]",
  "display": "2.236067977 (= √5), 2.733520798, 2.909818138, 2.969787244 (converging to 3)",
  "write_down": "x1 = 2.2361, x2 = 2.7335, x3 = 2.9098, x4 = 2.9698 (write each term, rounded, but let the calculator carry the full value)."
 },
 "pitfalls": [
  "After [FORMAT] has converted a result, pressing [EXE] cancels the conversion and shows the original result instead of iterating — use MathI/DecimalO for iteration.",
  "Ans changes after every [EXE], including after a quick side calculation; store a value you need later in a variable instead (next lesson).",
  "Retyping a rounded value (e.g. 2.24 instead of √5) is the usual source of a wrong 3 s.f. answer."
 ],
 "source": [M + "basic_calculations/using_memory_functions.html (Answer Memory)", UK + ", page 'What was the answer?' (iteration example)", M + "changing_calculation_result_format/using_the_format_menu.html (pressing EXE cancels conversion)"]
})

# 4 ---------------------------------------------------------------------------
lessons.append({
 "id": "store-recall",
 "title": "Storing and recalling values in variables A–F, x, y, z",
 "when": {
  "text": "Questions where a full-accuracy value is reused (a side from the cosine rule used again, a root substituted back, a parameter found in one part and used in the next).",
  "refs": [R(2, "nov2020", "1(a)"), R(2, "nov2020", "1(b)"), R(1, "jun2024", "8"), R(1, "jun2019", "7(c)")]
 },
 "steps": [
  S("Calculate the value, [EXE]", "Result on screen."),
  S("[VARIABLE], highlight A=, [OK], choose Store", "The displayed result is stored in A."),
  S("[VARIABLE]", "Shows the list A, B, C, D, E, F, x, y, z with their current values; [BACK] or [AC] closes it."),
  S("[SHIFT][4] (A) ; [SHIFT][5] (B)", "Types the letter A or B into an expression. Variable x is the [x] key (also [SHIFT][0])."),
  S("[VARIABLE], highlight A=, [OK], choose Recall", "Alternative way to insert A into the expression."),
  S("[VARIABLE], highlight A=, type a number, [EXE]", "Overwrites A with the number you type."),
  S("[SETTINGS] > Reset > Variable Memory > Yes", "Clears all variables and Ans."),
 ],
 "example": {
  "problem": "Triangle with sides 7.3 cm and 5.8 cm and included angle 41°. Find the third side c, then the angle opposite the 7.3 cm side.",
  "keystrokes": "[√] 7.3 [x²] + 5.8 [x²] − 2 × 7.3 × 5.8 [cos] 41 ) [▶] [EXE] ; [VARIABLE] > A= > [OK] > Store ; [SHIFT][cos] (cos⁻¹) ( 5.8 [x²] + [SHIFT][4](A) [x²] − 7.3 [x²] ) ÷ ( 2 × 5.8 × [SHIFT][4](A) ) ) [EXE]",
  "display": "c = 4.798040511, angle = 86.52743622",
  "write_down": "c² = 7.3² + 5.8² − 2(7.3)(5.8)cos 41°, c = 4.80 cm (3 s.f.); cos B = (5.8² + c² − 7.3²)/(2 × 5.8 × c), B = 86.5° — using the stored c, not 4.80."
 },
 "pitfalls": [
  "Only A ([SHIFT][4]) and B ([SHIFT][5]) shortcuts were confirmed in the manuals; for C–F use [VARIABLE] > Recall, or read the letter printed above the key on your own calculator.",
  "Variables keep their values after switching off — overwrite or reset rather than trusting an old value.",
  "The Table app overwrites variable x when it builds a table."
 ],
 "source": [M + "basic_calculations/using_memory_functions.html (Variables)", UK + ", page 'Saved something for later?' ([SHIFT][5] = B)", M + "using_calculator_apps/creating_a_number_table.html (table changes x)"]
})
lessons[-1]["steps"][3] = S("[SHIFT][4] (A) ; [SHIFT][5] (B)", "Types the letter A or B into an expression. Variable x is the [x] key (also [SHIFT][0]).")

# 5 ---------------------------------------------------------------------------
lessons.append({
 "id": "binomial-pd-cd",
 "title": "Binomial probabilities: Binomial PD and Binomial CD",
 "when": {
  "text": "Every Paper 1 has a binomial part: P(X = x) directly, P(X ≤ x) or P(X ≥ x) for a test. The mark schemes say 'BC' (by calculator) — no working needed, but the probability statement must be correct.",
  "refs": [R(1, "jun2018", "11(ii)"), R(1, "jun2026", "11(a)"), R(1, "jun2018", "12"), R(1, "jun2023", "11(a)"), R(1, "jun2023", "11(b)"), R(1, "jun2024", "13(b)")]
 },
 "steps": [
  S("[HOME], select the Distribution icon, [OK]", "The distribution menu: Binomial PD, Binomial CD, Normal PD, Normal CD, Inverse Normal, Poisson PD, Poisson CD (Normal and Poisson are not AS content)."),
  S("Highlight Binomial PD (for P(X = x)) or Binomial CD (for P(X ≤ x)), [OK]", "A second menu: List / Variable."),
  S("Choose Variable, [OK]", "Parameter screen for one value: x, N, p, then Execute."),
  S("x [EXE] N [EXE] p [EXE]", "N = number of trials n, p = probability of success. Values you enter are remembered (N and p are shared between PD and CD)."),
  S("With Execute highlighted, [OK]", "Result shown as p= … (Ans also holds it). [OK] again, [BACK] or [AC] returns to the parameter screen to change x."),
  S("For P(X ≥ x): use Binomial CD with x − 1, then in Calculate type 1 − [Ans]", "Binomial CD only gives P(X ≤ x). P(X ≥ k) = 1 − P(X ≤ k − 1); P(X < k) = P(X ≤ k − 1); P(X > k) = 1 − P(X ≤ k)."),
 ],
 "example": {
  "problem": "X ~ B(20, 0.35). Find (a) P(X = 7), (b) P(X ≤ 5), (c) P(X ≥ 10).",
  "keystrokes": "(a) Distribution > Binomial PD > Variable: 7 [EXE] 20 [EXE] 0.35 [EXE], [OK]. (b) [BACK] until the distribution menu shows, Binomial CD > Variable: 5 [EXE] 20 [EXE] 0.35 [EXE], [OK]. (c) Binomial CD with x = 9, [OK]; then [HOME] > Calculate: 1 − [Ans] [EXE]",
  "display": "(a) 0.1844011864 (b) 0.2453957451 (c) P(X ≤ 9) = 0.8782194136, so 1 − Ans = 0.1217805864",
  "write_down": "(a) P(X = 7) = 0.184 (b) P(X ≤ 5) = 0.245 (c) P(X ≥ 10) = 1 − P(X ≤ 9) = 0.122. Write P(X ≤ 9), never 'BinomialCD(9, 20, 0.35)'."
 },
 "pitfalls": [
  "P(X ≥ 10) is 1 − P(X ≤ 9), not 1 − P(X ≤ 10).",
  "Using Binomial PD (a single value) where the test needs a tail probability: jun2023 11(a) asks exactly why P(X = 50) is wrong.",
  "Casio states distribution results are accurate to 6 significant figures; that is more than the 3 s.f. needed.",
  "Using a probability as a percentage (p = 35) gives an error: p must be between 0 and 1.",
  "If you leave the Distribution app with [HOME], the parameters stay but any list data is deleted."
 ],
 "source": [M + "using_calculator_apps/distribution_calculations.html (General Procedure, Parameter List)"]
})
lessons[-1]["example"]["verified_note"] = "Probabilities checked with scipy.stats.binom. The 10-digit layout is inferred from the manual's Normal PD result screen ('p= 0.1760326634'); only 6 s.f. are guaranteed."

# 6 ---------------------------------------------------------------------------
lessons.append({
 "id": "critical-region",
 "title": "Finding a critical (rejection) region by tabulating Binomial CD",
 "when": {
  "text": "'Find the rejection region' questions: the mark scheme needs BOTH boundary probabilities seen, e.g. nov2021 12(c) required P(X ≤ 4) = 0.0643 and P(X ≤ 3) = 0.0238.",
  "refs": [R(1, "nov2021", "12(c)"), R(1, "jun2026", "11(b)(i)")]
 },
 "steps": [
  S("[HOME] > Distribution > Binomial CD > List, [OK]", "The list screen opens with an x column (up to 45 values)."),
  S("Type the candidate x values: e.g. 3 [EXE] 4 [EXE] 5 [EXE] 6 [EXE] 7 [EXE]", "Each value goes into the next row."),
  S("[OK]", "Parameter screen: N, p, Execute."),
  S("N [EXE] p [EXE], then [OK] with Execute highlighted", "The list screen returns with a P column: P(X ≤ x) for every x."),
  S("Read down the column to where the probability crosses the significance level", "Lower tail: the largest c with P(X ≤ c) ≤ α. Upper tail: the smallest c with P(X ≥ c) = 1 − P(X ≤ c − 1) ≤ α."),
  S("To change values: move to a cell, type, [EXE]; [TOOLS] > Edit > Delete All clears the list", "Editing any cell clears the P column; run Execute again."),
 ],
 "example": {
  "problem": "X ~ B(25, 0.4). H0: p = 0.4, H1: p < 0.4, 5% level. Find the critical region. (Also: the two-tailed 5% region.)",
  "keystrokes": "Distribution > Binomial CD > List: 3 [EXE] 4 [EXE] 5 [EXE] 6 [EXE] 7 [EXE] [OK] 25 [EXE] 0.4 [EXE] [OK]. For the upper tail use x = 13, 14, 15 in the list.",
  "display": "P column: 0.002366 (x=3), 0.009470 (x=4), 0.029362 (x=5), 0.073565 (x=6), 0.153551 (x=7); upper tail: P(X ≤ 13) = 0.922199, P(X ≤ 14) = 0.965608, P(X ≤ 15) = 0.986831",
  "write_down": "P(X ≤ 5) = 0.0294 < 0.05 and P(X ≤ 6) = 0.0736 > 0.05, so the critical region is X ≤ 5. Two-tailed at 5% (2.5% each tail): P(X ≤ 4) = 0.00947, P(X ≤ 5) = 0.0294 > 0.025 so lower region X ≤ 4; P(X ≥ 16) = 1 − 0.9868 = 0.0132, P(X ≥ 15) = 1 − 0.9656 = 0.0344 > 0.025 so upper region X ≥ 16. Critical region: X ≤ 4 or X ≥ 16."
 },
 "pitfalls": [
  "Showing only the probability inside the region loses a mark: quote the one just outside too.",
  "For a two-tailed test compare each tail with half the significance level (jun2026 11(b)(i) rejected comparison with 0.05).",
  "The region is a set of values of X (X ≤ 5), not a probability.",
  "The P column on screen shows a rounded value; scroll to a cell to see the full value at the bottom of the screen."
 ],
 "source": [M + "using_calculator_apps/distribution_calculations.html (List Screen, Editing the List Screen Contents)"]
})
lessons[-1]["steps"][-1] = S("To change values: move to a cell, type, [EXE]; [TOOLS] > Edit > Delete All clears the list", "Editing any cell clears the P column; run Execute again.")
lessons[-1]["pitfalls"][-1] = "The P column cells show a shortened value; the value in the highlighted cell is shown in full at the bottom of the list screen."

# 7 ---------------------------------------------------------------------------
lessons.append({
 "id": "one-var-stats",
 "title": "One-variable statistics from a list or a frequency table",
 "when": {
  "text": "Mean and standard deviation from raw data or a (grouped) frequency table. OCR's sd is the population form √(Σx²/n − x̄²) — σx on the calculator. In jun2022 8(b) the scheme accepted only 7.93 (σx) and listed the sample value 8.36 (sx) as an error.",
  "refs": [R(1, "jun2022", "8(b)"), R(1, "jun2023", "10(b)(i)"), R(1, "jun2024", "11(a)(ii)"), R(1, "jun2019", "9(a)"), R(1, "jun2026", "10(b)"), R(1, "jun2023", "10(c)")]
 },
 "steps": [
  S("[HOME] > Statistics icon, [OK], choose 1-Variable, [OK]", "The Statistics Editor opens with an x column."),
  S("For a frequency table: [TOOLS] > Frequency > On, then [AC]", "A Freq column appears next to x. (Changing this setting deletes the data already entered.)"),
  S("Type the values down the x column: value [EXE] value [EXE] …", "For grouped data, type the class midpoints."),
  S("Move to the top of the Freq column with the cursor keys and type the frequencies, each followed by [EXE]", "Frequencies line up with their x values."),
  S("[OK], choose 1-Var Results, [OK]", "List: x̄, Σx, Σx², σ²x, σx, s²x, then sx, n, min(x), Q1, Med, Q3, max(x). Scroll with [▼]."),
  S("[BACK] or [AC]", "Back to the editor to correct data (move to a cell, retype, [EXE]; [DEL] deletes a row)."),
  S("Alternative: [OK] > Statistics Calc, then [CATALOG] > Statistics > Mean/Var/Dev… > σx [EXE]", "Puts a single statistic into a calculation (e.g. x̄ + 2σx for an outlier limit)."),
 ],
 "example": {
  "problem": "(a) Data 12, 15, 9, 20, 14, 17, 11: find the mean and standard deviation. (b) Frequency table x = 0, 1, 2, 3, 4 with f = 5, 9, 8, 5, 3: find the mean and sd.",
  "keystrokes": "(a) Statistics > 1-Variable: 12 [EXE] 15 [EXE] 9 [EXE] 20 [EXE] 14 [EXE] 17 [EXE] 11 [EXE] [OK] > 1-Var Results. (b) [TOOLS] > Edit > Delete All; [TOOLS] > Frequency > On, [AC]; x: 0 [EXE] 1 [EXE] 2 [EXE] 3 [EXE] 4 [EXE]; Freq: 5 [EXE] 9 [EXE] 8 [EXE] 5 [EXE] 3 [EXE]; [OK] > 1-Var Results",
  "display": "(a) x̄ = 14, Σx = 98, Σx² = 1456, σx = 3.464101615, sx = 3.741657387, n = 7. (b) x̄ = 1.733333333, Σx = 52, Σx² = 134, σx = 1.20922381, sx = 1.2298958, n = 30",
  "write_down": "(a) mean = 14, sd = 3.46 (3 s.f.). (b) mean = 52/30 = 1.73, sd = √(134/30 − 1.7333²) = 1.21. If the question says 'using the formula' or gives Σ values, write the formula line — an answer only scored SC B1 in jun2024 11(a)(ii)."
 },
 "pitfalls": [
  "σx (divide by n) is OCR's sd; sx (divide by n − 1) is wrong for H230.",
  "Grouped data: use midpoints and say the answers are estimates; the calculator's quartiles and median of midpoints are NOT the interpolated quartiles a grouped question wants.",
  "Quartiles: the user's guide does not state the rule the CW uses for Q1/Q3, and OCR may use a different convention — find quartiles from the ordered data by hand and use Q1/Q3 on screen only as a rough check.",
  "Leaving Freq on with blank/zero frequencies, or forgetting to switch it on so each midpoint is counted once.",
  "Old data stays in the editor: [TOOLS] > Edit > Delete All before a new question."
 ],
 "source": [M + "using_calculator_apps/statistical_calculations.html (Freq column, 1-Var Results, List of Statistical Value Variables, formulas for σx and sx)"]
})
lessons[-1]["example"]["verified_note"] = "Values checked with Python statistics.pstdev/stdev. Display layout (labels and order) taken from the manual's 1-Var Results screens; the exact digits shown for 1.733… and 1.209… were not checked on a unit."

# 8 ---------------------------------------------------------------------------
lessons.append({
 "id": "two-var-stats",
 "title": "Two-variable statistics (only as a check)",
 "when": {
  "text": "AS questions on scatter diagrams ask you to describe or interpret correlation, comment on a regression line that is given, or explain causation; you are never asked to calculate a regression equation or a correlation coefficient. The 2-Variable mode is at most a check of means or of a value you read off a given line.",
  "refs": [R(1, "jun2023", "12(a)"), R(1, "jun2025", "9(b)"), R(1, "nov2020", "9(e)")]
 },
 "steps": [
  S("[HOME] > Statistics, [OK], choose 2-Variable, [OK]", "Editor with x and y columns."),
  S("x values [EXE] …, then [▼]/[▶] to the top of the y column, y values [EXE] …", "Pairs line up row by row."),
  S("[OK] > 2-Var Results", "x̄, Σx, …, ȳ, Σy, … and the other sums."),
  S("[OK] > Reg Results > y=a+bx", "a, b and r for the least-squares line — beyond AS; use only to check that a given line looks right."),
 ],
 "example": {
  "problem": "Pairs (2, 3), (4, 6), (5, 6), (7, 9), (9, 11). Check the mean point and the sign/strength of correlation described in words.",
  "keystrokes": "Statistics > 2-Variable: 2 [EXE] 4 [EXE] 5 [EXE] 7 [EXE] 9 [EXE] [▼] [▶] 3 [EXE] 6 [EXE] 6 [EXE] 9 [EXE] 11 [EXE] [OK] > 2-Var Results; [OK] > Reg Results > y=a+bx",
  "display": "x̄ = 5.4, ȳ = 7; r = 0.9906738874",
  "write_down": "'Strong positive correlation: as x increases, y tends to increase.' Do not quote r or a regression equation unless the question gives them."
 },
 "pitfalls": [
  "Correlation does not imply causation — the common AS question (jun2025 9(b)).",
  "Do not extrapolate a given regression line beyond the data range without saying it is unreliable."
 ],
 "source": [M + "using_calculator_apps/statistical_calculations.html (Example 4, 2-Var Results, Reg Results)"]
})
lessons[-1]["steps"][1] = S("x values [EXE] …, then [▼] [▶] to move to the y column, y values [EXE] …", "Pairs line up row by row (the manual's example uses 170 [EXE] 179 [EXE] 173 [EXE] [▼] [▶] 66 [EXE] …).")

# 9 ---------------------------------------------------------------------------
lessons.append({
 "id": "equation-app",
 "title": "Equation app: quadratic/cubic solver and simultaneous equations — as a check under DR",
 "when": {
  "text": "Solving quadratics, disguised quadratics, cubics after the factor theorem, and simultaneous linear equations. Under 'In this question you must show detailed reasoning' a calculator-only answer scores 0: jun2024 P2 11(b) solving the cubic directly earned no method mark. The examiners' report for jun2019 P2 6(b) notes the solver may be used if the substitution and roots are shown — but the safe habit is to factorise / use the formula on paper and let the app confirm.",
  "refs": [R(2, "jun2022", "2"), R(1, "jun2024", "7(b)"), R(1, "jun2019", "3(a)(ii)"), R(2, "jun2024", "11(b)"), R(2, "jun2019", "6(b)"), R(1, "jun2026", "8"), R(1, "nov2020", "6(b)")]
 },
 "steps": [
  S("[HOME] > Equation icon, [OK]", "Equation menu: Simul Equation, Polynomial, Solver."),
  S("Polynomial > ax²+bx+c (or ax³+bx²+cx+d), [OK]", "Coefficient Editor."),
  S("a [EXE] b [EXE] c [EXE] (negative numbers with [SHIFT][−] (−))", "Coefficients entered; [AC] here clears all coefficients to 0."),
  S("[EXE]", "x1 = … shown (exact surd form in MathI/MathO, e.g. −1+√3)."),
  S("[▼] (or [EXE]) repeatedly", "x2 = …, then for a quadratic the 'Min of y=ax²+bx+c' (or Max) x- and y-coordinates — a free check on completing the square; for a cubic, local max/min coordinates if they exist."),
  S("[TOOLS] > Complex Roots > Off, [AC]", "Then a quadratic with no real roots shows 'No Real Roots' instead of complex numbers (the default is On, which shows complex roots — not AS content)."),
  S("Simul Equation > 2 Unknowns, [OK]; enter a1 [EXE] b1 [EXE] c1 [EXE] a2 [EXE] b2 [EXE] c2 [EXE]; [EXE]", "For a1x + b1y = c1, a2x + b2y = c2: shows x = …, then [▼] for y = …"),
 ],
 "example": {
  "problem": "(a) Solve x² − 4x − 1 = 0 (DR). (b) Solve 3x + 2y = 7, x − 4y = 7. (c) Check the roots of x³ − 2x² − 5x + 6 = 0.",
  "keystrokes": "(a) Equation > Polynomial > ax²+bx+c: 1 [EXE] [SHIFT][−] 4 [EXE] [SHIFT][−] 1 [EXE] [EXE] [▼] [▼] [▼]. (b) Equation > Simul Equation > 2 Unknowns: 3 [EXE] 2 [EXE] 7 [EXE] 1 [EXE] [SHIFT][−] 4 [EXE] 7 [EXE] [EXE] [▼]. (c) Polynomial > ax³+bx²+cx+d: 1 [EXE] [SHIFT][−] 2 [EXE] [SHIFT][−] 5 [EXE] 6 [EXE] [EXE] [▼] [▼]",
  "display": "(a) x1 = 2+√5, x2 = 2−√5, Min of y: x = 2, y = −5. (b) x = 3, y = −1. (c) the three roots 3, 1 and −2 (order on screen may differ)",
  "write_down": "(a) (x − 2)² − 5 = 0, x − 2 = ±√5, x = 2 ± √5 (or the formula with the substitution shown: x = (4 ± √(16 + 4))/2). (b) Show the elimination: 3x + 2y = 7 and 2x − 8y = 14 … x = 3, y = −1. (c) f(1) = 0 so (x − 1) is a factor; x³ − 2x² − 5x + 6 = (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2); x = 1, 3, −2."
 },
 "pitfalls": [
  "Writing 'x1 = 2+√5' style calculator output with no method under DR scores 0 or only a B mark.",
  "Disguised quadratics (in √x, e^x, sin x, x³): the app solves for the substituted variable; you must still write the substitution, reject impossible values (√x < 0, e^x ≤ 0, |sin x| > 1) and convert back.",
  "Entering − with the subtract key instead of [SHIFT][−] in the Coefficient Editor — the manual always uses [SHIFT][−] (−) for negatives.",
  "Solver (Newton's method) returns only one root and depends on the starting value — not suitable for 'find all solutions'."
 ],
 "source": [M + "using_calculator_apps/equation_calculations.html"]
})
lessons[-1]["steps"][2] = S("a [EXE] b [EXE] c [EXE] — negative numbers with [SHIFT][−] (the (−) sign)", "Coefficients entered; [AC] while the Coefficient Editor is shown clears all coefficients to 0.")
lessons[-1]["example"]["verified_note"] = "Roots checked with numpy. The 2-unknown editor order (a, b, c per row) is inferred from the manual's 3-unknown example (a, b, c, d per row)."
lessons[-1]["steps"][6]["check"] = "The manual only shows 3 Unknowns keystrokes; the 2 Unknowns editor is assumed to take a1, b1, c1, a2, b2, c2 in the same row-by-row order."
lessons[-1]["steps"][6]["verified"] = False

# 10 --------------------------------------------------------------------------
lessons.append({
 "id": "table-app",
 "title": "Table app: checking sketches, roots and trig solutions in an interval",
 "when": {
  "text": "Checking a sketch (intercepts, sign changes, turning points), checking that you have every solution of a trig equation in the given interval, and finding the ranges for a trig inequality from a graph.",
  "refs": [R(1, "jun2018", "6(i)"), R(2, "jun2019", "6(b)"), R(1, "jun2018", "3(ii)"), R(1, "jun2022", "4(b)"), R(2, "specimen", "2"), R(2, "nov2021", "5(b)")]
 },
 "steps": [
  S("[HOME] > Table icon, [OK]", "The number table screen (x, f(x), g(x) columns)."),
  S("[TOOLS] > Table Type > f(x), then [AC]", "One function only — allows up to 45 rows (30 rows with f(x)/g(x))."),
  S("[TOOLS] > Define f(x)/g(x) > Define f(x), type the expression using [x], [EXE]", "f(x) stored. ([f(x)] > Define f(x) does the same.)"),
  S("[TOOLS] > Table Range: Start [EXE] End [EXE] Step [EXE]", "Range screen with Start, End, Step and Execute."),
  S("[EXE] (Execute)", "The table appears; scroll with [▲]/[▼]. Typing a value in the x column and [EXE] adds that row."),
  S("For trig: check Angle Unit = Degree first (D in status bar)", "Changing the angle unit does not update an existing table — use [TOOLS] > Recalculate."),
 ],
 "example": {
  "problem": "Check the solutions of 2 sin x − 1 = 0 for 0° ≤ x ≤ 360° and where 2 sin x − 1 > 0.",
  "keystrokes": "Table: [TOOLS] > Table Type > f(x), [AC]; [TOOLS] > Define f(x)/g(x) > Define f(x): 2 [sin] [x] ) − 1 [EXE]; [TOOLS] > Table Range: 0 [EXE] 360 [EXE] 30 [EXE]; [EXE]",
  "display": "x: 0, 30, 60, 90, 120, 150, 180, … ; f(x): −1, 0, 0.7320508076, 1, 0.7320508076, 0, −1, −2, −2.732…, −3, −2.732…, −2, −1",
  "write_down": "sin x = 1/2, x = 30° (principal value) and x = 180° − 30° = 150°. Positive between: 30° < x < 150°. (The table only confirms; the solution comes from the algebra and the CAST/graph reasoning.)"
 },
 "pitfalls": [
  "A step that is too big can jump over two close roots or a turning point — refine the range around a sign change.",
  "Table generation overwrites variable x.",
  "Leaving the app with [HOME] discards the table and range; pressing [ON] also deletes the f(x)/g(x) definitions.",
  "More than 45 rows (or 30 with two functions) gives Range ERROR: increase the step."
 ],
 "source": [M + "using_calculator_apps/creating_a_number_table.html", M + "technical_information/errors.html (Range ERROR)"]
})
lessons[-1]["example"]["verified_note"] = "Values computed in Python. Whether the CW shows exactly 0 (rather than a tiny value) at x = 30 and 150 was not checked on a unit."

# 11 --------------------------------------------------------------------------
lessons.append({
 "id": "derivative-integral-checks",
 "title": "Numerical derivative at a point and definite integral — checks only",
 "when": {
  "text": "Checking a gradient, a stationary point or a definite integral you have worked out by hand. 'Show that', 'Determine' and DR integrals need the integration and substitution of limits written out; an 'answer from calculator without integration working' is a recorded error.",
  "refs": [R(1, "jun2023", "5"), R(1, "jun2023", "4(b)"), R(2, "jun2023", "8"), R(1, "nov2020", "5(c)"), R(2, "jun2019", "10(b)"), R(1, "jun2025", "2")]
 },
 "steps": [
  S("[CATALOG] > Func Analysis > Derivative(d/dx)", "Template d/dx( □ )|x=□ (in MathI)."),
  S("Type f(x) using [x], [▶] to the x= box, type the value, [EXE]", "Approximate f'(a). For trig functions inside, the manual says to use Radian mode."),
  S("[CATALOG] > Func Analysis > Integration(∫)", "Template ∫ □ dx with lower and upper limit boxes."),
  S("Type f(x), [▼] lower limit, [▲] upper limit, [EXE]", "Numerical value of the definite integral (Gauss–Kronrod)."),
  S("[CATALOG] > Func Analysis > Summation(Σ)", "Σ template, available but not needed at AS."),
 ],
 "example": {
  "problem": "Check (a) dy/dx at x = 2 for y = x³ − 4x, (b) ∫₁³ (x² + 1) dx, (c) why ∫₋₂² (x³ − 4x) dx is not the area between y = x³ − 4x and the x-axis.",
  "keystrokes": "(a) [CATALOG] > Func Analysis > Derivative(d/dx): [x] [x^□] 3 [▶] − 4 [x] [▶] 2 [EXE]. (b) [CATALOG] > Func Analysis > Integration(∫): [x] [x²] + 1 [▼] 1 [▲] 3 [EXE]. (c) Integration(∫): [x] [x^□] 3 [▶] − 4 [x] [▼] [SHIFT][−] 2 [▲] 2 [EXE], then again with limits 0 and 2",
  "display": "(a) 8 (b) 10.66666667 (= 32/3) (c) 0 over [−2, 2]; −4 over [0, 2]",
  "write_down": "(a) dy/dx = 3x² − 4 = 3(4) − 4 = 8. (b) [x³/3 + x]₁³ = (9 + 3) − (1/3 + 1) = 32/3. (c) The curve is below the axis for 0 < x < 2, so the areas cancel; total area = 2 × |∫₀² (x³ − 4x) dx| = 2 × 4 = 8 (jun2023 P1 Q5, DR)."
 },
 "pitfalls": [
  "A numerical integral across a root adds positive and negative parts — always sketch first and split at the roots for an area.",
  "Derivative/integral of trig expressions: the manual requires Radian mode — remember to switch back to Degree for the rest of the paper.",
  "The derivative is approximate and can fail near points of discontinuity or where the gradient is not defined.",
  "Never write d/dx(…)|x=2 = 8 as your working; it scores nothing as a method."
 ],
 "source": [M + "advanced_calculations/function_analysis.html (Derivative, Integration, Summation)"]
})
lessons[-1]["steps"][1]["check"] = "After [x][x^□]3 you need [▶] to leave the exponent before typing −4x; then a further [▶] moves to the x= box. Confirm the cursor position on your unit."
lessons[-1]["steps"][1]["verified"] = False
lessons[-1]["example"]["verified_note"] = "Values checked with scipy.integrate.quad and a central difference. Whether (b) appears as 32/3 or 10.66666667 in MathI/MathO was not checked."

# 12 --------------------------------------------------------------------------
lessons.append({
 "id": "logs-exp",
 "title": "Logs to any base, e and ln",
 "when": {
  "text": "Exponential models and equations (find t, find x = ln …), log equations (DR: laws of logs must be shown), and evaluating e^(kx) or gradients k·e^(kx).",
  "refs": [R(1, "jun2023", "4(a)"), R(1, "jun2022", "6(a)(ii)"), R(2, "jun2018", "6(iv)"), R(1, "jun2024", "1"), R(1, "jun2025", "6(a)"), R(1, "jun2026", "7(b)"), R(2, "jun2025", "8(b)")]
 },
 "steps": [
  S("[log_□] base [▶] number [EXE]", "log to any base, e.g. log₂16 = 4 (MathI only)."),
  S("[SHIFT][x²] (log) number ) [EXE]", "log₁₀; or log(a, b) with a comma ([SHIFT][)]) for base a."),
  S("[SHIFT][log_□] (ln) number ) [EXE]", "Natural log."),
  S("[SHIFT][8] (e) [x^□] exponent [▶]", "e raised to a power (e is [SHIFT][8]; π is [SHIFT][7])."),
  S("[SHIFT][)] (,)", "The comma used to separate arguments."),
 ],
 "example": {
  "problem": "(a) Evaluate log₃ 20. (b) Solve e^(3x) = 10. (c) Check: substitute back.",
  "keystrokes": "(a) [log_□] 3 [▶] 20 [EXE]. (b) [SHIFT][log_□](ln) 10 ) ÷ 3 [EXE]; store in A. (c) [SHIFT][8](e) [x^□] 3 [SHIFT][4](A) [▶] [EXE]",
  "display": "(a) 2.726833028 (b) 0.7675283643 (c) 10",
  "write_down": "(a) log₃20 = ln 20 / ln 3 = 2.73. (b) 3x = ln 10, x = (1/3) ln 10 = 0.768 (3 s.f.). Give the exact form (1/3) ln 10 when asked for an exact answer."
 },
 "pitfalls": [
  "Forgetting the closing bracket: ln 10 ÷ 3 typed as ln(10 ÷ 3 gives 1.20.",
  "Under DR log equations must use the laws of logs on paper; the calculator only checks the final x (e.g. jun2024 P1 Q1, x = 10).",
  "Rejecting impossible solutions (log of a negative) is part of the method — the calculator will just give Math ERROR."
 ],
 "source": [M + "advanced_calculations/function_analysis.html (Logarithm, Natural Logarithm)", M + "basic_calculations/pi_base-e.html", M + "advanced_calculations/others.html (comma, minus sign)"]
})
lessons[-1]["example"]["verified_note"] = "Values checked in Python. Exact on-screen form for (a) (decimal vs unevaluated log) not checked on a unit."

# 13 --------------------------------------------------------------------------
lessons.append({
 "id": "trig-inverse",
 "title": "Trig in degrees, inverse trig (principal values), then the other solutions by hand",
 "when": {
  "text": "Every trig equation: the calculator gives ONE principal value; the other solutions in the interval come from symmetry (CAST or the graph). Examiners: 'most found 3φ = 60° but not the second value 240°'.",
  "refs": [R(1, "jun2018", "3(i)"), R(1, "jun2018", "3(ii)"), R(1, "jun2022", "4(a)"), R(1, "jun2023", "1(b)"), R(2, "jun2018", "7(ii)"), R(2, "nov2021", "5(b)"), R(1, "jun2023", "8")]
 },
 "steps": [
  S("Check D (Degree) in the status bar", "If R shows: [SETTINGS] > Calc Settings > Angle Unit > Degree."),
  S("[sin] angle ) [EXE]", "sin, cos, tan open a bracket automatically; close it before continuing."),
  S("[SHIFT][sin] (sin⁻¹) value ) [EXE] ; [SHIFT][cos] (cos⁻¹) ; [SHIFT][tan] (tan⁻¹)", "Principal value: sin⁻¹ and tan⁻¹ in −90° to 90°, cos⁻¹ in 0° to 180°."),
  S("sin² x: [sin] x ) [x²]", "The manual's FAQ: type sin(30)² for sin²30."),
  S("[FORMAT] > Sexagesimal", "Converts a decimal angle to degrees-minutes-seconds if ever needed."),
 ],
 "example": {
  "problem": "Solve sin x = −0.4 for 0° ≤ x < 360°, and tan x = 2.5 for 0° ≤ x < 360°.",
  "keystrokes": "[SHIFT][sin] [SHIFT][−] 0.4 ) [EXE] ; [SHIFT][tan] 2.5 ) [EXE]",
  "display": "−23.57817848 ; 68.19859051",
  "write_down": "sin⁻¹(−0.4) = −23.6° (outside the range). Solutions: x = 180° + 23.6° = 203.6° and x = 360° − 23.6° = 336.4°. tan x = 2.5: x = 68.2° or 68.2° + 180° = 248.2°. For tan 3p = √3 with 0 ≤ p < 90°, first widen the range: 0 ≤ 3p < 270°."
 },
 "pitfalls": [
  "The calculator never gives the second solution — the main lost mark in trig questions.",
  "For multiple angles (sin 2θ, tan 3p) solve for the compound angle over the stretched range, then divide.",
  "Values like sin⁻¹(1.2) give Math ERROR: reject them in writing (|sin x| ≤ 1).",
  "Answers to 1 d.p. in degrees unless exact (30°, 150°)."
 ],
 "source": [M + "advanced_calculations/hyperbolic_trigonometric.html (Trigonometric Functions)", M + "frequently_asked_questions/frequently.html (sin² x)", M + "advanced_calculations/angle_unit.html"]
})

# 14 --------------------------------------------------------------------------
lessons.append({
 "id": "hypothesis-p-value",
 "title": "Checking a binomial hypothesis-test p-value",
 "when": {
  "text": "Every one-tailed or two-tailed binomial test on Paper 1. The mark scheme needs: the tail probability in the direction of H1 (not P(X = x)), the comparison with α (or α/2 for two-tailed), and a non-definite conclusion in context.",
  "refs": [R(1, "jun2018", "12"), R(1, "jun2023", "11(b)"), R(1, "jun2025", "12(b)"), R(1, "jun2024", "13(b)"), R(1, "nov2020", "10(a)"), R(1, "jun2026", "11(b)(i)"), R(1, "jun2022", "9(b)")]
 },
 "steps": [
  S("Decide the tail from H1", "H1: p < p0 → P(X ≤ x). H1: p > p0 → P(X ≥ x) = 1 − P(X ≤ x − 1). H1: p ≠ p0 → the tail on the side of the observed value, compared with α/2."),
  S("[HOME] > Distribution > Binomial CD > Variable; x [EXE] N [EXE] p [EXE]; [OK]", "P(X ≤ x)."),
  S("For an upper tail enter x − 1, then [HOME] > Calculate: 1 − [Ans] [EXE]", "P(X ≥ x)."),
 ],
 "example": {
  "problem": "X ~ B(40, 0.25) under H0: p = 0.25; H1: p > 0.25; 5% level; observed X = 16.",
  "keystrokes": "Distribution > Binomial CD > Variable: 15 [EXE] 40 [EXE] 0.25 [EXE] [OK]; [HOME] > Calculate: 1 − [Ans] [EXE]",
  "display": "P(X ≤ 15) = 0.9737551159; 1 − Ans = 0.02624488408",
  "write_down": "H0: p = 0.25, H1: p > 0.25, where p is the population proportion … Under H0, X ~ B(40, 0.25). P(X ≥ 16) = 1 − P(X ≤ 15) = 0.0262 < 0.05, so reject H0. There is sufficient evidence to suggest that the proportion is greater than 0.25."
 },
 "pitfalls": [
  "Comparing P(X = 16) with 0.05 (jun2023 11(a)).",
  "Two-tailed: compare with 0.025 at 5% (jun2026 11(b)(i)).",
  "Definite conclusions ('this proves…') lose the last mark; say 'evidence to suggest'.",
  "Define p as the population proportion/probability, in context."
 ],
 "source": [M + "using_calculator_apps/distribution_calculations.html", M + "basic_calculations/using_memory_functions.html (Ans)"]
})

# 15 --------------------------------------------------------------------------
lessons.append({
 "id": "common-errors",
 "title": "Common calculator errors and how to avoid them",
 "when": {
  "text": "All papers. Each of these errors is recorded in the H230 mark schemes or examiners' reports.",
  "refs": [R(1, "nov2021", "1(a)"), R(2, "nov2020", "1(a)"), R(2, "jun2023", "3(c)"), R(1, "jun2022", "8(b)"), R(1, "jun2018", "12"), R(1, "jun2024", "13(b)")]
 },
 "steps": [
  S("Radian mode: look for D in the status bar before trig", "[SETTINGS] > Calc Settings > Angle Unit > Degree."),
  S("Negative numbers: [SHIFT][−] gives the (−) sign; bracket a negative before squaring: ( [SHIFT][−] 3 ) [x²]", "−3² = −9 but (−3)² = 9 (manual: the negative sign has lower priority than x²)."),
  S("Close every function bracket: sin(, cos(, ln(, log( open a bracket", "e.g. [sin] 30 ) [x²] is sin²30; without ) you get sin(30²)."),
  S("Keep full accuracy: use Ans or store in A–F; round only the final answer", "See the Ans and variables lessons."),
  S("σx (OCR) vs sx", "OCR's standard deviation divides by n."),
  S("P(X < x) = P(X ≤ x − 1); P(X ≥ x) = 1 − P(X ≤ x − 1)", "Binomial CD only gives P(X ≤ x)."),
  S("Fractions: [▶] out of the template", "Otherwise the rest of the expression is in the denominator."),
  S("After an error message: [OK], [BACK] or [AC]", "The cursor goes to the place where the error occurred so you can fix it."),
 ],
 "example": {
  "problem": "Four classic slips with their correct values.",
  "keystrokes": "(1) Radian mode: [sin] 30 ) [EXE]. (2) [SHIFT][−] 3 [x²] [EXE] vs ( [SHIFT][−] 3 ) [x²] [EXE]. (3) X ~ B(20, 0.35): Binomial CD with x = 4 vs x = 5. (4) Rounding x = (1/3) ln 10 to 0.77 then evaluating [SHIFT][8](e) [x^□] 3 × 0.77 [▶] [EXE]",
  "display": "(1) −0.9880316241 instead of 0.5. (2) −9 vs 9. (3) P(X ≤ 4) = 0.1181965594 = P(X < 5) vs P(X ≤ 5) = 0.2453957451. (4) 10.07442466 instead of 10",
  "write_down": "Write the probability statement with the correct inequality (P(X < 5) = P(X ≤ 4) = 0.118), and quote more figures than you need before rounding to 3 s.f."
 },
 "pitfalls": [
  "jun2022 8(b): sd 8.36 (sample, n − 1) instead of 7.93 lost the mark.",
  "Typing 1/2x for 1/(2x): the fraction template avoids this ambiguity.",
  "Copying a calculator-format answer such as 1.2×10⁻³ written as '1.2E-3' or 'x1=' into your script: write normal notation.",
  "Using an old list/frequency table still in the Statistics or Distribution app: Delete All first."
 ],
 "source": [M + "technical_information/calculation_priority_sequence.html", M + "inputting_expressions_and_values/basic_input_rules.html", M + "technical_information/errors.html", M + "calculator_apps_and_menus/using_the_settings_menu.html"]
})
lessons[-1]["pitfalls"][2] = "Copying calculator notation such as 'x1=' or a Casio menu name (BinomialCD) into your script: write standard notation (x = 2 ± √5, P(X ≤ 9) = 0.878, 1.2 × 10⁻³)."

data = {
 "model": "Casio fx-991CW",
 "intro": "Lessons for the Casio fx-991CW (ClassWiz CW series) focused on what OCR AS Mathematics A (H230) papers actually need. The CW has no MODE or S⇔D key: you choose an app from the HOME screen (Calculate, Statistics, Distribution, Spreadsheet, Table, Equation, Inequality, Complex, Base-N, Matrix, Vector, Ratio, Math Box), change settings with SETTINGS, convert results with FORMAT, find functions in CATALOG and app tools in TOOLS. Keys are written in square brackets with Casio's names: [HOME], [SETTINGS], [OK], [EXE], [AC], [BACK], [SHIFT], [TOOLS], [CATALOG], [VARIABLE], [FORMAT], [f(x)], [x] (the variable x), [Ans], [DEL], the cursor keys [▲][▼][◀][▶] around [OK], [□/□] (fraction), [√], [x²], [x^□] (power), [log_□] (log with base). A function printed above a key is written [SHIFT][key] (name), e.g. [SHIFT][7] (π), [SHIFT][8] (e), [SHIFT][log_□] (ln), [SHIFT][−] (the negative sign), [SHIFT][)] (comma), [SHIFT][EXE] (≈, decimal result). Menu paths are written A > B > C: highlight each item with the cursor keys and press [OK]. Every key sequence was taken from Casio's official fx-570CW/fx-991CW User's Guide (or Casio UK's fx-991CW interactive manual); steps marked verified: false could not be confirmed there and say what to check on your own calculator. All example numbers were checked in Python.",
 "key_legend": {
  "[HOME]": "house key: list of apps", "[SETTINGS]": "slider key: Calc Settings / System Settings / Reset", "[OK]": "centre of the cursor pad: confirm a menu item", "[EXE]": "execute / enter a value", "[AC]": "clear, close a menu", "[BACK]": "return arrow: go up a menu level / edit the last calculation", "[TOOLS]": "three-dot key: tools for the current app", "[CATALOG]": "book key: all functions by category", "[VARIABLE]": "variables list A–F, x, y, z", "[FORMAT]": "convert the displayed result (Standard/Decimal/…)", "[f(x)]": "define/use f(x) and g(x)", "[SHIFT][−]": "(−) negative sign", "[SHIFT][EXE]": "≈ decimal result"
 },
 "exam_rules": [
  "The fx-991CW is allowed in both H230 papers: it is a scientific calculator with no computer algebra. Check the current JCQ 'Instructions for conducting examinations' each year; do not bring stored notes, and a reset ([SETTINGS] > Reset > Initialize All) before the exam is good practice.",
  "'In this question you must show detailed reasoning' (DR): an answer that relies on calculator technology scores 0 (or only a special-case mark). Under DR, show the factorisation/formula/completing the square, the laws of logs, the rationalising step, the integration with limits substituted — the calculator is only a check. Examples: jun2018 P2 Q8, jun2023 P2 Q2, jun2024 P2 11(b), jun2025 P2 Q2.",
  "'Determine' and 'Show that' also remove the 'correct answer implies method' rule: write each step. 'Find', 'Calculate' and 'Write down' allow calculator answers (jun2022 P1 8(b) mean and sd by calculator scored full marks) — but showing the method still earns method marks if the final value is wrong.",
  "When the route is specified ('using the expansion', 'using the formula', 'hence') the calculator cannot replace it: nov2020 P1 4(b) computed directly on the calculator instead of through the expansion scored 0; jun2024 P1 11(a)(ii) sd by formula with answer only gave SC B1.",
  "Exact answers ('exact', 'in the form a + b√c', 'in terms of ln') must not be decimals; use MathI/MathO and FORMAT > Standard to see the exact form, but write the algebra.",
  "Binomial probabilities may be found directly on the calculator (mark schemes say 'BC'), but write the probability in standard notation: P(X ≤ 9) = 0.878, P(X ≥ 10) = 1 − P(X ≤ 9) = 0.122, X ~ B(20, 0.35) — never calculator syntax.",
  "Write mathematical notation, not calculator notation: x = 2 ± √5 (not 'x1 = 2+√5'), 1.2 × 10⁻³ (not 1.2E-3), sin⁻¹(0.4) or arcsin, ln 10 (not log_e or 'In').",
  "Give final answers to 3 s.f. unless told otherwise (angles in degrees to 1 d.p. are fine); keep full calculator accuracy until the end (Ans/variables) — over-rounding was widespread in jun2018 P1.",
  "Trig answers in degrees: the calculator must be in Degree mode (D in the status bar); answers given in radians or outside the interval lose marks (jun2018 P1 3(ii))."
 ],
 "lessons": lessons,
 "sources": [
  "Casio fx-570CW / fx-991CW User's Guide (official HTML edition): " + M,
  "Casio official PDF link (same guide; returned 'Not Found' when fetched on 2026-12-01): https://support.casio.com/en/manual/004/fx-570CW_991CW_EN.pdf",
  UK + " — school copy: https://www.halewoodacademy.co.uk/downloads/2025-26/subject_pages/mathematics/991cw-calculator-interactive-manaual__-__read-only.pdf",
  "H230 mark schemes and examiners' reports as summarised in analysis/p*-*.json and analysis/examiners/*.json"
 ]
}

out = sys.argv[1]
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written", out, len(lessons), "lessons")
