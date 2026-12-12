"""Build data/grade-route.json: the shortest route to a B, then to an A, written for someone who knows nothing yet.
Every number is computed here from grade-boundaries/h230.json, analysis/p*-*.json and data/templates.json.
Written plainly: what each thing actually is, no analogies (docs/plain-writing.md)."""
import json, glob, os, collections
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
J = lambda *a: json.load(open(os.path.join(ROOT, *a)))
gb = J('grade-boundaries', 'h230.json')['sessions']
TPL = {t['id']: t for t in J('data', 'templates.json')['templates']}

# ---- real-paper parts (the 9 sat sessions; the specimen was never sat) ----
parts = [p for f in sorted(glob.glob(os.path.join(ROOT, 'analysis', 'p[12]-*.json'))) if 'specimen' not in f for p in json.load(open(f))['parts']]
TOT = sum(p['marks'] for p in parts)
diff = collections.Counter()
for p in parts:
    diff[p['difficulty']] += p['marks']
easy, med, hard = (round(100 * diff[k] / TOT) for k in (1, 2, 3))
em = round(150 * (diff[1] + diff[2]) / TOT)
assert (easy, med, hard) == (30, 45, 25), (easy, med, hard)
B = {k: v['overall'][1] for k, v in gb.items()}
A = {k: v['overall'][0] for k, v in gb.items()}
assert max(A.values()) < em, (max(A.values()), em)
B_AIM, A_AIM = 105, 118
assert B_AIM >= max(B.values()) + 9 and A_AIM >= max(A.values()) + 9

area = collections.Counter()
for p in parts:
    area[p['spec'][0][:4]] += p['marks']
per = {k: round(150 * v / TOT) for k, v in area.items()}

def tstep(tid, plain):
    t = TPL[tid]
    return {'id': 't-' + tid, 'go': 'exam-templates-' + tid, 't': plain, 'marks': t['stats']['marks'], 'kind': 'template'}

def step(sid, go, text, kind='read'):
    return {'id': sid, 'go': go, 't': text, 'kind': kind}

recent = ['jun2023', 'jun2024', 'jun2025', 'jun2026']
LBL = {'jun2023': 'June 2023', 'jun2024': 'June 2024', 'jun2025': 'June 2025', 'jun2026': 'June 2026'}

AREAS = [  # (spec section, plain name, what it actually is)
    ('1.02', 'Algebra', 'Rearranging and solving equations and inequalities, quadratics, polynomials, and what graphs of functions look like. Every other topic uses it.'),
    ('3.02', 'Kinematics', 'Describing motion: position, velocity (speed with a direction) and acceleration (how fast velocity changes), with formulas and graphs.'),
    ('1.05', 'Trigonometry', 'sin, cos and tan: sides and angles of triangles, their graphs, and solving equations such as sin x = 0.4.'),
    ('1.07', 'Differentiation', 'Finding the gradient (steepness) of a curve at any point, and using it to find highest and lowest points.'),
    ('2.02', 'Data and the Large Data Set', 'Reading charts, averages and spread, and questions about the census data set you are expected to have studied.'),
    ('1.08', 'Integration', 'The reverse of differentiation; used to find the area under a curve.'),
    ('1.06', 'Exponentials and logarithms', 'Quantities that grow or decay by the same factor each step (eˣ), and logs, which undo them.'),
    ('1.03', 'Coordinate geometry', 'Straight lines and circles described by equations in x and y.'),
    ('3.03', 'Forces and Newton’s laws', 'Force = mass × acceleration, applied to objects, strings, pulleys and lifts.'),
    ('2.05', 'Hypothesis testing', 'Deciding from a sample whether a claimed probability is believable, using the binomial distribution.'),
    ('1.10', 'Vectors', 'Quantities with a size and a direction, written in i, j or column form.'),
    ('2.04', 'Binomial distribution', 'The probability of getting r successes in n independent tries with the same chance each time.'),
    ('1.04', 'Binomial expansion', 'Multiplying out (a + b)ⁿ quickly using a formula.'),
    ('1.01', 'Proof', 'Showing a statement is always true, or finding one example where it is false.'),
    ('2.03', 'Probability', 'Venn diagrams, two-way tables and combining probabilities of events.'),
    ('2.01', 'Sampling', 'How a sample is chosen from a population, and why the method matters.'),
]
assert {a[0] for a in AREAS} | {'3.01'} >= set(per), set(per) - {a[0] for a in AREAS}

