from common import *

ASSIGN = {
    "binomial-conditions": ["1/jun2018/11(i)", "1/jun2019/11(a)", "1/jun2022/9(c)", "1/jun2023/11(c)(ii)", "1/jun2024/13(c)", "1/nov2020/10(b)", "1/specimen/12(b)", "1/jun2024/4(b)(i)"],
    "state-model-or-hypotheses": ["1/jun2022/9(a)(i)", "1/jun2023/11(c)(i)", "1/jun2024/4(b)(ii)", "1/jun2025/12(a)", "1/nov2021/12(a)", "1/jun2023/11(a)"],
    "sampling": ["1/jun2018/9(i)", "1/jun2018/9(ii)", "1/jun2024/13(a)", "1/jun2025/12(c)", "1/specimen/8(a)", "1/nov2021/10(c)(i)", "1/nov2021/10(c)(ii)", "1/jun2026/11(b)(ii)"],
    "data-claims": ["1/jun2018/13(iii)", "1/jun2018/13(iv)", "1/jun2019/10(a)", "1/jun2019/10(b)", "1/jun2019/10(c)", "1/jun2022/10(b)", "1/jun2022/10(d)", "1/jun2024/12(a)", "1/jun2024/12(b)", "1/jun2024/12(c)(i)", "1/jun2024/12(c)(ii)", "1/specimen/13(b)(i)", "1/specimen/13(b)(ii)", "1/specimen/11(b)", "1/nov2021/11(c)(ii)"],
    "number-vs-proportion": ["1/jun2023/12(c)", "1/jun2025/10(a)", "1/jun2025/10(b)", "1/jun2025/10(c)", "1/jun2026/12(b)", "1/jun2026/12(d)", "1/nov2020/9(c)"],
    "data-assumptions-and-limitations": ["1/jun2024/12(d)", "1/jun2026/12(c)", "1/jun2025/10(d)", "1/nov2020/9(a)", "1/specimen/13(a)", "1/nov2021/11(a)", "1/nov2021/11(b)(i)"],
    "correlation-and-scatter": ["1/jun2022/8(a)", "1/jun2023/12(b)", "1/jun2025/9(a)", "1/jun2025/9(b)", "1/jun2025/9(e)", "1/nov2021/11(b)(ii)", "1/nov2020/9(e)"],
    "measures-and-diagrams": ["1/jun2019/8(b)", "1/jun2019/9(c)", "1/jun2023/10(b)(ii)", "1/jun2023/10(d)", "1/jun2026/10(c)", "1/jun2024/11(b)", "1/jun2023/7(b)", "1/jun2018/13(i)"],
    "interpret-model-or-result": ["2/jun2018/6(ii)", "2/specimen/3(a)", "2/specimen/3(b)", "2/specimen/10(a)", "2/nov2020/11(b)", "1/jun2026/4(b)(iv)", "1/jun2022/7(b)", "2/nov2020/10(b)", "2/jun2022/11(a)"],
    "evaluate-or-refine-model": ["2/jun2018/6(v)", "2/jun2019/11(f)", "2/jun2022/12(d)", "2/jun2023/11(d)", "2/jun2024/10(d)", "2/jun2025/11(c)", "2/specimen/3(d)", "1/nov2021/5(a)", "1/nov2021/5(c)", "1/nov2021/5(d)", "2/nov2021/3(b)", "2/nov2020/7(d)", "1/jun2022/11(b)"],
    "mathematical-justification": ["1/jun2023/6(c)", "1/jun2024/5(b)", "2/nov2021/6(a)", "2/jun2022/5(b)", "1/jun2026/3(b)", "1/nov2021/3(c)", "2/nov2020/2(b)", "2/jun2018/4(iii)", "2/jun2018/4(ii)", "1/nov2021/7(b)", "2/specimen/11(a)", "2/jun2025/11(e)"],
    "state-a-result": ["2/jun2018/3(i)", "2/jun2018/3(ii)", "2/jun2018/3(iii)", "2/jun2019/2(b)", "2/jun2022/6(a)", "2/nov2020/5(a)", "2/nov2021/2", "1/jun2025/5(b)(i)", "1/nov2021/7(a)", "1/jun2026/3(a)", "1/jun2023/3(b)"],
    "describe-transformation": ["2/jun2018/2(ii)", "2/jun2023/5(a)", "2/jun2025/6(b)", "2/specimen/1(a)(ii)"],
}

