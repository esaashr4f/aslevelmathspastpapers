from common import *


def glossary():
    G = [
        # --- documents
        ("mark scheme", "documents", "The document OCR gives examiners for one paper. For each question part it lists the marks available, what each mark is for, alternative methods, and answers to accept or refuse ('Guidance' column). It is published after the exam. Every claim in this file about how a mark is won or lost comes from one of the 19 H230 schemes (specimen to June 2026)."),
        ("examiners' report", "documents", "A report written by the Principal Examiner after marking, describing what real candidates wrote, which parts went well or badly, and why marks were lost. Reports exist for June 2018, June 2019, November 2020, June 2022 to June 2025; none for November 2021, the specimen or June 2026."),
        ("part", "documents", "The smallest separately marked piece of a question, e.g. 4(b) or 11(a)(ii). The 19 papers contain 531 parts worth 1,425 marks."),
        ("printed answer booklet", "documents", "The separate booklet you write in. Its answer spaces are sized roughly to the expected working; a much longer answer usually means a slower method."),
        ("assessment objective (AO)", "documents", "OCR's label for the skill a mark tests: AO1 use standard techniques (1.1 routine, 1.2 accurate), AO2 reason, interpret and communicate (2.1 construct argument, 2.2a/b interpret, 2.3 assumptions/clarity, 2.4 explain, 2.5 language/notation), AO3 solve problems and model (3.1a/b translate, 3.2 interpret in context, 3.3 build a model, 3.4 use a model, 3.5 evaluate/refine a model). Each marking point in the analysis carries its AO."),
        # --- mark types
        ("mark", "mark types", "One point of credit. A part worth 5 marks has five separately awarded marks, each tied to a particular thing you must write."),
        ("method mark (M)", "mark types", "A mark for choosing a correct method AND applying it to this problem (for example substituting the question's numbers into the formula). Quoting a formula or saying what you intend to do is not enough. Slips in arithmetic, algebra or units usually do not cost an M mark. M marks are 35.3% of all marks in the 19 papers."),
        ("accuracy mark (A)", "mark types", "A mark for a correct answer or correct intermediate result reached by a method that has earned its M mark. An A mark can never be awarded without its M mark ('M0 A1 cannot ever be awarded'). 35.2% of all marks."),
        ("independent mark (B)", "mark types", "A mark for a correct result or statement that does not depend on any method mark: a value read off, a fact stated, a feature of a sketch, a hypothesis written correctly. 27.6% of all marks."),
        ("explanation mark (E)", "mark types", "A mark for a reason, conclusion or interpretation written in words, usually in a proof, a show-that or a modelling comment. 2.0% of all marks, but often the last mark of a proof."),
        ("dependent mark (dep*, M1dep*, dM1)", "mark types", "A mark that can only be given if an earlier mark, marked with an asterisk *, was given. 'M1*' then 'M1dep*' means: lose the first M and the second is lost automatically, even if that later work is right. 80 marks (5.6%) in the papers are dependent."),
        ("starred mark (M1*, B1*, A1*)", "mark types", "A mark that later marks depend on. If you see the scheme give a * mark, the whole chain after it rests on that one line."),
        ("follow-through (ft, FT, f)", "mark types", "Permission for a later A or B mark to be awarded for correct work done with your own wrong earlier value. Only where the scheme writes ft. Without ft, A and B marks are for correct values only. 78 marks (5.5%) carry ft."),
        ("special case (SC)", "mark types", "A fixed reduced mark the scheme gives for a specific incomplete or alternative response, e.g. 'answer only SC B1' or 'all correct but upside down, SC B4'. An SC is a consolation; it is never full marks."),
        # --- abbreviations
        ("AG (answer given)", "abbreviations", "The answer is printed in the question. The final mark is only for a complete, valid route to it: the result earns nothing on its own. 49 AG annotations in the 19 schemes."),
        ("cao (correct answer only)", "abbreviations", "Only the exact correct answer scores: no follow-through from an earlier error, no near-equivalent form unless 'oe' is also written."),
        ("cso (correct solution only)", "abbreviations", "Used by other exam boards: the mark needs the whole solution to be correct, not just the answer. It never appears in the 19 OCR H230 schemes (0 occurrences); OCR expresses the same idea with 'AG' plus 'www', 'cao' or 'A1 with correct working throughout'."),
        ("oe (or equivalent)", "abbreviations", "Any mathematically equal form is accepted, e.g. 3/4 or 0.75, unless the question demands a form."),
        ("isw (ignore subsequent working)", "abbreviations", "Once a correct answer is written, later extra working is ignored, so a correct value followed by a wrong 'simplification' keeps the mark. This is the general rule ('marks once gained cannot subsequently be lost') even where isw is not written. It does not apply if the correct value only appears as part of a wrong argument, or where a scheme says 'do not isw'."),
        ("awrt (anything which rounds to)", "abbreviations", "Any value that rounds to the stated value scores. 'awrt 0.0854' accepts 0.08536 or 0.085397 but not 0.085 or 0.0855."),
        ("soi (seen or implied)", "abbreviations", "The mark is given if the value is written, or if later correct work shows you must have had it."),
        ("www (without wrong working)", "abbreviations", "The answer scores only if no wrong step led to it. A correct answer after a sign error that 'cancels' scores A0."),
        ("rot (rounded or truncated)", "abbreviations", "Either rounding or chopping off the digits is accepted for that value."),
        ("BC (by calculator)", "abbreviations", "The scheme accepts that this value was produced directly by a calculator function (binomial probability, statistics mode, numerical integration), with no working. Only where DR, 'Show' or 'Determine' do not apply."),
        ("BOD (benefit of doubt)", "abbreviations", "The examiner gives the mark when the response is ambiguous but probably right. You cannot plan to receive it."),
        ("condone", "abbreviations", "An error the scheme chooses not to penalise in that part (e.g. 'condone missing brackets'). It is a mercy, not a rule: the same slip may be penalised elsewhere."),
        ("MR (misread)", "abbreviations", "You copied a number or symbol from the question wrongly but the question stays equally hard. You are marked on your version with a penalty of usually 1 mark (one A or B mark withheld)."),
        ("NR (no response)", "abbreviations", "Recorded when nothing relevant was written. An attempt that earns nothing scores 0 instead."),
        ("DR (detailed reasoning)", "abbreviations", "The scheme's label for a part that printed 'In this question you must show detailed reasoning'. Every step of an analytical method must be on the page; calculator-found answers earn nothing as evidence. 60 of the 531 parts are DR."),
        # --- command words
        ("command word", "command words", "The instruction word that starts a question (Find, Determine, Show that, Explain, ...). It tells you how much working and justification the marks require. OCR defines them in section 2d of the H230 specification."),
        ("State / Give / Write down", "command words", "Neither working nor justification is required (spec 2d). Usually 1 mark per item. The answer must be exactly what is asked (both coordinates, the full distribution with parameters)."),
        ("Find / Solve / Calculate", "command words", "Working may be needed but no justification is required; a calculator may do the work (spec 2d). A correct answer alone can earn full marks; a wrong answer alone earns 0."),
        ("Determine", "command words", "Justification must be given for any results found, including working where appropriate (spec 2d). A bare correct answer can lose most marks."),
        ("Show that", "command words", "You are given the result and must show it is true; because you know the answer, the working must cover every step (spec 2d)."),
        ("Verify", "command words", "A clear substitution of the given value into the condition, evaluated, with the conclusion (spec 2d)."),
        ("Hence", "command words", "Use the result just found (or the indicated statement) as the starting point. Another method usually earns 0 (spec 2d)."),
        ("Hence or otherwise", "command words", "Using the previous result is the intended quick route, but any valid method gets full credit (spec 2d)."),
        ("Prove", "command words", "Give a formal argument with variables defined, correct algebra and a concise conclusion (spec 2d)."),
        ("Sketch", "command words", "A diagram, not to scale, showing the main features: turning points, asymptotes, axis intercepts, behaviour for large |x| (spec 2d)."),
        ("Draw / Plot", "command words", "Draw to an appropriate accuracy (lines of best fit, force diagrams); plot points accurately on the printed grid (spec 2d)."),
        ("Explain / Comment / Suggest / Describe", "command words", "Ordinary English meaning (spec 2d). In the schemes they are marked by B or E marks for one specific idea, usually 'in context'."),
        ("exact", "command words", "Not rounded: keep surds, π, e, ln and fractions. The word also signals that exact (rigorous) working is expected (spec 2d). 0.25 is exact; 0.333 is not."),
        ("You may use the result", "command words", "A result you would not be expected to know is supplied; using it is optional (spec 2d)."),
        # --- maths terms used in this file
        ("expression", "maths terms", "A combination of numbers, letters and operations with no equals sign, e.g. 3x² − 2x."),
        ("equation", "maths terms", "A statement that two expressions are equal, true only for particular values of the unknown, e.g. 3x − 2 = 7 (true only for x = 3)."),
        ("identity (≡)", "maths terms", "A statement that two expressions are equal for EVERY value of the variable, e.g. (x + 1)² ≡ x² + 2x + 1. Proving one means turning one side into the other, not solving."),
        ("root", "maths terms", "A value of x that makes an expression equal to zero; for a graph y = f(x), the x-coordinate where it meets the x-axis."),
        ("solution", "maths terms", "A value that makes an equation (or inequality) true. 'Solve' means find all of them in the given interval and no others."),
        ("factor", "maths terms", "An expression that divides another exactly, e.g. (x − 2) is a factor of x² − 4. A factor is an expression; a root is a number. (x − 2) is a factor exactly when 2 is a root (factor theorem)."),
        ("interval", "maths terms", "A continuous range of values, e.g. 0° ≤ x < 360° or −2 < x < 3. Square brackets [a, b] include the ends; round brackets (a, b) exclude them."),
        ("coefficient", "maths terms", "The number multiplying a power of the variable: in −720x³ the coefficient of x³ is −720, and the term is −720x³."),
        ("discriminant", "maths terms", "For ax² + bx + c, the number b² − 4ac. Positive: two distinct real roots; zero: one repeated root; negative: no real roots."),
        ("stationary point", "maths terms", "A point on a curve where the gradient dy/dx is zero."),
        ("context", "statistics and modelling", "The real-world setting of the question (shoppers, a car, a town). 'In context' means your sentence must name the actual people, objects or quantities, not just x, p or 'the data'."),
        ("model", "statistics and modelling", "A mathematical description of a real situation that makes simplifying assumptions (e.g. 'the box is a particle', 'each shopper independently buys with probability 0.3'). Models are judged by how well they predict, and can be criticised and refined."),
        ("modelling assumption", "statistics and modelling", "A simplification built into a model, e.g. light string, smooth pulley, no air resistance, constant probability. Questions ask you to state one, say its effect, or suggest removing it."),
        ("population / sample", "statistics and modelling", "The population is every member of the group studied; a sample is the part you actually observe. A parameter such as p describes the population."),
        ("parameter", "statistics and modelling", "A fixed number that defines a distribution or model, e.g. n and p in B(n, p), or a and k in T = 25 + ae^(−kt)."),
        ("hypothesis (H₀, H₁)", "statistics and modelling", "In a test, H₀ (null hypothesis) states the parameter's assumed value, e.g. p = 0.2; H₁ (alternative hypothesis) states the direction the claim suggests, p > 0.2, p < 0.2 or p ≠ 0.2. Both must be about the population parameter, which you define in context."),
        ("significance level", "statistics and modelling", "The probability threshold for rejecting H₀, e.g. 5%. In a two-tailed test each tail is compared with half of it."),
        ("tail probability", "statistics and modelling", "P(X ≥ x) or P(X ≤ x): the probability of a result at least as extreme as the one observed. Tests use this, never P(X = x)."),
        # --- presentation
        ("significant figures (s.f.)", "presentation", "Digits counted from the first non-zero digit: 0.004728 to 3 s.f. is 0.00473. Default accuracy in the schemes from 2019 onward is 3 s.f. unless the question says otherwise."),
        ("decimal places (d.p.)", "presentation", "Digits after the decimal point: 35.26 to 1 d.p. is 35.3. Not the same as s.f.: P2 Nov 2020 Q1 penalised confusing them."),
        ("working", "presentation", "Everything written between the question and the answer that shows the method: the rule used, the substituted numbers, intermediate results and reasons. It is the only evidence for M and E marks."),
        ("intermediate step", "presentation", "A line between the start and the answer that shows a manipulation actually happening, e.g. 5² × 5^(1/2) before 25√5. Many DR and AG schemes name the intermediate step they must see."),
        ("conclusion", "presentation", "The final sentence that links your result to the question: '= 0, so (x − 2) is a factor', 'so Q lies on AC', 'there is insufficient evidence to suggest ...'. E and final A marks often sit on it."),
        ("counter-example", "proof", "One specific case that makes a general claim false, shown by calculation and followed by 'so the statement is false'."),
        ("proof by deduction", "proof", "A chain of valid steps from known facts (definitions, algebra) to the claim, for a general variable such as n."),
        ("proof by exhaustion", "proof", "Splitting all possibilities into a finite list of cases (n even / n odd; n = 3k, 3k + 1, 3k + 2) and proving the claim in every case."),
        ("given answer / printed answer", "proof", "Same as AG: the result appears in the question. You must reach it, not quote it."),
    ]
    return [{"term": t, "group": g, "definition": d} for t, g, d in G]


