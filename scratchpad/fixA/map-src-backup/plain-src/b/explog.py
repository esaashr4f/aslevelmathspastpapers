# ---------------- Exponentials and logarithms ----------------
E("N-EXP-function",
  "An exponential function is a function of the form y = aˣ, where the base a is a fixed positive number and the variable x is the power. "
  "For positive whole x, aˣ means x copies of a multiplied together. Negative and fractional powers are defined by the index laws you met earlier. "
  "aˣ is always positive, and every such graph passes through (0, 1). "
  "Exponential functions describe quantities that multiply by the same factor in each equal step of x.",
  "Make a table of 2ˣ for x = −2, −1, 0, 1, 2, 3.",
  ["2⁻² = 1/2² = 1/4, because a negative power means the reciprocal (1 divided by it).",
   "2⁻¹ = 1/2.",
   "2⁰ = 1, because any non-zero number to the power 0 is 1.",
   "2¹ = 2, 2² = 4 and 2³ = 8.",
   "Each step of 1 in x doubles y, and y never reaches 0."],
  "0.25, 0.5, 1, 2, 4, 8.",
  "For a > 0, aˣ is defined for every real x. aˣ > 0 always. a⁰ = 1, so the graph passes through (0, 1). For a > 1 it increases; for 0 < a < 1 it decreases. The x-axis is an asymptote.",
  ["Fractional powers are defined by the index laws, so that a^(1/2) = √a, and so on.",
   "Irrational powers such as 2^√2 are filled in as the limit of nearby fractional powers. This works because the number line has no gaps.",
   "a⁰ = 1, so every graph y = aˣ passes through (0, 1).",
   "a⁻ˣ = 1/aˣ. So for large negative x the values are tiny but still positive: the graph gets ever closer to the x-axis (y = 0) without touching it."],
  ["aˣ: a raised to the power x. a is the base and x is the index (power or exponent).",
   "exponential function: a function y = aˣ with a fixed positive base and the variable in the power.",
   "asymptote: a line that a graph gets closer and closer to but never reaches.",
   "x → −∞: x becomes more and more negative without any limit."],
  None,
  "assert [sp.Integer(2)**k for k in (-2,-1,0,1,2,3)]==[sp.Rational(1,4),sp.Rational(1,2),1,2,4,8]")

E("N-LOG-definition",
  "A logarithm answers one question: what power do I need? "
  "log₂ 8 asks 'what power of 2 gives 8?' The answer is 3, because 2³ = 8. "
  "Logarithms let you solve equations where the unknown is in the power, such as 2ˣ = 20.",
  "Find log₂ 16, log₁₀ 1000 and log₃(1/3).",
  ["2⁴ = 16, so log₂ 16 = 4.",
   "10³ = 1000, so log₁₀ 1000 = 3.",
   "3⁻¹ = 1/3, because a negative power means the reciprocal. So log₃(1/3) = −1."],
  "log₂ 16 = 4, log₁₀ 1000 = 3, log₃(1/3) = −1.",
  "For a > 0, a ≠ 1 and x > 0: log_a x is the power you raise a to, to get x. So y = log_a x means exactly the same as aʸ = x.",
  ["For a positive base a other than 1, aˣ takes every positive value exactly once. It always rises (or always falls) and has no gaps.",
   "So each positive x has exactly one power y with aʸ = x. That y is given the name log_a x. This is a definition.",
   "log_a undoes aˣ by swapping inputs and outputs. So its graph is the graph of aˣ reflected in the line y = x."],
  ["log_a x: read 'log base a of x'. The power you raise a to, to get x.",
   "base: the number being raised to a power (a in aˣ and in log_a x).",
   "inverse function: the function that undoes another one, sending each output back to the input it came from.",
   "log x with no base written: usually base 10, the calculator's 'log' key."],
  "If a question asks for an exact answer, leave it as a log, such as log₂ 20, rather than a decimal.",
  "assert sp.log(16,2)==4 and sp.log(1000,10)==3 and sp.log(sp.Rational(1,3),3)==-1 and 2**4==16 and 10**3==1000")

