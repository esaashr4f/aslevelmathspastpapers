"""Verify data/map.json and the content files.

Checks: every node's Python/sympy check passes; ids unique; every `because` resolves to a foundation or an
EARLIER node (file order); the why-tree from every node terminates at foundations with no cycles; ideas and
why_like_that references resolve; every knowledge item and every spec code is on at least one node; the
order is a valid topological order; the plain list has all 113 items with a copy_prompt.
Run: python3 tools/builds/map/verify.py
"""
import glob, importlib, json, os, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
import lib  # noqa: E402
import sympy as sp  # noqa: E402

for f in sorted(glob.glob(os.path.join(HERE, 'c[0-9][0-9]_*.py'))):
    importlib.import_module(os.path.basename(f)[:-3])

errs = []
F = {f['id'] for f in lib.FOUNDATIONS}
ids = [n['id'] for n in lib.NODES]
if len(ids) != len(set(ids)):
    errs.append('duplicate node ids: ' + str({i for i in ids if ids.count(i) > 1}))
if F & set(ids):
    errs.append('node id clashes with foundation')

# 1. checks
nchk = 0
for n in lib.NODES:
    if not n['chk']:
        errs.append(f"{n['id']}: no chk")
        continue
    try:
        exec(n['chk'], {'sp': sp, '__builtins__': __builtins__})
        nchk += 1
    except Exception:
        errs.append(f"{n['id']}: chk failed: {traceback.format_exc(limit=1).strip().splitlines()[-1]}")
    p, h1, h2, h3, a = n['tf']
    if not all(x and x.strip() for x in (p, h1, h2, h3, a)):
        errs.append(f"{n['id']}: try_first incomplete")
    if len(n['der']) < 2:
        errs.append(f"{n['id']}: derivation too short")

# 2. because resolves to foundation or earlier node
seen = set()
for n in lib.NODES:
    for s, b in n['der']:
        if b not in F and b not in seen:
            errs.append(f"{n['id']}: because {b} is not a foundation or earlier node")
    for b in n['extra_deps']:
        if b not in F and b not in seen:
            errs.append(f"{n['id']}: extra dep {b} unresolved")
    seen.add(n['id'])

# 3. why-tree terminates at foundations, no cycles
G = {n['id']: [b for _, b in n['der']] + list(n['extra_deps']) for n in lib.NODES}
state = {}


def dfs(u, stack):
    if u in F:
        return True
    if u not in G:
        errs.append(f'why-tree: unknown id {u} (from {stack[-1] if stack else "?"})')
        return False
    if state.get(u) == 1:
        errs.append('why-tree cycle: ' + ' -> '.join(stack + [u]))
        return False
    if state.get(u) == 2:
        return True
    state[u] = 1
    ok = bool(G[u])
    for v in G[u]:
        ok = dfs(v, stack + [u]) and ok
    state[u] = 2
    return ok


for u in G:
    if not dfs(u, []):
        errs.append(f'why-tree from {u} does not terminate cleanly')
reach_f = {}


def leaves(u):
    if u in F:
        return {u}
    if u in reach_f:
        return reach_f[u]
    r = set()
    for v in G[u]:
        r |= leaves(v)
    reach_f[u] = r
    return r


for u in G:
    if not leaves(u):
        errs.append(f'{u}: reaches no foundation')

# 4. ideas / why
allid = F | set(ids)
for i in lib.IDEAS:
    for c in i['consequences']:
        if c not in allid:
            errs.append(f"idea {i['id']}: unknown {c}")
for w in lib.WHY:
    for s, b in w['answer_steps']:
        if b not in allid:
            errs.append(f"why {w['id']}: unknown because {b}")
    for d in w['depends_on']:
        if d not in allid:
            errs.append(f"why {w['id']}: unknown dep {d}")
    try:
        if w.get('chk'):
            exec(w['chk'], {'sp': sp})
    except Exception as e:
        errs.append(f"why {w['id']}: chk failed {e}")

# 5. coverage
kn = json.load(open(os.path.join(ROOT, 'data', 'knowledge.json'), encoding='utf-8'))['items']
kon = {k for n in lib.NODES for k in n['k']}
missing_k = [k['id'] for k in kn if k['id'] not in kon]
if missing_k:
    errs.append('knowledge items on no node: ' + ', '.join(missing_k))
