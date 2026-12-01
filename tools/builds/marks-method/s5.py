from common import *
from s2 import L

# The line the scheme needs immediately before each printed result (written from the scheme's marking points and notes).
LINE_BEFORE = {
    "1/jun2018/7(b)": "OB = a + c and OP = ½(a + c) = ½OB, so P is the midpoint of OB (as well as of AC) — then 'so the diagonals bisect each other'.",
    "1/jun2019/6(a)": "½xy sin 60° = (x + y)√3 → ½xy(√3/2) = (x + y)√3 → xy√3/4 = (x + y)√3 → xy = 4(x + y), then 4x + 4y = xy.",
    "1/nov2020/3(b)": "(cos θ − cos²θ)/(1 − cos θ) = cos θ(1 − cos θ)/(1 − cos θ) — the factorised numerator must be seen before cancelling to cos θ (scheme: 'must see factorised line').",
    "1/jun2023/1(a)": "(cos²x + sin²x)/cos x — the single fraction with the Pythagorean numerator, before = 1/cos x (scheme: 'must see line before answer').",
    "1/jun2025/4(a)": "(cos²θ − 1 + sin θ)/((1 − sin θ)cos θ) → (sin θ − sin²θ)/((1 − sin θ)cos θ) → sin θ(1 − sin θ)/((1 − sin θ)cos θ) before tan θ.",
    "1/jun2026/5(b)": "lim as h → 0 of (4x³ + 6x²h + 4xh² + h³ + 2) — the simplified quotient with the limit written, before 4x³ + 2.",
    "1/jun2026/6(a)": "A = x² + 4x(4/x²) — the substitution of h = 4/x² into the surface area, before x² + 16/x.",
    "1/jun2026/9(b)": "P(2)P(3) + P(3)P(2) written with the values, evaluated, before = 1/9.",
    "1/jun2026/10(a)": "The other class frequencies 125, 150, 125, 100 (sum 500) from the area scale, then the stated total 545 used: 545 − 500 = 45 (scheme: 'must have 545 − 500 soi to obtain AG').",
    "2/specimen/8": "dy/dx = (3/2)kx^(1/2); at x = 4 this is 3k; 3k = 3/2 — then k = 1/2 (E1 is 'AG: must be fully shown').",
    "2/jun2018/7(i)": "2 sin²x = cos²x + 5 cos x → 2(1 − cos²x) = cos²x + 5 cos x → 2 − 2cos²x = cos²x + 5 cos x, then 3cos²x + 5 cos x − 2 = 0.",
    "2/jun2019/6(a)": "6(1 − sin²θ) = sin θ + 4 — after tan θ cos θ = sin θ — then 6 − 6sin²θ = sin θ + 4 before 6sin²θ + sin θ − 2 = 0.",
    "2/jun2019/8(a)": "x²/(kx − 1) = 8 → x² = 8(kx − 1) = 8kx − 8 ('A1 AG with at least one further line').",
    "2/jun2019/11(a)": "P: 40 − T − 8 = 3a and Q: T − 2g = 2a; adding: 32 − 19.6 = 5a, 12.4 = 5a, before a = 2.48.",
    "2/nov2020/4(a)": "f(½) written out term by term and evaluated to an expression in k set equal to 0 (an intermediate line), before k = −37.",
    "2/nov2021/5(a)": "2 cos x × sin²x/cos²x = 3(1 + cos x) → 2(1 − cos²x) = 3 cos x(1 + cos x) → 2 − 2cos²x = 3 cos x + 3cos²x, before 5cos²x + 3 cos x − 2 = 0.",
    "2/jun2022/6(c)": "x² = 8(x − 3/2) → x² − 8x + 12 = 0 → (x − 2)(x − 6) = 0, so x = 2 or x = 6, then x = 2 chosen as the x-coordinate of C (scheme: if the quadratic is solved by calculator, both x = 2 and x = 6 must be seen with x = 2 chosen).",
    "2/jun2022/7(a)": "cos AOB = (20 + 25 − 53)/(2 × √20 × 5) = −8/(10√20) — then simplified (√20 = 2√5) to −2√5/25.",
    "2/jun2024/3(a)": "(2k − 3)² − 4k(2k + 1) < 0 → 4k² − 12k + 9 − 8k² − 4k < 0 → −4k² − 16k + 9 < 0, then multiply by −1 AND reverse the sign: 4k² + 16k − 9 > 0.",
    "2/jun2024/11(a)": "5T + 0.001T³ = 7.08(T − 5) → 5T + 0.001T³ = 7.08T − 35.4 → 0.001T³ − 2.08T + 35.4 = 0, then ×1000.",
    "2/jun2025/3(a)": "cos CAB = (4² + 9² − 7²)/(2 × 4 × 9) = (16 + 81 − 49)/72 = 48/72 — then 2/3 ('49 = 49 without an intermediate step is A0').",
    "2/jun2025/4(a)": "f′(2) = 6(4) − 2k(2) + 4 = 24 − 4k + 4 = 16 → 28 − 4k = 16, then k = 3.",
    "2/jun2025/7(a)": "f(x) = k(x − 3)² − 16; f(1) = 4k − 16 = 0 so k = 4; f(x) = 4(x² − 6x + 9) − 16 = 4x² − 24x + 36 − 16, then 4x² − 24x + 20.",
    "2/jun2025/8(a)": "The rearranged equation with e^x replaced, multiplied out (the line in e^y before collecting) then 3e^(2y) + 4e^y − 39 = 0 ('AG www').",
    "2/jun2025/9(b)": "dv/dt = 0 gives t = 4; v(4) written with k and set equal to 6.6 (an equation in k), then k = 7.4.",
}