SUB = {
    "binomial-conditions": {
        "title": "Binomial conditions and their failure, in context",
        "what_is_marked": "One B1 for one condition (or its failure) written about THESE trials: independence of one trial's outcome from another's, or a constant probability of success, with the reason it holds or fails in this setting.",
        "premises": ["Definition: X ~ B(n, p) counts successes in n trials where (i) n is fixed, (ii) each trial has two outcomes, (iii) trials are independent, (iv) P(success) = p is the same for every trial.", "(i) and (ii) are already built into the question's description, so schemes only reward (iii) and (iv) (P1 June 2019 11(a) ER: 'treating built-in conditions as assumptions').", "Independence is a property of EVENTS (outcomes), not of probabilities (P1 June 2019 11(a) misconception)."],
        "frame": "Whether [one person/item/day] [has the property] is independent of whether [another person/item/day] [has the property].  OR  The probability that [a person/item/day] [has the property] is the same for every [person/item/day].  For failure: [specific feature of this sampling], so [the outcome for one] may affect [the outcome for another] / the probability may differ for [this group].",
        "model": {"question": "Original. A factory claims 6% of its light bulbs are faulty. An inspector tests 40 bulbs taken from one box. State one assumption needed for a binomial model, and explain why taking all 40 from one box may make it invalid.", "answer": "Assumption: whether one bulb is faulty is independent of whether any other bulb is faulty. Problem: bulbs in one box were probably made in the same batch, so if a machine fault affected that batch, one faulty bulb makes others more likely to be faulty: the outcomes may not be independent (and the faulty rate for that box may differ from 6%)."},
        "statement_ids": ["bin-condition", "bin-independence-fails", "bin-constant-p-fails", "bin-without-replacement", "bin-expansion-link"],
    },
    "state-model-or-hypotheses": {
        "title": "State the distribution or the hypotheses",
        "what_is_marked": "B marks for a complete statement: the distribution named WITH its parameters (B(150, 0.08)); hypotheses in terms of the population parameter p, with p defined in context, with the direction matching the claim.",
        "premises": ["A distribution is only specified when its parameters are given: 'binomial' alone describes infinitely many distributions.", "Hypotheses are statements about the population parameter, not about the sample count X or the sample proportion."],
        "frame": "X ~ B(n, p) with numbers.  H₀: p = [value], H₁: p [>, <, ≠] [value], where p is the proportion of [all members of the population] who [property].",
        "model": {"question": "Original. A dentist believes more than 15% of patients need a filling. In a random sample of 60 patients, X need a filling. State hypotheses for the test, and the distribution of X under H₀.", "answer": "H₀: p = 0.15, H₁: p > 0.15, where p is the proportion of all the dentist's patients who need a filling. Under H₀, X ~ B(60, 0.15)."},
        "statement_ids": ["hyp-hypotheses", "hyp-tails", "bin-state-distribution", "hyp-tail-probability"],
    },
    "sampling": {
        "title": "Sampling methods and bias",
        "what_is_marked": "One B1 per specific reason, naming who in this population cannot be chosen or is over-represented, and why that matters for the variable being measured.",
        "premises": ["A sample is unbiased (for this purpose) when every member of the population has an equal chance of selection, independently of the variable being studied.", "So a criticism must name a group that the method excludes or favours AND link it to the variable."],
        "frame": "Only [group reached by this method] can be chosen, but [excluded group] may differ in [the variable] because [reason], so the sample may not represent [the population].",
        "model": {"question": "Original. To estimate how long students at a college spend on homework, a teacher asks the first 30 students to arrive in the library on a Monday morning. Give two reasons why this sample may be biased.", "answer": "1. Only students who use the library can be chosen; library users may do more homework than other students. 2. Only students who arrive early on one Monday are chosen; early arrivals (or Monday's timetable) may not be typical of the college's students on other days."},
        "statement_ids": ["samp-opportunity", "samp-stratified", "samp-representative", "samp-simple-random"],
    },
    "data-claims": {
        "title": "Use the data to support, oppose or identify",
        "what_is_marked": "B marks for a decision (Yes/No, the LA, the group) and for a reason that quotes or compares figures from the table or chart, usually across two categories or two years. 'B1dep*' often makes the reason depend on the right choice.",
        "premises": ["A claim about change or difference can only be supported by a comparison: a single number has nothing to be compared with.", "A raw increase in one category may simply reflect growth in the total (P1 June 2019 10(b) ER: the total number of workers rose too)."],
        "frame": "[Decision: Yes/No/the named LA], because [figure or proportion] in [category/year] compared with [figure or proportion] in [other category/year] shows [the specific change], [whereas the total / other LAs ...].",
        "model": {"question": "Original. Town A's bus users rose from 2,000 to 2,400 while its total workers rose from 40,000 to 48,000. A councillor says the rise shows new bus routes were popular. Comment.", "answer": "No: bus users rose by 20% (2,000 → 2,400), but the total number of workers also rose by 20% (40,000 → 48,000), so the proportion using buses stayed at 5%. The rise is explained by more workers, not by new routes."},
        "statement_ids": ["stat-compare-distributions", "stat-proportion-vs-number"],
    },
    "number-vs-proportion": {
        "title": "Number versus proportion",
        "what_is_marked": "B1 for choosing correctly between a count and a share, and B1 for the reason linked to the purpose (planning capacity needs numbers; comparing places of different sizes needs proportions).",
        "premises": ["Proportion = number in group ÷ total. Two places can have the same proportion with very different numbers if their totals differ.", "Which measure matters depends on the decision: a care home's places depend on how many people; whether a policy 'changed behaviour' depends on the share."],
        "frame": "[Choice], because [the purpose] depends on the [number/proportion]: [place X] has a [larger/smaller] total population, so its [number/proportion] of [group] is [comparison].",
        "model": {"question": "Original. LA P has 12% of its 200,000 residents aged 75+; LA Q has 18% of its 80,000. A company wants to build a care home where the most people aged 75+ live. Which LA, and why?", "answer": "LA P: it has 0.12 × 200,000 = 24,000 residents aged 75+, more than Q's 0.18 × 80,000 = 14,400. Demand for places depends on the number of people, not the proportion, even though Q's proportion is higher."},
        "statement_ids": ["stat-proportion-vs-number", "stat-number-matters"],
    },
    "data-assumptions-and-limitations": {
        "title": "Assumptions and limitations of the data (Large Data Set)",
        "what_is_marked": "B1 for an assumption the calculation actually relied on (little migration, few deaths, same people a decade older) or a limitation of how the data were collected (by residence, excludes London, local authority level).",
        "premises": ["The census Large Data Set records residents of each local authority at one date (2001, 2011). Comparing age band k in 2001 with band k + 10 in 2011 compares largely the same people (a cohort) only if few moved in, moved out or died."],
        "frame": "Assumption: [few people move into or out of the LA / few in this group die] between [year] and [year], so [the group now] will be [the group later].  Limitation: the data record [where people live / LA totals only], so [specific people or detail] are not included.",
        "model": {"question": "Original. A planner uses the number of 50–59 year olds living in an LA in 2011 to predict the number of 60–69 year olds there in 2021. State an assumption needed.", "answer": "That few people aged 50–59 in 2011 move out of (or into) the LA, or die, before 2021, so the 50–59s of 2011 are essentially the 60–69s of 2021."},
        "statement_ids": ["stat-cohort", "stat-lds-assumption", "stat-lds-limitation"],
    },
    "correlation-and-scatter": {
        "title": "Correlation, causation and outliers on scatter diagrams",
        "what_is_marked": "B1 for the type of correlation stated WITH both variables named in context; B1 for a second distinct point (a point not fitting, small sample, or a non-causal explanation such as a third factor).",
        "premises": ["Correlation describes how two variables vary together across the sample; it does not show that one causes the other.", "A bivariate outlier is a point far from the pattern; it need not be extreme in either variable alone (P1 June 2025 9(e))."],
        "frame": "There is [positive/negative] correlation between [variable 1] and [variable 2]: [people/items] with more [x] tend to have [more/less] [y]. [One point (x, y) does not follow this pattern.]  Cause: [a third factor] may affect both [x] and [y].",
        "model": {"question": "Original. A scatter diagram shows ice-cream sales and sunburn cases on 20 days, with strong positive correlation. Make two comments.", "answer": "1. There is positive correlation: on days with more ice-cream sales there tend to be more sunburn cases. 2. This does not mean ice cream causes sunburn: a third factor, sunny hot weather, increases both."},
        "statement_ids": ["stat-correlation-describe", "stat-correlation-reason", "stat-causation", "stat-outliers"],
    },
    "measures-and-diagrams": {
        "title": "Averages, spread and choice of diagram",
        "what_is_marked": "B1 for the specific statistical reason: which value distorts the mean, why grouped values are estimates (actual values within classes unknown), what a diagram can or cannot show for this data type.",
        "premises": ["The mean uses every value, so one extreme value moves it; the median depends only on the middle position.", "A grouped mean uses midpoints, which equal the true class means only if values are spread symmetrically within each class: unknown, hence an estimate."],
        "frame": "[Measure/diagram] because [this data has: an extreme value in class ... / unknown values within classes / categorical values], so [consequence].",
        "model": {"question": "Original. Ten house prices (£k): 180, 185, 190, 195, 200, 205, 210, 215, 220, 1,500. Explain why the median is a better average here than the mean.", "answer": "The £1,500k house is an extreme value: it raises the mean to £330k, above nine of the ten prices, while the median (£202.5k) is unaffected by it and is typical of the data."},
        "statement_ids": ["stat-median-outlier", "stat-grouped-estimate", "stat-choosing-diagram", "stat-spread-reasoning"],
    },
    "interpret-model-or-result": {
        "title": "Interpret a parameter or result in context",
        "what_is_marked": "B1/E1 for saying what the number means in the situation (initial value, long-term value, rate, a position or time), sometimes after an M1 for computing it.",
        "premises": ["In y = a + be^(−kt) with k > 0, e^(−kt) → 0 as t → ∞, so y → a: a is the long-term value.", "At t = 0, e^0 = 1, so a coefficient multiplying e^(kt) is the initial value."],
        "frame": "[Number] is the [initial value / long-term value / rate per unit] of [quantity in context with units], because [what happens to the formula at t = 0 or as t grows].",
        "model": {"question": "Original. The temperature of a cooling cup of tea is T = 20 + 65e^(−0.05t) °C after t minutes. Explain what the 20 represents.", "answer": "As t increases, e^(−0.05t) → 0, so T → 20: 20 °C is the temperature the tea approaches in the long term, the temperature of the room."},
        "statement_ids": ["int-initial-value", "int-long-term-value", "int-rate-proportional", "int-tangent", "mech-instantaneous-rest", "mech-max-velocity", "mech-max-displacement"],
    },
    "evaluate-or-refine-model": {
        "title": "Evaluate, criticise or refine a model",
        "what_is_marked": "One B1 per precise point: a specific assumption that fails (and its effect), a comparison of the model's prediction with data, or a specific change to the mathematics. Lists with a wrong item are penalised.",
        "premises": ["A model is judged by comparing its predictions with reality; it fails where an assumption it makes is false.", "A refinement changes the model (the equation, a force, a parameter), not the physical situation (P2 June 2019 11(f) misconception: improving the model means changing the situation)."],
        "frame": "Criticise: the model assumes [assumption], but in reality [fact], so [prediction too big/small].  Test: the model predicts [value]; the data give [value]; [close → supports / far → does not].  Refine: [include specific force / let parameter vary / multiply by constant k > 1].",
        "model": {"question": "Original. A stone is projected vertically upwards; a model with no air resistance predicts it reaches 12 m but it reaches 10.5 m. Give one refinement.", "answer": "Include air resistance acting against the motion (for example a resistance proportional to the speed). On the way up it adds to the deceleration caused by gravity, so the refined model predicts a maximum height below 12 m, closer to the observed 10.5 m."},
        "statement_ids": ["mod-refinement-factor", "mod-constant-g", "mod-domain", "mod-criticise", "mod-refine", "mod-test-against-data", "mod-inextensible", "mod-smooth-pulley"],
    },
    "mathematical-justification": {
        "title": "Explain with a mathematical fact",
        "what_is_marked": "B1/A1 for the deciding fact with its value or sign: 'd²y/dx² = 24 > 0 at x = ½, so minimum'; 'the gradient curve never meets the x-axis, so dy/dx ≠ 0'; 'the curves meet once, so one root'.",
        "premises": ["An explanation must name the property that DECIDES the answer; a vague feature could describe many graphs (trap 'name-the-feature')."],
        "frame": "[Quantity] = [value or expression] which is [> 0 / < 0 / = 0 / never zero] [for all x / at x = ...], so [conclusion].",
        "model": {"question": "Original. y = x³ + 3x has d²y/dx² = 6x and dy/dx = 3x² + 3. Explain why the curve has no stationary points.", "answer": "dy/dx = 3x² + 3 ≥ 3 > 0 for all x, because x² ≥ 0. So dy/dx is never zero and the curve has no stationary points."},
        "statement_ids": ["proof-nature-stationary", "mech-first-law", "mech-equilibrium"],
    },
    "state-a-result": {
        "title": "State a result (no working needed)",
        "what_is_marked": "B1 for each element of the exact object asked: both coordinates, each inequality, the connective symbol, the plotted variables.",
        "premises": ["'State' requires neither working nor justification (spec 2d): the marks are only for the correct object, complete."],
        "frame": "Write exactly the object asked for, completely, in the requested notation.",
        "model": {"question": "Original. State the coordinates of the minimum point of y = 3(x + 2)² − 7.", "answer": "(−2, −7)."},
        "statement_ids": ["proof-connectives", "int-log-graphs"],
    },
    "describe-transformation": {
        "title": "Describe a transformation fully",
        "what_is_marked": "B1 for the type (stretch, translation, reflection) and B1 for its details (scale factor and direction 'parallel to the y-axis'; vector; mirror line). One single transformation only.",
        "premises": ["y = af(x) multiplies every y-value by a: a stretch parallel to the y-axis, scale factor a.", "y = f(x − p) + q moves every point p right and q up: translation by vector (p, q)."],
        "frame": "Stretch, scale factor [k], parallel to the [x/y]-axis.  /  Translation by vector ([a], [b]).  /  Reflection in the [x-axis / y-axis].",
        "model": {"question": "Original. Describe fully the single transformation that maps y = x² onto y = x² − 4x + 7.", "answer": "x² − 4x + 7 = (x − 2)² + 3, so it is a translation by the vector (2, 3)."},
        "statement_ids": ["int-stretch", "int-translation-reflection"],
    },
}


