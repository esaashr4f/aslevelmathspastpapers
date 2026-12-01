"""Dump all source info for one paper's parts (helper for writing walkthroughs)."""
import json, sys, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
L = lambda p: json.load(open(os.path.join(R, p)))
slug = sys.argv[1]; s2 = slug.split('-')[1]
an = L(f'analysis/{slug}.json'); cov = L('analysis/skills-coverage.json')['mapping'].get(slug, {})
ta = L('analysis/templates-assign.json').get(slug, {})
sk = L('data/skills.json'); sk = sk['skills'] if isinstance(sk, dict) else sk; SK = {s['id']: s['statement'] for s in sk}
try: ex = L(f'analysis/examiners/{slug}.json')['parts']
except Exception: ex = {}
nm = L('analysis/nearmiss/p2.json')['items']
kw = []
for g in 'ABC':
    for it in L(f'data/knowledge-working-{g}.json')['items']:
        def walk(o):
            if isinstance(o, dict):
                ev = o.get('evidence')
                if isinstance(ev, dict) and ev.get('paper') == 2 and ev.get('slug') == s2:
                    kw.append((ev.get('q'), it['id'], o.get('line') or o.get('text'), o.get('mark'), o.get('why')))
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(it)
only = sys.argv[2:] 
for p in an['parts']:
    q = p['q']
    if only and q not in only: continue
    print('=' * 20, q, p['marks'], 'marks |', p.get('topic'), '| type', p.get('type'), '| dr', p.get('dr'), '| tmpl', ta.get(q))
    print('CONTEXT:', p.get('context')); print('ANSWER:', p.get('answer'))
    for r in cov.get(q, []): print('  MP', r['code'], r['marks'], '|', r['text'], '|', r['skills'])
    g = p.get('guidance', {})
    for k in ('allow', 'reject', 'notes'):
        for x in g.get(k, []): print('  ', k.upper(), x)
    for x in p.get('pitfalls', []): print('  PITFALL', x)
    for x in p.get('results_used', []): print('  RESULT', x)
    e = ex.get(q)
    if e: print('  EXAM:', json.dumps({k: v for k, v in e.items() if v}, ensure_ascii=False))
    for it in nm:
        if any(r['slug'] == s2 and r['q'] == q for r in it['refs']): print('  NEARMISS', it['topic'], '|', it['what_scores'])
    for k in kw:
        if k[0] == q: print('  KW', k[1], '|', k[2], '|', k[3], '|', k[4])
    ids = sorted({s for r in cov.get(q, []) for s in r['skills']})
    for i in ids: print('  SKILL', i, SK.get(i, '?'))