E("N-LOG-quotient",
  "The quotient law says the log of a division is the difference of the logs. "
  "It holds because logs are powers, and dividing powers of the same base subtracts the powers. "
  "It lets you combine several logs into one, or split one into several.",
  "Check that log₂ 32 − log₂ 4 = log₂ 8.",
  ["log₂ 32 = 5, because 2⁵ = 32.",
   "log₂ 4 = 2, because 2² = 4.",
   "5 − 2 = 3.",
   "32 ÷ 4 = 8 and log₂ 8 = 3. They agree.",
   "This is the index law 2⁵ ÷ 2² = 2⁵⁻² = 2³."],
  "Both sides equal 3.",
  "For x, y > 0: log_a(x/y) = log_a x − log_a y. In particular log_a(1/y) = −log_a y.",
  ["Name the logs: let p = log_a x and q = log_a y, so x = aᵖ and y = a^q.",
   "x/y = aᵖ ÷ a^q = a^(p − q), by the index law for dividing.",
   "So log_a(x/y) = p − q, by the definition of a log. The index laws hold for every real power, so this works for all positive x and y."],
  ["quotient: the result of a division."],
  None,
  "assert sp.log(32,2)==5 and sp.log(4,2)==2 and 32//4==8 and sp.log(8,2)==3 and 5-2==3")

E("N-LOG-product",
  "The product law says the log of a multiplication is the sum of the logs. "
  "It holds because when you multiply powers of the same base, you add the powers. "
  "This is why logarithms were invented: they turn multiplication into addition.",
  "Check that log₁₀ 100 + log₁₀ 1000 = log₁₀ 100000.",
  ["log₁₀ 100 = 2, because 10² = 100.",
   "log₁₀ 1000 = 3, because 10³ = 1000.",
   "100 × 1000 = 100000 = 10⁵, so log₁₀ 100000 = 5.",
   "2 + 3 = 5, because 10² × 10³ = 10²⁺³."],
  "Both sides equal 5.",
  "For x, y > 0: log_a(xy) = log_a x + log_a y.",
  ["Let p = log_a x and q = log_a y, so x = aᵖ and y = a^q.",
   "xy = aᵖ × a^q = a^(p + q), by the index law for multiplying.",
   "So log_a(xy) = p + q, by the definition of a log."],
  None,
  "There is no rule for the log of a sum: log(x + y) is not log x + log y.",
  "assert sp.log(100,10)==2 and sp.log(1000,10)==3 and 100*1000==10**5 and sp.log(10**5,10)==5")

E("N-LOG-power",
  "The power law says log_a(xᵏ) = k log_a x: a power inside a log can come out in front as a multiplier. "
  "It holds because raising a power to another power multiplies the powers. "
  "It is the law that brings an unknown power down so you can solve for it.",
  "Check that log₂(4³) = 3 log₂ 4.",
  ["4³ = 64 and 2⁶ = 64, so log₂(4³) = 6.",
   "log₂ 4 = 2, so 3 log₂ 4 = 3 × 2 = 6.",
   "They agree, because (2²)³ = 2²ˣ³ = 2⁶."],
  "Both sides equal 6.",
  "For x > 0 and any real number k: log_a(xᵏ) = k log_a x.",
  ["Let p = log_a x, so x = aᵖ. Then xᵏ = (aᵖ)ᵏ = a^(kp), by the law for a power of a power.",
   "So log_a(xᵏ) = kp = k log_a x, by the definition of a log.",
   "Combine this with the product and quotient laws to write several logs as one."],
  None, None,
  "assert 4**3==64==2**6 and sp.log(64,2)==6 and 3*sp.log(4,2)==6")

