from common import *

GROUPS = [
    {
        "id": "all-solutions-in-interval",
        "title": "Not every solution in the interval",
        "parts": ["1/jun2018/3(i)", "1/jun2018/3(ii)", "1/jun2023/1(b)", "1/jun2025/4(b)", "2/jun2018/1(i)", "2/jun2018/7(ii)", "2/jun2023/3(c)"],
        "mechanism": "A calculator's inverse function returns ONE angle (the principal value). Every trig equation has infinitely many solutions spaced by the period; the interval picks out a finite set. For sin θ = k: θ and 180° − θ, plus multiples of 360°. For cos θ = k: θ and 360° − θ. For tan θ = k: θ + 180°n. For f(2x) or f(3x) the interval for 2x or 3x is 2 or 3 times as long, so it contains 2 or 3 times as many solutions. The sine rule gives sin C, and both C and 180° − C have that sine (ambiguous case).",
        "prevention": [
            "Before solving, rewrite the interval for the argument: 0° ≤ x < 360° becomes 0° ≤ 2x < 720°.",
            "List all values of the argument in that interval using the period/symmetry, THEN divide.",
            "After a ± square root, keep both signs (cos x = ±1/2).",
            "With the sine rule, test 180° − C: it is valid if it plus the known angle is less than 180°.",
            "Check the count: tan(kx) on an interval of length 360° has 2k solutions in general.",
        ],
        "related_traps": ["compound-angle-range", "second-value", "obtuse-case", "missing-solutions", "extra-solutions"],
        "drill": {"question": "Solve tan 2x = 1 for 0° ≤ x < 360°.", "answer": "0° ≤ 2x < 720°. tan 2x = 1 gives 2x = 45°, 225°, 405°, 585°, so x = 22.5°, 112.5°, 202.5°, 292.5° (four solutions)."},
        "drill2": {"question": "In triangle ABC, a = 7 cm (opposite A), b = 9 cm and angle A = 40°. Find the possible values of angle B to 1 d.p.", "answer": "sin B = 9 sin 40°/7 = 0.8264..., so B = 55.7° or B = 180° − 55.7° = 124.3°. Both are valid since 124.3° + 40° < 180°."},
    },
    {
        "id": "all-cases-probability",
        "title": "Not every case (or order) in a probability",
        "parts": ["1/jun2018/10(ii)", "1/jun2019/12", "1/jun2022/11(a)(i)", "1/jun2022/11(a)(ii)", "1/jun2024/10(c)", "1/jun2025/11", "1/nov2020/11(b)"],
        "mechanism": "An event like 'one of each colour' or 'total of 4' is a union of mutually exclusive outcomes. Its probability is the SUM over all those outcomes (addition rule), and each outcome's probability is a PRODUCT along its branch (multiplication rule for independent or conditional stages). Missing an outcome, or an order (RB and BR), drops a whole term.",
        "prevention": [
            "Draw a sample-space grid (two stages) or a tree (three stages) and list every outcome in the event before computing.",
            "Write the sum of products in full with every term visible (also protects M marks: trap 'prob-working').",
            "Without replacement: reduce numerator AND denominator at the second pick.",
            "Check: if the event and its complement are both computed, they should add to 1.",
        ],
        "related_traps": ["prob-working"],
        "drill": {"question": "A bag has 5 red and 3 blue counters. Two are taken without replacement. Find the probability they are different colours.", "answer": "P(RB) + P(BR) = (5/8)(3/7) + (3/8)(5/7) = 15/56 + 15/56 = 30/56 = 15/28."},
    },
    {
        "id": "stopped-before-final-answer",
        "title": "Stopped before the quantity the question asked for",
        "parts": ["1/jun2022/5(a)", "1/jun2023/6(b)", "2/jun2018/5", "2/jun2019/6(b)", "2/jun2019/8(b)", "2/jun2022/6(d)", "2/jun2022/7(c)", "2/jun2025/2", "2/nov2020/7(b)", "2/nov2020/4(c)(ii)", "2/jun2018/6(iv)", "2/jun2024/5(b)"],
        "mechanism": "Multi-step parts put the final A mark on the LAST quantity: y = f(x) (not dy/dx with + c), the coordinates (not just x), the perimeter (not just a side), x (not the substituted u), the exact form (not a decimal), the value with units. Candidates who find an intermediate result often feel finished.",
        "prevention": [
            "Before starting, write the target at the top of your working: 'Need: y in terms of x' / 'Need: perimeter' / 'Need: exact'.",
            "After the last line, re-read the question's final sentence and compare.",
            "Back-substitute after a substitution (u = 3^x → solve for x).",
            "Integration to find a curve: + c, substitute the point, find c, write y = ....",
        ],
        "related_traps": ["back-substitute", "plus-c", "y-equals", "coordinates-paired", "exact-when-asked", "units-when-asked"],
        "drill": {"question": "A curve has dy/dx = 6x² − 4 and passes through (1, 3). Find its equation.", "answer": "y = 2x³ − 4x + c; 3 = 2 − 4 + c so c = 5; y = 2x³ − 4x + 5."},
    },
    {
        "id": "conclusion-or-interpretation-missing",
        "title": "Result found but not interpreted or concluded",
        "parts": ["1/jun2022/7(b)", "1/jun2023/7(b)", "1/jun2024/13(c)", "2/jun2018/3(ii)"],
        "mechanism": "Some marks are for what the result MEANS: a repeated root means the line is a tangent; a non-negative expression is a variance, so variance ≥ 0; a judgement needs Yes/No; a logical relation needs both directions checked to decide ⇔ rather than ⇒.",
        "prevention": [
            "After computing, ask 'so what does this show?' and write that sentence.",
            "For connectives: test P ⇒ Q and Q ⇒ P separately; only if both hold write ⇔.",
            "For 'do you agree': start with Yes or No.",
        ],
        "related_traps": ["tangency-meaning", "commit-judgement", "explicit-comparison"],
        "drill": {"question": "Show that the line y = 2x + 5 meets the circle x² + y² = 5 at exactly one point and interpret this.", "answer": "x² + (2x + 5)² = 5 gives 5x² + 20x + 20 = 0, i.e. (x + 2)² = 0: a repeated root x = −2, so one point (−2, 1). The line is a tangent to the circle at (−2, 1)."},
    },
    {
        "id": "proof-cases-incomplete",
        "title": "Proof covering only some cases",
        "parts": ["1/jun2018/5"],
        "mechanism": "Exhaustion proves a statement for all integers only if the cases cover all integers. Proving 3k + 1 but not 3k + 2 proves the claim for one third of the integers.",
        "prevention": ["Write the full case list at the start ('N is not divisible by 3, so N = 3k + 1 or N = 3k + 2').", "Tick each case off as you finish it.", "Conclude with 'in every case'."],
        "related_traps": ["examples-not-proof", "integer-justified"],
        "drill": {"question": "Prove that every square number is either a multiple of 4 or one more than a multiple of 4.", "answer": "Every integer n is 2k or 2k + 1. (2k)² = 4k², a multiple of 4. (2k + 1)² = 4k² + 4k + 1 = 4(k² + k) + 1, one more than a multiple of 4 since k² + k is an integer. Both cases covered, so every square is of one of these forms."},
    },
    {
        "id": "not-all-information-used",
        "title": "A condition, product or boundary left out",
        "parts": ["1/jun2024/8", "2/jun2022/8(b)", "2/jun2019/4(b)", "2/jun2023/1", "2/jun2023/7(b)", "2/jun2022/6(c)"],
        "mechanism": "Each piece of information in a question is usually one equation or one boundary. Two unknowns need two equations; a region bounded by three curves needs three inequalities; k² > c and k² < c both have a negative critical value (k² > c gives the two-piece region k < −√c or k > √c); the x-term of a product of brackets comes from every pair of terms whose powers add to 1.",
        "prevention": [
            "List the givens and turn each into an equation or inequality before solving.",
            "Count unknowns and equations.",
            "Use both critical values: k² > c gives k < −√c or k > √c (join with 'or', never 'and'); k² < c gives −√c < k < √c.",
            "For a coefficient in a product, list every pair of terms whose powers add to the required power.",
        ],
        "related_traps": ["region-boundaries", "boundary-condition", "use-given-value"],
        "drill": {"question": "Find the set of values of k for which x² + kx + 9/4 = 0 has no real roots.", "answer": "k² − 4(1)(9/4) < 0, so k² < 9, so −3 < k < 3."},
    },
    {
        "id": "mechanics-phases",
        "title": "A phase of the motion, or a force, left out",
        "parts": ["2/jun2018/10(ii)", "2/jun2018/11(iii)", "2/jun2019/11(c)", "2/jun2022/10", "2/jun2022/12(b)", "2/jun2024/10(c)", "2/nov2020/10(c)", "2/nov2020/11(c)"],
        "mechanism": "When a string breaks or slackens, or a particle changes direction, the forces change, so the acceleration changes: a new phase with its own u, a and s. Distance travelled adds the sizes of displacements in each direction; integrating velocity across a change of direction gives net displacement only. A pulley carries both string tensions.",
        "prevention": [
            "Draw a timeline of phases; for each, list u, v, a, s, t with signs and the forces acting.",
            "End-of-phase velocity becomes next phase's u.",
            "For distance with variable velocity: solve v = 0 inside the interval, split the integral there, add absolute values.",
            "Force on a pulley: resultant of both tensions (2T when the strings are parallel).",
        ],
        "related_traps": ["multi-phase", "total-distance", "new-phase-acceleration", "pulley-tensions", "variable-acceleration"],
        "drill": {"question": "A particle moves with v = 6 − 2t m s⁻¹. Find the distance travelled and the displacement from t = 0 to t = 5.", "answer": "v = 0 at t = 3. s(t) = 6t − t². From 0 to 3: s = 9. From 3 to 5: s(5) − s(3) = 5 − 9 = −4. Distance = 9 + 4 = 13 m; displacement = 9 − 4 = 5 m."},
    },
    {
        "id": "data-comments-incomplete",
        "title": "Statistical comment or test only half done",
        "parts": ["1/jun2018/13(iv)", "1/jun2019/10(c)", "1/jun2022/8(a)", "1/jun2024/12(c)(i)", "1/jun2024/12(c)(ii)", "1/jun2025/10(c)", "1/jun2025/9(d)", "1/jun2023/10(c)"],
        "mechanism": "A 2-mark comment needs two distinct points; a comparison needs both groups; an outlier check needs both fences for every variable; an estimate asked for must be stated as a number.",
        "prevention": [
            "Match points to marks.",
            "Name both groups/columns/areas in a comparison.",
            "Outliers: compute Q1 − 1.5 × IQR and Q3 + 1.5 × IQR for each data set and compare both ends.",
            "Finish with the requested estimate or decision.",
        ],
        "related_traps": ["both-sides", "two-distinct-comments", "outlier-fences", "scatter-context"],
        "drill": {"question": "A data set has Q1 = 12, Q3 = 20, minimum 2 and maximum 35. Using the 1.5 × IQR rule, identify any outliers.", "answer": "IQR = 8; fences 12 − 12 = 0 and 20 + 12 = 32. Minimum 2 ≥ 0, so no low outlier; maximum 35 > 32, so 35 is an outlier."},
    },
    {
        "id": "earlier-parts-not-used",
        "title": "Later parts abandoned or earlier results not used",
        "parts": ["1/jun2024/5(c)", "2/nov2020/4(c)(i)", "2/nov2020/7(c)", "2/nov2020/7(d)", "1/jun2023/8"],
        "mechanism": "Questions are scaffolded: a later part usually uses the earlier result (or a printed one). Leaving it blank forfeits independent M marks and ft marks that do not need the earlier part to be right.",
        "prevention": [
            "Always attempt the later part with the printed result or your own earlier value.",
            "Look for the link: a substitution (y = 2^x, x = sin t) that turns the new equation into the old one.",
            "For physical constraints, ask what must be positive (lengths, times, masses).",
        ],
        "related_traps": ["hence-route", "dependent-marks"],
        "drill": {"question": "Given f(x) = (x − 1)(x − 2)(x + 3), solve f(e^t) = 0.", "answer": "e^t = 1, 2 or −3. e^t = 1 gives t = 0; e^t = 2 gives t = ln 2; e^t = −3 has no solution because e^t > 0 for all real t. So t = 0 or t = ln 2."},
    },
]

