from lib import F

F("F-ARITHMETIC",
  "The real numbers are all the numbers on the number line: whole numbers, fractions, negatives and numbers like √2. "
  "They can be added and multiplied, and these rules hold for all real numbers a, b, c. "
  "(1) a + b = b + a and ab = ba. The order does not matter. "
  "(2) (a + b) + c = a + (b + c) and (ab)c = a(bc). The grouping does not matter. "
  "(3) a(b + c) = ab + ac. This is the distributive law: multiplication spreads over addition. "
  "(4) There is a number 0 with a + 0 = a, and a number 1 ≠ 0 with a × 1 = a. "
  "(5) Every a has a negative −a with a + (−a) = 0. "
  "(6) Every a ≠ 0 has a reciprocal 1/a with a × (1/a) = 1. "
  "Subtraction is defined as a − b = a + (−b). Division is defined as a ÷ b = a × (1/b), for b ≠ 0.",
  "definition",
  "These are the 'field axioms'. An axiom is a rule we agree to start from without proof. "
  "They are a choice: they define what we mean by 'a number system that behaves like ordinary arithmetic'. "
  "Every algebra step at AS (expanding, factorising, collecting terms, cancelling) is a chain of these six rules. So they are where every 'why?' about algebra ends.",
  "⚠ Some useful number systems break these rules. Matrices (grids of numbers multiplied by a special rule) do not satisfy AB = BA. Whole numbers alone have no reciprocals. The rules are the definition of a 'field', not a fact about the universe.")

F("F-ORDER",
  "Real numbers are ordered: for any real a, b exactly one of a < b, a = b, a > b is true. The order agrees with arithmetic in three ways. "
  "(1) If a < b then a + c < b + c for every c. "
  "(2) If a < b and c > 0 then ac < bc. "
  "(3) If a < b and b < c then a < c. "
  "'a > 0' is read 'a is positive'. a ≤ b means a < b or a = b.",
  "definition",
  "The order axioms (agreed starting rules) are what make inequalities, 'positive', 'maximum' and 'minimum' meaningful. "
  "Every inequality rule at AS is derived from these three rules. That includes the sign flip when multiplying by a negative, and x² ≥ 0.",
  "⚠ Complex numbers (A-level Further Maths) cannot be ordered in a way that obeys rule (2). There is no sensible meaning of 'i > 0'. So inequalities only make sense for real quantities.")

F("F-COMPLETENESS",
  "The real number line has no gaps. AS uses three consequences of this and takes them as given. "
  "(1) Every positive real number b has exactly one positive n-th root ⁿ√b for each whole n ≥ 1. That is a positive number whose n-th power is b. "
  "(2) Suppose a function's graph is an unbroken curve on an interval, and it takes a negative value and a positive value there. Then it must equal 0 somewhere between. This is the intermediate value property. "
  "(3) Suppose a quantity settles down to a single value as h → 0 (h gets closer and closer to 0). Then that value, the limit, is a real number. "
  "This lets aˣ be defined for every real x by filling in between the fractions x.",
  "result taken as given",
  "Without completeness √2 would not exist (it is not a fraction), so the equation x² = 2 would have no solution. "
  "AS uses these consequences constantly (surds, logs, limits, change of sign) but never proves them. "
  "They are proved from a precise definition of the real numbers in a first university analysis course.",
  "⚠ The proofs need a formal construction of the real numbers (Dedekind cuts or Cauchy sequences, 1870s), which is beyond A level. 'Unbroken curve' is made precise as 'continuous' in university analysis.")

F("F-EQUALITY",
  "a = b means a and b are the same number. This has three consequences. "
  "(1) Anything equal can be substituted for its equal. "
  "(2) Doing the same operation to both sides of a true equation gives a true equation. If a = b then a + c = b + c, ac = bc and f(a) = f(b). "
  "(3) Some operations can be undone: adding c, multiplying by c ≠ 0, applying a one-to-one function. "
  "After such an operation the new equation has exactly the same solutions as the old one. The two equations are equivalent (⇔). "
  "Some operations cannot be undone: multiplying by 0, multiplying by an expression that might be 0, squaring both sides. "
  "These only give ⇒ (the old equation implies the new one), so they can add false solutions. "
  "Dividing by an expression that might be 0 can lose solutions.",
  "definition",
  "Solving an equation means replacing it by simpler equivalent equations. Knowing which steps can be undone tells you when you must check answers and when you must not divide.",
  None)

