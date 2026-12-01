
# Lessons 13-16
def ev(p, s, q): return {"paper": p, "slug": s, "q": q}
L = []

L.append({
"id": "stats-chain",
"title": "The hypothesis-test chain: model → hypotheses → tail → compare → conclude",
"organising_idea": "A binomial hypothesis test asks one question: if the claimed proportion p₀ were true, how surprising is a result at least as extreme as the one observed? The chain never changes: define p and state H₀ and H₁; model X ~ B(n, p₀); find the tail probability in the direction of H₁ (never P(X = x)); compare it with the significance level (halved for a two-tailed test); decide about H₀; conclude in context without claiming certainty.",
"spot": [
 "'Test, at the 5% significance level, whether the proportion has increased / decreased / changed.'",
 "'Find the critical region' or 'rejection region' for a given n, p₀ and level.",
 "'State one assumption (or condition) needed for X to be modelled by a binomial distribution, in context.'",
 "'Explain why comparing P(X = 50) with 0.05 is incorrect.'",
 "'Explain whether sampling on a Saturday / without replacement affects the validity.'",
 "A binomial inside a binomial: 'the probability that this happens in at least 4 of 6 weeks' (P1 jun2018 11(iii))."
],
"why_it_works": [
 "Concrete case: a firm claims 15% of components are faulty. A new process gives 2 faulty in a sample of 40. If the rate were still 15%, we would expect about 6. Is 2 surprisingly low? Under B(40, 0.15), P(X ≤ 2) = 0.0486: a result this low or lower happens less than 5% of the time if nothing changed. So at the 5% level this is evidence of a decrease.",
 "Premise 1 (definition): X ~ B(n, p) counts successes in n trials when there are a fixed number of trials, two outcomes, a constant probability p of success, and independent trials. The last two are the ones you must argue in context.",
 "Premise 2 (established result, in the formulae booklet): P(X = r) = ⁿCᵣ pʳ(1 − p)ⁿ⁻ʳ. The calculator's cumulative function gives P(X ≤ r).",
 "Premise 3 (convention): H₀ states a single value, p = p₀, because only a single value gives a definite distribution to calculate with. H₁ is the alternative you are looking for evidence of, and its direction (>, < or ≠) comes from the wording, decided before looking at the data.",
 "Why a tail, not one value: with many possible outcomes every single outcome can be unlikely (even the most likely value, X = 6, has probability only 0.174 here). Evidence is measured by 'this result or anything more extreme in the direction of H₁', which is the tail probability, called the p-value.",
 "Premise 4 (convention): the significance level α is fixed in advance. If the p-value ≤ α, reject H₀. In a two-tailed test the extreme results are split between both ends, so each tail is compared with α/2.",
 "Logic of the conclusion: rejecting H₀ means 'there is sufficient evidence to suggest …'; not rejecting means 'there is insufficient evidence to suggest …'. A test never proves H₀ or H₁: a small p-value can happen by chance (with probability at most α when H₀ is true).",
 "Critical region: the set of values of X whose tail probability is at most α. Its boundary is found by comparing two neighbouring cumulative probabilities, one each side of α.",
 "Provenance: R. A. Fisher (1925) popularised p-values and the 5% level; Neyman and Pearson (1933) added the formal H₀/H₁ framework with fixed α. The AS procedure blends the two.",
 "⚠ 'Significant' does not mean 'important', and with a discrete distribution the actual probability of wrongly rejecting H₀ is usually below α (here a critical region X ≤ 2 has probability 0.0486)."
],
"method": [
 {"step": 1, "do": "Define p in words as a population proportion: 'p is the proportion of all … that …'.", "why": "Undefined p loses the second B1 in nine sessions (B1B0); hypotheses in words or 'H₀ = 0.08' are refused."},
 {"step": 2, "do": "Write H₀: p = p₀ and H₁: p < p₀, p > p₀ or p ≠ p₀ according to the wording.", "why": "A two-tailed H₁ for a one-tailed question loses B1 (P1 jun2018 12, P1 jun2024 13(b)); the reverse in P1 jun2026 11(b)(i)."},
 {"step": 3, "do": "State the distribution under H₀: X ~ B(n, p₀), with X defined, and the observed value.", "why": "M1 for the distribution and observed value; B(450, 0.1) instead of B(450, 0.097) lost it (P1 jun2019 11(b))."},
 {"step": 4, "do": "Calculate the tail: P(X ≤ x) for '<', P(X ≥ x) = 1 − P(X ≤ x − 1) for '>'. Give 3 s.f. or 4 d.p.", "why": "P(X = x) and the wrong tail (P(X ≥ 19) or 1 − P(X ≤ 18)) are the commonest errors (P1 jun2022 9(b))."},
 {"step": 5, "do": "Compare explicitly: '0.0486 < 0.05' (or with α/2 for two tails).", "why": "An A1 for the explicit comparison; no comparison was a listed error."},
 {"step": 6, "do": "Decide: 'Reject H₀' or 'Do not reject H₀'.", "why": "M1 for the decision; 'reject H₁' was refused from 2024 to 2026."},
 {"step": 7, "do": "Conclude in context, naming the proportion, without certainty: 'There is sufficient evidence at the 5% level to suggest that the proportion of … has decreased.'", "why": "Definite conclusions ('proves', 'has increased', 'is not greater') lose the last A1 in nine sessions."}
],
"worked": [
 {"question": "A manufacturer claims that 15% of its components are faulty. After a change to the process, a random sample of 40 components contains 2 faulty components. Test, at the 5% significance level, whether the proportion of faulty components has decreased. [7]",
  "lines": [
   {"text": "H₀: p = 0.15, where p is the proportion of all components made by the new process that are faulty", "mark": "B1", "why": "Null hypothesis with p defined as a population proportion."},
   {"text": "H₁: p < 0.15", "mark": "B1", "why": "'Decreased' means a one-tailed test, lower tail."},
   {"text": "Under H₀, X ~ B(40, 0.15), where X is the number of faulty components in the sample; observed X = 2", "mark": "M1", "why": "The model that H₀ gives."},
   {"text": "P(X ≤ 2) = 0.0486", "mark": "A1", "why": "Lower-tail cumulative probability, not P(X = 2) = 0.0365."},
   {"text": "0.0486 < 0.05", "mark": "A1", "why": "Explicit comparison with the significance level."},
   {"text": "Reject H₀", "mark": "M1", "why": "The decision follows from the comparison."},
   {"text": "There is sufficient evidence at the 5% level to suggest that the proportion of faulty components has decreased", "mark": "A1", "why": "In context, names the proportion, not definite."}
  ],
  "answer": "P(X ≤ 2) = 0.0486 < 0.05: reject H₀; evidence that the proportion has decreased"},
 {"question": "It is believed that 40% of voters support a policy. A random sample of 25 voters is taken to test this, using a two-tailed test at the 10% level. (a) Find the critical region. [5] (b) In the sample, 14 voters support the policy. Carry out the test. [2]",
  "lines": [
   {"text": "H₀: p = 0.4, H₁: p ≠ 0.4, where p is the proportion of all voters who support the policy", "mark": "B1", "why": "Two-tailed because the question does not give a direction."},
   {"text": "X ~ B(25, 0.4); each tail must have probability at most 0.05", "mark": "M1", "why": "Split the 10% equally between the two tails."},
   {"text": "P(X ≤ 5) = 0.0294 ≤ 0.05 and P(X ≤ 6) = 0.0736 > 0.05, so the lower region is X ≤ 5", "mark": "A1", "why": "Both boundary probabilities shown, one each side of 0.05."},
   {"text": "P(X ≥ 15) = 0.0344 ≤ 0.05 and P(X ≥ 14) = 0.0778 > 0.05, so the upper region is X ≥ 15", "mark": "A1", "why": "Upper tail: P(X ≥ 15) = 1 − P(X ≤ 14)."},
   {"text": "Critical region: X ≤ 5 or X ≥ 15", "mark": "A1", "why": "Both parts of the region."},
   {"text": "14 is not in the critical region, so do not reject H₀", "mark": "M1", "why": "Compare the observed value with the region."},
   {"text": "There is insufficient evidence at the 10% level to suggest that the proportion of voters supporting the policy differs from 0.4", "mark": "A1", "why": "Non-definite, in context; 'differs' because the test is two-tailed."}
  ],
  "answer": "X ≤ 5 or X ≥ 15; do not reject H₀"}
],
"variations": [
 "Full one-tailed test, upper tail (P1 jun2019 11(b), P1 jun2022 9(b), P1 jun2023 11(b), P1 jun2025 12(b), P1 specimen 12(a)) or lower tail (P1 jun2018 12, P1 nov2020 10(a), P1 jun2024 13(b)).",
 "Two-tailed test compared with α/2 (P1 jun2026 11(b)(i)).",
 "Hypotheses only (P1 nov2021 12(b), P1 jun2025 12(a)); critical region with both boundary probabilities (P1 nov2021 12(c)).",
 "Explain why P(X = 50) is the wrong probability (P1 jun2023 11(a)).",
 "Binomial conditions in context, or criticism of the sample (P1 jun2018 11(i), P1 jun2019 11(a), P1 jun2022 9(c), P1 jun2023 11(c)(ii), P1 jun2024 13(c), P1 jun2025 12(c), P1 jun2026 11(b)(ii), P1 nov2020 10(b), P1 specimen 12(b)).",
 "Binomial probabilities and a binomial of binomials (P1 jun2018 11(ii),(iii), P1 jun2026 11(a)); the link with the binomial expansion (P1 jun2024 4(b)(ii), P1 specimen 10(c))."
],
"traps": [
 {"wrong": "Not defining p, writing hypotheses in words, or 'H₀ = 0.08'.", "right": "'H₀: p = 0.08, H₁: p > 0.08, where p is the proportion of all shoppers who …'.", "evidence": ev(1, "jun2022", "9(b)")},
 {"wrong": "Using P(X = 36) as the test probability.", "right": "Use the tail in the direction of H₁: P(X ≤ 36) = 0.0139.", "evidence": ev(1, "jun2018", "12")},
 {"wrong": "Finding P(X ≥ 50) as 1 − P(X ≤ 50), or using P(X > 50).", "right": "P(X ≥ 50) = 1 − P(X ≤ 49) = 0.0859.", "evidence": ev(1, "jun2023", "11(b)")},
 {"wrong": "A definite conclusion: 'the proportion has not increased' or 'this proves the claim'.", "right": "'There is insufficient evidence to suggest that the proportion has increased.'", "evidence": ev(1, "jun2019", "11(b)")},
 {"wrong": "Comparing a two-tailed p-value with 0.05.", "right": "Compare with 0.025: 0.0308 > 0.025, so do not reject H₀.", "evidence": ev(1, "jun2026", "11(b)(i)")},
 {"wrong": "Writing 'reject H₁' or referring to the number rather than the proportion.", "right": "Decide about H₀ only ('do not reject H₀') and conclude about the proportion.", "evidence": ev(1, "jun2025", "12(b)")},
 {"wrong": "'The probability of side effects is independent' as a binomial condition.", "right": "'Each patient has the same probability of side effects' or 'patients have side effects independently of each other' — in context.", "evidence": ev(1, "jun2019", "11(a)")},
 {"wrong": "Giving only one probability when finding a critical region.", "right": "Show both: P(X ≤ 3) = 0.0238 ≤ 0.05 and P(X ≤ 4) = 0.0643 > 0.05.", "evidence": ev(1, "nov2021", "12(c)")}
],
"exam_technique": [
 "The full test usually scores B1 B1 M1 A1 A1 M1 A1 (seven marks): two hypotheses, distribution, probability, comparison, decision, conclusion. Write each as its own line.",
 "Probabilities to at least 3 s.f.; P1 jun2024 13(b) criticised probabilities given to 1 s.f.",
 "Use 'evidence to suggest'. Never 'proves', 'shows that', 'accept H₀' or 'reject H₁' (the 2019 and 2022 schemes tolerated 'reject H₁'; 2024–2026 refused it).",
 "Conditions and criticisms must be in context (the kingfisher, the patients, the shoppers); generic 'two outcomes' or 'fixed n' earns nothing because those are not in doubt.",
 "In a one-mark validity question, commit to an answer ('Yes, because …' or 'No, because …'), as the P1 jun2026 11(b)(ii) and P1 jun2024 13(c) schemes required."
],
"reasoning_checks": [
 {"question": "In the first worked example 2 faulty components gave a p-value of 0.0486. What happens if 3 had been faulty, and what does that say about the 5% line?", "answer": "P(X ≤ 3) = 0.130 > 0.05, so H₀ would not be rejected. One extra faulty item flips the decision: the significance level is a cut-off chosen in advance, not a measure of how important the change is."},
 {"question": "Why is P(X = 2) = 0.0365 not a sensible measure of evidence in that example?", "answer": "Every single value has a small probability when there are 41 possible outcomes; even the most likely value, 6, has probability only 0.174. A small point probability does not make a result surprising. Evidence against H₀ is the probability of a result at least as extreme, the tail."},
 {"question": "A two-tailed test at 5% has observed P(X ≤ 6) = 0.0308. A one-tailed test at 5% with the same data would reject H₀. Explain why the two tests disagree.", "answer": "In the two-tailed test the 5% is split between the two ends, so the lower tail is compared with 0.025, and 0.0308 > 0.025. The one-tailed test puts all 5% in the lower tail, and 0.0308 < 0.05. Choosing the tail after seeing the data would be cheating, which is why H₁ comes from the wording."}
]
})

