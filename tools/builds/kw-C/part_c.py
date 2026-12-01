from common import E, ML, P, L, RC

ITEMS = []
GEN_M = P("General marking rule (every OCR H230 scheme): a method mark may be implied by a correct answer UNLESS the question has the DR statement, the command word 'Determine' or 'Show that', or another sign that the method must be explicit. An A mark cannot be given without its M mark.", "mark-scheme rule")

# ---------------------------------------------------------------- V-exact
ITEMS.append({
 "id": "V-exact", "name": "Exact answers",
 "premises": [
  P("Specification definition: an exact answer is one where numbers are not given in rounded form; it will often contain an irrational number such as √3, e or π, which must be left in that form. The word 'exact' also signals that exact working is expected.", "convention"),
  P("A rational number is one that can be written p/q with p, q integers; 2/3 is exact, 0.67 is not; 0.25 is exact because it equals 1/4 exactly.", "definition"),
  P("Surds (√5), logarithms (ln 3), π and e are exact symbols for irrational numbers; any decimal for them is necessarily rounded.", "established result"),
  P("Mark schemes: a decimal answer where an exact answer is asked scores at most the method marks (e.g. 'decimal answer only' rejected in P1 Nov 2020 6(c)).", "mark-scheme rule"),
  P("isw (ignore subsequent working): once the exact answer is written, a decimal written afterwards is ignored (e.g. P1 June 2024 2(b): 'isw writing as a decimal').", "mark-scheme rule"),
  P("Requested forms must be matched: 'in the form a + b√5', 'as ln a', 'c exact'.", "mark-scheme rule")
 ],
 "concrete_case": "Find the exact value of sin A given cos A = 1/5 with A acute. sin²A = 1 − 1/25 = 24/25, so sin A = √24/5 = 2√6/5. A calculator gives 0.9797958…; writing 0.980 loses the accuracy mark because it is a rounded number, and anyone using 0.980 later carries an error into every subsequent step (e.g. an area becomes 14.7 instead of exactly 6√6).",
 "derivation": [
  "Why exactness is demanded: an exact form carries the full number; any decimal is an approximation, and errors grow through later steps. It also tests that you can do the algebra (surd, log, trig) rather than press keys.",
  "How to keep answers exact: never convert to decimals mid-working. Use identities (sin² + cos² = 1), surd rules (√24 = 2√6) and log laws (⅓ ln 8 = ln 8^(1/3) = ln 2) to simplify.",
  "Simplify to the requested form: rationalise denominators (16/(√5 + 1) × (√5 − 1)/(√5 − 1) = 4√5 − 4); combine logs into one (ln 2 + ln(3/5) − ln 4 = ln(3/10)); write ln(…) as ln a if asked (⅓ ln 8 = ln 2).",
  "Terminating decimals that are exactly equal to fractions are exact (0.25, 1.2 = 6/5), and were accepted (e.g. a = 1.2 in P1 June 2025 2).",
  "If the question says 'exact' and you computed a decimal, recover by redoing the algebra; you cannot convert 0.98 back to 2√6/5 reliably."
 ],
 "statement": "'Exact' means: no rounded numbers anywhere in the final answer (and exact working). Leave surds, π, e, logs and fractions; give the form requested.",
 "beyond_as": [
  "⚠ In real computation almost everything is approximate (floating point); exactness is a feature of symbolic algebra, which is why exams use it to test algebraic skill.",
  "⚠ Some numbers have no closed exact form (e.g. most roots of quintics); then a decimal to stated accuracy is the only possible answer."
 ],
 "history": "Exact symbolic answers go back to Greek geometry, where lengths like √2 were constructed rather than measured; decimal fractions were popularised only by Simon Stevin (1585).",
 "uses": [
  "Surd simplification and rationalising (template indices-surds)",
  "Exact trig values in triangles (template triangle-trig-rules)",
  "Exact log solutions (templates exponential-equation, log-laws-equation)",
  "Exact circle radius, vector magnitude, areas and limits (templates circle-centre-radius, vectors-coordinates, integral-condition-find-unknown)",
  "Exact tangent constant (template tangent-normal-curve)"
 ],
 "working": {
  "what_examiners_expect": [
   "Keep every line exact: surds, logs, fractions.",
   "Present the final answer in the requested form (a + b√c, ln a, single logarithm).",
   "If you add a decimal afterwards it is ignored (isw), but a decimal INSTEAD of the exact value loses the A mark.",
   "Find the exact sin from an exact cos via sin² + cos² = 1; do not take cos⁻¹ and then sin on the calculator.",
   "Positive root only when the context requires it, with a reason if asked."
  ],
  "mark_lines": [
   ML("x = ln 3/ln(9/2) (or ln 3/(2 ln 3 − ln 2))", "A1", "Exact final value; a decimal answer only is rejected.", 1, "nov2020", "6(c)"),
   ML("y = 3x − 24 ln 2", "A1", "c must be exact; decimals for c lose this mark.", 2, "jun2024", "5(b)"),
   ML("|AB| = √13", "A1", "Exact magnitude; isw a decimal written afterwards.", 1, "jun2024", "2(b)"),
   ML("cos A = 2√2/3 and cos A = −2√2/3", "A1 A1", "Exact values from sin² + cos² = 1; calculator decimals lost these marks.", 1, "jun2024", "3"),
   ML("sin AOB = 11√5/25", "A1", "Exact value from sin² = 1 − cos².", 2, "jun2022", "7(b)"),
   ML("area = 6√5", "A1", "cao exact; non-exact working allowed for the M1 only.", 2, "jun2025", "3(c)"),
   ML("r = √41/2", "A1", "Exact radius after completing the square.", 2, "nov2021", "7(a)")
  ],
  "accepted_alternatives": [
   "Any equivalent exact form (e.g. 1/(2 − log₃2) or log₄.₅3 for Nov 2020 6(c)).",
   "Unsimplified but exact forms unless a specific form is demanded.",
   "Exact terminating decimals (1.2)."
  ],
  "refused": [
   "Decimal answers where 'exact' is asked (Nov 2020 6(c); June 2024 5(b) examiners' report: 'many gave decimals despite the request for an exact constant').",
   "(1/3) ln 8 when the form 'ln a' was required (June 2024 5(a) lost the last mark).",
   "Exact working abandoned for cos(sin⁻¹(1/3)) as a decimal (June 2024 3)."
  ],
  "dr": "Many exact questions also carry DR; then every algebraic step must be written."
 },
 "worked_example": {
  "question": "ORIGINAL. A triangle has sides 5 cm, 6 cm and 7 cm. The angle opposite the 7 cm side is θ. (a) Show that cos θ = 1/5. (b) Find the exact value of sin θ. (c) Find the exact area of the triangle.",
  "lines": [
   L("7² = 5² + 6² − 2(5)(6) cos θ", "M1", "Cosine rule for the angle opposite 7."),
   L("cos θ = (25 + 36 − 49)/60 = 12/60 = 1/5", "A1", "Intermediate simplification shown (it is a given answer)."),
   L("sin²θ = 1 − (1/5)² = 24/25", "M1", "Identity; θ is acute since cos θ > 0, so sin θ > 0."),
   L("sin θ = √24/5 = 2√6/5", "A1", "Simplified surd, exact."),
   L("Area = ½ × 5 × 6 × 2√6/5", "M1", "½ab sin C with the exact sine."),
   L("= 6√6 cm²", "A1", "Exact (≈ 14.7 may follow, isw)."),
   L("Check: Heron's formula √(9 × 4 × 3 × 2) = √216 = 6√6 ✓", "—", "Independent check.")
  ],
  "answer": "cos θ = 1/5; sin θ = 2√6/5; area = 6√6 cm²."
 },
 "traps": [
  "Converting to a decimal mid-way and losing exactness.",
  "Not simplifying the surd when a form is requested (√24 vs 2√6).",
  "Writing (1/3) ln 8 instead of ln 2 when 'ln a' is asked.",
  "Rounding a terminating fraction like 1/8 as 0.13."
 ],
 "reasoning_checks": [
  RC("Is 0.375 an exact answer for 3/8? Is 0.333 an exact answer for 1/3?", "0.375 = 3/8 exactly, so yes. 0.333 ≠ 1/3 (it is 333/1000), so no."),
  RC("A student writes sin θ = 0.9798, then area = ½ × 5 × 6 × 0.9798 = 14.697 'which is exact to 3 d.p.'. Explain why this does not answer 'find the exact area'.", "Every decimal here is rounded; 'exact' means no rounded numbers, i.e. 6√6. Agreement to 3 d.p. is accuracy, not exactness."),
  RC("Write ln 2 + ln(3/5) − ln 4 as a single exact logarithm.", "ln(2 × (3/5)/4) = ln(3/10).")
 ]
})

