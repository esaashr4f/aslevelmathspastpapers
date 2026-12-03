"""Organising ideas: frameworks from which many results follow. Each lists the node ids that follow from it."""
from lib import I

I("IDEA-laws-preserved", "Number and proof", "Extend definitions so the old laws keep working",
  "Sometimes a symbol is extended to new cases: negative numbers, zero and negative powers, fractional powers, 0!, sin of obtuse angles. Then mathematicians choose the one meaning that keeps the existing laws true. The 'strange' rules are forced, not invented.",
  ["N-NUM-neg-times-neg", "N-IND-zero", "N-IND-negative", "N-IND-fractional", "N-BIN-factorial", "N-TRIG-right-triangle", "N-EXP-function"])
I("IDEA-zero-product", "Algebra", "Make one side zero and factorise",
  "A product is zero only when a factor is zero. So almost every equation is solved by collecting terms on one side and factorising. It is never solved by dividing by something that might be zero.",
  ["N-NUM-zero-product", "N-NUM-no-division-by-zero", "N-QUAD-solve-factorise", "N-POLY-cubic-factorise", "N-KIN-two-bodies", "N-EXAM-hence"])
I("IDEA-equivalence", "Algebra", "Reversible steps keep solutions; irreversible steps need a check",
  "Adding, and multiplying by a non-zero number, are reversible (⇔). Squaring, multiplying by an expression that might be 0, and combining logs are not (⇒ only), so they can add false solutions that must be checked.",
  ["N-PROOF-connectives", "N-ALG-squaring-extra-roots", "N-LOG-domain", "N-ALG-simultaneous-quadratic", "N-TRIG-tan-form"])
I("IDEA-square-nonneg", "Quadratics", "Squares are never negative",
  "x² ≥ 0 is the root of the discriminant, the vertex of a parabola, and 'always positive' proofs.",
  ["N-NUM-square-nonneg", "N-QUAD-complete-square", "N-QUAD-vertex", "N-QUAD-discriminant", "N-CIRC-centre-radius", "N-TRIG-range"])
I("IDEA-complete-square", "Quadratics", "Completing the square reveals everything about a quadratic",
  "Writing a(x + p)² + q gives the vertex, the line of symmetry, the minimum or maximum, the roots (the formula), and the number of roots (the discriminant).",
  ["N-QUAD-complete-square", "N-QUAD-vertex", "N-QUAD-formula", "N-QUAD-discriminant", "N-CIRC-centre-radius"])
I("IDEA-hidden-quadratic", "Quadratics", "Spot the quadratic in disguise",
  "Anything of the form a u² + b u + c = 0 is a quadratic, whatever u is (√x, eˣ, 2ˣ, sin x, a time t). Solve for u, then for x, rejecting impossible u.",
  ["N-QUAD-hidden", "N-LOG-hidden-quadratic", "N-TRIG-identity-quadratic", "N-KIN-vertical", "N-INT-find-unknown"])
I("IDEA-discriminant-count", "Quadratics", "Count intersections with the discriminant",
  "Substituting a line into a quadratic curve or circle gives a quadratic; its discriminant counts the meeting points, so 'tangent' means 'Δ = 0'.",
  ["N-QUAD-tangent-condition", "N-QUAD-discriminant-parameter", "N-CIRC-line-intersection", "N-POLY-count-roots"])
I("IDEA-graph-equation", "Graphs", "A point is on a graph exactly when its coordinates satisfy the equation",
  "This one definition turns geometry into algebra: intersections are simultaneous equations, intercepts are substitutions, regions are inequalities.",
  ["N-GRAPH-intersections", "N-ALG-simultaneous-linear", "N-ALG-simultaneous-quadratic", "N-INEQ-region", "N-COORD-line-equation", "N-CIRC-equation"])
I("IDEA-transform-point", "Transformations", "Track one point through a transformation",
  "Changes outside f act on y in the obvious way; changes inside act on x in the opposite way. Following a single point (a vertex, an intercept, an asymptote) settles every transformation question.",
  ["N-TRANS-translate", "N-TRANS-stretch", "N-TRANS-reflect", "N-TRANS-combined", "N-TRANS-asymptotes"])
I("IDEA-factor-root", "Polynomials", "Roots and factors are the same information",
  "f(a) = 0 ⇔ (x − a) is a factor. Roots give the sketch, the factorisation gives the roots.",
  ["N-POLY-factor-theorem", "N-POLY-cubic-factorise", "N-GRAPH-polynomial-shape", "N-POLY-count-roots"])
