import json, glob, os
D='/home/user/aslevelmathspastpapers/tools/builds/map/plain/'
files={os.path.basename(f): json.load(open(f)) for f in sorted(glob.glob(D+'*.json'))}
def E(i):
    for d in files.values():
        if i in d: return d[i]
    raise KeyError(i)
def sub(lst, old, new):
    k=[j for j,x in enumerate(lst) if x==old]; assert len(k)==1,(old[:50],len(k)); lst[k[0]]=new

# N-NUM-times-zero: nothing in plain (notes are formal). 
# N-NUM-zero-product: reciprocal
e=E('N-NUM-zero-product')
e['steps'][1]="For the other direction, suppose ab = 0 and a is not 0. Then a has a reciprocal 1/a: the number that multiplies a to give 1. Every non-zero number has one."
e['symbols'].insert(0,"reciprocal: the reciprocal of a number a (not 0) is 1/a, the number that multiplies a to give 1. The reciprocal of 4 is 1/4, because 4 × 1/4 = 1")
e['chk']+=" and 4*sp.Rational(1,4)==1"

# N-NUM-neg-times-neg
e=E('N-NUM-neg-times-neg')
e['example']['question']="Show that (−2) × (−3) = 6 using the distributive law (multiplying a bracket multiplies each term inside it: a(b + c) = ab + ac)."
e['steps'][1]="So (−a)b is a number that adds to ab to give 0. A number has only one negative. Here is why. Suppose x + y = 0 and x + z = 0. Add z to both sides of the first: x + y + z = z. Regroup the left side as (x + z) + y. Since x + z = 0, this is 0 + y = y. So y = z. Hence (−a)b = −(ab)."
e['symbols'].append("distributive law: multiplying a bracket multiplies each term inside it, a(b + c) = ab + ac")

# N-NUM-square-nonneg: why (x + 2)
e=E('N-NUM-square-nonneg')
e['example']['lines'].insert(0,"Take half of the 4 in 4x, which is 2, and look at (x + 2)². Half the number in front of x is always the choice; the page on completing the square explains why.")
e['chk']+=" and 4/2==2"

# N-ALG-factorise-quadratic: 4 steps
e=E('N-ALG-factorise-quadratic')
e['steps']=[
 "Multiply out: (x + p)(x + q) = x² + px + qx + pq = x² + (p + q)x + pq.",
 "We want this to be the same expression as x² + bx + c. The x² terms already match. If you choose p and q with p + q = b and pq = c, the x terms and the number terms match too.",
 "The other direction: if the two expressions are equal for every x, put x = 0 to get pq = c. Put x = 1 to get 1 + (p + q) + pq = 1 + b + c, so p + q = b.",
 "For (mx + p)(nx + q), the result has mn = a and pq = c. The two middle coefficients, mq and np, add to b and multiply to mnpq = ac. That is why you look for two numbers with product ac and sum b."]

# N-ALG-simultaneous-quadratic
e=E('N-ALG-simultaneous-quadratic')
e['steps'][3]="Find y from the linear equation. It gives exactly one y for each x, and that pair lies on both graphs. If the other equation contains y² (a circle, say), it gives two y values for each x, and one of them may not lie on the line."

# N-QUAD-discriminant
e=E('N-QUAD-discriminant')
sub(e['symbols'],"repeated root: one root that counts twice, because the quadratic is a constant times a perfect square",
    "repeated root: one root that counts twice. It happens when the quadratic is a number times a bracket squared, such as 2(x + 1)² = 2x² + 4x + 2, whose discriminant is 16 − 16 = 0")
e['symbols'].append("parameter: an unknown constant written as a letter, such as k in 2x² − x − 3 = k. Move it to the left so it becomes part of c: here c = −3 − k")
e['chk']+=" and sp.expand(2*(x+1)**2)==2*x**2+4*x+2 and 4**2-4*2*2==0==16-16"

# N-SURD-product
e=E('N-SURD-product')
e['steps'][2]="√a × √b is not negative, and only one non-negative number has square ab. Reason: if u and v are not negative and u² = v², then (u − v)(u + v) = 0. So u = v, or u + v = 0, which forces u = v = 0. So √a × √b = √(ab)."

