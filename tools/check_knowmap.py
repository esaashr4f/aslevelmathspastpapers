"""Validate analysis/knowmap/*.json (see docs/schema-knowmap.md)."""
import glob, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
IDS = {i['id'] for i in json.load(open(os.path.join(ROOT, 'data/knowledge.json')))['items']}
bad = 0
for f in sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'analysis/knowmap/p*.json'))):
    d = json.load(open(f)); e = []
    labels = [p['q'] for p in json.load(open(os.path.join(ROOT, f"analysis/p{d['paper']}-{d['slug']}.json")))['parts']]
    for q in labels:
        if q not in d['parts']: e.append(f'{q}: missing')
    for q, v in d['parts'].items():
        if q not in labels: e.append(f'{q}: not in analysis')
        n = v.get('needs', [])
        if not 1 <= len(n) <= 7: e.append(f'{q}: needs 1-7 ids')
        if any(x not in IDS for x in n): e.append(f'{q}: unknown ids {[x for x in n if x not in IDS]}')
        if len(n) != len(set(n)): e.append(f'{q}: duplicate ids')
        for k in ('given', 'new'):
            if not isinstance(v.get(k), list): e.append(f'{q}: {k} must be a list')
        for k in ('assumed', 'detail'):
            if not v.get(k): e.append(f'{q}: missing {k}')
    bad += bool(e)
    print(('OK  ' if not e else 'ERR ') + os.path.relpath(f, ROOT), len(d['parts']), 'parts')
    for x in e[:30]: print('   ', x)
sys.exit(1 if bad else 0)
