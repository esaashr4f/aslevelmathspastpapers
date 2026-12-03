"""Section-wise first-use glossing for the exam-technique data files.

For each rendered section (page) the first glossable mention of a term gets a plain
definition sentence appended after the sentence that contains it. Terms that first
appear in an opener ('defining' field) count as already explained.
"""
import json, re, sys

R = '/home/user/aslevelmathspastpapers/data/'

CODE = r'd?[MABE][0-9](?:ft|f|dep\*?|\*)?'
CLUSTER = re.compile(r'(?<![\w*/])' + CODE + r'(?:\s?' + CODE + r')*(?![\w(])')

LETTER = {
    'M': "M marks are method marks: given for a correct method applied to this question, even if the arithmetic then slips.",
    'A': "A marks are accuracy marks: given for a correct value, and only if the method mark it depends on was earned.",
    'B': "B marks are independent marks: given for a correct fact or result on its own.",
    'E': "E marks are explanation marks: given for a correct reason or conclusion written in words.",
}
DIGIT = "The digit after the letter counts marks, so M1 means one method mark given and M0 means it was not given."

TERMS = [  # (key, regex, gloss)
    ('dep', r'(?<![\w])(?:dep\*?|dM1)(?![\w])|\bdependent mark', "A dep (dependent) mark can only be given if the earlier mark it depends on, marked with a star *, was earned."),
    ('ft', r'(?<![\w])(?:ft|FT|A1ft|B1ft|A1f|A3f)(?![\w])|\bfollow[- ]through\b', "FT (follow-through) means a mark can still be given for correct work that uses your own wrong earlier answer."),
    ('cao', r'\bcao\b', "cao means correct answer only: no other value or form earns the mark."),
    ('cso', r'\bcso\b', "cso means correct solution only: the whole solution must be right, not only the final answer."),
    ('oe', r'\boe\b', "oe means or equivalent: any equivalent correct form also earns the mark."),
    ('isw', r'\bisw\b', "isw means ignore subsequent working: once a correct answer is written, extra work after it is not marked."),
    ('AG', r'\bAG\b', "AG means answer given: the result is printed in the question, so the marks are for complete working that reaches it."),
    ('soi', r'\bsoi\b', "soi means seen or implied: the mark is given if the step is written, or if a later correct line shows it was done."),
    ('www', r'\bwww\b', "www means without wrong working: a correct answer scores only if no wrong step led to it."),
    ('BC', r"\(BC\)|\bBC annotations|\bif BC\b|'BC'|\bBC\)|\bBC:", "BC means by calculator: the scheme accepts this value straight from a calculator."),
    ('SC', r'\bSC\b', "SC means special case: a reduced mark the scheme sets aside for one particular incomplete or different answer."),
    ('awrt', r'\bawrt\b', "awrt means answers which round to: any answer that rounds to the stated value earns the mark."),
    ('BOD', r'\bBOD\b', "BOD means benefit of the doubt: the examiner gives the mark when the work is unclear but could be right."),
    ('condone', r'\bcondon(?:e|es|ed|ing)\b', "To condone an error means to let it pass without taking the mark away."),
    ('DR', r'\bDR\b|detailed reasoning', "DR is short for the printed instruction 'In this question you must show detailed reasoning'. Every step must then be written, and an answer from a calculator alone can score 0."),
    ('AO', r'\bAO[123]?(?:\.\d[ab]?)?s?\b', "An AO (assessment objective) is the kind of skill a mark tests: AO1 is using standard methods, AO2 is reasoning and communicating, AO3 is problem solving and modelling."),
    ('sf', r'\bs\.f\.', "s.f. means significant figures, counted from the first non-zero digit, so 4.6458 to 3 s.f. is 4.65."),
    ('dp', r'\bd\.p\.', "d.p. means decimal places: the digits after the decimal point."),
    ('N2L', r'\bN2L\b', "N2L is Newton's second law: resultant force = mass × acceleration, written F = ma."),
    ('suvat', r'\bsuvat\b', "The suvat equations link displacement s, initial velocity u, final velocity v, acceleration a and time t. They hold only when the acceleration is constant."),
    ('H0', r'\bH(?:₀|0)(?![\d])', "H₀ (the null hypothesis) is the claim the test assumes true unless the data give strong evidence against it."),
    ('H1', r'\bH(?:₁|1)(?![\d])', "H₁ (the alternative hypothesis) is the claim the test looks for evidence of."),
    ('binom', r'~\s?B\(|\bB\(\s*n\s*,\s*p', "X ~ B(n, p) means X has a binomial distribution: X counts the successes in n independent trials, each with the same probability p of success."),
    ('pval', r'\bp-values?\b', "A p-value is the probability, assuming H₀ is true, of a result at least as extreme as the one observed."),
    ('crit', r'\b(?:critical|rejection) regions?\b', "The critical region is the set of values of the test statistic that would lead you to reject H₀."),
    ('sig', r'\bsignificance level\b', "The significance level is a probability cut-off fixed before the test. A result less likely than this, if H₀ were true, counts as evidence against H₀."),
    ('implies', r'⇒', "The arrow ⇒ means 'implies': the statement after it follows from the one before."),
    ('iff', r'⇔', "The arrow ⇔ means each statement implies the other."),
    ('therefore', r'∴', "The sign ∴ means 'therefore'."),
    ('LDS', r'\bLDS\b|Large Data Set', "The Large Data Set (LDS) is a spreadsheet of real census numbers for every local council area in England and Wales, which some statistics questions use."),
    ('IQR', r'\bIQR\b|inter-?quartile range', "The interquartile range (IQR) is the upper quartile minus the lower quartile: the spread of the middle half of the data."),
    ('dydx', r'dy/dx', "dy/dx is the derivative of y with respect to x: a formula for the gradient of the curve at each value of x."),
    ('d2ydx2', r'd²y/dx²', "d²y/dx² is the second derivative: the derivative of dy/dx, which shows how the gradient is changing."),
    ('sigma', r'Σ', "The symbol Σ means 'the sum of'."),
    ('context', r'\bin context\b', "'In context' means in the words of the situation in the question (people, cars, days), not only in symbols."),
    ('exact', r'\bexact\b(?! same| words| wording| phrase| object| quantity| form asked)', "Exact means with no rounding, such as √7 or 2/3 rather than 2.65 or 0.667."),
    ('instr', r'\b(?:general )?instructions? [a-k]\b', "The general instructions are the lettered rules (a, b, c, …) printed at the front of every OCR mark scheme; all examiners must follow them."),
    ('spec', r'\bspec\b', "The spec (specification) is OCR's official document listing what the exam can test and what its command words mean."),
    ('paper', r'\bP[12] (?=June|November|specimen|Specimen)', "P1 means Paper 1 (pure maths and statistics) and P2 means Paper 2 (pure maths and mechanics)."),
    ('specimen', r'\bspecimen\b', "The specimen is the sample paper OCR published before the first real exam."),
    ('ER', r'\bER\b', "ER means examiners' report: the report written after marking that says what real students got right and wrong."),
]
TERMS = [(k, re.compile(rx), g) for k, rx, g in TERMS]

