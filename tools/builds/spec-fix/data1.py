D = {}
U = []
def o(code, topic, text, guidance="", dfe=""):
    D[code] = dict(topic=topic, text=text, guidance=guidance, dfe=dfe)

# p20
o("1.01a", "Proof",
  "Understand and be able to use the structure of mathematical proof, proceeding from given assumptions through a series of logical steps to a conclusion.",
  "In particular, learners should use methods of proof including proof by deduction and proof by exhaustion.", "MA1")
o("1.01b", "Proof",
  "Understand and be able to use the logical connectives ≡, ⇒, ⇔.",
  "Learners should be familiar with the language associated with the logical connectives: “congruence”, “if.....then” and “if and only if” (or “iff”).")
o("1.01c", "Proof",
  "Be able to show disproof by counter example.",
  "Learners should understand that this means that, given a statement of the form “if P(x) is true then Q(x) is true”, finding a single x for which P(x) is true but Q(x) is false is to offer a disproof by counter example. "
  "Questions requiring a proof will be set on content with which the learner is expected to be familiar e.g. through study of GCSE (9–1) or AS Level Mathematics. "
  "Learners are expected to understand and be able to use terms such as “integer”, “real”, “rational” and “irrational”.")
# p21
o("1.02a", "Indices",
  "Understand and be able to use the laws of indices for all rational exponents.",
  "Includes negative and zero indices. Problems may involve the application of more than one of the following laws: "
  "xᵃ × xᵇ = xᵃ⁺ᵇ, xᵃ ÷ xᵇ = xᵃ⁻ᵇ, (xᵃ)ᵇ = xᵃᵇ; x⁻ᵃ = 1/xᵃ, x^(m/n) = ⁿ√(xᵐ), x⁰ = 1.", "MB1")
o("1.02b", "Surds",
  "Be able to use and manipulate surds, including rationalising the denominator.",
  "Learners should understand and use the equivalence of surd and index notation.", "MB2")
o("1.02c", "Simultaneous equations",
  "Be able to solve simultaneous equations in two variables by elimination and by substitution, including one linear and one quadratic equation.",
  "The equations may contain brackets and/or fractions. e.g. y = 4 − 3x and y = x² + 2x − 2; 2xy + y² = 4 and 2x + 3y = 9", "MB4")
# p22
o("1.02d", "Quadratic functions",
  "Be able to work with quadratic functions and their graphs, and the discriminant (D or Δ) of a quadratic function, including the conditions for real and repeated roots.",
  "i.e. Use the conditions: 1. b² − 4ac > 0 ⇒ real distinct roots; 2. b² − 4ac = 0 ⇒ repeated roots; 3. b² − 4ac < 0 ⇒ roots are not real; "
  "to determine the number and nature of the roots of a quadratic equation and relate the results to a graph of the quadratic function.", "MB3")
o("1.02e", "Quadratic functions",
  "Be able to complete the square of the quadratic polynomial ax² + bx + c.",
  "e.g. Writing y = ax² + bx + c in the form y = a(x + p)² + q in order to find the line of symmetry x = −p, the turning point (−p, q) and to determine the nature of the roots of the equation ax² + bx + c = 0 for example 2(x + 3)² + 4 = 0 has no real roots because 4 > 0.")
o("1.02f", "Quadratic functions",
  "Be able to solve quadratic equations including quadratic equations in a function of the unknown.",
  "e.g. x⁴ − 5x² + 6 = 0, x^(2/3) − 5x^(1/3) + 4 = 0 or 5/(2x − 1)² − 10/(2x − 1) = 1.")
# p23
o("1.02g", "Inequalities",
  "Be able to solve linear and quadratic inequalities in a single variable and interpret such inequalities graphically, including inequalities with brackets and fractions.",
  "e.g. 10 < 3x + 1 < 16, (2x + 5)(x + 3) > 0. [Quadratic equations with complex roots are excluded.]", "MB5")
