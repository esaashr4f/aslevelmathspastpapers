#!/usr/bin/env python3
"""Build analysis/spec-bullets.json and analysis/spec-gaps.md.

The bullet list below was written by hand from resources/text/specification-h230.txt
(section 2f, AS content only, plus section 2b on the Large Data Set). Each bullet's
`real` list was judged from the question summaries in analysis/p{1,2}-*.json and the
question-paper text; each `ours` list from the question text (stem, lead, text) in
claude-paper/source/*.json. The script checks that every reference exists.

Shorthand used below:
  real:  "1/jun2019/6(a) 2/jun2018/3(i)"   (paper/slug/part, space separated)
  ours:  "p1-claude 5(b); p2-claude 3(a)"  (file part, semicolon separated)
  st:    T = tested, P = partly, N = never-examined   (real papers)
  os:    C = covered, P = partly, M = missing         (our papers)
  pri:   priority for the gap list (only used when os is P or M)
"""
import json, glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OURS_FILES = ['p1-claude', 'p2-claude', 'p1-supplement', 'p1-combo-a', 'p2-combo-a', 'p1-combo-b', 'p2-combo-b']

# (id, code, text, guidance, real, ours, st, os, note, pri, ask)
B = [
# ---------------- 1.01 Proof ----------------
("1.01a-1", "1.01a", "Understand and use the structure of mathematical proof, proceeding from given assumptions through a series of logical steps to a conclusion: proof by deduction.",
 "Methods include proof by deduction. Questions requiring a proof will be set on content the learner is expected to know, e.g. from GCSE or AS. 'Prove' needs clearly defined variables, correct algebra and a concise conclusion.",
 "1/jun2023/7(a)(ii) 1/nov2021/8(b) 2/specimen/6(b) 1/jun2018/7(b)", "p1-claude 8(b); p1-combo-b 8(a); p1-claude 4(b)", "T", "C", "", "", ""),
("1.01a-2", "1.01a", "Proof by exhaustion (split every case, prove each).",
 "Learners should use methods of proof including proof by exhaustion.",
 "1/jun2018/5 1/jun2019/5(b)", "p1-combo-a 7(a); p1-combo-a 7(b)", "T", "C", "", "", ""),
("1.01a-3", "1.01a", "Use the terms integer, real, rational and irrational (including in proofs about them).",
 "Learners are expected to understand and be able to use terms such as 'integer', 'real', 'rational' and 'irrational'.",
 "2/jun2022/3 1/jun2018/5", "p1-claude 1", "T", "P",
 "Ours only uses 'rational' as an answer form (a + b√3 with a, b rational). No question asks for a proof or counter-example about rational or irrational numbers.",
 "medium", "Prove or disprove a claim such as 'the product of two irrational numbers is irrational', or 'a rational plus an irrational is irrational'."),
("1.01b-1", "1.01b", "Use the logical connectives ⇒, ⇐, ⇔ (choose the correct one between two statements).",
 "Learners should be familiar with the language associated with the logical connectives.",
 "2/jun2018/3(i) 2/jun2018/3(ii) 2/jun2018/3(iii) 1/nov2021/8(a)", "p1-combo-b 8(b); p1-combo-a 7(b); p1-claude 8(a)", "T", "C", "", "", ""),
("1.01b-2", "1.01b", "The identity symbol ≡ ('congruence' in the spec) and the difference between an identity and an equation.",
 "Language: 'congruence', 'if ... then', 'if and only if' (iff).",
 "1/jun2023/1(a) 1/jun2025/4(a) 1/nov2020/3(b)", "p2-claude 4(a)", "T", "C", "", "", ""),
("1.01b-3", "1.01b", "'If and only if': prove both directions of an ⇔ statement.",
 "Language 'if and only if' (or 'iff').",
 "2/jun2018/3(ii)", "p1-combo-a 7(b)", "P", "C",
 "Real papers have only asked students to choose ⇔ as the symbol, never to prove both directions.", "", ""),
("1.01c-1", "1.01c", "Disproof by counter-example.",
 "Given 'if P(x) is true then Q(x) is true', finding a single x for which P(x) is true but Q(x) is false is a disproof by counter-example.",
 "1/jun2019/5(a) 1/nov2021/8(a) 2/jun2022/3 2/specimen/6(a)", "p1-claude 8(a); p1-combo-b 8(b)", "T", "C", "", "", ""),

# ---------------- 1.02 Algebra and functions ----------------
("1.02a-1", "1.02a", "Laws of indices for all rational exponents, including negative and zero indices; more than one law in a problem.",
 "x^a × x^b = x^(a+b), x^a ÷ x^b = x^(a−b), (x^a)^b = x^(ab), x^(−a) = 1/x^a, x^(m/n) = ⁿ√(x^m), x^0 = 1.",
 "1/jun2018/1(i) 1/jun2024/9 1/jun2026/1(a) 1/jun2025/1(c)", "p1-claude 2(a); p1-combo-a 1(a); p2-combo-b 7(a)", "T", "C", "", "", ""),
("1.02b-1", "1.02b", "Use and manipulate surds (simplify, solve linear equations with surd coefficients).",
 "", "1/jun2018/1(i) 2/jun2023/2 2/jun2025/2", "p1-claude 1; p1-combo-b 1(a)", "T", "C", "", "", ""),
("1.02b-2", "1.02b", "Rationalise the denominator.",
 "", "1/jun2018/1(ii) 1/jun2026/1(b) 2/jun2019/1", "p1-claude 1; p1-combo-b 1(b)", "T", "C", "", "", ""),
("1.02b-3", "1.02b", "Equivalence of surd and index notation (√x = x^(1/2), √(a³) = a^(3/2)).",
 "Learners should understand and use the equivalence of surd and index notation.",
 "1/jun2024/9 1/jun2018/1(i)", "p1-combo-a 1(a); p2-combo-b 7(a); p2-combo-a 7(a)", "T", "C", "", "", ""),
("1.02c-1", "1.02c", "Two linear simultaneous equations, by elimination or substitution.",
 "The equations may contain brackets and/or fractions.",
 "1/jun2026/8 2/jun2024/6 2/jun2019/10(a)", "p2-claude 7(a); p1-supplement 9(a)", "T", "C",
 "Only seen inside other problems (finding two constants), never as a stand-alone question. That is the realistic way it appears.", "", ""),
("1.02c-2", "1.02c", "One linear and one quadratic equation, by substitution.",
 "e.g. y = 4 − 3x and y = x² + 2x − 2.",
 "1/nov2020/7 1/jun2024/6 1/jun2026/8", "p1-supplement 3(b); p1-combo-b 3", "T", "C", "", "", ""),
("1.02c-3", "1.02c", "Simultaneous equations where the quadratic has an xy term, brackets or fractions.",
 "e.g. 2xy + y² = 4 and 2x + 3y = 9.",
 "1/nov2020/7", "", "T", "M",
 "Our papers have no simultaneous equations with an xy term.", "low",
 "Solve 2xy + y² = 4 and 2x + 3y = 9 (substitute x = (9 − 3y)/2 into the product term)."),
("1.02d-1", "1.02d", "Discriminant: b² − 4ac > 0, = 0, < 0 for two, repeated or no real roots; find a parameter from the condition.",
 "Use the conditions to determine the number and nature of the roots of a quadratic equation.",
 "1/jun2018/2(i) 2/jun2023/1 2/jun2024/3(a) 1/specimen/7(c)", "p2-claude 1(b); p2-combo-a 2(c); p2-combo-b 6(a)", "T", "C", "", "", ""),
("1.02d-2", "1.02d", "Relate the discriminant to the graph (curve touches, crosses or misses the x-axis; line is a tangent).",
 "...and relate the results to a graph of the quadratic function.",
 "1/jun2022/7(b) 2/jun2018/5 1/nov2021/9", "p2-combo-b 6(a); p2-combo-a 2(b); p2-claude 1(b)", "T", "C", "", "", ""),
("1.02e-1", "1.02e", "Complete the square of ax² + bx + c, including a ≠ 1.",
 "Write y = ax² + bx + c in the form y = a(x + p)² + q.",
 "2/jun2018/4(i) 2/jun2019/2(a) 2/jun2024/1(a) 1/jun2025/3(a)", "p2-claude 1(a)", "T", "C", "", "", ""),
("1.02e-2", "1.02e", "Use the completed square to find the turning point (−p, q) and the line of symmetry x = −p.",
 "...in order to find the line of symmetry x = −p and the turning point (−p, q).",
 "2/jun2019/2(b) 2/nov2020/5(a) 2/jun2025/7(a)", "p2-combo-b 3(b)", "T", "P",
 "No question of ours asks for the turning point or line of symmetry straight from a completed square. Real papers have never asked for the line of symmetry by name.",
 "medium", "Write 3x² − 12x + 7 as a(x + p)² + q, then state the minimum point and the equation of the line of symmetry."),
("1.02e-3", "1.02e", "Use the completed square to decide the nature of the roots (e.g. 2(x + 3)² + 4 = 0 has no real roots because 4 > 0).",
 "...and to determine the nature of the roots of the equation ax² + bx + c = 0.",
 "2/jun2018/4(ii) 2/jun2018/4(iii)", "p2-combo-b 3(b)", "T", "P",
 "Ours uses the idea only inside a harder roots-counting question; no part asks 'how many real roots, and why' from the completed square.",
 "low", "Explain, using your completed-square form, why 2x² − 8x + 11 = 0 has no real roots."),
("1.02f-1", "1.02f", "Solve quadratic equations (factorising, formula, completing the square).",
 "", "1/jun2019/3(a)(ii) 2/jun2019/5(b) 2/jun2023/4(b)", "p2-claude 5; p1-claude 3(a)", "T", "C", "", "", ""),
("1.02f-2", "1.02f", "Quadratic equations in a function of the unknown (x⁴, x^(2/3), √x, eˣ, sin x, log x).",
 "e.g. x⁴ − 5x² + 6 = 0, x^(2/3) − 5x^(1/3) + 4 = 0.",
 "1/jun2023/6(a) 1/jun2025/1(b) 1/nov2020/6(b) 2/jun2022/2 2/jun2025/8(b)", "p2-combo-b 3(a); p2-combo-a 4; p2-combo-a 1", "T", "C", "", "", ""),
("1.02f-3", "1.02f", "Quadratic in a reciprocal or fraction of the unknown, e.g. 5/(2x − 1)² − 10/(2x − 1) = 1.",
 "Example given in the specification.",
 "", "", "N", "M",
 "Never examined and not in our papers.", "medium",
 "Solve 5/(2x − 1)² − 10/(2x − 1) = 1 by letting u = 1/(2x − 1)."),
("1.02g-1", "1.02g", "Linear inequalities, including double inequalities and ones with brackets or fractions.",
 "e.g. 10 < 3x + 1 < 16.",
 "2/jun2025/5", "p1-claude 7(c)", "P", "P",
 "Only appears as a side condition (x − 2 > 0, or a length must be positive). No question has asked a stand-alone linear or double inequality.",
 "low", "Solve 10 < 3x + 1 < 16, or (x + 1)/3 − 2 ≥ x/2, and give the answer in set notation."),
("1.02g-2", "1.02g", "Quadratic inequalities.",
 "e.g. (2x + 5)(x + 3) > 0. [Quadratic equations with complex roots are excluded.]",
 "1/jun2018/2(ii) 1/nov2020/6(a) 2/jun2022/1 2/jun2024/3(b) 1/specimen/7(b)", "p2-claude 1(b); p2-combo-a 1", "T", "C", "", "", ""),
("1.02g-3", "1.02g", "Interpret inequalities graphically (read the solution set from a sketch).",
 "...and interpret such inequalities graphically.",
 "1/specimen/7(b) 1/nov2021/3(a) 2/jun2019/6(b)", "p2-combo-b 2(b); p1-supplement 1(f)", "T", "C", "", "", ""),
("1.02h-1", "1.02h", "Express solutions with 'and' and 'or', and in set notation {x : ...} with ∪.",
 "e.g. {x : x > 3}, {x : −2 ≤ x ≤ 4}, {x : x > 3} ∪ {x : −2 ≤ x ≤ 4}.",
 "1/nov2020/6(a) 2/jun2022/1 2/jun2024/3(b) 1/nov2021/3(a)", "p2-claude 1(b); p2-combo-a 1; p2-combo-b 2(b); p1-supplement 1(f)", "T", "C", "", "", ""),
("1.02h-2", "1.02h", "Set notation with intersection ∩ and the empty set ∅.",
 "e.g. {x : x > 3} ∩ {x : −2 ≤ x ≤ 4}, ∅.",
 "", "", "N", "M",
 "No real or practice question uses ∩ or ∅.", "low",
 "Write {x : x > 3} ∩ {x : −2 ≤ x ≤ 4} as a single interval; or state the solution set of x² + 4 < 0 (the empty set ∅)."),
("1.02h-3", "1.02h", "Interval notation (2, 3), [2, 3), [2, 3].",
 "Familiarity is expected with interval notation.",
 "2/jun2025/5", "", "T", "M",
 "Our papers accept interval notation in the mark schemes but never ask for it.", "medium",
 "Give the set of values of x in interval notation, e.g. a volume constraint giving (2, 5/2]."),
("1.02i-1", "1.02i", "Represent linear and quadratic inequalities graphically: shade a region, or write the inequalities that define a region.",
 "e.g. y > x + 1 and y > ax² + bx + c.",
 "1/jun2022/3(c) 2/jun2023/7(b) 2/jun2024/1(b) 2/nov2021/2", "p2-claude 7(b)", "T", "C", "", "", ""),
("1.02j-1", "1.02j", "Manipulate polynomials: expand brackets, collect like terms, factorise.",
 "Includes expanding brackets, collecting like terms, factorising.",
 "1/jun2024/7(a) 1/jun2022/2(b)", "p1-claude 7(a); p2-claude 3(b)", "T", "C", "", "", ""),
("1.02j-2", "1.02j", "Simple algebraic division (divide a cubic by a linear factor).",
 "...simple algebraic division...",
 "1/jun2022/2(b) 2/nov2020/4(b) 2/jun2025/4(c)", "p2-claude 3(b); p2-combo-b 1(b)", "T", "C", "", "", ""),
("1.02j-3", "1.02j", "Factor theorem: f(a) = 0 ⇔ (x − a) is a factor; find an unknown coefficient.",
 "Use the factor theorem to find a linear factor of a polynomial normally of degree ≤ 3.",
 "1/jun2019/3(a)(i) 1/jun2022/2(a) 2/nov2021/1", "p2-combo-b 1(a)", "T", "C", "", "", ""),
("1.02j-4", "1.02j", "Factor theorem in the form f(b/a) = 0 ⇔ (ax − b) is a factor.",
 "", "1/specimen/6(a) 2/nov2020/4(a) 2/jun2025/4(b)", "p2-claude 3(a)", "T", "C", "", "", ""),
("1.02m-1", "1.02m", "Understand and use graphs of functions; know the difference between plotting and sketching.",
 "The difference between plotting and sketching a curve should be known.",
 "1/jun2026/3(a) 1/jun2026/3(b) 1/nov2021/5(a)", "p1-supplement 1(a); p1-combo-b 5(a)", "T", "C", "", "", ""),
("1.02n-1", "1.02n", "Sketch polynomials (degree ≤ 3) in factorised form, including repeated roots, with axis intercepts.",
 "Sketches may require the determination of stationary points and distinguishing between them.",
 "1/jun2018/6(ii) 1/nov2020/5(a) 1/nov2020/5(b) 1/specimen/7(a)", "p1-supplement 1(a); p2-claude 3(d)", "T", "C", "", "", ""),
("1.02n-2", "1.02n", "Sketch a quartic (degree 4) in factorised form, including repeated roots.",
 "Familiarity is expected with sketching a polynomial of degree ≤ 4 in factorised form, including repeated roots.",
 "1/jun2026/3(a) 1/jun2026/3(b)", "", "P", "M",
 "Real papers have only asked students to pick or reject a quartic graph, never to sketch one. We have no quartic sketch.", "medium",
 "Sketch y = (x + 1)²(x − 2)(3 − x), showing where it meets the axes and its behaviour for large |x|."),
("1.02o-1", "1.02o", "Sketch y = a/x, with its asymptotes.",
 "...including their vertical and horizontal asymptotes.",
 "1/jun2018/6(i) 2/nov2020/2(a)", "p1-combo-b 5(a)", "T", "C", "", "", ""),
("1.02o-2", "1.02o", "Sketch y = a/x², with its asymptotes.",
 "", "2/jun2019/3(a)", "p1-supplement 1(b)", "T", "C", "", "", ""),
("1.02p-1", "1.02p", "Interpret the algebraic solution of equations graphically (number of roots = number of intersections).",
 "", "2/nov2020/2(b) 1/nov2021/3(c) 1/jun2019/4(b)", "p1-supplement 1(d); p1-combo-b 7; p2-combo-b 5(b)", "T", "C", "", "", ""),
("1.02q-1", "1.02q", "Use intersection points to solve equations: rearrange, draw a suitable line on a given graph, read off the roots.",
 "Intersection points may be between two curves one or more of which may be a polynomial, a trigonometric, an exponential or a reciprocal graph.",
 "1/jun2022/3(a) 1/jun2022/3(b) 1/jun2026/2(a) 1/jun2026/2(b)", "p1-supplement 1(d)", "T", "P",
 "Ours only counts intersections. No question gives a printed graph and asks the student to draw a line and read off approximate roots (asked twice in real papers).",
 "high", "Given the graph of y = x³ − 2x, find the line to draw to solve x³ − 3x − 1 = 0, draw it and read off the roots."),
("1.02q-2", "1.02q", "Intersections involving trigonometric, exponential or reciprocal graphs.",
 "", "2/nov2020/2(a) 2/nov2020/2(b) 1/jun2019/7(c)", "p2-combo-b 2(a); p1-supplement 2(c); p1-supplement 5(c); p2-combo-b 3(a)", "T", "C", "", "", ""),
("1.02r-1", "1.02r", "Direct proportion (y ∝ xⁿ): find the constant and use it.",
 "Understand and use different proportional relationships.",
 "1/nov2021/6", "", "T", "M",
 "We have inverse proportion but no direct proportion question.", "medium",
 "P is proportional to the cube of v, and P = 50 when v = 3.6. Find v when P = 225."),
("1.02r-2", "1.02r", "Inverse proportion (y ∝ 1/xⁿ).",
 "", "2/jun2022/5(a)(i)", "p1-supplement 1(b)", "T", "C", "", "", ""),
("1.02r-3", "1.02r", "Relate proportional relationships to their graphs (straight line through the origin, reciprocal graphs, other graphs of variation).",
 "i.e. relate them to linear, reciprocal or other graphs of variation.",
 "2/jun2022/5(a)(ii)", "p1-supplement 1(b)", "P", "C",
 "Real papers have never asked which graph shows y ∝ x (a line through the origin).", "", ""),
("1.02w-1", "1.02w", "Translation y = f(x) + a, and translations given by a column vector.",
 "Translations may be specified by a two-dimensional column vector. Only single transformations will be requested.",
 "2/jun2025/6(b) 2/nov2020/5(b) 2/jun2022/5(c)", "p1-combo-b 5(b); p1-supplement 5(b)", "T", "C", "", "", ""),
("1.02w-2", "1.02w", "Translation y = f(x + a).",
 "", "2/jun2018/2(i) 2/jun2019/3(b) 2/specimen/1(a)(i) 2/jun2024/4(b)", "p2-claude 3(d)", "T", "C", "", "", ""),
("1.02w-3", "1.02w", "Stretch y = a f(x) parallel to the y-axis, including a = −1 (reflection in the x-axis).",
 "...for any real a.",
 "2/jun2018/2(ii) 2/jun2019/3(c) 2/specimen/1(a)(ii) 2/specimen/1(b)(i) 2/jun2023/5(a)", "p1-supplement 1(c); p2-combo-b 4(a)", "T", "C", "", "", ""),
("1.02w-4", "1.02w", "Stretch y = f(ax) parallel to the x-axis, including a = −1 (reflection in the y-axis).",
 "...for any real a.",
 "2/jun2024/4(a) 2/jun2025/6(a) 1/nov2021/3(b) 2/specimen/1(b)(ii)", "p2-combo-b 1(a); p2-combo-b 4(a)", "T", "C", "", "", ""),

# ---------------- 1.03 Coordinate geometry ----------------
("1.03a-1", "1.03a", "Equation of a straight line in the forms y = mx + c, y − y₁ = m(x − x₁), ax + by + c = 0, from a gradient and point or two points.",
 "Learners should be able to form the equation given a graph of the line, the gradient and one point, or at least two points.",
 "2/jun2025/1 2/nov2021/3(a) 2/jun2023/6(d)", "p2-claude 2(b); p1-claude 2(b)", "T", "C", "", "", ""),
("1.03a-2", "1.03a", "Draw a straight line given its equation.",
 "Learners should be able to draw a straight line given its equation.",
 "1/jun2022/3(b) 1/jun2026/2(b)", "", "T", "M",
 "Both real cases are 'draw the line on the given graph to solve an equation'. Ours has none (see 1.02q-1).", "medium",
 "Draw y = 2 − x on the printed graph of y = x² − 4x + 3 and use it to solve x² − 3x + 1 = 0."),
("1.03a-3", "1.03a", "Midpoint of a line segment.",
 "", "2/jun2023/6(c) 2/jun2024/8(a) 1/jun2024/2(a)", "p2-combo-b 6(b)", "T", "P",
 "Ours uses a midpoint only inside working (chord of a circle); no part asks for one.", "low",
 "Find the midpoint of A(4, 8) and B(6, p), then the perpendicular bisector of AB."),
("1.03a-4", "1.03a", "Distance between two points.",
 "", "2/jun2023/6(a) 1/jun2024/2(b)", "p1-combo-a 3(b); p1-combo-b 4", "T", "C", "", "", ""),
("1.03a-5", "1.03a", "Point of intersection of two lines.",
 "", "2/nov2021/7(b) 1/jun2025/8", "p1-combo-a 3(a)", "T", "C", "", "", ""),
("1.03b-1", "1.03b", "Parallel lines: m₁ = m₂.",
 "", "2/jun2019/5(c) 2/specimen/8", "", "T", "M",
 "Our papers use parallel vectors but never the gradient condition for parallel lines.", "medium",
 "Find the line through (2, −1) parallel to 3x − 4y = 7, or use parallel sides to show ABCD is a trapezium."),
("1.03b-2", "1.03b", "Perpendicular lines: m₁m₂ = −1 (normals, perpendicular bisectors).",
 "", "2/jun2025/1 2/jun2024/8(c) 1/nov2020/2(b)", "p1-claude 2(b); p2-claude 2(b); p1-combo-b 6(b)", "T", "C", "", "", ""),
("1.03c-1", "1.03c", "Straight-line models in context.",
 "These problems may be presented within realistic contexts.",
 "2/nov2021/3(a) 2/nov2021/3(b)", "p1-supplement 2(a)", "T", "C", "", "", ""),
("1.03c-2", "1.03c", "Average rate of change (the gradient of a straight-line model, or of a chord, interpreted in context).",
 "...including average rates of change.",
 "2/nov2021/3(a)", "p1-supplement 2(a)", "P", "P",
 "The gradient of a linear model has been found, but no question asks for or interprets an 'average rate of change' between two times.",
 "medium", "A population is 2400 in 2010 and 3150 in 2025. Find the average rate of change and say what it means; compare it with the rate given by a curved model."),
("1.03d-1", "1.03d", "Equation of a circle (x − a)² + (y − b)² = r² from centre and radius.",
 "Learners should be able to form the equation given its centre and radius.",
 "2/jun2023/6(e) 2/nov2020/6 1/jun2018/8", "p1-supplement 3(a)", "T", "C", "", "", ""),
("1.03d-2", "1.03d", "Draw a circle given its equation.",
 "Learners should be able to draw a circle given its equation.",
 "", "", "N", "M", "Never asked. Low value: it is a by-product of finding centre and radius.", "low",
 "Sketch the circle x² + y² − 6x + 4y = 12, showing its centre and where it meets the axes."),
("1.03e-1", "1.03e", "Complete the square to find the centre and radius of a circle.",
 "", "1/jun2019/2 1/jun2025/3(b) 2/jun2022/4 2/nov2021/7(a)", "p2-claude 2(a); p1-combo-a 3(a); p2-combo-b 6(a)", "T", "C", "", "", ""),
("1.03f-1", "1.03f", "Circle property: the angle in a semicircle is a right angle.",
 "", "1/jun2019/6(b) 1/specimen/2(a)", "", "T", "M",
 "No question of ours uses the angle in a semicircle (or a diameter).", "high",
 "AB is a diameter of a circle; given A, B and a point C on the circle with an unknown coordinate, use the right angle at C to find it, or find the circle through three points."),
("1.03f-2", "1.03f", "Circle property: the perpendicular from the centre to a chord bisects the chord.",
 "", "2/jun2023/6(f)", "p2-combo-b 6(b)", "P", "C",
 "Real papers use it only indirectly (a line of symmetry through the centre).", "", ""),
("1.03f-3", "1.03f", "Circle property: the tangent is perpendicular to the radius at the point of contact.",
 "", "1/specimen/2(b) 1/jun2018/8 2/nov2020/6 1/jun2023/8", "p2-claude 2(b); p1-combo-a 3(a); p1-combo-a 3(b)", "T", "C", "", "", ""),
("1.03f-4", "1.03f", "Decide whether a line and a circle intersect (discriminant or distance from centre).",
 "Learners should also be able to investigate whether or not a line and a circle ... intersect.",
 "1/jun2022/7(a) 1/jun2022/7(b)", "p2-combo-b 6(a)", "T", "C", "", "", ""),
("1.03f-5", "1.03f", "Decide whether two circles intersect, touch or are separate.",
 "...or two circles intersect.",
 "1/jun2024/8", "", "T", "M",
 "Examined once; we have no two-circle question.", "high",
 "Compare the distance between centres with the sum and difference of the radii to decide whether two given circles meet, touch or do not meet."),

# ---------------- 1.04 Binomial ----------------
("1.04a-1", "1.04a", "Binomial expansion of (a + bx)ⁿ for positive integer n: full expansion or first terms.",
 "e.g. Find the coefficient of the x³ term in the expansion of (2 − 3x)⁷.",
 "1/nov2020/4(a) 2/jun2019/4(a) 2/jun2023/4(a) 1/specimen/10(a)", "p1-claude 5(a); p2-combo-a 5(a)", "T", "C", "", "", ""),
("1.04a-2", "1.04a", "Find a single term or coefficient.",
 "", "1/jun2022/1 1/jun2025/5(a) 1/jun2024/4(a)", "p1-combo-b 2", "T", "C", "", "", ""),
("1.04a-3", "1.04a", "Product of an expansion with another bracket; find an unknown constant from a coefficient.",
 "", "2/jun2019/4(b) 2/jun2023/4(b) 1/specimen/10(b)", "p1-claude 5(b); p1-combo-b 2", "T", "C", "", "", ""),
("1.04a-4", "1.04a", "Notation n!, ⁿCᵣ, (n r); ⁿC₀ = ⁿCₙ = 1; 0! = 1; calculate binomial coefficients and use their symmetry.",
 "Learners should be able to calculate binomial coefficients. They should also know that 0! = 1.",
 "1/jun2025/5(b)(i) 1/jun2025/5(b)(ii)", "p1-supplement 7(c)", "P", "P",
 "Symmetry ⁿCᵣ = ⁿCₙ₋ᵣ was examined once. No question asks students to work with n! or 0! directly.",
 "low", "Show that ⁿC₂ = n(n − 1)/2 and solve ⁿC₂ = 45; or explain why ⁿC₀ = 1 using 0! = 1."),
("1.04a-5", "1.04a", "Link binomial coefficients to Pascal's triangle.",
 "They should also know the relationship of the binomial coefficients to Pascal's triangle.",
 "", "", "N", "M", "Never asked directly.", "low",
 "Write down row 6 of Pascal's triangle and use it to expand (1 + 2x)⁶."),
("1.04a-6", "1.04a", "Use an expansion to approximate or evaluate a number (e.g. 1.99⁶, 1002⁴).",
 "Not stated in the AS guidance; a standard use of the expansion.",
 "1/nov2020/4(b)", "p2-combo-a 5(b); p2-combo-a 5(c)", "P", "C",
 "Real papers have only used it for an exact value (1002⁴), never for an approximation with small x.", "", ""),
("1.04b-1", "1.04b", "Link between binomial coefficients and binomial probabilities ((q + p)ⁿ).",
 "Understand and know the link to binomial probabilities.",
 "1/jun2022/9(a)(ii) 1/nov2021/12(a) 1/jun2024/4(b)(i) 1/specimen/10(c)", "p1-supplement 7(b); p1-supplement 7(c); p1-combo-b 11(a)", "T", "C", "", "", ""),

# ---------------- 1.05 Trigonometry ----------------
("1.05a-1", "1.05a", "Sine, cosine and tangent for all arguments (signs and values for obtuse and reflex angles).",
 "Understand and use the definitions of sine, cosine and tangent for all arguments.",
 "2/jun2024/2(a) 1/jun2024/3 1/jun2019/6(b)", "p2-combo-a 3; p1-combo-b 1(a); p1-supplement 4(b)", "T", "C", "", "", ""),
("1.05b-1", "1.05b", "Sine rule.",
 "", "1/nov2021/1(c) 2/jun2018/1(i)", "p2-combo-a 3; p1-claude 3(a)", "T", "C", "", "", ""),
("1.05b-2", "1.05b", "Cosine rule.",
 "", "1/nov2021/1(b) 2/jun2024/2(b) 2/jun2025/3(a) 2/nov2020/1(a) 1/specimen/3", "p1-combo-a 6(a); p1-combo-b 1(a)", "T", "C", "", "", ""),
("1.05b-3", "1.05b", "Ambiguous case of the sine rule (two possible triangles).",
 "Questions may ... require the use of the ambiguous case of the sine rule.",
 "2/jun2018/1(i)", "p1-claude 3(a)", "T", "C", "", "", ""),
("1.05b-4", "1.05b", "Bearings in sine and cosine rule problems.",
 "Questions may include the use of bearings.",
 "", "", "N", "M",
 "Named in the spec, never examined, and none of our papers uses a bearing (the coastguard question gives an angle, not a bearing).", "high",
 "A ship sails 12 km on a bearing of 065°, then 8 km on a bearing of 140°. Find its distance and bearing from the start."),
("1.05c-1", "1.05c", "Area of a triangle ½ab sin C.",
 "", "1/nov2021/1(a) 2/jun2025/3(c) 2/jun2022/7(c)", "p1-combo-a 6(b); p1-claude 3(b); p1-supplement 3(c)", "T", "C", "", "", ""),
("1.05c-2", "1.05c", "Use a given area to find an unknown side or angle (two possible angles).",
 "", "2/jun2018/1(ii) 1/jun2024/3 2/jun2024/2(a) 1/jun2019/6(a)", "p2-combo-a 3", "T", "C", "", "", ""),
("1.05f-1", "1.05f", "Sketch and use the graphs of y = sin x, cos x, tan x (shape, intercepts, asymptotes of tan).",
 "Understand and use the sine, cosine and tangent functions, their graphs...",
 "2/jun2019/6(b)", "p2-combo-b 2(b)", "P", "P",
 "Graphs are always given; nobody has been asked to sketch a trig graph (or a transformed one such as y = 2 sin(x + 30°)).", "medium",
 "Sketch y = cos(x − 60°) for 0° ≤ x ≤ 360°, giving the intercepts, and use it to state the number of solutions of cos(x − 60°) = 0.3."),
("1.05f-2", "1.05f", "Symmetries and periodicity (all solutions in a range, period of a model).",
 "...their graphs, symmetries and periodicities.",
 "2/jun2023/3(b) 2/jun2024/7(a)(ii) 2/jun2024/7(b)", "p1-supplement 4(a); p1-supplement 4(b)", "T", "C", "", "", ""),
("1.05f-3", "1.05f", "Maximum and minimum of a trigonometric model a + b cos(kx).",
 "", "2/jun2023/3(a)(i) 2/jun2023/3(a)(ii) 2/jun2024/7(a)(i)", "p1-supplement 4(a); p1-supplement 4(c)", "T", "C", "", "", ""),
("1.05f-4", "1.05f", "Exact values of sin and cos for 0°, 30°, 45°, 60°, 90°, 180° and multiples; tan for 0°, 30°, 45°, 60°, 180° and multiples.",
 "", "1/jun2019/6(a) 1/jun2018/3(ii) 1/nov2021/1(a)", "p2-combo-b 2(a); p1-combo-b 1(a)", "T", "C", "", "", ""),
("1.05j-1", "1.05j", "Identities tan θ ≡ sin θ/cos θ and sin²θ + cos²θ ≡ 1 in solving equations.",
 "", "1/jun2022/4(b) 2/jun2018/7(i) 2/nov2021/5(a)", "p2-combo-a 4; p2-combo-b 2(a)", "T", "C", "", "", ""),
("1.05j-2", "1.05j", "Simple trigonometric proofs (prove an identity).",
 "In particular, these identities may be used in ... simple trigonometric proofs.",
 "1/jun2023/1(a) 1/jun2025/4(a) 1/nov2020/3(b)", "p2-claude 4(a)", "T", "C", "", "", ""),
("1.05j-3", "1.05j", "Find an exact value of sin from cos (or the reverse) using sin² + cos² = 1.",
 "", "2/jun2022/7(b) 2/jun2025/3(b) 1/jun2024/3", "p1-supplement 3(c)", "T", "C", "", "", ""),
("1.05o-1", "1.05o", "Simple trig equations in a given interval.",
 "e.g. sin θ = 0.5 for 0 ≤ θ < 360°.",
 "1/jun2022/4(a) 1/jun2023/1(b)", "p1-supplement 4(b); p2-combo-b 2(a)", "T", "C", "", "", ""),
("1.05o-2", "1.05o", "Quadratic equations in sin θ, cos θ or tan θ.",
 "e.g. 6 sin²θ + cos θ − 4 = 0.",
 "1/jun2022/4(b) 2/specimen/2 1/nov2020/3(a)", "p2-claude 3(c); p2-combo-a 4", "T", "C", "", "", ""),
("1.05o-3", "1.05o", "Equations involving multiples of the unknown angle (tan 3θ, sin 2x).",
 "", "1/jun2018/3(ii) 1/jun2025/4(b) 2/nov2021/5(b) 2/jun2018/7(ii)", "p2-claude 4(b); p2-combo-a 4", "T", "C", "", "", ""),
("1.05o-4", "1.05o", "Trig equations on an interval that includes negative angles (e.g. −180° < θ < 180°).",
 "e.g. tan 3θ = −1 for −180° < θ < 180°.",
 "", "", "N", "M",
 "Every real and practice interval starts at 0°. The spec's own example uses −180° to 180°.", "medium",
 "Solve tan 3θ = −1 for −180° < θ < 180° (six solutions; students often miss the negative ones)."),

# ---------------- 1.06 Exponentials and logarithms ----------------
("1.06a-1", "1.06a", "The function aˣ (a > 0) and its graph, including 0 < a < 1.",
 "Know and use the function aˣ and its graph, where a is positive.",
 "2/jun2023/5(a)", "", "P", "M",
 "Only examined as a stretch of 2^(3x). No one has sketched y = aˣ or y = (½)ˣ, real or ours.", "medium",
 "Sketch y = 3ˣ and y = (1/3)ˣ on the same axes, giving the common point; explain why both stay above the x-axis."),
("1.06a-2", "1.06a", "The function eˣ and its graph.",
 "Know and use the function eˣ and its graph.",
 "2/jun2025/8(a)", "p1-supplement 5(a); p1-supplement 5(c)", "P", "C",
 "Real papers solve equations in eˣ but have never asked for a sketch of y = eˣ.", "", ""),
("1.06a-3", "1.06a", "Compare two models (e.g. two population models), or models in biological or financial contexts.",
 "Examples may include the comparison of two population models or models in a biological or financial context.",
 "1/jun2022/6(b)(i) 1/jun2026/7(a)", "p1-supplement 2(b); p1-supplement 2(c)", "T", "C", "", "", ""),
("1.06b-1", "1.06b", "Gradient of e^(kx) is k e^(kx).",
 "", "1/jun2019/7(a) 1/jun2023/4(b) 2/jun2024/5(a)", "p1-supplement 2(b); p1-combo-a 5(a)", "T", "C", "", "", ""),
("1.06b-2", "1.06b", "Why the exponential model suits many applications (rate of change proportional to the amount).",
 "...and hence understand why the exponential model is suitable in many applications.",
 "2/specimen/3(a) 2/jun2018/6(iii)", "p1-supplement 2(b)", "T", "P",
 "Ours compares two rates but never asks 'what does this model say about the rate of change of N?'.", "medium",
 "For N = 400e^(0.3t), show that dN/dt = 0.3N and explain what this means about the growth."),
("1.06c-1", "1.06c", "Definition of log_a x; convert between index and log form.",
 "a = b^c ⇔ c = log_b a.",
 "1/jun2025/6(b) 2/jun2022/6(b) 2/jun2019/8(a)", "p2-claude 5; p1-combo-b 3", "T", "C", "", "", ""),
("1.06c-2", "1.06c", "The values log_a a = 1 and log_a 1 = 0 (e.g. where a log curve meets the x-axis).",
 "", "2/jun2022/6(a)", "p2-claude 5", "T", "P",
 "Used inside working only.", "low", "State where y = 3 log₂(x − 1) meets the x-axis."),
("1.06c-3", "1.06c", "Domain of log: log_a x only for x > 0 (reject invalid roots).",
 "...definition of log_a x (for x > 0)...",
 "2/jun2022/6(c) 2/jun2019/8(b)", "p2-claude 5; p1-combo-b 3", "T", "C", "", "", ""),
("1.06d-1", "1.06d", "The function ln x and its graph.",
 "", "2/nov2020/2(a) 2/jun2025/6(a)", "p1-supplement 5(a); p1-supplement 5(b); p2-combo-b 4(a)", "T", "C", "", "", ""),
("1.06e-1", "1.06e", "ln x as the inverse of eˣ in solving equations; ln e = 1, ln 1 = 0.",
 "", "1/jun2023/4(a) 1/jun2022/6(a)(ii) 2/nov2020/4(c)(i)", "p2-combo-b 3(a); p1-combo-a 5(b)", "T", "C", "", "", ""),
("1.06f-1", "1.06f", "Laws of logarithms (add, subtract, power) to solve equations and simplify.",
 "[Change of base is excluded.]",
 "1/jun2024/1 1/jun2025/6(a) 2/jun2019/8(a)", "p2-claude 5; p1-combo-b 3; p2-combo-b 4(b)", "T", "C", "", "", ""),
("1.06f-2", "1.06f", "Power law with negative or fractional k, e.g. −log x = log(1/x), −½ log x = log(1/√x).",
 "(including, for example, k = −1 and k = −½).",
 "1/jun2025/6(b) 2/nov2020/4(c)(ii)", "", "P", "M",
 "Only touched (log_y(1/8) = −3/2). No question asks students to simplify with k = −1 or −½.", "low",
 "Write 2 ln 3 − ½ ln 16 − ln(1/2) as a single logarithm."),
("1.06g-1", "1.06g", "Solve aˣ = b using logarithms.",
 "", "1/jun2023/4(a) 2/specimen/3(c) 1/jun2026/7(b)", "p1-claude 6(d); p1-combo-a 5(b)", "T", "C", "", "", ""),
("1.06g-2", "1.06g", "Equations that reduce to aˣ = b, including two different bases (e.g. 2ˣ = 3^(2x − 1)).",
 "Either by reduction to the form aˣ = b or by taking logarithms of both sides.",
 "1/nov2020/6(c) 2/jun2023/5(b)", "p2-combo-b 3(a)", "T", "P",
 "Ours has hidden quadratics in eˣ but no equation with two different bases.", "medium",
 "Find the exact solution of 5^(x+1) = 3^(2x)."),
("1.06h-1", "1.06h", "y = kbˣ: plot log y against x; gradient log b, intercept log k.",
 "Reduce equations of these forms to a linear form.",
 "1/jun2022/6(b)(i) 2/specimen/5(a)", "p1-claude 6(a)", "T", "C", "", "", ""),
("1.06h-2", "1.06h", "y = axⁿ: plot log y against log x; gradient n, intercept log a.",
 "", "1/nov2021/7(a) 1/nov2021/7(b)", "p2-combo-a 6(a)", "T", "C", "", "", ""),
("1.06h-3", "1.06h", "Estimate the parameters from experimental data (plot points, line of best fit, or calculator functions).",
 "...estimate values of a and n, or k and b, by drawing graphs using given experimental data and using appropriate calculator functions.",
 "1/jun2022/6(b)(ii) 1/jun2022/6(b)(iii) 2/specimen/5(b)", "p1-claude 6(b); p2-combo-a 6(a)", "T", "C", "", "", ""),
("1.06i-1", "1.06i", "Exponential growth and decay models: evaluate, solve for time, interpret constants (initial value, long-term value).",
 "Examples include population growth, drug concentration decay.",
 "2/jun2018/6(i) 2/jun2018/6(ii) 2/jun2018/6(iv) 1/jun2022/6(a)(ii) 2/specimen/3(b) 2/specimen/3(c)", "p1-claude 6(c); p1-combo-a 5(a); p1-combo-a 5(b)", "T", "C", "", "", ""),
("1.06i-2", "1.06i", "Continuous compound interest using e.",
 "Examples may include the use of e in continuous compound interest.",
 "1/jun2026/7(a)", "", "P", "M",
 "Real papers have only used annual (discrete) compound interest. Neither real nor ours uses e for interest.", "medium",
 "£2000 is invested at 4% a year compounded continuously, A = 2000e^(0.04t). Find when it doubles; compare with annual compounding."),
("1.06i-3", "1.06i", "Radioactive decay: half-life and doubling time.",
 "Examples may include ... radioactive decay.",
 "", "", "N", "M",
 "Never examined; listed in data/gaps.json with seen = 0. Not in our papers.", "high",
 "m = 80e^(−kt) and the half-life is 5.3 years. Find k exactly, then the mass after 20 years."),
("1.06i-4", "1.06i", "Limitations and refinements of exponential models.",
 "Includes consideration of limitations and refinements of exponential models.",
 "2/specimen/3(d) 2/jun2018/6(v) 2/specimen/5(c)", "p1-claude 6(d); p2-combo-a 6(c)", "T", "C", "", "", ""),

# ---------------- 1.07 Differentiation ----------------
("1.07a-1", "1.07a", "The derivative as the gradient of the tangent at a general point.",
 "", "1/nov2021/2 2/jun2025/4(a)", "p1-claude 2(a); p1-supplement 2(b)", "T", "C", "", "", ""),
("1.07b-1", "1.07b", "Gradient of the tangent as the limit of the gradient of a chord (e.g. chord gradients from x = 2 to x = 2 + h, then h → 0).",
 "The gradient of the tangent at a point where x = a as the limit of the gradient of a chord as x tends to a.",
 "1/jun2026/5(b) 2/nov2021/4", "p2-claude 6; p2-combo-a 2(a)", "P", "P",
 "Only through first-principles algebra. No question asks for numerical chord gradients that approach the tangent gradient.", "medium",
 "Find the gradient of the chord from P(2, 8) to Q(2 + h, (2 + h)³); show how it behaves as h → 0 and hence state the gradient at P."),
("1.07b-2", "1.07b", "Gradient as a rate of change of y with respect to x; notations dy/dx and f′(x).",
 "", "1/nov2021/2 2/specimen/3(a)", "p1-supplement 2(b)", "T", "C", "", "", ""),
("1.07c-1", "1.07c", "Sketch the gradient function for a given curve.",
 "", "1/jun2023/3(a) 2/jun2022/5(a)(ii)", "p1-supplement 1(e)", "T", "C", "", "", ""),
("1.07c-2", "1.07c", "Deduce features of a curve from a graph of its gradient function.",
 "", "2/jun2022/5(b) 2/nov2021/6(b)", "p2-combo-b 5(a); p2-combo-b 5(b)", "T", "C", "", "", ""),
("1.07d-1", "1.07d", "Second derivatives; notations f″(x) and d²y/dx².",
 "", "1/jun2019/1(b) 1/specimen/1(b) 1/jun2023/3(b)", "p1-claude 7(b); p2-combo-a 7(a)", "T", "C", "", "", ""),
("1.07e-1", "1.07e", "The second derivative as the rate of change of gradient (e.g. where a curve is steepest, gradient increasing or decreasing).",
 "e.g. for distinguishing between maximum and minimum points.",
 "2/nov2021/6(a) 1/jun2023/3(b)", "p1-combo-b 6(b)", "P", "C",
 "Real papers use it only to classify stationary points or state a constant gradient.", "", ""),
("1.07g-1", "1.07g", "Differentiation from first principles for small positive integer powers, with the limit notation.",
 "f′(x) = lim (h→0) [f(x + h) − f(x)]/h. [Integer powers greater than 4 are excluded.]",
 "1/jun2026/5(b) 2/jun2022/8(a) 2/nov2021/4 2/specimen/7", "p2-claude 6; p2-combo-a 2(a)", "T", "C", "", "", ""),
("1.07i-1", "1.07i", "Differentiate xⁿ for rational n, with constant multiples, sums and differences.",
 "", "1/jun2019/1(a) 1/nov2020/1(a) 2/nov2021/8(a)", "p1-claude 2(a); p1-combo-a 1(a); p2-combo-a 7(a)", "T", "C", "", "", ""),
("1.07m-1", "1.07m", "Gradient at a point and the equation of a tangent.",
 "", "1/jun2019/7(b) 1/nov2021/9 2/jun2024/5(b)", "p1-claude 2(b); p2-combo-a 2(b)", "T", "C", "", "", ""),
("1.07m-2", "1.07m", "Equation of a normal.",
 "", "2/nov2020/3 2/nov2021/8(a) 2/jun2023/7(a) 2/jun2019/2(c)", "p1-claude 2(b); p1-combo-b 6(b)", "T", "C", "", "", ""),
("1.07n-1", "1.07n", "Find stationary points.",
 "", "1/jun2019/4(a) 1/jun2023/6(b) 1/jun2024/5(a)", "p1-combo-a 1(a); p1-combo-b 6(a)", "T", "C", "", "", ""),
("1.07n-2", "1.07n", "Classify stationary points using the second derivative.",
 "Classification may involve use of the second derivative...",
 "1/jun2023/6(c) 1/jun2024/5(b) 1/specimen/4(b)", "p1-claude 7(b); p2-combo-a 7(a)", "T", "C", "", "", ""),
("1.07n-3", "1.07n", "Classify stationary points by the first derivative (sign change) or other methods.",
 "...or first derivative or other methods.",
 "", "p2-combo-b 5(a)", "N", "C",
 "Real papers always allow or expect the second derivative; none forces the sign-change method.", "", ""),
("1.07n-4", "1.07n", "Optimisation in context (set up a function, find and justify a maximum or minimum).",
 "", "1/jun2026/6(b)(i) 2/nov2020/7(b) 1/nov2021/5(b)", "p1-claude 7(b); p2-combo-a 7(a); p2-combo-a 7(b)", "T", "C", "", "", ""),
("1.07o-1", "1.07o", "Where a function is increasing or decreasing (sign of dy/dx).",
 "", "1/jun2018/4(a)(ii) 1/jun2024/5(c)", "p1-supplement 1(f); p1-combo-a 1(b)", "T", "C", "", "", ""),

# ---------------- 1.08 Integration ----------------
("1.08a-1", "1.08a", "Fundamental theorem of calculus: integration as the reverse of differentiation; the terms definite and indefinite.",
 "∫f(x) dx = F(x) + c ⇔ f(x) = d/dx(F(x)). Includes understanding and using the terms indefinite and definite.",
 "1/jun2022/5(a) 2/nov2020/10(c)", "p2-claude 7(a); p2-combo-b 5(b)", "T", "C", "", "", ""),
("1.08b-1", "1.08b", "Integrate xⁿ (n ≠ −1) with sums, differences and constant multiples.",
 "", "1/jun2018/4(b) 1/nov2020/1(b) 1/specimen/5(b)(i)", "p2-combo-b 7(a); p2-claude 7(a)", "T", "C", "", "", ""),
("1.08b-2", "1.08b", "Find the constant of integration (curve through a point).",
 "e.g. find the equation of the curve through (−1, 2) for which dy/dx = 2x + 1.",
 "1/jun2022/5(a) 1/jun2024/6 2/nov2021/6(b)", "p2-claude 7(a); p2-combo-b 5(b)", "T", "C", "", "", ""),
("1.08d-1", "1.08d", "Evaluate definite integrals (including unknown limits or constants).",
 "", "1/jun2025/2 2/jun2023/8 1/jun2022/5(b)", "p2-claude 7(a); p2-combo-b 7(a)", "T", "C", "", "", ""),
("1.08e-1", "1.08e", "Area between a curve, the x-axis and two ordinates (region above the axis).",
 "This area is defined to be that enclosed by a curve, the x-axis and two ordinates.",
 "2/jun2018/8 2/jun2025/7(b)", "p2-combo-b 7(a); p2-claude 7(c)", "T", "C", "", "", ""),
("1.08e-2", "1.08e", "Areas partly below and partly above the x-axis, or entirely below.",
 "Areas may be included which are partly below and partly above the x-axis, or entirely below the x-axis.",
 "1/jun2023/5 1/nov2020/5(c) 1/specimen/5(b)(ii) 2/jun2019/7 2/jun2024/6", "p2-claude 11(b); p2-combo-a 10(b)", "T", "P",
 "Ours meets the idea only as total distance in kinematics. No pure question has a region below the x-axis.", "high",
 "Find the total area enclosed between y = x(x − 2)(x − 4) and the x-axis, showing detailed reasoning."),
("1.08e-3", "1.08e", "Area between a curve and a line (combine an integral with a triangle or trapezium, or subtract).",
 "A combination of 1.08e with straight-line geometry.",
 "2/nov2021/8(c) 2/jun2022/6(d)", "p1-combo-a 4; p2-claude 7(c); p2-combo-b 7(b)", "T", "C", "", "", ""),

# ---------------- 1.10 Vectors ----------------
("1.10a-1", "1.10a", "Vectors in two dimensions in i, j form and column form; notation AB (with arrow) and bold a.",
 "Learners should be able to use vectors expressed as xi + yj or as a column vector.",
 "1/nov2021/4(a) 1/jun2024/2(a)", "p1-claude 4(a); p1-combo-b 4", "T", "C", "", "", ""),
("1.10a-2", "1.10a", "Difference between a scalar and a vector (and showing it when writing by hand).",
 "Learners should know the difference between a scalar and a vector, and should distinguish between them carefully when writing by hand.",
 "1/nov2021/4(b)", "", "P", "M",
 "Never asked as a question in its own right in either set.", "low",
 "State which of the following are vectors and which are scalars: speed, displacement, |a|, 3a, mass, force."),
("1.10c-1", "1.10c", "Magnitude of a vector, |a| and |OA| notation.",
 "", "1/jun2024/2(b) 2/specimen/4(b) 2/jun2019/5(b)", "p1-claude 4(a); p1-claude 4(c)", "T", "C", "", "", ""),
("1.10c-2", "1.10c", "Direction of a vector as the angle with the positive x-axis, in the interval [0°, 360°).",
 "The direction of a vector will be taken to be in the interval [0°, 360°).",
 "1/jun2023/2(b) 1/jun2024/2(c)", "p1-claude 4(a); p2-claude 8(b); p2-combo-a 8(a)", "T", "C", "", "", ""),
("1.10c-3", "1.10c", "Convert from magnitude-direction form to component form (e.g. a force of 10 N at 150°).",
 "...convert between component form and magnitude/direction form.",
 "", "", "N", "M",
 "Every real and practice vector is given in components. The reverse conversion (r cos θ, r sin θ) has never been asked.", "high",
 "A force of 12 N acts at 210° to the positive x-axis. Write it in the form ai + bj, then find the resultant with (3i + 4j) N."),
("1.10d-1", "1.10d", "Add vectors and multiply by scalars algebraically.",
 "", "1/nov2021/4(a) 1/jun2018/7(a)(i)", "p1-claude 4(b); p1-combo-a 2(a)", "T", "C", "", "", ""),
("1.10d-2", "1.10d", "Geometric interpretation: scaling, parallel vectors, collinearity, ratios along a line.",
 "i.e. either a scaling of a single vector or a displacement from one position to another by adding vectors.",
 "1/jun2023/2(a)(i) 1/jun2023/2(a)(ii) 1/jun2025/7(b) 1/jun2018/7(b)", "p1-claude 4(b); p1-combo-b 4", "T", "C", "", "", ""),
("1.10d-3", "1.10d", "Add vectors diagrammatically (triangle of vectors).",
 "Be able to add vectors diagrammatically ... often in the form of a triangle of vectors.",
 "1/jun2025/7(a)", "", "P", "M",
 "Done implicitly in route-finding through a parallelogram; never as a drawing.", "low",
 "Draw a diagram to show a + b and a − b for given vectors a and b, and use it to find |a − b|."),
("1.10e-1", "1.10e", "Position vectors.",
 "", "1/jun2024/2(a) 2/jun2019/5(a) 1/jun2026/4(a)", "p1-claude 4(a); p1-combo-a 2(a); p1-combo-b 4", "T", "C", "", "", ""),
("1.10e-2", "1.10e", "Vocabulary: displacement, component, resultant, parallel and equal vectors.",
 "Learners should understand the meaning of displacement vector, component vector, resultant vector, parallel vector, equal vector and unit vector.",
 "2/specimen/4(a) 2/specimen/11(a)", "p1-combo-b 4; p2-claude 8(b)", "T", "C", "", "", ""),
("1.10e-3", "1.10e", "Unit vectors (find a unit vector in a given direction).",
 "...and unit vector.",
 "", "", "N", "M",
 "Never examined (data/gaps.json seen = 0). Ours only says 'i and j are unit vectors'.", "medium",
 "Find a unit vector in the direction of 3i − 4j; hence find the vector of magnitude 15 in that direction."),
("1.10f-1", "1.10f", "Distance between two points given by position vectors.",
 "The distance between ai + bj and ci + dj is √((c − a)² + (d − b)²).",
 "1/jun2024/2(b) 2/jun2019/5(b)", "p1-claude 4(c); p1-combo-b 4", "T", "C", "", "", ""),
("1.10g-1", "1.10g", "Vectors to solve problems in pure mathematics and in context, including forces.",
 "", "1/jun2018/7(b) 2/jun2019/5(c) 2/specimen/11(a)", "p1-claude 4(b); p1-combo-b 4; p2-claude 8(a)", "T", "C", "", "", ""),

# ---------------- 2.01 Sampling ----------------
("2.01a-1", "2.01a", "The terms population and sample.",
 "", "1/jun2018/9(ii) 1/specimen/8(a)", "p1-claude 12(d)", "T", "C", "", "", ""),
("2.01b-1", "2.01b", "Use samples to make informal inferences about the population.",
 "", "1/jun2024/12(d) 1/specimen/13(b)(i)", "p1-claude 9(c); p1-combo-a 8(b)", "T", "C", "", "", ""),
("2.01c-1", "2.01c", "Simple random sampling (procedure, using random numbers).",
 "", "1/specimen/8(b) 1/nov2021/10(c)(i) 1/nov2021/10(c)(ii)", "p1-supplement 7(a)", "T", "C", "", "", ""),
("2.01c-2", "2.01c", "Opportunity sampling.",
 "", "1/jun2024/13(a) 1/specimen/8(a)", "p1-claude 12(d)", "T", "C", "", "", ""),
("2.01c-3", "2.01c", "Assume the population is large enough to sample without replacement (effect on independence / the binomial model).",
 "When considering random samples, learners may assume that the population is large enough to sample without replacement unless told otherwise.",
 "1/jun2023/11(c)(ii) 1/jun2024/13(c)", "", "T", "M",
 "Examined twice in real papers; no practice question asks it.", "high",
 "The sample of 40 was chosen without replacement from 600 students. Explain whether this invalidates the binomial model."),
("2.01d-1", "2.01d", "Select or critique a sampling technique in context (bias, representativeness).",
 "", "1/jun2022/9(c) 1/jun2024/13(a) 1/jun2026/11(b)(ii) 1/specimen/8(a)", "p1-claude 12(d)", "T", "C", "", "", ""),
("2.01d-2", "2.01d", "Different samples can lead to different conclusions (sampling variability; effect of sample size).",
 "...including understanding that different samples can lead to different conclusions about the population.",
 "", "", "N", "M",
 "Named in the content statement, never examined, not in our papers (data/gaps.json seen = 0).", "high",
 "Two students each take a sample of 10 LAs and get very different mean percentages. Explain why, and how a larger sample would help."),
("2.01d-3", "2.01d", "Systematic sampling (critique).",
 "Familiar with (and able to critique in context) systematic, stratified, cluster and quota sampling, but not required to carry them out.",
 "", "", "N", "M", "Never examined; not in our papers.", "medium",
 "Every 20th customer leaving a shop is asked. State the name of this method and one reason it may not be random."),
("2.01d-4", "2.01d", "Stratified sampling (critique).",
 "", "1/jun2018/9(i)", "p1-combo-a 8(a)", "T", "C", "", "", ""),
("2.01d-5", "2.01d", "Cluster sampling (critique).",
 "", "", "", "N", "M", "Never examined; not in our papers.", "medium",
 "A council picks 3 schools at random and surveys every pupil in them. Name the method and give a disadvantage."),
("2.01d-6", "2.01d", "Quota sampling (critique).",
 "", "", "", "N", "M", "Never examined; not in our papers.", "medium",
 "An interviewer must survey 20 men and 20 women in a high street. Name the method and explain why it is not random."),

# ---------------- 2.02 Data presentation ----------------
("2.02a-1", "2.02a", "Interpret tables of single-variable data (including LDS tables and two-way tables).",
 "Be able to interpret tables and diagrams for single-variable data.",
 "1/nov2020/9(b) 1/jun2024/12(a) 1/jun2022/10(a)", "p1-claude 9(c); p1-combo-a 8(c); p1-combo-b 10(a)", "T", "C", "", "", ""),
("2.02a-2", "2.02a", "Vertical line charts.",
 "e.g. vertical line charts, dot plots, bar charts, stem-and-leaf diagrams, box-and-whisker plots, cumulative frequency diagrams and histograms.",
 "", "", "N", "M", "Never examined; not in our papers.", "low",
 "A vertical line chart shows the number of goals per match. Find the mode and median and describe the shape."),
("2.02a-3", "2.02a", "Dot plots.",
 "", "", "", "N", "M", "Never examined; not in our papers.", "low",
 "Two dot plots compare reaction times of two groups; compare their centres and spreads."),
("2.02a-4", "2.02a", "Bar charts (including comparing numbers and proportions).",
 "", "1/jun2025/10(a) 1/jun2025/10(b)", "", "T", "M",
 "Real jun2025 Q10 was built on two bar charts; we have none.", "medium",
 "Two bar charts show numbers using each method of travel in two LAs; decide which LA has the larger proportion of bus users."),
("2.02a-5", "2.02a", "Stem-and-leaf diagrams (including back-to-back).",
 "", "", "", "N", "M", "Never examined; not in our papers (gaps.json seen = 0).", "medium",
 "From a back-to-back stem-and-leaf diagram, find the median and quartiles of each group and compare them."),
("2.02a-6", "2.02a", "Box-and-whisker plots.",
 "", "", "p1-combo-b 9(a); p1-combo-b 9(b); p1-combo-b 9(c)", "N", "C",
 "Never examined in real papers (gaps.json seen = 0).", "", ""),
("2.02a-7", "2.02a", "Cumulative frequency diagrams (median, quartiles, percentiles, number above a value).",
 "", "", "", "N", "M", "Never examined; not in our papers (gaps.json seen = 0).", "high",
 "From a cumulative frequency graph of 120 commute times, estimate the median, IQR and the 90th percentile, and the number taking over 45 minutes."),
("2.02a-8", "2.02a", "Histograms with equal or unequal class widths.",
 "...histograms (with either equal or unequal class intervals).",
 "1/jun2019/8(a) 1/jun2023/10(a) 1/nov2020/8(a) 1/jun2026/10(a)", "p1-claude 10(a); p1-combo-b 10(c)", "T", "C", "", "", ""),
("2.02a-9", "2.02a", "Non-standard representations (e.g. radar diagrams, population pyramids, pictograms).",
 "Includes non-standard representations.",
 "1/jun2018/13(i) 1/jun2018/13(ii) 1/jun2018/13(iii)", "", "T", "M",
 "One real question used radar diagrams. Ours has no unfamiliar diagram type.", "medium",
 "A population pyramid (or radar chart) for two LAs is given; read off a value and compare the age profiles."),
("2.02b-1", "2.02b", "Area of a histogram bar represents frequency (frequency density); estimate within a class.",
 "Understand that area in a histogram represents frequency.",
 "1/jun2019/8(a) 1/nov2020/8(a) 1/nov2020/8(b) 1/jun2023/10(a) 1/jun2026/10(a)", "p1-claude 10(a); p1-combo-b 10(c)", "T", "C", "", "", ""),
("2.02b-2", "2.02b", "Link between histograms and probability distributions (proportion of area = probability for a randomly chosen item).",
 "Includes the link between histograms and probability distributions.",
 "", "p1-claude 10(a)", "N", "P",
 "No real question asks for a probability from a histogram. Ours estimates a count, not a probability.", "medium",
 "One runner is chosen at random. Use the histogram to estimate the probability that their time was under 25 minutes."),
("2.02b-3", "2.02b", "Advantages and disadvantages of different statistical diagrams, in context.",
 "Includes understanding, in context, the advantages and disadvantages of different statistical diagrams.",
 "1/jun2018/13(i) 1/jun2023/10(d) 1/jun2019/8(b)", "p1-claude 9(d)", "T", "C", "", "", ""),
("2.02c-1", "2.02c", "Interpret scatter diagrams for bivariate data.",
 "Learners may be asked to add to diagrams in order to interpret data, but not to draw complete scatter diagrams.",
 "1/jun2022/8(a) 1/jun2023/12(a) 1/jun2025/9(a) 1/nov2021/11(b)(i)", "p1-claude 9(a); p1-claude 9(b)", "T", "C", "", "", ""),
("2.02c-2", "2.02c", "Interpret a regression line (meaning of gradient and intercept; interpolation versus extrapolation; using it to predict).",
 "...scatter diagrams and regression lines... [Calculation of equations of regression lines is excluded.]",
 "", "", "N", "M",
 "Never examined; not in our papers.", "high",
 "The regression line of y on x is y = 2.3 + 0.41x. Interpret 0.41 in context, estimate y when x = 30, and say why the estimate at x = 90 is unreliable."),
("2.02c-3", "2.02c", "Recognise scatter diagrams with distinct sections of the population (sub-groups).",
 "...including recognition of scatter diagrams which include distinct sections of the population.",
 "1/specimen/11(b) 1/nov2021/11(c)(i)", "p1-claude 9(b)", "T", "P",
 "Ours picks out one unusual point, not a separate group with its own pattern.", "medium",
 "A scatter diagram shows two clusters (urban and rural LAs). Explain why the correlation of the whole set is misleading."),
("2.02c-4", "2.02c", "Add to a diagram to interpret data (plot an extra point, circle a group, draw y = x).",
 "Learners may be asked to add to diagrams in order to interpret data.",
 "1/nov2021/11(c)(i) 1/nov2021/11(d) 1/specimen/11(a)", "", "T", "M",
 "Real papers have asked this three times; ours never asks the student to mark anything on a diagram.", "medium",
 "On the scatter diagram, circle the points that are likely to be London boroughs and plot the extra point (34, 12)."),
("2.02d-1", "2.02d", "Informal interpretation of correlation (direction, strength, in context).",
 "", "1/jun2023/12(a) 1/nov2020/9(e) 1/jun2025/9(a)", "p1-claude 9(a)", "T", "C", "", "", ""),
("2.02e-1", "2.02e", "Correlation does not imply causation.",
 "", "1/jun2025/9(b) 1/nov2021/11(b)(ii)", "p1-supplement 7(d)", "T", "C", "", "", ""),
("2.02f-1", "2.02f", "Mean.", "", "1/jun2019/9(a) 1/jun2026/10(b)", "p1-claude 10(b); p1-combo-a 9(a)", "T", "C", "", "", ""),
("2.02f-2", "2.02f", "Median.", "", "1/jun2019/9(b) 1/jun2025/9(c)", "p1-combo-b 9(c)", "T", "C", "", "", ""),
("2.02f-3", "2.02f", "Mode (and modal class).", "", "", "", "N", "M",
 "Never examined; not in our papers.", "low", "State the modal class of a grouped table and explain why it may not represent the data well."),
("2.02f-4", "2.02f", "Quartiles and interquartile range.", "", "1/jun2025/9(c) 1/jun2025/9(d)", "p1-combo-b 9(a); p1-combo-b 9(b)", "T", "C", "", "", ""),
("2.02f-5", "2.02f", "Percentiles.", "", "", "", "N", "M",
 "Never examined; not in our papers.", "medium",
 "Estimate the 10th and 90th percentiles from a grouped table (interpolation) and the 10–90 percentile range."),
("2.02f-6", "2.02f", "Standard deviation: calculate and interpret.", "", "1/jun2022/8(b) 1/jun2023/10(b)(i) 1/jun2024/11(a)(ii)", "p1-claude 10(b); p1-combo-a 9(a)", "T", "C", "", "", ""),
("2.02f-7", "2.02f", "Variance (as the square of the standard deviation); standard deviation as the root mean square deviation from the mean.",
 "Includes understanding that standard deviation is the root mean square deviation from the mean.",
 "1/jun2023/7(a)(i) 1/jun2023/7(b)", "", "P", "M",
 "Only the jun2023 'variance is never negative' item. No practice question asks for a variance or the meaning of sd.", "low",
 "Find the variance of 4, 7, 7, 10, 12 from the definition (mean of squared deviations) and check it with Σx²/n − x̄²."),
("2.02f-8", "2.02f", "Compare distributions using mean and standard deviation (or median and IQR).",
 "Includes using the mean and standard deviation to compare distributions.",
 "1/jun2024/11(b) 1/jun2018/13(iii)", "p1-combo-b 9(b)", "T", "C", "", "", ""),
("2.02g-1", "2.02g", "Mean and standard deviation from a list of data (calculator statistics mode).",
 "", "1/jun2022/8(b)", "", "T", "M",
 "Ours uses grouped data and summary statistics only.", "low",
 "Find the mean and standard deviation of the 10 values listed, using your calculator."),
("2.02g-2", "2.02g", "Mean and standard deviation from summary statistics (Σx, Σx²) using the formulae.",
 "√(Σ(x − x̄)²/n) = √(Σx²/n − x̄²).",
 "", "p1-combo-a 9(a)", "N", "C",
 "Never examined with Σx and Σx² given.", "", ""),
("2.02g-3", "2.02g", "Mean and standard deviation from a frequency distribution, including grouped data.",
 "√(Σf(x − x̄)²/Σf) = √(Σfx²/Σf − x̄²).",
 "1/jun2019/9(a) 1/jun2023/10(b)(i) 1/jun2024/11(a)(i)", "p1-claude 10(b)", "T", "C", "", "", ""),
("2.02g-4", "2.02g", "Grouped-data mean and standard deviation are estimates (and why).",
 "Includes understanding that, in the case of a grouped frequency distribution, the calculated mean and standard deviation are estimates.",
 "1/jun2023/10(b)(ii) 1/jun2026/10(c)", "p1-claude 10(b)", "T", "P",
 "Ours says 'calculate estimates' but never asks why they are estimates.", "low",
 "Explain why your mean is only an estimate."),
("2.02g-5", "2.02g", "Symbol and naming conventions; which calculator symbol to use (σₙ, not sₙ₋₁).",
 "[Formal estimation of population variance from a sample is excluded. Learners should be aware that there are different naming and symbol conventions...]",
 "1/jun2022/8(b)", "p1-claude 10(b)", "P", "P",
 "Only tested through getting the right number.", "low", ""),
("2.02h-1", "2.02h", "Outliers by the rule 1.5 × IQR beyond the nearer quartile.",
 "Definitions of outliers: more than 1.5 × (interquartile range) from the nearer quartile.",
 "1/jun2025/9(d)", "p1-combo-b 9(a)", "T", "C", "", "", ""),
("2.02h-2", "2.02h", "Outliers by the rule more than 2 standard deviations from the mean.",
 "", "1/jun2023/10(c)", "p1-claude 10(c); p1-combo-a 9(b)", "T", "C", "", "", ""),
("2.02h-3", "2.02h", "Recognise possible outliers in statistical diagrams (including a point that breaks a correlation pattern).",
 "", "1/jun2025/9(e) 1/specimen/11(a) 1/jun2022/8(a)", "p1-claude 9(b)", "T", "C", "", "", ""),
("2.02i-1", "2.02i", "Select or critique a data presentation technique in context.",
 "", "1/jun2019/8(b) 1/jun2023/10(d) 1/jun2025/10(a)", "p1-claude 9(d); p1-combo-b 10(c)", "T", "C", "", "", ""),
("2.02j-1", "2.02j", "Clean data: identify and deal with errors (impossible or mistyped values).",
 "Be able to clean data, including dealing with missing data, errors and outliers.",
 "1/specimen/13(a)", "p1-claude 10(c)", "P", "P",
 "Neither set gives a raw data list with an obvious error to find and remove.", "medium",
 "A list of 12 heights includes 1.72 recorded as 172; identify the error, say how to deal with it, and recalculate the mean."),
("2.02j-2", "2.02j", "Clean data: missing data.",
 "", "", "", "N", "M",
 "Never examined (a missing histogram frequency is not 'missing data'); not in our papers.", "medium",
 "Three LAs have no entry for 2001. Explain how this affects a comparison of 2001 and 2011 and what you would do."),
("2.02j-3", "2.02j", "Decide whether to remove or keep an outlier, in context.",
 "", "1/jun2025/9(e) 1/jun2019/9(c)", "p1-claude 10(c)", "T", "C", "", "", ""),

# ---------------- 2.03 Probability ----------------
("2.03a-1", "2.03a", "Independent events: multiply probabilities (repeated trials, two values of X).",
 "", "1/jun2022/11(a)(i) 1/nov2020/11(b) 1/specimen/9", "p1-claude 11(b); p1-combo-a 10(a)", "T", "C", "", "", ""),
("2.03a-2", "2.03a", "Mutually exclusive events: add probabilities.",
 "", "1/jun2018/10(ii) 1/jun2025/11", "p1-claude 11(b); p1-supplement 6(b)", "T", "C", "", "", ""),
("2.03a-3", "2.03a", "Decide whether two events are independent (P(A ∩ B) = P(A)P(B)) or mutually exclusive.",
 "Understand and be able to use mutually exclusive and independent events.",
 "", "", "N", "M",
 "Never asked as a test of two events; not in our papers.", "medium",
 "From a two-way table or Venn diagram, determine whether 'is a junior' and 'is a beginner' are independent."),
("2.03a-4", "2.03a", "Notation P(A), P(A′), P(X = x).",
 "", "1/jun2023/9(a) 1/jun2026/9(a)", "p1-claude 11(a)", "T", "C", "", "", ""),
("2.03b-1", "2.03b", "Tree diagrams (including without replacement).",
 "Includes tree diagrams, sample space diagrams, Venn diagrams.",
 "1/jun2023/9(b) 1/jun2024/10(c)", "p1-combo-a 10(a); p1-supplement 6(b)", "T", "C",
 "No real or practice question prints a tree diagram, but two-stage selections are common.", "", ""),
("2.03b-2", "2.03b", "Sample space diagrams.",
 "", "1/jun2025/11 1/jun2026/9(b)", "p1-claude 11(b)", "T", "C", "", "", ""),
("2.03b-3", "2.03b", "Venn diagrams (two or three sets).",
 "", "1/jun2019/12 1/jun2023/9(a) 1/jun2023/9(b)", "", "T", "M",
 "Examined twice in real papers; none of our papers has a Venn diagram.", "high",
 "From a three-set Venn diagram of students' subjects, find P(studies exactly two), and P(both of two chosen without replacement study Biology)."),
("2.03b-4", "2.03b", "Two-way tables and conditional ('given that') probability.",
 "", "1/jun2024/10(b) 1/nov2021/10(b)(ii)", "p1-supplement 6(a)", "T", "C", "", "", ""),

# ---------------- 2.04 Distributions ----------------
("2.04a-1", "2.04a", "Discrete distribution given as a table (find an unknown, use it).",
 "[Calculation of mean and variance of discrete random variables is excluded.]",
 "1/jun2018/10(i) 1/nov2021/13(a)", "p1-combo-a 10(a)", "T", "C", "", "", ""),
("2.04a-2", "2.04a", "Discrete distribution given by a formula, e.g. P(X = x) = 0.05x(x + 1).",
 "", "1/nov2020/11(a)", "p1-claude 11(a)", "T", "C", "", "", ""),
("2.04a-3", "2.04a", "Combine independent values of X (sums, products, comparisons).",
 "", "1/jun2022/11(a)(ii) 1/jun2026/9(c) 1/specimen/9", "p1-claude 11(b); p1-combo-a 10(a)", "T", "C", "", "", ""),
("2.04b-1", "2.04b", "The binomial distribution as a model: state B(n, p) in context.",
 "", "1/jun2022/9(a)(i) 1/jun2023/11(c)(i) 1/jun2024/4(b)(ii)", "p1-combo-b 11(a); p1-supplement 7(b)", "T", "C", "", "", ""),
("2.04b-2", "2.04b", "Conditions and assumptions for a binomial model, explained in context (and the difference between a condition and an assumption).",
 "Identify which modelling conditions (assumptions) are relevant to a scenario and explain them in context; understand the distinction between conditions and assumptions.",
 "1/jun2018/11(i) 1/jun2019/11(a) 1/nov2020/10(b) 1/specimen/12(b) 1/jun2022/9(c)", "", "T", "M",
 "Examined in most real papers. No practice question asks the student to state or criticise a binomial assumption (the seed question states independence for them).", "high",
 "State two assumptions needed for X ~ B(20, 0.3) to be a suitable model for the number of late trains in a week, and say whether each is likely to hold."),
("2.04c-1", "2.04c", "Binomial probabilities with the formula ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ and with calculator functions (cumulative, P(X ≥ x)).",
 "Includes using the formula and the notation X ~ B(n, p).",
 "1/jun2018/11(ii) 1/jun2026/11(a) 1/specimen/10(c)", "p1-combo-a 10(b); p1-combo-b 11(b); p1-supplement 7(c)", "T", "C", "", "", ""),

# ---------------- 2.05 Hypothesis testing ----------------
("2.05a-1", "2.05a", "State H₀ and H₁ in terms of a parameter, defining p.",
 "e.g. 'H₀: p = 0.7, H₁: p ≠ 0.7, where p is the population proportion in favour of the resolution'.",
 "1/jun2025/12(a) 1/nov2021/12(b)", "p1-claude 12(a); p1-combo-b 12(a)", "T", "C", "", "", ""),
("2.05a-2", "2.05a", "One-tailed tests.", "", "1/jun2018/12 1/jun2024/13(b) 1/jun2025/12(b)", "p1-combo-b 12(a); p1-combo-b 12(b)", "T", "C", "", "", ""),
("2.05a-3", "2.05a", "Two-tailed tests (halve the significance level in each tail).", "",
 "1/jun2026/11(b)(i)", "p1-claude 12(b); p1-claude 12(c); p1-combo-a 11", "T", "C", "", "", ""),
("2.05a-4", "2.05a", "Critical value and critical region (rejection region), showing the relevant probabilities.",
 "", "1/nov2021/12(c)", "p1-claude 12(b); p1-combo-b 12(a)", "T", "C", "", "", ""),
("2.05a-5", "2.05a", "Acceptance region.", "", "", "", "N", "M",
 "The term has never appeared in a question.", "low",
 "State the acceptance region for the test in part (b)."),
("2.05a-6", "2.05a", "p-value: compare P(X ≥ x) or P(X ≤ x) with the significance level (and know it is not P(X = x)).",
 "", "1/jun2023/11(a) 1/jun2023/11(b) 1/jun2022/9(b)", "p1-combo-a 11; p1-combo-b 12(c)", "T", "C", "", "", ""),
("2.05a-7", "2.05a", "The term 'test statistic'.", "", "", "", "N", "M",
 "Never asked by name.", "low", "State the test statistic in this test (the number of successes in the sample)."),
("2.05a-8", "2.05a", "Conclusions in context that are not stated as certain.",
 "e.g. 'There is evidence at the 5% level to reject H₀...'. Incorrect: 'H₀ is rejected. Waiting times have increased.'",
 "1/jun2019/11(b) 1/jun2024/13(b) 1/nov2020/10(a)", "p1-claude 12(c); p1-combo-b 12(b)", "T", "C", "", "", ""),
("2.05b-1", "2.05b", "Conduct a binomial test for a proportion and interpret the result in context.",
 "[The use of normal approximation is excluded.]",
 "1/jun2018/12 1/jun2022/9(b) 1/jun2026/11(b)(i)", "p1-combo-a 11; p1-claude 12(c)", "T", "C", "", "", ""),
("2.05c-1", "2.05c", "A sample is used to make an inference about the population (reliability of the sample).",
 "", "1/jun2025/12(c) 1/jun2026/11(b)(ii)", "p1-claude 12(d)", "T", "C", "", "", ""),
("2.05c-2", "2.05c", "The significance level is the probability of incorrectly rejecting the null hypothesis.",
 "...appreciate that the significance level is the probability of incorrectly rejecting the null hypothesis.",
 "", "", "N", "M",
 "Never asked; not in our papers.", "high",
 "Explain what the 5% significance level means in this context, or find the probability that the test rejects H₀ when H₀ is true."),
("2.05c-3", "2.05c", "The probability of the test statistic being in the rejection region is at most the significance level (actual significance level).",
 "Includes understanding that, where the significance level is specified, the probability of the test statistic being in the rejection region will always be less than or equal to this level.",
 "1/nov2021/12(c)", "p1-claude 12(b); p1-combo-b 12(c)", "P", "P",
 "Both sets show P(X ≤ c) when finding a critical region, but no question asks for the actual significance level or why it is below 5%.", "high",
 "Find the probability of rejecting H₀ when it is true (the actual significance level) for critical region X ≤ 3, and explain why it is less than 5%."),
("2.05c-4", "2.05c", "Use a calculator to find critical values.", "", "1/nov2021/12(c)", "p1-claude 12(b); p1-combo-b 12(a)", "T", "C", "", "", ""),

# ---------------- 3.01 Units ----------------
("3.01a-1", "3.01a", "SI base quantities and units: length (m), time (s), mass (kg); they are mutually independent.",
 "Learners should understand that these three base quantities are mutually independent.",
 "2/nov2021/11(a)", "p2-claude 10(b)", "P", "P",
 "Only via unit conversion (km to m, seconds to minutes).", "low",
 "Convert 54 km h⁻¹ to m s⁻¹ and a mass of 850 g to kg before using F = ma."),
("3.01b-1", "3.01b", "Derived quantities and units: velocity m s⁻¹, acceleration m s⁻², force and weight N; attach the correct unit to a quantity.",
 "Learners should be able to add the appropriate unit to a given quantity.",
 "2/nov2021/11(a)", "", "P", "M",
 "Never asked to state a unit; marks are not lost for missing units unless asked.", "low",
 "State the units of k in v = kt² and of the constant in s = ct³."),

# ---------------- 3.02 Kinematics ----------------
("3.02a-1", "3.02a", "Language of kinematics: displacement vs distance travelled, velocity vs speed; vector and scalar nature.",
 "", "2/specimen/9(b) 2/nov2021/10(d) 2/nov2020/11(b)", "p1-supplement 9(c); p2-claude 11(b); p2-combo-a 10(b)", "T", "C", "", "", ""),
("3.02b-1", "3.02b", "Sketch and interpret graphs in kinematics (velocity-time).",
 "", "2/jun2023/9(b) 2/nov2021/10(a)", "p1-supplement 9(b)", "T", "C", "", "", ""),
("3.02c-1", "3.02c", "Velocity-time graphs: gradient is acceleration, area is displacement.",
 "", "2/jun2023/9(c) 2/specimen/9(a) 2/jun2025/10(b)", "p2-claude 9(a); p2-combo-b 10(a)", "T", "C", "", "", ""),
("3.02c-2", "3.02c", "Displacement-time graphs: gradient is velocity.",
 "...the gradient of a displacement-time graph represents the velocity.",
 "", "", "N", "M",
 "No displacement-time graph has appeared in a real or practice paper.", "high",
 "From a displacement-time graph of a walk, find the velocity on each stage, the total distance and the final displacement; sketch the matching velocity-time graph."),
("3.02d-1", "3.02d", "Use the constant-acceleration formulae (all five, including s = vt − ½at²).",
 "", "2/jun2023/9(a) 2/jun2024/10(b) 2/nov2021/10(b) 2/specimen/11(c)", "p2-combo-b 9(b); p2-combo-b 10(b); p2-claude 10(b)", "T", "C", "", "", ""),
("3.02d-2", "3.02d", "Derive the constant-acceleration formulae (by integration, from a velocity-time graph, or by substituting one formula into another).",
 "Learners may be required to derive the constant acceleration formulae using a variety of techniques.",
 "", "", "N", "M",
 "Never examined (gaps.json seen = 0); not in our papers.", "high",
 "Starting from a = constant, integrate to show v = u + at and s = ut + ½at²; or use a velocity-time trapezium to show s = ½(u + v)t."),
("3.02d-3", "3.02d", "Vertical motion under gravity with the constant-acceleration formulae (thrown up or dropped).",
 "", "2/jun2022/10 2/jun2019/11(c) 2/jun2024/10(c)", "p2-combo-b 9(b)", "T", "P",
 "Ours has motion after release on a pulley but no ball thrown upwards and caught or landing.", "medium",
 "A stone is thrown upwards at 14 m s⁻¹ from 3 m above the ground. Find the greatest height and the time to hit the ground."),
("3.02f-1", "3.02f", "Differentiate displacement and velocity: v = ds/dt, a = dv/dt = d²s/dt².",
 "", "2/nov2020/10(a) 2/jun2025/9(a) 2/specimen/10(c)", "p2-claude 11(a); p1-supplement 9(a)", "T", "C", "", "", ""),
("3.02f-2", "3.02f", "Integrate: s = ∫v dt, v = ∫a dt (including total distance when direction changes).",
 "", "2/jun2023/10(a) 2/jun2022/11(c) 2/nov2020/10(c)", "p2-claude 11(b); p2-combo-a 10(a); p2-combo-a 10(b)", "T", "C", "", "", ""),

# ---------------- 3.03 Forces ----------------
("3.03a-1", "3.03a", "A force as a vector; identify the forces on a body and draw a force diagram.",
 "Includes using directed line segments to represent forces. Learners should be able to identify the forces acting on a system and represent them in a force diagram.",
 "2/nov2020/9(b) 2/jun2025/11(d)", "p1-supplement 8(a)", "T", "C", "", "", ""),
("3.03b-1", "3.03b", "Newton's first law; complete a diagram with the force needed for equilibrium.",
 "A particle at rest (or with constant velocity) stays so until acted on by an external force.",
 "2/nov2021/9 2/jun2019/11(e) 2/jun2025/11(e)", "p2-claude 8(a)", "T", "C", "", "", ""),
("3.03c-1", "3.03c", "Newton's second law F = ma in a straight line with constant forces (car, lift, crane).",
 "e.g. a car moving along a road, a passenger riding in a lift or a crane lifting a weight.",
 "2/nov2020/9(a) 2/specimen/11(b) 2/nov2021/11(b)", "p2-claude 9(b); p2-combo-b 8(a); p2-combo-b 8(b)", "T", "C", "", "", ""),
("3.03d-1", "3.03d", "F = ma with forces given as 2D vectors.",
 "Questions may involve column vector or i, j notation.",
 "2/jun2018/9 2/jun2022/9 2/jun2024/9(b)", "p2-claude 8(b); p2-combo-a 8(a); p2-combo-a 8(b)", "T", "C", "", "", ""),
("3.03f-1", "3.03f", "Weight W = mg; motion under gravity in a straight line.",
 "e.g. a ball falling vertically through the air.",
 "2/jun2022/10 2/jun2019/11(c)", "p2-combo-b 8(a); p1-supplement 8(b)", "T", "C", "", "", ""),
("3.03g-1", "3.03g", "g = 9.8 m s⁻² to varying degrees of accuracy (answers in terms of g, sensible rounding).",
 "The value of g may be assumed to take a constant value of 9.8 m s⁻². [The vector forms a = (0, −g) or −gj are excluded.]",
 "2/jun2025/11(a)", "p2-combo-b 9(a)", "P", "P",
 "Only 'give the answer in terms of g'. Nobody is asked why an answer should be given to 2 s.f., or to redo it with g = 9.81.", "low",
 "Explain why the answer should be given to 2 significant figures, or how it changes with g = 9.81."),
("3.03g-2", "3.03g", "g is not a universal constant: it depends on location.",
 "...learners should be aware that g is not a universal constant but depends on location in the universe. [The inverse square law is not required.]",
 "", "", "N", "M",
 "Never examined; not in our papers.", "low",
 "On the Moon g is 1.6 m s⁻². Explain how the time for the particle to fall would change, and which modelling assumption this tests."),
("3.03h-1", "3.03h", "Newton's third law (equal and opposite forces between bodies, e.g. a parcel on a lift floor).",
 "Every action has an equal and opposite reaction.",
 "2/nov2020/9(c)", "p2-claude 9(b)", "T", "C", "", "", ""),
("3.03h-2", "3.03h", "A system with no relative motion can be modelled as a single particle.",
 "", "2/nov2020/9(a) 2/nov2021/11(b)", "p2-combo-a 9(a); p2-combo-b 8(a)", "T", "C", "", "", ""),
("3.03i-1", "3.03i", "Normal reaction force (equal and opposite to the weight on a horizontal surface).",
 "", "2/jun2019/11(e) 2/jun2022/12(a)", "p2-claude 9(b); p2-claude 10(a)", "T", "C", "", "", ""),
("3.03i-2", "3.03i", "When R = 0, contact is lost.",
 "This includes knowing that when R = 0 contact is lost.",
 "", "", "N", "M",
 "Never examined; not in our papers.", "medium",
 "A box rests on the floor of a lift that accelerates downwards. Find the acceleration at which the box would lose contact with the floor (R = 0)."),
("3.03j-1", "3.03j", "The smooth-contact model and its limitations.",
 "Be able to use the model of a 'smooth' contact and understand the limitations of the model.",
 "2/jun2025/11(c) 2/jun2019/11(f)", "p1-supplement 8(d); p2-claude 10(c)", "T", "C", "", "", ""),
("3.03k-1", "3.03k", "Connected particles in a horizontal line (engine and carriages, car and trailer).",
 "e.g. a train engine pulling carriage(s) along a straight horizontal track.",
 "2/nov2021/11(b) 2/nov2021/11(c)", "p2-combo-a 9(a); p2-combo-a 9(b)", "T", "C", "", "", ""),
("3.03k-2", "3.03k", "Particles connected over a smooth pulley (both hanging, or one on a table).",
 "...vertical motion of two particles connected by a light inextensible string over a fixed smooth peg or light pulley.",
 "2/jun2018/10(i) 2/jun2024/10(a) 2/jun2019/11(a) 2/jun2025/11(a)", "p1-supplement 8(b); p2-claude 10(a); p2-combo-b 9(a)", "T", "C", "", "", ""),
("3.03k-3", "3.03k", "Motion after the string breaks or a particle hits the floor.",
 "", "2/jun2018/10(ii) 2/jun2022/12(c) 2/jun2023/11(c) 2/jun2025/11(b)", "p2-claude 10(b); p2-combo-b 9(b)", "T", "C", "", "", ""),
("3.03n-1", "3.03n", "Equilibrium of a particle under 2D forces given as vectors or in perpendicular directions.",
 "Examples restricted to forces that are collinear, in two perpendicular directions or given as 2D vectors.",
 "2/jun2019/9 2/jun2024/9(a) 2/nov2020/8 2/nov2021/9", "p2-claude 8(a)", "T", "C", "", "", ""),
("3.03n-2", "3.03n", "Equilibrium of connected particles and smooth pulleys.",
 "...including connected particles and smooth pulleys.",
 "2/jun2022/12(a) 2/jun2025/11(e)", "", "T", "M",
 "All our connected-particle questions are about motion; none has a system at rest.", "medium",
 "Block A on a rough table is attached over a pulley to B hanging at rest. Find the tension in the string and the friction force on A."),
("3.03r-1", "3.03r", "Frictional force given in magnitude and direction (or as a vector or components).",
 "...apply it in contexts where the force is given in vector or component form, or the magnitude and direction of the force are given.",
 "2/jun2019/11(a) 2/jun2023/11(a) 2/jun2025/11(e)", "p2-claude 10(a); p2-claude 10(b)", "T", "C",
 "Neither set gives friction as a vector; it is always a magnitude along the line of motion.", "", ""),

# ---------------- 2b Large Data Set ----------------
("LDS-1", "2b", "Travel-to-work categories and their definition (longest part of the usual journey, people in employment aged 16 to 74).",
 "Assessment will assume familiarity with the contexts covered by the data set and its metadata.",
 "1/jun2022/10(b) 1/nov2020/9(d) 1/jun2019/10(b)", "p1-claude 9(e); p1-claude 9(c)", "T", "C", "", "", ""),
("LDS-2", "2b", "Age-structure data: unequal age classes, open top class, histograms of LDS ages.",
 "", "1/jun2019/8(a) 1/jun2026/12(a)(i) 1/jun2018/13(ii)", "p1-combo-b 10(c)", "T", "C", "", "", ""),
("LDS-3", "2b", "Geography codes and LA types (E06, E07, E08, E09, W06); regions.",
 "", "1/jun2022/10(a) 1/specimen/11(b)", "p1-combo-a 8(a)", "T", "C", "", "", ""),
("LDS-4", "2b", "Cohort reasoning between the 2001 and 2011 censuses.",
 "", "1/jun2022/10(c) 1/nov2021/11(a) 1/jun2026/12(b)", "p1-claude 9(f); p1-combo-b 10(b)", "T", "C", "", "", ""),
("LDS-5", "2b", "Numbers versus proportions when areas differ in size.",
 "", "1/jun2025/10(a) 1/nov2020/9(c) 1/jun2023/12(c)", "p1-claude 9(c); p1-combo-a 8(b); p1-combo-b 10(a)", "T", "C", "", "", ""),
("LDS-6", "2b", "Mean age and median age columns (2011 only).",
 "", "", "p1-combo-b 10(a)", "N", "P",
 "Never examined (gaps.json seen = 0). Ours prints the columns in a table but no part asks students to use or interpret them.", "low",
 "Use the mean and median ages of two LAs to compare their age distributions and comment on skew."),
("LDS-7", "2b", "The 2009 unitary authority mergers (2001 figures for merged districts were added together).",
 "", "", "", "N", "M",
 "Never examined (gaps.json seen = 0); not in our papers.", "low",
 "Explain why Cornwall's 2001 figures can be compared with 2011 even though it became a unitary authority in 2009, and what detail is lost."),
("LDS-8", "2b", "Limitations of LA-level data (people working outside the LA, whole-LA averages, London and very small LAs).",
 "", "1/jun2025/10(d) 1/nov2020/9(a)", "p1-claude 9(b)", "T", "P",
 "Ours identifies an unusual small LA but never asks for a limitation of using LA-level data.", "medium",
 "Give one disadvantage of using LA-level percentages to judge how many people use a new tram line."),
("LDS-9", "2b", "Sampling from the LDS (e.g. stratified by LA type).",
 "Suggested activity: carry out sampling techniques on the LDS.",
 "", "p1-combo-a 8(a)", "N", "C",
 "No real question has asked students to sample from the LDS.", "", ""),
("LDS-10", "2b", "Use the LDS as a population: test a hypothesis from a sample, or repeated sampling to see the effect of sample size.",
 "Suggested activities 4 and 5 in section 2b.",
 "", "", "N", "M",
 "Never examined; not in our papers. Overlaps 2.01d-2.", "low",
 "A student samples 20 LAs and finds 6 where more than 10% walk to work. Use this to test a claim about all 348 LAs."),
]

