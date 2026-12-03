"""Part 1: differentiation and integration plain layer."""
P = {}


def E(q, lines, a):
    return {"question": q, "lines": lines, "answer": a}


# ------------------------------------------------------------------ differentiation
P["N-DIFF-chord-limit"] = dict(
    intro="A chord is a straight line joining two points on a curve. Its gradient is rise ÷ run, which you can calculate from the two points. "
          "The gradient of a curve at one point is defined as the number that chord gradients approach as the second point slides along the curve onto the first. "
          "That number is also the gradient of the tangent: the straight line that touches the curve at that point. Every differentiation rule rests on this definition.",
    example=E("Find the gradient of y = x³ at the point (2, 8).",
              ["The point is (2, 8), because 2³ = 8.",
               "Take a second point on the curve at x = 2.1. Its y-value is 2.1³ = 9.261.",
               "Chord gradient = rise ÷ run = (9.261 − 8)/(2.1 − 2) = 1.261/0.1 = 12.61.",
               "Move the second point closer, to x = 2.01: (2.01³ − 8)/0.01 = 12.0601.",
               "In general, with a run of h: ((2 + h)³ − 8)/h = (12h + 6h² + h³)/h = 12 + 6h + h². Dividing by h is allowed because h is not 0.",
               "As h gets closer to 0, the terms 6h and h² get closer to 0. So the chord gradient approaches 12."],
              "The gradient of y = x³ at (2, 8) is 12. This is also the gradient of the tangent there."),
    statement="Pick a point on a curve. Draw chords from it to nearby points on the curve, a horizontal distance h away. "
              "As h gets closer to 0, the chord gradients approach one number. That number is defined to be the gradient of the curve at the point. It is the gradient of the tangent there.",
    steps=["A straight line has the same gradient everywhere, but a curve does not. So 'the gradient at a point' needs a definition: the limit of chord gradients.",
           "The gradient of a chord is rise ÷ run: the change in y divided by the change in x between its two ends.",
           "Multiplying out gives ((3 + h)² − 9)/h = (6h + h²)/h = 6 + h when h is not 0. As h gets closer to 0, this gets closer to 6."],
    symbols=["chord: a straight line segment joining two points on a curve.",
             "tangent: the straight line that touches a curve at a point and has the same gradient as the curve there.",
             "h: the run from the fixed point to the second point. It can be positive or negative, but it is never 0.",
             "h → 0: read 'h tends to 0'. It means h gets as close to 0 as you like without ever equalling 0.",
             "limit: the single number that an expression gets as close as you like to, as h → 0."],
    exam_plain="For a gradient 'from first principles' at a point, set up [f(a + h) − f(a)]/h. "
               "Then write 'lim (h→0)' or 'as h → 0' at the end. In P2 nov2021 4, the final accuracy mark (A1) needed the limit written, not h = 0 put in.",
    chk="h=sp.symbols('h')\n"
        "assert sp.Rational(21,10)**3==sp.Rational(9261,1000)\n"
        "assert (sp.Rational(9261,1000)-8)/sp.Rational(1,10)==sp.Rational(1261,100)\n"
        "assert (sp.Rational(201,100)**3-8)/sp.Rational(1,100)==sp.Rational(120601,10000)\n"
        "assert sp.expand((2+h)**3-8)==12*h+6*h**2+h**3 and sp.limit(((2+h)**3-8)/h,h,0)==12\n"
        "assert sp.expand((3+h)**2-9)==6*h+h**2 and sp.limit(((3+h)**2-9)/h,h,0)==6")

P["N-DIFF-first-principles"] = dict(
    intro="A curve's steepness changes from point to point, so you cannot get its gradient from two points the way you can for a straight line. "
          "The derivative is the precise definition of 'the gradient at one point'. "
          "Take a second point a horizontal distance h away and find the gradient of the chord through both points. "
          "The derivative is the number that this chord gradient approaches as h gets closer to 0. "
          "Differentiating from first principles means working out that limit directly with algebra, instead of using a ready-made rule.",
    example=E("Differentiate f(x) = x² from first principles.",
              ["Write the chord gradient between x and x + h: [f(x + h) − f(x)]/h = [(x + h)² − x²]/h. This is rise ÷ run.",
               "Multiply out the bracket: (x + h)² = x² + 2xh + h².",
               "Subtract x²: the top becomes 2xh + h².",
               "Divide each term by h: 2x + h. This is allowed because h is never 0; it only gets close to 0.",
               "Let h → 0: the expression 2x + h gets as close to 2x as you like.",
               "Check with numbers at x = 3: h = 0.1 gives 6.1 and h = 0.01 gives 6.01. Both approach 2 × 3 = 6."],
              "f′(x) = 2x."),
    statement="To differentiate f(x) from first principles: write the chord gradient [f(x + h) − f(x)]/h. "
              "Multiply out and simplify the top. Cancel the h, which is allowed because h is never 0. "
              "Then let h get closer and closer to 0. The number the expression approaches is f′(x). For x² it is 2x; for x³ it is 3x².",
    steps=["This is the definition of the derivative: the number that the chord gradient [f(x + h) − f(x)]/h approaches as h gets closer to 0.",
           "Multiply out (x + h)ⁿ with the binomial expansion (the pattern for powers of a bracket), so that the xⁿ terms cancel.",
           "Divide every term by h. This is allowed because h is never actually 0 while we do it.",
           "What is left is a sum of powers of h with coefficients. Taken as given: its limit as h → 0 is found by putting h = 0."],
    symbols=["h: a small horizontal distance between two points on the curve. It is never 0.",
             "h → 0: read 'h tends to 0'. h gets as close to 0 as you like without equalling 0.",
             "lim (h→0): read 'the limit as h tends to 0 of'. It is the single number the expression approaches as h → 0.",
             "f(x + h): the output of the function f when the input is x + h.",
             "f′(x): read 'f dash of x'. It is the derivative of f: the gradient of y = f(x) at that x.",
             "dy/dx: read 'dee y by dee x'. It is another way to write the derivative when y = f(x). It is one symbol, not a fraction to cancel."],
    exam_plain="'From first principles' means you must show the chord gradient with h, the expansion, the division by h, and the limit. "
               "In P2 specimen 7 there were method marks (M1) for the expansion and for the quotient, and accuracy marks (A1) for the simplified result and the limit. "
               "A further E1 (a mark for clear explanation) needed correct 'lim' notation throughout.",
    chk="x,h=sp.symbols('x h')\n"
        "assert sp.expand((x+h)**2)==x**2+2*x*h+h**2\n"
        "assert sp.simplify(((x+h)**2-x**2)/h-(2*x+h))==0 and sp.limit(((x+h)**2-x**2)/h,h,0)==2*x\n"
        "assert (2*3+sp.Rational(1,10), 2*3+sp.Rational(1,100))==(sp.Rational(61,10),sp.Rational(601,100))\n"
        "assert sp.limit(((x+h)**3-x**3)/h,h,0)==3*x**2")