o("1.02h", "Inequalities",
  "Be able to express solutions through correct use of ‘and’ and ‘or’, or through set notation.",
  "Familiarity is expected with the correct use of set notation for intervals, e.g. {x : x > 3}, {x : −2 ≤ x ≤ 4}, {x : x > 3} ∪ {x : −2 ≤ x ≤ 4}, {x : x > 3} ∩ {x : −2 ≤ x ≤ 4}, ∅. "
  "Familiarity is expected with interval notation, e.g. (2, 3), [2, 3) and [2, ∞).")
o("1.02i", "Inequalities",
  "Be able to represent linear and quadratic inequalities such as y > x + 1 and y > ax² + bx + c graphically.")
o("1.02j", "Polynomials",
  "Be able to manipulate polynomials algebraically.",
  "Includes expanding brackets, collecting like terms, factorising, simple algebraic division and use of the factor theorem. "
  "Learners should be familiar with the factor theorem as: 1. f(a) = 0 ⇔ (x − a) is a factor of f(x); 2. f(b/a) = 0 ⇔ (ax − b) is a factor of f(x). "
  "They should be able to use the factor theorem to find a linear factor of a polynomial normally of degree ≤ 3. They may also be required to find factors of a polynomial, using any valid method, e.g. by inspection. "
  "Learners should be familiar with the terms “quadratic”, “cubic” and “parabola”.", "MB6")
# p24
o("1.02m", "Curve sketching", "Understand and be able to use graphs of functions.",
  "The difference between plotting and sketching a curve should be known. See Section 2b.", "MB7")
o("1.02n", "Curve sketching", "Be able to sketch curves defined by simple equations including polynomials.",
  "e.g. Familiarity is expected with sketching a polynomial of degree ≤ 4 in factorised form, including repeated roots. "
  "Sketches may require the determination of stationary points and, where applicable, distinguishing between them.")
o("1.02o", "Curve sketching", "Be able to sketch curves defined by y = a/x and y = a/x² (including their vertical and horizontal asymptotes).")
o("1.02p", "Curve sketching", "Be able to interpret the algebraic solution of equations graphically.")
o("1.02q", "Curve sketching", "Be able to use intersection points of graphs to solve equations.",
  "Intersection points may be between two curves one or more of which may be a polynomial, a trigonometric, an exponential or a reciprocal graph.")
o("1.02r", "Curve sketching", "Understand and be able to use proportional relationships and their graphs.",
  "i.e. Understand and use different proportional relationships and relate them to linear, reciprocal or other graphs of variation.")
# p25
U.append(dict(section="1.02", topic="Functions",
  text="AS learners should understand and be able to apply functions and function notation in an informal sense in the context of the factor theorem (1.02j), transformations of graphs (1.02w), differentiation (section 1.07) and the fundamental theorem of calculus (1.08a).",
  dfe="MB8", after="1.02r"))
o("1.02w", "Graph transformations",
  "Understand the effect of simple transformations on the graph of y = f(x) including sketching associated graphs, describing transformations and finding relevant equations: y = af(x), y = f(x) + a, y = f(x + a) and y = f(ax), for any real a.",
  "Only single transformations will be requested. Translations may be specified by a two-dimensional column vector.", "MB9")
o("1.03a", "Straight lines",
  "Understand and be able to use the equation of a straight line, including the forms y = mx + c, y − y₁ = m(x − x₁) and ax + by + c = 0.",
  "Learners should be able to draw a straight line given its equation and to form the equation given a graph of the line, the gradient and one point on the line, or at least two points on the line. "
  "Learners should be able to use straight lines to find: 1. the coordinates of the midpoint of a line segment joining two points, 2. the distance between two points and 3. the point of intersection of two lines.", "MC1")
o("1.03b", "Straight lines",
  "Be able to use the gradient conditions for two straight lines to be parallel or perpendicular.",
  "i.e. For parallel lines m₁ = m₂ and for perpendicular lines m₁m₂ = −1.")
