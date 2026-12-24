"""python3 -I tools/al/brief.py <topic> : gathers everything known about a topic into /tmp/al-brief/<topic>/"""
import json, glob, os, sys
id = sys.argv[1]; T = {t['id']: t for t in json.load(open('spec/topics-h240.json'))}; t = T[id]; codes = set(t['codes'])
out = f'/tmp/al-brief/{id}'; os.makedirs(out, exist_ok=True)
def w(n, d):
    p = f'{out}/{n}'; open(p, 'w').write(d if isinstance(d, str) else json.dumps(d, ensure_ascii=False, indent=0)); print(f'{os.path.getsize(p)//1024:5} KB  {p}')
O = json.load(open('spec/outcomes-h240.json'))['outcomes']; w('spec.json', dict(topic=t, outcomes=[o for o in O if o['code'] in codes]))
g = json.load(open('spec/given-h240.json')); w('formulae.json', {k: [i for i in g[k] if codes & set(i.get('codes', []))] for k in ('given', 'must_know')})
parts = []
for f in sorted(glob.glob('analysis/al/parts/*.json')):
    s = os.path.basename(f)[:-5]; sol = json.load(open(f'analysis/al/solutions/{s}.json'))['solutions']; e = f'analysis/al/examiners/{s}.json'
    ex = json.load(open(e))['parts'] if os.path.exists(e) else {}
    for p in json.load(open(f))['parts']:
        if codes & set(p['spec']): parts.append(dict(ref=f"{s} {p['q']}", main=p['spec'][0] in codes, part=p, solution=sol.get(p['q']), examiners=ex.get(p['q'])))
main = [p for p in parts if p['main']]; other = [p for p in parts if not p['main']]
for i in range(0, len(main), 25): w(f'parts-main-{i//25+1}.json', main[i:i+25])
w('parts-other.json', [dict(ref=p['ref'], topic=p['part']['topic'], spec=p['part']['spec'], marks=p['part']['marks'], start=(p['solution'] or {}).get('start'), lines=[l['w'] for l in (p['solution'] or {}).get('lines', [])]) for p in other])
w('refs.json', [p['ref'] for p in parts])
def hit(o): 
    s = o.get('spec') or o.get('codes') or []; return bool(codes & set([s] if isinstance(s, str) else s))
A = {}
for n, k in (('knowledge', 'items'), ('skills', 'skills'), ('templates', 'templates'), ('gaps', None), ('statements', 'items')):
    d = json.load(open(f'app/data/{n}.json')); d = d[k] if k else d; d = list(d.values()) if isinstance(d, dict) else d
    A[n] = [o for o in d if isinstance(o, dict) and hit(o)]
for n, v in A.items():
    if v: w(f'as-{n}.json', v)
print(len(main), 'main parts,', len(other), 'others')