P["N-DIFF-power-rule"] = dict(
    intro="To differentiate a function means to find its derivative: the formula for its gradient at every x. "
          "Working from first principles every time is slow. Doing it once for a general power n shows a pattern: the derivative of xⁿ is nxⁿ⁻¹. "
          "You multiply by the old power, then lower the power by 1. This is the power rule, and almost all AS differentiation uses it.",
    example=E("Differentiate x⁵, x⁻³, x^(3/2) and 7.",
              ["x⁵: multiply by 5 and lower the power to 4. The derivative is 5x⁴.",
               "At x = 2 this gives 5 × 2⁴ = 5 × 16 = 80. A chord from x = 2 to x = 2.001 has gradient about 80.08, which agrees.",
               "x⁻³: multiply by −3 and lower the power from −3 to −4. The derivative is −3x⁻⁴.",
               "x^(3/2): multiply by 3/2 and lower the power to 1/2. The derivative is (3/2)x^(1/2).",
               "7: a constant never changes, so its graph is flat. The derivative is 0."],
              "5x⁴, −3x⁻⁴, (3/2)x^(1/2) and 0."),
    statement="For any rational power n, the derivative of xⁿ is nxⁿ⁻¹. Multiply by the old power, then lower the power by 1. "
              "The derivative of a constant is 0. For fractional powers this needs x > 0, and for negative powers it needs x ≠ 0.",
    steps=["Start from the definition: the derivative of xⁿ is the limit of the chord gradient [(x + h)ⁿ − xⁿ]/h as h → 0.",
           "The binomial expansion gives (x + h)ⁿ = xⁿ + nxⁿ⁻¹h + terms with h² or higher. Subtract xⁿ and divide by h. As h → 0 every term still containing h goes to 0, leaving nxⁿ⁻¹.",
           "For a constant c, the chord gradient is (c − c)/h = 0 for every h, so the limit is 0."],
    symbols=["xⁿ: for a whole number n, x multiplied by itself n times. Other powers follow the index laws: x⁻¹ = 1/x and x^(1/2) = √x.",
             "rational number: a number that can be written as one whole number divided by another, such as 3, −2 or 3/2.",
             "d/dx( ): read 'the derivative with respect to x of' whatever is in the brackets."],
    exam_plain="Rewrite roots and fractions as powers before differentiating. "
               "In P1 jun2019 1(a) the derivative of −5x⁻³ is +15x⁻⁴, because (−5) × (−3) = +15; the sign was the most common error.",
    chk="x=sp.symbols('x',positive=True)\n"
        "assert sp.diff(x**5,x)==5*x**4 and 5*2**4==80 and abs((2.001**5-32)/0.001-80.08)<0.001\n"
        "assert sp.diff(x**-3,x)==-3*x**-4 and sp.diff(x**sp.Rational(3,2),x)==sp.Rational(3,2)*x**sp.Rational(1,2) and sp.diff(sp.Integer(7),x)==0\n"
        "assert sp.diff(-5*x**-3,x)==15*x**-4")

P["N-DIFF-sum-multiple"] = dict(
    intro="Most expressions you differentiate are several terms added or subtracted. A term is one piece of an expression between + and − signs. "
          "Each term is usually a coefficient (a fixed number) times a power of x. "
          "This rule says you can differentiate each term on its own and keep the coefficient in front. "
          "It works because the chord gradient of a sum is the sum of the chord gradients.",
    example=E("Differentiate y = 3x² − 8x + 5/x, and find the gradient at x = 1.",
              ["Rewrite 5/x as 5x⁻¹, because 1/x = x⁻¹. Now every term is a number times a power of x.",
               "3x² gives 3 × 2x = 6x. The 3 stays in front.",
               "−8x = −8x¹ gives −8 × 1x⁰ = −8, because x⁰ = 1.",
               "5x⁻¹ gives 5 × (−1)x⁻² = −5x⁻².",
               "Put the pieces together: dy/dx = 6x − 8 − 5x⁻² = 6x − 8 − 5/x².",
               "At x = 1 the gradient is 6 − 8 − 5 = −7."],
              "dy/dx = 6x − 8 − 5/x². The gradient at x = 1 is −7."),
    statement="To differentiate a sum, differentiate each term and add the results. A number multiplying a term stays as a multiplier. "
              "In symbols, the derivative of a·f(x) + b·g(x) is a·f′(x) + b·g′(x).",
    steps=["For a·f + b·g, the chord's rise is a times f's rise plus b times g's rise. Dividing by the same run h gives a × (f's chord gradient) + b × (g's chord gradient).",
           "Taken as given: the limit of a sum is the sum of the limits, and a constant multiplier can be taken outside a limit. So the derivative is a·f′ + b·g′.",
           "Before differentiating, rewrite roots and fractions as powers of x, such as √x = x^(1/2) and 1/x = x⁻¹, so the power rule applies.",
           "Apply the power rule to each power of x in turn."],
    symbols=["a, b: fixed numbers (constants).",
             "f′(x), g′(x): the derivatives of the functions f and g.",
             "term: one piece of an expression, separated from the others by + or − signs.",
             "coefficient: the number multiplying a power of x, such as the 3 in 3x²."],
    exam_plain="Each correct term often earns its own mark. In P1 specimen 1(a), the derivative 18x² − 5 of 6x³ − 5x earned one mark (B1) for each term.",
    chk="x=sp.symbols('x',positive=True)\n"
        "y=3*x**2-8*x+5/x; d=sp.diff(y,x)\n"
        "assert sp.simplify(d-(6*x-8-5/x**2))==0 and d.subs(x,1)==-7 and 6-8-5==-7\n"
        "assert sp.diff(6*x**3-5*x,x)==18*x**2-5")

