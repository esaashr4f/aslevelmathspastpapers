"""Shared builder for walkthrough group g2.
Each paper script defines PARTS (list of dicts) and calls build(slug, PARTS).
Part keys: q, recognise, plan, lines [(text, mark, why) or (text, mark, why, skill)], answer, dont_lose, check,
optional: skills_extra (list, placed first in the order given), template (override).
A line's skill defaults to the skill of the marking point it earns (walking the scheme's points in order)."""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
J = lambda p: json.load(open(os.path.join(ROOT, p)))
MV = re.compile(r'(?:dM|M|A|B|E)(\d)')
def val(code): return sum(int(m.group(1)) for m in MV.finditer(code.replace('dep', '')))

def build(slug, PARTS):
    an = {p['q']: p for p in J(f'analysis/{slug}.json')['parts']}
    cov = J('analysis/skills-coverage.json')['mapping'].get(slug, {})
    ta = J('analysis/templates-assign.json').get(slug, {})
    out = []
    for P in PARTS:
        q = P['q']; pts = cov.get(q, [])
        # expand marking points into unit marks with their skills
        units = []
        for r in pts:
            units += [r['skills']] * max(1, r.get('marks', 1))
        k = 0; lines = []; used = list(P.get('skills_extra', []))
        for t in P['lines']:
            text, mark, why = t[0], t[1], t[2]
            sk = t[3] if len(t) > 3 else None
            v = val(mark)
            if v and sk is None and k < len(units): sk = units[k][0]
            k += v
            d = {'text': text, 'mark': mark}
            if sk: d['skill'] = sk
            d['why'] = why
            lines.append(d)
            if sk and sk not in used: used.append(sk)
        for r in pts:
            for s in r['skills']:
                if s not in used: used.append(s)
        tpl = P.get('template', (ta.get(q) or {}).get('template'))
        out.append({'q': q, 'marks': an[q]['marks'], 'skills': used, 'recognise': P['recognise'],
                    'template': tpl, 'plan': P['plan'], 'lines': lines, 'answer': P['answer'],
                    'dont_lose': P['dont_lose'], 'check': P['check']})
    path = os.path.join(ROOT, 'data/walkthroughs', slug + '.json')
    json.dump({'paper': slug, 'parts': out}, open(path, 'w'), ensure_ascii=False, indent=1)
    print('wrote', path, len(out), 'parts')