o("1.03c", "Straight lines", "Be able to use straight line models in a variety of contexts.",
  "These problems may be presented within realistic contexts including average rates of change.")
# p26
o("1.03d", "Circles",
  "Understand and be able to use the coordinate geometry of a circle including using the equation of a circle in the form (x − a)² + (y − b)² = r².",
  "Learners should be able to draw a circle given its equation or to form the equation given its centre and radius.", "MC2")
o("1.03e", "Circles", "Be able to complete the square to find the centre and radius of a circle.")
o("1.03f", "Circles",
  "Be able to use the following circle properties in the context of problems in coordinate geometry: 1. the angle in a semicircle is a right angle, 2. the perpendicular from the centre of a circle to a chord bisects the chord, 3. the radius of a circle at a given point on its circumference is perpendicular to the tangent to the circle at that point.",
  "Learners should also be able to investigate whether or not a line and a circle or two circles intersect.")
o("1.04a", "Binomial expansion",
  "Understand and be able to use the binomial expansion of (a + bx)ⁿ for positive integer n and the notations n! and ⁿCᵣ, ₙCᵣ or (ⁿᵣ), with ⁿC₀ = ⁿCₙ = 1.",
  "e.g. Find the coefficient of the x³ term in the expansion of (2 − 3x)⁷. "
  "Learners should be able to calculate binomial coefficients. They should also know the relationship of the binomial coefficients to Pascal’s triangle and their use in a binomial expansion. "
  "They should also know that 0! = 1.", "MD1")
o("1.04b", "Binomial expansion", "Understand and know the link to binomial probabilities.")
# p27
o("1.05a", "sin, cos and tan for all arguments",
  "Understand and be able to use the definitions of sine, cosine and tangent for all arguments.", "", "ME1")
o("1.05b", "Sine and cosine rules", "Understand and be able to use the sine and cosine rules.",
  "Questions may include the use of bearings and require the use of the ambiguous case of the sine rule.")
o("1.05c", "Sine and cosine rules", "Understand and be able to use the area of a triangle in the form ½ab sin C.")
o("1.05f", "Graphs of the basic trigonometric functions / Exact values of trigonometric functions",
  "Understand and be able to use the sine, cosine and tangent functions, their graphs, symmetries and periodicities.",
  "Includes knowing and being able to use exact values of sin θ and cos θ for θ = 0°, 30°, 45°, 60°, 90°, 180° and multiples thereof and exact values of tan θ for θ = 0°, 30°, 45°, 60°, 180° and multiples thereof.", "ME3")
o("1.05j", "Trigonometric identities",
  "Understand and be able to use tan θ ≡ sin θ/cos θ and sin²θ + cos²θ ≡ 1.",
  "In particular, these identities may be used in solving trigonometric equations and simple trigonometric proofs.", "ME5")
o("1.05o", "Trigonometric equations",
  "Be able to solve simple trigonometric equations in a given interval, including quadratic equations in sin θ, cos θ and tan θ and equations involving multiples of the unknown angle.",
  "e.g. sin θ = 0.5 for 0 ≤ θ < 360°; 6 sin²θ + cos θ − 4 = 0 for 0 ≤ θ < 360°; tan 3θ = −1 for −180° < θ < 180°", "ME7")
# p28
o("1.06a", "Properties of the exponential function",
  "Know and use the function aˣ and its graph, where a is positive. Know and use the function eˣ and its graph.",
  "Examples may include the comparison of two population models or models in a biological or financial context.", "MF1")
o("1.06b", "Gradient of eᵏˣ",
  "Know that the gradient of eᵏˣ is equal to keᵏˣ and hence understand why the exponential model is suitable in many applications.", "", "MF2")
o("1.06c", "Properties of the logarithm",
  "Know and use the definition of logₐ x (for x > 0) as the inverse of aˣ (for all x), where a is positive.",
  "Learners should be able to convert from index to logarithmic form and vice versa as a = bᶜ ⇔ c = log_b a. The values logₐ a = 1 and logₐ 1 = 0 should be known.", "MF3")
