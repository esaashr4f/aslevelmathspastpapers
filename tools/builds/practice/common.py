"""Shared helpers for building data/practice.json.

A question is built from parts; each part is a list of mark items.
Mark item:  (code, point, guidance, worked_line)
Setup line: ("-", worked_line)          -> worked line that earns no mark
The scheme, worked solution and marks are all generated from the same items,
so marks in the scheme, the worked lines and the part totals always agree.
"""
import re, json, math
from fractions import Fraction as F

R = '/home/user/aslevelmathspastpapers/'
TEMPLATES = {t['id']: t for t in json.load(open(R + 'data/templates.json'))['templates']}

def _old_counts():
    c = {}
    for f in ('data/oldspec-pure.json', 'data/oldspec-applied.json'):
        for k, v in json.load(open(R + f))['by_template'].items():
            c[k] = c.get(k, 0) + v['count']
    return c
OLD = _old_counts()

def code_marks(code):
    m = re.match(r'^d?([MABE])(\d)', code)
    assert m, code
    return int(m.group(2))

def part(label, text, answer, items):
    return dict(label=label, text=text, answer=answer, items=items)

def q(template, level, difficulty, paper, stem, parts, why, target):
    assert template in TEMPLATES, template
    assert level in ('graded', 'exam') and difficulty in (1, 2, 3) and paper in ('P1', 'P2')
    out_parts, scheme, answers, worked = [], [], {}, {}
    total = 0
    for p in parts:
        pm = 0
        lines = []
        for it in p['items']:
            if it[0] == '-':
                lines.append('[no mark] ' + it[1])
                continue
            code, point, guid, wline = it
            pm += code_marks(code)
            scheme.append({'part': p['label'], 'code': code, 'point': point, 'guidance': guid})
            lines.append(f'[{code}] ' + wline)
        assert pm > 0, (stem[:40], p['label'])
        out_parts.append({'label': p['label'], 'text': p['text'], 'marks': pm})
        answers[p['label']] = p['answer']
        worked[p['label']] = lines
        total += pm
    st = TEMPLATES[template]['stats']
    evidence = (f"[{template}: {st['parts']} real H230 part(s) in {st['n_sessions']} session(s); "
                f"{OLD.get(template, 0)} old-spec practice item(s)"
                + (f"; poor-performance rate {st['poor_rate']}" if st.get('poor_rate') is not None else '')
                + "] ")
    return {'template': template, 'level': level, 'difficulty': difficulty, 'paper': paper,
            'marks': total, 'stem': stem, 'parts': out_parts, 'scheme': scheme,
            'answers': answers, 'worked': worked, 'why': evidence + why, 'target': target}

def sf(x, n=3):
    """Round to n significant figures and return a string (as OCR would print it)."""
    if x == 0:
        return '0'
    v = float(f'{x:.{n}g}')
    d = n - int(math.floor(math.log10(abs(v)))) - 1
    return f'{v:.{max(d,0)}f}'

def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1, abs(b)), (a, b)