# N-QUAD-tangent-condition
e=E('N-QUAD-tangent-condition')
sub(e['symbols'],"tangent: a straight line that touches a curve at a point and has the same gradient as the curve there",
    "tangent (on this page): a straight line that meets a parabola or circle at exactly one point without crossing it. Calculus later gives the definition for any curve")

# N-POLY-factor-theorem
e=E('N-POLY-factor-theorem')
e['steps'][0]="Divide f(x) by (x − a): f(x) = (x − a) × q(x) + r. Here q(x) is the result of the division (the quotient) and r is the number left over (the remainder)."
e['symbols'] += ["q(x): the quotient, the polynomial you get when you divide f(x) by (x − a)",
                 "r: the remainder, the number left over after the division"]

# N-INEQ-notation
e=E('N-INEQ-notation')
e['example']['lines'][0]="x² − 1 = (x − 1)(x + 1), so the critical values are −1 and 1. Critical values are the x values where the two sides are equal, here where x² − 1 = 0."
e['example']['lines'][1]="The graph of y = x² − 1 is U-shaped (it opens upwards, because the x² term is positive). So it is above the x-axis outside the roots: x < −1 or x > 1."
e['symbols'].insert(0,"critical values: the x values where the two sides of the inequality are equal. The answer changes from true to false only at these values")

# N-QUAD-graph etc: U-shaped wording
for d in files.values():
    for k,v in d.items():
        s=json.dumps(v,ensure_ascii=False)
        if '∪-shaped' in s or '∩-shaped' in s:
            s=s.replace('∪-shaped, ∩-shaped: opening upwards, opening downwards','U-shaped, upside-down U-shaped: opening upwards, opening downwards').replace('∪-shaped','U-shaped').replace('∩-shaped','upside-down U-shaped')
            d[k]=json.loads(s)

# N-TRIG-solve-basic
e=E('N-TRIG-solve-basic')
e['intro']=e['intro'].replace("You find the rest with the symmetry of the circle and the period.",
    "You find the rest with the symmetry of the circle and the period. The period is the angle after which the values repeat: 360° for sin and cos, 180° for tan.")
assert 'The period is' in e['intro']

# N-DIFF-first-principles
e=E('N-DIFF-first-principles')
L=e['example']['lines']
L[3]="Divide each term by h: 2x + h. This is allowed because h is never 0 in the chord gradient; it only gets close to 0."
L[4]="Let h → 0: the expression 2x + h gets as close to 2x as you like."
L.insert(5,"Is that the same as putting h = 0? Not in the chord gradient: there h = 0 gives 0/0, which has no value. After cancelling, 2x + h is a different expression, and it does have a value at h = 0, namely 2x. The chord gradients approach that value. That is why you write 'lim', not 'h = 0'.")
e['steps'][3]="What is left is a polynomial in h (a sum of terms such as 6x²h). Taken as given: its limit as h → 0 equals its value at h = 0. This is not 'setting h = 0' in the chord gradient, where h = 0 gives 0/0. The cancelled expression has a value at h = 0, so its limit is that value."
e['exam_plain']+=" Write the limit, not 'h = 0': in P2 November 2021 Q4 the last mark needed it to be 'explicit that the limit (and not simply h = 0) is considered'."

# N-EXP-e-derivative (now taught after first principles)
e=E('N-EXP-e-derivative')
e['intro']="On the differentiation pages you met the derivative: the limit of the chord gradients as the chord shrinks to zero length. The number e was defined so that y = eˣ has gradient exactly 1 at x = 0. From that one choice it follows that the gradient of eˣ at every point equals its height, eˣ. That is why e is the base used in calculus and in growth models."

# N-VEC-position
e=E('N-VEC-position')
e['steps'][0]="Take the route A → O → B: AB = AO + OB. AO is OA reversed. Reversing a movement changes the sign of each part, so AO = −a. OB = b, so AB = −a + b = b − a."
e['symbols'].insert(0,"i, j: one unit across (in the x direction) and one unit up (in the y direction). 2i + 5j means 2 across and 5 up")