bad_k = sorted(kon - {k['id'] for k in kn})
if bad_k:
    errs.append('unknown knowledge ids: ' + ', '.join(bad_k))
spec = [o['code'] for o in json.load(open(os.path.join(ROOT, 'spec', 'outcomes.json'), encoding='utf-8'))['outcomes']]
son = {c for n in lib.NODES for c in n['spec']}
missing_s = [c for c in spec if c not in son]
if missing_s:
    errs.append('spec codes on no node: ' + ', '.join(missing_s))
bad_s = sorted(son - set(spec))
if bad_s:
    errs.append('unknown spec codes: ' + ', '.join(bad_s))

# 6. built file
mp = json.load(open(os.path.join(ROOT, 'data', 'map.json'), encoding='utf-8'))
pos = {o['id']: k for k, o in enumerate(mp['order'])}
if set(pos) != set(ids):
    errs.append('order does not contain exactly the nodes')
for n in mp['nodes']:
    for d in n['depends_on']:
        if d in pos and pos[d] >= pos[n['id']]:
            errs.append(f"order: {d} not before {n['id']}")
    for s in n['derivation']:
        if s['because_kind'] == 'MISSING':
            errs.append(f"{n['id']}: missing because")
pl = [it for g in mp['plain_list'] for it in g['items']]
if len(pl) != 113:
    errs.append(f'plain_list has {len(pl)} items')
for it in pl:
    if not it.get('copy_prompt') or not it.get('working'):
        errs.append(f"plain_list {it['id']}: missing copy_prompt or working")
fz = os.path.join(ROOT, 'tools', 'builds', 'skills', 'ids-frozen.txt')
if os.path.exists(fz):
    fids = {l.split()[0] for l in open(fz, encoding='utf-8') if l.strip() and not l.startswith('#')}
    for n in mp['nodes']:
        for s_ in n['skills']:
            if s_ not in fids:
                errs.append(f"{n['id']}: unknown skill {s_}")
if mp.get('partial'):
    errs.append('map.json still marked partial')
evid = {(p['paper'], p['slug'], str(p['q'])) for n in mp['nodes'] for p in n['evidence']}
ki = json.load(open(os.path.join(ROOT, 'data', 'knowledge-index.json'), encoding='utf-8'))['items']
allp = {(p['paper'], p['slug'], str(p['q'])) for it in ki for p in it['parts']}
if allp - evid:
    errs.append(f'{len(allp - evid)} past-paper parts on no node')

# plain-language layer checks
import glob as _g
_ids = set(ids) | {f_['id'] for f_ in lib.FOUNDATIONS} | {i_['id'] for i_ in lib.IDEAS} | {w_['id'] for w_ in lib.WHY}
_der = {n_['id']: len(n_['der']) for n_ in lib.NODES}
_der.update({w_['id']: len(w_['answer_steps']) for w_ in lib.WHY})
nplain = 0
for _f in sorted(_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plain', '*.json'))):
    for k_, ov in json.load(open(_f, encoding='utf-8')).items():
        nplain += 1
        if k_ not in _ids: errs.append(f"plain {k_}: unknown id ({os.path.basename(_f)})")
        if ov.get('steps') is not None and k_ in _der and len(ov['steps']) != _der[k_]:
            errs.append(f"plain {k_}: {len(ov['steps'])} steps but derivation has {_der[k_]}")
        if not ov.get('intro'): errs.append(f"plain {k_}: missing intro")
        if ov.get('example') and not ov.get('chk') and any(ch.isdigit() for ch in json.dumps(ov['example'])):
            errs.append(f"plain {k_}: example has numbers but no chk")
        if ov.get('chk'):
            try: exec(ov['chk'], {'sp': sp, '__builtins__': __builtins__})
            except Exception as e_: errs.append(f"plain {k_}: chk failed {e_}")
print(f"plain-language entries: {nplain}")
print(f"nodes {len(ids)}, checks passed {nchk}, ideas {len(lib.IDEAS)}, why {len(lib.WHY)}, "
      f"parts covered {len(evid & allp)}/{len(allp)}, order {len(mp['order'])}")
if errs:
    print(f'{len(errs)} problems:')
    for e in errs[:200]:
        print(' -', e)
    sys.exit(1)
print('ALL CHECKS PASSED')