L.append({
"id": "vectors-geometry",
"title": "Vectors and geometry: routes, scalar multiples and lengths",
"organising_idea": "The vector from one point to another is 'end minus start': AB = b − a. Any route through a diagram is a sum of known vectors. Two vectors are parallel exactly when one is a scalar multiple of the other, and three points are collinear when two of these vectors are parallel and share a point. Lengths and directions come from Pythagoras and trigonometry on the components.",
"spot": [
 "'Express AC (or OP) in terms of a and c.'",
 "'Show that B lies on AC', 'show that A, B and C are collinear', 'find the ratio AB : BC'.",
 "Midpoints, points dividing a line in a ratio, parallelograms and trapeziums.",
 "'Find the exact magnitude', 'find the angle with the positive x-axis', 'find the direction'.",
 "An unknown k inside a vector with a given magnitude (a quadratic in k).",
 "'Perpendicular to OP' in two dimensions."
],
"why_it_works": [
 "Concrete case: A(1, 2) and B(4, 6). To get from A to B you go 3 across and 4 up: AB = 3i + 4j, which is (4i + 6j) − (i + 2j) = b − a. Its length is √(3² + 4²) = 5.",
 "Premise 1 (definition): a vector has a size and a direction. The position vector of A is a = OA. Vector addition means 'follow one, then the other' (the triangle law), so AB = AO + OB = −a + b = b − a.",
 "Premise 2 (definition): the scalar multiple kv has the same direction as v (k > 0) or the opposite direction (k < 0) and |k| times its length. So two vectors are parallel exactly when one is a scalar multiple of the other.",
 "Step: if AX = kAC, the lines AX and AC are parallel and both pass through A, so they are the same line: A, X, C are collinear. Without the common point, parallel vectors only show parallel lines, which could be different lines.",
 "Step: if AX = (2/3)AC then X is two thirds of the way from A to C, so AX : XC = 2 : 1.",
 "Premise 3 (established result): |xi + yj| = √(x² + y²), by Pythagoras on the components. The direction is the angle θ with the positive x-axis, where tan θ = y/x, checked against a sketch for the quadrant.",
 "Premise 4 (established result): in two dimensions (a, b) is perpendicular to (−b, a), because their gradients b/a and −a/b multiply to −1.",
 "Premise 5 (established result): if a and c are not parallel, pa + qc = ra + sc only when p = r and q = s. This is what lets you compare coefficients of a and c.",
 "Provenance: Hamilton (1843) and Grassmann (1844) created vector algebra; Gibbs and Heaviside (1880s) gave the notation physicists and this course use.",
 "⚠ H230 AS uses two-dimensional vectors only (i and j). Three dimensions and the scalar product are A level."
],
"method": [
 {"step": 1, "do": "Sketch the diagram and mark the known vectors (a, c) with arrows.", "why": "Most errors are wrong routes or signs (b − c instead of c − b: P2 specimen 4(a))."},
 {"step": 2, "do": "Write each required vector as a route: end minus start, or a chain of known steps.", "why": "'AD = a + d' was a listed error (P2 jun2019 5(b))."},
 {"step": 3, "do": "Simplify and collect the a terms and the c terms.", "why": "Show the expansion before a given answer (P1 jun2025 7(a))."},
 {"step": 4, "do": "For collinearity or a ratio: show one vector is k times the other, name the common point, and write the conclusion sentence.", "why": "'Stating collinear without the scalar multiple' and gradient arguments without the shared point lost marks (P1 jun2025 7(b), P1 jun2023 2(a)(i))."},
 {"step": 5, "do": "For lengths, √(x² + y²) of the right vector; for directions, tan⁻¹ with a sketch, stating the reference direction.", "why": "Using |OA| instead of |AB|, and directions without a reference, were the losses (P1 jun2024 2(b), P1 jun2023 2(b))."},
 {"step": 6, "do": "With an unknown in a magnitude condition, square both sides first, then solve the quadratic.", "why": "Setting the vector equal to √20 without squaring, or leaving i and j in the equation, were refused (P1 jun2026 4(b)(iii))."}
],
"worked": [
 {"question": "OABC is a parallelogram with OA = a and OC = c. M is the midpoint of BC, and X is the point on OM with OX = (2/3)OM. Show that X lies on AC, and find the ratio AX : XC. [6]",
  "lines": [
   {"text": "OM = OC + CM = c + ½a", "mark": "M1", "why": "CB = OA = a because opposite sides of a parallelogram are equal vectors, so CM = ½a."},
   {"text": "OX = (2/3)(c + ½a) = (1/3)a + (2/3)c", "mark": "A1", "why": "Scale the route."},
   {"text": "AX = OX − OA = −(2/3)a + (2/3)c = (2/3)(c − a)", "mark": "M1", "why": "End minus start."},
   {"text": "AC = c − a, so AX = (2/3)AC", "mark": "A1", "why": "A scalar multiple."},
   {"text": "AX is a scalar multiple of AC and they share the point A, so A, X and C are collinear: X lies on AC", "mark": "E1", "why": "The conclusion needs both the multiple and the common point."},
   {"text": "AX : XC = 2 : 1", "mark": "B1", "why": "X is two thirds of the way from A to C."}
  ],
  "answer": "X lies on AC; AX : XC = 2 : 1"},
 {"question": "Points A and B have coordinates (1, 2) and (4, 6). (a) Find |AB| and the angle AB makes with the positive x-direction. [3] (b) Point P has position vector (2 + 3k)i + (1 + 4k)j. Find the values of k for which |OP| = 5√2. [4]",
  "lines": [
   {"text": "AB = b − a = 3i + 4j", "mark": "B1", "why": "End minus start."},
   {"text": "|AB| = √(3² + 4²) = 5", "mark": "B1", "why": "Pythagoras on the components."},
   {"text": "Angle = tan⁻¹(4/3) = 53.1° above the positive x-direction", "mark": "B1", "why": "Both components positive, so the first quadrant; state the reference direction."},
   {"text": "(2 + 3k)² + (1 + 4k)² = (5√2)² = 50", "mark": "M1", "why": "Square both sides; no i or j in the equation."},
   {"text": "4 + 12k + 9k² + 1 + 8k + 16k² = 50, so 25k² + 20k − 45 = 0", "mark": "M1", "why": "Expand both brackets."},
   {"text": "5k² + 4k − 9 = 0, so (5k + 9)(k − 1) = 0", "mark": "A1", "why": "Divide by 5 and factorise."},
   {"text": "k = 1 or k = −9/5", "mark": "A1", "why": "Both values are valid: each gives a point at distance 5√2 from O."}
  ],
  "answer": "|AB| = 5, 53.1°; k = 1 or k = −9/5"}
],
"variations": [
 "Express vectors in a parallelogram and prove a geometrical fact (P1 jun2018 7, P1 jun2025 7).",
 "Collinearity and ratios with coordinates (P1 jun2023 2(a), P1 jun2026 4(a), P1 nov2020 2(a)).",
 "Magnitude, exact length and direction (P1 jun2024 2, P1 jun2023 2(b), P2 specimen 4(b)).",
 "Perpendicular vectors and two possible positions (P1 jun2023 2(c), P1 nov2020 2(b)).",
 "Unknown in a magnitude condition: a quadratic (P2 jun2019 5(b), P1 jun2026 4(b)(iii), P1 nov2021 4(b) with a 'parallel to the y-axis' condition).",
 "Choosing which sides are parallel in a quadrilateral (P2 jun2019 5(c)); a parallelogram's fourth vertex (P2 specimen 4(a)).",
 "Vectors with the cosine rule for an angle (P2 jun2022 7(a)).",
 "In mechanics, forces as vectors (resultant, equilibrium, F = ma in i, j form) use the same component rules."
],
"traps": [
 {"wrong": "Arguing 'AB + BC = AC, so B lies on AC'.", "right": "That equation holds for every point B (triangle law). Show BC = 2AB and that B is common to both.", "evidence": ev(1, "jun2023", "2(a)(i)")},
 {"wrong": "Stating Q lies on AC without the scalar multiple.", "right": "AQ = −¼a + ¼c = ¼AC, with A common, so Q lies on AC.", "evidence": ev(1, "jun2025", "7(b)")},
 {"wrong": "Giving the midpoint as coordinates (0.5, 4) when a position vector is asked.", "right": "0.5i + 4j (or a column vector).", "evidence": ev(1, "jun2024", "2(a)")},
 {"wrong": "Writing AD = a + d.", "right": "AD = d − a.", "evidence": ev(2, "jun2019", "5(b)")},
 {"wrong": "Setting the vector equal to √20 without squaring, or keeping i and j in the equation.", "right": "(−2 + 3k)² + (4 − k)² = 20.", "evidence": ev(1, "jun2026", "4(b)(iii)")},
 {"wrong": "Giving a direction as '45°' with no reference, or the angle of PQ the wrong way round.", "right": "State the reference: −45° from the positive x-axis (or a bearing of 135°, saying it is a bearing).", "evidence": ev(1, "jun2023", "2(b)")},
 {"wrong": "Computing AB as OA + OB.", "right": "AB = OB − OA = (4i − 3j) − (2i + 4j) = 2i − 7j, length √53.", "evidence": ev(2, "jun2022", "7(a)")},
 {"wrong": "Stopping after OB = a + c = 2OP without the general conclusion.", "right": "Conclude: P is the midpoint of OB as well as of AC, so the diagonals of any parallelogram bisect each other (E1).", "evidence": ev(1, "jun2018", "7(b)")}
],
"exam_technique": [
 "Vector notation must be clear: bold, underlined or arrowed letters, i and j, or column vectors. 'Incorrect vector notation' is noted in several reports.",
 "Answer in the form asked: a position vector, not coordinates (P1 jun2023 2(c) capped coordinate answers at B1).",
 "Ratios as a : b in the order asked (AB : BC), not a fraction (P1 jun2023 2(a)(ii)).",
 "'Show that' vector results need the intermediate expansion (P1 jun2025 7(a)); proofs need a concluding sentence.",
 "Exact lengths stay as surds (√13, 2√5); a decimal can follow but does not replace it."
],
"reasoning_checks": [
 {"question": "AB = 2i + 3j and CD = −4i − 6j. Are A, B, C and D collinear?", "answer": "Not necessarily. CD = −2AB, so the lines AB and CD are parallel, but nothing shows they share a point. You would need, for example, AC also to be a multiple of AB."},
 {"question": "Why does AQ + QC = AC prove nothing about whether Q lies on AC?", "answer": "The triangle law makes AQ + QC = AC true for any point Q whatsoever, on the line or not. Collinearity needs AQ to be a scalar multiple of AC."},
 {"question": "Find both unit vectors perpendicular to 3i + 4j.", "answer": "Swap and negate: −4i + 3j is perpendicular (gradients 4/3 and −3/4 multiply to −1). Its length is 5, so the unit vectors are ±(−4i + 3j)/5 = ±(−0.8i + 0.6j)."}
]
})