P["N-DIFF-second"] = dict(
    intro="The derivative f′(x) is itself a function of x, so you can differentiate it again. The result is the second derivative, written f″(x) or d²y/dx². "
          "It is the rate at which the gradient changes as x increases. "
          "If it is positive, the gradient is increasing. If it is negative, the gradient is decreasing.",
    example=E("For y = x³ − 3x, find d²y/dx², and say whether the gradient is increasing at x = 2 and at x = −1.",
              ["First derivative: dy/dx = 3x² − 3, by the power rule on each term.",
               "Differentiate again: d²y/dx² = 6x, because 3x² gives 6x and the constant −3 gives 0.",
               "At x = 2: d²y/dx² = 12. This is positive, so the gradient is increasing there.",
               "Check with numbers: the gradient at x = 2 is 3 × 4 − 3 = 9. At x = 2.1 it is 3 × 4.41 − 3 = 10.23. It has gone up.",
               "At x = −1: d²y/dx² = −6. This is negative, so the gradient is decreasing there."],
              "d²y/dx² = 6x. The gradient is increasing at x = 2 and decreasing at x = −1."),
    statement="The second derivative is the derivative of the derivative. It measures how fast the gradient changes. "
              "If it is positive, the gradient is going up and the curve bends upwards (convex). If it is negative, the gradient is going down and the curve bends downwards (concave).",
    steps=["dy/dx is a function of x like any other, so the same rules (power rule, term by term) differentiate it.",
           "A positive derivative of any function means that function is increasing. Here the function is dy/dx, so a positive second derivative means the gradient is increasing."],
    symbols=["f″(x): read 'f double-dash of x'. It is the second derivative.",
             "d²y/dx²: read 'dee two y by dee x squared'. It is the same second derivative when y = f(x). The 2s are labels, not powers you can cancel.",
             "convex: the curve bends upwards; concave: the curve bends downwards."],
    exam_plain="At AS the second derivative is used mostly to decide whether a stationary point is a maximum or a minimum. Write its value, its sign and your conclusion.",
    chk="x=sp.symbols('x'); y=x**3-3*x; d1=sp.diff(y,x); d2=sp.diff(y,x,2)\n"
        "assert d1==3*x**2-3 and d2==6*x and d2.subs(x,2)==12 and d2.subs(x,-1)==-6\n"
        "assert d1.subs(x,2)==9 and d1.subs(x,sp.Rational(21,10))==sp.Rational(1023,100) and sp.Rational(21,10)**2==sp.Rational(441,100)")

P["N-DIFF-gradient-sketch"] = dict(
    intro="The gradient function y = f′(x) gives, for each x, the gradient of y = f(x) at that x. "
          "You can sketch it from the graph of f without a formula. "
          "Read off where f is flat, rising or falling, and turn each into a fact about the height of the f′ graph.",
    example=E("Sketch the gradient function of f(x) = x² − 4x, whose lowest point is at x = 2.",
              ["The lowest point is (2, −4), because f(2) = 4 − 8 = −4.",
               "Left of x = 2 the curve falls, so f′(x) < 0 there: the f′ graph is below the x-axis.",
               "At x = 2 the curve is flat, so f′(2) = 0: the f′ graph crosses the x-axis at 2.",
               "Right of x = 2 the curve rises, so f′(x) > 0: the f′ graph is above the x-axis.",
               "The power rule confirms it: f′(x) = 2x − 4. This is a straight line with gradient 2 and y-intercept −4, and 2 × 2 − 4 = 0."],
              "y = f′(x) is a straight line rising from left to right. It crosses the x-axis at x = 2, directly below the minimum, and the y-axis at −4."),
    statement="Where y = f(x) has a turning point, the gradient graph crosses the x-axis. Where f is rising, the gradient graph is above the axis. "
              "Where f is falling, it is below. Where f is steepest, the gradient graph reaches its highest or lowest value.",
    steps=["By definition, f′(x) is the gradient of y = f(x) at each x. So each fact about the slope of f becomes a height on the f′ graph.",
           "At a turning point the gradient is 0, so the f′ graph meets the x-axis at that x.",
           "The power rule lowers each power by 1, so the gradient function of a cubic is a quadratic.",
           "A quadratic's graph is symmetric, so its vertex is halfway between its two roots: halfway between −1 and 3 is 1."],
    symbols=["turning point: a point where a curve changes from rising to falling, or from falling to rising.",
             "root: an x-value where a graph meets the x-axis (where y = 0).",
             "vertex: the turning point of a parabola (the graph of a quadratic).",
             "cubic: a function whose highest power of x is x³; quadratic: highest power x²."],
    exam_plain="In P1 jun2023 3(a), the sketch of f′ for a quadratic f earned three separate marks (B1 each). "
               "They were for a negative y-intercept, a positive gradient, and crossing the x-axis directly below the minimum of f.",
    chk="x=sp.symbols('x'); f=x**2-4*x; fp=sp.diff(f,x)\n"
        "assert f.subs(x,2)==-4 and fp==2*x-4 and fp.subs(x,2)==0 and fp.subs(x,0)==-4\n"
        "assert sp.Rational(-1+3,2)==1")

P["N-DIFF-tangent"] = dict(
    intro="The tangent to a curve at a point is the straight line through that point with the same gradient as the curve there. "
          "The derivative gives that gradient. So finding a tangent takes two numbers, the point and the gradient, and then the equation of a straight line.",
    example=E("Find the equation of the tangent to y = x² + 3x at x = 1.",
              ["Find the point: y = 1² + 3 × 1 = 4, so the point is (1, 4).",
               "Find the gradient formula: dy/dx = 2x + 3.",
               "Put in x = 1: the gradient is 2 + 3 = 5.",
               "Write the line through (1, 4) with gradient 5: y − 4 = 5(x − 1).",
               "Multiply out and rearrange: y = 5x − 1."],
              "y = 5x − 1."),
    statement="At x = a the tangent passes through (a, f(a)) and has gradient f′(a). Its equation is y − f(a) = f′(a)(x − a).",
    steps=["By definition, the gradient of the curve at a point is the gradient of the tangent there.",
           "Differentiate the curve's equation, then put x = a into the derivative to get the number f′(a).",
           "A straight line through (x₁, y₁) with gradient m is y − y₁ = m(x − x₁). Use the point (a, f(a)) and m = f′(a)."],
    symbols=["f(a): the y-value of the curve at x = a.",
             "f′(a): the gradient of the curve at x = a. It is a number, not a formula.",
             "y − y₁ = m(x − x₁): the equation of the straight line through the point (x₁, y₁) with gradient m."],
    exam_plain="Put x = a into f to get the y-coordinate, and into f′ to get the gradient. Mixing these up is a common slip. Give the line in the form the question asks for.",
    chk="x=sp.symbols('x'); f=x**2+3*x\n"
        "assert f.subs(x,1)==4 and sp.diff(f,x)==2*x+3 and sp.diff(f,x).subs(x,1)==5\n"
        "assert sp.expand(4+5*(x-1))==5*x-1")

