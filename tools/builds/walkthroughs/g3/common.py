"""Shared builder for group-3 walkthrough files (data/walkthroughs/p2-*.json)."""
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
def _l(p): return json.load(open(os.path.join(R, p)))

def build(slug, parts):
    an = _l(f'analysis/{slug}.json')
    cov = _l('analysis/skills-coverage.json')['mapping'].get(slug, {})
    ta = _l('analysis/templates-assign.json').get(slug, {})
    marks = {p['q']: p['marks'] for p in an['parts']}
    out = []
    for p in parts:
        q = p['q']
        lines = [dict(text=t, mark=m, skill=s, why=w) if s else dict(text=t, mark=m, why=w) for (t, m, s, w) in p['lines']]
        skills = list(p.get('skills', []))
        for l in lines:
            if l.get('skill') and l['skill'] not in skills: skills.append(l['skill'])
        need = [s for r in cov.get(q, []) for s in r['skills']]
        for s in need:
            if s not in skills:
                print(f'WARN {slug} {q}: coverage skill {s} not used in lines; appended'); skills.append(s)
        tm = p.get('tmpl', (ta.get(q) or {}).get('template'))
        out.append(dict(q=q, marks=marks[q], skills=skills, recognise=p['rec'], template=tm,
                        plan=p['plan'], lines=lines, answer=p['ans'], dont_lose=p['dl'], check=p['chk']))
    path = os.path.join(R, 'data/walkthroughs', slug + '.json')
    json.dump({'paper': slug, 'parts': out}, open(path, 'w'), ensure_ascii=False, indent=1)
    print('wrote', path, len(out), 'parts')
