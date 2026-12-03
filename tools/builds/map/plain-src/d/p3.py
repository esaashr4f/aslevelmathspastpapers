# ---------------- c90 why ----------------
def W(id, intro, steps, example=None, chk=None, symbols=None):
    d = dict(intro=intro, steps=steps)
    if example: d["example"] = example
    if symbols: d["symbols"] = symbols
    if chk: d["chk"] = chk
    D[id] = d

W("WHY-zero-power",
 "For whole-number powers, aⁿ means n copies of a multiplied together. That definition says nothing about a⁰, because you cannot multiply zero copies. So a⁰ has to be given a meaning, and only one choice keeps the power rules working: 1.",
 ["For whole-number powers, a³ × a² = a⁵, because you are counting 3 + 2 factors of a. In general aᵐ × aⁿ = aᵐ⁺ⁿ.",
  "a⁰ cannot mean 'zero copies multiplied', so it must be defined. If the rule is to keep working, a³ × a⁰ must equal a³⁺⁰ = a³.",
  "Divide both sides by a³ (allowed, since a ≠ 0): a⁰ = 1. Choosing 0 instead would give a³ × 0 = 0, not a³, and break the rule.",
  "The pattern agrees: 2³ = 8, 2² = 4, 2¹ = 2, each step dividing by 2. The next steps give 2⁰ = 1 and 2⁻¹ = 1/2."],
 chk="assert 2**3*2**2==2**5 and 2**3==8 and 2**2==4 and 2**0==1 and sp.Rational(2)**-1==sp.Rational(1,2)")

W("WHY-neg-neg",
 "A negative number times a negative number cannot be checked by counting objects. Its value is forced by a rule you already rely on, the distributive law: a(b + c) = ab + ac. If (−1) × (−1) were anything other than 1, that law would fail.",
 ["Decide to keep the distributive law, a(b + c) = ab + ac, for all numbers, including negatives.",
  "(−1) × (1 + (−1)) = (−1) × 0 = 0, because any number times 0 is 0.",
  "Expanding the same bracket with the distributive law gives (−1) × 1 + (−1) × (−1) = 0, that is, −1 + (−1)(−1) = 0.",
  "The only number that adds to −1 to make 0 is 1. So (−1)(−1) = 1, and any other value would break the distributive law."],
 chk="assert (-1)*(1+(-1))==0 and (-1)*1+(-1)*(-1)==0 and (-1)*(-1)==1")

W("WHY-no-div-zero",
 "Dividing by a number b is defined as multiplying by its reciprocal, 1/b: the number that gives 1 when multiplied by b. For b = 0 no such number exists. Inventing one breaks ordinary arithmetic.",
 ["Dividing by b means multiplying by 1/b, the number with b × (1/b) = 1.",
  "But 0 times any number is 0, never 1.",
  "So no real number can be 1/0. Suppose you invent a symbol ∞ with 0 × ∞ = 1. Then 2 = 2 × (0 × ∞) = (2 × 0) × ∞ = 0 × ∞ = 1, which is false."],
 chk="assert 2*0==0 and 2!=1")

W("WHY-ln-positive",
 "ln x is the power you must raise e to in order to get x. Every power of e is positive. So no power gives 0 or a negative number, and ln of those is not defined.",
 ["ln x is defined as the number y with eʸ = x.",
  "eʸ is positive for every real y: positive whole powers of a positive number are positive, and so are their roots and reciprocals.",
  "So if x ≤ 0 there is no y at all, and ln 0 and ln(−2) are undefined."],
 chk="assert all(sp.exp(y)>0 for y in [-10,-1,0,1,10])")