E("N-LOG-special",
  "A few log values follow straight from the definition. "
  "log_a 1 = 0 because a⁰ = 1, and log_a a = 1 because a¹ = a. "
  "Also, 'raise a to a power' and 'take log base a' undo each other. "
  "These let you simplify expressions such as e^(ln 5) = 5.",
  "Simplify log₅ 1, log₅ 5, log₃(3⁷) and 10^(log₁₀ 6).",
  ["5⁰ = 1, so log₅ 1 = 0.",
   "5¹ = 5, so log₅ 5 = 1.",
   "log₃(3⁷) asks 'what power of 3 gives 3⁷?' The answer is 7.",
   "log₁₀ 6 is the power of 10 that gives 6. Raising 10 to that power gives 6."],
  "0, 1, 7 and 6.",
  "log_a 1 = 0 and log_a a = 1. log_a(aˣ) = x for every x, and a^(log_a x) = x for x > 0. In particular ln(eˣ) = x and e^(ln x) = x.",
  ["a⁰ = 1 and a¹ = a, so the powers needed are 0 and 1.",
   "log_a(aˣ) asks which power of a gives aˣ, and the answer is x. a^(log_a x) is a raised to the power that gives x, so it equals x.",
   "(e^u)³ = e^(3u), by the law for a power of a power."],
  ["e: a fixed number, about 2.71828. It is defined as the base for which the graph y = eˣ has gradient exactly 1 where it crosses the y-axis.",
   "ln x: the natural logarithm, which is log base e of x. It is the calculator's 'ln' key.",
   "e^(…): e raised to the power written in the bracket."],
  None,
  "assert sp.log(1,5)==0 and sp.log(5,5)==1 and sp.log(3**7,3)==7 and sp.simplify(10**sp.log(6,10))==6 and sp.exp(sp.log(5))==5")

E("N-LOG-solve-ax-b",
  "When the unknown is in the power, as in 3ˣ = 20, ordinary algebra cannot get it out. "
  "Taking the log of both sides brings the power down, by the power law. "
  "Then the equation is an ordinary linear one.",
  "Solve 3ˣ = 20, giving x to 3 significant figures.",
  ["Take ln of both sides: ln(3ˣ) = ln 20.",
   "Power law: x ln 3 = ln 20.",
   "Divide both sides by ln 3: x = ln 20 ÷ ln 3.",
   "x ≈ 2.9957 ÷ 1.0986 ≈ 2.7268, which is 2.73 to 3 significant figures.",
   "Check: 3^2.7268 ≈ 20."],
  "x ≈ 2.73.",
  "aˣ = b (with a, b > 0) has the solution x = log_a b = ln b ÷ ln a. For equations such as 3^(2x + 1) = 5ˣ, take logs of both sides and collect the x terms.",
  ["ln gives different outputs for different inputs, so taking ln of both sides gives an equation with the same solutions.",
   "Power law: ln(aᵘ) = u ln a, which brings the unknown down from the power.",
   "The equation is now linear in x, so collect the x terms and divide."],
  None,
  "For an exact answer, leave it as ln 20 ÷ ln 3, or as log₃ 20.",
  "x=sp.log(20)/sp.log(3); assert abs(float(x)-2.7268)<1e-4 and round(float(x),2)==2.73 and abs(float(sp.Integer(3)**x)-20)<1e-9 and abs(float(sp.log(20))-2.9957)<1e-4 and abs(float(sp.log(3))-1.0986)<1e-4")