o("1.06d", "Properties of the logarithm", "Know and use the function ln x and its graph.")
o("1.06e", "Properties of the logarithm", "Know and use ln x as the inverse function of eˣ.",
  "e.g. In solving equations involving logarithms or exponentials. The values ln e = 1 and ln 1 = 0 should be known.")
# p29
o("1.06f", "Laws of logarithms",
  "Understand and be able to use the laws of logarithms: 1. logₐ x + logₐ y = logₐ(xy); 2. logₐ x − logₐ y ≡ logₐ(x/y); 3. k logₐ x = logₐ xᵏ (including, for example, k = −1 and k = −½).",
  "Learners should be able to use these laws in solving equations and simplifying expressions involving logarithms. [Change of base is excluded.]", "MF4")
o("1.06g", "Equations involving exponentials",
  "Be able to solve equations of the form aˣ = b for a > 0.",
  "Includes solving equations which can be reduced to this form such as 2ˣ = 3²ˣ⁻¹, either by reduction to the form aˣ = b or by taking logarithms of both sides.", "MF5")
o("1.06h", "Reduction to linear form",
  "Be able to use logarithmic graphs to estimate parameters in relationships of the form y = axⁿ and y = kbˣ, given data for x and y.",
  "Learners should be able to reduce equations of these forms to a linear form and hence estimate values of a and n, or k and b by drawing graphs using given experimental data and using appropriate calculator functions.", "MF6")
o("1.06i", "Modelling using exponential functions",
  "Understand and be able to use exponential growth and decay and use the exponential function in modelling.",
  "Examples may include the use of e in continuous compound interest, radioactive decay, drug concentration decay and exponential growth as a model for population growth. Includes consideration of limitations and refinements of exponential models.", "MF7")
# p30
o("1.07a", "Gradients",
  "Understand and be able to use the derivative of f(x) as the gradient of the tangent to the graph of y = f(x) at a general point (x, y).", "", "MG1")
o("1.07b", "Gradients",
  "Understand and be able to use the gradient of the tangent at a point where x = a as: 1. the limit of the gradient of a chord as x tends to a; 2. a rate of change of y with respect to x.",
  "Learners should be able to use the notation dy/dx to denote the rate of change of y with respect to x. Learners should be able to use the notations f′(x) and dy/dx and recognise their equivalence.")
o("1.07c", "Gradients", "Understand and be able to sketch the gradient function for a given curve.")
o("1.07d", "Gradients", "Understand and be able to find second derivatives.",
  "Learners should be able to use the notations f″(x) and d²y/dx² and recognise their equivalence.")
o("1.07e", "Gradients", "Understand and be able to use the second derivative as the rate of change of gradient.",
  "e.g. For distinguishing between maximum and minimum points.")
o("1.07g", "Differentiation from first principles",
  "Be able to show differentiation from first principles for small positive integer powers of x.",
  "In particular, learners should be able to use the definition f′(x) = lim_(h→0) [f(x + h) − f(x)]/h including the notation. [Integer powers greater than 4 are excluded.]", "MG1")
o("1.07i", "Differentiation of standard functions",
  "Be able to differentiate xⁿ, for rational values of n, and related constant multiples, sums and differences.", "", "MG2")
# p31
T = "Tangents, normals, stationary points, increasing and decreasing functions"
o("1.07m", T, "Be able to apply differentiation to find the gradient at a point on a curve and the equations of tangents and normals to a curve.", "", "MG3")
o("1.07n", T, "Be able to apply differentiation to find and classify stationary points on a curve as either maxima or minima.",
  "Classification may involve use of the second derivative or first derivative or other methods.")
o("1.07o", T, "Be able to identify where functions are increasing or decreasing.",
  "i.e. To be able to use the sign of dy/dx to determine whether the function is increasing or decreasing.")