SECTION = {
 '1.01': 'Proof', '1.02': 'Algebra and functions', '1.03': 'Coordinate geometry', '1.04': 'Binomial expansion',
 '1.05': 'Trigonometry', '1.06': 'Exponentials and logarithms', '1.07': 'Differentiation', '1.08': 'Integration',
 '1.10': 'Vectors', '2.01': 'Sampling', '2.02': 'Data presentation and interpretation', '2.03': 'Probability',
 '2.04': 'Statistical distributions', '2.05': 'Hypothesis testing', '3.01': 'Units', '3.02': 'Kinematics',
 '3.03': 'Forces and Newton\'s laws', '2b': 'Large Data Set (section 2b)'}
ST = {'T': 'tested', 'P': 'partly', 'N': 'never-examined'}
OS = {'C': 'covered', 'P': 'partly', 'M': 'missing'}


def load_real():
    parts = set()
    for f in glob.glob(os.path.join(ROOT, 'analysis', 'p[12]-*.json')):
        d = json.load(open(f))
        for p in d['parts']:
            parts.add((d['paper'], d['slug'], p['q']))
    return parts


def load_ours():
    parts = set()
    for name in OURS_FILES:
        d = json.load(open(os.path.join(ROOT, 'claude-paper', 'source', name + '.json')))
        for s in d['sections']:
            for q in s['questions']:
                for p in q['parts']:
                    parts.add(f"{name} {p['q']}")
    return parts