I("IDEA-pythagoras-distance", "Coordinate geometry", "Distance is Pythagoras",
  "Every length in coordinates or vectors — distance, radius, magnitude, tangent length — is Pythagoras on the coordinate differences.",
  ["N-COORD-distance", "N-CIRC-equation", "N-VEC-magnitude", "N-VEC-distance", "N-CIRC-tangent-from-point", "N-TRIG-pythagorean"])
I("IDEA-gradient-ratio", "Coordinate geometry", "Gradient is a ratio fixed by an angle",
  "rise/run is constant along a line because of similar triangles. Parallel means equal gradients. Perpendicular means m₁m₂ = −1. tan θ is the gradient of a line at angle θ.",
  ["N-COORD-gradient", "N-COORD-parallel", "N-COORD-perpendicular", "N-TRIG-tan", "N-DIFF-tangent", "N-DIFF-normal"])
I("IDEA-circle-perp", "Circles", "Circle facts are right angles in disguise",
  "Angle in a semicircle, tangent ⊥ radius, perpendicular bisector of a chord through the centre: each gives a perpendicular, so the two gradients multiply to −1.",
  ["N-CIRC-semicircle", "N-CIRC-perp-chord", "N-CIRC-tangent-radius", "N-CIRC-three-points"])
I("IDEA-choose-count", "Binomial expansion", "Expanding is choosing",
  "Multiplying out (a + b)ⁿ chooses a or b from each bracket, so coefficients count choices: ⁿCr. The same count gives binomial probabilities.",
  ["N-BIN-nCr", "N-BIN-theorem", "N-BIN-general-term", "N-BIN-pascal", "N-DIST-binomial-formula", "N-BIN-probability-link"])
I("IDEA-unit-circle", "Trigonometry", "sin and cos are coordinates on the unit circle",
  "Define cos θ and sin θ as the x and y of a point on the unit circle (the circle of radius 1 centred at the origin). This one definition gives every trig property at once. It gives the ranges, signs, symmetries, periodicity (repeating every 360°), the Pythagorean identity, and the sine and cosine rules.",
  ["N-TRIG-right-triangle", "N-TRIG-pythagorean", "N-TRIG-range", "N-TRIG-symmetry", "N-TRIG-period", "N-TRIG-graphs", "N-TRIG-cosine-rule"])
I("IDEA-trig-chain", "Trigonometry", "Trig equation chain: identity → quadratic → reject → symmetry → interval",
  "Most trig equations reduce to one function by an identity, then to a quadratic, then to basic equations whose solutions come from symmetry and the period.",
  ["N-TRIG-identity-quadratic", "N-TRIG-solve-basic", "N-TRIG-multiple-angle", "N-TRIG-tan-form", "N-TRIG-models"])
I("IDEA-height-triangle", "Trigonometry", "Drop a perpendicular",
  "The sine rule and the area formula both come from writing the same height in two ways; the cosine rule comes from coordinates.",
  ["N-TRIG-sine-rule", "N-TRIG-area", "N-TRIG-cosine-rule", "N-TRIG-sine-rule-ambiguous", "N-TRIG-triangle-strategy"])
I("IDEA-log-exponent", "Exponentials and logarithms", "A logarithm is an exponent",
  "log_a x is the power of a that gives x, so every log law is an index law read backwards, and logs undo exponentials.",
  ["N-LOG-definition", "N-LOG-product", "N-LOG-quotient", "N-LOG-power", "N-LOG-special", "N-LOG-solve-ax-b", "N-LOG-equations"])
I("IDEA-linearise", "Exponentials and logarithms", "Logs turn curves into straight lines",
  "Taking logs turns powers and exponentials into linear relationships, so parameters can be read from a gradient and an intercept.",
  ["N-LOG-linear-power", "N-LOG-linear-exp", "N-COORD-line-equation"])
I("IDEA-rate-proportional", "Exponentials and logarithms", "Rate proportional to amount means exponential",
  "e^(kx) is the function whose gradient is k times itself, so it models any growth or decay whose rate is proportional to the current amount.",
  ["N-EXP-e-derivative", "N-EXP-ekx", "N-EXP-rate-proportional", "N-EXP-models", "N-EXP-e-limit"])
I("IDEA-limit-chords", "Differentiation", "Gradient at a point = limit of chord gradients",
  "Every derivative rule at AS comes from the chord-limit definition plus algebra (the binomial theorem for xⁿ).",
  ["N-DIFF-chord-limit", "N-DIFF-first-principles", "N-DIFF-power-rule", "N-DIFF-sum-multiple", "N-EXP-e-derivative"])