SESS = {'jun': 'June', 'nov': 'November'}

def fix_refs(s):
    # 'p2 nov2020 10(c)' -> 'P2 November 2020 Q10(c)'
    def rep(m):
        p, sess, q = m.group(1), m.group(2), m.group(3)
        if sess == 'specimen':
            name = 'specimen'
        else:
            name = SESS[sess[:3]] + ' ' + sess[3:]
        return f'P{p} {name}' + (f' Q{q}' if q else '')
    s = re.sub(r'\bp([12]) (specimen|(?:jun|nov)\d{4})(?: (\d+(?:\([a-z]+\))*(?:\([ivx]+\))?))?', rep, s)
    def ms(m):
        p, sess, kind = m.group(1), m.group(2), m.group(3)
        name = 'specimen' if sess.startswith('specimen') else SESS[sess[:3]] + ' ' + sess[3:]
        what = {'ms': 'mark scheme', 'er': "examiners' report", 'qp': 'question paper', 'qpms': 'paper and mark scheme'}[kind]
        return f'P{p} {name} {what}'
    s = re.sub(r'text/p([12])-(specimen|(?:jun|nov)\d{4})-(ms|er|qp|qpms)\.txt', ms, s)
    s = re.sub(r'text/spec\.txt', 'the OCR specification', s)
    return s

def sentence_end(s, i):
    j = i
    depth = 0
    while j < len(s):
        ch = s[j]
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth = max(0, depth - 1)
        elif ch in '.!?' and depth == 0 and (j + 1 == len(s) or s[j + 1] in ' \n'):
            pre = s[max(0, j - 4):j + 1]
            if not re.search(r'(?:e\.g|i\.e|etc|\bvs|\bQ|s\.f|d\.p)\.$', pre):
                return j + 1
        elif ch == '\n':
            return j
        j += 1
    return len(s)

def terms_in(s):
    """Return list of (pos, key, gloss) for every term occurrence."""
    out = []
    for m in CLUSTER.finditer(s):
        letters = set(re.findall(r'[MABE](?=[0-9])', m.group(0)))
        for L in [x for x in 'MABE' if x in letters]:
            out.append((m.start(), 'L' + L, LETTER[L]))
        out.append((m.start(), 'digit', DIGIT))
    for m in re.finditer(r'\b([MABE]) marks?\b', s):
        out.append((m.start(), 'L' + m.group(1), LETTER[m.group(1)]))
    for k, rx, g in TERMS:
        m = rx.search(s)
        if m:
            out.append((m.start(), k, g))
    return sorted(out, key=lambda x: x[0])