def main():
    real_parts, our_parts = load_real(), load_ours()
    errors, out, ids = [], [], set()
    for (bid, code, text, guid, real, ours, st, os_, note, pri, ask) in B:
        if bid in ids:
            errors.append('duplicate id ' + bid)
        ids.add(bid)
        rl = []
        for r in real.split():
            p, slug, q = r.split('/')
            if (int(p), slug, q) not in real_parts:
                errors.append(f'{bid}: real part not found {r}')
            rl.append({'paper': int(p), 'slug': slug, 'q': q})
        ol = [o.strip() for o in ours.split(';') if o.strip()]
        for o in ol:
            if o not in our_parts:
                errors.append(f'{bid}: our part not found {o}')
        if st == 'N' and rl:
            errors.append(f'{bid}: never-examined but has real refs')
        if st == 'T' and not rl:
            errors.append(f'{bid}: tested but no real refs')
        if os_ == 'M' and ol:
            errors.append(f'{bid}: missing but has our refs')
        if os_ == 'C' and not ol:
            errors.append(f'{bid}: covered but no our refs')
        if os_ in 'PM' and not pri:
            errors.append(f'{bid}: gap without priority')
        b = {'id': bid, 'code': code, 'section': SECTION[code[:4] if code != '2b' else '2b'],
             'text': text, 'guidance': guid, 'real': rl, 'ours': ol,
             'status': ST[st], 'ours_status': OS[os_], 'note': note}
        if os_ in 'PM':
            b['priority'] = pri
            b['ask'] = ask
        out.append(b)
    if errors:
        print('\n'.join(errors))
        sys.exit(1)

    n = len(out)
    c_st = {k: sum(1 for b in out if b['status'] == k) for k in ST.values()}
    c_os = {k: sum(1 for b in out if b['ours_status'] == k) for k in OS.values()}
    codes = sorted({b['code'] for b in out})
    note = (f"Bullet-level map of the OCR AS Mathematics A (H230) specification, built by hand from "
            f"resources/text/specification-h230.txt section 2f (all AS content statements; the AS table holds no "
            f"A-level-only rows) plus section 2b (Large Data Set, code '2b'). Each content statement was split into "
            f"separate bullets wherever the statement or its guidance names a distinct thing a question could ask. "
            f"'real' lists the parts of the 19 real papers (analysis/p1-*.json, p2-*.json, including specimens) whose "
            f"question genuinely tests that bullet, judged from the question text, not only the spec tags; the list "
            f"gives representative parts, not every occurrence. 'ours' lists parts of claude-paper/source "
            f"p1-claude, p2-claude, p1-supplement, p1-combo-a, p2-combo-a, p1-combo-b, p2-combo-b, using part numbers "
            f"as they stood on 2026-12-05 (p1-supplement includes the new Q5 on eˣ and ln x; later questions renumbered). "
            f"status: tested / partly (only touched in passing) / never-examined, by real papers. ours_status: covered / "
            f"partly / missing. Gaps carry 'priority' and 'ask' (what a question could ask). Built by "
            f"tools/builds/spec-bullets/build.py, which checks every reference exists. Counts: {n} bullets over "
            f"{len(codes)} content codes; real papers: {c_st['tested']} tested, {c_st['partly']} partly, "
            f"{c_st['never-examined']} never examined; our papers: {c_os['covered']} covered, {c_os['partly']} partly, "
            f"{c_os['missing']} missing.")
    json.dump({'note': note, 'counts': {'bullets': n, 'codes': len(codes), 'real': c_st, 'ours': c_os},
               'bullets': out}, open(os.path.join(ROOT, 'analysis', 'spec-bullets.json'), 'w'),
              ensure_ascii=False, indent=1)
    write_md(out, n, c_st, c_os, len(codes))
    print(note)


