from common import *
from s2 import L

STRUCT_ASSIGN = {
    "deduction": ["1/nov2021/8(b)", "2/specimen/6(b)"],
    "exhaustion": ["1/jun2018/5", "1/jun2019/5(b)"],
    "counter-example": ["1/jun2019/5(a)", "1/nov2021/8(a)", "2/jun2022/3", "2/specimen/6(a)"],
    "identity": ["1/jun2023/1(a)", "1/jun2025/4(a)", "1/nov2020/3(b)", "1/jun2024/7(a)"],
    "inequality": ["1/jun2023/7(a)(ii)", "2/jun2024/3(a)"],
    "algebraic-show-that": ["1/jun2019/6(a)", "1/jun2022/6(b)(i)", "1/jun2026/6(a)", "2/jun2018/7(i)", "2/jun2019/6(a)", "2/jun2019/8(a)", "2/nov2021/5(a)", "2/jun2024/11(a)", "2/jun2025/7(a)", "2/jun2025/8(a)", "2/specimen/5(a)", "2/nov2020/7(a)", "1/jun2026/1(b)"],
    "factor-or-root": ["1/jun2019/3(a)(i)", "1/specimen/6(a)", "2/jun2025/4(b)", "2/nov2020/4(a)", "2/nov2021/8(b)", "2/jun2025/4(c)", "2/jun2022/6(c)"],
    "numerical-show-that": ["1/jun2026/9(b)", "1/jun2026/10(a)", "1/specimen/10(c)", "2/jun2025/3(a)", "2/jun2022/7(a)", "2/jun2023/6(a)", "2/jun2025/4(a)", "2/jun2025/9(b)", "2/jun2018/11(a)(i)", "2/jun2019/11(a)", "2/specimen/8", "1/jun2019/7(b)", "1/jun2026/6(b)(ii)"],
    "comparison-conclusion": ["2/jun2018/11(ii)", "2/jun2023/11(c)", "2/specimen/9(b)", "2/jun2023/6(b)"],
    "vector-geometric": ["1/jun2018/7(b)", "1/jun2023/2(a)(i)", "1/jun2025/7(a)", "1/jun2025/7(b)"],
}