class Glosser:
    def __init__(self):
        self.seen = set()
        self.added = 0
    def define(self, s):
        for _, k, _ in terms_in(s):
            self.seen.add(k)
    def gloss(self, s):
        if not isinstance(s, str) or not s.strip():
            return s
        new = [(p, k, g) for p, k, g in terms_in(s) if k not in self.seen]
        if not new:
            return s
        # group by sentence end
        ins = {}
        for p, k, g in new:
            if k in self.seen:
                continue
            self.seen.add(k)
            if k == 'digit' and not any(x[1].startswith('L') for x in new) and False:
                continue
            e = sentence_end(s, p)
            ins.setdefault(e, []).append(g)
        for e in sorted(ins, reverse=True):
            txt = ' '.join(dict.fromkeys(ins[e]))
            sep = ' ' if e < len(s) and s[e:e + 1] != '\n' else ''
            if e >= len(s):
                tail = s.rstrip()
                end = '' if re.search(r'[.!?][)\'"]?$', tail) else '.'
                s = tail + end + ' ' + txt
            elif s[e:e + 1] == '\n':
                s = s[:e] + ('' if s[:e].rstrip().endswith(('.', '!', '?')) else '.') + ' ' + txt + s[e:]
            else:
                s = s[:e] + ' ' + txt + s[e:]
            self.added += 1
        return s

def walk_apply(o, fn, protect, path=()):
    """Apply fn to every string leaf in JSON order, skipping protected keys."""
    if isinstance(o, dict):
        for k in list(o.keys()):
            if k in protect:
                continue
            v = o[k]
            if isinstance(v, str):
                o[k] = fn(v)
            else:
                walk_apply(v, fn, protect, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                o[i] = fn(v)
            else:
                walk_apply(v, fn, protect, path + (i,))


def plainify(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r'\(e\.g\.,? ', '(for example ', s)
    s = re.sub(r'\(E\.g\.,? ', '(For example ', s)
    s = re.sub(r'(?<![\w.])e\.g\.,? ', 'for example ', s)
    s = re.sub(r'(?<![\w.])E\.g\.,? ', 'For example ', s)
    s = re.sub(r'(?<![\w.])i\.e\.,? ', 'that is, ', s)
    s = re.sub(r'(?<![\w.])cf\. ', 'compare ', s)
    s = re.sub(r'\biff\b', 'if and only if', s)
    s = re.sub(r'\bnot just\b', 'not only', s)
    s = re.sub(r'\b(many|most|some|Many|Most|Some|candidates|Candidates) just\b', r'\1 only', s)
    s = re.sub(r'^Just ', 'Only ', s)
    s = re.sub(r"\(e\.g\. just ", "(for example only ", s)
    s = re.sub(r'\bjust (\'|"|\d|x|the |a |an |one |its |stating|saying|quoting|writing|giving|describing|estimated|said|described|answered|wrote|gave|repeated|stated|quoted|listed|crossing|reading|checking)', r'only \1', s)
    s = re.sub(r"(?<!['\"])\b(clearly|obviously|simply|trivially) ", '', s)
    s = re.sub(r'\b(Clearly|Obviously|Simply|Trivially),? (\w)', lambda m: m.group(2).upper(), s)
    return s


def _wc(x):
    return sum(1 for tok in x.split() if re.search(r'[A-Za-z0-9]', tok))


def split_semis(s, limit=30):
    """Split over-long sentences at top-level '; ' (outside quotes and brackets)."""
    if not isinstance(s, str) or '; ' not in s:
        return s
    out = []
    depth = 0
    q = False
    buf = ''
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in '([{':
            depth += 1
        elif ch in ')]}':
            depth = max(0, depth - 1)
        elif ch == "'" and (i == 0 or not s[i - 1].isalpha()) :
            q = True
        elif ch == "'" and q and (i + 1 == len(s) or not s[i + 1].isalpha()):
            q = False
        if ch == ';' and depth == 0 and not q and s[i + 1:i + 2] == ' ':
            out.append(buf)
            buf = ''
            i += 2
            continue
        buf += ch
        i += 1
    out.append(buf)
    if len(out) == 1:
        return s
    # only split when the sentence containing semicolons is long
    if _wc(s) <= limit:
        return s
    res = out[0]
    for seg in out[1:]:
        m = re.match(r'([a-z]{2,})\b', seg)
        if m and m.group(1) not in ('cao', 'oe', 'isw', 'soi', 'www', 'awrt', 'ft', 'dep', 'ln', 'log', 'sin', 'cos', 'tan', 'lim'):
            seg = seg[0].upper() + seg[1:]
        res = res.rstrip() + ('' if res.rstrip().endswith(('.', '!', '?')) else '.') + ' ' + seg
    return res