def fmt_real(b):
    return ', '.join(f"P{r['paper']} {r['slug']} {r['q']}" for r in b['real'])


def write_md(out, n, c_st, c_os, ncodes):
    L = []
    L.append('# Specification gaps: bullets our papers miss or only touch')
    L.append('')
    L.append(f"This list comes from `analysis/spec-bullets.json`. That file splits every AS content statement in the H230 specification "
             f"(section 2f, plus the Large Data Set section 2b) into **{n} bullets** across {ncodes} content codes. "
             f"A bullet is one thing a question could ask, such as 'bearings' or 'cumulative frequency diagram'.")
    L.append('')
    L.append(f"- **Real papers (19, including specimens):** {c_st['tested']} bullets tested, {c_st['partly']} only touched, "
             f"{c_st['never-examined']} never examined.")
    L.append(f"- **Our papers (7 practice papers):** {c_os['covered']} bullets covered, {c_os['partly']} only partly, "
             f"{c_os['missing']} missing.")
    gaps = [b for b in out if b['ours_status'] != 'covered']
    L.append(f"- **This list:** the {len(gaps)} bullets that our papers miss or only partly cover. "
             f"Priority: **high** = central content, never or rarely examined, likely to appear; **medium** = could appear "
             f"as part of a question; **low** = minor.")
    L.append('')
    L.append("'Real' says what the 19 real papers did: *tested*, *partly* (touched in passing) or *never*. "
             "Each line ends with one question a writer could set.")
    L.append('')
    order = {'high': 0, 'medium': 1, 'low': 2}
    hi = [b for b in gaps if b['priority'] == 'high']
    L.append('## High priority at a glance')
    L.append('')
    for b in hi:
        L.append(f"- {b['id']}: {short(b['text'])} (real: {b['status']}; ours: {b['ours_status']})")
    L.append('')
    sec_order = []
    for b in out:
        if b['section'] not in sec_order:
            sec_order.append(b['section'])
    for sec in sec_order:
        items = [b for b in gaps if b['section'] == sec]
        if not items:
            continue
        L.append(f'## {sec}')
        L.append('')
        for b in sorted(items, key=lambda b: (order[b['priority']], b['id'])):
            real = 'never' if b['status'] == 'never-examined' else b['status']
            L.append(f"- **{b['id']}** ({b['priority']}; real: {real}; ours: {b['ours_status']}). {b['text']}")
            if b['note']:
                L.append(f"  {b['note']}")
            if b['ask']:
                L.append(f"  *Could ask:* {b['ask']}")
        L.append('')
    L.append('## Items from data/gaps.json that are not specification bullets')
    L.append('')
    L.append('Two of the 13 seen = 0 items in `data/gaps.json` are GCSE assumed knowledge, not AS content statements, so they '
             'have no bullet above: compound measures (speed, density, pressure) and similar shapes (area and volume '
             'scale factors). Neither appears in our papers. Both are low priority: they would only appear inside a '
             'larger question. The other 11 are mapped as: bearings 1.05b-4, half-life and doubling time 1.06i-3, unit '
             'vectors 1.10e-3, sample size and variability 2.01d-2, cumulative frequency 2.02a-7, box plots 2.02a-6 '
             '(now covered by p1-combo-b Q9), stem-and-leaf 2.02a-5, deriving suvat 3.02d-2, LDS mean and median age '
             'LDS-6, LDS 2009 unitary mergers LDS-7, and using an expansion to approximate 1.04a-6 (real papers used it '
             'once for an exact value, nov2020 P1 4(b); now covered by p2-combo-a Q5).')
    L.append('')
    open(os.path.join(ROOT, 'analysis', 'spec-gaps.md'), 'w').write('\n'.join(L))


def short(t):
    t = t.split(' (')[0]
    return t if len(t) < 110 else t[:107] + '...'


if __name__ == '__main__':
    main()