P["N-DIFF-normal"] = dict(
    intro="The normal to a curve at a point is the straight line through that point at right angles to the tangent. "
          "Two lines at right angles have gradients that multiply to −1, unless one of them is horizontal. "
          "So the normal's gradient is −1 divided by the tangent's gradient.",
    example=E("Find the equation of the normal to y = x² − 2x at x = 3, in the form ax + by + c = 0.",
              ["The point: y = 9 − 6 = 3, so the point is (3, 3).",
               "The tangent's gradient: dy/dx = 2x − 2 = 4 at x = 3.",
               "The normal's gradient: −1/4, because 4 × (−1/4) = −1.",
               "The line through (3, 3) with gradient −1/4: y − 3 = −¼(x − 3).",
               "Multiply both sides by 4: 4y − 12 = −x + 3. Collect everything on one side: x + 4y − 15 = 0."],
              "x + 4y − 15 = 0."),
    statement="At x = a, the normal passes through (a, f(a)) and has gradient −1/f′(a), as long as f′(a) ≠ 0. If f′(a) = 0, the normal is the vertical line x = a.",
    steps=["Find the tangent's gradient by differentiating and putting in x = a.",
           "Perpendicular lines have gradients that multiply to −1, so the normal's gradient is −1/f′(a).",
           "To find where the normal meets the curve again, solve the two equations together by substitution."],
    symbols=["normal: the line through a point on a curve that is perpendicular to the tangent there.",
             "perpendicular: at right angles (90°).",
             "−1/m: the negative reciprocal of m. Turn the fraction upside down and change its sign."],
    exam_plain="Use the form the question asks for. In P2 jun2023 7(a) the final accuracy mark (A1) needed whole-number coefficients and '= 0': 2x − 12y + 35 = 0.",
    chk="x=sp.symbols('x'); f=x**2-2*x\n"
        "assert f.subs(x,3)==3 and sp.diff(f,x).subs(x,3)==4 and 4*sp.Rational(-1,4)==-1\n"
        "y=3+sp.Rational(-1,4)*(x-3); assert sp.expand(4*y-(-x+15))==0 and sp.expand(x+4*y-15)==0\n"
        "yy=3+sp.Rational(1,6)*(x-sp.Rational(1,2)); assert sp.expand(2*x-12*yy+35)==0")

P["N-DIFF-stationary"] = dict(
    intro="A stationary point is a point on a curve where the gradient is 0, so the tangent is horizontal. "
          "They matter because, away from the ends of an interval, the highest and lowest points of a smooth curve can only be at stationary points. "
          "So to find a maximum or minimum, you solve dy/dx = 0.",
    example=E("Find the stationary points of y = x³ − 3x + 1.",
              ["Differentiate: dy/dx = 3x² − 3.",
               "Set the gradient to 0: 3x² − 3 = 0.",
               "Divide by 3: x² = 1, so x = 1 or x = −1.",
               "Find each y: at x = 1, y = 1 − 3 + 1 = −1. At x = −1, y = −1 + 3 + 1 = 3."],
              "The stationary points are (1, −1) and (−1, 3)."),
    statement="A stationary point of y = f(x) is where f′(x) = 0: the tangent there is horizontal. The local maxima and minima of a smooth curve happen only at stationary points.",
    steps=["At a local maximum or minimum the gradient cannot be positive, because the curve would still be rising on one side. It cannot be negative either. So it is 0.",
           "Differentiate to get the gradient formula dy/dx.",
           "Set dy/dx = 0 and solve. This is often a quadratic, solved by factorising."],
    symbols=["stationary point: a point where dy/dx = 0.",
             "local maximum: a point higher than all nearby points of the curve. local minimum: lower than all nearby points.",
             "smooth: the curve has a gradient at every point, with no sharp corners."],
    exam_plain="If a question tells you a point is stationary, say why you set the derivative to 0. In P1 specimen 4(a), an explanation mark (E1) needed 'stationary at x = 2, so dy/dx = 0 when x = 2'.",
    chk="x=sp.symbols('x'); f=x**3-3*x+1\n"
        "assert sp.diff(f,x)==3*x**2-3 and set(sp.solve(sp.diff(f,x),x))=={1,-1} and f.subs(x,1)==-1 and f.subs(x,-1)==3")

