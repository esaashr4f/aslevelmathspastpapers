"""Dump all source info per part for one paper (walkthrough group g2 helper).
Usage: python3 -I tools/builds/walkthroughs/g2/dump.py p1-jun2024 [q ...]"""
import json, os, sys, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..'))
J = lambda p: json.load(open(os.path.join(ROOT, p)))
slug = sys.argv[1]; only = sys.argv[2:]
pn = int(slug[1]); short = slug.split('-', 1)[1]
an = J(f'analysis/{slug}.json')
cov = J('analysis/skills-coverage.json')['mapping'].get(slug, {})
ta = J('analysis/templates-assign.json').get(slug, {})
ex = {}
if os.path.exists(os.path.join(ROOT, f'analysis/examiners/{slug}.json')):
    ex = J(f'analysis/examiners/{slug}.json')['parts']
nm = J(f'analysis/nearmiss/p{pn}.json')['items']
kw = []
for f in 'ABC':
    for it in J(f'data/knowledge-working-{f}.json')['items']:
        w = it.get('working') or {}
        for ml in w.get('mark_lines', []):
            ev = ml.get('evidence') or {}
            kw.append((it['id'], ev, ml))
        we = it.get('worked_example')
for p in an['parts']:
    q = p['q']
    if only and q not in only: continue
    print('=' * 70); print(q, p['marks'], 'marks |', p.get('topic'), '|', p.get('command_word'), '| DR' if p.get('dr') else '', '| LDS' if p.get('lds') else '')
    print('CONTEXT:', p.get('context')); print('ANSWER:', p.get('answer'))
    for mp, c in zip(p['marking_points'], cov.get(q, [{}] * 99)):
        print('  ', mp['code'], '|', mp['point'], '|', c.get('skills'))
    g = p.get('guidance', {})
    for k in g:
        for x in g[k]: print('  G-' + k + ':', x)
    for x in p.get('pitfalls', []): print('  PIT:', x)
    if p.get('withdrawn'): print('  WITHDRAWN', p.get('withdrawn'))
    print('  TEMPLATE:', ta.get(q))
    e = ex.get(q)
    if e:
        print('  ER:', e.get('summary'), '| errors:', '; '.join(e.get('common_errors', [])), '| fix:', e.get('fix'))
    for it in nm:
        if any(r['slug'] == short and r['q'] == q for r in it.get('refs', [])):
            print('  NM:', it['topic'], '->', it['what_scores'])
    for iid, ev, ml in kw:
        if ev.get('paper') == pn and ev.get('slug') == short and ev.get('q') == q:
            print('  KW', iid, ml.get('mark'), '|', ml.get('line'), '|', ml.get('why'))
