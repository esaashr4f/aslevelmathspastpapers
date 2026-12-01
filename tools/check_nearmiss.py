"""Validate analysis/nearmiss/p{n}.json (see docs/schema-nearmiss.md)."""
import glob, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CATS = {'exact-vs-decimal', 'accuracy-rounding', 'method-shown', 'given-answer', 'solutions-and-intervals',
        'form-and-notation', 'inequalities', 'sketch-features', 'proof-and-reasoning', 'hypothesis-tests',
        'statistics-wording', 'context-and-modelling', 'mechanics-conventions', 'marking-rules'}
bad = 0
for f in sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'analysis/nearmiss/p*.json'))):
    d = json.load(open(f)); n = d['paper']; e = []
    labels = {}
    for a in glob.glob(os.path.join(ROOT, f'analysis/p{n}-*.json')):
        x = json.load(open(a)); labels[x['slug']] = {p['q'] for p in x['parts']}
    ids = set()
    for it in d.get('items', []):
        w = it.get('id')
        if w in ids: e.append(f'duplicate id {w}')
        ids.add(w)
        if it.get('category') not in CATS: e.append(f"{w}: category {it.get('category')}")
        if it.get('severity') not in ('high', 'medium', 'low'): e.append(f'{w}: severity')
        for k in ('topic', 'looks_right', 'why_lost', 'what_scores'):
            if not it.get(k): e.append(f'{w}: missing {k}')
        if not it.get('refs'): e.append(f'{w}: no refs')
        for r in it.get('refs', []):
            if r.get('q') not in labels.get(r.get('slug'), set()): e.append(f'{w}: bad ref {r}')
    for l in d.get('leniencies', []):
        for r in l.get('refs', []):
            if r.get('q') not in labels.get(r.get('slug'), set()): e.append(f'leniency bad ref {r}')
    bad += bool(e)
    print(('OK  ' if not e else 'ERR ') + os.path.relpath(f, ROOT), len(d.get('items', [])), 'items', len(d.get('leniencies', [])), 'leniencies')
    for x in e[:30]: print('   ', x)
sys.exit(1 if bad else 0)
