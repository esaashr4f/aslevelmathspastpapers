"""Build data/writing-guide.json: the 'Show that, proofs, explanations' page as one ordered guide.
It follows on from the How marks work guide (data/marks-guide.json) and uses only words explained there
or earlier on this page. Worked examples, layouts, frames and wrong ideas are taken from
data/marks-method.json, with the repeated in-line definitions removed. No analogies (docs/plain-writing.md)."""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
mm = json.load(open(os.path.join(ROOT, 'data', 'marks-method.json')))

# sentences that re-define a word already explained in How marks work, or earlier on this page
DEF = re.compile(r"^(The arrow [⇒⇔]|s\.f\. means|d\.p\. means|Exact means|The spec \(specification\)|d²y/dx² is the second|dy/dx is the derivative|"
                 r"The significance level is a probability cut-off|H₀ \(the null|H₁ \(the alternative|The Large Data Set \(LDS\) is|The suvat equations|They hold only when|"
                 r"The symbol Σ|The interquartile range \(IQR\) is|N2L is Newton|cao means|BC means|DR is short|Every step must then|In mark codes|M marks are method|"
                 r"A marks are accuracy|E marks are explanation|B marks are independent|FT \(follow-through\)|A dep \(dependent\)|AG means|P1 means|The general instructions|"
                 r"X ~ B\(n, p\) means|'In context' means|isw means|soi means|awrt means|The specimen is)")
def clean(s):
    if not isinstance(s, str):
        return s
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9\'‘“HXdsN])', s)
    out = ' '.join(p for p in parts if not DEF.match(p.strip()))
    out = re.sub(r'\s*cao means correct answer only: no other value or form earns the mark\.?', '', out).replace('N2L', 'F = ma')
    return out.strip() or s

def lines(ls):
    return [{'text': clean(l.get('write') or l.get('line') or l.get('text') or ''), 'mark': '' if l.get('mark') in (None, '-') else l['mark'], 'why': clean(l.get('why', ''))} for l in ls]

st = mm['show_that']
WE = {w['kind'].split(' (')[0]: w for w in st['worked_examples']}
def pair(kind, title):
    w = WE[kind]
    return {'title': title, 'question': clean(w['question']).replace('Original. ', ''),
            'loses': {'lines': lines(w['loses']['lines']), 'score': w['loses']['score']},
            'full': {'lines': lines(w['scores']['lines']), 'score': w['scores']['score']}}

pf = mm['proof']
STR = {s['id']: s for s in pf['structures']}
def layout(sid, title, when):
    s = STR[sid]
    return {'title': title, 'paras': [when], 'question': clean(s['layout']['question']).replace('Original. ', ''), 'lines': lines(s['layout']['lines'])}

ex = mm['explain']
SUB = {s['id']: s for s in ex['subtypes']}
def frame(sid, title):
    s = SUB[sid]
    return {'title': title, 'paras': ['**Sentence to fill in:** ' + clean(s['frame']), '**Example question:** ' + clean(s['model']['question']).replace('Original. ', ''), '**Full-mark answer:** ' + clean(s['model']['answer'])]}

inc = mm['incomplete']
mis = mm['misconceptions']['items']
AREA_ORDER = ['algebra', 'proof', 'coordinate geometry', 'trigonometry', 'logarithms', 'calculus', 'graphs', 'vectors', 'presentation',
              'statistics', 'statistics (LDS)', 'probability', 'hypothesis testing', 'mechanics', 'modelling']
assert set(m['area'] for m in mis) <= set(AREA_ORDER)
AREA_NAME = {'statistics (LDS)': 'Large Data Set', 'presentation': 'Accuracy and exact values'}
eoc = mm['end_of_part_check']