P["N-DIFF-classify"] = dict(
    intro="Once you have a stationary point, you need to know which kind it is. It may be a maximum (top of a hump), a minimum (bottom of a dip), or neither. "
          "The second-derivative test looks at the sign of f″ at the point. "
          "The sign test looks at the sign of f′ a little before and a little after it.",
    example=E("Classify the stationary points of y = x³ − 3x + 1, which are (1, −1) and (−1, 3). Then classify the stationary point of y = x³ at x = 0.",
              ["Second derivative: dy/dx = 3x² − 3, so d²y/dx² = 6x.",
               "At x = 1: d²y/dx² = 6 > 0, so (1, −1) is a minimum.",
               "At x = −1: d²y/dx² = −6 < 0, so (−1, 3) is a maximum.",
               "For y = x³: d²y/dx² = 6x = 0 at x = 0, so the second-derivative test gives no answer.",
               "Use the sign test: dy/dx = 3x² is 0.03 at x = −0.1 and 0.03 at x = 0.1. It is positive on both sides."],
              "(1, −1) is a minimum and (−1, 3) is a maximum. For y = x³, the point (0, 0) is a point of inflection: the curve rises on both sides."),
    statement="At a stationary point x = a: if f″(a) > 0 it is a minimum, and if f″(a) < 0 it is a maximum. If f″(a) = 0 the test tells you nothing. "
              "Then check the sign of f′ a little way to each side. Negative then positive is a minimum, positive then negative is a maximum, and the same sign both sides is a point of inflection.",
    steps=["If f″(a) > 0, the gradient is increasing at a. It is 0 at a, so it goes from negative to positive. The curve falls then rises, so the point is a minimum.",
           "In the same way, f″(a) < 0 means the gradient goes from positive to negative. The curve rises then falls, so the point is a maximum.",
           "The sign test uses the meaning of f′ directly: negative means falling and positive means rising. So the pattern of signs shows the shape."],
    symbols=["point of inflection (stationary): a stationary point where the curve keeps rising, or keeps falling, on both sides.",
             "⇒: read 'implies'. If the statement on the left is true, the one on the right is true."],
    exam_plain="Write the value of f″, its sign and the conclusion, such as '30 > 0, so minimum' [P1 specimen 4(b)]. The P1 jun2024 5(b) scheme needed both the sign statement and the conclusion. "
               "Note ⚠: f″(a) = 0 does not mean a point of inflection: y = x⁴ has f″(0) = 0 but a minimum at 0.",
    chk="x=sp.symbols('x'); f2=sp.diff(x**3-3*x+1,x,2)\n"
        "assert f2==6*x and f2.subs(x,1)==6 and f2.subs(x,-1)==-6\n"
        "g1=sp.diff(x**3,x); assert sp.diff(x**3,x,2).subs(x,0)==0 and g1.subs(x,sp.Rational(-1,10))==sp.Rational(3,100) and g1.subs(x,sp.Rational(1,10))==sp.Rational(3,100)\n"
        "assert sp.diff(x**4,x,2).subs(x,0)==0 and 12*2+6==30")

P["N-DIFF-increasing"] = dict(
    intro="A function is increasing where its graph goes up as x increases, and decreasing where its graph goes down. "
          "The derivative is the gradient. So a positive derivative means increasing, and a negative derivative means decreasing. "
          "To find where this happens, you solve an inequality in the derivative.",
    example=E("Find the set of values of x for which y = 2x³ − 6x is increasing.",
              ["Differentiate: dy/dx = 6x² − 6.",
               "Increasing means dy/dx > 0: 6x² − 6 > 0.",
               "Divide both sides by 6, which is positive, so the inequality sign stays the same: x² > 1.",
               "x² > 1 when x is further from 0 than 1 is: x < −1 or x > 1.",
               "Check: at x = 2, dy/dx = 6 × 4 − 6 = 18 > 0. At x = 0, dy/dx = −6 < 0."],
              "y is increasing for x < −1 and for x > 1. It is decreasing for −1 < x < 1."),
    statement="Where f′(x) > 0, f is increasing. Where f′(x) < 0, f is decreasing. To find the set of x-values, solve the inequality f′(x) > 0 or f′(x) < 0.",
    steps=["f′ is the gradient. A negative gradient means the graph goes down as x increases, so f is decreasing. A positive gradient means it goes up.",
           "Differentiate to get f′(x).",
           "Solve the quadratic inequality: find where f′(x) = 0, then decide on which side of those roots f′ has the sign you need."],
    symbols=["increasing (on an interval): a larger x gives a larger f(x) there.",
             "set of values: all the x that satisfy a condition, written as inequalities such as −2 < x < 2.",
             "<, >, ≤, ≥: less than, greater than, less than or equal to, greater than or equal to."],
    exam_plain="Set up the inequality f′(x) > 0 for the method mark (M1) [P1 jun2018 4(a)(ii)]. "
               "OCR accepted either a strict or a non-strict inequality in P1 jun2024 5(c): x ≥ ½ and x > ½ both scored.",
    chk="x=sp.symbols('x'); d=sp.diff(2*x**3-6*x,x)\n"
        "assert d==6*x**2-6 and d.subs(x,2)==18 and d.subs(x,0)==-6\n"
        "assert sp.solve_univariate_inequality(d>0,x,relational=False)==sp.Union(sp.Interval.open(-sp.oo,-1),sp.Interval.open(1,sp.oo))")

P["N-DIFF-optimisation"] = dict(
    intro="Optimisation means finding the largest or smallest possible value of a quantity, such as an area or a cost. "
          "If the quantity is written as a function of one variable, its maximum or minimum is at a stationary point. "
          "So the work is: build that function, differentiate, set the derivative to 0, and check which kind of point you have.",
    example=E("A farmer has 40 m of fencing for three sides of a rectangular pen. A wall forms the fourth side. Find the largest possible area.",
              ["Let the two sides at right angles to the wall be x m each. The side parallel to the wall is then 40 − 2x m, because the fence totals 40 m.",
               "Area A = x(40 − 2x) = 40x − 2x². Now A depends on one variable only.",
               "Differentiate: dA/dx = 40 − 4x.",
               "Set it to 0: 40 − 4x = 0, so x = 10.",
               "Check the type: d²A/dx² = −4 < 0, so this is a maximum.",
               "Area = 10 × (40 − 20) = 10 × 20 = 200 m²."],
              "The largest area is 200 m², when the pen is 10 m by 20 m."),
    statement="Write the quantity you want to make largest or smallest in terms of ONE variable, using the fixed condition to remove the other. "
              "Differentiate, set the derivative to 0 and solve. Show whether it is a maximum or a minimum. Answer the question asked, with units.",
    steps=["The quantity depends on two lengths, but a fixed condition links them. Rearrange that condition to replace one length by an expression in the other.",
           "Write any roots or fractions as powers, then differentiate term by term.",
           "A maximum or minimum of a smooth function is at a point where the derivative is 0, so set the derivative to 0 and solve.",
           "Use the second derivative (or the sign test) to show whether it is a maximum or a minimum."],
    symbols=["constraint: a fixed condition that the variables must satisfy, such as 'the fence is 40 m long'.",
             "dA/dx and d²A/dx²: the first and second derivatives of A with respect to x."],
    exam_plain="Reduce to one variable before differentiating; this earned a method mark (M1) in P2 nov2020 7(a). "
               "Give the answer to the accuracy asked, with units: P2 nov2020 7(c) wanted the maximum volume to the nearest cm³.",
    chk="x=sp.symbols('x'); A=x*(40-2*x)\n"
        "assert sp.expand(A)==40*x-2*x**2 and sp.diff(A,x)==40-4*x and sp.solve(sp.diff(A,x),x)==[10]\n"
        "assert sp.diff(A,x,2)==-4 and A.subs(x,10)==200 and 40-2*10==20")

