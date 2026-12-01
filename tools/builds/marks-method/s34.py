from common import *
from s2 import L


def mark_types():
    M = []
    M.append({
        "code": "M (M1, M2)",
        "rewards": "A suitable method, selected and applied to this problem in a way that shows it is essentially understood (instruction c). Not lost for numerical or algebra slips or unit errors.",
        "share": "503 of 1,425 marks (35.3%).",
        "what_to_write": ["The rule or formula as a line (y − y₁ = m(x − x₁); v² = u² + 2as; P(X ≥ 8) = 1 − P(X ≤ 7)).", "The same rule with the question's numbers substituted, BEFORE you evaluate.", "For 'attempt to solve' M marks, the named method visible (factorised brackets, formula with numbers in)."],
        "how_lost": ["Formula quoted but never applied (instruction c).", "Method not shown under DR/Determine/Show (instruction c, i).", "A different method from the one the question names (first principles, factor theorem, 'hence').", "The method is wrong in principle (e.g. integrating across a root for an area, using suvat for variable acceleration), not just slipped."],
        "evidence": rs("1/jun2022/4(b)", "2/jun2018/11(a)(i)", "2/specimen/7", "1/specimen/5(b)(ii)"),
        "illustration": {
            "question": "Original. Find the gradient of the line through A(2, 3) and B(5, 12). [M1 A1]",
            "lines": [L("m = (y₂ − y₁)/(x₂ − x₁) = (12 − 3)/(5 − 2)", "M1", "Gradient formula applied to these points."), L("= 9/3 = 3", "A1", "Correct value.")],
            "note": "If you wrote (12 − 3)/(5 − 2) = 9/2 by a slip, the M1 stays; only the A1 is lost.",
        },
    })
    M.append({
        "code": "A (A1, A1ft, A3f)",
        "rewards": "A correct answer or correct intermediate result, correctly obtained, after its M mark is earned or implied. 'M0 A1 cannot ever be awarded' (instruction c).",
        "share": "501 marks (35.2%).",
        "what_to_write": ["The value or expression exactly as the scheme states it, or an equivalent ('oe') form, to the required accuracy or exact form.", "Intermediate A marks sit on named results (e.g. A1 for 3x² − 12x + 9 = 0): write those lines in full."],
        "how_lost": ["Its M mark lost.", "Premature rounding, wrong accuracy, decimal for exact (cao).", "Correct value reached through wrong working ('www', 'A marks are not given for answers obtained from incorrect working', instruction e)."],
        "evidence": rs("1/jun2019/4(a)", "2/jun2024/5(b)", "2/jun2022/7(b)"),
        "illustration": {
            "question": "Original. Solve 3^x = 20, giving x exactly. [M1 A1]",
            "lines": [L("x ln 3 = ln 20 (taking ln of both sides)", "M1", "Logs used to bring down the power."), L("x = ln 20 / ln 3", "A1", "Exact. Writing x = 2.73 instead would lose this A1 where the question says 'exactly' (trap 'exact-when-asked').")],
            "note": "ln 20 / ln 3 = 2.7268..., which is 2.73 to 3 s.f.: right number, wrong form.",
        },
    })
    M.append({
        "code": "B (B1, B2)",
        "rewards": "A correct result or statement that does not depend on a method mark: a fact, a read value, a stated hypothesis, a feature on a sketch, an answer to 'State'.",
        "share": "393 marks (27.6%).",
        "what_to_write": ["Exactly the object asked for, completely (B(12, b) not 'binomial').", "For each B mark on a sketch, the feature and its value labelled."],
        "how_lost": ["Incomplete or vague statement.", "Extra wrong alternatives written alongside the right one.", "Wrong form (coordinates for a vector: P2 June 2019 9 'SC B1 for (−9, 1) written as coordinates')."],
        "evidence": rs("1/jun2024/4(b)(ii)", "2/jun2019/9", "1/jun2022/1"),
        "illustration": {
            "question": "Original. State the distribution of X, the number of sixes in 12 rolls of a fair dice. [B2]",
            "lines": [L("X ~ B(12, 1/6)", "B1 B1", "Binomial named with n = 12 and p = 1/6. 'Binomial' alone would score at most B1 (P1 June 2024 4(b)(ii)).")],
            "note": "B marks are the safest marks on the paper: no method needed, but no partial credit for a near miss either.",
        },
    })
    M.append({
        "code": "E (E1)",
        "rewards": "An explanation, conclusion or interpretation in words: why a proof works, what a result means, a comparison stated.",
        "share": "28 marks (2.0%), concentrated on the last line of proofs and show-thats.",
        "what_to_write": ["A full sentence that states the reason AND the conclusion: '... = 4(k² + k) + 2, which is 2 more than a multiple of 4, so it is not a multiple of 4.'"],
        "how_lost": ["No conclusion.", "A reason that is vague ('because of the derivative').", "Earlier marks it depends on are lost (E1 dependent on M1 M1 A1 A1 in P1 June 2018 5)."],
        "evidence": rs("1/jun2018/5", "1/specimen/6(a)", "2/specimen/6(a)", "1/specimen/10(c)"),
        "illustration": {
            "question": "Original. Given g(x) = 2x³ − 3x² − 3x + 2, show that (x + 1) is a factor. [M1 E1]",
            "lines": [L("g(−1) = 2(−1) − 3(1) − 3(−1) + 2 = −2 − 3 + 3 + 2 = 0", "M1", "Substitution with an intermediate line (specimen P1 6(a): 'intermediate line without brackets or indices')."), L("g(−1) = 0, so by the factor theorem (x + 1) is a factor of g(x)", "E1", "The conclusion is the mark.")],
            "note": "Stopping at '= 0' leaves E1 unearned.",
        },
    })
    M.append({
        "code": "Dependent marks (M1*, M1dep*, dM1, A1dep*, B1dep*, E1dep)",
        "rewards": "A later mark that can only be given if the starred mark it depends on was given. The * marks the parent.",
        "share": "80 dependent marks (5.6%); 83 starred parent marks; 64 'M1dep*' codes and 70 'M1*' codes.",
        "what_to_write": ["Make the starred line unmistakable (it is usually the setup: the N2L equation, the differentiation, the substitution).", "Then do every dependent step visibly."],
        "how_lost": ["The parent line is missing or wrong in principle, so every dependent mark goes too, even if the later work is right. Example: P2 June 2019 11(a): M1* N2L with the correct number of terms; M1dep* solve simultaneously. An N2L equation with a missing force loses both.", "P1 June 2023 1(a): M1* replace tan x; dM1 combine. Without the first, the second is not available."],
        "evidence": rs("2/jun2019/11(a)", "1/jun2023/1(a)", "1/specimen/6(a)", "1/jun2018/6(i)"),
        "illustration": {
            "question": "Original. Particles A (3 kg) and B (2 kg) are connected by a light inextensible string over a smooth pulley; B hangs, A is on a smooth horizontal table. Find the acceleration. [M1* A1 M1dep* A1]",
            "lines": [L("A: T = 3a;  B: 2g − T = 2a", "M1* A1", "N2L for each particle separately, with its own mass and the right number of forces."), L("Adding: 2g = 5a", "M1dep*", "Eliminating T: only available because the starred equations were set up."), L("a = 2g/5 = 3.92 m s⁻²", "A1", "2 × 9.8 / 5 = 3.92.")],
            "note": "If B's equation had been written as T = 2a (weight forgotten), the M1* is lost and the M1dep* with it: 0/4 though the solving is fine.",
        },
    })
    M.append({
        "code": "ft / FT / f (follow-through)",
        "rewards": "Correct work done with your own earlier wrong value, where the scheme writes ft. Only one mark is lost per distinct accuracy error (instruction f).",
        "share": "78 marks (5.5%) carry ft.",
        "what_to_write": ["Keep using your own earlier value; write it in the substitution so the examiner can follow it ('using my k = 4: ...')."],
        "how_lost": ["Abandoning a later part because an earlier answer looks wrong.", "ft not allowed on cao marks (trap 'cao-no-ft').", "Changing to the 'correct' value you guessed, which no longer follows your work."],
        "evidence": rs("2/jun2019/2(b)", "1/jun2022/4(b)", "2/jun2023/10(c)", "1/jun2019/1(b)"),
        "illustration": {
            "question": "Original. (a) y = x² − 6x + 10 = (x − 3)² + q. Find q. (b) Hence state the minimum point. [(b) B1ft B1ft]",
            "lines": [L("(a) q = 10 − 9 = 1 (suppose you wrote q = 19 by a slip)", "A0", "Lost in (a)."), L("(b) minimum point (3, 19)", "B1ft B1ft", "Both marks follow through from your q (like P2 June 2019 2(b), 'B1ft y = −17 (FT r)').")],
            "note": "The slip cost one mark, not three, because you kept going with your value.",
        },
    })
    M.append({
        "code": "AG (answer given)",
        "rewards": "Not the answer (you were given it) but a complete valid route to it, including the line before it and the answer written exactly.",
        "share": "49 AG annotations in 14 of the 19 schemes; 42 parts typed show-that; the line-before failure appears in 25 parts across 10 sessions.",
        "what_to_write": ["See show_that: every scheme step, the line before the printed result, the result exactly, 'as required'."],
        "how_lost": ["Jump to the result; '49 = 49' with no arithmetic (P2 June 2025 3(a) A0); working backwards; fudging a sign (P2 June 2024 3(a): 'all inequality work must be correct').", "A0 even when everything else is right: the AG mark is usually the only A mark."],
        "evidence": trap_refs("ag-line-before")[:8],
        "illustration": {
            "question": "Original. Show that the line y = 2x + 1 meets x² + y² = 10 where 5x² + 4x − 9 = 0. [M1 A1]",
            "lines": [L("x² + (2x + 1)² = 10", "M1", "Substitution of y."), L("x² + 4x² + 4x + 1 = 10", "-", "The line before the result: the expansion is visible."), L("5x² + 4x − 9 = 0 as required", "A1 (AG)", "Collected and written exactly as printed.")],
            "note": "Writing line 1 then line 3 would leave the A1 with no evidence.",
        },
    })
    M.append({
        "code": "cso (correct solution only) — not used by OCR H230",
        "rewards": "On other boards' schemes: the mark needs the complete solution to be correct. It appears 0 times in the 19 H230 schemes.",
        "share": "0 occurrences (counted in text/p*-ms.txt).",
        "what_to_write": ["Treat every AG, 'www' and 'cao' mark as if it were cso: the final mark needs a fully correct chain with no errors anywhere."],
        "how_lost": ["OCR's equivalents: 'A1 www' (P1 June 2023 1(a), June 2025 4(a), June 2026 1(b)), 'A1 with correct working throughout' (P2 June 2018 7(i)), 'Final A1 www dep all previous' (P1 June 2026 11(b)(i))."],
        "evidence": rs("1/jun2023/1(a)", "1/jun2025/4(a)", "2/jun2018/7(i)", "1/jun2026/11(b)(i)"),
        "illustration": {
            "question": "Original. Prove that (1 − cos²x)/(sin x cos x) ≡ tan x. [M1 A1 www]",
            "lines": [L("(1 − cos²x)/(sin x cos x) = sin²x/(sin x cos x)", "M1", "Identity sin²x + cos²x = 1 used."), L("= sin x / cos x = tan x", "A1 www", "Only if no step anywhere was wrong.")],
            "note": "If you had written 1 − cos²x = sin x (wrong) and then 'cancelled' to tan x, the final line matches but scores A0: the chain is not correct.",
        },
    })
    M.append({
        "code": "isw (ignore subsequent working)",
        "rewards": "Protects a correct answer from extra working after it: the later work is ignored. The general rule even when not written (instruction c).",
        "share": "44 isw annotations in 13 schemes.",
        "what_to_write": ["Write the requested answer clearly, then stop. If you add a decimal or a check, it will not cost the mark, unless the scheme says 'do not isw' (P1 June 2026 7(a))."],
        "how_lost": ["'Do not isw' parts: a correct value followed by a further step that changes the answer loses it (trap 'no-isw').", "Passing through the right value inside a wrong argument: isw does not rescue it (instruction c)."],
        "evidence": rs("1/jun2022/1", "1/jun2019/1(a)", "1/jun2018/4(b)", "1/jun2026/7(a)"),
        "illustration": {
            "question": "Original. Find the x³ term in the expansion of (2 − x)⁵. [B1 B1]",
            "lines": [L("⁵C₃ × 2² × (−x)³ = 10 × 4 × (−x³) = −40x³", "B1 B1", "Correct term."), L("so the coefficient is 40", "ignored (isw)", "A wrong extra statement after the correct answer is ignored where isw applies (P1 June 2022 1 allows isw).")],
            "note": "Safer habit: answer exactly what is asked (term or coefficient) and stop.",
        },
    })
    M.append({
        "code": "awrt (anything which rounds to)",
        "rewards": "Any answer that rounds to the stated value scores: the scheme fixes the accuracy window.",
        "share": "17 awrt annotations in 8 schemes; similar ranges written as 'allow 0.0845 to 0.0875' (P1 June 2018 11(iii)).",
        "what_to_write": ["The value to at least 3 s.f. from an unrounded calculation (store the full value)."],
        "how_lost": ["Truncating (0.08547 → 0.085: not 3 s.f.) or rounding an intermediate value so the final value drifts outside the window (traps 'truncation', 'premature-rounding')."],
        "evidence": rs("1/jun2018/11(iii)", "1/jun2023/11(b)"),
        "illustration": {
            "question": "Original. X ~ B(10, 0.4). Find P(X ≤ 2). [B1 awrt 0.167]",
            "lines": [L("P(X ≤ 2) = 0.6¹⁰ + 10(0.4)(0.6⁹) + 45(0.4²)(0.6⁸) = 0.16729...", "-", "Full value kept."), L("= 0.167 (3 s.f.)", "B1", "0.1673 or 0.16729 also round to 0.167; 0.17 would not show 3 s.f.")],
            "note": "Writing 0.16 (truncated to 2 s.f.) is outside the window.",
        },
    })
    M.append({
        "code": "soi (seen or implied)",
        "rewards": "A value that earns its mark if written, or if later correct work shows you must have had it.",
        "share": "44 soi annotations in 13 schemes.",
        "what_to_write": ["Write the value anyway: 'implied' only helps if the later work is correct. If the later work slips, an unwritten value cannot be credited."],
        "how_lost": ["Value kept in your head, later work wrong: nothing implies it."],
        "evidence": rs("1/jun2022/1", "1/jun2018/3(ii)", "2/specimen/4(a)"),
        "illustration": {
            "question": "Original. Find the term in x² in the expansion of (1 + 3x)⁶. [B1 soi, B1]",
            "lines": [L("⁶C₂ = 15", "B1 (soi)", "The coefficient value written."), L("15 × (3x)² = 135x²", "B1", "Correct term.")],
            "note": "If you wrote only '135x²' it implies 15 and scores both; if you wrote '45x²' (forgot to square 3), only a written '15' could save the first mark.",
        },
    })
    M.append({
        "code": "BC (by calculator)",
        "rewards": "The scheme accepts the value straight from a calculator function (binomial probabilities, statistics mode, definite integrals, solving) with no working.",
        "share": "73 BC annotations in 18 of 19 schemes.",
        "what_to_write": ["The setting and the event in standard notation, then the value: 'X ~ B(25, 0.3), P(X ≤ 4) = 0.0905'.", "Never under DR/Determine/Show: there the analytical steps are required (spec 2d)."],
        "how_lost": ["Value written with no event or distribution: if it is wrong, nothing is creditable (trap 'ht-event-stated').", "BC used under DR: P2 June 2025 2 'Perimeter M1 not awarded if BC never rationalised'."],
        "evidence": rs("1/jun2018/11(ii)", "1/jun2023/11(b)", "2/jun2023/10(c)", "2/jun2025/2"),
        "illustration": {
            "question": "Original. X ~ B(25, 0.3). Find P(X ≥ 10). [M1 A1]",
            "lines": [L("P(X ≥ 10) = 1 − P(X ≤ 9)", "M1", "Correct complement written in notation."), L("= 1 − 0.8106 = 0.189 (3 s.f.)", "A1", "BC value for P(X ≤ 9) = 0.81056...; P(X ≥ 10) = 0.18944.")],
            "note": "The first line is where marks are protected: 1 − P(X ≤ 10) is the classic off-by-one (trap 'ht-off-by-one').",
        },
    })
    M.append({
        "code": "SC (special case)",
        "rewards": "A fixed partial mark for a named incomplete response: 'Answer only SC B1', 'DR: no working SC B1', 'all correct but upside down B4'.",
        "share": "39 SC annotations in 15 schemes.",
        "what_to_write": ["Do not aim for an SC: it is the ceiling for an answer without method. The full marks need the scheme's lines."],
        "how_lost": ["An SC caps you: P1 June 2023 4(a), 4(b), June 2024 10(c), 11(a)(ii), June 2026 4(a), 7(a): 'answer only SC B1' on 2-4 mark parts.", "P1 June 2023 5 (DR area): no working SC B3/B4 out of more."],
        "evidence": rs("1/jun2023/4(a)", "1/jun2024/10(c)", "1/jun2024/11(a)(ii)", "1/jun2026/4(a)", "1/jun2023/5", "1/jun2022/2(a)"),
        "illustration": {
            "question": "Original. Two of 30 sweets are taken without replacement; 8 are red. Find the probability that exactly one is red. [M1 A1, answer only SC B1]",
            "lines": [L("P = 8/30 × 22/29 × 2", "M1", "Both orders (RN, NR); denominator reduced for 'without replacement'."), L("= 352/870 = 0.405 (3 s.f.)", "A1", "352/870 = 0.40459...")],
            "note": "Writing only 0.405 would score SC B1 = 1/2 under such a scheme (cf. P1 June 2024 10(c)).",
        },
    })
    M.append({
        "code": "cao, oe, www (accuracy qualifiers)",
        "rewards": "cao: exactly this answer, no ft. oe: any equivalent form. www: correct only if no wrong working led to it.",
        "share": "cao 79, oe 184, www 48 annotations.",
        "what_to_write": ["cao answers: check the form and accuracy twice; ft will not help.", "oe: do not waste time converting forms unless the question asks for one."],
        "how_lost": ["cao after an earlier slip: lost with no ft (P1 June 2022 1 'cao').", "www: a correct final value after a compensating error."],
        "evidence": rs("1/jun2022/1", "1/jun2022/4(b)", "2/jun2022/11(c)"),
        "illustration": {
            "question": "Original. Find the x³ term of (3 − 2x)⁴. [B1 B1 cao]",
            "lines": [L("⁴C₃ × 3 × (−2x)³ = 4 × 3 × (−8x³) = −96x³", "B1 B1", "cao: the sign and the x³ are part of the answer (P1 June 2022 1: −720x³ cao; giving −720 or +720 lost the mark).")],
            "note": "The bracket around −2x is what keeps the sign.",
        },
    })
    return M