def explain():
    covered = {}
    for st, lst in ASSIGN.items():
        for s in lst:
            covered[s] = st
    target = [p for p in PARTS if p["type"] in ("explain", "interpret", "model-evaluate", "state")]
    missing = [f"{p['_paper']}/{p['_slug']}/{p['q']}" for p in target if f"{p['_paper']}/{p['_slug']}/{p['q']}" not in covered]
    extra = [s for s in covered if tuple([int(s.split('/')[0])] + s.split('/', 2)[1:]) not in {(p['_paper'], p['_slug'], p['q']) for p in target}]
    assert not missing, missing
    assert not extra, extra
    subtypes = []
    for st, lst in ASSIGN.items():
        info = dict(SUB[st])
        refused = []
        for sid in info.pop("statement_ids"):
            for x in STATEMENTS[sid]["refused"]:
                refused.append({"refused": x["t"], "why": x["why"], "statement": sid})
        scheme_rejects = []
        parts = []
        for s in lst:
            ref = r(s)
            p = PART[key_of(ref)]
            for x in p["guidance"].get("reject", []):
                scheme_rejects.append({"refused": x, "ref": ref})
            parts.append({
                "ref": ref, "type": p["type"], "marks": p["marks"], "command_word": p["command_word"],
                "task": p["context"], "scheme_marks": mp_list(p),
                "scheme_allows": p["guidance"].get("allow", []), "scheme_refuses": p["guidance"].get("reject", []),
                "scheme_notes": p["guidance"].get("notes", []), "pitfalls": p["pitfalls"], "answer": p["answer"],
                "examiners_report": exam_note(key_of(ref)),
            })
        info.update({"id": st, "n_parts": len(lst), "marks": sum(PART[key_of(r(s))]["marks"] for s in lst),
                     "refused_wordings": refused, "refused_in_schemes": scheme_rejects, "parts": parts})
        subtypes.append(info)
    return {
        "scope": f"Every part in the 19 papers typed explain, interpret, model-evaluate or state: {len(target)} parts, {sum(p['marks'] for p in target)} marks. Each is assigned to one of {len(ASSIGN)} sub-types below, with its scheme marks, what the scheme accepts and refuses, and the examiners' comment where one exists.",
        "premises": [
            "P1 (convention, spec 2d): 'explain', 'comment', 'suggest' have their ordinary English meaning; the scheme decides what idea earns the mark.",
            "P2 (fact from the schemes): each mark is for ONE specific idea (B1 or E1), usually required 'in context'.",
            "P3 (examiners' reports): answers without context get no credit when context is asked (P1 June 2023 overview); generic statements that would fit any question are refused; extra wrong points cancel right ones.",
        ],
        "method": [
            {"n": 1, "do": "Count the marks: 1 mark = one precise point; 2 marks = two distinct points, or a decision plus its reason.", "evidence": "P1 June 2025 10(c) ER: 'too brief or generic for a two-mark explanation'; trap 'two-distinct-comments'."},
            {"n": 2, "do": "If the question asks whether you agree, whether a model is valid, or which option: start with the decision (Yes / No / the named LA).", "evidence": "Trap 'commit-judgement' (4 parts): no clear yes/no lost B1; P1 June 2024 13(c) ER."},
            {"n": 3, "do": "Name the context: the people, objects, variables and units in the question, not 'x', 'the data' or 'the variables'.", "evidence": "P1 June 2022 8(a) ER; trap 'scatter-context', 'binomial-conditions-context' (8 parts)."},
            {"n": 4, "do": "Give the specific deciding fact: a figure from the data, a sign or value, a named assumption, a named group.", "evidence": "Traps 'name-the-feature', 'lds-specific', 'sampling-specific'."},
            {"n": 5, "do": "Link fact to conclusion with 'so' or 'because'.", "evidence": "E marks reward the deduction (trap 'explicit-comparison')."},
            {"n": 6, "do": "Write one point per mark. Do not add a list of extra reasons: a wrong extra can cost the mark.", "evidence": "Trap 'no-extra-answers' (3 parts); P2 June 2024 10(d) refused 'a correct answer plus an incorrect extra' (statements mod-inextensible)."},
            {"n": 7, "do": "Use 'proportion' for shares and 'number' for counts, matching the table.", "evidence": "Trap 'proportion-vs-number' (8 parts)."},
        ],
        "subtypes": subtypes,
        "reasoning_problem": {
            "question": "'Explain why a binomial model may not be suitable for the number of students in a class of 30 who are left-handed, if the class contains three pairs of identical twins.' Write a 1-mark answer and say which condition you used.",
            "answer": "Whether one twin is left-handed may not be independent of whether the other twin is (handedness may run in families), so the trials (students) are not independent. Condition: independence of trials, in context.",
        },
    }