F("F-LOGIC",
  "A statement is either true or false. P ⇒ Q ('P implies Q', 'if P then Q') means Q is true in every case where P is true. "
  "P ⇔ Q means P ⇒ Q and Q ⇒ P. 'For all x, P(x)' is false as soon as one x makes P(x) false. "
  "A proof is a finite chain of statements ending in the claim. "
  "Each statement is a premise (something given), a definition, an earlier result, or follows from earlier lines by a valid step. "
  "P ⇒ Q does NOT give Q ⇒ P (the converse).",
  "definition",
  "Every 'show that', 'prove' and 'determine' question is marked on this structure. These rules are the definition of valid reasoning used throughout mathematics. They are not themselves proved at AS.",
  "⚠ Mathematical logic (Gödel, 1931) shows a limit: any consistent set of axioms rich enough for arithmetic has true statements it cannot prove. This never affects AS work.")

F("F-FUNCTION",
  "A function f is a rule that gives each input x in a set (the domain) exactly one output f(x). "
  "The Cartesian plane has two perpendicular number lines (axes) crossing at the origin. A point is an ordered pair (x, y). "
  "The graph of y = f(x) is the set of all points (x, f(x)). "
  "The graph of an equation in x and y is the set of all points whose coordinates make it true.",
  "definition",
  "'Exactly one output' is the defining choice. It is why a graph of a function meets each vertical line at most once. "
  "It is also why inverse functions (like log) only exist for one-to-one functions, where different inputs give different outputs. "
  "Coordinates turn geometry into algebra: a point is on a curve exactly when its coordinates satisfy the equation.",
  "⚠ AS uses functions informally (the spec says 'in an informal sense'). Domain, range, one-to-one and composite functions are made formal in Year 2.")

F("F-POWER",
  "For a real number a and a whole number n ≥ 1, aⁿ means a × a × … × a with n factors of a. a is the base, n the index (power, exponent).",
  "definition",
  "This is the only meaning of a power that needs no argument. Every other kind of power (a⁰, a⁻ⁿ, a^(1/n), a^x for real x) is then DEFINED so that the laws proved for whole-number powers keep working.",
  "⚠ Powers like 2^√2, or e^x for every real x, need limits (the no-gaps property of the number line). "
  "Powers of negative numbers with fractional indices, like (−8)^(1/3), are avoided at AS. They cannot be made to obey all the laws.")

F("F-EUCLID",
  "These facts of flat-plane geometry from GCSE are taken as given. "
  "Angles on a straight line add to 180°. The angles of a triangle add to 180°. "
  "Triangles with equal angles (similar triangles) have sides in the same ratio. "
  "In a right-angled triangle with hypotenuse c and other sides a, b, a² + b² = c² (Pythagoras), and its converse is also true. "
  "Base angles of an isosceles triangle are equal. The area of a triangle is ½ × base × perpendicular height. "
  "The angle at the centre of a circle is twice the angle at the circumference.",
  "result taken as given",
  "These results are proved in Euclid's Elements from Euclid's axioms, which AS does not revisit. "
  "Coordinate geometry, trigonometry and vectors all rest on them. Distance comes from Pythagoras. sin and cos ratios exist because similar triangles have equal ratios.",
  "⚠ They are true in flat (Euclidean) space only. On a sphere, triangle angles add to more than 180°. In general relativity, space-time is curved. "
  "In the 19th century, Lobachevsky, Bolyai and Gauss showed that Euclid's parallel postulate cannot be proved from his other axioms.")

F("F-UNITCIRCLE",
  "Draw the circle of radius 1 centred at the origin. An angle θ is measured from the positive x-axis: anticlockwise is positive, clockwise negative. "
  "A full turn is 360° (a convention, from Babylonian astronomy). "
  "The line from the origin at angle θ meets the circle at the point P. DEFINE cos θ = the x-coordinate of P and sin θ = the y-coordinate of P. "
  "This works for every angle, including negative angles and angles over 360°.",
  "definition",
  "The right-angled-triangle definitions (opposite/hypotenuse) only work for angles between 0° and 90°. "
  "The unit-circle definition agrees with them there and extends them to all angles. That is why trig equations have infinitely many solutions and trig graphs repeat.",
  "⚠ In calculus (Year 2 onwards) angles are measured in radians (full turn = 2π), because only then is d/dx(sin x) = cos x. Degrees are a convention, not a property of circles.")

F("F-DERIVATIVE",
  "For a function f, the gradient of the chord from (x, f(x)) to (x + h, f(x + h)) is [f(x + h) − f(x)]/h. "
  "The derivative is DEFINED as the limit of this as h → 0, when the limit exists: f′(x) = lim (h→0) [f(x + h) − f(x)]/h. "
  "It is the gradient of the curve (of the tangent) at x. Notation: f′(x) = dy/dx when y = f(x). "
  "Three limit rules are taken as given. The limit of a sum is the sum of the limits. A constant factor comes out of a limit. "
  "And lim (h→0) of a polynomial in h is its value at h = 0.",
  "definition",
  "The gradient of a curve at a point cannot be computed from two points directly (it would be 0/0). "
  "Defining it as the limit of chord gradients makes 'gradient at a point' precise. Every differentiation rule at AS is derived from it.",
  "⚠ 'Limit' is defined precisely by the ε–δ definition (Cauchy, Weierstrass, 19th century); AS uses the intuitive idea. "
  "Some functions (like |x| at 0) have no derivative at a point because the left and right chord limits disagree.")

