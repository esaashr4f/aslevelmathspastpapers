import sys, json, re, importlib
sys.path.insert(0, '.')
sys.path.insert(0, '/home/user/aslevelmathspastpapers/tools/builds/map')
import sympy as sp
import plain_found, plain_n1, plain_n2
D = plain_found.D
import lib
for f in ['c00_foundations','c01_number_proof','c02_indices_surds','c03_algebra_quadratics','c04_polynomials_graphs']:
    importlib.import_module(f)
der = {n['id']: len(n['der']) for n in lib.NODES}
want = {f['id'] for f in lib.FOUNDATIONS} | set(der)
print('entries', len(D), 'missing', sorted(want - set(D)), 'extra', sorted(set(D) - want))
errs = []
BAN = re.compile(r'\b(simply|obviously|clearly|trivially|just|i\.e\.|e\.g\.|iff|wlog|cf\.)\b', re.I)
IDS = re.compile(r'\b[FNSR]-[A-Z]{2,}')
def texts(k, v):
    for key in ('title','intro','statement','exam_plain'):
        if v.get(key): yield key, v[key]
    if v.get('example'):
        yield 'q', v['example']['question']; yield 'a', v['example']['answer']
        for l in v['example']['lines']: yield 'line', l
    for s in v.get('steps', []): yield 'step', s
    for s in v.get('symbols', []): yield 'sym', s
for k, v in D.items():
    if k in der and len(v.get('steps', [])) != der[k]:
        errs.append(f'{k}: steps {len(v.get("steps",[]))} vs {der[k]}')
    if k.startswith('F-') and not v.get('title'): errs.append(k+' no title')
    for key, t in texts(k, v):
        if BAN.search(t): errs.append(f'{k} {key} banned: {BAN.search(t).group()} :: {t[:60]}')
        if IDS.search(t): errs.append(f'{k} {key} id: {t[:60]}')
        for s in re.split(r'(?<=[.?!])\s+', t):
            n = len(s.split())
            if n > 30: errs.append(f'{k} {key} long({n}): {s}')
    try:
        exec(v['chk'], {'sp': sp})
    except Exception as e:
        errs.append(f'{k} chk failed: {e!r}')
print('\n'.join(errs) or 'OK')
out = {}
order = [f['id'] for f in lib.FOUNDATIONS] + [n['id'] for n in lib.NODES if n['id'] in D]
for k in order:
    out[k] = D[k]
json.dump(out, open('/home/user/aslevelmathspastpapers/tools/builds/map/plain/a-foundations-algebra.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(out))