o("1.08a", "Fundamental theorem of calculus", "Know and be able to use the fundamental theorem of calculus.",
  "i.e. Learners should know that integration may be defined as the reverse of differentiation and be able to apply the result that ∫ f(x) dx = F(x) + c ⇔ f(x) = d/dx (F(x)), for sufficiently well-behaved functions. "
  "Includes understanding and being able to use the terms indefinite and definite when applied to integrals.", "MH1")
o("1.08b", "Indefinite integrals", "Be able to integrate xⁿ where n ≠ −1 and related sums, differences and constant multiples.",
  "Learners should also be able to solve problems involving the evaluation of a constant of integration e.g. to find the equation of the curve through (−1, 2) for which dy/dx = 2x + 1.", "MH2")
o("1.08d", "Definite integrals and areas", "Be able to evaluate definite integrals.", "", "MH3")
o("1.08e", "Definite integrals and areas", "Be able to use a definite integral to find the area between a curve and the x-axis.",
  "This area is defined to be that enclosed by a curve, the x-axis and two ordinates. Areas may be included which are partly below and partly above the x-axis, or entirely below the x-axis.")
# p32  (column vectors written as (x, y)ᵀ)
o("1.10a", "Vectors", "Be able to use vectors in two dimensions.",
  "i.e. Learners should be able to use vectors expressed as x𝐢 + y𝐣 or as a column vector (x, y)ᵀ and use vector notation appropriately either as AB→ or 𝐚. "
  "Learners should know the difference between a scalar and a vector, and should distinguish between them carefully when writing by hand.", "MJ1")
o("1.10c", "Magnitude and direction of vectors",
  "Be able to calculate the magnitude and direction of a vector and convert between component form and magnitude/direction form.",
  "Learners should know that the modulus of a vector is its magnitude and the direction of a vector is given by the angle the vector makes with a horizontal line parallel to the positive x-axis. The direction of a vector will be taken to be in the interval [0°, 360°). "
  "Includes use of the notation |𝐚| for the magnitude of 𝐚 and |OA→| for the magnitude of OA→. "
  "Learners should be able to calculate the magnitude of a vector (x, y)ᵀ as √(x² + y²) and its direction by tan⁻¹(y/x).", "MJ2")
o("1.10d", "Basic operations on vectors",
  "Be able to add vectors diagrammatically and perform the algebraic operations of vector addition and multiplication by scalars, and understand their geometrical interpretations.",
  "i.e. Either a scaling of a single vector or a displacement from one position to another by adding one or more vectors, often in the form of a triangle of vectors.", "MJ3")
# p33
o("1.10e", "Distance between points", "Understand and be able to use position vectors.",
  "Learners should understand the meaning of displacement vector, component vector, resultant vector, parallel vector, equal vector and unit vector.", "MJ4")
o("1.10f", "Distance between points", "Be able to calculate the distance between two points represented by position vectors.",
  "i.e. The distance between the points a𝐢 + b𝐣 and c𝐢 + d𝐣 is √((c − a)² + (d − b)²).")
o("1.10g", "Problem solving using vectors", "Be able to use vectors to solve problems in pure mathematics and in context, including forces.", "", "MJ5")
# p34
o("2.01a", "Statistical sampling", "Understand and be able to use the terms ‘population’ and ‘sample’.", "", "MK1")
o("2.01b", "Statistical sampling", "Be able to use samples to make informal inferences about the population.")
o("2.01c", "Statistical sampling", "Understand and be able to use sampling techniques, including simple random sampling and opportunity sampling.",
  "When considering random samples, learners may assume that the population is large enough to sample without replacement unless told otherwise.")
o("2.01d", "Statistical sampling", "Be able to select or critique sampling techniques in the context of solving a statistical problem, including understanding that different samples can lead to different conclusions about the population.",
  "Learners should be familiar with (and be able to critique in context) the following sampling methods, but will not be required to carry them out: systematic, stratified, cluster and quota sampling.")