W("WHY-plus-360",
 "sin θ is defined as the height (y-coordinate) of the point at angle θ on the circle of radius 1 centred at the origin. Angles that differ by a full turn, 360°, land on the same point. Two different angles in each turn give the same height. So an equation such as sin x = 0.5 has many solutions, and the interval in the question decides which ones you give.",
 ["sin θ is the y-coordinate of the point on the circle of radius 1 at angle θ from the positive x-axis.",
  "Adding 360° is one more full turn, which lands on the same point, so sin(θ + 360°) = sin θ.",
  "A horizontal line at height k cuts the circle at two points, at angles θ and 180° − θ. They are mirror images in the y-axis.",
  "So sin x = k has two solutions in each turn, repeating every 360°. The interval in the question picks out a finite number of them."],
 example=E("Solve sin x = 0.5 for 0° ≤ x < 720°.",
  ["Calculator: sin⁻¹(0.5) = 30°.",
   "Mirror image in the y-axis: 180° − 30° = 150°.",
   "Add 360° to each for the second turn: 390° and 510°."],
  "x = 30°, 150°, 390° or 510°."),
 chk="assert all(sp.sin(sp.rad(d))==sp.Rational(1,2) for d in [30,150,390,510]) and 180-30==150 and 30+360==390 and 150+360==510")

W("WHY-plus-c",
 "Integrating means finding a function whose derivative is the one you were given. A constant has derivative 0, so adding any constant to an answer gives another valid answer. The '+ c' records that whole family of answers.",
 ["Integration asks: which functions have derivative f?",
  "Adding a constant does not change a gradient: the derivative of F + c is F′ + 0 = F′.",
  "Any two answers differ only by a constant (a result called the mean value theorem). So the full answer is F + c, and one extra fact, such as a point on the curve, fixes c."],
 example=E("Which functions have derivative 2x?",
  ["x² has derivative 2x.",
   "x² + 5 also has derivative 2x, because the derivative of 5 is 0.",
   "x² − 3 also has derivative 2x."],
  "Every function x² + c, where c is any constant."),
 chk="x=sp.symbols('x'); assert all(sp.diff(x**2+k,x)==2*x for k in [0,5,-3])")

W("WHY-prob-le-1",
 "Probability is built on three basic rules, called axioms, taken as starting points. 'No probability is more than 1' is not one of them. It follows from them in two lines.",
 ["Axioms: every probability is at least 0, and the probability that some outcome happens, P(S), is 1.",
  "A and 'not A' cannot both happen, and between them they cover every outcome. So P(A) + P(not A) = 1.",
  "P(not A) is at least 0, so P(A) = 1 − P(not A) is at most 1."],
 symbols=["S: the sample space, the set of all possible outcomes", "A′: the event 'not A'"])

W("WHY-fma-definition",
 "F = ma looks like a single law found by experiment, but part of it is a choice of definitions and units. The part that is a real discovery is that forces add as vectors and that the total force fixes the acceleration for every object. Separating the two parts shows what the law actually claims.",
 ["The definition part: one newton is defined as the force that gives 1 kg an acceleration of 1 m s⁻². Masses are compared by the accelerations the same force gives them.",
  "The experimental part: forces measured this way add as vectors. Two identical springs, stretched the same amount and pulling together, give twice the acceleration of one. The same rule works for every object.",
  "The useful content: the resultant of all the forces fixes the acceleration, and forces come from identifiable sources such as weight, tension and contact. That is what makes problems solvable."],
 chk="assert 2*1==2")

W("WHY-x2-nonneg",
 "A square is a number multiplied by itself. Whether the number is positive or negative, the result is never negative. This one fact is behind the discriminant, completing the square, and every 'show this is always positive' question.",
 ["If x > 0, then x × x > 0, because a positive times a positive is positive.",
  "If x < 0, then x² = (−x)², because (−1)² = 1, and −x is positive.",
  "So x² ≥ 0 always, and x² = 0 only when x = 0."],
 example=E("Square 3, −3 and 0.",
  ["3² = 3 × 3 = 9.",
   "(−3)² = (−3) × (−3) = 9, since a negative times a negative is positive.",
   "0² = 0 × 0 = 0."],
  "9, 9 and 0: none is negative."),
 chk="assert 3**2==9 and (-3)**2==9 and 0**2==0 and (-1)**2==1")