E("N-EXP-e-derivative",
  "The gradient of a curve at a point is defined as the limit of the gradients of chords from that point, as the chord's length shrinks to zero. This is called the derivative. "
  "The number e was chosen so that y = eˣ has gradient exactly 1 at x = 0. "
  "From that one choice it follows that the gradient of eˣ at every point equals its height, eˣ. "
  "That is why e is the base used in calculus and in growth models.",
  "Estimate the gradient of y = eˣ at x = 1 with a short chord, and compare it with e¹.",
  ["Chord from x = 1 to x = 1.001: gradient = (e^1.001 − e¹) ÷ 0.001.",
   "Calculator: e^1.001 ≈ 2.721001 and e¹ ≈ 2.718282.",
   "Gradient ≈ 0.0027196 ÷ 0.001 ≈ 2.720.",
   "That is close to e ≈ 2.718, the height of the curve at x = 1. Shorter chords get closer still."],
  "About 2.720, close to e ≈ 2.718.",
  "The derivative of eˣ is eˣ: at every point on y = eˣ, the gradient equals the height.",
  ["The derivative is defined as the limit of the chord gradients (e^(x+h) − eˣ)/h as h shrinks to 0.",
   "e^(x+h) = eˣ × eʰ, by the index law for multiplying.",
   "So the chord gradient is eˣ × (eʰ − 1)/h. eˣ does not depend on h, so it comes outside the limit.",
   "(eʰ − 1)/h is the chord gradient of eˣ at x = 0, and its limit is 1 by the definition of e. So the gradient is eˣ × 1 = eˣ."],
  ["chord: a straight segment joining two points on a curve.",
   "h → 0: h gets closer and closer to 0 without being 0.",
   "lim: limit, the single value a quantity settles towards.",
   "derivative: the gradient of a curve at a point, defined as the limit of chord gradients.",
   "d/dx: 'the derivative with respect to x'. dy/dx is the gradient of y as x changes."],
  None,
  "import math; g=(math.exp(1.001)-math.exp(1))/0.001; assert abs(math.exp(1.001)-2.721001)<1e-6 and abs(math.exp(1)-2.718282)<1e-6 and abs(g-2.7196)<1e-4 and round(g,3)==2.720 and abs((math.exp(1.001)-math.exp(1))-0.0027196)<1e-7")

E("N-EXP-ekx",
  "For y = e^(kx), where k is a fixed number, the gradient is k times e^(kx). "
  "The k comes out in front because x is multiplied by k inside the power, so the power changes k times as fast as x does. "
  "This covers growth (k > 0) and decay (k < 0).",
  "Find the gradient of y = e^(3x) at x = 0, and of y = 5e^(−x) at x = 0.",
  ["For e^(3x), k = 3, so dy/dx = 3e^(3x). At x = 0: 3e⁰ = 3 × 1 = 3.",
   "For 5e^(−x), k = −1, so dy/dx = 5 × (−1)e^(−x) = −5e^(−x).",
   "At x = 0: −5 × e⁰ = −5 × 1 = −5."],
  "3 and −5.",
  "d/dx(e^(kx)) = k e^(kx) for any constant k.",
  ["The chord gradient is (e^(k(x+h)) − e^(kx))/h, which factorises as e^(kx)(e^(kh) − 1)/h.",
   "Write (e^(kh) − 1)/h as k × (e^(kh) − 1)/(kh). As h shrinks to 0 so does kh, so the limit is k × 1.",
   "So the derivative of e^(kx) is k e^(kx)."],
  ["constant: a fixed number that does not change as x changes."],
  None,
  "x=sp.symbols('x'); assert sp.diff(sp.exp(3*x),x).subs(x,0)==3 and sp.diff(5*sp.exp(-x),x).subs(x,0)==-5")