STRUCTS = {
    "deduction": {
        "what": "Start from definitions (an integer n; odd = 2n + 1; consecutive = n, n + 1) and use algebra to reach a form that makes the claim obvious, then say why.",
        "premises": ["Definition: an even number is 2k and an odd number is 2k + 1 for some integer k.", "Fact: sums and products of integers are integers (closure), so a bracket built from integers is an integer.", "Hence a number of the form 8 × (integer) is a multiple of 8, and 3 × (integer) + 2 leaves remainder 2 on division by 3."],
        "layout": {"question": "Original. Prove that the difference between the squares of two consecutive odd numbers is always a multiple of 8.",
                   "lines": [L("Let the consecutive odd numbers be 2n + 1 and 2n + 3, where n is an integer.", "M1", "General form, variable defined (spec 2d: 'clearly defining variables')."),
                             L("(2n + 3)² − (2n + 1)² = (4n² + 12n + 9) − (4n² + 4n + 1)", "M1", "Both squares expanded."),
                             L("= 8n + 8 = 8(n + 1)", "A1", "Simplified into the form that shows the claim."),
                             L("n + 1 is an integer, so the difference is 8 × an integer, which is a multiple of 8.", "E1", "Reason for the form, then the conclusion.")]},
    },
    "exhaustion": {
        "what": "Split every possibility into a finite list of cases that together cover all integers (even/odd; 3k, 3k + 1, 3k + 2), prove the claim in each, then conclude for all.",
        "premises": ["Every integer is exactly one of 2k, 2k + 1 (division by 2 leaves remainder 0 or 1).", "Every integer is exactly one of 3k, 3k + 1, 3k + 2.", "If the claim holds in every case of a complete list, it holds for every integer."],
        "layout": {"question": "Original. Prove that n² + 3n + 1 is odd for every integer n.",
                   "lines": [L("Every integer is even or odd. Case 1: n = 2k (k an integer).", "M1", "Cases named and covering all integers."),
                             L("n² + 3n + 1 = 4k² + 6k + 1 = 2(2k² + 3k) + 1, which is odd since 2k² + 3k is an integer.", "A1", "Case 1 complete with its reason."),
                             L("Case 2: n = 2k + 1. n² + 3n + 1 = (4k² + 4k + 1) + (6k + 3) + 1 = 4k² + 10k + 5", "M1", "Second case expanded."),
                             L("= 2(2k² + 5k + 2) + 1, odd since 2k² + 5k + 2 is an integer.", "A1", "Case 2 complete."),
                             L("In both cases n² + 3n + 1 is odd, so it is odd for every integer n.", "E1", "Conclusion covering all cases.")]},
    },
    "counter-example": {
        "what": "To disprove 'for all', give ONE case, show by calculation that it fails, and state that the statement is therefore false.",
        "premises": ["A statement 'for all n, P(n)' is false exactly when there exists one n for which P(n) is false (logic: negation of 'for all' is 'there exists ... not').", "So one checked case is a complete disproof; but no number of true cases is a proof."],
        "layout": {"question": "Original. Show that the statement 'n² − n + 11 is prime for every positive integer n' is false.",
                   "lines": [L("Take n = 11: 11² − 11 + 11 = 121", "M1 (or B1)", "A specific case, calculated."),
                             L("121 = 11 × 11, so 121 is not prime", "A1", "The failure demonstrated (the factorisation shown, cf. P1 June 2019 5(a): 'counter-example with factor shown')."),
                             L("So the statement is false.", "E1", "Conclusion (P2 specimen 6(a), June 2022 3: 'must comment').")]},
    },
    "identity": {
        "what": "Start from ONE side (usually the more complicated) and transform it step by step into the other side, quoting each identity used. Never treat the identity as an equation to be solved, and do not work on both sides at once.",
        "premises": ["≡ means equal for every value of the variable where both sides are defined.", "Each step must itself be an identity (tan x = sin x/cos x, sin²x + cos²x = 1, algebra), so the chain of equalities holds for all x.", "Working on both sides at once, or 'cross-multiplying', assumes the result (P1 June 2023 1(a) ER: manipulating both sides unclearly lacked rigour)."],
        "layout": {"question": "Original. Prove that tan x + 1/tan x ≡ 1/(sin x cos x).",
                   "lines": [L("LHS = sin x/cos x + cos x/sin x", "M1", "tan x = sin x/cos x used."),
                             L("= (sin²x + cos²x)/(sin x cos x)", "M1", "Single fraction over a common denominator."),
                             L("= 1/(sin x cos x), since sin²x + cos²x ≡ 1, = RHS", "A1", "The line before was shown; identity named; ends at the RHS.")]},
    },
    "inequality": {
        "what": "Start from a statement known to be true (a square is never negative; a discriminant condition) and move forward by valid steps to the result, stating the reason for each sign and every reversal.",
        "premises": ["For every real t, t² ≥ 0.", "Adding the same quantity to both sides keeps an inequality; multiplying or dividing by a negative number reverses it."],
        "layout": {"question": "Original. Prove that a² + b² ≥ 2ab for all real numbers a and b.",
                   "lines": [L("(a − b)² ≥ 0 for all real a, b, because the square of a real number is never negative.", "M1", "True starting statement with its reason (P1 June 2023 7(a)(ii): '≥ 0 with reason' needed)."),
                             L("a² − 2ab + b² ≥ 0", "A1", "Expanded."),
                             L("a² + b² ≥ 2ab (adding 2ab to both sides), as required.", "A1", "Forward step to the result.")]},
    },
    "algebraic-show-that": {
        "what": "Transform the given equation or expression into the printed form by visible steps: each identity or law on its own line, the line before the result, the result exactly.",
        "premises": ["See show_that.premises: the printed result earns nothing; the route does."],
        "layout": {"question": "Original. An open box (no lid) has a square base of side x cm and height h cm. Its volume is 500 cm³. Show that its external surface area is A = x² + 2000/x. (More layouts: show_that.worked_examples.)",
                   "lines": [L("Volume: x²h = 500, so h = 500/x²", "M1", "Uses the given volume to express h in x."),
                             L("A = x² + 4xh (base plus four sides, no lid)", "M1", "Surface area set up from the shape."),
                             L("A = x² + 4x(500/x²) = x² + 2000x/x²", "-", "Substitution shown: the line before the result."),
                             L("A = x² + 2000/x as required", "A1 (AG)", "One move: cancel x.")]},
    },
    "factor-or-root": {
        "what": "Substitute the root into f with every term visible, evaluate to 0, and conclude with the factor theorem. For 'only one real root', factorise and show the quadratic factor has negative discriminant.",
        "premises": ["Factor theorem (established result): (x − a) is a factor of f(x) if and only if f(a) = 0; (ax − b) is a factor if and only if f(b/a) = 0.", "A quadratic factor with b² − 4ac < 0 has no real roots, so it contributes no real roots to f(x) = 0."],
        "layout": {"question": "Original. f(x) = x³ − x² + x − 6. Show that (x − 2) is a factor and that f(x) = 0 has only one real root.",
                   "lines": [L("f(2) = 8 − 4 + 2 − 6 = 0, so by the factor theorem (x − 2) is a factor.", "M1 A1", "Substitution, evaluation, conclusion."),
                             L("f(x) = (x − 2)(x² + x + 3)", "M1* A1", "Quadratic factor by comparing coefficients (check: x³ + x² + 3x − 2x² − 2x − 6)."),
                             L("For x² + x + 3: b² − 4ac = 1 − 12 = −11", "M1dep*", "Discriminant of the quadratic factor computed."),
                             L("−11 < 0, so x² + x + 3 = 0 has no real roots; the only real root of f(x) = 0 is x = 2.", "A1", "Comparison written and the conclusion stated (P2 June 2025 4(c): 'needs negative discriminant and indication of only one real root').")]},
    },
    "numerical-show-that": {
        "what": "Compute the printed value from the given information with the method visible and an arithmetic line before the printed value; write the value exactly as printed.",
        "premises": ["The value is known, so only the computation shows understanding; a verification must show its arithmetic (P2 June 2025 3(a): '49 = 49 without intermediate step is A0')."],
        "layout": {"question": "Original. X ~ B(9, 0.4). Show that P(X = 3) = P(X = 4).",
                   "lines": [L("P(X = 3) = ⁹C₃(0.4)³(0.6)⁶ = 84 × 0.064 × 0.046656 = 0.2508 (4 d.p.)", "M1", "Binomial formula with the numbers in."),
                             L("P(X = 4) = ⁹C₄(0.4)⁴(0.6)⁵ = 126 × 0.0256 × 0.07776 = 0.2508 (4 d.p.)", "M1", "Second probability attempted the same way."),
                             L("Exactly: P(X = 4)/P(X = 3) = (126/84) × (0.4/0.6) = (3/2)(2/3) = 1, so P(X = 3) = P(X = 4).", "E1", "Both values shown AND an explicit conclusion (P1 specimen 10(c): 'E1 needs both values shown and an explicit conclusion'). The ratio line proves exact equality, which rounded decimals alone cannot.")]},
    },
    "comparison-conclusion": {
        "what": "Find the deciding value, write the comparison with an inequality sign, then state the conclusion in words in context.",
        "premises": ["A conclusion such as 'does not reach' is the comparison of two numbers; the mark is for writing that comparison (trap 'explicit-comparison')."],
        "layout": {"question": "Original. A car travelling at 20 m s⁻¹ brakes with constant deceleration 4.5 m s⁻². Show that it stops before reaching an obstacle 45 m ahead.",
                   "lines": [L("v² = u² + 2as with v = 0, u = 20, a = −4.5", "M1", "suvat equation chosen and values assigned with signs (constant acceleration)."),
                             L("0 = 400 − 9s, so s = 400/9 = 44.4 m (3 s.f.)", "A1", "Stopping distance."),
                             L("44.4 < 45, so the car stops before reaching the obstacle.", "A1 (AG)", "Comparison with the inequality sign, then the conclusion in context.")]},
    },
    "vector-geometric": {
        "what": "Express every needed vector in terms of the given ones by a route of known vectors, simplify, show a scalar multiple (parallel) and a shared point, and conclude.",
        "premises": ["Vectors u and v are parallel iff u = kv for a scalar k.", "Two parallel vectors through a common point lie on one line (collinear); parallel alone allows two separate lines (P1 June 2023 2(a)(i), June 2025 7(b))."],
        "layout": {"question": "Original. A(1, 2), B(4, 8) and C(6, 12). Show that A, B and C are collinear.",
                   "lines": [L("AB = OB − OA = 3i + 6j;  AC = OC − OA = 5i + 10j", "M1", "Displacement vectors by subtracting position vectors."),
                             L("AC = (5/3)(3i + 6j) = (5/3)AB", "A1", "Scalar multiple shown, so AB ∥ AC."),
                             L("AB and AC are parallel and both pass through A, so A, B and C are collinear.", "E1/A1", "Common point stated, then conclusion.")]},
    },
}