# ------------------------------------------------------------------ integration
P["N-INT-plus-c"] = dict(
    intro="Integration, in its first meaning, is differentiation run backwards. Given a function f(x), you look for a function F(x) whose derivative is f(x). "
          "Such an F is called an antiderivative. There is never only one, because adding a constant to F does not change its derivative. "
          "So the answer is a whole family of functions, written F(x) + c.",
    example=E("Find every function whose derivative is 6x.",
              ["3x² works: its derivative is 3 × 2x = 6x, by the power rule.",
               "3x² + 1 also works, because the derivative of the constant 1 is 0.",
               "3x² − 4 also works, for the same reason.",
               "Their graphs are the same shape moved up or down. At x = 2 each one has gradient 6 × 2 = 12.",
               "No other function works. Taken as given: two functions with the same derivative on an interval differ by a constant."],
              "∫6x dx = 3x² + c, where c can be any constant."),
    statement="If F′(x) = f(x), then every function whose derivative is f(x) is F(x) plus some constant. So ∫f(x) dx = F(x) + c, where c stands for an unknown constant.",
    steps=["The derivative of a constant is 0, so F(x) + c has derivative F′(x) + 0 = f(x). Every choice of c works.",
           "Taken as given: two functions with the same derivative on an interval differ by a constant. So F(x) + c covers every possible answer."],
    symbols=["∫ … dx: the integral sign. ∫f(x) dx means 'all the functions whose derivative with respect to x is f(x)'. The ∫ and the dx go together and enclose the function.",
             "dx: shows that x is the variable. It closes the integral.",
             "+ c: the constant of integration, an unknown fixed number that could be anything.",
             "antiderivative: a function F whose derivative F′ is the given function f.",
             "F(x): a capital F is the usual name for an antiderivative of f."],
    exam_plain="Leaving out + c usually costs a mark. It was a separate mark (B1) in P1 jun2018 4(b) and P1 nov2020 1(b). "
               "In P1 jun2018 4(b) that mark was also lost if ∫ or dx was still written next to the answer.",
    chk="x,c=sp.symbols('x c')\n"
        "assert sp.diff(3*x**2,x)==6*x and sp.diff(3*x**2+1,x)==6*x and sp.diff(3*x**2-4,x)==6*x and sp.diff(3*x**2+c,x)==6*x and 6*2==12")

P["N-INT-power-rule"] = dict(
    intro="To integrate xⁿ, you reverse the power rule. Differentiating multiplies by the old power and lowers the power by 1. "
          "So integrating raises the power by 1 and divides by the new power: xⁿ becomes xⁿ⁺¹/(n + 1). "
          "This fails only for n = −1, because the new power would be 0 and you would divide by 0.",
    example=E("Find ∫(4x³ + 6x − 2/x²) dx.",
              ["Rewrite 2/x² as 2x⁻², so every term is a number times a power of x.",
               "4x³: raise the power to 4 and divide by 4. 4x⁴/4 = x⁴.",
               "6x = 6x¹: raise the power to 2 and divide by 2. 6x²/2 = 3x².",
               "−2x⁻²: raise the power to −1 and divide by −1. −2x⁻¹/(−1) = 2x⁻¹.",
               "Add + c, since any constant could be there.",
               "Check by differentiating: x⁴ + 3x² + 2x⁻¹ gives 4x³ + 6x − 2x⁻², the original."],
              "x⁴ + 3x² + 2/x + c."),
    statement="For any rational n except −1, ∫xⁿ dx = xⁿ⁺¹/(n + 1) + c. Integrate a sum term by term, and keep any number multiplying a term.",
    steps=["Integrating means finding a function whose derivative is the given one.",
           "By the power rule, the derivative of xⁿ⁺¹/(n + 1) is (n + 1)xⁿ/(n + 1) = xⁿ. This needs n + 1 ≠ 0, so n ≠ −1.",
           "Derivatives can be taken term by term with numbers kept in front, so antiderivatives can too.",
           "Rewrite roots and fractions as powers of x first, so that the rule applies.",
           "Add + c, because any constant has derivative 0."],
    symbols=["xⁿ⁺¹/(n + 1): x to the power n + 1, divided by n + 1.",
             "n ≠ −1: n can be any rational number except −1."],
    exam_plain="Marks are often given term by term, with + c as a separate mark [P1 specimen 5(a); P1 jun2018 4(b)]. "
               "Write 4/x² as 4x⁻² before integrating: that earned a mark (B1) of its own in P1 specimen 5(b)(i).",
    chk="x=sp.symbols('x',positive=True); F=x**4+3*x**2+2/x\n"
        "assert sp.simplify(sp.diff(F,x)-(4*x**3+6*x-2/x**2))==0\n"
        "assert sp.integrate(4*x**3,x)==x**4 and sp.integrate(6*x,x)==3*x**2 and sp.simplify(sp.integrate(-2*x**-2,x)-2/x)==0")

P["N-INT-curve-from-gradient"] = dict(
    intro="Sometimes you know a curve's gradient formula dy/dx and one point the curve passes through. "
          "Integrating gives the whole family of curves with that gradient, y = F(x) + c. "
          "The point picks out exactly one of them, because only one value of c puts the curve through that point.",
    example=E("A curve has dy/dx = 6x² − 2 and passes through (1, 5). Find its equation.",
              ["Integrate each term: y = 6x³/3 − 2x + c = 2x³ − 2x + c.",
               "Put in the point x = 1, y = 5: 5 = 2 − 2 + c.",
               "Solve: c = 5.",
               "Check: at x = 1, y = 2 − 2 + 5 = 5."],
              "y = 2x³ − 2x + 5."),
    statement="Given dy/dx and one point on the curve: integrate to get y = F(x) + c, then put the point's coordinates in to find c.",
    steps=["Integrate dy/dx with the power rule to get y = F(x) + c.",
           "The curves y = F(x) + c are copies of one curve moved up or down, so exactly one of them passes through the given point.",
           "Put the point's x and y into y = F(x) + c and solve the resulting linear equation for c."],
    symbols=["linear equation: an equation in which the unknown appears only to the power 1, such as 5 = 0 + c."],
    exam_plain="Finish with 'y = …'. In P1 jun2022 5(a) the final accuracy mark (A1) needed the 'y ='. Putting the point in to find c earned its own method mark (M1).",
    chk="x,c=sp.symbols('x c'); y=sp.integrate(6*x**2-2,x)+c\n"
        "assert sp.expand(y)==2*x**3-2*x+c and sp.solve(y.subs(x,1)-5,c)==[5] and (2*x**3-2*x+5).subs(x,1)==5")

