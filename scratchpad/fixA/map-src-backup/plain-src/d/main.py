import json, os, re, sys, importlib, glob
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = '/home/user/aslevelmathspastpapers'
MAP = os.path.join(REPO, 'tools', 'builds', 'map')
sys.path.insert(0, MAP)
import lib
for f in sorted(glob.glob(os.path.join(MAP, 'c[0-9][0-9]_*.py'))):
    importlib.import_module(os.path.basename(f)[:-3])

g = {}
for name in ('p1.py', 'p2.py', 'p3.py'):
    src = open(os.path.join(HERE, name), encoding='utf-8').read()
    if name == 'gen1.py':
        exec(src, g)
    else:
        exec(src, g)
D = g['D']

der = {n['id']: len(n['der']) for n in lib.NODES}
der.update({w['id']: len(w['answer_steps']) for w in lib.WHY})
mine = [n['id'] for n in lib.NODES if n.get('_file') is None]
scope_nodes = []
for fn in ('c14_mechanics', 'c15_lds_exam', 'c16_more'):
    src = open(os.path.join(MAP, fn + '.py'), encoding='utf-8').read()
    scope_nodes += re.findall(r'^N\("([^"]+)"', src, re.M)
want = set(scope_nodes) | {w['id'] for w in lib.WHY} | {i['id'] for i in lib.IDEAS}
missing = want - set(D); extra = set(D) - want
print('nodes', len(scope_nodes), 'why', len(lib.WHY), 'ideas', len(lib.IDEAS), 'written', len(D))
print('missing', sorted(missing)); print('extra', sorted(extra))
bad = 0
for k, v in D.items():
    if 'steps' in v and len(v['steps']) != der[k]:
        print('STEPS', k, len(v['steps']), der[k]); bad += 1
    if v.get('chk'):
        exec(v['chk'], {'sp': sp})
# readability
banned = re.compile(r"\b(simply|obviously|clearly|trivially|just|iff|wlog|i\.e\.|e\.g\.|cf\.)\b|think of it|imagine|it's a bit like|is like", re.I)
ids = re.compile(r"\b(N|F|S|R|T|V|M|L|C|IDEA|WHY)-[A-Za-z]")
def texts(v):
    for key in ('title', 'intro', 'statement', 'exam_plain'):
        if v.get(key): yield key, v[key]
    for s in v.get('steps', []): yield 'step', s
    for s in v.get('symbols', []): yield 'sym', s
    ex = v.get('example')
    if ex:
        yield 'q', ex['question']; yield 'a', ex['answer']
        for l in ex['lines']: yield 'line', l
for k, v in D.items():
    for key, t in texts(v):
        if banned.search(t): print('BANNED', k, key, banned.search(t).group(0), '|', t[:80]); bad += 1
        if ids.search(t): print('ID', k, key, t[:80]); bad += 1
        for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(‘\'"√−])', t):
            n = len(sent.split())
            if n > 30: print('LONG', k, key, n, '|', sent); bad += 1
            elif n > 24 and key in ('intro', 'statement', 'step', 'exam_plain'): print('long-ish', k, n, '|', sent[:90])
print('problems', bad)
out = os.path.join(MAP, 'plain', 'd-mechanics-lds-why-ideas.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out)