# p35
o("2.02a", "Single variable data", "Be able to interpret tables and diagrams for single-variable data.",
  "e.g vertical line charts, dot plots, bar charts, stem-and-leaf diagrams, box-and-whisker plots, cumulative frequency diagrams and histograms (with either equal or unequal class intervals). Includes non-standard representations.", "ML1")
o("2.02b", "Single variable data", "Understand that area in a histogram represents frequency.",
  "Includes the link between histograms and probability distributions. Includes understanding, in context, the advantages and disadvantages of different statistical diagrams.")
o("2.02c", "Bivariate data", "Be able to interpret scatter diagrams and regression lines for bivariate data, including recognition of scatter diagrams which include distinct sections of the population.",
  "Learners may be asked to add to diagrams in order to interpret data, but not to draw complete scatter diagrams. [Calculation of equations of regression lines is excluded.]", "ML2")
o("2.02d", "Bivariate data", "Be able to understand informal interpretation of correlation.")
o("2.02e", "Bivariate data", "Be able to understand that correlation does not imply causation.")
o("2.02f", "Measures of average and spread", "Be able to calculate and interpret measures of central tendency and variation, including mean, median, mode, percentile, quartile, inter-quartile range, standard deviation and variance.",
  "Includes understanding that standard deviation is the root mean square deviation from the mean. Includes using the mean and standard deviation to compare distributions.", "ML3")
# p36
o("2.02g", "Calculations of mean and standard deviation",
  "Be able to calculate mean and standard deviation from a list of data, from summary statistics or from a frequency distribution, using calculator statistical functions.",
  "Includes understanding that, in the case of a grouped frequency distribution, the calculated mean and standard deviation are estimates. "
  "Learners should understand and be able to use the following formulae for standard deviation: "
  "√(Σ(x − x̄)²/n) = √(Σx²/n − x̄²), √(Σf(x − x̄)²/Σf) = √(Σfx²/Σf − x̄²) "
  "[Formal estimation of population variance from a sample is excluded. Learners should be aware that there are different naming and symbol conventions for these measures and what the symbols on their calculator represent.]", "ML3")
o("2.02h", "Outliers and cleaning data", "Recognise and be able to interpret possible outliers in data sets and statistical diagrams.", "", "ML4")
o("2.02i", "Outliers and cleaning data", "Be able to select or critique data presentation techniques in the context of a statistical problem.")
o("2.02j", "Outliers and cleaning data", "Be able to clean data, including dealing with missing data, errors and outliers.",
  "Learners should be familiar with definitions of outliers: 1. more than 1.5 × (interquartile range) from the nearer quartile; 2. more than 2 × (standard deviation) away from the mean.")
o("2.03a", "Mutually exclusive and independent events",
  "Understand and be able to use mutually exclusive and independent events when calculating probabilities.",
  "Includes understanding and being able to use the notation: P(A), P(A′), P(X = 2), P(X = x). Includes linking their knowledge of probability to probability distributions.", "MM1")
o("2.03b", "Probability", "Be able to use appropriate diagrams to assist in the calculation of probabilities.",
  "Includes tree diagrams, sample space diagrams, Venn diagrams.", "MM1")
# p37
o("2.04a", "Discrete probability distributions",
  "Understand and be able to use simple, finite, discrete probability distributions, defined in the form of a table or a formula such as: P(X = x) = 0.05x(x + 1) for x = 1, 2, 3.",
  "[Calculation of mean and variance of discrete random variables is excluded.]", "MN1")
o("2.04b", "Discrete probability distributions", "Understand and be able to use the binomial distribution, as a model.")
o("2.04c", "Discrete probability distributions", "Be able to calculate probabilities using the binomial distribution, using appropriate calculator functions.",
  "Includes understanding and being able to use the formula P(X = x) = (ⁿₓ)pˣ(1 − p)ⁿ⁻ˣ and the notation X ~ B(n, p). "
  "Learners should understand the conditions for a random variable to have a binomial distribution, be able to identify which of the modelling conditions (assumptions) is/are relevant to a given scenario and be able to explain them in context. They should understand the distinction between conditions and assumptions.")
