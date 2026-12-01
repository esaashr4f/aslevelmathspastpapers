from common import *


def item(check, traps, why):
    ev = [trap_count(t) for t in traps]
    return {"check": check, "why": why, "protected_marks_in": ev,
            "parts_total": sum(e["parts"] for e in ev),
            "refs": [x for t in traps for x in trap_refs(t)][:12]}


def end_of_part_check():
    general = [
        item("Command word and DR re-read: is every step the scheme needs on the page (DR / Determine / Show that)?", ["dr-answer-only", "determine", "dr-key-line", "dr-analytic-method"], "Without visible method these parts score 0 or a special case."),
        item("Last line of the question re-read: does my final line answer exactly that quantity, in that form (term vs coefficient, y = ..., both coordinates, vector vs magnitude, set notation)?", ["requested-form", "coordinates-paired", "y-equals", "vector-form", "back-substitute"], "The final A1 is for the asked-for object."),
        item("Exact or rounded as asked? Exact: surds/fractions/ln. Decimal: 3 s.f. or the stated accuracy, rounded not truncated, from unrounded working.", ["exact-when-asked", "three-sf", "stated-precision", "truncation", "premature-rounding", "surd-form", "exact-log-form"], "cao/awrt marks have no follow-through."),
        item("All solutions found, every impossible one rejected with a reason in words, no extras in the interval.", ["reject-invalid-root", "extra-solutions", "missing-solutions", "second-value", "compound-angle-range"], "The largest single cluster of lost final marks."),
        item("Conclusion sentence written where a decision, proof, comparison or show-that is involved.", ["proof-conclusion", "explicit-comparison", "factor-theorem-conclusion", "commit-judgement"], "E1 and final A1 marks sit on it."),
        item("Units, g = 9.8, + c, correct notation (no calculator syntax).", ["units-when-asked", "g-value", "plus-c", "integral-sign-left"], "Each is a final-mark condition in its schemes."),
        item("One quick independent check: substitute back, re-enter on the calculator, estimate the size.", ["misread", "cao-no-ft"], "P1 June 2022 ER: repeat calculator short-cuts as a check."),
        item("Only one final answer left uncrossed; abandoned work struck through neatly.", ["no-extra-answers"], "Instruction g: the last attempt is marked; hedged extra answers cancel."),
    ]
    per_type = {
        "calculate / find a value": [
            item("Method line visible even for 'Find' (insurance).", ["answer-only-gamble", "prob-working"], "Wrong bare answers score 0."),
            item("Probability: every case and both orders; without replacement reduces the denominator.", ["prob-working"], "Missing cases are the main incomplete-solution group in Paper 1."),
            item("Area: split at roots; magnitudes added.", ["area-below-axis"], "One integral across a root scores M0."),
            item("Mechanics: N2L per body with its own mass; new acceleration after a string breaks; distance split at v = 0.", ["n2l-right-body", "new-phase-acceleration", "total-distance", "multi-phase"], "Setup marks are starred, so whole chains depend on them."),
        ],
        "solve": [
            item("Interval rewritten for 2x/3x; all values listed before dividing.", ["compound-angle-range", "second-value"], "Missed solutions lose the final A1."),
            item("Never divided by a function that can be zero (factorise instead).", ["missing-solutions"], "Dividing by sin x loses sin x = 0."),
            item("Inequalities: one interval written as a < x < b; two regions with 'or' or ∪; correct strictness.", ["or-and", "set-notation", "boundary-condition"], "Form of the solution set is marked."),
        ],
        "find-expression / find-equation": [
            item("+ c on indefinite integrals; y = on equations; requested form (ax + by + c = 0 with integers, r² on the right).", ["plus-c", "y-equals", "line-integer-form", "circle-equation"], "Final A1 is for the form."),
            item("Binomial: bracket the whole term including sign; term vs coefficient.", ["binomial-order-sign"], "P1 June 2022 1: −720x³ cao."),
            item("First principles: f(x + h) − f(x) over h, simplified, 'lim h → 0'.", ["fp-method", "fp-limit"], "Using the power rule scores 0."),
        ],
        "show-that": [
            item("Line before the printed result present; result written exactly; 'as required'.", ["ag-line-before"], "25 parts in 10 sessions."),
            item("No sign fudged; every inequality reversal stated; both roots shown if solved by calculator.", ["ag-inequality-sign", "ag-by-calculator", "ag-sign-reasoning"], "AG mark lost even though the final line matches."),
            item("Every condition verified if verifying.", ["verify-every-condition"], "Partial checks are incomplete."),
        ],
        "prove": [
            item("General variables defined; all cases; reason the form proves it; conclusion.", ["examples-not-proof", "integer-justified", "proof-conclusion"], "E1 depends on all of these."),
            item("Counter-example calculated and 'so the statement is false'.", ["counter-example"], "B1/E1."),
            item("Collinear: scalar multiple AND common point.", ["collinear"], "A1/E1."),
        ],
        "explain / interpret / state / model-evaluate": [
            item("Decision first (Yes/No); context named; one specific point per mark; no extra wrong points.", ["commit-judgement", "lds-specific", "no-extra-answers", "two-distinct-comments"], "B1 per precise point."),
            item("Binomial conditions in context, about events (independence of outcomes) or constant probability.", ["binomial-conditions-context"], "B1 (8 parts)."),
            item("Number vs proportion matched to the table and purpose.", ["proportion-vs-number"], "B1 per comment (8 parts)."),
            item("Refinement changes the model (a force, a parameter), one precise point.", ["refine-model"], "B1."),
        ],
        "hypothesis-test": [
            item("H₀: p = ..., H₁ with the right tail, p defined as a population proportion in context.", ["ht-define-p", "ht-parameter", "ht-tails"], "Both B1s."),
            item("Tail probability P(X ≥ x) = 1 − P(X ≤ x − 1) (not P(X = x)); halved level for two tails.", ["ht-point-probability", "ht-off-by-one", "ht-two-tail-compare"], "A1s for probability and comparison."),
            item("Decision about H₀; conclusion non-definite, in context ('evidence to suggest').", ["ht-reject-h1", "ht-definite", "ht-context"], "Final M1 A1."),
        ],
        "sketch": [
            item("Correct shape/orientation; intercepts labelled with values; asymptotes approached not crossed; repeated roots touch.", ["sketch-asymptotes", "sketch-intercepts"], "B marks per feature."),
            item("v-t graphs: key values marked; gradients consistent with the story.", ["vt-labels"], "B1."),
        ],
        "data-read / graphs": [
            item("Values read from YOUR drawn line within tolerance; the line drawn if the method requires it.", ["graph-line", "graph-tolerance", "log-linear"], "M1 A1 for using the line."),
        ],
    }
    ranking = sorted(general, key=lambda x: -x["parts_total"])
    return {
        "how_justified": "Each check lists the near-miss traps (data/nearmiss-guide.json) it guards against, with the number of real exam parts in which that trap cost marks ('parts') and the number of sessions it appeared in. 'parts_total' sums them, so a higher number means the check protected marks more often in the 19 papers.",
        "general": general,
        "general_ranked_by_parts_protected": [{"check": x["check"], "parts_total": x["parts_total"]} for x in ranking],
        "per_type": per_type,
        "sixty_second_version": [
            "1. Command word: did I show what it requires?",
            "2. Last line of the question vs my last line: same object, same form?",
            "3. Exact or 3 s.f.?",
            "4. All solutions, rejections with reasons, no extras?",
            "5. Conclusion sentence?",
            "6. Units / g = 9.8 / + c / notation?",
            "7. One check by a different route.",
        ],
    }