P["N-INT-definite"] = dict(
    intro="A definite integral has two numbers, called limits, written on the ∫ sign. The definite integral ∫ₐᵇ f(x) dx is defined as the signed area between y = f(x) and the x-axis from x = a to x = b. "
          "The fundamental theorem of calculus, taken as given, says this area equals F(b) − F(a), where F is any antiderivative of f. "
          "So areas can be found by reversing differentiation.",
    example=E("Evaluate ∫₁³ (2x + 1) dx.",
              ["Antiderivative: F(x) = x² + x, because its derivative is 2x + 1.",
               "Upper limit: F(3) = 9 + 3 = 12.",
               "Lower limit: F(1) = 1 + 1 = 2.",
               "Subtract: 12 − 2 = 10.",
               "Check with geometry: the region under the straight line y = 2x + 1 from x = 1 to x = 3 is a trapezium. Its parallel sides are 3 and 7 and its width is 2, so its area is ½(3 + 7) × 2 = 10."],
              "∫₁³ (2x + 1) dx = 10."),
    statement="∫ₐᵇ f(x) dx = F(b) − F(a), where F is any antiderivative of f. This is written [F(x)]ₐᵇ. The + c cancels, so you leave it out.",
    steps=["The fundamental theorem of calculus, taken as given: for a continuous f with antiderivative F, the signed area from a to b equals F(b) − F(a).",
           "Any antiderivative works, because (F(b) + c) − (F(a) + c) = F(b) − F(a). The c cancels.",
           "Find F with the power rule for integration."],
    symbols=["∫ₐᵇ f(x) dx: the definite integral of f from a to b. a is the lower limit and b is the upper limit.",
             "[F(x)]ₐᵇ: shorthand for F(b) − F(a).",
             "limits (of an integral): the x-values where the area starts and stops. This is a different meaning of 'limit' from h → 0.",
             "signed area: area above the x-axis counts as positive and area below counts as negative.",
             "continuous: the graph has no breaks or jumps over the interval."],
    exam_plain="Show the antiderivative in square brackets with the limits, then both substituted values, then the subtraction. "
               "Note ⚠: the theorem needs f to be continuous between the limits. ∫₋₁¹ 1/x² dx is not −2, because 1/x² has no value at x = 0.",
    chk="x=sp.symbols('x'); F=x**2+x\n"
        "assert sp.diff(F,x)==2*x+1 and F.subs(x,3)==12 and F.subs(x,1)==2 and sp.integrate(2*x+1,(x,1,3))==10\n"
        "assert (2*1+1,2*3+1)==(3,7) and sp.Rational(1,2)*(3+7)*2==10 and (-1/x).subs(x,1)-(-1/x).subs(x,-1)==-2")

P["N-INT-area"] = dict(
    intro="Suppose a curve stays on or above the x-axis between x = a and x = b. Then the definite integral from a to b is the area between the curve and the axis. "
          "This follows from defining the integral as signed area, because here there are no negative parts. "
          "Often you must first find a and b yourself, from where the curve meets the axis.",
    example=E("Find the area enclosed by y = 6x − x² and the x-axis.",
              ["Find where the curve meets the axis: 6x − x² = x(6 − x) = 0, so x = 0 or x = 6.",
               "Between 0 and 6 the curve is above the axis. At x = 3, for example, y = 18 − 9 = 9 > 0.",
               "Antiderivative: 3x² − x³/3.",
               "At x = 6: 3 × 36 − 216/3 = 108 − 72 = 36. At x = 0: 0.",
               "Area = 36 − 0 = 36."],
              "36 square units."),
    statement="Suppose f(x) ≥ 0 between x = a and x = b. Then the area between y = f(x), the x-axis and the lines x = a and x = b is ∫ₐᵇ f(x) dx.",
    steps=["The definite integral is the signed area. Where the curve is above the axis, signed area and ordinary area are the same.",
           "Find the limits by solving f(x) = 0, which gives where the curve meets the x-axis.",
           "Evaluate F(b) − F(a)."],
    symbols=["region: the enclosed part of the plane whose area you want.",
             "square units: the unit of area when the axes have no stated units."],
    exam_plain="If part of the region is below the axis, you must split at the root. In P1 specimen 5(b)(ii), a single signed integral across the root scored only a special case (SC: a small mark for a partly correct method).",
    chk="x=sp.symbols('x')\n"
        "assert set(sp.solve(6*x-x**2,x))=={0,6} and (6*x-x**2).subs(x,3)==9\n"
        "F=3*x**2-x**3/3; assert sp.diff(F,x)==6*x-x**2 and F.subs(x,6)==36 and 3*36==108 and 216/3==72 and F.subs(x,0)==0\n"
        "assert sp.integrate(6*x-x**2,(x,0,6))==36")