E("N-LOG-domain",
  "log_a x only exists when x is positive. "
  "The reason: log_a x is the power that turns a into x, and every power of a positive base is positive. So no power gives 0 or a negative number. "
  "When you solve a log equation, reject any answer that would put zero or a negative number inside a log.",
  "Solve log₂ x + log₂(x − 2) = 3.",
  ["Product law: log₂(x(x − 2)) = 3, so x(x − 2) = 2³ = 8.",
   "x² − 2x − 8 = 0 factorises as (x − 4)(x + 2) = 0, so x = 4 or x = −2.",
   "x = −2 would need log₂(−2), which does not exist. Reject it.",
   "Check x = 4: log₂ 4 + log₂ 2 = 2 + 1 = 3. ✓"],
  "x = 4 only.",
  "log_a x exists only for x > 0, because aʸ is always positive. When a > 1: log_a x < 0 for 0 < x < 1, log_a 1 = 0, and log_a x > 0 for x > 1.",
  ["aʸ is positive for every y.",
   "log_a x is defined as the y with aʸ = x. So when x ≤ 0 there is no such y.",
   "Combining logs can widen the set of allowed x and create false solutions. So check each answer in the original equation."],
  ["domain: the set of inputs a function accepts. The domain of log_a x is x > 0.",
   "argument: the expression inside the log."],
  None,
  "x=sp.symbols('x'); assert sp.expand(x*(x-2))==x**2-2*x and set(sp.solve(x**2-2*x-8,x))=={4,-2} and sp.log(4,2)+sp.log(2,2)==3 and 2**3==8")

E("N-LOG-equations",
  "To solve an equation with logs in it, first combine the logs into one log. "
  "Then use the definition to remove it: log_a X = c means X = a^c. "
  "Solve the ordinary equation that is left. Finally, check that every log in the original equation has a positive number inside.",
  "Solve log₃(x + 5) − log₃(x − 1) = 1.",
  ["Quotient law: log₃((x + 5)/(x − 1)) = 1.",
   "Definition of a log: (x + 5)/(x − 1) = 3¹ = 3.",
   "Multiply both sides by (x − 1): x + 5 = 3x − 3.",
   "Rearrange: 8 = 2x, so x = 4.",
   "Check: log₃ 9 − log₃ 3 = 2 − 1 = 1, and both insides are positive. ✓"],
  "x = 4.",
  "Combine all the logs into one log (or one log on each side). Remove the log with the definition: log_a X = c means X = a^c. Check every answer makes every original log's inside positive.",
  ["Combine the logs into one with the quotient (or product) law.",
   "Remove the log with the definition: log_a X = c means X = a^c.",
   "Check that every answer makes the inside of every original log positive."],
  None, None,
  "x=sp.symbols('x'); assert sp.solve(x+5-3*(x-1),x)==[4] and sp.log(9,3)-sp.log(3,3)==1 and 4+5==9 and 4-1==3")

E("N-EXP-rate-proportional",
  "Two quantities are proportional when one is always the same fixed number times the other. "
  "For y = Ae^(kt), the rate of change dy/dt equals k × y, so the rate is proportional to the amount present. "
  "So any quantity that grows or shrinks at a rate proportional to its size follows an exponential model.",
  "A culture has N = 500e^(0.2t) bacteria after t hours. Find the growth rate when N = 2000.",
  ["dN/dt = 500 × 0.2e^(0.2t) = 0.2 × 500e^(0.2t).",
   "500e^(0.2t) is N, so dN/dt = 0.2N.",
   "When N = 2000: dN/dt = 0.2 × 2000 = 400.",
   "So at that moment the culture is growing by 400 bacteria per hour."],
  "400 bacteria per hour.",
  "If y = Ae^(kt) then dy/dt = ky: the rate of change is proportional to the amount present. So any quantity whose rate of growth or decay is proportional to its size is modelled by an exponential.",
  ["Differentiate Ae^(kt): the derivative of e^(kt) is k e^(kt).",
   "A constant multiple A stays in front when you differentiate, because it multiplies every chord gradient.",
   "So dy/dt = kAe^(kt) = ky, and 'equal to a constant times' is what proportional means."],
  ["dy/dt: the rate of change of y as time t changes.",
   "proportional: always equal to a fixed number times the other quantity."],
  None,
  "t=sp.symbols('t'); N=500*sp.exp(sp.Rational(1,5)*t); assert sp.simplify(sp.diff(N,t)-sp.Rational(1,5)*N)==0 and sp.Rational(1,5)*2000==400")