F("F-INTEGRAL",
  "(1) Definition: F is an antiderivative of f if F′(x) = f(x). The indefinite integral ∫f(x) dx means the whole family of antiderivatives. "
  "(2) Taken as given: two functions with the same derivative on an interval differ by a constant (this is proved beyond AS, at university). "
  "(3) Taken as given (the fundamental theorem of calculus): suppose f is continuous on [a, b] and F′ = f. "
  "Then the signed area between y = f(x) and the x-axis from x = a to x = b equals F(b) − F(a). This is written ∫ₐᵇ f(x) dx. "
  "'Signed' means area above the axis counts positive, and area below counts negative.",
  "result taken as given",
  "AS spec 1.08a asks you to know and use the fundamental theorem, not prove it. It links two different problems (gradients and areas). That is why integration can be done by 'reversing differentiation'.",
  "⚠ The proof shows the area function A(x) has A′(x) = f(x). It needs a precise definition of area as a limit of sums (the Riemann integral) and the mean value theorem. "
  "It is sketched in Year 2 and proved in university analysis.")

F("F-E",
  "Look at the exponential functions y = aˣ (a > 0). Their gradient at x = 0 grows with a: about 0.69 for a = 2 and about 1.10 for a = 3. "
  "DEFINE e as the base for which the gradient of y = eˣ at x = 0 is exactly 1. Its existence is taken as given; e = 2.71828… (also e = lim (n→∞) (1 + 1/n)ⁿ).",
  "definition",
  "This choice of base makes the derivative of eˣ equal to eˣ itself. "
  "So e is the natural base for any model in which a rate of change is proportional to the amount present.",
  "⚠ Proving that such a base exists, and that it equals lim (1 + 1/n)ⁿ, needs limits and the intermediate value property. Both come from the no-gaps property of the number line. "
  "e is irrational (Euler 1737) and transcendental (Hermite 1873).")

F("F-PROBABILITY",
  "An experiment has a set S of all possible outcomes (the sample space). An event is a set of outcomes. "
  "A probability P gives each event a number, following three rules. "
  "(1) P(A) ≥ 0 for every event A. (2) P(S) = 1. "
  "(3) If A and B cannot both happen (mutually exclusive), P(A or B) = P(A) + P(B). "
  "If all n outcomes in S are equally likely, these rules force P(A) = (number of outcomes in A)/n.",
  "definition",
  "These are Kolmogorov's axioms (1933). Every probability rule at AS (complement rule, addition rule, ≤ 1) is derived from them. "
  "Whether probability means long-run frequency or degree of belief is a separate (philosophical) question. The axioms work for both.",
  "⚠ For infinitely many events, rule (3) is extended to countably many events; AS only needs finitely many.")

F("F-DATA",
  "A population is the whole set of items of interest. A census measures every member. A sample is a subset. "
  "A sampling frame is the list from which a sample is drawn. "
  "A variable is a quantity recorded for each item. It is categorical (qualitative) or numerical. "
  "Numerical data is discrete (separate values) or continuous (any value in a range). "
  "A statistic is a number calculated from data. "
  "The standard summaries (mean, median, mode, quartiles, range, IQR, variance, standard deviation) are DEFINED by agreed rules.",
  "definition",
  "Statistics starts from definitions, not theorems: a mean or a quartile is a choice of how to summarise. "
  "Knowing they are choices lets you judge which one suits a situation (median for skewed data, for example).",
  "⚠ Different textbooks and software use slightly different rules for quartiles and for variance (dividing by n or by n − 1). OCR AS uses ÷ n and accepts either quartile convention when not specified.")

F("F-SIGNIFICANCE",
  "This is the convention for a hypothesis test. "
  "Before collecting data, choose a null hypothesis H₀ (a specific value of the parameter) and an alternative H₁. "
  "Also fix a significance level α, for example 5%. "
  "Assuming H₀ is true, calculate the probability of a result at least as extreme as the one observed (in the direction of H₁). "
  "If that probability is ≤ α, reject H₀ in favour of H₁; otherwise do not reject H₀.",
  "convention",
  "A sample can never prove a hypothesis about a population; any result could happen by chance. "
  "The test is an agreed decision rule that limits the probability of wrongly rejecting a true H₀ to at most α. "
  "The rule itself is a convention (Fisher; Neyman and Pearson, 1920s–30s), not a theorem.",
  "⚠ The choice of 5% is a habit, not a law. Modern statistics also uses confidence intervals and Bayesian methods, and criticises rigid p ≤ 0.05 thresholds.")