def universal_routine():
    steps = [
        {"n": 1, "step": "Read the whole question, then the last line twice. Underline: the command word, any DR banner, 'exact', the accuracy asked ('1 d.p.', '3 s.f.'), units, the interval (0° ≤ x < 360°), and the form asked ('in the form y = mx + c', 'set notation').",
         "protects": "Every A mark that depends on form or accuracy; extra/missing solutions.",
         "evidence": [trap_count("exact-when-asked"), trap_count("requested-form"), trap_count("extra-solutions"), trap_count("stated-precision")],
         "refs": rs("2/jun2024/5(b)", "2/nov2020/1(a)", "1/jun2022/1")},
        {"n": 2, "step": "Decide the working level from the command word (see setting_out_working.command_words): none (State), insurance (Find), every step (Determine, DR, Show that, Prove).",
         "protects": "The method marks that DR/Determine/Show remove from 'implied' (instruction c, i). 60 DR parts and 93 parts whose command contains 'Determine'.",
         "evidence": [trap_count("dr-answer-only"), trap_count("determine")],
         "refs": rs("1/jun2022/4(b)", "1/jun2022/11(a)(i)")},
        {"n": 3, "step": "Look at the marks. They count the things the examiner wants: 1-2 marks = one or two facts; 4-6 marks = a chain (setup, method, intermediate, answer, conclusion). Check the part before: if this part says 'Hence' or uses (a), start from it.",
         "protects": "Hence-route marks; avoids over-long answers on 1-mark parts and under-developed answers on 2-mark explanations.",
         "evidence": [trap_count("hence-route")],
         "refs": rs("1/jun2022/8(b)", "1/jun2022/6(b)(iii)", "1/jun2025/10(c)")},
        {"n": 4, "step": "Plan in one line: what is unknown, which result links it to what is given (the 'premise' you will use). Draw a diagram for any mechanics, geometry, vector or probability-tree part.",
         "protects": "M1 for the setup (often a starred mark, so all dependent marks).",
         "evidence": [trap_count("n2l-right-body"), trap_count("dependent-marks")],
         "refs": rs("1/jun2023/8", "2/nov2020/9(a)", "1/jun2024/8")},
        {"n": 5, "step": "Write the rule, then substitute, then evaluate, one step per line, labelling each result.",
         "protects": "M marks (35.3% of marks) and their A marks (35.2%); soi values.",
         "evidence": [trap_count("prob-working"), trap_count("answer-only-gamble")],
         "refs": rs("2/jun2018/11(a)(i)", "1/jun2024/10(c)")},
        {"n": 6, "step": "Keep exact values or full calculator values (store them) until the final line.",
         "protects": "Final A1 (accuracy / awrt / cao exact).",
         "evidence": [trap_count("premature-rounding"), trap_count("surd-form"), trap_count("exact-log-form")],
         "refs": rs("2/jun2022/7(b)", "2/jun2025/3(b)")},
        {"n": 7, "step": "Solve completely: all roots (±), all angles in the extended interval (2θ, 3θ), both orders in probability, every phase of a motion, both ends of an outlier test. Then reject what fails, with a reason in words.",
         "protects": "Final A1s and B1 for rejection (the largest groups of incomplete-solution losses).",
         "evidence": [trap_count("reject-invalid-root"), trap_count("missing-solutions"), trap_count("compound-angle-range"), trap_count("multi-phase")],
         "refs": rs("1/jun2022/4(b)", "1/jun2025/4(b)", "1/jun2022/11(a)(ii)", "2/nov2020/10(c)")},
        {"n": 8, "step": "Answer the question asked, in its form: the term not the coefficient; y = ...; both coordinates; the vector not its length; units; the number of d.p.; set notation if asked.",
         "protects": "Final A1/B1 on form.",
         "evidence": [trap_count("coordinates-paired"), trap_count("y-equals"), trap_count("vector-form"), trap_count("plus-c")],
         "refs": rs("1/jun2022/1", "1/jun2022/5(a)", "2/jun2024/3(b)")},
        {"n": 9, "step": "Write the conclusion in words where the question asks for a decision, a proof, a show-that, a comparison or a context: 'so ...', in context.",
         "protects": "E1 and final A1 marks.",
         "evidence": [trap_count("proof-conclusion"), trap_count("explicit-comparison"), trap_count("ht-context"), trap_count("commit-judgement")],
         "refs": rs("1/specimen/6(a)", "2/jun2023/11(c)", "1/jun2024/13(c)")},
        {"n": 10, "step": "Run the end-of-part check (end_of_part_check): re-read the last line of the question against your final line; check one number by an independent route (substitute back, re-enter on the calculator).",
         "protects": "Misreads (about 1 mark each) and slips in cao marks.",
         "evidence": [trap_count("misread"), trap_count("cao-no-ft")],
         "refs": rs("1/jun2022/8(b)", "1/jun2022/11(a)(i)")},
        {"n": 11, "step": "If stuck, write what you can: the setup line, the method with your own values, a later part using the given result. Then move on and return later.",
         "protects": "Independent M marks (instruction d), ft marks (instruction e), and later parts that use a given result.",
         "evidence": [trap_count("dependent-marks")],
         "refs": rs("2/nov2020/7(c)", "1/jun2024/5(c)")},
    ]
    return {
        "principle": "Every part, from a 1-mark 'State' to a 10-mark show-that, is marked line by line against a scheme. The routine below makes sure each line the scheme looks for is on the page, in the form it wants, and nothing on the page cancels it. The counts quoted with each step (from data/nearmiss-guide.json) are the number of real exam parts in which skipping that step cost marks.",
        "steps": steps,
        "time": "75 marks in 90 minutes is 1.2 minutes per mark. A 5-mark part deserves about 6 minutes. If a 1-mark part is taking 3 minutes, the answer is probably simpler than you think (State/Write down needs no working).",
        "reasoning_problem": {
            "question": "A part says: 'Find the coordinates of the minimum point of y = x² − 8x + 21.' [3 marks]. You know the answer is (4, 5). Should you write any working? What would be lost, and what risked, if the answer were written alone?",
            "answer": "'Find' allows the answer alone to score 3/3 (instruction i): (4, 5) is correct (y = (x − 4)² + 5). But if you had slipped (e.g. (4, 7)), a bare answer scores 0, while written working (dy/dx = 2x − 8 = 0, x = 4, y = 16 − 32 + 21 = 5) keeps M marks. Working costs 30 seconds and insures 1-2 marks. If the word were 'Determine', the working would be required for the marks themselves.",
        },
    }