ROUTE_B = [
    tstep('complete-the-square', 'Quadratics: write x² + bx + c as (x + p)² + q to find the lowest point of the curve'),
    tstep('quadratic-inequality', 'Solve inequalities such as x² − 5x + 6 < 0 and write the answer as a set of x values'),
    tstep('discriminant-roots', 'Use b² − 4ac to say how many solutions a quadratic has'),
    tstep('cubic-factor-theorem', 'Factor theorem: if f(a) = 0 then (x − a) is a factor; use it to factorise a cubic'),
    tstep('indices-surds', 'Powers and roots: simplify expressions such as 8^(2/3) and (3 + √2)/(1 − √2)'),
    tstep('graph-transformations', 'How y = f(x + a), y = f(x) + a and y = af(x) move or stretch a graph'),
    tstep('coord-geometry-lines', 'Straight lines: gradient, midpoint, distance and perpendicular lines'),
    tstep('circle-centre-radius', 'Circles: read the centre and radius from the equation'),
    tstep('differentiate-powers', 'Differentiate sums of powers of x (the basic rule: xⁿ becomes nxⁿ⁻¹)'),
    tstep('tangent-normal-curve', 'Find the equation of the tangent or normal line to a curve at a point'),
    tstep('stationary-points-nature', 'Find where a curve is flat (gradient 0) and whether that point is a maximum or minimum'),
    tstep('integrate-powers', 'Integrate sums of powers of x (xⁿ becomes xⁿ⁺¹/(n + 1), plus a constant)'),
    tstep('triangle-trig-rules', 'Sine rule, cosine rule and area = ½ab sin C for any triangle'),
    tstep('trig-equation-basic', 'Solve trig equations such as tan x = 2 for every answer in a given range'),
    tstep('log-laws-equation', 'Solve equations using the laws of logarithms'),
    tstep('exponential-equation', 'Solve equations such as 3ˣ = 20 by taking logs'),
    tstep('exponential-model-context', 'Growth and decay models: find the constants, then answer questions about the situation'),
    tstep('suvat-constant-acceleration', 'Motion with constant acceleration: the five suvat formulas'),
    tstep('vt-graph-journey', 'Velocity–time graphs: gradient is acceleration, area is distance'),
    tstep('kinematics-calculus', 'Motion when acceleration changes: differentiate and integrate velocity'),
    tstep('vector-forces-equilibrium-n2l', 'Forces written as vectors: add them, then use F = ma'),
    tstep('connected-particles-pulley', 'Two objects joined by a string over a pulley: find the acceleration and the tension'),
    tstep('ht-binomial-test', 'The binomial hypothesis test: decide whether a claimed probability is believable'),
    tstep('binomial-model-validity', 'When the binomial model applies, stated in the context of the question'),
    tstep('summary-statistics', 'Mean, median, standard deviation and interquartile range, and what they tell you'),
    tstep('scatter-correlation', 'Scatter diagrams: describe the correlation in context'),
    tstep('lds-table-claims', 'Large Data Set questions: read a table and test a claim against it'),
]
ROUTE_A = [
    tstep('vectors-coordinates', 'Vectors with coordinates: magnitude, direction, parallel and collinear points'),
    tstep('binomial-expansion', 'Binomial expansion: find a term or coefficient of (a + bx)ⁿ'),
    tstep('venn-two-way-conditional', 'Venn diagrams and two-way tables, including conditional probability'),
    tstep('sampling-methods', 'Sampling methods and why a sample can be biased'),
    tstep('proof-deduction-algebraic', 'Algebraic proof, including checking every case'),
    tstep('disproof-counterexample', 'Disprove a statement with one counter-example'),
    tstep('first-principles', 'Differentiation from first principles (the definition of the gradient)'),
    tstep('histogram', 'Histograms: frequency density = frequency ÷ class width'),
    tstep('area-under-curve', 'Area between a curve and the x-axis, including parts below the axis'),
    tstep('trig-identity-quadratic', 'Use sin²x + cos²x = 1 to turn a trig equation into a quadratic'),
    tstep('trig-multiple-angle', 'Trig equations with 2x or 3x inside, in a given range'),
    tstep('polynomial-in-disguise', 'Equations that become quadratics after a substitution such as u = eˣ'),
    tstep('line-meets-curve-discriminant', 'A line touching a curve: substitute, then use the discriminant'),
    tstep('integral-condition-find-unknown', 'An area or integral is given: find the unknown limit or constant'),
    tstep('curve-from-gradient', 'Find a curve’s equation from its gradient and one point on it'),
    tstep('circle-tangent-geometry', 'Circle geometry: the radius meets a tangent at a right angle'),
    tstep('string-breaks-then-suvat', 'After a string breaks or an object hits the floor: start a new motion stage'),
    tstep('two-bodies-meet-overtake', 'Two moving objects: when do they meet or overtake?'),
]
rb = sum(s['marks'] for s in ROUTE_B)
ra = sum(s['marks'] for s in ROUTE_A)