P["N-INT-below-axis"] = dict(
    intro="Where a curve is below the x-axis, f(x) is negative, so the definite integral over that part is negative. The region still has a positive area. "
          "If a region lies partly above and partly below the axis, one integral across the whole range lets the two parts cancel. "
          "To get the total area, integrate each part separately and add their sizes.",
    example=E("Find the total area between y = x² − 4 and the x-axis from x = 0 to x = 3.",
              ["Find the root: x² − 4 = 0 at x = 2 (x = −2 is outside the range). The curve is below the axis from 0 to 2 and above it from 2 to 3.",
               "Antiderivative: F(x) = x³/3 − 4x.",
               "From 0 to 2: F(2) − F(0) = 8/3 − 8 = −16/3. Negative, because this part is below the axis.",
               "From 2 to 3: F(3) − F(2) = (9 − 12) − (−16/3) = −3 + 16/3 = 7/3.",
               "Add the sizes: 16/3 + 7/3 = 23/3.",
               "Compare: one integral from 0 to 3 gives −16/3 + 7/3 = −3, which is not the area."],
              "Total area = 23/3 ≈ 7.67 square units."),
    statement="Where the curve is below the x-axis, the integral is negative. For the total area of a region that crosses the axis, integrate separately between each pair of neighbouring roots and add the sizes of the results.",
    steps=["The definite integral measures signed area: area below the axis counts as negative.",
           "Integrals over side-by-side intervals add: ∫ₐᶜ = ∫ₐᵇ + ∫ᵦᶜ. This holds because F(c) − F(a) = [F(c) − F(b)] + [F(b) − F(a)].",
           "Find where the curve crosses the axis by solving f(x) = 0, so you know where to split."],
    symbols=["size (absolute value) of a number: the number without its sign. The size of −16/3 is 16/3."],
    exam_plain="Add the sizes, not the signed values. In P1 nov2020 5(c), adding 8 + (−93.75) earned no method mark (M0). "
               "In P1 jun2023 5, integrating x³ − 4x from −2 to 2 in one go gives 0 and scored at most 3 marks.",
    chk="x=sp.symbols('x'); F=x**3/3-4*x\n"
        "a=F.subs(x,2)-F.subs(x,0); b=F.subs(x,3)-F.subs(x,2)\n"
        "assert a==-sp.Rational(16,3) and b==sp.Rational(7,3) and F.subs(x,3)==-3 and abs(a)+b==sp.Rational(23,3) and a+b==-3\n"
        "assert abs(float(sp.Rational(23,3))-7.67)<0.005 and sp.integrate(x**3-4*x,(x,-2,2))==0")

P["N-INT-composite-area"] = dict(
    intro="Some regions are bounded by a curve and a straight line, not by the x-axis alone. "
          "First find where the curve and the line cross. Between those x-values, the region's area is the area under the upper graph minus the area under the lower graph. "
          "Areas under straight lines can also be found with triangle or trapezium formulas.",
    example=E("Find the area enclosed between y = x² and y = x + 2.",
              ["Find where they meet: x² = x + 2, so x² − x − 2 = 0, so (x − 2)(x + 1) = 0. They meet at x = −1 and x = 2.",
               "Between them the line is on top. At x = 0, for example, the line gives 2 and the curve gives 0.",
               "Area under the line: a trapezium with parallel sides 1 (at x = −1) and 4 (at x = 2), width 3. Area = ½(1 + 4) × 3 = 7.5.",
               "Area under the curve: ∫₋₁² x² dx = [x³/3]₋₁² = 8/3 − (−1/3) = 3.",
               "Subtract: 7.5 − 3 = 4.5."],
              "The enclosed area is 4.5 square units (9/2)."),
    statement="For a region bounded by a curve and a straight line: find where they meet. Then take the area under the upper graph minus the area under the lower one between those points. "
              "Integrate, or use triangle and trapezium formulas for the straight-line parts.",
    steps=["Find where the curve and the line meet by solving their equations together (substitution).",
           "The area under each graph between those x-values is a definite integral, as long as both graphs are above the x-axis there.",
           "The region is the larger area with the smaller one removed. The area under a straight line is a triangle or trapezium: the triangle under y = 2x from 0 to 2 has area ½ × 2 × 4 = 4."],
    symbols=["trapezium: a four-sided shape with one pair of parallel sides. Its area is ½(a + b)h, where a and b are the parallel sides and h is the distance between them."],
    exam_plain="In P2 nov2021 8(c), the trapezium under the line earned its own mark (B1) when found by formula. The integral of the curve with its limits earned a method mark (M1).",
    chk="x=sp.symbols('x')\n"
        "assert set(sp.solve(x**2-x-2,x))=={-1,2} and (x+2).subs(x,-1)==1 and (x+2).subs(x,2)==4\n"
        "assert sp.Rational(1,2)*(1+4)*3==sp.Rational(15,2) and sp.integrate(x**2,(x,-1,2))==3 and sp.Rational(8,3)+sp.Rational(1,3)==3\n"
        "assert sp.integrate(x+2-x**2,(x,-1,2))==sp.Rational(9,2) and sp.Rational(1,2)*2*4==4 and sp.integrate(2*x,(x,0,2))==4")

P["N-INT-find-unknown"] = dict(
    intro="Sometimes the value of a definite integral is given, and a letter such as k is unknown, either in the function or as a limit. "
          "Work out the integral with k kept as a letter. Setting it equal to the given value makes an equation in k. "
          "Solve it, then reject any solution that breaks a condition in the question.",
    example=E("Given ∫₀ᵏ (2x + 1) dx = 12 and k > 0, find k.",
              ["Antiderivative: x² + x.",
               "Substitute the limits: (k² + k) − (0 + 0) = k² + k.",
               "Set equal to the given value: k² + k = 12, so k² + k − 12 = 0.",
               "Factorise: (k + 4)(k − 3) = 0, so k = −4 or k = 3.",
               "The question says k > 0, so reject k = −4."],
              "k = 3."),
    statement="If a definite integral's value is given and it contains an unknown k, evaluate the integral in terms of k. Set it equal to the given value and solve. Reject values that break a stated condition.",
    steps=["Evaluate the definite integral as F(upper) − F(lower), keeping k as a letter.",
           "Set it equal to the given value. Here this gives a quadratic, solved with the quadratic formula.",
           "Use the condition in the question (here k > 1) to reject a root that does not satisfy it."],
    symbols=["k: an unknown constant to be found."],
    exam_plain="Give the reason when you reject a root. In P2 jun2019 7, a mark (B1) was for rejecting (9 − √21)/2 'since a > 5'. "
               "If an area lies below the axis, its integral is negative: in P2 jun2024 6, an area of 48 below the axis meant setting the integral equal to −48.",
    chk="k,x=sp.symbols('k x')\n"
        "I=sp.integrate(2*x+1,(x,0,k)); assert I==k**2+k and set(sp.solve(I-12,k))=={-4,3} and sp.expand((k+4)*(k-3))==k**2+k-12\n"
        "assert (9-sp.sqrt(21))/2<5")