# N-PROB-independence
e=E('N-PROB-independence')
e['symbols'][:0]=["P(A): the probability that event A happens","A ∩ B: the event that A and B both happen (read 'A and B')"]
e['steps'][1]="Why this definition: when outcomes are equally likely, P(A ∩ B)/P(B) is the fraction of B's outcomes that are also in A. Independence means knowing B happened does not change the chance of A. So this fraction equals P(A). Multiply both sides by P(B) to get P(A ∩ B) = P(A)P(B)."
e['exam_plain']="To decide whether two events are independent, work out P(A ∩ B) and P(A) × P(B) separately, write both values, and compare them before stating the conclusion."

# N-HT-p-value-test
e=E('N-HT-p-value-test')
L=e['example']['lines']
sub(L,"P(X ≥ 6) = 1 − P(X ≤ 5) ≈ 1 − 0.9456 = 0.0544.",
    "P(X ≤ 5) ≈ 0.9456, from the calculator's cumulative binomial function with n = 12 and p = 0.25. It adds up P(X = 0), P(X = 1), …, P(X = 5).")
i=L.index("P(X ≤ 5) ≈ 0.9456, from the calculator's cumulative binomial function with n = 12 and p = 0.25. It adds up P(X = 0), P(X = 1), …, P(X = 5).")
L.insert(i+1,"So P(X ≥ 6) = 1 − P(X ≤ 5) ≈ 1 − 0.9456 = 0.0544.")

# F-SIGNIFICANCE
e=E('F-SIGNIFICANCE')
L=e['example']['lines']
sub(L,"P(X ≥ 9) = P(X = 9) + P(X = 10) = (10 + 1)/1024 = 11/1024 ≈ 0.0107.",
    "P(X = 9) = ¹⁰C₉ × 0.5⁹ × 0.5¹ = 10 × 0.5¹⁰ = 10/1024. The 10 is the number of ways to choose which flip is the tail, and 0.5¹⁰ = 1/2¹⁰ = 1/1024.")
i=[j for j,x in enumerate(L) if x.startswith("P(X = 9) = ¹⁰C₉")][0]
L.insert(i+1,"P(X = 10) = 0.5¹⁰ = 1/1024. So P(X ≥ 9) = 10/1024 + 1/1024 = 11/1024 ≈ 0.0107.")
e['chk']+=" and sp.Rational(1,2)**10==sp.Rational(1,1024) and 10*sp.Rational(1,1024)+sp.Rational(1,1024)==sp.Rational(11,1024)"

# F-INTEGRAL
e=E('F-INTEGRAL')
e['title']="Integration: its definition and its link to area"
e['statement']=e['statement'].replace("(2) Taken as given: two functions with the same derivative on an interval differ by a constant.",
    "(2) Taken as given (it is proved beyond AS): two functions with the same derivative on an interval differ by a constant.")
assert 'proved beyond AS' in e['statement']

# N-EXAM-command-words
e=E('N-EXAM-command-words')
e['intro']=e['intro'].replace("'Find' or 'calculate' needs a method shown.","'Find' or 'calculate': a correct answer alone can score, but show a method, because a wrong answer with no working scores 0.")
e['statement']=e['statement'].replace("'Find' or 'calculate': show a method.","'Find' or 'calculate': a correct answer alone can score, but show a method, because a wrong answer with no working scores 0.")
assert 'alone can score' in e['intro'] and 'alone can score' in e['statement']

# WHY-plus-c: 5 steps
e=E('WHY-plus-c')
e['steps']=[
 "Integration asks: which functions have derivative f?",
 "Adding a constant does not change a gradient: the derivative of F + c is F′ + 0 = F′.",
 "Now the other direction. Suppose G is another answer. Then the difference D = G − F has derivative f − f = 0 at every x.",
 "A function whose gradient is 0 everywhere on an interval is constant. If D(p) and D(q) were different, the graph would have to rise or fall somewhere between p and q, and there its gradient would not be 0. ⚠ Making this exact needs a result proved beyond AS (the mean value theorem). At AS it is taken as given.",
 "So G = F + c for some constant c. The full answer is F + c, and one extra fact, such as a point on the curve, fixes c."]

