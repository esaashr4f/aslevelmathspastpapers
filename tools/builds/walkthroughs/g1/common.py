"""Shared helpers for the g1 walkthrough builders (P1 jun2018, jun2019, nov2020, nov2021, jun2022, jun2023).

Each builder defines parts with W(...) and calls build(slug, parts).
- marks and template come from analysis/ (template from analysis/templates-assign.json unless overridden);
- a line's skill defaults to the skill that analysis/skills-coverage.json maps to the marking point it earns;
- the part's skill list is the ordered union of the line skills plus any mapped skill not yet used.
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
MV = re.compile(r'(?:dM|M|A|B|E)(\d)')


def L(text, mark='', why='', skill=None):
    return {'text': text, 'mark': mark, 'why': why, 'skill': skill}


def W(q, recognise, plan, lines, answer, dont_lose, check, template='auto', extra_skills=()):
    return dict(q=q, recognise=recognise, plan=plan, lines=lines, answer=answer,
                dont_lose=dont_lose, check=check, template=template, extra_skills=list(extra_skills))


def _codes(mark):
    return [c for c in mark.split() if MV.search(c.replace('dep', ''))]


def build(slug, parts):
    an = json.load(open(os.path.join(ROOT, 'analysis', slug + '.json')))
    cov = json.load(open(os.path.join(ROOT, 'analysis', 'skills-coverage.json')))['mapping'].get(slug, {})
    ta = json.load(open(os.path.join(ROOT, 'analysis', 'templates-assign.json'))).get(slug, {})
    marks = {p['q']: p['marks'] for p in an['parts']}
    order = [p['q'] for p in an['parts']]
    got = [p['q'] for p in parts]
    assert got == order, (set(order) - set(got), set(got) - set(order))
    out = []
    for p in parts:
        q = p['q']
        rows = cov.get(q, [])
        ri = 0
        lines = []
        for ln in p['lines']:
            sk = ln['skill']
            codes = _codes(ln['mark'])
            if codes and sk is None and ri < len(rows):
                sk = rows[ri]['skills'][0]
            ri += len(codes)
            d = {'text': ln['text'], 'mark': ln['mark'], 'skill': sk, 'why': ln['why']}
            if not sk:
                d.pop('skill')
            lines.append(d)
        skills = []
        for ln in lines:
            if ln.get('skill') and ln['skill'] not in skills:
                skills.append(ln['skill'])
        for s in p['extra_skills']:
            if s not in skills:
                skills.append(s)
        for r in rows:
            for s in r['skills']:
                if s not in skills:
                    skills.append(s)
        tmpl = p['template']
        if tmpl == 'auto':
            tmpl = (ta.get(q) or {}).get('template')
        out.append({'q': q, 'marks': marks[q], 'skills': skills, 'recognise': p['recognise'],
                    'template': tmpl, 'plan': p['plan'], 'lines': lines, 'answer': p['answer'],
                    'dont_lose': p['dont_lose'], 'check': p['check']})
    path = os.path.join(ROOT, 'data', 'walkthroughs', slug + '.json')
    with open(path, 'w') as f:
        json.dump({'paper': slug, 'parts': out}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('wrote', path, len(out), 'parts')