L.append({
"id": "proof-algebra",
"title": "Proof with algebra: general letters, a structure, a conclusion",
"organising_idea": "A proof replaces 'it works for the numbers I tried' with an argument that works for every case at once. At AS that means: represent the general case with letters (2k, 2k + 1, 3k + 1), manipulate it into a form that shows the property (3(…) + 1, 8k, (a − b)² ≥ 0), say why that form has the property, and finish with a sentence stating the result. A disproof needs just one counter-example, fully checked.",
"spot": [
 "'Prove that … for all integers n' or 'for all real x'.",
 "'By considering n odd and n even' or 'by considering the cases …' (exhaustion).",
 "'Show that … is never divisible by 3 (or 4)'; 'show that … is a multiple of 8'.",
 "An inequality to prove for all real numbers, e.g. a mean of squares is at least the square of the mean.",
 "'Show that the statement … is false' or 'disprove'.",
 "'Choose ⇒, ⇐ or ⇔'; 'differentiate from first principles'; 'prove the identity'; a vector proof."
],
"why_it_works": [
 "Concrete case: 5² − 3² = 16, 7² − 5² = 24, 9² − 7² = 32 — all multiples of 8. Three examples are evidence, not proof: the claim is about infinitely many pairs. Writing the pair as 2k − 1 and 2k + 1 covers every pair at once: (2k + 1)² − (2k − 1)² = 8k.",
 "Premise 1 (definitions): an even number is 2k and an odd number is 2k + 1 for some integer k; 'n is divisible by 3' means n = 3 × (an integer).",
 "Premise 2 (established result, division by 3): every integer is exactly one of 3k, 3k + 1, 3k + 2. This is what makes a proof by exhaustion over those cases complete.",
 "Premise 3 (established result): sums and products of integers are integers. So in N² = 3(3k² + 2k) + 1 the bracket is an integer — and you must say so (the student textbook's own worked example omits it).",
 "Premise 4 (established result): the square of any real number is ≥ 0. Every 'show that … ≥ 0' proof at AS reduces to this, often after completing the square: x² − 6x + 11 = (x − 3)² + 2 ≥ 2.",
 "Deduction: a chain of steps, each following from definitions or established results, from what is given to what is claimed. Never start from the claim and work to something true (that proves nothing unless every step reverses).",
 "Counter-example: 'for all n' is false if one n fails. The failing case must be shown to fail: 85 = 5 × 17, not just '85 is not prime'.",
 "Logic (definitions): P ⇒ Q means 'if P then Q'; P ⇔ Q means both directions. y = 3x⁵ − 4x² + 12x ⇒ dy/dx = 15x⁴ − 8x + 12, but not ⇐, because adding a constant to y gives the same derivative.",
 "First principles: f′(x) = lim (f(x + h) − f(x))/h as h → 0. You may not put h = 0 (that divides by zero); you simplify for h ≠ 0 and then take the limit.",
 "Provenance: Euclid's Elements (about 300 BCE) set the pattern of deductive proof; his proof that there are infinitely many primes is still the model of a short general argument."
],
"method": [
 {"step": 1, "do": "Introduce letters for the general case and say what they are: 'Let n = 2k + 1, where k is an integer.' Use a letter not already used in the question.", "why": "Reusing the question's letter p capped P1 jun2018 5; 'not stating k is an integer' was a listed error."},
 {"step": 2, "do": "Cover every case (odd/even; 3k, 3k + 1, 3k + 2), or use an argument that needs no cases.", "why": "Only one case considered was the main loss in P1 jun2018 5."},
 {"step": 3, "do": "Expand and rearrange towards the target form: factor out the 3, 4 or 8; complete the square; write the difference as a perfect square.", "why": "P1 jun2023 7(a)(ii) needed (a − b)²/4 seen."},
 {"step": 4, "do": "Say why that form has the property: 'the bracket is an integer', 'a square is never negative', 'remainder 2 on division by 4'.", "why": "Asserting 'this is not a multiple of 4' without a reason was refused (P1 jun2019 5(b))."},
 {"step": 5, "do": "Finish with a sentence that states the result for all cases.", "why": "The final E1 or A1 is for the conclusion and usually depends on all previous marks."},
 {"step": 6, "do": "For a counter-example: name the case, compute it fully, show it fails, and write 'so the statement is false'.", "why": "P1 jun2019 5(a) refused '85 is not prime' without a factor; P2 specimen 6(a) required the concluding statement."}
],
"worked": [
 {"question": "Prove that the difference between the squares of any two consecutive odd numbers is a multiple of 8. [4]",
  "lines": [
   {"text": "Let the consecutive odd numbers be 2k − 1 and 2k + 1, where k is an integer", "mark": "B1", "why": "A general representation of every such pair."},
   {"text": "(2k + 1)² − (2k − 1)² = (4k² + 4k + 1) − (4k² − 4k + 1)", "mark": "M1", "why": "Expand both squares fully."},
   {"text": "= 8k", "mark": "A1", "why": "Simplify."},
   {"text": "k is an integer, so 8k is a multiple of 8. Hence the difference of the squares of any two consecutive odd numbers is a multiple of 8", "mark": "E1", "why": "Reason plus a concluding sentence."}
  ],
  "answer": "Difference = 8k, a multiple of 8"},
 {"question": "(a) Prove that x² − 6x + 11 > 0 for all real values of x. [3] (b) Prove that (a² + b²)/2 ≥ ab for all real numbers a and b. [2]",
  "lines": [
   {"text": "x² − 6x + 11 = (x − 3)² − 9 + 11 = (x − 3)² + 2", "mark": "M1", "why": "Complete the square."},
   {"text": "(x − 3)² ≥ 0 for all real x, because the square of a real number is never negative", "mark": "A1", "why": "State the reason."},
   {"text": "So x² − 6x + 11 = (x − 3)² + 2 ≥ 2 > 0 for all real x", "mark": "E1", "why": "Conclusion for all x."},
   {"text": "(a² + b²)/2 − ab = (a² − 2ab + b²)/2 = (a − b)²/2", "mark": "M1", "why": "Look at the difference and write it as a perfect square."},
   {"text": "(a − b)² ≥ 0, so (a² + b²)/2 − ab ≥ 0, i.e. (a² + b²)/2 ≥ ab for all real a and b (with equality when a = b)", "mark": "E1", "why": "Reason and conclusion; working forwards from a true fact, not from the claim."}
  ],
  "answer": "(x − 3)² + 2 ≥ 2 > 0; (a² + b²)/2 − ab = (a − b)²/2 ≥ 0"},
 {"question": "(a) Prove that n² + n + 1 is odd for every integer n. [3] (b) Show that the statement 'n² + n + 41 is prime for every positive integer n' is false. [1]",
  "lines": [
   {"text": "If n is even, n = 2k: 4k² + 2k + 1 = 2(2k² + k) + 1, which is odd since 2k² + k is an integer", "mark": "M1", "why": "First case."},
   {"text": "If n is odd, n = 2k + 1: (4k² + 4k + 1) + (2k + 1) + 1 = 4k² + 6k + 3 = 2(2k² + 3k + 1) + 1, which is odd", "mark": "A1", "why": "Second case, written in the form 2(integer) + 1."},
   {"text": "Every integer is even or odd, so n² + n + 1 is odd for all integers n", "mark": "E1", "why": "The cases cover everything: conclusion."},
   {"text": "n = 40: 40² + 40 + 41 = 1681 = 41 × 41, which is not prime, so the statement is false", "mark": "B1", "why": "One fully checked counter-example and a concluding phrase."}
  ],
  "answer": "Odd in both cases; n = 40 gives 1681 = 41²"}
],
"variations": [
 "Exhaustion over remainders: N not divisible by 3 gives N² = 3p + 1 (P1 jun2018 5); n² + 1 never a multiple of 4 (P1 jun2019 5(b)); sum of three consecutive squares never divisible by 3 (P2 specimen 6(b)).",
 "Deduction: mn + 1 for consecutive odd m, n is the square of an even number (P1 nov2021 8(b)).",
 "Inequality by a perfect square: mean of squares ≥ square of mean (P1 jun2023 7(a)), then interpreted as 'variance ≥ 0' (P1 jun2023 7(b)).",
 "Counter-examples (P1 jun2019 5(a), P1 nov2021 8(a), P2 jun2022 3 with irrationals, P2 specimen 6(a)).",
 "Logical connectives ⇒, ⇔ (P2 jun2018 3).",
 "Sign of a completed square decides the number of roots (P2 jun2018 4(iii)).",
 "First principles (P2 jun2022 8(a), P2 nov2021 4, P2 specimen 7, P1 jun2026 5(b)).",
 "Trig identity proofs (P1 jun2023 1(a), P1 jun2025 4(a), P1 nov2020 3(b)) and vector proofs (P1 jun2018 7(b), P1 jun2025 7(b))."
],
"traps": [
 {"wrong": "Proving only the case N = 3k + 1, or not stating that the bracket is an integer.", "right": "Do N = 3k + 1 and N = 3k + 2, write each square as 3(integer) + 1, and say the bracket is an integer.", "evidence": ev(1, "jun2018", "5")},
 {"wrong": "'4r² + 4r + 2 is not a multiple of 4' with no reason.", "right": "4(r² + r) + 2 leaves remainder 2 when divided by 4, so it is not a multiple of 4.", "evidence": ev(1, "jun2019", "5(b)")},
 {"wrong": "'85 is not prime' with no factor shown.", "right": "85 = 5 × 17, so 85 is not prime and the statement is false.", "evidence": ev(1, "jun2019", "5(a)")},
 {"wrong": "Starting from the inequality to be proved and working to something true.", "right": "Start from the difference (a² + b²)/2 − ((a + b)/2)², simplify it to (a − b)²/4, then say it is ≥ 0.", "evidence": ev(1, "jun2023", "7(a)(ii)")},
 {"wrong": "Writing 'h = 0' instead of taking the limit in first principles.", "right": "Simplify (f(x + h) − f(x))/h to 8 + 2h, then 'as h → 0, this tends to 8'.", "evidence": ev(2, "nov2021", "4")},
 {"wrong": "Checking several numerical cases as the 'proof'.", "right": "Use a general n: n² + (n + 1)² + (n + 2)² = 3(n² + 2n + 1) + 2.", "evidence": ev(2, "specimen", "6(b)")},
 {"wrong": "Choosing numbers that are not irrational (√4 + √9 = 5) to disprove 'irrational + irrational is irrational'.", "right": "π + 4 and 4 − π are both irrational, and their sum 8 is rational, so the statement is false.", "evidence": ev(2, "jun2022", "3")},
 {"wrong": "Choosing ⇔ between 'y = 3x⁵ − 4x² + 12x' and its derivative.", "right": "Only ⇒: knowing the derivative fixes y only up to a constant.", "evidence": ev(2, "jun2018", "3(i)")}
],
"exam_technique": [
 "The last mark (E1 or A1) is for the concluding statement and is usually dependent on all the earlier marks: write it every time, in words, restating the claim.",
 "Define every letter: 'where k is an integer'. Use a new letter, not one already in the question.",
 "Show the expansion line; for a given result (AG) the line before the printed answer must be visible (P1 jun2023 1(a)).",
 "First principles: write 'lim as h → 0' and never substitute h = 0; using the standard rules instead scored nothing (P2 nov2021 4).",
 "A counter-example needs: the value, the computation, why it fails, and 'so the statement is false'."
],
"reasoning_checks": [
 {"question": "A student 'proves' that n² − n + 11 is prime for every positive integer n by checking n = 1 to 10. What is wrong, and is the statement true?", "answer": "Checking cases is evidence, not proof: the claim is about all n. It is false: n = 11 gives 121 − 11 + 11 = 121 = 11²."},
 {"question": "Is x² ≥ x true for all real x? Prove it or give a counter-example.", "answer": "False. x = 1/2 gives x² = 1/4 < 1/2. (It is true for x ≤ 0 and x ≥ 1, because x² − x = x(x − 1) ≥ 0 there.)"},
 {"question": "Why must a proof that 'n² + 1 is never a multiple of 4' treat odd and even n separately, and what does each case give?", "answer": "The form of n² depends on n's parity. Even n = 2k: n² + 1 = 4k² + 1, remainder 1 on division by 4. Odd n = 2k + 1: n² + 1 = 4(k² + k) + 2, remainder 2. Every integer is one or the other, so the remainder is never 0."}
]
})