# WHY-e-special: 5 steps, define e independently
e=E('WHY-e-special')
e['intro']="Every exponential function aˣ has a gradient that is a fixed multiple of its own value. The multiple is the gradient at x = 0, and it depends on the base a. The number e ≈ 2.718 is defined as the one base for which that gradient is exactly 1. So eˣ is its own derivative."
e['steps']=[
 "The chord gradient of y = aˣ from x to x + h is (a^(x+h) − aˣ)/h. Since a^(x+h) = aˣ × aʰ, this equals aˣ × (aʰ − 1)/h.",
 "The factor (aʰ − 1)/h does not contain x. As h → 0 it tends to the gradient of aˣ at x = 0. So the gradient at any x is (the gradient at 0) × aˣ.",
 "Short chords at 0 give gradient about 0.693 for base 2 and about 1.099 for base 3. A bigger base gives a bigger gradient at 0. So exactly one base between 2 and 3 gives gradient 1. ⚠ That this gradient changes without jumps as the base changes is taken as given; its proof is beyond AS.",
 "That base is named e. Trying 2.718 gives a gradient at 0 of about 1.000, so e ≈ 2.718. With gradient 1 at 0, the gradient of eˣ at any x is 1 × eˣ = eˣ.",
 "So e^(kx) has derivative k × e^(kx): its rate of change is k times its current value. This makes it the natural model for growth at a rate proportional to the amount present."]
e['example']={"question":"Estimate the gradient at x = 0 of y = 2ˣ, y = 3ˣ and y = 2.718ˣ, using a chord from x = 0 to x = 0.0001.",
 "lines":["The chord gradient is (a^0.0001 − a⁰)/0.0001 = (a^0.0001 − 1)/0.0001.",
  "For a = 2: (2^0.0001 − 1)/0.0001 ≈ 0.693.",
  "For a = 3: (3^0.0001 − 1)/0.0001 ≈ 1.099.",
  "For a = 2.718: (2.718^0.0001 − 1)/0.0001 ≈ 1.000.",
  "1 lies between 0.693 and 1.099, so the base with gradient exactly 1 lies between 2 and 3. It is e ≈ 2.718."],
 "answer":"About 0.693, 1.099 and 1.000. The base with gradient exactly 1 at x = 0 is e ≈ 2.718."}
e['chk']="f=lambda a:(a**0.0001-1)/0.0001\nassert abs(f(2)-0.693)<0.001 and abs(f(3)-1.099)<0.001 and abs(f(2.718)-1)<0.0005 and f(2)<1<f(3) and 2**0==1"

# WHY-fma-definition: example + one idea per sentence
e=E('WHY-fma-definition')
e['steps']=[
 "Definition: one newton is the force that gives 1 kg an acceleration of 1 m s⁻². Mass is also defined by comparison. If the same force gives an object half the acceleration it gives 1 kg, that object has mass 2 kg.",
 "Experiment: forces measured this way add as vectors. Two identical springs, stretched the same amount and pulling together, give twice the acceleration of one. The same holds for every object.",
 "The useful content: the resultant of all the forces fixes the acceleration. Forces also come from identifiable sources, such as weight, tension and contact. That is what makes problems solvable."]
e['example']={"question":"A force gives a 1 kg trolley an acceleration of 1 m s⁻². The same force acts on a second trolley, which accelerates at 0.5 m s⁻². Then two such forces pull the second trolley together.",
 "lines":["By the definition of the newton, the force is 1 N.",
  "The second trolley gets half the acceleration of the 1 kg trolley under the same force. By the definition of mass, its mass is 2 kg. (Check: 1 ÷ 2 = 0.5.)",
  "Two 1 N forces together: experiment shows the trolley accelerates at 1 m s⁻². That is the fact that forces add: 2 N on 2 kg gives 2 ÷ 2 = 1.",
  "The first two lines are definitions. Only the third line is a fact about the world."],
 "answer":"Mass 2 kg (by definition); acceleration 1 m s⁻² under two forces (by experiment)."}
e['chk']="assert sp.Rational(1,2)==0.5 and sp.Rational(1,2)*1==sp.Rational(1,2) and sp.Rational(2,2)==1 and 1+1==2"

# IDEA-prob-axioms
e=E('IDEA-prob-axioms')
e['statement']="From the three starting rules (every probability is at least 0; the probability that some outcome happens is 1; probabilities of events that cannot happen together add) come: P(not A) = 1 − P(A), the addition rule, the probabilities in a table adding to 1, and the fact that no probability is above 1."

for name,d in files.items():
    open(D+name,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
print('plain ok')