def show_that():
    cases = []
    for ref in trap_refs("ag-line-before"):
        k = key_of(ref)
        p = PART[k]
        s = f"{k[0]}/{k[1]}/{k[2]}"
        cases.append({
            "ref": ref,
            "marks": p["marks"],
            "command_word": p["command_word"],
            "dr": p["dr"],
            "task": p["context"],
            "printed_result": p["answer"],
            "scheme_marks": mp_list(p),
            "scheme_notes": p["guidance"].get("notes", []),
            "line_before_the_result": LINE_BEFORE.get(s),
            "examiners_report": exam_note(k),
        })
    other = []
    for tid in ["factor-theorem-conclusion", "ag-by-calculator", "ag-inequality-sign", "verify-every-condition", "ag-sign-reasoning", "dr-key-line"]:
        t = TRAP[tid]
        other.append({"trap": tid, "title": t["title"], "rule": t["rule"], "why": t["why"], "lost": t["lost"], "scores": t["scores"], "refs": trap_refs(tid)})
    sessions = sorted({(c["ref"]["paper"], c["ref"]["slug"]) for c in cases})
    return {
        "what_a_given_answer_is": "A 'show that' (or 'prove that ... ≡', 'verify', or any part whose result is printed) gives you the answer. Schemes mark the final mark 'AG' (answer given). 42 of the 531 parts are typed show-that and the schemes carry 49 AG annotations.",
        "premises": [
            "P1 (convention, instruction b): answers given in the question must be validly obtained; key steps are always checked.",
            "P2 (fact): the printed result is visible to every candidate, so writing it shows nothing about you.",
            "P3 (convention, spec 2d 'Show that'): because the result is given, the explanation has to be detailed enough to cover every step.",
            "P4 (fact, from the 25 real cases below): when a line is missing between the working and the result, the examiner cannot tell whether you derived it or copied it, and examiners report that the gap is exactly where candidates hide sign errors ('fudging').",
        ],
        "deduction": "So the marks in a show-that are for the route, and the final mark is for the last visible step that turns your working into the printed result. That step must be small enough that a reader sees it is correct at a glance. Hence the core rule: write the line before the given answer, then the given answer exactly.",
        "core_rule": {
            "statement": "Write the line before the given answer, then the given answer exactly as printed, then 'as required'.",
            "the_cover_test": "Cover the printed answer with your hand. Look at your last line. Could a reader get to the printed answer from it in ONE obvious move (collecting like terms, cancelling a common factor, multiplying through by a number)? If not, a line is missing.",
            "evidence": f"Trap 'ag-line-before' in data/nearmiss-guide.json: {len(cases)} parts in {len(sessions)} sessions (P1 and P2, specimen to June 2026), listed in real_cases. The scheme notes say it directly: 'must see line before answer' (P1 June 2023 1(a)), 'A1 AG with at least one further line' (P2 June 2019 8(a)), 'at least one line of working from discriminant < 0 to result' (P2 June 2024 3(a)), '49 = 49 without intermediate step is A0' (P2 June 2025 3(a)).",
        },
        "rules": [
            {"n": 1, "rule": "Start from the question's left-hand side, or from the given facts, and work FORWARD to the result.", "why": "Starting from the result and reaching something true proves nothing unless every step reverses (P1 June 2023 7(a)(ii); P1 June 2025 4(a) ER 'circular arguments ... worked backwards unconvincingly'). Manipulating both sides at once is reported as lacking rigour (P1 June 2023 1(a) ER).", "refs": rs("1/jun2023/1(a)", "1/jun2025/4(a)", "1/jun2023/7(a)(ii)", "1/jun2019/6(a)")},
            {"n": 2, "rule": "Write each identity or law you use as it is applied: 'tan x = sin x/cos x', 'sin²x = 1 − cos²x', '2 log₂x = log₂x²'.", "why": "These are the M and B marks: P2 June 2018 7(i) M1 for tan, M1 for sin²; P2 June 2019 8(a) B1 for 2log₂x = log₂x².", "refs": rs("2/jun2018/7(i)", "2/jun2019/8(a)", "2/nov2021/5(a)")},
            {"n": 3, "rule": "Show the line before the result, then the result exactly as printed (same order of terms, same form), then 'as required'.", "why": "The AG A1 is for this step; 25 real cases.", "refs": trap_refs("ag-line-before")[:5]},
            {"n": 4, "rule": "Never change a sign, drop a term or 'tidy' to make your line match. If it doesn't match, find the error.", "why": "P2 June 2024 3(a): 'all inequality work must be correct for A1'; P2 June 2018 11(a)(i): sign fudging seen, full credit required u = −4 in the working.", "refs": rs("2/jun2024/3(a)", "2/jun2018/11(a)(i)")},
            {"n": 5, "rule": "When you multiply or divide an inequality by a negative number, write '(× −1, reverse the inequality)'.", "why": "Reaching the printed '>' from a '<' without the reversal shown loses the AG mark (trap 'ag-inequality-sign').", "refs": rs("2/jun2024/3(a)")},
            {"n": 6, "rule": "For a factor or root shown by substitution: write the substitution with every term visible, the arithmetic line, '= 0', and the conclusion sentence.", "why": "P2 Nov 2020 4(a) ('merely stating f(½) = 0 so k = −37 was insufficient'), Nov 2021 8(b) ('must show working and = 0'), June 2025 4(b) ('conclusion must be stated').", "refs": trap_refs("factor-theorem-conclusion")},
            {"n": 7, "rule": "When a quadratic leads to the given value, show both roots and reject the other with a reason.", "why": "P2 June 2022 6(c): 'if BC must see both roots and x = 2 chosen' (trap 'ag-by-calculator').", "refs": rs("2/jun2022/6(c)")},
            {"n": 8, "rule": "If you verify (substitute the given answer back) instead of deriving, check EVERY condition in the question and say that all hold.", "why": "Verification is allowed, but checking one condition is incomplete (trap 'verify-every-condition': P2 June 2025 4(a), 7(a)).", "refs": rs("2/jun2025/4(a)", "2/jun2025/7(a)")},
            {"n": 9, "rule": "When the printed answer is a speed, length or other magnitude, derive the signed quantity first and say why you take its size.", "why": "P2 June 2018 11(a)(i): u = −4 had to appear; 'u² = 16 so u = 4' assumes the answer (trap 'ag-sign-reasoning').", "refs": rs("2/jun2018/11(a)(i)")},
            {"n": 10, "rule": "With DR on a show-that, also write the intermediate step the scheme names (the rationalising multiplication, the split index, the vector sum before simplifying).", "why": "P1 June 2026 1(b): 'DR: intermediate step must be seen'; P1 June 2025 7(a): 'must see intermediate step e.g. ¾(a + ⅓c)' (trap 'dr-key-line').", "refs": rs("1/jun2026/1(b)", "1/jun2025/7(a)", "1/jun2018/1(i)")},
            {"n": 11, "rule": "Keep exact values throughout. A calculator decimal does not show that two exact quantities are equal.", "why": "P2 June 2023 6(a): 'Exact values needed' for AB = BC = √65; P2 June 2022 7(a): calculator angle methods scored zero.", "refs": rs("2/jun2023/6(a)", "2/jun2022/7(a)")},
            {"n": 12, "rule": "If you cannot complete a show-that, still USE the printed result in the later parts.", "why": "Later parts are marked on the given value; you lose only the show-that marks (instruction d: M marks independent; P2 Nov 2020 7(c) ER: attempt later parts).", "refs": rs("2/nov2020/7(c)", "1/jun2024/5(c)")},
        ],
        "worked_examples": show_examples(),
        "real_cases": cases,
        "related_traps": other,
        "reasoning_problem": {
            "question": "A student's show-that ends: '... 3(1 − cos²x) = 8 cos x, so 3cos²x + 8 cos x − 3 = 0.' Is the last step one obvious move? Rewrite the ending so it passes the cover test.",
            "answer": "No: expanding, moving every term to one side and multiplying by −1 are three moves, and a sign error could hide in them. Write: 3 − 3cos²x = 8 cos x, then 0 = 3cos²x + 8 cos x − 3, so 3cos²x + 8 cos x − 3 = 0 as required.",
        },
    }