W("WHY-ineq-flip",
 "An inequality such as 3 < 5 says 3 is to the left of 5 on the number line. Multiplying by −1 reflects every number to the other side of 0, which swaps left and right. So the inequality sign must turn round.",
 ["3 < 5. Multiply both by −1 to get −3 and −5. On the number line −3 is to the right of −5, so −3 > −5.",
  "In general, start from a < b and subtract a + b from both sides: −b < −a, which is the same as −a > −b.",
  "Multiplying by a negative number −c (with c > 0) is multiplying by c, which keeps the order, then by −1, which reverses it."],
 chk="a,b=sp.symbols('a b'); assert 3<5 and -3>-5 and sp.expand(a-(a+b))==-b and sp.expand(b-(a+b))==-a")

W("WHY-negative-index",
 "a⁻ⁿ cannot mean 'minus n copies of a multiplied together'. Its meaning is chosen so that the rule aᵐ × aⁿ = aᵐ⁺ⁿ still works. That choice forces a⁻ⁿ = 1/aⁿ.",
 ["To keep aᵐ × aⁿ = aᵐ⁺ⁿ, a⁻ⁿ × aⁿ must equal a⁻ⁿ⁺ⁿ = a⁰.",
  "a⁰ = 1, as forced for zero powers.",
  "So a⁻ⁿ × aⁿ = 1, which means a⁻ⁿ is the reciprocal 1/aⁿ."],
 example=E("Find 2⁻³.",
  ["2⁻³ × 2³ = 2⁰ = 1.",
   "2³ = 8, so 2⁻³ × 8 = 1.",
   "Divide by 8: 2⁻³ = 1/8."],
  "2⁻³ = 1/8."),
 chk="assert sp.Rational(2)**-3*2**3==1 and 2**3==8 and sp.Rational(2)**-3==sp.Rational(1,8)")

W("WHY-half-power-root",
 "a^(1/2) cannot mean 'half a copy of a multiplied'. It is defined so that the rule (aᵐ)ⁿ = aᵐⁿ keeps working. That forces it to be a square root.",
 ["Keep (aᵐ)ⁿ = aᵐⁿ. Then (a^(1/2))² = a^(1/2 × 2) = a¹ = a.",
  "So a^(1/2) is a number whose square is a: a square root. The positive one is chosen so that the value is unique."],
 example=E("Find 9^(1/2).",
  ["(9^(1/2))² = 9¹ = 9.",
   "The numbers whose square is 9 are 3 and −3.",
   "The convention takes the positive one."],
  "9^(1/2) = 3."),
 chk="assert sp.Integer(9)**sp.Rational(1,2)==3 and 3**2==9 and (-3)**2==9")

W("WHY-zero-factorial",
 "n! (read 'n factorial') means n × (n − 1) × … × 2 × 1, the number of ways to arrange n different objects in a row. 0! cannot be worked out that way. It is set to 1 so that the step rule n! = n × (n − 1)! and the counting formulas keep working.",
 ["From the definition, n! = n × (n − 1)!. For example, 4! = 4 × 3! = 4 × 6 = 24.",
  "Put n = 1: 1! = 1 × 0!. Since 1! = 1, this forces 0! = 1.",
  "It also makes ⁿC₀ = n! ÷ (0! × n!) = 1, which is correct: there is exactly one way to choose nothing."],
 symbols=["n!: n factorial", "ⁿCr: the number of ways to choose r objects from n"],
 chk="import math; assert math.factorial(4)==4*math.factorial(3)==24 and math.factorial(3)==6 and math.factorial(0)==1 and math.comb(7,0)==1")