doc = {
 'title': 'The B-then-A route',
 'intro': 'The shortest route to a B, and then to an A, if you are starting from nothing and have little time. It is ordered by how many marks each step is worth in the real exams, not by how the textbook is ordered. Every step links to a page in this course.',
 'note': 'Ticks on this page are kept separately from the main study plan.',
 'sections': [
  {'id': 'what', 'title': 'What you are aiming at',
   'body': [
    'AS Level Maths (OCR H230) is two written exams. Paper 1 is pure maths and statistics. Paper 2 is pure maths and mechanics. Each paper lasts **90 minutes** and is worth **75 marks**. Your grade comes from your **total out of 150**, so a weak paper can be made up for by a strong one.',
    'A **grade boundary** is the lowest total that earned a grade in that year. The exam board sets the boundaries after marking, from how hard the papers turned out to be, so they change every year. The last four years:',
   ],
   'table': {'head': ['Year', 'B needed (out of 150)', 'A needed (out of 150)'],
             'rows': [[LBL[k], f'{B[k]} ({round(100 * B[k] / 150)}%)', f'{A[k]} ({round(100 * A[k] / 150)}%)'] for k in recent]},
   'after': [
    f'**Aim for {B_AIM} out of 150 ({round(100 * B_AIM / 150)}%) for a B and {A_AIM} ({round(100 * A_AIM / 150)}%) for an A.** These are about 10 marks above the highest recent boundaries. The extra 10 is there because the boundary for your year is not known until after you sit it, and because on the day you will lose a few marks to slips you did not plan for.',
    'See every year’s boundaries on the [Grade boundaries](#ref-bounds) page.',
   ]},
  {'id': 'why', 'title': 'Why a B and an A do not need the hardest questions',
   'body': [
    f'Every question part in the 9 real exams in this course was labelled by difficulty. **Easy** means one standard method used directly. **Medium** means a standard method, but you have to choose it yourself or join two methods together. **Hard** means an unfamiliar set-up, several steps and little guidance.',
    f'Of all the marks: **{easy}% were easy, {med}% medium and {hard}% hard.** Easy plus medium is {easy + med}%, about **{em} out of 150**. That is more than every A boundary so far (the highest was {max(A.values())}).',
    f'So a **B** means getting nearly all of the easy marks and most of the medium marks. An **A** means getting nearly all of the easy and medium marks, plus some of the first marks on the hard questions. This route follows exactly that order.',
   ]},
  {'id': 'marks', 'title': 'How a question is marked',
   'body': [
    'Each mark in the mark scheme has a letter. An **M** mark (method) is given for using a correct method, even if you then make an arithmetic mistake. An **A** mark (accuracy) is given for a correct answer, but only if it came from a correct method. A **B** mark is given for a correct fact or value on its own, whatever the method.',
    'This has two consequences. First, **write every step**: a wrong final answer with the method visible still earns the M marks, while a wrong answer with no working earns nothing. Second, a correct answer with no working can also earn nothing when the question says “show that” or “show detailed reasoning”, because those marks are for the working itself.',
    'Read [How marks work and setting out working](#exam-marks) once before you start any topic; everything below assumes it.',
   ]},
  {'id': 'where', 'title': 'Where the marks are',
   'body': ['Average marks per year (out of 150) for each topic, across the 9 real exams. The top four topics are almost half the exam, and algebra alone is more than a sixth.'],
   'table': {'head': ['Topic', 'Marks out of 150', 'What it actually is'],
             'rows': [[n, str(per.get(c, 0)), w] for c, n, w in AREAS]},
   'after': []},
  {'id': 'stage-0', 'title': 'Step 1: before any topic',
   'body': ['These are short and come first because every later step depends on them: the GCSE facts the AS course assumes, how marks are given, the exact wording examiners want, and how to use your calculator’s statistics functions.'],
   'steps': [
    step('r-start', 'start', 'Read Start here: what the exam is, the words and the symbols'),
    step('r-gcse', 'learn-gaps-gcse', 'Check the GCSE facts the course assumes; relearn any you do not know', 'gap'),
    step('r-marks', 'exam-marks', 'How marks work and setting out working'),
    step('r-calc', 'learn-calc', 'Set up your calculator, including the binomial functions'),
    step('r-wording', 'learn-wording', 'Wording drill: the exact sentences for hypotheses, conclusions and model criticisms', 'drill'),
   ]},
  {'id': 'stage-b', 'title': 'Step 2: the route to a B',
   'body': [
    f'These are the routine versions of the biggest topics. Each link opens one question set-up that the exam repeats, with how to recognise it, the method, the order the marks come in, the usual mistakes, and every real past question of that kind. Together they were worth **{rb} marks** across the past papers in this course.',
    'For each one: read the method, then do its past questions with the mark scheme hidden, then mark yourself against the mark scheme. Move on when you can do them without looking. Do them in this order: algebra comes first because every later topic uses it.',
   ],
   'steps': ROUTE_B + [
    step('r-mock-c1', 'prac-mock-p1-claude', 'Sit Claude Paper 1 under exam timing (90 minutes), then mark it strictly', 'mock'),
    step('r-mock-c2', 'prac-mock-p2-claude', 'Sit Claude Paper 2 under exam timing, then mark it strictly', 'mock'),
   ],
   'after': [f'**Check:** add your two scores. If the total is {B_AIM} or more out of 150, you are at a B. If not, look at which questions lost marks, go back to the matching steps above, and redo those questions before moving on.']},
  {'id': 'stage-a', 'title': 'Step 3: from a B to an A',
   'body': [
    'First the smaller topics you have not touched yet (each is only a few marks a year, but they are quick to learn), then the harder set-ups that the exam repeats. These were worth **' + str(ra) + ' marks** across the past papers.',
    'On a hard question you cannot finish, still write the first step: the equation you would solve, the formula with the numbers put in, or the diagram with the forces marked. The first M mark is usually for exactly that, and it is the cheapest mark on the paper.',
   ],
   'steps': ROUTE_A + [
    step('r-nearmiss', 'exam-nearmiss', 'Near misses: the checklist of how marks are lost on questions you could do'),
    step('r-mock-a1', 'prac-mock-p1-combo-a', 'Sit Combination Paper A, Paper 1, timed; before each question write one line saying what method you will use', 'mock'),
    step('r-mock-a2', 'prac-mock-p2-combo-a', 'Sit Combination Paper A, Paper 2, timed, the same way', 'mock'),
    step('r-mock-j1', 'prac-mock-p1-jun2025', 'Final check: June 2025 Paper 1, the real exam, timed. Keep it unseen until now', 'mock'),
    step('r-mock-j2', 'prac-mock-p2-jun2025', 'Final check: June 2025 Paper 2, timed', 'mock'),
   ],
   'after': [f'**Check:** June 2025 had the second-highest boundaries so far (A = {A["jun2025"]}). A total of {A_AIM} or more on that pair, first attempt, is a safe A.']},
  {'id': 'short', 'title': 'If you have very little time',
   'body': [
    'Do Step 1 and Step 2 in order and do not skip the algebra steps. Then do the two Claude Papers. That is the B.',
    'For the A, do the Step 3 topics in the order listed and skip the two Combination Papers if you must, but still sit the June 2025 pair at the end, because it is the only real check of where you are.',
    'Leave the Supplement and Supplement 2 practice papers for topics where you keep losing marks. They cover everything, including parts of the specification that have never been examined, so they are for confidence, not for the fastest grade.',
   ]},
  {'id': 'day', 'title': 'In the exam',
   'body': [
    '75 marks in 90 minutes is **1.2 minutes per mark**. A 5-mark part should take about 6 minutes. If you have spent twice that and are stuck, write down what you have, leave a gap, move on, and come back at the end.',
    'Answer to the accuracy asked; if none is given, use 3 significant figures. Give exact answers (such as √3 or ln 2) when the question says “exact”. Always state the units and, in statistics and mechanics, answer in the context of the question.',
   ]},
 ],
}
for s in doc['sections']:
    for st in s.get('steps', []):
        assert st['go'], st
ids = [st['id'] for s in doc['sections'] for st in s.get('steps', [])]
assert len(ids) == len(set(ids))
out = os.path.join(ROOT, 'data', 'grade-route.json')
json.dump(doc, open(out, 'w'), indent=1, ensure_ascii=False)
open(out, 'a').write('\n')
print('wrote', out, len(ids), 'steps; B route', rb, 'marks; A route', ra, 'marks; easy+medium', em, '/150')