def proof():
    target = [p for p in PARTS if p["type"] in ("show-that", "prove") or "show-that" in p["type2"] or "prove" in p["type2"]]
    tkeys = {(p["_paper"], p["_slug"], p["q"]) for p in target}
    assigned = {}
    for st, lst in STRUCT_ASSIGN.items():
        for s in lst:
            assigned[key_of(r(s))] = st
    assert set(assigned) == tkeys, (tkeys - set(assigned), set(assigned) - tkeys)
    structures = []
    for st, lst in STRUCT_ASSIGN.items():
        info = {"id": st}
        info.update(STRUCTS[st])
        dissected = []
        for s in lst:
            ref = r(s)
            p = PART[key_of(ref)]
            dissected.append({
                "ref": ref, "marks": p["marks"], "command_word": p["command_word"], "dr": p["dr"],
                "task": p["context"], "result": p["answer"],
                "mark_by_mark": [{"n": i + 1, "code": m["code"], "awarded_for": m["point"], "ao": m.get("ao")} for i, m in enumerate(p["marking_points"])],
                "scheme_notes": p["guidance"].get("notes", []), "scheme_allows": p["guidance"].get("allow", []), "scheme_refuses": p["guidance"].get("reject", []),
                "pitfalls": p["pitfalls"], "examiners_report": exam_note(key_of(ref)),
            })
        info["n_parts"] = len(lst)
        info["marks"] = sum(d["marks"] for d in dissected)
        info["parts"] = dissected
        structures.append(info)
    dr_parts = [r(f"{p['_paper']}/{p['_slug']}/{p['q']}") for p in target if p["dr"]]
    return {
        "scope": f"Every part typed prove or show-that (including type2): {len(target)} parts, {sum(p['marks'] for p in target)} marks, dissected mark by mark from the schemes and grouped into {len(STRUCT_ASSIGN)} structures. {len(dr_parts)} of them also carry DR.",
        "what_proof_is": [
            "Premise (definition): a proof is a chain of statements, each following from definitions, established results or earlier statements by valid logic, ending in the claim.",
            "Premise (logic): a claim about ALL integers (or all x) cannot be established by checking some of them; it can be refuted by one case.",
            "Premise (OCR, spec 2d 'Prove'): a formal proof needs variables clearly defined, correct algebraic manipulation and a concise conclusion.",
            "Deduction: the marks in a proof are placed on (1) the general setup, (2) the manipulation, (3) the form that shows the claim, (4) the reason that form proves it, (5) the conclusion. A missing link is a missing mark, and E marks are usually dependent on all earlier marks (P1 June 2018 5: 'E1 dependent on M1 M1 A1 A1').",
            "⚠ Beyond AS: proof by induction and proof by contradiction (e.g. √2 is irrational) are A-level (Year 2) methods; AS uses deduction, exhaustion and counter-example only. The logical standard is the same.",
        ],
        "non_negotiables": [
            {"rule": "Define every variable and say it is an integer (or real).", "refs": rs("1/jun2018/5", "1/nov2021/8(b)"), "why": "Spec 2d; P1 Nov 2021 8(b) scheme: consecutive odd numbers expressed algebraically for M1."},
            {"rule": "Use general forms, never examples, for 'for all' claims.", "refs": trap_refs("examples-not-proof"), "why": "Examples score 0 (P1 June 2018 5, June 2019 5(b), Nov 2021 8(b) ER)."},
            {"rule": "Cover every case in exhaustion (3k + 1 AND 3k + 2; even AND odd).", "refs": rs("1/jun2018/5", "1/jun2019/5(b)"), "why": "P1 June 2018 5 ER: arguments covered only one case."},
            {"rule": "Say why the final form proves the claim: 'k² + k is an integer, so this is 2 more than a multiple of 4'.", "refs": trap_refs("integer-justified"), "why": "Trap 'integer-justified' (3 parts)."},
            {"rule": "Finish with a conclusion sentence that restates the claim.", "refs": trap_refs("proof-conclusion"), "why": "Trap 'proof-conclusion' (6 parts)."},
            {"rule": "Work forward from known truths; never start from what is to be proved unless every step is reversible and you say so.", "refs": rs("1/jun2023/7(a)(ii)", "1/jun2025/4(a)", "1/jun2018/7(b)"), "why": "P1 June 2018 7(b) ER: candidates assumed what was to be proved."},
            {"rule": "For a counter-example: the case, the calculation showing failure (factor shown), 'so the statement is false'.", "refs": trap_refs("counter-example"), "why": "Trap 'counter-example'."},
            {"rule": "For identities: one side to the other, each identity named, the line before the result shown.", "refs": rs("1/jun2023/1(a)", "1/nov2020/3(b)", "1/jun2025/4(a)"), "why": "Schemes: 'must see line before answer', 'must see factorised line and result'."},
            {"rule": "For collinearity: scalar multiple AND common point.", "refs": trap_refs("collinear"), "why": "Trap 'collinear'."},
            {"rule": "Never cancel terms across a fraction; cancel only common FACTORS of the whole numerator and denominator.", "refs": rs("1/nov2020/3(b)", "1/jun2024/9"), "why": "P1 Nov 2020 overview and 3(b) ER: 'a great deal of invalid cancelling'."},
        ],
        "structures": structures,
        "dr_parts": dr_parts,
        "pre_submit_checklist": [
            "Is every letter defined (integer? real?) on the first line?",
            "Did I use general forms, not examples (unless disproving)?",
            "If cases: do my cases cover every integer, and did I finish every case?",
            "Is each step a single visible operation, with each identity or law named?",
            "Did I go forward from the given/known side, not from the result?",
            "Did I write the line before the result and the result exactly as printed?",
            "Did I say WHY the final form proves the claim (bracket is an integer; square ≥ 0; discriminant < 0)?",
            "Did I write the comparison with its sign (<, >, = 0, ≠ −1)?",
            "Is there a final sentence starting 'so' that repeats the claim in the question's words?",
            "Under DR: is every intermediate evaluation (substitutions, rationalising) on the page?",
        ],
        "reasoning_problem": {
            "question": "A student 'proves' that the sum of two odd numbers is even by writing: 'Let the numbers be 2n + 1 and 2n + 1. Sum = 4n + 2 = 2(2n + 1), even.' Find the flaw and fix it.",
            "answer": "Using the same n makes the two odd numbers equal, so only sums of an odd number with itself are covered. Use different integers: 2m + 1 and 2n + 1. Sum = 2m + 2n + 2 = 2(m + n + 1); m + n + 1 is an integer, so the sum is even.",
        },
    }