W("WHY-perp-minus-one",
 "The gradient of a line is how far it goes up for each 1 it goes across. Turning a line through 90° turns that step into a new step, and the new gradient comes out as −1 divided by the old one.",
 ["A line with gradient m contains the step '1 across, m up'.",
  "Rotating that right-angled triangle through 90° anticlockwise swaps its two sides and changes one sign: the step becomes 'm back (−m across), 1 up'.",
  "So the new gradient is 1 ÷ (−m) = −1/m, and m × (−1/m) = −1."],
 example=E("A line has gradient 2. Find the gradient of a perpendicular line.",
  ["The step is '1 across, 2 up'.",
   "Rotated through 90°: '2 back, 1 up', which is −2 across and 1 up.",
   "Gradient = 1 ÷ (−2) = −1/2. Check: 2 × (−1/2) = −1."],
  "−1/2."),
 chk="assert sp.Rational(1,-2)==-sp.Rational(1,2) and 2*(-sp.Rational(1,2))==-1")

W("WHY-sin-squared",
 "cos θ and sin θ are defined as the coordinates of a point on the circle of radius 1 centred at the origin. Every point on that circle satisfies x² + y² = 1, by Pythagoras. So sin²θ + cos²θ = 1 is the circle's equation written another way.",
 ["cos θ and sin θ are the x- and y-coordinates of a point on the circle of radius 1 about the origin.",
  "Every point (x, y) on that circle is at distance 1 from the origin, so x² + y² = 1 by Pythagoras.",
  "Substituting x = cos θ and y = sin θ gives cos²θ + sin²θ = 1, for every angle."],
 example=E("Check the identity at θ = 30°.",
  ["sin 30° = 1/2 and cos 30° = √3/2.",
   "sin²30° = 1/4 and cos²30° = 3/4.",
   "1/4 + 3/4 = 1."],
  "It holds: 1/4 + 3/4 = 1."),
 symbols=["sin²θ: (sin θ)², the square of sin θ"],
 chk="assert sp.sin(sp.pi/6)==sp.Rational(1,2) and sp.cos(sp.pi/6)==sp.sqrt(3)/2 and sp.Rational(1,4)+sp.Rational(3,4)==1 and (sp.sqrt(3)/2)**2==sp.Rational(3,4)")

W("WHY-n-minus-one-excluded",
 "The rule ∫xⁿ dx = xⁿ⁺¹/(n + 1) + c comes from reversing the power rule for derivatives. For n = −1 it would divide by zero. In fact no power of x has derivative x⁻¹ = 1/x, so a new function is needed.",
 ["The formula divides by n + 1, which is 0 when n = −1.",
  "No power of x has derivative x⁻¹: xᵏ has derivative kxᵏ⁻¹, which would need k = 0, but then the derivative is 0.",
  "⚠ The answer is a new function, ln|x|, met in the second year of A level. The natural logarithm fills exactly this gap."],
 chk="x=sp.symbols('x', positive=True); assert -1+1==0 and sp.diff(x**0,x)==0 and sp.diff(sp.log(x),x)==1/x")

W("WHY-e-special",
 "Every exponential function aˣ has a gradient that is a fixed multiple of its own value. The multiple depends on the base a. The number e ≈ 2.718 is the one base for which the multiple is exactly 1. So eˣ is its own derivative.",
 ["For y = aˣ, the gradient at any x equals (the gradient at x = 0) × aˣ.",
  "e is defined as the base whose gradient at x = 0 is exactly 1, so the derivative of eˣ is eˣ.",
  "So e^(kx) has derivative k × e^(kx): its rate of change is k times its current value. This makes it the natural model for growth at a rate proportional to the amount present."],
 example=E("Compare the gradients at x = 0 of y = 2ˣ, y = 3ˣ and y = eˣ.",
  ["For 2ˣ the gradient at 0 is about 0.693.",
   "For 3ˣ it is about 1.099.",
   "1 lies between them, so the base with gradient exactly 1 lies between 2 and 3: it is e ≈ 2.718."],
  "About 0.693, 1.099 and exactly 1."),
 chk="x=sp.symbols('x'); assert abs(float(sp.diff(2**x,x).subs(x,0))-0.693)<0.001 and abs(float(sp.diff(3**x,x).subs(x,0))-1.099)<0.001 and sp.diff(sp.exp(x),x).subs(x,0)==1 and abs(float(sp.E)-2.718)<0.001")