E("N-EXP-models",
  "An exponential model N = Ae^(kt) describes a quantity that grows (k > 0) or decays (k < 0) at a rate proportional to its size. "
  "A is the starting value, because e⁰ = 1. "
  "You find A and k from data, use the model to predict, then judge whether its assumptions are realistic.",
  "A radioactive sample has mass M = 80e^(−0.05t) grams after t days. Find the starting mass, the mass after 10 days, and the half-life.",
  ["At t = 0: M = 80e⁰ = 80 × 1 = 80 g.",
   "At t = 10: M = 80e^(−0.5) ≈ 80 × 0.60653 ≈ 48.5 g.",
   "Half-life: solve 80e^(−0.05t) = 40, so e^(−0.05t) = 0.5.",
   "Take ln: −0.05t = ln 0.5 = −ln 2, so t = ln 2 ÷ 0.05 ≈ 13.9 days."],
  "80 g at the start, about 48.5 g after 10 days, half-life about 13.9 days.",
  "In N = Ae^(kt), A is the value at t = 0. k > 0 means growth and k < 0 decay. Find A from t = 0 and k from a second data point by taking ln. The half-life T solves e^(kT) = 1/2, so T = ln 2 ÷ (−k). Ask whether the model allows impossible values.",
  ["A is the value at t = 0, since e⁰ = 1.",
   "Solve for t by taking logs of both sides.",
   "Exponential models fit when the rate of change is proportional to the amount present.",
   "Any model is a simplification, so check its assumptions. Unlimited growth, or non-whole counts of objects, may be impossible."],
  ["half-life: the time for a decaying quantity to fall to half its value."],
  None,
  "import math; assert abs(80*math.exp(-0.5)-48.52)<0.01 and abs(math.exp(-0.5)-0.60653)<1e-5 and round(math.log(2)/0.05,1)==13.9 and math.isclose(math.log(0.5),-math.log(2)) and 80/2==40")

E("N-LOG-ln",
  "ln x is the logarithm with base e: the power you raise e to, to get x. "
  "Its graph is the graph of y = eˣ reflected in the line y = x, because ln undoes eˣ. "
  "So it passes through (1, 0), exists only for x > 0, always increases, and gets ever closer to the y-axis without touching it.",
  "Where does y = ln(x + 3) cross the x-axis? Give its asymptote.",
  ["ln u = 0 exactly when u = 1, because e⁰ = 1.",
   "So x + 3 = 1, which gives x = −2.",
   "y = ln(x + 3) is y = ln x moved 3 units left, so the asymptote x = 0 moves to x = −3."],
  "It crosses at (−2, 0). The asymptote is x = −3.",
  "ln x = log_e x undoes eˣ. Its graph is the reflection of y = eˣ in y = x. It passes through (1, 0), is defined only for x > 0, increases, and has the y-axis as an asymptote.",
  ["ln is log to base e.",
   "Inverse functions have graphs that are reflections in y = x: a point (p, q) on y = eˣ gives (q, p) on y = ln x.",
   "So (0, 1) on eˣ becomes (1, 0) on ln x, and the asymptote y = 0 of eˣ becomes the asymptote x = 0.",
   "Replacing x by x − 2 moves a graph 2 units to the right."],
  ["reflection in y = x: swapping the x- and y-coordinates of every point."],
  None,
  "x=sp.symbols('x'); assert sp.solve(sp.log(x+3),x)==[-2] and sp.exp(0)==1")

