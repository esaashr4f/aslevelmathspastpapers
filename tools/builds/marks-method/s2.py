from common import *


def L(write, mark, why):
    return {"write": write, "mark": mark, "why": why}


def setting_out_working():
    return {
        "why_it_matters": [
            "Premise 1 (convention, general instruction c): an M mark is for a method applied to this problem, and it can only be given if the examiner can see it or it is implied.",
            "Premise 2 (convention, instruction c): an A mark cannot be given without its M mark.",
            "Premise 3 (convention, instruction i): a wrong answer with no method scores 0; under DR, 'Show' or 'Determine' even a right answer needs its method.",
            "Deduction: the page, not your head, is what is marked. Working is the evidence for about 70% of all marks (M 35.3% + A 35.2%, computed in how_marking_works). Setting it out so each marked step is visible is therefore not style; it is how the marks become awardable.",
        ],
        "what_counts_as_working": [
            {"item": "The rule or condition you are using, written as its own line.", "example": "At a stationary point dy/dx = 0.  /  N2L for B: T − 0.2g = 0.2a.  /  Area = ½ab sin C.", "marks": "Often the M1 itself (e.g. P1 specimen 4(a), June 2023 6(b), June 2024 5(a), June 2026 6(b)(i): 'dy/dx = 0' not written lost a mark; trap 'stationary-condition')."},
            {"item": "The substituted line: the rule with this question's numbers in it, before evaluating.", "example": "18 = ½(u + 8) × 9", "marks": "The M mark 'applied to the problem' (instruction c). Protects the M even if the next arithmetic slips."},
            {"item": "Intermediate results, each labelled with what it is.", "example": "AB = OB − OA = 2i − 7j;  |AB| = √53", "marks": "Intermediate A1 marks and soi marks; also the points from which ft marks are given."},
            {"item": "The manipulation line in a DR/AG part (the step that does the work).", "example": "5^(5/2) = 5² × 5^(1/2)", "marks": "The M1 'intermediate step must be seen' (trap 'dr-key-line', 7 parts)."},
            {"item": "Reasons in words: why a root is rejected, why a point is a minimum, why the bracket is an integer.", "example": "sin x = −3 has no solutions since −1 ≤ sin x ≤ 1.", "marks": "B1/E1 marks (trap 'reject-invalid-root': 20 parts in 10 sessions)."},
            {"item": "The calculator inputs, when a calculator function produced a value.", "example": "X ~ B(25, 0.3), P(X ≤ 4) = 0.0905", "marks": "Spec 2c note 2: write the parameters you enter. Turns a BC answer into evidence of method if the value is wrong."},
            {"item": "A diagram, labelled.", "example": "Force diagram with T, 3g, R, F and the direction of motion.", "marks": "Some parts mark the diagram (P2 Nov 2020 9(b), June 2025 11(d)); elsewhere it prevents a missing force in N2L (trap 'n2l-right-body', 7 parts)."},
            {"item": "The conclusion sentence.", "example": "f(½) = 0, so (2x − 1) is a factor of f(x).", "marks": "E1/A1 in proofs, show-thats and tests (trap 'proof-conclusion', 6 parts; 'factor-theorem-conclusion', 3 parts)."},
        ],
        "what_does_not_count": [
            "A formula quoted but never used with numbers (instruction c: 'not usually sufficient ... just to quote a formula').",
            "Saying what you intend to do ('I will use the factor theorem') without doing it.",
            "Numbers that appear from the calculator with no line saying what they are (under DR they score nothing: spec 2d DR example 2).",
            "Working backwards from a printed answer to something true (it proves nothing unless every step reverses; P1 June 2023 7(a)(ii), trap 'inequality-proof').",
            "Trial and improvement where an analytical method is required (P1 June 2022 overview: 'trial and improvement rarely earns full credit'; trap 'dr-analytic-method').",
        ],
        "layout_rules": [
            {"n": 1, "do": "Read the command word and any DR banner first; decide the working level (table command_words below).", "protects": "All marks in DR/Determine/Show parts."},
            {"n": 2, "do": "One step per line. Each line is one operation (substitute, expand, collect, factorise, solve). Lines are written under each other with the = signs roughly aligned.", "why": "Each scheme mark sits on one operation. Two operations on one line hide the one the examiner is looking for (AG schemes: 'at least one line between ...').", "protects": "M marks and AG A marks."},
            {"n": 3, "do": "Write the rule or formula you use first, then the same thing with numbers substituted, then evaluate.", "why": "The substituted line is the M mark. If the evaluation slips, M is kept.", "protects": "M marks (35.3% of all marks)."},
            {"n": 4, "do": "Label what each line finds: 'dy/dx = ...', 'AB = ...', 'P(X ≥ 8) = ...', 'Tension: T = ...'.", "why": "Unlabelled numbers cannot be matched to the scheme's lines; labels also stop you answering the wrong quantity (trap 'requested-form').", "protects": "soi and intermediate A marks."},
            {"n": 5, "do": "Keep exact values (fractions, surds, ln 3, π) or at least 4 s.f. (preferably the full calculator value stored in memory) until the final line; round only the final answer.", "why": "Rounding early can push the final answer outside the 3 s.f. or awrt range (trap 'premature-rounding'); exact parts are cao on an exact form (trap 'exact-when-asked', 13 parts).", "protects": "Final A1."},
            {"n": 6, "do": "Give the final answer on its own line, in the form asked, with units if the question uses them; underline or box it.", "why": "Answer form is marked (trap 'y-equals', 'coordinates-paired', 'plus-c': 6, 7 and 10 parts).", "protects": "Final A1."},
            {"n": 7, "do": "Draw a labelled diagram for mechanics (every force, its direction, the positive direction, the acceleration) and geometry/vectors (points, given lengths, right angles).", "why": "P1 June 2023 Q8: poor diagrams misplaced the point and candidates could not complete the geometry; P2 Nov 2020 9: forces omitted in N2L.", "protects": "M1 for N2L/geometry setup and its dependent marks."},
            {"n": 8, "do": "To abandon work, draw one neat line through it so it stays readable. Leave only one final answer.", "why": "Instruction g: with several uncrossed attempts the LAST is marked (unless it only repeats part of the first or is substantially less complete); crossed-out work is still marked if everything is crossed out.", "protects": "Avoids your better attempt being ignored."},
            {"n": 9, "do": "Use correct notation: =, ≡, ⇒ used properly; brackets around negative terms when raising to powers; sin²x not sin x²; vectors as i, j or columns; P(X ≤ 4) not calculator syntax; ∫ and dx removed from the answer.", "why": "Spec 2c note 3; ER P1 June 2023 Q1 ('sin x2'), P1 June 2019 Q1, P1 June 2018 Q7.", "protects": "A marks for the form of the answer."},
            {"n": 10, "do": "Write reasons and conclusions as short sentences with 'so' or 'since'.", "why": "E marks and final AG marks are for the deduction, which must be written (trap 'explicit-comparison').", "protects": "E1 and final A1."},
        ],
        "notation_table": [
            {"write": "sin²x", "not": "sin x² or sinx^2", "evidence": "P1 June 2023 ER Q1"},
            {"write": "(−2x)³ = −8x³", "not": "−2x³", "evidence": "P1 June 2022 ER Q1: sign or cube lost"},
            {"write": "X ~ B(20, 0.35); P(X ≤ 9) = 0.878", "not": "binomcdf(20, 0.35, 9) = 0.878", "evidence": "Spec 2c note 3; data/gaps.json gap-137"},
            {"write": "AB = 2i − 7j (a vector); |AB| = √53 (a length)", "not": "AB = √53 when the vector is asked", "evidence": "P1 June 2023 2(a)(ii) ER: ratio of lengths, not vectors"},
            {"write": "x = (−3 ± √17)/2", "not": "x1 = 0.56, x2 = −3.56 (calculator labels)", "evidence": "Spec 2c note 3"},
            {"write": "2.4 × 10⁻³", "not": "2.4E-3", "evidence": "Spec 2c note 3"},
            {"write": "lim as h → 0", "not": "'let h = 0'", "evidence": "P1 June 2026 5(b), trap 'fp-limit'"},
            {"write": "{x : x < −1} ∪ {x : x > 3}", "not": "{x < −1} ∩ {x > 3}", "evidence": "P2 June 2024 3(b), trap 'set-notation'"},
            {"write": "−2 < x < 3, or x > −2 and x < 3", "not": "x > −2 or x < 3", "evidence": "trap 'or-and' (accepted forms listed in analysis guidance)"},
        ],
        "command_words": command_words(),
        "real_evidence_2022": {
            "source": "text/p1-jun2022-er.txt lines 141-172 ('How much working needs to be shown to gain full marks?').",
            "the_dilemma": "Candidates are expected to use calculator functions that short-cut techniques (definite integration, solving quadratics and cubics, mean and standard deviation), AND to show understanding of exactly those techniques. OCR resolves this with command words, defined on pages 10-15 of the specification.",
            "Q4_DR": {
                "ref": r("1/jun2022/4(b)"),
                "what_happened": "Question 4 carried 'In this question you must show detailed reasoning'. In 4(b), solving 5 sin x − 1 = 2cos²x, candidates had to show a method — factorising, the quadratic formula or completing the square — to solve the quadratic 2sin²x + 5 sin x − 3 = 0. Those who reached the quadratic and simply wrote down the correct solutions lost one method mark (the scheme's second M1). Others lost the B1 for not saying why sin x = −3 was rejected.",
                "scheme": "M1 cos²x = 1 − sin²x; M1 solve 2sin²x + 5sin x − 3 = 0 by factorising or formula; A1ft sin x = 0.5; B1 state sin x = −3 has no solution; A1 30° and 150°, no extras.",
            },
            "Q8b_Find": {
                "ref": r("1/jun2022/8(b)"),
                "what_happened": "Q8(b) began 'Find' (the mean and standard deviation of students' study hours). 'Find' means working may be needed but none is required; a calculator answer is acceptable. A further clue: 2 marks for 2 answers (B1 mean 28.9, B1 sd 7.93). Examiners expected candidates to use the calculator's statistics mode and write the two answers down. Many did. Many others showed working by hand and some made arithmetic errors or only found the mean, and lost marks. Candidates may show working if they wish.",
                "advice_from_report": "When you use a calculator 'short-cut' function as in 8(b), carry out the calculation twice as a check.",
            },
            "Q11_Determine": {
                "refs": rs("1/jun2022/11(a)(i)", "1/jun2022/11(a)(ii)"),
                "what_happened": "'Determine' also means each stage of the working must be shown. In 11(a)(i) a correct answer without working scored 1 out of 2; in 11(a)(ii) a correct answer with no or inadequate working scored 2 out of 3 (scheme note: correct answer with no working M1 M0 A1).",
            },
            "rule_you_take_away": "Read the command word before you start. DR or Determine: every stage on the page (and for a quadratic, a named method). Find: use the calculator efficiently, write the answer (and the inputs), and repeat the calculator entry as a check. The mark count is a clue: 1 mark per answer means no working is expected.",
        },
    }