W("WHY-histogram-area",
 "A histogram shows grouped data as bars. When classes have different widths, bar height cannot show frequency fairly, because a wide class collects more values by being wider. So the height is set to frequency ÷ class width, called frequency density. That makes the area of each bar equal to its frequency.",
 ["With unequal class widths, a wide class can hold many values only because it covers more of the range.",
  "Setting height = frequency ÷ width makes area = height × width = frequency, so equal areas mean equal numbers of values."],
 example=E("Class 0–10 has frequency 20 and class 10–40 has frequency 30. Find the bar heights.",
  ["Widths: 10 and 30.",
   "Heights (frequency densities): 20 ÷ 10 = 2 and 30 ÷ 30 = 1.",
   "Areas: 2 × 10 = 20 and 1 × 30 = 30, equal to the frequencies."],
  "Heights 2 and 1. The wider class has more values but a lower bar, because its values are more thinly spread."),
 chk="assert 10-0==10 and 40-10==30 and sp.Rational(20,10)==2 and sp.Rational(30,30)==1 and 2*10==20 and 1*30==30")

W("WHY-never-accept-h0",
 "A hypothesis test starts by assuming that a claim, the null hypothesis H₀, is true. It then asks how unlikely the observed data would be under that assumption. Data that are not unlikely under H₀ are often not unlikely under nearby values either. So a test can give evidence against H₀, but it cannot prove H₀.",
 ["The test calculates how unlikely the data would be if H₀ were true.",
  "A result that is not unusual when p = p₀ is also not unusual for values of p close to p₀. So it cannot single out p₀ as the true value.",
  "Not rejecting H₀ therefore means only 'there is not enough evidence against H₀', which is why the wording is tentative."],
 example=E("H₀: p = 0.5 and H₁: p > 0.5, at the 5% significance level. There are 13 successes in 20 trials.",
  ["X is the number of successes. If p = 0.5, P(X ≥ 13) ≈ 0.132.",
   "0.132 is more than 0.05, so do not reject H₀.",
   "If p were really 0.6, P(X ≥ 13) ≈ 0.416, so 13 successes would be quite ordinary then too.",
   "The data fit p = 0.5 and p = 0.6, so they cannot prove that p = 0.5."],
  "Conclude 'there is not enough evidence that p > 0.5', not 'p = 0.5'."),
 symbols=["H₀: the null hypothesis, the claim assumed true for the test", "p₀: the value of p stated in H₀", "X: the number of successes"],
 chk="from sympy.stats import Binomial, P; X=Binomial('X',20,sp.Rational(1,2)); Y=Binomial('Y',20,sp.Rational(3,5)); a=float(P(X>=13)); b=float(P(Y>=13)); assert abs(a-0.132)<0.001 and a>0.05 and abs(b-0.416)<0.001")

W("WHY-area-under-vt",
 "For constant velocity, distance = velocity × time, which is the area of a rectangle under a flat velocity–time graph. When velocity changes, the area is still the displacement. The reason is the fundamental theorem of calculus: integrating a rate of change over an interval gives the total change.",
 ["v = ds/dt, so s is a function whose derivative is v.",
  "The fundamental theorem of calculus says the integral of v from t₁ to t₂ equals s(t₂) − s(t₁), the change in displacement.",
  "For constant velocity this is the rectangle 'velocity × time'. The theorem extends it to changing velocity."],
 example=E("v = 5 m s⁻¹ for 4 s, then v = 2t for 0 ≤ t ≤ 3 in a separate journey. Find each displacement.",
  ["Constant velocity: rectangle area = 5 × 4 = 20 m.",
   "Changing velocity: ∫₀³ 2t dt = [t²] from 0 to 3 = 9 − 0 = 9 m.",
   "Check with geometry: the graph of v = 2t makes a triangle with area ½ × 3 × 6 = 9."],
  "20 m and 9 m."),
 chk="t=sp.symbols('t'); assert 5*4==20 and sp.integrate(2*t,(t,0,3))==9 and sp.Rational(1,2)*3*6==9")