F("F-VECTOR",
  "A vector is a quantity with a size (magnitude) and a direction, such as a displacement. "
  "In two dimensions every vector can be written in exactly one way as xi + yj. Here i and j are unit vectors (length 1) along the positive x- and y-axes. "
  "In column form it is written as x over y. "
  "Vectors are added by placing them nose to tail, which is the same as adding components: (a i + b j) + (c i + d j) = (a + c)i + (b + d)j. "
  "Multiplying by a real number k multiplies both components by k. Two vectors are equal exactly when their components are equal.",
  "definition",
  "Vectors package 'how far and which way' into one object. The component description converts geometry (directions, parallel lines, routes) into arithmetic on pairs of numbers.",
  "⚠ At AS vectors are 2D; Year 2 adds 3D (a k component). "
  "In physics, a quantity is a vector only if it combines by the nose-to-tail rule. For forces and displacements this is a fact found by experiment.")

F("F-NEWTON",
  "Newton's laws, for a particle of constant mass m. "
  "(N1) If the resultant (total) force on it is zero, it stays at rest or moves with constant velocity. "
  "(N2) The resultant force F and the acceleration a satisfy F = ma. As vectors they point the same way. "
  "(N3) If body A exerts a force on body B, then B exerts a force on A of equal size in the opposite direction. "
  "Forces are vectors: several forces on a particle have the same effect as their vector sum (the resultant).",
  "result taken as given",
  "These are empirical laws (found and tested by experiment), not theorems. "
  "F = ma is also partly a definition. The newton is defined as the force giving 1 kg an acceleration of 1 m s⁻². Mass is measured by comparing accelerations. "
  "Everything in AS mechanics is derived from these laws plus kinematics (the equations of motion).",
  "⚠ Newton's laws fail at speeds near the speed of light (special relativity) and for atoms and electrons (quantum mechanics). "
  "N1 and N2 hold only in non-accelerating (inertial) frames of reference. For variable mass (rockets), F = d(mv)/dt is needed.")

F("F-MODEL",
  "These modelling conventions are used unless a question says otherwise. "
  "An object is a particle: all its mass is at one point, and size and rotation are ignored. "
  "Near the Earth's surface every particle falls with the same constant acceleration g = 9.8 m s⁻² downwards, so its weight is W = mg. "
  "Air resistance is ignored. "
  "A light string has negligible mass. An inextensible string does not stretch. "
  "A smooth surface or pulley exerts no friction. A rough surface can exert friction opposing motion (or the motion that would happen).",
  "convention",
  "Real objects are too complicated to describe exactly. These are deliberate simplifications that make Newton's laws solvable. "
  "Each one is a premise you may be asked to criticise, and each removes a specific effect.",
  "⚠ g varies with latitude and height (about 9.78 to 9.83 m s⁻² at the surface). It decreases as 1/r² with distance r from the Earth's centre. "
  "Air resistance grows with speed. Every 'light', 'smooth', 'inextensible' is an idealisation, never exactly true.")

F("F-SI",
  "The SI system fixes base units: metre (m) for length, second (s) for time, kilogram (kg) for mass. Every other unit is built from these (m s⁻¹, m s⁻², N = kg m s⁻²). "
  "An equation between physical quantities must have the same units on both sides; quantities are converted to base units before substituting.",
  "convention",
  "Units are chosen standards, not facts. Working in one consistent system is what lets F = ma hold with no extra constant (that is how the newton is defined).",
  None)

F("F-EXAM",
  "These are the OCR H230 conventions, from the specification and mark schemes. "
  "Non-exact answers go to 3 significant figures unless told otherwise. Angles in degrees to 1 decimal place are also accepted. "
  "'Exact' means surds, fractions, π, e, ln, not rounded decimals. "
  "Command words fix what working is needed. 'Write down' or 'state' needs no working. 'Find' or 'calculate': a correct answer alone can score, but show a method, because a wrong answer with no working scores 0. "
  "'Determine', 'show' or 'prove' needs full justification. "
  "'Show detailed reasoning' needs algebraic working without calculator-only steps. "
  "Use g = 9.8 m s⁻² unless stated.",
  "convention",
  "These rules decide how marks are awarded but say nothing about what is mathematically true. They are kept separate from the mathematics so that the 'why' never depends on an exam rule.",
  None)