doc = {
 'title': 'Show that, proofs, explanations',
 'intro': 'Some parts are marked almost entirely on what you write rather than on a final number: “show that” parts, proofs, and parts that ask you to explain in words. This page shows how to write each kind so every mark is visible. Read [How marks work](#exam-marks) first; this page uses the words explained there (M, A, B and E marks, DR, follow-through).',
 'sections': [
  {'id': 'show-that', 'title': '“Show that”: the answer is printed for you',
   'body': [
    'A “show that” part prints the answer in the question, for example “Show that x = 3”. Everyone can see that answer, so writing it down proves nothing. **All the marks are for the steps that lead to it.** Mark schemes label the last mark of such a part **AG**, for “answer given”. Parts that say “prove that … ≡ …” or “verify” work the same way.',
    'The rule that decides the last mark: **write the line just before the printed answer, then the printed answer exactly as it appears, then “as required”.**',
    'To check you have the line before, cover the printed answer with your hand and look at your last line. Could a reader get from it to the printed answer in one obvious move (collecting like terms, cancelling a common factor, multiplying through by a number)? If not, a line is missing. Missing this line cost marks in 25 real exam parts across 14 papers.',
    'The most common show-that turns a trig equation into a quadratic. Here it is written two ways:',
   ],
   'pairs': [pair('trig equation to a quadratic', 'Trig equation to a quadratic')],
   'try': {'question': clean(st['reasoning_problem']['question']), 'answer': clean(st['reasoning_problem']['answer'])}},

  {'id': 'show-that-rules', 'title': 'The rules for a show-that',
   'list': [
    '**Work forwards.** Start from the left-hand side of the question, or from the facts given, and work towards the printed result. Starting from the result and reaching something true proves nothing unless every step can be reversed.',
    '**Write each identity or law as you use it**, for example tan x = sin x / cos x, or 2 log₂x = log₂x². These lines usually carry the M and B marks.',
    '**Never change a sign or drop a term to make your line match.** If it does not match, there is a mistake earlier: find it.',
    '**When you multiply or divide an inequality by a negative number, write that you are reversing it**, for example “(divide by −4, reverse the inequality)”.',
    '**For a factor or a root shown by substituting**: write the substitution with every term visible, the arithmetic, “= 0”, and the conclusion sentence.',
    '**If a quadratic gives the printed value, show both roots** and reject the other one with a reason in words.',
    '**If you verify** (put the printed answer back into the question) instead of deriving it, check every condition in the question and say that they all hold.',
    '**Keep exact values throughout.** A calculator decimal does not show that two exact quantities are equal.',
    '**Under DR, also write the middle step the scheme names**, such as the line where you multiply by the conjugate, or split a power.',
    '**If you cannot finish a show-that, still use the printed result in the later parts.** The later parts are marked using the printed value, so you lose only the show-that marks.',
   ]},

  {'id': 'show-that-examples', 'title': 'Show-that examples, topic by topic',
   'body': ['Each example shows an answer that loses marks next to one that gets them all. Open the ones for topics you are working on.'],
   'pairs': [
    pair('algebraic', 'Algebra: where a line meets a curve'),
    pair('numerical', 'Triangles: an angle by the cosine rule'),
    pair('DR show-that', 'Surds, with detailed reasoning'),
    pair('logarithms with a root to reject', 'Logarithms, with a root to reject'),
    pair('factor theorem', 'The factor theorem'),
    pair('inequality from a discriminant', 'An inequality from the discriminant'),
    pair('calculus: show a constant', 'Calculus: find a constant'),
    pair('trig identity', 'A trig identity'),
    pair('probability', 'Probability'),
    pair('mechanics', 'Mechanics: connected particles'),
    pair('verify', 'Verify a root'),
   ]},

  {'id': 'proof', 'title': 'Proof',
   'body': [
    'A **proof** is a written argument that shows a statement is true in every case it covers, not only in the cases you tried. Each line must follow from a definition (an agreed meaning, such as “an even number is 2n for a whole number n”), a result already known, or an earlier line.',
    'Checking examples can never prove a statement about all numbers, because there are always numbers you have not checked. But one example where the statement fails is enough to disprove it.',
    'The marks in a proof are for five things, in order: the general set-up, the algebra, the form that shows the claim, the reason that form proves it, and a conclusion sentence. The E mark for the conclusion usually depends on all the marks before it, so a missing link loses the end mark too.',
    'At AS level there are three kinds of proof, plus two common set-ups. Each layout below shows the mark on each line:',
   ],
   'folds': [
    layout('deduction', 'Proof by deduction', 'Use when the claim is about all integers (or all numbers). Start from general forms, such as 2n + 1 for any odd number, and use algebra.'),
    layout('exhaustion', 'Proof by exhaustion', 'Use when every possibility can be split into a short list of cases, such as even and odd. Prove the claim in each case.'),
    layout('counter-example', 'Disproof by counter-example', 'Use when asked to show a statement is false. One case, the calculation showing it fails, and “so the statement is false”.'),
    layout('identity', 'Proving an identity (≡)', 'Start from one side, usually the more complicated, and change it step by step into the other side. Do not work on both sides at once.'),
    layout('inequality', 'Proving an inequality', 'Start from something known to be true, such as “a square is never negative”, and work forwards.'),
   ],
   'after': ['**Before you leave a proof, check:**'],
   'list2': [clean(x) for x in pf['pre_submit_checklist']],
   'try': {'question': clean(pf['reasoning_problem']['question']), 'answer': clean(pf['reasoning_problem']['answer'])}},

  {'id': 'explain', 'title': 'Explain, interpret, comment',
   'body': [
    'Some parts ask for words, not a number: “Explain why…”, “Interpret…”, “Comment on…”. To **interpret** a result means to say what it means in the real situation of the question. Answering **in context** means using that situation’s own words (the people, cars or days it describes), not just x or “the data”.',
    'These marks are B or E marks, and each one is for one specific idea named in the mark scheme. **A vague sentence that would fit any question scores nothing, even if it is true.**',
    'How to write one:',
   ],
   'list': [clean(m['do']) for m in ex['method']],
   'after': ['Most explanation questions are one of a few kinds. Each has a sentence you can fill in:'],
   'folds': [
    frame('binomial-conditions', 'Why a binomial model does or does not fit'),
    frame('state-model-or-hypotheses', 'Stating the distribution or the hypotheses'),
    frame('data-claims', 'Using data to support or oppose a claim'),
    frame('number-vs-proportion', 'Number or proportion?'),
    frame('data-assumptions-and-limitations', 'Assumptions and limits of the Large Data Set'),
    frame('sampling', 'Why a sample may be biased'),
    frame('correlation-and-scatter', 'Correlation and cause'),
    frame('measures-and-diagrams', 'Choosing an average or a diagram'),
    frame('interpret-model-or-result', 'What a number in a model means'),
    frame('evaluate-or-refine-model', 'Criticising or improving a model'),
    frame('mathematical-justification', 'Explaining with a mathematical fact'),
    frame('describe-transformation', 'Describing a transformation of a graph'),
   ],
   'try': {'question': clean(ex['reasoning_problem']['question']), 'answer': clean(ex['reasoning_problem']['answer'])}},

  {'id': 'incomplete', 'title': 'Incomplete answers: the work is right but marks are lost',
   'body': [
    'An incomplete answer stops early, or leaves out a line the mark scheme needs, even though everything written is correct. It costs more than it looks, for two reasons: the last mark of a part is usually for the final answer or conclusion, and dependent marks are lost when the mark they depend on is missing. The examiners’ reports name this as the cause of lost marks in 58 real parts. What gets left out, and how to stop it:',
   ],
   'table': {'head': ['What gets left out', 'How to stop it'],
             'rows': [[g['title'], clean(g['prevention'][0]) + (' ' + clean(g['prevention'][1]) if len(g['prevention']) > 1 else '')] for g in inc['groups']]}},

  {'id': 'check', 'title': 'The check before you leave any part',
   'body': ['Seven questions to ask yourself in about a minute, before moving on from each part:'],
   'list': [re.sub(r'^\d+\.\s*', '', clean(x)) for x in eoc['sixty_second_version']],
   'after': ['Some kinds of part need extra checks:'],
   'table': {'head': ['Kind of part', 'Also check'],
             'rows': [[k[0].upper() + k[1:], ' '.join(clean(x['check'] if isinstance(x, dict) else x) for x in v)] for k, v in eoc['per_type'].items()]}},

  {'id': 'wrong-ideas', 'title': 'Wrong ideas the examiners keep seeing',
   'body': [f'The examiners’ reports, written after each exam, name {len(mis)} wrong ideas that real students used with confidence. Each one is listed with the correct idea, by topic. Open the topics you are revising.'],
   'folds': [{'title': AREA_NAME.get(a, a[0].upper() + a[1:]) + f' ({sum(1 for m in mis if m["area"] == a)})',
              'table': {'head': ['Wrong idea', 'What is actually true'], 'rows': [[clean(m['wrong_idea']), clean(m['correct_idea'])] for m in mis if m['area'] == a]}}
             for a in AREA_ORDER if any(m['area'] == a for m in mis)]},

  {'id': 'next', 'title': 'Where to go next',
   'body': [
    '[How marks work](#exam-marks): the four kinds of mark and how to set out working, if you have not read it yet.',
    '[Near misses](#exam-nearmiss): the full checklist of how marks were lost on questions students could do.',
    '[Wording drill](#learn-wording): practise the exact sentences for hypotheses, conclusions and model criticisms.',
   ]},
 ],
}
assert len(eoc['sixty_second_version']) == 7
out = os.path.join(ROOT, 'data', 'writing-guide.json')
json.dump(doc, open(out, 'w'), indent=1, ensure_ascii=False)
open(out, 'a').write('\n')
print('wrote', out, len(doc['sections']), 'sections')