EXTRA_FROM_SCHEMES = [
    ("reject-invalid-root", "Every impossible root needs a reason in words; crossing it out is not enough (P1 June 2022 4(b) scheme refuses 'simply crossing out sin x = −3')."),
    ("no-further-roots", "After solving one factor, show the other factor gives no further solutions."),
    ("back-substitute", "After u = 3^x or y = x³, return to the original variable."),
    ("multi-phase", "Every phase of a journey included."),
    ("total-distance", "Distance, not displacement, when direction changes."),
    ("plus-c", "+ c on every indefinite integral, then find c if a point is given."),
    ("coordinates-paired", "Both coordinates of each point, paired."),
    ("area-below-axis", "Areas split at roots and added as magnitudes."),
]


def incomplete():
    want = {k for k, e in EXAM.items() if "incomplete-solution" in e.get("causes", [])}
    got = {}
    groups = []
    for g in GROUPS:
        failures = []
        for s in g["parts"]:
            ref = r(s)
            k = key_of(ref)
            got[k] = g["id"]
            e = EXAM[k]
            p = PART[k]
            failures.append({"ref": ref, "task": p["context"], "marks": p["marks"], "what_went_wrong": e.get("what_went_wrong"), "fix": e.get("fix"), "scheme_marks": mp_list(p)})
        out = {k2: v for k2, v in g.items() if k2 not in ("parts", "related_traps")}
        out["n_parts"] = len(failures)
        out["failures"] = failures
        out["related_traps"] = [{"trap": t, "title": TRAP[t]["title"], "parts": len(TRAP[t]["refs"]), "refs": trap_refs(t)} for t in g["related_traps"]]
        groups.append(out)
    assert set(got) == want, (want - set(got), set(got) - want)
    extra = [{"trap": t, "title": TRAP[t]["title"], "rule": note, "scheme_rule": TRAP[t]["rule"], "refs": trap_refs(t)} for t, note in EXTRA_FROM_SCHEMES]
    return {
        "scope": f"Every part the examiners' reports tag with the cause 'incomplete-solution' ({len(want)} parts, analysis/examiners/*.json), grouped by what was left out, plus the scheme-level incompleteness traps from data/nearmiss-guide.json.",
        "why_incomplete_costs_so_much": "Premise: the scheme's final A or E mark is usually on the last line (the requested quantity, the conclusion). Premise: dependent marks need their parent. Deduction: stopping one step early can cost the final mark of every multi-step part, and a missing setup line can cost the whole chain. An incomplete solution often scores less than half the marks of a complete one even when all the hard work is right.",
        "groups": groups,
        "scheme_level": extra,
        "universal_prevention": [
            "Write the target quantity at the top of the working.",
            "Before leaving a part: re-read the final sentence of the question and compare it with your final line.",
            "Count solutions, cases, phases and conditions against what the question implies.",
            "Write a conclusion sentence for every decision, proof, show-that and comparison.",
        ],
    }