# ---------------------------------------------------------------- V-accuracy
ITEMS.append({
 "id": "V-accuracy", "name": "Accuracy conventions",
 "premises": [
  P("Significant figures count from the first non-zero digit: 0.004082 to 3 s.f. is 0.00408; 828.4 to 3 s.f. is 828. Decimal places count after the point.", "definition"),
  P("OCR general instruction: where no accuracy is requested, accept any answer agreeing with the correct value to 3 s.f.; where a value is given in the paper, give at least as many s.f. as that value; a requested accuracy (1 d.p., nearest cm³, nearest 0.1 s) must be followed.", "mark-scheme rule"),
  P("awrt = 'answers which round to': e.g. awrt 8.39 accepts 8.39…, 8.394 but not 8.4.", "mark-scheme rule"),
  P("Follow-through rule: only one mark is lost per distinct accuracy error.", "mark-scheme rule"),
  P("Rounding versus truncating: rounding goes to the nearest value at the stated accuracy; truncating just chops digits and can be wrong (0.3176 truncated is 0.317, rounded 0.318).", "definition")
 ],
 "concrete_case": "Segment of a circle, radius 7.2 cm, angle 40°. Exact pipeline: sector area = (40/360)π(7.2²) = 18.0956…, triangle area = ½(7.2²) sin 40° = 16.6611…, segment = 1.4345… = 1.43 cm² (3 s.f.). If you round each piece first to 18.1 and 16.7, you get 1.40, wrong at the second significant figure: subtracting two nearly equal numbers magnifies their rounding errors.",
 "derivation": [
  "Why keep full accuracy until the end: each rounded intermediate value carries an error of up to half a unit in its last place; later operations (especially subtraction of close values, division by small numbers, powers) magnify it.",
  "So: store intermediate values in the calculator (Ans, memory) and round only the final answer.",
  "Why 3 s.f. by default: it is enough precision for most data (often given to 2–3 s.f.) without pretending to more accuracy than the data support.",
  "Requested accuracy overrides the default: '1 d.p.', 'nearest cm³' or 'nearest 0.1 s' must be obeyed exactly (P2 June 2023 3(c) required 57.6).",
  "Angles: degrees to 1 d.p. is the normal standard in trig; when the question says '1 d.p.', 134° alone is not enough (P2 June 2024 2(a)).",
  "Probabilities: give 3 s.f. (0.0402, not 0.04) unless the scheme allows 2 s.f."
 ],
 "statement": "Give final answers to 3 s.f. (or the accuracy requested), never round intermediate values, round rather than truncate, and give at least as many s.f. as given data.",
 "beyond_as": [
  "⚠ Accuracy is not the same as precision of the model: an answer to 3 s.f. from a crude model is still only as good as the model.",
  "⚠ In science, s.f. are also used to communicate uncertainty in measurements; in an exam they are a reporting convention."
 ],
 "history": None,
 "uses": [
  "Trig angles and lengths to 1 d.p. or 3 s.f. (templates triangle-trig-rules, trig-multiple-angle, trig-model-context)",
  "Mechanics answers to 3 s.f. (templates suvat-constant-acceleration, connected-particles-pulley, connected-bodies-in-line)",
  "Context answers to a stated unit (template optimisation-context)",
  "Statistics probabilities and summary values to 3 s.f. (templates binomial-probability, summary-statistics)"
 ],
 "working": {
  "what_examiners_expect": [
   "Round only at the end; write enough figures in intermediate lines (or the full calculator value followed by …).",
   "Obey the requested accuracy exactly.",
   "Do not confuse s.f. and d.p.",
   "Give both solutions when there are two (e.g. ambiguous sine rule), each to the stated accuracy.",
   "Units when the context provides them."
  ],
  "mark_lines": [
   ML("C = 62.1° and 117.9°", "A1", "Both angles to 1 d.p. (final A1 cao).", 2, "jun2018", "1(i)"),
   ML("θ = 35.3°, 144.7° only", "A1", "1 d.p. as requested; extra values in range lose the mark.", 2, "jun2018", "7(ii)"),
   ML("AB = 4.11 cm", "A1", "3 s.f.; the examiners' report notes s.f./d.p. confusion lost marks.", 2, "nov2020", "1(a)"),
   ML("V = 828 cm³", "B1", "Nearest cm³ as requested.", 2, "nov2020", "7(c)"),
   ML("57.6 s", "A1", "Must be to 1 d.p. (57.56…).", 2, "jun2023", "3(c)"),
   ML("t = 209 s", "A1", "208 (truncated) is rejected.", 2, "specimen", "11(c)"),
   ML("DAB = 134.4°", "A1", "awrt 134.4; 134 alone not enough.", 2, "jun2024", "2(a)"),
   ML("m = 0.648", "A1", "3 s.f. required (0.6476…).", 2, "jun2023", "11(b)")
  ],
  "accepted_alternatives": [
   "More accurate values (e.g. 208.63… for 209 in specimen 11(c)).",
   "awrt ranges stated in the scheme."
  ],
  "refused": [
   "Truncated values (208 for 208.63) (specimen 11(c)).",
   "Answers to fewer figures than requested (134° for 134.4°, 8.4 for 8.39).",
   "Exact fractions where decimals to 3 s.f. are clearly expected in context (P2 June 2024 7(b): 42/5 noted as an error)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. A sector OAB has radius 7.2 cm and angle AOB = 40°. Find (a) the length of the chord AB, (b) the area of the segment between the chord and the arc, each to 3 significant figures.",
  "lines": [
   L("AB² = 7.2² + 7.2² − 2(7.2)(7.2) cos 40°", "M1", "Cosine rule (or AB = 2 × 7.2 sin 20°)."),
   L("AB = 4.9250… = 4.93 cm", "A1", "3 s.f. from the full value."),
   L("Sector = (40/360) × π × 7.2² = 18.0956…", "M1", "Keep all digits."),
   L("Triangle = ½ × 7.2² × sin 40° = 16.6610…", "M1", "Keep all digits."),
   L("Segment = 18.0956… − 16.6610… = 1.4345… = 1.43 cm²", "A1", "Round only now. (Rounding first, 18.1 − 16.7 = 1.40, would lose the mark.)")
  ],
  "answer": "AB = 4.93 cm; segment area = 1.43 cm²."
 },
 "traps": [
  "Rounding intermediate values, especially before a subtraction.",
  "Truncating instead of rounding.",
  "1 d.p. vs 3 s.f. confusion.",
  "Calculator in radians when degrees are needed (or vice versa).",
  "Giving fewer s.f. than the given data."
 ],
 "reasoning_checks": [
  RC("x = ln 7/ln 1.04. A student uses ln 7 ≈ 1.95 and ln 1.04 ≈ 0.0392 and gets 49.7. The full value is 49.6143… What went wrong and what is the correct 3 s.f. answer?", "Rounding ln 1.04 (a small number) to 3 s.f. creates a relative error that the division magnifies. Correct: 49.6."),
  RC("Round 0.0049962 to 3 s.f. and to 3 d.p.", "3 s.f.: 0.00500; 3 d.p.: 0.005."),
  RC("A probability is 0.03084. A student writes 0.03 in a test at 2.5% (two-tailed, compare with 0.025). Why might the 1 s.f. value mislead?", "0.03 hides the third figure; with values near the boundary (e.g. 0.0249 vs 0.0251) 1 s.f. could flip the comparison. Schemes want 3 s.f. (2 s.f. at worst).")
 ]
})

# ---------------------------------------------------------------- V-show-that
ITEMS.append({
 "id": "V-show-that", "name": "\"Show that\" and given answers",
 "premises": [
  P("Specification: in 'Show that', the result is given, so the explanation has to be sufficiently detailed to cover every step of the working.", "convention"),
  GEN_M,
  P("AG (answer given): the final mark needs a convincing route with at least one intermediate step; reaching the printed result from incorrect working, or writing it without the step before it, scores A0 (e.g. P2 June 2025 3(a): '49 = 49 without intermediate step is A0').", "mark-scheme rule"),
  P("A concluding statement is expected: show-that marks labelled E1 or the final A1 need 'so (x − 1) is a factor', 'so P(L = 2) = P(L = 3)', 'so ABC is not a right angle'.", "mark-scheme rule"),
  P("When a method is named ('use the factor theorem to show'), a different method scores nothing (P2 Nov 2020 4(a): long division earns no marks).", "mark-scheme rule")
 ],
 "concrete_case": "Show that (2x + 1) is a factor of f(x) = 2x³ + x² − 8x − 4. Weak answer: 'f(−½) = 0 so it is a factor.' The examiner cannot see whether you computed it. Full answer: f(−½) = 2(−⅛) + ¼ − 8(−½) − 4 = −¼ + ¼ + 4 − 4 = 0, so by the factor theorem (2x + 1) is a factor. The middle line (each term evaluated) is the evidence; the last clause is the conclusion.",
 "derivation": [
  "Logic: because the answer is printed, writing it proves nothing. Marks therefore go to the argument, not the result.",
  "So every non-obvious step must be on the page: substitutions with numbers, each simplification, the combination of separately expanded parts.",
  "Work in one direction: start from what you know (or the left-hand side) and reach the given statement. Working backwards from the answer, or manipulating both sides until they look alike without equivalence, is not a proof.",
  "End with a sentence linking the work to the claim. A conclusion is what makes a calculation into a demonstration.",
  "Use the given result in later parts even if you could not show it: it is given, so it can be used."
 ],
 "statement": "In a show-that, write every step from the starting information to the printed result, including the line immediately before it, in one direction, and finish with a conclusion.",
 "beyond_as": [
  "⚠ A show-that is a small proof. In university mathematics the same standard applies to all results: the argument, not the answer, is the mathematics."
 ],
 "history": None,
 "uses": [
  "Factor theorem verification (template cubic-factor-theorem)",
  "Rearranging trig equations to a quadratic (template trig-identity-quadratic) and identities (template trig-identity-proof)",
  "Deriving a model formula (template optimisation-context)",
  "Geometry and vector results (templates coord-geometry-lines, vectors-coordinates, vectors-geometry-proof)",
  "Statistics given values (templates binomial-expansion-distribution-link, histogram, discrete-distribution-combined)"
 ],
 "working": {
  "what_examiners_expect": [
   "Write the substitution or formula with numbers (f(½) = …, (16 + 81 − 49)/72).",
   "At least one simplification step before the printed answer.",
   "Recombine separately expanded parts explicitly, not with vague arrows.",
   "Use the named method.",
   "Finish with a conclusion that refers to the question ('so k = −37', 'so B lies on AC')."
  ],
  "mark_lines": [
   ML("cos CAB = (4² + 9² − 7²)/(2 × 4 × 9)", "M1", "Correct cosine rule for the angle.", 2, "jun2025", "3(a)"),
   ML("= 48/72 = 2/3", "A1", "AG: at least one simplification step must be seen.", 2, "jun2025", "3(a)"),
   ML("f(½) = 6/8 + k/4 + 57/2 − 20 = 0", "M1", "Factor theorem as instructed (long division scores nothing).", 2, "nov2020", "4(a)"),
   ML("⇒ k = −37", "A1", "At least one intermediate line before the given value.", 2, "nov2020", "4(a)"),
   ML("Both binomial probabilities shown, then 'so P(L = 2) = P(L = 3)'", "E1", "Both values and an explicit conclusion.", 1, "specimen", "10(c)"),
   ML("AB² + BC² = 130 ≠ 180 = AC², so angle ABC is not 90°", "A1", "Calculation used in a stated conclusion.", 2, "jun2023", "6(b)"),
   ML("Frequencies 125, 125, 100; 545 − 500 = 45", "A1", "Given answer reached from shown frequencies.", 1, "jun2026", "10(a)"),
   ML("Discriminant < 0 expanded to 4k² + 16k − 9 > 0", "A1", "AG: all inequality work must be correct, at least one line from b² − 4ac < 0.", 2, "jun2024", "3(a)")
  ],
  "accepted_alternatives": [
   "A different valid method if the question does not name one (e.g. gradients or the cosine rule in P2 June 2023 6(b)).",
   "Writing the result as the subject or not (cos θ need not be the subject in June 2025 3(a))."
  ],
  "refused": [
   "Result stated with no intermediate step ('49 = 49').",
   "Long division when the factor theorem was required (Nov 2020 4(a)).",
   "Working that reaches the given answer from an error (reverse-engineered).",
   "AB + BC = AC as 'proof' of collinearity (P1 June 2023 2(a)(i))."
  ],
  "dr": "Show-that parts often also carry DR (e.g. specimen 6(a), P1 June 2024 7(a)): the same standard, stated twice."
 },
 "worked_example": {
  "question": "ORIGINAL. f(x) = 2x³ + kx² − 8x − 4, where k is a constant. Given that (2x + 1) is a factor of f(x), use the factor theorem to show that k = 1.",
  "lines": [
   L("(2x + 1) is a factor ⇒ f(−½) = 0", "—", "State the factor theorem condition you are using."),
   L("f(−½) = 2(−½)³ + k(−½)² − 8(−½) − 4", "M1", "Substitution written out."),
   L("= −¼ + k/4 + 4 − 4 = (k − 1)/4", "—", "Each term evaluated: the intermediate line."),
   L("(k − 1)/4 = 0 ⇒ k = 1", "A1", "Given answer reached from the shown working."),
   L("So k = 1, as required.", "—", "Conclusion.")
  ],
  "answer": "f(−½) = (k − 1)/4 = 0, so k = 1."
 },
 "traps": [
  "Skipping the line before the printed answer.",
  "Using a different method from the one named.",
  "Working backwards from the answer.",
  "No concluding sentence.",
  "Not using the given result in the next part because you could not prove it."
 ],
 "reasoning_checks": [
  RC("A student 'shows' that x = 2 solves x³ − 3x − 2 = 0 by writing: x³ − 3x − 2 = 0, 8 − 6 − 2 = 0, 0 = 0. Is this acceptable? Improve it.", "It starts by asserting the equation is 0. Better: 'When x = 2, x³ − 3x − 2 = 8 − 6 − 2 = 0, so x = 2 is a root.' Evaluate the left side, then conclude."),
  RC("Why does showing AB + BC = AC (vectors) not prove A, B, C are collinear?", "AB + BC = AC is true for ANY three points (vector addition). You need AB = λBC (parallel) plus the shared point B."),
  RC("In a show-that, you expand (x + 2)⁴ and 6(x + 2)² separately. What must you write next to earn the mark?", "The explicit combination: (x⁴ + 8x³ + 24x² + 32x + 16) − (6x² + 24x + 24) − 16 = x⁴ + 8x³ + 18x² + 8x − 24, not just an arrow to the answer.")
 ]
})

# ---------------------------------------------------------------- V-hence
ITEMS.append({
 "id": "V-hence", "name": "\"Hence\" and \"hence or otherwise\"",
 "premises": [
  P("Specification: 'Hence' indicates that the next step should be based on what has gone before; learners should start from the indicated statement.", "convention"),
  P("Specification: 'Hence or otherwise' means the previous result is a suggested start, but a valid different method is also accepted.", "convention"),
  P("Mark-scheme practice: when 'hence' is used, a method that ignores the previous part generally scores 0 even if the answer is right (e.g. P1 Nov 2020 4(b) 'use the expansion': (1000 + 2)⁴ by calculator scored no marks; P1 June 2022 6(b)(iii): values from the table instead of the drawn line scored nothing).", "mark-scheme rule"),
  P("A previous result may be used even if you failed to prove it.", "mark-scheme rule")
 ],
 "concrete_case": "Part (a): show that 2x³ + x² − 8x − 4 = (2x + 1)(x − 2)(x + 2). Part (b): hence solve 2e³ᵗ + e²ᵗ − 8eᵗ − 4 = 0. The link: with x = eᵗ the equation is exactly f(eᵗ) = 0, so eᵗ = −½, 2 or −2. Only eᵗ = 2 is possible (eᵗ > 0), giving t = ln 2. Without 'hence', you might try to take logs of a sum, which is invalid.",
 "derivation": [
  "Why examiners write 'hence': it signposts the efficient route and lets them test whether you see the connection (substitution, identity, earlier root, earlier expansion).",
  "So the first written line of a 'hence' part should show the connection explicitly: 'Let x = sin t; then the equation is f(x) = 0' or 'Using (a), …'.",
  "Then use the earlier result's content: its roots, its factorisation, its expansion, its line of best fit.",
  "Check each candidate against the new restriction (sin t ∈ [−1, 1], eᵗ > 0, the interval), rejecting impossible ones with a reason.",
  "'Hence or otherwise' leaves you free, but the hence route is usually shorter."
 ],
 "statement": "Under 'hence', start from the previous result and show the link explicitly; other methods score little or nothing. Under 'hence or otherwise', any valid method is accepted.",
 "beyond_as": [
  "⚠ 'Hence' in a proof means 'it follows logically'; in an exam question it is an instruction about method. The two uses are related but not identical."
 ],
 "history": None,
 "uses": [
  "Polynomial in disguise after factorising (templates polynomial-in-disguise, cubic-factor-theorem)",
  "Use an expansion to evaluate or find a coefficient (template binomial-expansion)",
  "Use a line of best fit to estimate parameters (template log-linearise-model)",
  "Use an exact cos to find an exact sin (template triangle-trig-rules)",
  "Use a completed square to state roots or a minimum (template complete-the-square)",
  "Use an identity to solve an equation (template trig-multiple-angle)"
 ],
 "working": {
  "what_examiners_expect": [
   "Show the link with the previous part in the first line.",
   "Use the previous result's values, not fresh calculator work.",
   "Reject impossible values with a reason.",
   "Give all solutions in the range, with no extras.",
   "Where 'State' follows a completed square, read the answer off without calculus (P2 June 2019 2(b))."
  ],
  "mark_lines": [
   ML("Substitute x = 0.002 (1002 = 1000 × 1.002) into the expansion", "M1", "Uses the expansion as instructed.", 1, "nov2020", "4(b)"),
   ML("Scale to 1 008 024 032 016", "A1", "(1000 + 2)⁴ computed directly scores no marks.", 1, "nov2020", "4(b)"),
   ML("Treat as quadratic in (x + 2)² using (a): (x + 2)² = 8 or −2", "M1 A1", "Rewrite the equation using the identity from part (a).", 1, "jun2024", "7(b)"),
   ML("(x + 2)² = −2 has no real roots; x = −2 ± 2√2", "A1 A1", "Reject the impossible case with a statement.", 1, "jun2024", "7(b)"),
   ML("Read intercept c and gradient from THEIR line; k = 10^c, a = 10^gradient", "M1 M1", "Values must come from the drawn line, not the table.", 1, "jun2022", "6(b)(iii)"),
   ML("tan 3x = 1", "B1", "Use of the identity proved in (a).", 1, "jun2025", "4(b)"),
   ML("x ln x − k = 0 is equivalent to ln x = k/x; the curves meet once", "B1 B1", "Links the equation to the sketch from (a).", 2, "nov2020", "2(b)"),
   ML("AQ = ¼AC, so Q lies on AC", "M1 A1 A1", "Uses OQ from (a).", 1, "jun2025", "7(b)")
  ],
  "accepted_alternatives": [
   "Any valid method under 'hence or otherwise'.",
   "Equivalent forms of the answers (e.g. 0.828, −4.83 in June 2024 7(b) after the analytic working)."
  ],
  "refused": [
   "Direct calculator evaluation ignoring the expansion (Nov 2020 4(b)).",
   "Simultaneous equations from table values instead of the line (June 2022 6(b)(iii)).",
   "Long division or calculator roots instead of the identity (June 2024 7(b) examiners' report).",
   "Repeating the proof instead of using it (June 2025 4(b) examiners' report)."
  ],
  "dr": "Many 'hence' parts are also DR (P1 June 2024 7(b)): answers only score 0."
 },
 "worked_example": {
  "question": "ORIGINAL. (a) Show that 2x³ + x² − 8x − 4 = (2x + 1)(x − 2)(x + 2). (b) Hence solve 2e³ᵗ + e²ᵗ − 8eᵗ − 4 = 0, giving your answer in exact form.",
  "lines": [
   L("(a) (x − 2)(x + 2) = x² − 4; (2x + 1)(x² − 4) = 2x³ − 8x + x² − 4 = 2x³ + x² − 8x − 4", "B1", "Expansion shown in full (a show-that)."),
   L("(b) Let x = eᵗ: the equation is 2x³ + x² − 8x − 4 = 0", "M1", "The 'hence' link written explicitly."),
   L("So (2eᵗ + 1)(eᵗ − 2)(eᵗ + 2) = 0, eᵗ = −½, 2 or −2", "A1", "Roots from part (a)."),
   L("eᵗ > 0 for all t, so eᵗ = −½ and eᵗ = −2 have no solutions", "B1", "Explicit rejection with reason."),
   L("eᵗ = 2 ⇒ t = ln 2", "A1", "Exact.")
  ],
  "answer": "t = ln 2 (the only real solution)."
 },
 "traps": [
  "Ignoring the previous part and starting from scratch.",
  "Forgetting to convert back from the substituted variable.",
  "Not rejecting impossible values explicitly.",
  "Taking logs of a sum (ln(a + b) ≠ ln a + ln b)."
 ],
 "reasoning_checks": [
  RC("Part (a) gives (x − 1)(2x − 1)(x + 3). Part (b) says 'hence solve 2 sin³t + 3 sin²t − 8 sin t + 3 = 0 for 0 ≤ t < 360°'. Which values of sin t are possible, and why must you say so?", "sin t = 1, ½ or −3; −3 is impossible because −1 ≤ sin t ≤ 1. Stating this earns a mark and shows no solutions were missed. Solutions: 90°, 30°, 150°."),
  RC("Why does 'hence' matter in 'Hence find 1002⁴ exactly' if your calculator shows all 13 digits?", "The mark is for using the expansion (with x = 0.002); a calculator value does not show that method and scored 0."),
  RC("'Hence or otherwise find the minimum of y = 2x² − 12x + 5' after completing the square as 2(x − 3)² − 13. Give two valid routes.", "Read from the completed square: minimum (3, −13). Or differentiate: 4x − 12 = 0, x = 3, y = −13.")
 ]
})

# ---------------------------------------------------------------- V-detailed-reasoning
ITEMS.append({
 "id": "V-detailed-reasoning", "name": "\"Show detailed reasoning\" (DR)",
 "premises": [
  P("Specification: with 'In this question you must show detailed reasoning', the solution must lead to a conclusion showing a detailed and complete analytical method, with enough detail for the argument to be followed. The calculator may be used for checking or evaluating a function at a point, but not as evidence of method.", "convention"),
  P("Mark schemes: under DR an answer with no working scores 0 or a special-case mark only (e.g. P2 June 2018 8: 'a = 27 with no working scores 0/9'; P1 June 2022 4(a): SC B2 max).", "mark-scheme rule"),
  P("Calculator equation solvers, numerical integration and trial and improvement are not accepted as the method (P1 June 2022 2(b): calculator solutions M0A0A0; P1 June 2026 7(b): trial and improvement scores 0).", "mark-scheme rule"),
  P("Impossible cases must be explicitly rejected with a reason (e.g. 'sin x = −3 has no solution'), often for a separate B mark.", "mark-scheme rule"),
  GEN_M
 ],
 "concrete_case": "Solve 2cos²x = 3 sin x for 0° ≤ x ≤ 360°, with DR. A calculator table could find 30° and 150°, but that earns nothing. The DR answer: replace cos²x by 1 − sin²x, get 2 sin²x + 3 sin x − 2 = 0, factorise (2 sin x − 1)(sin x + 2) = 0, so sin x = ½ or sin x = −2; reject −2 because −1 ≤ sin x ≤ 1; then x = 30° and 180° − 30° = 150°. Each line is a step a reader can check.",
 "derivation": [
  "Why DR exists: modern calculators can solve many equations and integrals numerically. DR questions test the analytical method itself, so the method is the thing marked.",
  "Therefore the analytic steps are the content: identities used, rearrangement, factorisation or formula, substitution of limits, log laws, rationalising.",
  "Numbers may still be evaluated on the calculator (e.g. sin⁻¹(0.5), or a final decimal), but each analytical step leading there must appear.",
  "Completeness includes: considering every case (each factor), rejecting impossible ones with a reason, and finding every solution in the interval.",
  "A conclusion closes the argument: final values listed, or the required statement."
 ],
 "statement": "Under DR, write a complete analytical method (identity → equation → factorise/formula → each case → reject impossible cases → all solutions → conclusion). The calculator may only check.",
 "beyond_as": [
  "⚠ DR is an exam convention; the underlying idea (a result needs a verifiable argument) is the standard of all mathematics."
 ],
 "history": None,
 "uses": [
  "Factor theorem and solving cubics (template cubic-factor-theorem)",
  "Trig equations via identities (templates trig-identity-quadratic, trig-equation-basic, trig-multiple-angle)",
  "Surds and indices (template indices-surds)",
  "Log and exponential equations (templates log-laws-equation, exponential-equation)",
  "Definite integrals and areas (templates integral-condition-find-unknown, area-under-curve)",
  "Tangency by discriminant and circle problems (templates line-meets-curve-discriminant, circle-tangent-geometry)",
  "Quadratic inequalities (template quadratic-inequality)",
  "Probability listings in statistics (template discrete-distribution-combined)"
 ],
 "working": {
  "what_examiners_expect": [
   "Every algebraic step written: no jump from equation to roots.",
   "Factorisation (or the formula with values substituted) visible for quadratics and cubics.",
   "Integration shown with limits substituted before evaluating.",
   "Log laws applied line by line.",
   "Impossible roots rejected with a reason.",
   "All solutions in range, no extras."
  ],
  "mark_lines": [
   ML("Correct intermediate step, e.g. 3³ × 3^(1/2)", "M1", "Without an intermediate step, M0 A0.", 1, "jun2018", "1(i)"),
   ML("27√3", "A1", "Answer following the shown step.", 1, "jun2018", "1(i)"),
   ML("Use cos²x = 1 − sin²x", "M1", "Identity step visible.", 1, "jun2022", "4(b)"),
   ML("Solve 2sin²x + 5 sin x − 3 = 0 by factorising or formula", "M1", "Solution method shown.", 1, "jun2022", "4(b)"),
   ML("State sin x = −3 has no solution", "B1", "Explicit rejection (crossing out is refused).", 1, "jun2022", "4(b)"),
   ML("Quadratic factor 5x² + 6x + 1 found by division or comparing coefficients", "M1 A1", "Calculator roots score M0A0A0.", 1, "jun2022", "2(b)"),
   ML("Integration and limits shown: F(a) − F(8) = 45 solved via a quadratic in a^(2/3)", "M1 A1 M1", "a = 27 alone scores 0/9.", 2, "jun2018", "8"),
   ML("n ln 1.015 > ln 1.3466 ⇒ n > 19.99", "M1 A1", "Logs required; trial and improvement scores 0.", 1, "jun2026", "7(b)"),
   ML("Treat as quadratic in (x + 2)², state (x + 2)² = −2 has no roots", "M1 A1", "Answers only score 0.", 1, "jun2024", "7(b)")
  ],
  "accepted_alternatives": [
   "Any complete analytical route (formula instead of factorising; dividing instead of comparing coefficients).",
   "Using the calculator to evaluate inverse trig or logs at a point."
  ],
  "refused": [
   "Answers only (0 or SC).",
   "Calculator polynomial roots or numerical integration as the method.",
   "Trial and improvement.",
   "Crossing out an impossible root without a statement.",
   "Graphical/calculator solutions for 'Determine' questions treated like DR (P1 June 2019 7(c), erratum changed 'Find' to 'Determine').",
   "Roots of a quadratic taken straight from the calculator in a DR part (P2 June 2019 6(b): the examiners' report says 'we expected to see how the quadratic was solved and penalised those who just produced the two roots from their calculator')."
  ],
  "dr": "This item is the DR rule itself."
 },
 "worked_example": {
  "question": "ORIGINAL. In this question you must show detailed reasoning. Solve 2cos²x = 3 sin x for 0° ≤ x ≤ 360°.",
  "lines": [
   L("2(1 − sin²x) = 3 sin x", "M1", "Identity cos²x = 1 − sin²x applied (the DR step)."),
   L("2 sin²x + 3 sin x − 2 = 0", "A1", "Rearranged to a three-term quadratic in sin x."),
   L("(2 sin x − 1)(sin x + 2) = 0", "M1", "Factorisation shown."),
   L("sin x = ½ or sin x = −2", "A1", "Both cases."),
   L("sin x = −2 has no solutions since −1 ≤ sin x ≤ 1", "B1", "Explicit rejection with reason."),
   L("sin x = ½: x = 30° or x = 180° − 30° = 150°", "A1", "Both solutions in range, no extras.")
  ],
  "answer": "x = 30°, 150°."
 },
 "traps": [
  "Writing the roots straight from the calculator's equation solver.",
  "Dividing by a variable (e.g. sin x) and losing the solutions where it is 0.",
  "Not stating why an impossible root is rejected.",
  "Evaluating a definite integral by the calculator's integral key.",
  "Omitting the intermediate evaluation step (e.g. 2x + 1 = 126.18… in a log equation)."
 ],
 "reasoning_checks": [
  RC("In a DR question you solve 4 sin²θ = tan²θ by dividing both sides by sin²θ. What have you lost and how should you proceed?", "Dividing by sin²θ loses sin θ = 0 (θ = 0°, 180°). Instead factorise: sin²θ(4 − 1/cos²θ) = 0, giving sin θ = 0 or cos²θ = ¼."),
  RC("Which of these is acceptable under DR: (i) using the calculator to find sin⁻¹(0.4); (ii) using the equation solver to solve 3x² − 5x − 1 = 0?", "(i) yes, evaluating a function at a point; (ii) no, the solution of the quadratic must be shown (formula with values or completing the square)."),
  RC("Under DR, solve 3x + 1 = 4√x. Outline the analytical steps.", "Let u = √x: 3u² − 4u + 1 = 0, (3u − 1)(u − 1) = 0, u = ⅓ or 1, so x = 1/9 or 1 (both valid since u ≥ 0).")
 ]
})

# ---------------------------------------------------------------- V-determine
ITEMS.append({
 "id": "V-determine", "name": "Command words",
 "premises": [
  P("'Find' / 'Calculate': ordinary meaning; a correct answer can imply the method (unless DR).", "convention"),
  P("'Determine': justification should be given for any results found, including working where appropriate. Method marks are not implied by the answer.", "convention"),
  P("'Give', 'State', 'Write down': neither working nor justification is required.", "convention"),
  P("'Explain', 'Comment': ordinary meaning, in words, referring to the context or the mathematics asked about.", "convention"),
  P("'Describe fully' (a transformation): every defining feature with standard words, e.g. 'stretch, scale factor 5/2, parallel to the y-axis'.", "mark-scheme rule"),
  P("'Sketch': a diagram, not to scale, showing the main features (intercepts, turning points, asymptotes, end behaviour). 'Plot': mark points accurately.", "convention"),
  GEN_M
 ],
 "concrete_case": "P1 June 2019 7(c) originally said 'Find the coordinates…'; an erratum changed it to 'Determine'. The effect: a graphical calculator answer that would have scored under 'Find' was limited to a special case (B2 out of 6), because 'Determine' demands working (forming the hidden quadratic 3u² + 2u − 1 = 0 with u = e^(x/2), rejecting u = −1, then solving). Same mathematics, different required evidence.",
 "derivation": [
  "Why command words exist: calculators and partial reasoning can produce answers, so the paper must tell you how much evidence is wanted.",
  "Find/Calculate: the result is the goal; method marks can be implied by the right answer. But showing work protects you if a slip happens.",
  "Determine: the justification is part of the answer. Write the method as for DR (though calculator evaluation is allowed).",
  "State/Write down: the result should follow from earlier work or be immediate; spending time on working is wasted (P2 June 2019 2(b) 'State' after completing the square).",
  "Explain/Comment: a reason in words linked to the context; a bare number or yes/no is not enough.",
  "Describe: the precise standard vocabulary; vague words (shift, move, 'in the y-axis') lose the mark."
 ],
 "statement": "Match the evidence to the command word: Find/Calculate (answer may suffice), Determine (justify, show working), State/Write down (no working), Explain/Comment (reason in context), Describe fully (all defining features in standard words), Sketch (main features).",
 "beyond_as": [
  "⚠ The wording conventions are OCR's; other boards use slightly different definitions. Read each paper's instructions."
 ],
 "history": None,
 "uses": [
  "Transformations: 'describe fully' (template graph-transformations)",
  "Intersections and coordinates with 'Determine' (templates simultaneous-line-curve, curve-from-gradient, polynomial-in-disguise)",
  "Optimisation with justification (template optimisation-context)",
  "Statistics 'Determine' parts: rejection regions, probabilities (templates ht-binomial-test, discrete-distribution-combined)",
  "Integral condition 'Determine' (template integral-condition-find-unknown)"
 ],
 "working": {
  "what_examiners_expect": [
   "Under 'Determine', write each step: integrate, substitute, solve, pair coordinates.",
   "Under 'State', give the answer directly.",
   "Under 'Describe fully', use: translation by vector (a, b); stretch, scale factor k, parallel to the x/y-axis; reflection in the x/y-axis.",
   "Under 'Explain', give a reason connected to the context.",
   "Give coordinates as (x, y) pairs when coordinates are asked."
  ],
  "mark_lines": [
   ML("Equate 3eˣ = 1 − 2e^(x/2); form 3u² + 2u − 1 = 0 with u = e^(x/2)", "M1 M1", "Determine: working required; answer only SC B2.", 1, "jun2019", "7(c)"),
   ML("e^(x/2) = −1 has no solutions, stated", "B1", "Justification of rejecting a root.", 1, "jun2019", "7(c)"),
   ML("Integrate to −x² + c; use (4, −13) to find c = 3", "M1 M1", "+c must be included.", 1, "jun2024", "6"),
   ML("x² + 2x − 3 = 0 solved; (1, 2) and (−3, −6)", "M1 M1 A1", "Solving shown (SC only for answers without working).", 1, "jun2024", "6"),
   ML("Both boundary probabilities seen, region X ≤ 3", "A1 A1", "'Determine': values must be shown.", 1, "nov2021", "12(c)"),
   ML("(x − 3)² − 1; translation by vector (3, −2)", "M1 A1 B1 A1", "Describe fully: the word 'translation' and the vector.", 2, "jun2025", "6(b)"),
   ML("Stretch, scale factor 5/2, parallel to the y-axis", "B1 B1", "'In/on/along the y-axis' refused.", 2, "jun2018", "2(ii)"),
   ML("dC/dv = 0 at v = 50; d²C/dv² = −6/125 < 0 so maximum; 50 mph", "M1 A1 M1 A1", "Determine: show it is a maximum; units essential.", 1, "nov2021", "5(b)")
  ],
  "accepted_alternatives": [
   "Vector or words for a translation (3 in the positive x-direction, 2 in the negative y-direction).",
   "Completing the square or vertex formula instead of calculus for a maximum (Nov 2021 5(b))."
  ],
  "refused": [
   "'Shift', 'move', 'transform' for translation (June 2025 6(b)).",
   "'In/on/along the axis' for a stretch direction (June 2018 2(ii), June 2023 5(a)).",
   "Answers without working under 'Determine' (special case marks only).",
   "Coordinates not paired or only x given (June 2025 8)."
  ],
  "dr": "'Determine' is not DR, but it removes 'answer implies method': treat it like DR for writing, while calculator evaluation is allowed."
 },
 "worked_example": {
  "question": "ORIGINAL. A curve has gradient dy/dx = 6x − 4 and passes through (1, 3). Determine the coordinates of the points where the curve meets the line y = 2x + 4.",
  "lines": [
   L("y = ∫(6x − 4) dx = 3x² − 4x + c", "M1", "Integrate, including + c."),
   L("3 = 3(1)² − 4(1) + c ⇒ c = 4, so y = 3x² − 4x + 4", "M1 A1", "Use the point to find c; write the curve."),
   L("3x² − 4x + 4 = 2x + 4", "M1", "Equate curve and line."),
   L("3x² − 6x = 0 ⇒ 3x(x − 2) = 0 ⇒ x = 0 or 2", "M1 A1", "Solving shown (Determine)."),
   L("Points (0, 4) and (2, 8)", "A1", "y-values from the line; coordinates paired.")
  ],
  "answer": "(0, 4) and (2, 8)."
 },
 "traps": [
  "Treating 'Determine' like 'Find' and writing only answers.",
  "Wasting time on working for 'State' parts.",
  "Vague transformation words.",
  "Forgetting + c, or 'y =' in the curve's equation (P1 June 2022 5(a))."
 ],
 "reasoning_checks": [
  RC("Describe fully the transformation from y = 2^(3x) to y = 2^(3x + 2), and justify it algebraically.", "2^(3x + 2) = 2² × 2^(3x) = 4 × 2^(3x): stretch, scale factor 4, parallel to the y-axis."),
  RC("A 'Determine' question asks for the value of q where two lines are perpendicular. You get q = 0.5 on your calculator by trial. Why is this risky, and what should you write?", "Under 'Determine' the answer alone earns at most limited credit. Write the gradient condition m₁m₂ = −1 (or zero scalar product), form the equation in q and solve it."),
  RC("For 'State the minimum point of y = 5(x − 2)² − 17', what should you write and why no working?", "(2, −17). 'State' means read it off: the squared term is ≥ 0, so the minimum is −17 when x = 2.")
 ]
})

# ---------------------------------------------------------------- V-logic
ITEMS.append({
 "id": "V-logic", "name": "Logic symbols and proof language",
 "premises": [
  P("P ⇒ Q ('P implies Q', 'if P then Q'): whenever P is true, Q is true. P is sufficient for Q; Q is necessary for P.", "definition"),
  P("P ⇐ Q means Q ⇒ P. P ⇔ Q ('if and only if') means both directions hold.", "definition"),
  P("A single counter-example is enough to show an implication or a general statement is false.", "established result"),
  P("Integers ℤ: …, −1, 0, 1, …; rationals: numbers p/q with p, q integers, q ≠ 0; irrationals: real numbers that are not rational (√2, π).", "definition"),
  P("Proof by deduction uses general algebraic forms (n even: n = 2k; odd: 2k + 1; consecutive integers n, n + 1, n + 2); proof by exhaustion checks every case; disproof uses a counter-example.", "convention"),
  P("Mark schemes require a final concluding statement (E1 or final A1) and justification of divisibility claims (e.g. 'k² + k is an integer, so 4(k² + k) + 2 leaves remainder 2').", "mark-scheme rule")
 ],
 "concrete_case": "P: x² = 9, Q: x = 3. If x = 3 then x² = 9, so Q ⇒ P. But x² = 9 also allows x = −3, so P does not imply Q. Correct connective: P ⇐ Q. Contrast P: x⁵ = 32 (x real), Q: x = 2: the only real fifth root of 32 is 2, so both directions hold: P ⇔ Q. Testing each direction separately, with a counter-example when it fails, is the whole method.",
 "derivation": [
  "To decide a connective, test P ⇒ Q (assume P, can Q fail?) and Q ⇒ P (assume Q, can P fail?) separately.",
  "If a counter-example exists for a direction, that direction fails. If no counter-example exists, justify the direction (often by algebra).",
  "Proof by deduction: write a general case with integer variables, manipulate to the required form, then state why the form gives the property (e.g. 3(…) + 1 with (…) an integer).",
  "Exhaustion: when integers split into cases (even/odd, 3k, 3k + 1, 3k + 2), each case must be handled; one case is not a proof.",
  "Checking examples never proves a general statement, but one counter-example always disproves it.",
  "Use a different letter for your integer than letters already used in the question (P1 June 2018 5 refused N = 3p + 1 when p was in the question)."
 ],
 "statement": "⇒ (one way), ⇐ (the other way), ⇔ (both ways). Prove general statements with general algebra over all cases and a conclusion; disprove with one checked counter-example.",
 "beyond_as": [
  "⚠ At A level and beyond, proof by contradiction (e.g. √2 is irrational) and contrapositive arguments are needed; AS uses deduction, exhaustion and counter-example.",
  "⚠ In logic, 'P ⇒ Q' is true whenever P is false (vacuous truth); exam questions avoid relying on this."
 ],
 "history": "Euler noticed in 1772 that n² + n + 41 is prime for n = 0, 1, …, 39, a famous warning that many confirming cases are not a proof: n = 40 gives 1681 = 41².",
 "uses": [
  "Choosing ⇒, ⇐ or ⇔ (template logic-connectives)",
  "Proof by deduction and exhaustion (template proof-deduction-algebraic)",
  "Disproof by counter-example (template disproof-counterexample)"
 ],
 "working": {
  "what_examiners_expect": [
   "For connectives: one symbol per part; each part judged on its own (symbols may repeat).",
   "Define variables as integers, e.g. 'let n = 2k + 1 where k is an integer'.",
   "Show every case and the algebra for each.",
   "Justify the final property in words, then conclude.",
   "For a counter-example: state the values, show the calculation, and say it disproves the statement."
  ],
  "mark_lines": [
   ML("P ⇒ Q (y given implies dy/dx, but not conversely)", "B1", "One-way: the converse fails by the constant of integration.", 2, "jun2018", "3(i)"),
   ML("P ⇔ Q for x⁵ − 32 = 0 (x real) and x = 2", "B1", "Both directions hold for real x.", 2, "jun2018", "3(ii)"),
   ML("P ⇒ Q for ln y < 0 and y < 1", "B1", "y < 1 includes y ≤ 0 where ln y is undefined.", 2, "jun2018", "3(iii)"),
   ML("N = 3k + 1 or 3k + 2; squares written as 3(…) + 1; conclusion that p is an integer", "M1 M1 A1 A1 E1", "All cases, both expansions, explicit conclusion.", 1, "jun2018", "5"),
   ML("Odd case 4(k² + k) + 2, with reason it is not a multiple of 4", "M1 A1 A1", "Justification needed, not assertion.", 1, "jun2019", "5(b)"),
   ML("(2k − 1)(2k + 1) + 1 = 4k² = (2k)², so the square of an even number", "M1 A1 M1 A1", "Conclude that the base is even.", 1, "nov2021", "8(b)"),
   ML("x = π + 4, y = 4 − π irrational; x + y = 8 rational, so the statement is false", "M1 A1", "Must comment that the sum is rational.", 2, "jun2022", "3")
  ],
  "accepted_alternatives": [
   "N = 3k + 1 and 3k − 1 as the cases (June 2018 5).",
   "2n − 1 and 2n + 1, or n and n + 2 with an argument that n + 1 is even (Nov 2021 8(b))."
  ],
  "refused": [
   "Numerical examples as 'proof' (June 2019 5(b)).",
   "Reusing a letter from the question (June 2018 5).",
   "'This is not a multiple of 4' with no reason.",
   "Counter-examples with rational numbers such as 1/3 + 2/3 or √4 + √9 (June 2022 3 examiners' report)."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. (a) For each pair, choose ⇒, ⇐ or ⇔ to connect P and Q: (i) P: x² = 9, Q: x = 3; (ii) P: x > 2, Q: x² > 4; (iii) P: ln x = 0, Q: x = 1. (b) Prove that the sum of any three consecutive integers is divisible by 3. (c) Disprove: 'n² + n + 41 is prime for every positive integer n'.",
  "lines": [
   L("(i) P ⇐ Q: x = 3 gives x² = 9, but x² = 9 also allows x = −3", "B1", "Converse fails by counter-example."),
   L("(ii) P ⇒ Q: x > 2 ⇒ x² > 4; but x = −3 has x² > 4 with x < 2", "B1", "Counter-example to the converse."),
   L("(iii) P ⇔ Q: ln x = 0 exactly when x = e⁰ = 1", "B1", "Both directions."),
   L("(b) Let the integers be n, n + 1, n + 2 where n is an integer", "M1", "General form with n defined as an integer."),
   L("Sum = 3n + 3 = 3(n + 1), and n + 1 is an integer", "A1", "Factor shown and justified."),
   L("So the sum is divisible by 3 for every integer n.", "E1", "Conclusion."),
   L("(c) n = 40: 40² + 40 + 41 = 1681 = 41 × 41, which is not prime, so the statement is false.", "M1 A1", "Counter-example with calculation and conclusion.")
  ],
  "answer": "(i) ⇐, (ii) ⇒, (iii) ⇔; sum = 3(n + 1); n = 40 gives 41², not prime."
 },
 "traps": [
  "Choosing ⇔ by default (the commonest error in P2 June 2018 3).",
  "Assuming each symbol is used once across parts.",
  "Proving only one case (e.g. odd but not even).",
  "Stating a divisibility claim without justification.",
  "Missing the concluding sentence."
 ],
 "reasoning_checks": [
  RC("P: n is divisible by 6. Q: n is divisible by 3. Which connective, and which of P, Q is necessary for the other?", "P ⇒ Q (6 = 2 × 3); the converse fails (n = 3). Q is necessary for P; P is sufficient for Q."),
  RC("Show that 'the product of two irrational numbers is irrational' is false.", "√2 × √2 = 2, which is rational; √2 is irrational, so this is a counter-example."),
  RC("A student checks n² + 1 for n = 1 to 20 and finds no multiple of 4. Why is that not a proof, and how would you prove it?", "Examples cannot cover all integers. Exhaustion: n = 2k gives 4k² + 1; n = 2k + 1 gives 4(k² + k) + 2; neither is a multiple of 4 since they leave remainders 1 and 2.")
 ]
})

# ---------------------------------------------------------------- V-context
ITEMS.append({
 "id": "V-context", "name": "Answering in context",
 "premises": [
  P("'In context' means: use the words of the situation (what is measured, of whom, in what units), not just mathematical words.", "definition"),
  P("Mark schemes for interpretations require context: e.g. '25 represents room temperature' (P2 June 2018 6(ii); 'initial' refused), 'negative correlation: students who study more tend to earn less' (P1 June 2022 8(a): first mark must be in context).", "mark-scheme rule"),
  P("Hypothesis test conclusions must be in context and non-definite (every P1 test).", "mark-scheme rule"),
  P("Units are required when the question asks for them or the scheme states 'units essential' (e.g. 50 mph, P1 Nov 2021 5(b); deceleration 11 m s⁻², P2 Nov 2020 10(a)).", "mark-scheme rule"),
  P("Interpretations of parameters: a constant term is often a starting value or long-term value; a coefficient is often a rate.", "established result")
 ],
 "concrete_case": "Model: temperature of tea T = 20 + 70e^(−0.1t) (°C, t in minutes). Mathematical reading: as t → ∞, T → 20; at t = 0, T = 90. In context: 20 °C is the room temperature the tea cools towards; 70 is how many degrees hotter than the room the tea is at the start; 90 °C is the initial temperature. 'The horizontal asymptote is 20' is true but scored nothing in the comparable P2 June 2018 6(ii), because it is a statement about the graph, not the tea.",
 "derivation": [
  "Why context: modelling questions test whether you can translate between mathematics and the real situation in both directions.",
  "Recipe: name the quantity (who/what), say what the number tells you about it, include units.",
  "For parameters: substitute special values (t = 0 for an initial value, t → ∞ for a long-term value) and translate.",
  "For signs: a negative acceleration in the direction of motion is a deceleration; state its size as positive with units.",
  "For statistics: describe correlation as 'as x increases, y tends to …' with the actual variables; conclude tests about the population proportion in words."
 ],
 "statement": "Interpret every value, parameter or result as a statement about the real situation, naming the quantity, using its units, and (in statistics) using non-definite language.",
 "beyond_as": [
  "⚠ A model's parameters have physical meaning only within its range of validity (see M-model-critique)."
 ],
 "history": None,
 "uses": [
  "Interpreting model parameters and predictions (templates exponential-model-context, trig-model-context, pure-model-criticise)",
  "Kinematics interpretations: position, direction, deceleration (templates kinematics-calculus, two-bodies-meet-overtake, vector-forces-equilibrium-n2l)",
  "Test conclusions (template ht-binomial-test) and binomial assumptions (template binomial-model-validity)",
  "Correlation and LDS comments (templates scatter-correlation, lds-table-claims, lds-age-cohort-projection)",
  "Sampling criticism (template sampling-methods)"
 ],
 "working": {
  "what_examiners_expect": [
   "Name the real quantity ('the temperature of the room', 'the number of members at launch').",
   "Give units.",
   "Avoid purely graphical language unless asked.",
   "Statistics: name both variables or the population and property.",
   "Conclusions not definite: 'suggests', 'evidence that'."
  ],
  "mark_lines": [
   ML("'25 °C is the room temperature which the water approaches'", "B1", "Contextual meaning; 'initial' is refused.", 2, "jun2018", "6(ii)"),
   ML("'150 is the number of members initially (when t = 0)'", "B1", "Initial membership.", 2, "specimen", "3(b)"),
   ML("'Deceleration 11 m s⁻²'", "B1", "Positive value with units.", 2, "nov2020", "10(a)"),
   ML("'The motorcycle is ahead of the car'", "B1", "Relative position in words.", 2, "nov2020", "11(b)"),
   ML("'Negative correlation: students who study more hours tend to earn less'", "B1", "First mark must be in context.", 1, "jun2022", "8(a)"),
   ML("'Insufficient evidence that the proportion using the coffee shop has increased'", "A1ft", "In context, non-definite.", 1, "jun2022", "9(b)"),
   ML("'50 mph'", "A1", "Units essential.", 1, "nov2021", "5(b)"),
   ML("'The probability of seeing a kingfisher is the same on each day'", "B1", "Binomial condition stated in context.", 1, "jun2018", "11(i)")
  ],
  "accepted_alternatives": [
   "'Room temperature', 'minimum', 'lowest' for 25 (June 2018 6(ii)).",
   "Caution comments without context for the second mark in June 2022 8(a)."
  ],
  "refused": [
   "Geometric descriptions alone ('the asymptote') when a contextual meaning is asked.",
   "'Negative correlation' with no variables named (first mark lost).",
   "Generic binomial conditions ('fixed number of trials') with no context (June 2018 11(i)).",
   "Definite test conclusions."
  ],
  "dr": None
 },
 "worked_example": {
  "question": "ORIGINAL. The temperature T °C of a cup of tea t minutes after it is made is modelled by T = 20 + 70e^(−0.1t). (a) Explain the meaning of 20 and of 70 in this model. (b) Find the time taken for the tea to cool to 50 °C.",
  "lines": [
   L("20: the room temperature (°C), which the tea approaches in the long term", "B1", "As t → ∞, e^(−0.1t) → 0, so T → 20; stated in context."),
   L("70: the tea starts 70 °C above room temperature (initial temperature 90 °C)", "B1", "At t = 0, T = 20 + 70."),
   L("20 + 70e^(−0.1t) = 50 ⇒ e^(−0.1t) = 3/7", "M1", "Set up and rearrange."),
   L("−0.1t = ln(3/7) ⇒ t = 10 ln(7/3) = 8.47", "A1", "Solve with logs."),
   L("About 8.5 minutes after the tea is made", "—", "Final answer with units in context.")
  ],
  "answer": "20 °C is room temperature; 70 °C is the initial excess over room temperature; 50 °C is reached after about 8.47 minutes."
 },
 "traps": [
  "Graph language ('asymptote', 'y-intercept') instead of context.",
  "Missing units, or giving a deceleration as a negative number.",
  "Naming only one variable when describing correlation.",
  "Stating a test conclusion as fact."
 ],
 "reasoning_checks": [
  RC("A model gives v = 5 − 2t (m s⁻¹). Interpret 5 and −2 in context.", "5 m s⁻¹ is the initial velocity; −2 m s⁻² means the velocity decreases by 2 m s⁻¹ every second (a deceleration of 2 m s⁻² while moving in the positive direction)."),
  RC("Rewrite 'there is positive correlation' in context for a scatter of height (cm) against shoe size.", "Taller people tend to have larger shoe sizes."),
  RC("A test gives p-value 0.03 at 5% for H₁: p > 0.2 where p is the proportion of customers who complain. Write the conclusion in context.", "Reject H₀: there is evidence to suggest that the proportion of customers who complain is greater than 0.2.")
 ]
})