# p38
o("2.05a", "The language of hypothesis testing",
  "Understand and be able to use the language of statistical hypothesis testing, developed through a binomial model: null hypothesis, alternative hypothesis, significance level, test statistic, 1-tail test, 2-tail test, critical value, critical region, acceptance region, p-value.",
  "Hypotheses should be stated in terms of parameter values (where relevant) and the meanings of symbols should be stated. For example, "
  "“H₀ : p = 0.7, H₁ : p ≠ 0.7, where p is the population proportion in favour of the resolution”. "
  "Conclusions should be stated in such a way as to reflect the fact that they are not certain. For example, "
  "“There is evidence at the 5% level to reject H₀. It is likely that the mean mass is less than 500 g.” "
  "“There is no evidence at the 2% level to reject H₀. There is no reason to suppose that the mean journey time has changed.” "
  "Some examples of incorrect conclusion are as follows: “H₀ is rejected. Waiting times have increased.” "
  "“Accept H₀. Plants in this area have the same height as plants in other areas.”", "MO1")
T2 = "Hypothesis test for the proportion in a binomial distribution"
o("2.05b", T2, "Be able to conduct a statistical hypothesis test for the proportion in the binomial distribution and interpret the results in context.", "", "MO2")
o("2.05c", T2, "Understand that a sample is being used to make an inference about the population and appreciate that the significance level is the probability of incorrectly rejecting the null hypothesis.",
  "Learners should be able to use a calculator to find critical values. Includes understanding that, where the significance level of a test is specified, the probability of the test statistic being in the rejection region will always be less than or equal to this level. [The use of normal approximation is excluded.]")
# p39
o("3.01a", "SI units", "Understand and be able to use the fundamental quantities and units in the S.I. system: length (in metres), time (in seconds), mass (in kilograms).",
  "Learners should understand that these three base quantities are mutually independent.", "MP1")
o("3.01b", "SI units", "Understand and be able to use derived quantities and units: velocity (m/s or m s⁻¹), acceleration (m/s² or m s⁻²), force (N), weight (N).",
  "Learners should be able to add the appropriate unit to a given quantity.")
o("3.02a", "Language of kinematics", "Understand and be able to use the language of kinematics: position, displacement, distance, distance travelled, velocity, speed, acceleration, equation of motion.",
  "Learners should understand the vector nature of displacement, velocity and acceleration and the scalar nature of distance travelled and speed.", "MQ1")
o("3.02b", "Graphical representation", "Understand, use and interpret graphs in kinematics for motion in a straight line.", "", "MQ2")
o("3.02c", "Graphical representation", "Be able to interpret displacement-time and velocity-time graphs, and in particular understand and be able to use the facts that the gradient of a displacement-time graph represents the velocity, the gradient of a velocity-time graph represents the acceleration, and the area between the graph and the time axis for a velocity-time graph represents the displacement.")
# p40
o("3.02d", "Constant acceleration",
  "Understand, use and derive the formulae for constant acceleration for motion in a straight line: v = u + at; s = ut + ½at²; s = ½(u + v)t; v² = u² + 2as; s = vt − ½at²",
  "Learners may be required to derive the constant acceleration formulae using a variety of techniques: 1. by integration, e.g. v = ∫ a dt ⇒ v = u + at, 2. by using and interpreting appropriate graphs, e.g. velocity against time, "
  "3. by substitution of one (given) formula into another (given) formula, e.g. substituting v = u + at into s = ½(u + v)t to obtain s = ut + ½at².", "MQ3")
o("3.02f", "Non uniform acceleration",
  "Be able to use differentiation and integration with respect to time in one dimension to solve simple problems concerning the displacement, velocity and acceleration of a particle: v = ds/dt; a = dv/dt = d²s/dt²; s = ∫ v dt and v = ∫ a dt", "", "MQ4")