E("N-LOG-hidden-quadratic",
  "Some exponential equations are quadratic equations in disguise. "
  "Since 4ˣ = (2²)ˣ = (2ˣ)², the equation 4ˣ − 3 × 2ˣ − 4 = 0 is a quadratic in the single unknown u = 2ˣ. "
  "You solve for u, reject any u that is not positive (because 2ˣ > 0), then find x.",
  "Solve 4ˣ − 3 × 2ˣ − 4 = 0.",
  ["4ˣ = (2ˣ)², so let u = 2ˣ: u² − 3u − 4 = 0.",
   "Factorise: (u − 4)(u + 1) = 0, so u = 4 or u = −1.",
   "2ˣ is always positive, so 2ˣ = −1 is impossible. Reject it.",
   "2ˣ = 4 = 2², so x = 2."],
  "x = 2.",
  "4ˣ = (2ˣ)², 9ˣ = (3ˣ)² and e^(2x) = (eˣ)². So an equation in 4ˣ and 2ˣ is a quadratic in u = 2ˣ. Solve for u, reject u ≤ 0 (since aˣ > 0), then take logs.",
  ["e^(2x) = (eˣ)², by the law for a power of a power.",
   "With u = eˣ, the equation is a quadratic in u.",
   "eˣ is always positive, so reject any value of u that is negative or zero.",
   "Take ln to find x from eˣ = u."],
  None, None,
  "u=sp.symbols('u'); assert set(sp.solve(u**2-3*u-4,u))=={4,-1} and 4**2-3*2**2-4==0 and 2**2==4")

E("N-LOG-linear-exp",
  "If data follow y = kbˣ, the graph of y against x is a curve, which is hard to fit by eye. "
  "Taking logs gives log y = x log b + log k. That is a straight line when you plot log y against x. "
  "From the line's gradient and intercept you recover b and k.",
  "A graph of log₁₀ y against x is a straight line with gradient 0.3 and intercept 0.5. Find b and k in y = kbˣ.",
  ["Compare log y = (log b)x + log k with the straight line Y = mX + c.",
   "Gradient: log₁₀ b = 0.3, so b = 10^0.3 ≈ 2.00.",
   "Intercept: log₁₀ k = 0.5, so k = 10^0.5 ≈ 3.16."],
  "y ≈ 3.16 × 2.00ˣ.",
  "If y = kbˣ then log y = x log b + log k. Plotting log y against x (not log x) gives a straight line with gradient log b and intercept log k.",
  ["log(bˣ) = x log b, by the power law.",
   "The product law splits log(k × bˣ) into log k + log(bˣ).",
   "Read the gradient and intercept from the straight line Y = mX + c, with Y = log y and X = x.",
   "Undo each log with the definition: if log₁₀ b = 0.3 then b = 10^0.3."],
  ["intercept: the value where a line crosses the vertical axis."],
  None,
  "import math; assert abs(10**0.3-1.995)<0.001 and round(10**0.3,2)==2.0 and abs(10**0.5-3.162)<0.001 and round(10**0.5,2)==3.16")

E("N-LOG-linear-power",
  "If data follow y = axⁿ, plotting log y against log x gives a straight line. "
  "Taking logs gives log y = n log x + log a. "
  "The gradient of that line is the power n, and the intercept is log a. "
  "This is how a power law is found from experimental data.",
  "A graph of log₁₀ y against log₁₀ x is a straight line through (0, 0.7) and (2, 4.7). Find a and n in y = axⁿ.",
  ["Gradient = (4.7 − 0.7) ÷ (2 − 0) = 4 ÷ 2 = 2, so n = 2.",
   "Intercept: log₁₀ a = 0.7.",
   "a = 10^0.7 ≈ 5.01."],
  "y ≈ 5.01x².",
  "If y = axⁿ then log y = n log x + log a. Plotting log y against log x gives a straight line with gradient n and intercept log a.",
  ["Take logs of both sides: log y = log(axⁿ).",
   "log(axⁿ) = log a + log(xⁿ) = log a + n log x, using the power law.",
   "The product law is what splits log(a × xⁿ) into log a + log(xⁿ).",
   "This is a straight line Y = mX + c, with Y = log y and X = log x."],
  None,
  "Check what goes on the horizontal axis: log x for y = axⁿ, but x itself for y = kbˣ.",
  "import math; assert (sp.Rational(47,10)-sp.Rational(7,10))/(2-0)==2 and abs(10**0.7-5.012)<0.001 and round(10**0.7,2)==5.01")