W("WHY-sqrt-sum",
 "Square roots split over multiplication: √(ab) = √a × √b. They do not split over addition. A single counter-example, a case where a claim fails, is enough to show that √(a + b) = √a + √b is false in general.",
 ["√a × √b = √(ab), because (√a × √b)² = a × b and both sides are positive.",
  "Sums behave differently: (√a + √b)² = a + b + 2√(ab), which is more than a + b when a and b are positive.",
  "Counter-example: √9 + √16 = 3 + 4 = 7, but √(9 + 16) = √25 = 5."],
 chk="a,b=sp.symbols('a b', positive=True); assert sp.expand((sp.sqrt(a)+sp.sqrt(b))**2)==a+b+2*sp.sqrt(a)*sp.sqrt(b) and sp.sqrt(9)+sp.sqrt(16)==7 and sp.sqrt(25)==5")

W("WHY-g-same",
 "A heavy object is pulled down harder than a light one, so it might seem that it should fall faster. But a heavier object also needs more force for the same acceleration. The two effects cancel exactly, because weight is proportional to mass.",
 ["Weight is proportional to mass: W = mg.",
  "Newton's second law gives mg = ma. Divide by m: a = g, whatever the mass, if air resistance is ignored.",
  "Air resistance does not grow with mass. So in air a feather falls slowly, but in a vacuum it falls with the same acceleration as a hammer."],
 example=E("Compare a 1 kg mass and a 10 kg mass falling freely (g = 9.8).",
  ["Weights: 1 × 9.8 = 9.8 N and 10 × 9.8 = 98 N.",
   "Accelerations: 9.8 ÷ 1 = 9.8 and 98 ÷ 10 = 9.8 m s⁻².",
   "Ten times the force on ten times the mass gives the same acceleration."],
  "Both accelerate at 9.8 m s⁻²."),
 chk="assert abs(10*9.8-98)<1e-9 and abs(98/10-9.8)<1e-9")

# ---------------- c91 ideas ----------------
def I(id, intro, title=None):
    d = dict(intro=intro)
    if title: d["title"] = title
    D[id] = d

I("IDEA-laws-preserved", "Many definitions start with a simple case, such as aⁿ meaning n copies of a multiplied together. When a symbol is extended to new cases, such as a⁰, a⁻², a^(1/2), 0! or the sine of an angle over 90°, the original definition no longer applies. Mathematicians then choose the one meaning that keeps the existing rules true. So the 'strange' rules, such as a⁰ = 1 and (−1)(−1) = 1, are forced by the old rules, not invented.",
  title="Extend definitions so the old rules keep working")
I("IDEA-zero-product", "If a product of numbers is zero, at least one of the numbers must be zero. So the standard way to solve an equation is to move every term to one side, factorise, and set each factor equal to zero. You never divide both sides by an expression that might be zero, because that loses solutions.")
I("IDEA-equivalence", "Some steps in solving an equation can be undone, such as adding the same number to both sides or multiplying by a non-zero number. These keep exactly the same solutions. Other steps cannot be undone: squaring both sides, multiplying by something that might be zero, or combining logs. These can add false solutions, so you must check each answer in the original equation.",
  title="Reversible steps keep the solutions; one-way steps need a check")
I("IDEA-square-nonneg", "A real number multiplied by itself is never negative. This single fact is why the discriminant decides whether a quadratic has real roots. It also gives the lowest or highest point of a parabola from completed-square form, and it is how you prove an expression is always positive.")
I("IDEA-complete-square", "Completing the square means rewriting ax² + bx + c in the form a(x + p)² + q. The squared part is never negative, so this form shows the lowest or highest point of the graph directly. From it you also get the line of symmetry, the quadratic formula, and the discriminant that counts the roots.")
I("IDEA-hidden-quadratic", "A quadratic is any equation of the form au² + bu + c = 0, whatever u stands for. The letter u could be √x, eˣ, 2ˣ, sin x, or a time t. Solve for u first, then find x from u. Reject values of u that are impossible, such as a negative value for eˣ.",
  title="Spot a quadratic in a different variable")