I("IDEA-derivative-sign", "Differentiation", "The sign of the derivative tells the shape",
  "f′ > 0 rising, f′ < 0 falling, f′ = 0 stationary; f″ tells whether the gradient is increasing. Maxima, minima, optimisation and the gradient sketch all follow.",
  ["N-DIFF-stationary", "N-DIFF-classify", "N-DIFF-increasing", "N-DIFF-gradient-sketch", "N-DIFF-optimisation", "N-KIN-max-speed"])
I("IDEA-ftc", "Integration", "Integration reverses differentiation and measures area",
  "The fundamental theorem links antiderivatives to signed area, which is why + c appears, why limits subtract, and why areas below the axis come out negative.",
  ["N-INT-plus-c", "N-INT-power-rule", "N-INT-definite", "N-INT-area", "N-INT-below-axis", "N-KIN-graphs"])
I("IDEA-vector-components", "Vectors", "Do vectors one component at a time",
  "Adding, scaling, equating and finding magnitudes are all done on the i and j components separately, which turns geometry and forces into pairs of ordinary equations.",
  ["N-VEC-operations", "N-VEC-position", "N-VEC-geometry", "N-FORCE-resultant", "N-FORCE-n1-equilibrium", "N-FORCE-n2-vector"])
I("IDEA-sample-variation", "Sampling", "A sample estimates a population and varies by chance",
  "Every statistical inference — sampling critique, LDS claims, hypothesis tests — rests on the gap between a sample and its population.",
  ["N-SAMP-terms", "N-SAMP-random", "N-SAMP-methods", "N-SAMP-inference", "N-HT-hypotheses", "N-HT-meaning"])
I("IDEA-location-spread", "Data", "Summarise with one measure of location and one of spread",
  "Every comparison of distributions needs both, and the right pair depends on outliers and skew (median/IQR resist extremes; mean/sd use every value).",
  ["N-DATA-mean", "N-DATA-median-quartiles", "N-DATA-variance", "N-DATA-compare", "N-DATA-outliers", "N-DATA-coding"])
I("IDEA-prob-axioms", "Probability", "Three axioms generate every probability rule",
  "There are three axioms. Every probability is at least 0. The probability that some outcome happens is 1. Probabilities of events that cannot happen together add. From these come the complement rule P(not A) = 1 − P(A), the addition rule, the probabilities in a distribution adding to 1, and the fact that no probability is above 1.",
  ["N-PROB-bounds-complement", "N-PROB-addition", "N-DIST-discrete", "N-PROB-diagrams"])
I("IDEA-test-logic", "Hypothesis testing", "Assume H₀, measure surprise, decide by a fixed rule",
  "A test calculates the probability of data at least as extreme as observed if H₀ were true and compares it with a pre-set α.",
  ["N-HT-hypotheses", "N-HT-p-value-test", "N-HT-critical-region", "N-HT-two-tailed", "N-HT-conclusion", "N-HT-meaning"])
I("IDEA-calculus-kinematics", "Kinematics", "Displacement, velocity and acceleration are linked by calculus",
  "Differentiate to go s → v → a; integrate (with a constant) to come back. Constant acceleration is the special case that gives suvat.",
  ["N-KIN-calculus", "N-KIN-graphs", "N-KIN-suvat-v", "N-KIN-suvat-s", "N-KIN-suvat-v2", "N-KIN-max-speed"])
I("IDEA-n2l-each-body", "Forces", "Draw the forces, then F = ma for each body (or the whole system)",
  "Every mechanics problem is: choose bodies, list all forces with directions, write resultant = ma along the motion, then use kinematics.",
  ["N-FORCE-n2", "N-FORCE-connected-line", "N-FORCE-pulley", "N-FORCE-string-breaks", "N-FORCE-normal-n3", "N-FORCE-friction"])
I("IDEA-models", "Modelling", "Every model is a set of named simplifications",
  "Particle, light inextensible string, smooth surface, constant g, linear or exponential growth: each removes one real effect. Criticising a model means naming the effect and its consequence.",
  ["N-MOD-particle", "N-MOD-strings-surfaces", "N-MOD-critique", "N-EXP-models", "N-COORD-line-models", "N-DIST-binomial-conditions"])
I("IDEA-exam-separate", "Exam conventions", "Exam rules are separate from the mathematics",
  "What counts as enough working (DR, show that, hence, determine), accuracy and context are conventions about marks; they never change what is true.",
  ["N-EXAM-exact-accuracy", "N-EXAM-show-that", "N-EXAM-hence", "N-EXAM-detailed-reasoning", "N-EXAM-command-words", "N-EXAM-context"])