def shares():
    tot = collections.Counter()
    parts_with = collections.Counter()
    allmarks = 0
    for p in PARTS:
        seen = set()
        for m in p["marking_points"]:
            c = m["code"]
            if c.startswith("dM"):
                t, n = "M", int(c[2])
            else:
                t, n = c[0], int(c[1])
            tot[t] += n
            allmarks += n
            seen.add(t)
            if "dep" in c or c.startswith("dM"):
                tot["dependent"] += n
                seen.add("dependent")
            if re.search(r"f", c.replace("dep", ""), re.I):
                tot["follow-through"] += n
                seen.add("follow-through")
            if "*" in c and "dep" not in c:
                tot["starred"] += n
                seen.add("starred")
        for s in seen:
            parts_with[s] += 1
    rows = []
    names = {
        "M": "Method marks (M1, M1*, M1dep*, dM1, M2)",
        "A": "Accuracy marks (A1, A1ft, A1dep*, A3f)",
        "B": "Independent marks (B1, B1ft, B1*, B1dep*, B2)",
        "E": "Explanation marks (E1, E1dep)",
        "dependent": "of which: dependent on an earlier starred mark (dep*, dM1)",
        "starred": "of which: starred marks that later marks depend on",
        "follow-through": "of which: follow-through allowed (ft, FT, f)",
    }
    for k in ["M", "A", "B", "E", "dependent", "starred", "follow-through"]:
        rows.append({"type": k, "name": names[k], "marks": tot[k], "share_percent": round(100 * tot[k] / allmarks, 1), "parts_containing": parts_with[k]})
    dr = sum(1 for p in PARTS if p["dr"])
    det = sum(1 for p in PARTS if p["command_word"].startswith("Determine") or "determine" in p["command_word"].lower())
    show = sum(1 for p in PARTS if "Show" in p["command_word"] or p["type"] == "show-that")
    return {
        "source": "Computed from the marking_points of all 531 parts in analysis/p1-*.json and analysis/p2-*.json (19 papers, 1,425 marks). Each code's number is its mark value (B2 = 2 marks, A3f = 3).",
        "total_marks": allmarks,
        "total_parts": len(PARTS),
        "rows": rows,
        "how_to_read": "Over a third of all marks (M) are for method on the page. A further third (A) can only be awarded once that method mark is earned. So about 70% of the marks depend on visible method; only the B marks (28%) and a few E marks stand alone.",
        "parts_with_DR": dr,
        "parts_with_Determine": det,
        "parts_show_that_type_or_command": show,
        "abbreviation_counts_in_schemes": {
            "source": "Counted in the marking grids (after the general instructions) of the 19 mark scheme text files text/p*-ms.txt and text/p*-specimen-qpms.txt.",
            "counts": {"oe": 184, "dep": 184, "FT/ft": 115, "condone": 90, "cao": 79, "BC": 73, "DR": 73, "AG": 49, "www": 48, "isw": 44, "soi": 44, "SC": 39, "BOD": 20, "awrt": 17, "cso": 0},
            "files_using": {"BC": 18, "DR": 18, "oe": 18, "www": 17, "FT": 17, "dep": 17, "cao": 16, "SC": 15, "AG": 14, "isw": 13, "soi": 13, "awrt": 8, "cso": 0},
        },
    }