I("IDEA-discriminant-count", "Substituting the equation of a line into the equation of a quadratic curve or a circle gives a quadratic equation. Each real root is a point where they meet. The discriminant, b² − 4ac, counts the real roots: two if it is positive, one if it is zero, none if it is negative. So 'the line is a tangent' means 'the discriminant is 0'.",
  title="Count meeting points with the discriminant")
I("IDEA-graph-equation", "A graph is the set of all points whose coordinates make its equation true. This definition turns geometry into algebra. Where two graphs meet, both equations are true at once, so you solve them together (simultaneous equations). A region on a graph is the set of points satisfying an inequality.")
I("IDEA-transform-point", "A transformation changes a graph's equation and so moves or stretches the graph. A change made to the output, such as f(x) + 3, moves the graph in the y-direction the way the sign suggests: 3 up. A change made to the input, such as f(x + 3), acts on x the opposite way: 3 to the left. Following one point, such as a turning point, an intercept or an asymptote, settles every transformation question.")
I("IDEA-factor-root", "For a polynomial f(x), f(a) = 0 exactly when (x − a) is a factor. So finding roots and finding factors are the same job. The roots are where the graph crosses the x-axis, which fixes the sketch.")
I("IDEA-pythagoras-distance", "Every length in coordinates or vectors comes from Pythagoras' theorem applied to the differences in x and in y. That includes the distance between two points, the radius of a circle, the magnitude (length) of a vector, and the length of a tangent to a circle.")
I("IDEA-gradient-ratio", "The gradient of a line is rise ÷ run: how far it goes up for each step across. Similar triangles show this ratio is the same everywhere along a straight line. Parallel lines have equal gradients. Perpendicular lines have gradients that multiply to −1. A line at angle θ to the x-axis has gradient tan θ.")
I("IDEA-circle-perp", "Three circle facts each give a right angle. The angle in a semicircle is 90°. A tangent is perpendicular to the radius at the point where it touches. The line from the centre perpendicular to a chord cuts the chord in half. In coordinates, a right angle means two gradients that multiply to −1.",
  title="Circle facts give right angles")
I("IDEA-choose-count", "Multiplying out (a + b)ⁿ means choosing a or b from each of the n brackets and multiplying the choices together. The number of ways to choose b from exactly r of the brackets is ⁿCr. So the coefficients (the number multipliers) in the expansion are counts of choices. The same counts give binomial probabilities.")
I("IDEA-unit-circle", "cos θ and sin θ are defined as the x- and y-coordinates of the point at angle θ on the circle of radius 1 centred at the origin. This works for every angle, not only angles inside a right-angled triangle. Every trig property follows from it: values between −1 and 1, the signs, the symmetries, the repeat every 360°, sin²θ + cos²θ = 1, and the sine and cosine rules.",
  title="sin and cos are coordinates on the circle of radius 1")
I("IDEA-trig-chain", "Most trig equations are solved by the same chain of steps. Use an identity (an equation true for every angle) to write everything in terms of one trig function. Solve the resulting quadratic. Reject impossible values, such as sin x = 2. Then use symmetry and the 360° repeat to list every angle in the given interval.",
  title="Trig equations: one function, then a quadratic, then every angle in the interval")
I("IDEA-height-triangle", "The height of a triangle is the line from one corner meeting the opposite side at a right angle. The sine rule and the area formula ½ab sin C both come from writing the same height in two different ways. The cosine rule comes from placing the triangle on coordinate axes and using Pythagoras.",
  title="Draw the height of the triangle")