L.append({
"id": "hence-chains",
"title": "'Hence' chains: carry results forward, even ones you could not prove",
"organising_idea": "In a multi-part question each part is built to feed the next. 'Hence' means 'use the previous result', and a printed result (a 'show that' answer) can be used in the next part even if you could not prove it. So never stop at a part you are stuck on: take its given result, or your best value, and carry on — the later method marks are usually still there.",
"spot": [
 "'Hence', 'Hence or otherwise', 'Using your answer to part (a)'.",
 "A 'show that' with the answer printed, followed by more parts.",
 "'Use the factor theorem to show …' followed by 'hence solve' an equation in sin t, e^(−t) or 2ʸ.",
 "A value found early (a stationary point, an acceleration, a constant k) that later parts clearly need.",
 "An identity proved in (a), followed by an equation with 3x or (x + 2) in place of x."
],
"why_it_works": [
 "Concrete case: P1 jun2024 7. Part (a) shows (x + 2)⁴ − 6(x + 2)² − 16 = x⁴ + 8x³ + 18x² + 8x − 24. Part (b) says 'hence solve x⁴ + 8x³ + 18x² + 8x − 24 = 0'. With the identity the quartic is a quadratic in (x + 2)²: ((x + 2)² − 8)((x + 2)² + 2) = 0, so x = −2 ± 2√2. Without it, candidates tried long division and failed. Part (b) could be done in full by someone who had not managed part (a).",
 "Premise 1 (convention): 'Hence' requires the method to come from the previous part; a different method may score nothing (P1 jun2022 3(b): answers not read from the drawn line were refused). 'Hence or otherwise' allows any valid method, but the 'hence' route is the intended short one.",
 "Premise 2 (logic): a printed result is a premise for later parts. Reasoning from it is valid whether or not you proved it, and the marks in later parts are for that reasoning.",
 "Premise 3 (marking convention): follow-through (ft) — later marks can be earned from your own earlier wrong value if the method is right ('ft their (a)'). Some marks are 'cao' (correct answer only) with no follow-through (P2 jun2018 6(iv)), so accuracy early still matters.",
 "Structure: the earlier part usually contains the hard idea (an identity, a factorisation, a stationary point); the 'hence' part applies it to a new block (sin t, e^(−t), 3θ, (x + 2)²) or a new question about the same object.",
 "Evidence: 112 of the 531 H230 parts (333 of 1425 marks, 23%) are 'hence' or follow-on parts. Where the examiners commented, 42 of 88 such parts were poorly answered (48%), compared with 63 of 280 other parts (23%)."
],
"method": [
 {"step": 1, "do": "Read the whole question before starting; note what each part produces.", "why": "Seeing (b) often shows what (a) is for, and stops you redoing work (P1 jun2025 4(b) report: some repeated the proof)."},
 {"step": 2, "do": "Box or underline each result as you get it (or the printed result).", "why": "Makes it easy to quote."},
 {"step": 3, "do": "In the 'hence' part, quote the result you are using: 'From (a), …'.", "why": "The connection is often a mark (P1 specimen 6(b): 'connection between the equations must be shown')."},
 {"step": 4, "do": "Identify the link: the same expression with a new block, the same equation, or a value to substitute.", "why": "Matching e^(−t) (not eᵗ) to the roots was the P2 nov2020 4(c)(i) difficulty."},
 {"step": 5, "do": "If you could not do the earlier part, use the printed result, or a clearly stated value, and continue.", "why": "P2 nov2020 7(c) report: 'attempt later parts; substitute the stationary x into V even if earlier parts were incomplete'."},
 {"step": 6, "do": "Do not use a value from an earlier part that answers a different question.", "why": "P2 jun2025 9(b): substituting t = 6 from (a) instead of finding the minimum at t = 4."}
],
"worked": [
 {"question": "(a) Show that the equation 4ˣ − 6(2ˣ) + 8 = 0 can be written as u² − 6u + 8 = 0, where u = 2ˣ. [1] (b) Hence solve 4ˣ − 6(2ˣ) + 8 = 0. [3]",
  "lines": [
   {"text": "(a) 4ˣ = (2²)ˣ = (2ˣ)² = u², so the equation becomes u² − 6u + 8 = 0", "mark": "B1", "why": "Show the index step that links 4ˣ to u²."},
   {"text": "(b) From (a), u² − 6u + 8 = 0, so (u − 2)(u − 4) = 0", "mark": "M1", "why": "Quote the result from (a) and solve it. This can be done even if (a) was not shown."},
   {"text": "2ˣ = 2 or 2ˣ = 4", "mark": "A1", "why": "Back to the original block; both values are positive, so neither is rejected."},
   {"text": "x = 1 or x = 2", "mark": "A1", "why": "Undo the block."}
  ],
  "answer": "x = 1 or x = 2"},
 {"question": "(a) Express x² − 8x + 19 in the form (x − p)² + q. [2] (b) Hence state the minimum value of x² − 8x + 19 and the value of x at which it occurs. [2] (c) Hence find the greatest value of 1/(x² − 8x + 19). [1]",
  "lines": [
   {"text": "x² − 8x + 19 = (x − 4)² − 16 + 19", "mark": "M1", "why": "Half of −8 is −4; subtract 4² to compensate."},
   {"text": "= (x − 4)² + 3", "mark": "A1", "why": "p = 4, q = 3."},
   {"text": "(x − 4)² ≥ 0, so the minimum value is 3", "mark": "B1", "why": "Read straight from the completed square."},
   {"text": "It occurs when x − 4 = 0, i.e. x = 4", "mark": "B1", "why": "The square is zero there."},
   {"text": "The denominator is always positive with least value 3, so 1/(x² − 8x + 19) has greatest value 1/3 (at x = 4)", "mark": "B1", "why": "A smaller positive denominator gives a larger fraction: use (b) again."}
  ],
  "answer": "(x − 4)² + 3; minimum 3 at x = 4; greatest value 1/3"}
],
"variations": [
 "Show-that then use: identity then solve (P1 jun2024 7, P1 jun2025 4, P2 jun2018 7, P2 jun2019 6, P2 nov2021 5).",
 "Factor theorem then hence solve in disguise (P1 jun2019 3, P1 specimen 6, P2 nov2020 4, P2 jun2025 4).",
 "Derivative then stationary points then nature then increasing interval (P1 jun2024 5, P1 jun2023 6, P1 jun2019 4(b)).",
 "Completed square then minimum point, normal, number of roots or transformation (P2 jun2019 2, P2 jun2018 4, P2 nov2020 5, P1 jun2025 3(b)).",
 "Mechanics: acceleration in (a) used for the tension and the next stage (P2 jun2019 11, P2 jun2022 12, P2 jun2023 11, P2 jun2024 10, P2 jun2025 11).",
 "Statistics and data: an earlier statistic used for outliers or interpretation (P1 jun2023 10(c), P1 jun2025 9(d),(e)); a graph used to read solutions (P1 jun2022 3).",
 "Exact trig values then areas (P2 jun2022 7(b),(c), P2 jun2025 3(b),(c))."
],
"traps": [
 {"wrong": "Ignoring the identity in (a) and attempting long division on the quartic.", "right": "Rewrite the quartic with (a) and solve the quadratic in (x + 2)².", "evidence": ev(1, "jun2024", "7(b)")},
 {"wrong": "Repeating the proof of (a) in (b) instead of using it.", "right": "Replace θ by 3x in the proved identity and go straight to tan 3x = 1.", "evidence": ev(1, "jun2025", "4(b)")},
 {"wrong": "Solving the quadratic algebraically or by calculator when told to use the drawn line.", "right": "Draw the line from (a) and read the intersections from the graph.", "evidence": ev(1, "jun2022", "3(b)")},
 {"wrong": "Giving up on a later part because an earlier part was not finished.", "right": "Use the printed result or your value; here, substituting x = 10 into V still earned the mark.", "evidence": ev(2, "nov2020", "7(c)")},
 {"wrong": "Substituting t = 6 from (a) when (b) needs the time of minimum velocity.", "right": "Use the method of (a) (differentiate), not its number: dv/dt = 0 at t = 4.", "evidence": ev(2, "jun2025", "9(b)")},
 {"wrong": "Differentiating the simplified part (a) equation instead of dy/dx to classify.", "right": "Differentiate dy/dx itself; the scheme capped this at 2/4.", "evidence": ev(1, "jun2023", "6(c)")},
 {"wrong": "Not using the acceleration from (a) to find the tension.", "right": "T − 2g = 2 × 2.48, so T = 24.56 N.", "evidence": ev(2, "jun2019", "11(b)")}
],
"exam_technique": [
 "Quote the earlier result you are using ('Using (a): …'). It makes the 'hence' visible and is often the first mark.",
 "In 'hence' parts a fresh method may score 0; in 'hence or otherwise' it may score full marks but usually costs time.",
 "If an earlier answer looks wrong, still use it rather than leaving the part blank: follow-through marks exist wherever the scheme says 'ft'.",
 "When a part asks to 'show that' and you cannot, write down the printed result and move on to the next part.",
 "Hard marks are mostly early in each hard part (80% of the marks inside difficulty-3 parts come before the final mark row), so starting every part pays even when you cannot finish."
],
"reasoning_checks": [
 {"question": "Part (a) asks you to show that f(2) = 0 for a cubic, and you get f(2) = 4 because of a slip. Part (b) says 'hence factorise f(x) completely'. What should you do?", "answer": "Recheck the arithmetic once. Whatever the result, the question tells you (x − 2) is a factor (that is what f(2) = 0 means), so divide f(x) by (x − 2) in (b). The marks in (b) are for dividing by the given factor and factorising the quadratic, which you can still earn."},
 {"question": "P1 jun2019 4(b) (find k so that x³ − 6x² + 9x + k = 0 has exactly one real root, using (a)) is worth only 2 marks but is classed as difficult and was poorly answered. Why is it short but hard?", "answer": "The calculation was done in (a): the turning points (1, 4) and (3, 0). Part (b) needs one idea, not more algebra: the roots are where y = x³ − 6x² + 9x meets y = −k, which happens once when −k > 4 or −k < 0, i.e. k < −4 or k > 0. Candidates who did not see the link tried a discriminant or got the inequalities the wrong way."},
 {"question": "When is 'otherwise' better than 'hence' in a 'hence or otherwise' question?", "answer": "Only when your earlier result is missing or doubtful and a direct method is quick. The 'hence' route is designed to be the short one; 'otherwise' is a safety net, not a shortcut."}
]
})