def command_words():
    out = []
    out.append({
        "word": "State / Give / Write down",
        "working_required": "None. Neither working nor justification is required (spec 2d). Usually B1 per item.",
        "frequency": "State 43 parts, Write down 15, Give 4 (analysis command_word counts).",
        "what_scores": "Exactly the object asked for, complete: both coordinates; the distribution with its parameters; the full inequality; the name and all details of a transformation.",
        "how_lost": [
            "Incomplete object: 'binomial' without n and p (P1 June 2024 4(b)(ii): B2 for B(12, b), B1 only for binomial with n = 12 or p = b).",
            "Spending time on working for a 1-mark part (no marks for it).",
            "A list of alternatives hedging between answers: a wrong extra answer cancels the right one (trap 'no-extra-answers').",
        ],
        "evidence": rs("1/jun2024/4(b)(ii)", "2/nov2021/2", "2/jun2019/2(b)", "1/jun2022/9(a)(i)"),
        "example": {
            "question": "Original. Write down the coordinates of the turning point of y = 2(x − 3)² + 5. [2 marks]",
            "loses": {"lines": [L("x = 3", "B1", "Correct x-coordinate."), L("(no y-coordinate)", "B0", "Coordinates means both values; the y-coordinate mark has nothing to award.")], "score": "1/2"},
            "full": {"lines": [L("(3, 5)", "B1 B1", "The squared term is 0 when x = 3, giving its least value, so y = 5 there. No working is required for 'Write down'.")], "score": "2/2"},
            "why": "(x − 3)² ≥ 0 with equality only at x = 3, so the minimum of y is 2 × 0 + 5 = 5 at x = 3.",
        },
    })
    out.append({
        "word": "Find / Calculate / Solve (no DR)",
        "working_required": "Working may be necessary, but no justification is required; a calculator may do the work (spec 2d). A correct answer alone normally scores full marks; a wrong answer alone scores 0.",
        "frequency": "Find 122 parts, Calculate 14, Solve 3 (without DR).",
        "what_scores": "The correct answer in the required form and accuracy. Write the method anyway as insurance unless the marks clearly equal the number of answers (P1 June 2022 Q8(b): 2 marks, 2 answers).",
        "how_lost": [
            "Wrong answer with no method: 0 (instruction i). P1 June 2023 4(a), 4(b), 6(a) and June 2026 4(a), 7(a): bare answers were capped or scored 0 (trap 'answer-only-gamble', 7 parts).",
            "Calculator function used once, wrong entry, no check (P1 June 2022 8(b) ER).",
            "Hand working with arithmetic errors where a calculator answer was expected (P1 June 2022 8(b) ER).",
        ],
        "evidence": rs("1/jun2022/8(b)", "1/jun2023/4(a)", "1/jun2023/6(a)", "1/jun2026/7(a)"),
        "example": {
            "question": "Original. The numbers of books read by five students are 4, 7, 7, 9, 13. Find the mean and the standard deviation. [2 marks: B1 B1]",
            "loses": {"lines": [L("Mean = 40/5 = 8", "B1", "Correct."), L("s.d. = √(Σ(x − 8)²/(5 − 1)) = √(44/4) = 3.32", "B0", "Uses divisor n − 1. P1 June 2022 8(b) scheme: sd cao (divisor n), and the pitfall noted is the n − 1 value.")], "score": "1/2"},
            "full": {"lines": [L("Mean = 8", "B1", "From calculator statistics mode (BC); Σx = 40."), L("s.d. = 2.97 (3 s.f.)", "B1", "Calculator σx = √(364/5 − 8²) = √8.8 = 2.966... Re-entered the data once to check.")], "score": "2/2"},
            "why": "The standard deviation used in H230 has divisor n: s.d. = √(Σx²/n − x̄²). Here Σx² = 16 + 49 + 49 + 81 + 169 = 364.",
        },
    })
    out.append({
        "word": "Determine",
        "working_required": "Justification for every result, including working where appropriate (spec 2d). Treat it like DR: method lines, conditions, reasons.",
        "frequency": "93 parts in all: Determine 81, Hence determine 4, Determine (DR) 3, 'Use (differentiation / first principles / ...) to determine' 4, Hence or otherwise determine 1.",
        "what_scores": "The scheme's method lines visible: the condition (dy/dx = 0), the equation formed and solved, the substitution, the conclusion.",
        "how_lost": [
            "Correct answer, no working: P1 June 2022 11(a)(i) scored 1/2, 11(a)(ii) 2/3 (ER lines 170-174).",
            "P1 Nov 2020 2(b), Nov 2021 5(b), 12(c), June 2022 5(a), June 2019 7(c); P2 Nov 2020 5(b), 11(a), June 2024 7(a)(ii): Determine parts lost A1 or all marks without working (traps 'determine', 8 parts; p2-nm-12).",
        ],
        "evidence": rs("1/jun2022/11(a)(i)", "1/jun2022/11(a)(ii)", "1/nov2020/2(b)", "1/nov2021/5(b)", "2/nov2020/11(a)", "2/jun2024/7(a)(ii)"),
        "example": {
            "question": "Original. Determine the coordinates of the stationary points of y = 2x³ − 9x² + 12x + 1. [4 marks: M1 M1 A1 A1]",
            "loses": {"lines": [L("(1, 6) and (2, 5)", "SC at most", "'Determine' removes the rule that a correct answer implies the method (instruction c). With no derivative, no dy/dx = 0 and no solving, the M marks have no evidence; schemes typically give 0 or a special-case mark.")], "score": "0 or 1/4"},
            "full": {"lines": [
                L("dy/dx = 6x² − 18x + 12", "M1", "Differentiation attempted, powers reduced by one (the scheme's first line)."),
                L("At a stationary point dy/dx = 0: 6x² − 18x + 12 = 0", "M1", "The stationary condition written and applied (trap 'stationary-condition')."),
                L("x² − 3x + 2 = 0, (x − 1)(x − 2) = 0, so x = 1 or x = 2", "A1", "Both x-values, by factorising."),
                L("x = 1: y = 2 − 9 + 12 + 1 = 6;  x = 2: y = 16 − 36 + 24 + 1 = 5.  Stationary points (1, 6) and (2, 5)", "A1", "Both coordinates, paired."),
            ], "score": "4/4"},
            "why": "A stationary point is where the gradient is zero, and the gradient of the curve is dy/dx; so the x-coordinates are the solutions of dy/dx = 0.",
        },
    })
    out.append({
        "word": "Show that (and Verify)",
        "working_required": "Every step, because the result is given (spec 2d). The line before the printed result must appear, and the result must be written exactly. 'Verify' needs a clear substitution of the given value and the conclusion.",
        "frequency": "Show that 32 parts, Show that (DR) 4, Hence show that 2, Verify 1; 42 parts are typed show-that, 49 AG annotations in the schemes.",
        "what_scores": "See show_that section: each scheme line visible, the line before the answer, the answer exactly, the conclusion.",
        "how_lost": [
            "Jumping from the substitution to the printed result: final A1 lost (trap 'ag-line-before': 25 parts in 10 sessions).",
            "'49 = 49' without the arithmetic that produced it (P2 June 2025 3(a) scheme: A0).",
            "Conclusion missing after a factor-theorem substitution (P2 Nov 2020 4(a), Nov 2021 8(b), June 2025 4(b)).",
        ],
        "evidence": trap_refs("ag-line-before")[:6],
        "example": {
            "question": "Original. Show that the curve y = x³ − 3x² + 4 has a stationary point at (2, 0). [3 marks: M1 A1 A1]",
            "loses": {"lines": [L("dy/dx = 3x² − 6x", "M1", "Correct differentiation."), L("= 0 at x = 2, so (2, 0) is a stationary point", "A0 A0", "Asserts the given fact without evaluating 3(2)² − 6(2), and never checks that the point is on the curve.")], "score": "1/3"},
            "full": {"lines": [
                L("dy/dx = 3x² − 6x", "M1", "Differentiation."),
                L("At x = 2: dy/dx = 3(4) − 6(2) = 12 − 12 = 0, so the gradient is zero there", "A1", "The substitution and its evaluation are visible; this is the line before the conclusion."),
                L("At x = 2: y = 8 − 12 + 4 = 0, so (2, 0) lies on the curve and is a stationary point", "A1", "Second condition checked, conclusion stated."),
            ], "score": "3/3"},
            "why": "'Stationary point at (2, 0)' contains two claims: the point is on the curve AND the gradient there is zero. Each needs its own evaluated line (trap 'verify-every-condition').",
        },
    })
    out.append({
        "word": "Hence",
        "working_required": "Start from the result just found (spec 2d). A different method, however correct, can score 0. Under DR the 'hence' working must also be fully shown.",
        "frequency": "Hence solve 6 (4 DR), Hence determine 4, Hence find 5 (2 DR), Hence show 2, Hence prove 1, Hence estimate 1, Hence use 1.",
        "what_scores": "A visible first line that uses the earlier result (the factor, the identity, the line of best fit, the substitution).",
        "how_lost": [
            "P1 June 2022 6(b)(iii): candidates ignored 'Hence' and used the raw data instead of their line of best fit (ER).",
            "P1 June 2024 7(b): 'Hence' and DR were ignored, so the identity from (a) was not used and working was missing (ER).",
            "P2 Nov 2020 4(c)(i): did not see the substitution e^(−t) = x linking the equation to the earlier cubic (ER).",
        ],
        "evidence": rs("1/jun2022/6(b)(iii)", "1/jun2024/7(b)", "2/nov2020/4(c)(i)", "1/jun2019/3(b)", "1/specimen/6(b)"),
        "example": {
            "question": "Original. f(x) = x³ + 2x² − 5x + 2. (a) Show that (x − 1) is a factor of f(x). (b) Hence solve f(x) = 0, giving exact answers. [(b) 4 marks: M1 A1 M1 A1]",
            "loses": {"lines": [L("x = 1, x = 0.5616, x = −3.5616 (calculator cubic solver)", "0/4", "Not exact, not from (a), and no method: 'Hence' means start from the factor (x − 1).")], "score": "0/4"},
            "full": {"lines": [
                L("f(x) = (x − 1)(x² + 3x − 2)", "M1 A1", "Uses the factor from (a); the quadratic factor found by division or comparing coefficients (check: x³ + 3x² − 2x − x² − 3x + 2 = x³ + 2x² − 5x + 2)."),
                L("x² + 3x − 2 = 0: x = (−3 ± √(9 + 8))/2 = (−3 ± √17)/2", "M1", "Quadratic formula applied to the quadratic factor."),
                L("x = 1, x = (−3 + √17)/2, x = (−3 − √17)/2", "A1", "All three exact roots."),
            ], "score": "4/4"},
            "why": "If (x − 1) is a factor then f(x) = (x − 1)q(x) for a quadratic q; f(x) = 0 exactly when x − 1 = 0 or q(x) = 0, so the cubic splits into a linear and a quadratic equation.",
        },
    })
    out.append({
        "word": "Hence or otherwise",
        "working_required": "Any valid method scores full credit; using the previous result is quicker (spec 2d). Working level is set by the rest of the wording (Determine, DR).",
        "frequency": "3 parts (Hence or otherwise determine/solve).",
        "what_scores": "A complete valid method. Using the earlier result usually saves time.",
        "how_lost": [
            "P1 June 2025 3(b) ('hence or otherwise determine' the centre and radius): candidates completed the square on y unnecessarily and confused r with r² (ER).",
            "P1 specimen 7(b): the intended route was the sketch's roots; the interval between the roots scored M1 A1ft.",
        ],
        "evidence": rs("1/jun2025/3(b)", "1/specimen/7(b)"),
        "example": {
            "question": "Original. (a) Show that (x + 3)² − 4 ≡ x² + 6x + 5. (b) Hence or otherwise solve x² + 6x + 5 = 0. [(b) 2 marks: M1 A1]",
            "loses": {"lines": [L("x = 1 or x = 5", "M0 A0", "Wrong answers (sign error) with no method score 0.")], "score": "0/2"},
            "full": {"lines": [
                L("Using (a): (x + 3)² − 4 = 0, so (x + 3)² = 4, x + 3 = ±2", "M1", "Uses the completed square (the 'hence' route). Factorising (x + 1)(x + 5) = 0 would also earn M1 ('or otherwise')."),
                L("x = −1 or x = −5", "A1", "Both roots; the ± kept."),
            ], "score": "2/2"},
            "why": "A square equals 4 when its base is 2 or −2; dropping the negative root loses a solution (trap 'missing-solutions').",
        },
    })
    out.append({
        "word": "In this question you must show detailed reasoning (DR)",
        "working_required": "A detailed and complete analytical method, with enough detail that the line of argument can be followed. The calculator may be used for checking or evaluating a function at a point, but not as evidence of method (spec 2d). Calculator-only answers score 0 or a special case.",
        "frequency": "60 of 531 parts (11%), in every session.",
        "what_scores": "Every algebraic step: substitution, rearrangement, a named method for each equation (factorise / formula / complete the square), each intermediate evaluation, rejection reasons, conclusion.",
        "how_lost": [
            "P1 June 2022 4(b): quadratic obtained then roots just written down: one M mark lost (ER lines 156-160).",
            "Spec 2d DR example 2: writing ∫₀¹ (x³ + 4x² − 1) dx = 7/12... from the calculator scores no marks; the integrated expression and the substituted limits must be seen.",
            "One scheme gave 0/9 for a bare a = 27 (trap 'dr-answer-only': 27 parts in 9 sessions).",
            "Under DR, cubic roots must come from the factor theorem then division; trial and improvement scores 0 (trap 'dr-analytic-method').",
        ],
        "evidence": rs("1/jun2022/4(b)", "1/jun2022/2(b)", "1/jun2024/7(b)", "2/jun2025/8(b)", "2/nov2020/4(c)(i)", "2/jun2025/2"),
        "example": {
            "question": "Original. In this question you must show detailed reasoning. Solve 2cos²x + 3 sin x = 3 for 0° ≤ x ≤ 360°. [5 marks: M1 A1 M1 A1 A1]",
            "loses": {"lines": [
                L("2(1 − sin²x) + 3 sin x = 3", "M1", "Identity used."),
                L("2sin²x − 3 sin x + 1 = 0", "A1", "Correct quadratic."),
                L("sin x = 0.5 or sin x = 1", "M0", "Roots written straight from the calculator's equation solver: no factorising, formula or completing the square, exactly as in P1 June 2022 Q4(b)."),
                L("x = 30°, 150°, 90°", "A1 A1", "Correct angles; but the solving M mark is gone."),
            ], "score": "4/5 at best (and 0 if the quadratic line were also skipped)"},
            "full": {"lines": [
                L("2(1 − sin²x) + 3 sin x = 3", "M1", "Uses cos²x = 1 − sin²x to get one trig function."),
                L("2sin²x − 3 sin x + 1 = 0", "A1", "Collected correctly (2 − 2sin²x + 3 sin x − 3 = 0, multiplied by −1)."),
                L("(2 sin x − 1)(sin x − 1) = 0, so sin x = 1/2 or sin x = 1", "M1", "Named method visible: factorisation."),
                L("sin x = 1/2: x = 30° or x = 180° − 30° = 150°", "A1", "Both angles from the symmetry of sine."),
                L("sin x = 1: x = 90°.  Solutions: x = 30°, 90°, 150°", "A1", "All solutions, no extras in the interval."),
            ], "score": "5/5"},
            "why": "Using sin²x + cos²x = 1 turns the equation into a quadratic in the single unknown s = sin x; each value of s then gives angles from the sine graph's symmetry about 90°.",
        },
    })
    out.append({
        "word": "Sketch (and Draw / Plot / Indicate)",
        "working_required": "A diagram, not to scale, with the main features: turning points, asymptotes, axis intercepts, behaviour for large |x| (spec 2d). Values of intercepts are usually marked; no calculation needs to be shown unless asked.",
        "frequency": "Sketch 9, Draw 4, plus 'On your sketch show', 'Indicate', 'Complete', 'Show on a diagram' (17 parts typed sketch).",
        "what_scores": "Correct shape and orientation (B1), each required feature labelled with its value (B1 each), asymptotes approached but not crossed, repeated roots touching.",
        "how_lost": [
            "P1 June 2018 6(i): curves bending away from asymptotes (B1dep* for approaching the axes at all four ends).",
            "P1 June 2018 6(ii): minimum drawn at the origin instead of (3, 0); orientation wrong.",
            "P2 Nov 2020 2(a): poor asymptotic behaviour, wrong shape for ln x.",
            "P2 June 2023 9(b): relative gradients on a v-t graph did not match the information.",
        ],
        "evidence": rs("1/jun2018/6(i)", "1/jun2018/6(ii)", "2/nov2020/2(a)", "2/jun2023/9(b)", "1/nov2020/5(b)"),
        "example": {
            "question": "Original. Sketch y = (x − 1)²(x + 2), showing the coordinates of the points where the curve meets the axes. [3 marks: B1 B1 B1]",
            "loses": {"lines": [L("A cubic crossing the x-axis at three points with no values marked", "B0 B0 B0 or B1", "Wrong shape at x = 1 (a squared factor gives a touch, not a cross) and no intercepts labelled.")], "score": "0 or 1/3"},
            "full": {"lines": [
                L("Positive cubic shape: from bottom-left to top-right", "B1", "Leading term x³ has positive coefficient, so y → −∞ as x → −∞ and y → +∞ as x → +∞."),
                L("Crosses x-axis at (−2, 0); touches x-axis at (1, 0) (a minimum there)", "B1", "Single factor (x + 2): sign changes, crosses. Squared factor (x − 1)²: sign does not change, touches."),
                L("y-intercept (0, 2) marked", "B1", "x = 0: (−1)²(2) = 2."),
            ], "score": "3/3"},
            "why": "Near x = 1 the factor (x − 1)² is never negative, so y has the sign of (x + 2) on both sides of 1: positive. The curve comes down to 0 and goes back up: it touches.",
        },
    })
    out.append({
        "word": "Explain / Comment / Suggest / Give a reason",
        "working_required": "Ordinary English meaning (spec 2d). Marked with B1/E1 for one specific idea; nearly always it must be 'in context'.",
        "frequency": "Explain 33, Suggest 12, Comment 5, Give a reason 4, Give another reason 1 (115 parts typed explain, interpret, model-evaluate or state).",
        "what_scores": "A clear verdict (Yes/No) if a judgement is asked, the specific deciding fact (a value, a sign, a data comparison), the context named, one point per mark. See the explain section.",
        "how_lost": [
            "P1 June 2022 8(a): 'negative correlation' without naming the two variables did not earn the first mark (ER).",
            "P1 June 2023 overview: an answer 'in context' gets no credit without context.",
            "P1 June 2026 3(b), P2 Nov 2021 6(a): vague features ('because of the second derivative') refused (trap 'name-the-feature').",
        ],
        "evidence": rs("1/jun2022/8(a)", "1/jun2023/12(b)", "1/jun2026/3(b)", "2/nov2021/6(a)", "1/jun2024/13(a)"),
        "example": {
            "question": "Original. A ball is dropped from a tower 30 m high. Its height above the ground after t seconds is modelled by h = 30 − 4.9t². Explain why the model is not valid when t = 3. [1 mark: B1]",
            "loses": {"lines": [L("Because the model is only an approximation.", "B0", "Generic: true of every model, says nothing about t = 3.")], "score": "0/1"},
            "full": {"lines": [L("At t = 3, h = 30 − 4.9 × 9 = −14.1, which is negative, but the ball cannot be below the ground; it has already landed (h = 0 at t ≈ 2.47 s).", "B1", "Specific value, the contradiction with reality, and the context.")], "score": "1/1"},
            "why": "A model is only meant to describe the situation it was built for (the fall). After landing, the ball stops, but the formula keeps going.",
        },
    })
    out.append({
        "word": "Prove (and Show by counter-example / Disprove)",
        "working_required": "A formal argument: variables defined, correct algebra, a concise conclusion (spec 2d). Examples do not prove a general statement; one checked counter-example disproves one.",
        "frequency": "Prove 8, Prove (DR) 1, Hence prove 1, Show by counter-example 1, Give a counter example 1 (13 parts typed prove).",
        "what_scores": "See proof section: setup with a general integer, expansion, the form that proves the claim, a statement of why (bracket is an integer), conclusion.",
        "how_lost": [
            "P1 June 2018 5, June 2019 5(b), Nov 2021 8(b): numerical checks offered as proof; one case only; integer not justified (traps 'examples-not-proof', 'integer-justified').",
            "P1 June 2019 5(a), P2 specimen 6(a), June 2022 3: counter-example named but not checked or concluded.",
        ],
        "evidence": rs("1/jun2018/5", "1/jun2019/5(b)", "1/nov2021/8(b)", "2/jun2022/3", "2/specimen/6(b)"),
        "example": {
            "question": "Original. Prove that the product of two consecutive odd numbers is always one less than a multiple of 4. [4 marks: M1 A1 M1 E1]",
            "loses": {"lines": [L("1 × 3 = 3 = 4 − 1, 3 × 5 = 15 = 16 − 1, 5 × 7 = 35 = 36 − 1, so true", "0/4", "Three examples cannot show the claim for every pair; the scheme's marks are for general algebra.")], "score": "0/4"},
            "full": {"lines": [
                L("Let the odd numbers be 2n + 1 and 2n + 3, where n is an integer", "M1", "General consecutive odd numbers, variable defined."),
                L("(2n + 1)(2n + 3) = 4n² + 8n + 3", "A1", "Correct expansion: 4n² + 6n + 2n + 3."),
                L("= 4n² + 8n + 4 − 1 = 4(n² + 2n + 1) − 1", "M1", "Rewritten in the form 4 × (something) − 1."),
                L("n² + 2n + 1 is an integer, so the product is one less than a multiple of 4", "E1", "States why the form proves it, then concludes."),
            ], "score": "4/4"},
            "why": "Every odd number is 2n + 1 for some integer n (definition of odd), and the next odd number is 2 more. Algebra with a general n covers all pairs at once.",
        },
    })
    return out