I("IDEA-log-exponent", "log_a x is the power you raise a to in order to get x. For example, log₂ 8 = 3 because 2³ = 8. So every log rule is an index (power) rule read backwards, and logs undo exponentials.")
I("IDEA-linearise", "Taking logs of y = axⁿ gives log y = log a + n log x, which is a straight line when log y is plotted against log x. Taking logs of y = abˣ gives log y = log a + x log b, a straight line when log y is plotted against x. The unknown constants can then be read from the gradient and the intercept.")
I("IDEA-rate-proportional", "e^(kx) is the function whose gradient is always k times its own value. So it models any quantity whose rate of change is proportional to how much of it there is. Examples are populations, money earning interest added continuously, and radioactive material.",
  title="Growth at a rate proportional to the amount is exponential")
I("IDEA-limit-chords", "A chord is a straight line joining two points on a curve, and its gradient is easy to calculate. The gradient at a single point is defined as the value the chord gradients approach as the second point moves towards the first. Every differentiation rule at AS comes from this definition plus algebra.",
  title="The gradient at a point is the limit of chord gradients")
I("IDEA-derivative-sign", "The derivative f′(x) is the gradient of the graph of f. Where it is positive the graph rises; where it is negative the graph falls; where it is zero the graph is momentarily flat (a stationary point). The second derivative f″(x) tells you whether the gradient itself is increasing. Maxima, minima and optimisation problems all follow from this.")
I("IDEA-ftc", "The fundamental theorem of calculus links two jobs. One is finding a function from its derivative. The other is finding the area under a graph. This link explains why '+ c' appears, why a definite integral is F(b) − F(a), and why area below the x-axis comes out negative.")
I("IDEA-vector-components", "A vector in two dimensions can be written xi + yj: x units in the x-direction and y units in the y-direction. Adding, scaling, comparing and finding lengths of vectors are all done on the i parts and the j parts separately. That turns geometry and force problems into pairs of ordinary equations.")
I("IDEA-sample-variation", "A population is the whole group you want to know about; a sample is the part you actually measure. Different random samples give different results by chance. Every statistical judgement, from criticising a sampling method to a hypothesis test, is about the gap between a sample and its population.")
I("IDEA-location-spread", "A measure of location says where the data are centred: the mean or the median. A measure of spread says how far apart the values are: the standard deviation or the interquartile range. Comparing two data sets needs one of each. The median and interquartile range are hardly affected by extreme values; the mean and standard deviation use every value.")
I("IDEA-prob-axioms", "Probability rests on three axioms, rules taken as starting points. Every probability is at least 0. The probability that some outcome happens is 1. For events that cannot happen together, probabilities add. The complement rule, the addition rule, probabilities in a distribution adding to 1, and the fact that no probability is above 1 all follow from these.",
  title="Three starting rules give every probability rule")
I("IDEA-test-logic", "A hypothesis test assumes that a stated claim, the null hypothesis H₀, is true. Under that assumption it calculates the probability of a result at least as extreme as the one observed. If that probability is at or below a level fixed in advance (the significance level α, such as 5%), you reject H₀. Otherwise you do not reject it.",
  title="Assume the claim, measure how surprising the data are, decide by a fixed rule")
I("IDEA-calculus-kinematics", "Velocity is the rate of change of displacement, and acceleration is the rate of change of velocity. So you differentiate to go from displacement to velocity to acceleration, and integrate (adding a constant) to go back. When the acceleration is constant, integrating gives the suvat formulas.")
I("IDEA-n2l-each-body", "Every AS force problem follows one method. Choose which object, or which system of objects, to look at. List every force on it, with its direction. Write resultant force = mass × acceleration along the direction of motion. Then use the motion formulas if the question asks about time, speed or distance.",
  title="Draw the forces, then F = ma for each object (or the whole system)")
I("IDEA-models", "A model leaves out some real effects so that the maths can be done. A particle, a light inextensible string, a smooth surface, constant g, and linear or exponential growth each remove one effect. Criticising a model means naming the effect that was removed and saying how including it would change the answer.")
I("IDEA-exam-separate", "Exam conventions decide how much working earns the marks: 'show detailed reasoning', 'show that', 'hence', 'determine', accuracy and context. They are rules about marking. They never change what is mathematically true, so learn the maths first and the conventions as a separate skill.")
