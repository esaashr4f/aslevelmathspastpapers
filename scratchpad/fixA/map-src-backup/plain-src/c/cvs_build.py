import json, os, re, sys, importlib.util
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = '/home/user/aslevelmathspastpapers'
sys.path.insert(0, os.path.join(REPO, 'tools', 'builds', 'map'))
import lib
for f in ['c09_differentiation', 'c10_integration', 'c11_vectors', 'c12_sampling_data', 'c13_prob_dist_tests']:
    importlib.import_module(f)
mine = [n for n in lib.NODES]
der = {n['id']: len(n['der']) for n in mine}

P = {}
for name in ['cvs1', 'cvs2', 'cvs3']:
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    P.update(m.P)

errs = []
missing = set(der) - set(P); extra = set(P) - set(der)
if missing: errs.append(f'missing {sorted(missing)}')
if extra: errs.append(f'extra {sorted(extra)}')
banned = re.compile(r'\b(simply|obviously|clearly|trivially|just|iff|wlog)\b|i\.e\.|e\.g\.|think of it|imagine|is like', re.I)
ids = re.compile(r'\b[NFSRTC]-[A-Z]{2,}')
def sentences(t):
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(‘\'"])', t) if s]
def texts(v):
    if isinstance(v, str): yield v
    elif isinstance(v, list):
        for x in v: yield from texts(x)
    elif isinstance(v, dict):
        for x in v.values(): yield from texts(x)
order = [n['id'] for n in mine]
out = {}
for k in order:
    v = P[k]
    if len(v['steps']) != der[k]: errs.append(f'{k}: steps {len(v["steps"])} vs der {der[k]}')
    try: exec(v['chk'], {'sp': sp, '__builtins__': __builtins__})
    except Exception as e: errs.append(f'{k}: chk failed {type(e).__name__} {e}')
    for f_, val in v.items():
        if f_ == 'chk': continue
        for t in texts(val):
            if banned.search(t): errs.append(f'{k}.{f_}: banned "{banned.search(t).group(0)}" in: {t[:80]}')
            if ids.search(t): errs.append(f'{k}.{f_}: id in prose: {t[:80]}')
            for s in sentences(t):
                if len(s.split()) > 30: errs.append(f'{k}.{f_}: {len(s.split())} words: {s[:90]}')
    out[k] = v
print(len(out), 'entries')
for e in errs: print('-', e)
if '--write' in sys.argv and not missing:
    with open(os.path.join(REPO, 'tools/builds/map/plain/c-calculus-vectors-stats.json'), 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print('written')