def how_marking_works():
    return {
        "what_a_mark_scheme_is": [
            "A mark scheme is a table. Each row is one part (e.g. 4(b)). The 'Answer' column shows a model solution split into lines. Next to each line, the 'Marks' column shows the mark that line earns (M1, A1, B1, E1) and the AO it tests. The 'Guidance' column lists what else is accepted, what is refused, and special cases.",
            "So marks are attached to LINES of working, not to the final answer. A 5-mark part typically has 5 separate things the examiner looks for, in order. If a line is not on your page, the mark attached to it cannot be given, unless the scheme allows it to be implied.",
            "Example of how a scheme attaches marks (P1 June 2022 4(b), DR, 5 marks): M1 for replacing cos²x by 1 − sin²x; M1 for solving the resulting quadratic 2sin²x + 5sin x − 3 = 0 by factorising or the formula; A1 for sin x = 0.5; B1 for stating that sin x = −3 has no solutions; A1 for 30° and 150° with no extra values. Five lines, five marks.",
            "The examiner reads your script beside this table and annotates each mark. For a response that is neither 0 nor full marks, they must annotate enough for a reviewer to see why each mark was given (general instruction a). So an examiner is looking for each named line: make each one easy to find.",
        ],
        "mark_type_shares": shares(),
        "general_instructions": [
            {
                "rule": "A method mark needs the method applied to THIS problem.",
                "paraphrase": "It is not usually enough to say what you intend to do or to quote a formula; the formula must be used with the question's quantities, e.g. by substituting them. Numerical slips, algebra slips and unit errors do not usually cost the M mark.",
                "source": "General instruction c (M), in every scheme, e.g. text/p1-jun2022-ms.txt page 4.",
                "so_do_this": "Write the rule, then a line with the numbers substituted. That substituted line is the M mark.",
            },
            {
                "rule": "A correct answer normally implies the method, EXCEPT under DR, 'Show' or 'Determine'.",
                "paraphrase": "A method mark may usually be implied by a correct answer unless the question includes the DR statement, the command words 'Determine' or 'Show that', or some other sign that the method must be explicit. If a calculator is used and an answer appears with little working, full marks are allowed for correct answers provided nothing in the question requires analytical methods (DR, 'Show', 'Determine').",
                "source": "General instructions c and i, e.g. text/p1-jun2022-ms.txt pages 4-5; text/p1-jun2026-ms.txt instruction i. The specimen, June 2018 and June 2019 schemes word it as 'nothing in the wording of the question specifying that analytical methods are required'.",
                "so_do_this": "Find/Solve/Calculate: an answer alone can score full marks. DR, Determine, Show that: every step must be on the page.",
            },
            {
                "rule": "A wrong answer with no working scores zero.",
                "paraphrase": "Where an answer is wrong but there is some evidence of method, appropriate method marks are given. Wrong answers with no supporting method score zero.",
                "source": "General instruction i, all 19 schemes (e.g. text/p1-jun2018-ms.txt line 159; text/p1-jun2026-ms.txt line 288).",
                "so_do_this": "Even in a 'Find' part, write the method line. It is insurance: if the final number is wrong, the M marks survive. P1 June 2023 4(a)/(b) and June 2026 4(a), 7(a): bare wrong answers scored 0 (nearmiss trap 'answer-only-gamble').",
            },
            {
                "rule": "An A mark needs its M mark.",
                "paraphrase": "Accuracy marks cannot be given unless the associated method mark is earned or implied, so M0 A1 cannot ever be awarded.",
                "source": "General instruction c (A), all schemes.",
                "so_do_this": "A correct number reached by an unshown or invalid method scores nothing under DR/Determine/Show.",
            },
            {
                "rule": "Marks once gained are not lost (isw), but not through a wrong argument.",
                "paraphrase": "Unless the scheme says otherwise, wrong working after a correct form of the answer is ignored. This does not apply if the candidate passes through the correct answer as part of a wrong argument.",
                "source": "General instruction c, end of paragraph (e.g. text/p1-jun2022-ms.txt page 4).",
                "so_do_this": "Once you have the asked-for answer, stop. If you add a decimal check, it will not cost you, but changing the answer can.",
            },
            {
                "rule": "M marks are independent unless marked dep; steps run together still score.",
                "paraphrase": "When a part has two or more method steps the M marks are independent unless the scheme says dep*. When two or more steps are successfully run together, the earlier marks are implied and full credit is given.",
                "source": "General instruction d.",
                "so_do_this": "If you get stuck after the first step, still attempt the next method with your own values: an independent M mark is still available. But in DR/AG parts do not run steps together.",
            },
            {
                "rule": "Follow-through only where the scheme says ft.",
                "paraphrase": "FT means an A or B mark is allowed for work correctly following on from earlier incorrect results. Otherwise A and B marks are for correct work only. A marks are not given for answers obtained from incorrect working. Follow-through is used so that only one mark is lost for each distinct accuracy error.",
                "source": "General instructions e and f.",
                "so_do_this": "Never abandon a later part because an earlier answer looks wrong: use your value and carry on; ft marks and independent M marks are there for you.",
            },
            {
                "rule": "Accuracy: 3 s.f. by default; at least as many s.f. as given values.",
                "paraphrase": "When a value is given in the paper, answers must be correct to at least as many significant figures as that value. When no value is given, any answer agreeing with the correct value to 3 s.f. is accepted, unless the question asks for another accuracy or the scheme gives a range. Over-specification is usually penalised only where the scheme says so.",
                "source": "General instruction f, schemes from June 2019 onward (text/p1-jun2019-ms.txt and later). The specimen papers, both June 2018 papers and P2 June 2022 accept agreement to 2 s.f. (nearmiss-guide drift entry).",
                "so_do_this": "Give final decimal answers to 3 s.f. (or the accuracy asked). Never fewer. Keep extra figures in the working.",
            },
            {
                "rule": "g = 9.8.",
                "paraphrase": "Candidates using 9.80, 9.81 or 10 for g should usually be penalised in any final accuracy marks which do not agree with the value found using 9.8, which is given in the rubric.",
                "source": "General instruction f, in the schemes from November 2020 onward (P1/P2 Nov 2020, Nov 2021, June 2022 P1, June 2023 to 2025). The specimen and P2 June 2022 schemes said no penalty; 2018 and 2019 are silent (nearmiss-guide 'drift').",
                "so_do_this": "Use g = 9.8 every time. Keep g as a symbol until the end if a question asks for an answer 'in terms of g'.",
            },
            {
                "rule": "Several attempts: the last one is marked.",
                "paraphrase": "If one attempt is clearly indicated, or only one is left uncrossed, that one is marked. If more than one attempt is left not crossed out, the last attempt is marked, unless it only repeats part of the first attempt or is substantially less complete. If every attempt is crossed out, the examiner still marks the crossed-out work in the same way.",
                "source": "General instruction g, schemes from November 2020 onward (e.g. text/p1-jun2022-ms.txt page 5). The specimen, June 2018 and June 2019 schemes say the last (complete) attempt is marked and the others ignored.",
                "so_do_this": "If you redo a part, put ONE neat line through the attempt you reject (it stays readable) and make sure the attempt you want marked is the last and most complete. Never leave two different final answers standing: the examiner will not choose the better one for you.",
            },
            {
                "rule": "Misread penalty.",
                "paraphrase": "For a genuine misreading of numbers or symbols that leaves the object and difficulty of the question unchanged, the work is marked by following through the candidate's data, and a penalty of usually 1 mark is applied by withholding one A or B mark. cao marks can still be given if there are no other errors. If the misread is corrected later, follow-through stops. Miscopying your OWN working is not a misread; it is an accuracy error.",
                "source": "General instruction h, all schemes.",
                "so_do_this": "Underline the given numbers when you read the question and check them once against your first line. A misread costs about 1 mark; a miscopy of your own line can cost every later A mark.",
            },
            {
                "rule": "Answers given in the question must be validly obtained.",
                "paraphrase": "Correct solutions leading to correct answers get full marks, but work is not always judged on the answer alone; answers that are given in the question especially must be validly obtained, and key steps in the working must always be looked at.",
                "source": "General instruction b.",
                "so_do_this": "For any printed answer, the steps are the marks. See show_that.",
            },
            {
                "rule": "Correct notation, not calculator notation.",
                "paraphrase": "Correct mathematical notation (rather than 'calculator notation') should be used; incorrect notation may result in loss of marks. Candidates are advised to write down the values of any parameters and variables they input into the calculator.",
                "source": "H230 specification section 2c, notes 2 and 3 (text/spec.txt lines 436-444). Examiners' reports: P1 June 2018 Q7 (vector notation), P1 June 2019 Q1(a) ('∫' or 'dx' left in), P1 June 2023 Q1 ('sin x2' for sin²x), P1 June 2025 Q1(b) ('y = y³' misleading).",
                "so_do_this": "Write X ~ B(20, 0.35), P(X ≤ 9) = 0.878 — not 'binomcdf(20,0.35,9)'. Write 1.2 × 10⁻³, not 1.2E-3. Write x = 2 ± √5, not 'x1 = ...'.",
            },
            {
                "rule": "Simplify final answers.",
                "paraphrase": "Learners are expected to simplify algebraic and numerical expressions in final answers even when the question does not say so.",
                "source": "H230 specification section 2d, opening paragraph.",
                "so_do_this": "Finish with the simplest form: 25√5, not 5²√5; 3/4, not 6/8. (Unsimplified derivatives are often still accepted for the M/A marks, but the final requested answer should be simplified.)",
            },
            {
                "rule": "Wrong answer space: benefit of doubt.",
                "paraphrase": "If a candidate uses the answer space for one question to answer another, the examiner gives benefit of doubt unless it is ambiguous which part the work is for.",
                "source": "General instruction a (e.g. text/p1-jun2022-ms.txt page 3).",
                "so_do_this": "If you continue elsewhere, label it clearly: 'Q7(b) continued'.",
            },
            {
                "rule": "Unfamiliar but correct methods are credited.",
                "paraphrase": "Alternative correct answers and unexpected approaches must be given marks that fairly reflect the knowledge shown; such scripts are escalated to the Team Leader. A 'Hence' instruction, a named method ('use the factor theorem', 'from first principles') or DR overrides this: a different method there can score 0.",
                "source": "Scheme front matter and instruction b; 'hence-route', 'fp-method' and 'factor-theorem-not-division' traps in data/nearmiss-guide.json.",
                "so_do_this": "Use any valid method in an open question. Use exactly the named method when one is named.",
            },
        ],
        "worked_illustration": {
            "question": "Original. Find, to 3 s.f., the positive root of x² − 4x − 3 = 0. [2 marks: M1 A1]",
            "three_scripts": [
                {"script": "x = 4.65", "marks": "M1 A1 = 2/2", "why": "'Find' allows a calculator; a correct answer implies the method (instruction c and i)."},
                {"script": "x = 4.56", "marks": "M0 A0 = 0/2", "why": "Wrong answer with no supporting method scores zero (instruction i)."},
                {"script": "x = (4 + √(16 + 12))/2 = (4 + √28)/2 = 4.56", "marks": "M1 A0 = 1/2", "why": "The formula is correctly applied to this equation, so M1 is earned even though the last evaluation slipped (true value 2 + √7 = 4.6458 → 4.65)."},
            ],
            "lesson": "Written method turns a 0 into a 1 whenever the final number goes wrong. If the same question had said 'In this question you must show detailed reasoning', the first script would score 0.",
        },
    }