# p41
o("3.03a", "Newton’s first law", "Understand the concept and vector nature of a force.",
  "A force has both a magnitude and direction and can cause an object with a given mass to change its velocity. "
  "Includes using directed line segments to represent forces (acting in at most two dimensions). "
  "Learners should be able to identify the forces acting on a system and represent them in a force diagram.", "MR1")
o("3.03b", "Newton’s first law", "Understand and be able to use Newton’s first law.",
  "A particle that is at rest (or moving with constant velocity) will remain at rest (or moving with constant velocity) until acted upon by an external force. "
  "Learners should be able to complete a diagram with the force(s) required for a given body to remain in equilibrium.")
o("3.03c", "Newton’s second law", "Understand and be able to use Newton’s second law (F = ma) for motion in a straight line for bodies of constant mass moving under the action of constant forces.",
  "e.g. A car moving along a road, a passenger riding in a lift or a crane lifting a weight. "
  "Examples will be restricted to problems in which the forces acting on the body will be collinear, in two perpendicular directions or given as 2-D vectors.", "MR2")
o("3.03d", "Newton’s second law", "Understand and be able to use Newton’s second law (F = ma) in simple cases of forces given as two-dimensional vectors.",
  "e.g. Find in vector form the force acting on a body of mass 2 kg when it is accelerating at (4𝐢 − 3𝐣) m s⁻². "
  "Questions set involving vectors may involve either column vector notation 𝐅 = (F₁, F₂)ᵀ or 𝐢, 𝐣 notation 𝐅 = F₁𝐢 + F₂𝐣.")
# p42
o("3.03f", "Weight", "Understand and be able to use the weight (W = mg) of a body to model the motion in a straight line under gravity.",
  "e.g. A ball falling vertically through the air.", "MR3")
o("3.03g", "Weight", "Understand the gravitational acceleration, g, and its value in S.I. units to varying degrees of accuracy.",
  "The value of g may be assumed to take a constant value of 9.8 m s⁻² but learners should be aware that g is not a universal constant but depends on location in the universe. "
  "[The inverse square law for gravitation is not required.] [The vector forms 𝐚 = (0, −g)ᵀ or 𝐚 = −g𝐣 are excluded.]")
o("3.03h", "Newton’s third law", "Understand and be able to use Newton’s third law.",
  "Every action has an equal and opposite reaction. Learners should understand and be able to use the concept that a system in which none of its components have any relative motion may be modelled as a single particle.", "MR4")
o("3.03i", "Newton’s third law", "Understand and be able to use the concept of a normal reaction force.",
  "Learners should understand and use the result that when an object is resting on a horizontal surface the normal reaction force is equal and opposite to the weight of the object. This includes knowing that when R = 0 contact is lost.")
o("3.03j", "Newton’s third law", "Be able to use the model of a ‘smooth’ contact and understand the limitations of the model.")
o("3.03k", "Newton’s third law", "Be able to use the concept of equilibrium together with one dimensional motion in a straight line to solve problems that involve connected particles and smooth pulleys.",
  "e.g. A train engine pulling a train carriage(s) along a straight horizontal track or the vertical motion of two particles, connected by a light inextensible string passing over a fixed smooth peg or light pulley.")
# p43
o("3.03n", "Newton’s third law", "Be able to solve problems involving simple cases of equilibrium of forces on a particle in two dimensions using vectors, including connected particles and smooth pulleys.",
  "e.g. Finding the required force 𝐅 for a particle to remain in equilibrium when under the action of forces 𝐅₁, 𝐅₂,… "
  "Examples will be restricted to problems in which the forces acting on the body will be collinear, in two perpendicular directions or given as 2-D vectors.", "MR4")
o("3.03r", "Frictional forces", "Understand the concept of a frictional force and be able to apply it in contexts where the force is given in vector or component form, or the magnitude and direction of the force are given.", "", "MR6")