def show_examples():
    E = []
    E.append({
        "kind": "algebraic (elimination)",
        "question": "Original. The line y = 3 − 2x meets the curve xy = −2. Show that the x-coordinates of the points of intersection satisfy 2x² − 3x − 2 = 0. [M1 A1]",
        "loses": {"lines": [L("x(3 − 2x) = −2", "M1", "Substitution correct."), L("2x² − 3x − 2 = 0", "A0", "Expansion and rearrangement (which reverse all signs) are both hidden; cover test fails.")], "score": "1/2"},
        "scores": {"lines": [L("Substitute y = 3 − 2x into xy = −2: x(3 − 2x) = −2", "M1", "The method on the page."), L("3x − 2x² = −2", "-", "Expansion visible."), L("0 = 2x² − 3x − 2, so 2x² − 3x − 2 = 0 as required", "A1 (AG)", "One move from the previous line: add 2x² − 3x to both sides.")], "score": "2/2"},
        "check": "Roots x = 2 and x = −1/2: x = 2 gives y = −1, xy = −2 ✓; x = −1/2 gives y = 4, xy = −2 ✓.",
    })
    E.append({
        "kind": "trig identity",
        "question": "Original. Prove that (sin θ + cos θ)² + (sin θ − cos θ)² ≡ 2. [M1 A1]",
        "loses": {"lines": [L("(sin θ + cos θ)² + (sin θ − cos θ)² = 2(sin²θ + cos²θ) = 2", "M1 A0", "The expansions, where the 2 sin θ cos θ terms cancel, are not shown; the reader must trust you."), ], "score": "1/2"},
        "scores": {"lines": [
            L("LHS = (sin²θ + 2 sin θ cos θ + cos²θ) + (sin²θ − 2 sin θ cos θ + cos²θ)", "M1", "Both brackets expanded."),
            L("= 2sin²θ + 2cos²θ = 2(sin²θ + cos²θ)", "-", "The cross terms cancel visibly; line before the result."),
            L("= 2 × 1 = 2 = RHS, since sin²θ + cos²θ ≡ 1", "A1", "Identity named; ends at the printed RHS."),
        ], "score": "2/2"},
        "check": "θ = 0.7 rad: (sin + cos)² + (sin − cos)² = 2.0000 (computed).",
    })
    E.append({
        "kind": "trig equation to a quadratic (the most common show-that: 6 real cases)",
        "question": "Original. Show that the equation 2 sin x tan x = 3 can be written as 2cos²x + 3 cos x − 2 = 0. [M1 M1 A1]",
        "loses": {"lines": [L("2 sin²x / cos x = 3", "M1", "tan x replaced."), L("2cos²x + 3 cos x − 2 = 0", "M0 A0", "The Pythagorean step and the rearrangement are both missing (cf. P2 June 2018 7(i): M1 tan, M1 sin², A1 AG with correct working throughout).")], "score": "1/3"},
        "scores": {"lines": [
            L("2 sin x × (sin x / cos x) = 3, so 2 sin²x = 3 cos x", "M1", "tan x = sin x/cos x, then multiply by cos x."),
            L("2(1 − cos²x) = 3 cos x", "M1", "sin²x = 1 − cos²x."),
            L("2 − 2cos²x = 3 cos x", "-", "Expanded: the line before the result."),
            L("2cos²x + 3 cos x − 2 = 0 as required", "A1 (AG)", "One move: add 2cos²x − 2 to both sides."),
        ], "score": "3/3"},
        "check": "Solutions: cos x = 1/2 (x = 60°, 300°); cos x = −2 impossible. At x = 60°: 2 sin 60° tan 60° = 2(√3/2)(√3) = 3 ✓.",
    })
    E.append({
        "kind": "numerical (cosine rule)",
        "question": "Original. A triangle has sides 5 cm, 7 cm and 8 cm. Show that the angle opposite the 7 cm side is 60°. [M1 A1]",
        "loses": {"lines": [L("7² = 5² + 8² − 2(5)(8) cos 60°", "M1 at best", "Substitutes the answer instead of finding it."), L("49 = 49, so true", "A0", "P2 June 2025 3(a): '49 = 49 without intermediate step is A0'. And verification must show the arithmetic: 25 + 64 − 80 × ½ = 89 − 40 = 49.")], "score": "0 or 1/2"},
        "scores": {"lines": [
            L("cos θ = (5² + 8² − 7²)/(2 × 5 × 8)", "M1", "Cosine rule rearranged for the angle opposite 7."),
            L("= (25 + 64 − 49)/80 = 40/80", "-", "Arithmetic visible: the line before the result."),
            L("= 1/2, so θ = 60° as required", "A1 (AG)", "cos⁻¹(1/2) = 60° (exact value)."),
        ], "score": "2/2"},
        "check": "25 + 64 − 49 = 40; 40/80 = 0.5; arccos 0.5 = 60°.",
    })
    E.append({
        "kind": "DR show-that (surds)",
        "question": "Original. In this question you must show detailed reasoning. Show that (√12 + 2)/(√3 − 1) = 4 + 2√3. [B1 M1 A1]",
        "loses": {"lines": [L("(√12 + 2)/(√3 − 1) = 4 + 2√3 (checked: both are 7.464)", "0/3", "Under DR a decimal check is not a method; the rationalising step is the mark (P1 June 2018 1(ii): 'if the rationalising step is not seen, M0 A0'; P1 June 2026 1(b)).")], "score": "0/3"},
        "scores": {"lines": [
            L("= (2√3 + 2)/(√3 − 1) × (√3 + 1)/(√3 + 1)", "B1", "√12 = √4 × √3 = 2√3; multiply by the conjugate."),
            L("= (2√3·√3 + 2√3 + 2√3 + 2)/(3 − 1) = (6 + 4√3 + 2)/2", "M1", "Numerator and denominator multiplied out with the intermediate step shown."),
            L("= (8 + 4√3)/2 = 4 + 2√3 as required", "A1 (AG)", "Each term divided by 2."),
        ], "score": "3/3"},
        "check": "(√12 + 2)/(√3 − 1) = 7.4641..., 4 + 2√3 = 7.4641... (computed).",
    })
    E.append({
        "kind": "logarithms with a root to reject",
        "question": "Original. Show that the only solution of log₃x + log₃(x + 6) = 3 is x = 3. [B1 M1 M1 A1]",
        "loses": {"lines": [L("log₃(x(x + 6)) = 3", "M1", "Product law."), L("x² + 6x − 27 = 0 so x = 3", "M1 A0", "The other root is not shown or rejected; the printed answer looks copied (P2 June 2022 6(c): 'must see both roots and x = 2 chosen').")], "score": "2/4"},
        "scores": {"lines": [
            L("log₃x + log₃(x + 6) = log₃[x(x + 6)]", "B1", "Product law stated."),
            L("log₃[x(x + 6)] = 3, so x(x + 6) = 3³ = 27", "M1", "Logs removed using the definition: log₃A = 3 means A = 3³."),
            L("x² + 6x − 27 = 0, (x + 9)(x − 3) = 0, so x = 3 or x = −9", "M1", "Both roots shown."),
            L("x = −9 is rejected because log₃(−9) is undefined (log needs a positive argument); so x = 3 is the only solution, as required", "A1 (AG)", "Reason for rejection in words, then the result."),
        ], "score": "4/4"},
        "check": "x = 3: log₃3 + log₃9 = 1 + 2 = 3 ✓.",
    })
    E.append({
        "kind": "factor theorem",
        "question": "Original. f(x) = 2x³ − 5x² − 4x + 3. Use the factor theorem to show that (2x − 1) is a factor of f(x). [M1 A1]",
        "loses": {"lines": [L("f(½) = 0, so (2x − 1) is a factor", "M0 A0", "The evaluation is asserted, not shown (P2 Nov 2020 4(a) ER: 'merely stating f(½) = 0 ... was insufficient')."), L("(or) long division with remainder 0", "0", "The factor theorem was specified (P2 Nov 2020 4(a): long division gained no credit).")], "score": "0/2"},
        "scores": {"lines": [
            L("f(½) = 2(½)³ − 5(½)² − 4(½) + 3 = 2/8 − 5/4 − 2 + 3", "M1", "Substitution with each term evaluated (an intermediate line)."),
            L("= 1/4 − 5/4 + 1 = 0", "-", "Arithmetic visible."),
            L("f(½) = 0, so by the factor theorem (2x − 1) is a factor of f(x)", "A1", "Conclusion stated (P2 June 2025 4(b): 'conclusion must be stated')."),
        ], "score": "2/2"},
        "check": "f(x) = (2x − 1)(x² − 2x − 3) = (2x − 1)(x − 3)(x + 1); f(0.5) = 0 (computed).",
    })
    E.append({
        "kind": "inequality from a discriminant (sign reversal)",
        "question": "Original. The equation kx² + 4x + k = 0 has two distinct real roots. Show that k² < 4. [M1 M1 A1]",
        "loses": {"lines": [L("16 − 4k² > 0", "M1 M1", "Discriminant > 0 correctly used."), L("k² < 4", "A0", "The step from −4k² > −16 to k² < 4 divides by −4: the reversal must be shown (P2 June 2024 3(a): 'all inequality work must be correct').")], "score": "2/3"},
        "scores": {"lines": [
            L("Two distinct real roots: b² − 4ac > 0", "M1", "Condition stated."),
            L("4² − 4(k)(k) > 0, so 16 − 4k² > 0", "M1", "Substituted a = k, b = 4, c = k."),
            L("−4k² > −16", "-", "Line before the result."),
            L("Divide by −4 and reverse the inequality: k² < 4 as required", "A1 (AG)", "Reversal stated."),
        ], "score": "3/3"},
        "check": "k = 1: x² + 4x + 1 has discriminant 12 > 0 ✓; k = 3: 3x² + 4x + 3 has discriminant 16 − 36 < 0 ✓ (k² = 9 > 4).",
    })
    E.append({
        "kind": "mechanics (connected particles)",
        "question": "Original. Particle P (5 kg) is on a rough horizontal table; the friction on P is 13.4 N. A light inextensible string over a smooth pulley at the edge joins P to Q (3 kg), which hangs freely. Show that the acceleration is 2 m s⁻². (g = 9.8) [M1* A1 A1 M1dep* A1]",
        "loses": {"lines": [L("(3g − 13.4) = 8a so a = 2", "M1 at most, A0", "Whole-system equation with no N2L for each particle and no arithmetic line: P2 June 2019 11(a) ER says treating the system as a whole was risky; the scheme's A1s are for each particle's equation.")], "score": "1/5 or 2/5"},
        "scores": {"lines": [
            L("Q: 3g − T = 3a", "M1* A1", "N2L for Q: weight down, tension up, mass 3."),
            L("P: T − 13.4 = 5a", "A1", "N2L for P: tension forward, friction back, mass 5."),
            L("Add: 3g − 13.4 = 8a, so 29.4 − 13.4 = 8a, 16 = 8a", "M1dep*", "Tension eliminated; the arithmetic line before the answer."),
            L("a = 2 m s⁻² as required", "A1 (AG)", "16/8 = 2."),
        ], "score": "5/5"},
        "check": "3 × 9.8 = 29.4; 29.4 − 13.4 = 16; T = 13.4 + 10 = 23.4 N, and 29.4 − 23.4 = 6 = 3 × 2 ✓.",
    })
    E.append({
        "kind": "probability",
        "question": "Original. A spinner gives 1 with probability 1/2, 2 with probability 1/3 and 3 with probability 1/6. It is spun twice. Show that P(total = 4) = 5/18. [M1 A1]",
        "loses": {"lines": [L("P(total 4) = 5/18", "0/2", "The printed answer with no expression (P1 June 2026 9(b): 'cao, must follow correct expression').")], "score": "0/2"},
        "scores": {"lines": [
            L("Total 4 from (1, 3), (3, 1), (2, 2)", "-", "All outcomes listed."),
            L("P = ½ × ⅙ + ⅙ × ½ + ⅓ × ⅓ = 1/12 + 1/12 + 1/9", "M1", "Sum of products, every case."),
            L("= 3/36 + 3/36 + 4/36 = 10/36 = 5/18 as required", "A1 (AG)", "Common denominator: the line before the result."),
        ], "score": "2/2"},
        "check": "Exact fraction arithmetic gives 5/18 (computed).",
    })
    E.append({
        "kind": "calculus: show a constant",
        "question": "Original. f(x) = x³ − kx² + 5x and f′(1) = 0. Show that k = 4. [M1* A1 M1dep* A1]",
        "loses": {"lines": [L("f′(x) = 3x² − 2kx + 5, so k = 4", "M1 A1 M0 A0", "No equation in k formed: 'at least one step from substitution to result' (P2 June 2025 4(a))."), ], "score": "2/4"},
        "scores": {"lines": [
            L("f′(x) = 3x² − 2kx + 5", "M1* A1", "Differentiated term by term."),
            L("f′(1) = 3 − 2k + 5 = 0", "M1dep*", "The condition used at x = 1 (not f(1) = 0)."),
            L("8 − 2k = 0, so 2k = 8 and k = 4 as required", "A1 (AG)", "Line before the result."),
        ], "score": "4/4"},
        "check": "With k = 4: f′(x) = 3x² − 8x + 5 = (3x − 5)(x − 1), f′(1) = 0 ✓.",
    })
    E.append({
        "kind": "verify",
        "question": "Original. Verify that x = 2 is a root of x³ − x² − x − 2 = 0. [B1]",
        "loses": {"lines": [L("x = 2 works", "B0", "No substitution shown (spec 2d 'Verify': a clear substitution of the given value is required).")], "score": "0/1"},
        "scores": {"lines": [L("2³ − 2² − 2 − 2 = 8 − 4 − 2 − 2 = 0, so x = 2 is a root", "B1", "Substitution, evaluation, '= 0', conclusion (P2 Nov 2021 8(b): 'must show working and = 0').")], "score": "1/1"},
        "check": "8 − 4 − 2 − 2 = 0.",
    })
    return E
