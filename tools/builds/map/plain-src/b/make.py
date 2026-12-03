import json, re, sys, os
import sympy as sp
REPO='/home/user/aslevelmathspastpapers'
sys.path.insert(0, REPO+'/tools/builds/map')
g={}
for f in ['bin.py','coord.py','trig.py','explog.py']:
    exec(open(f).read(), g)
D=g['D']
import lib
for m in ['c05_coordinates_circles','c06_binomial','c07_trig','c08_exp_log']:
    __import__(m)
der={n['id']:len(n['der']) for n in lib.NODES}
mine=[n['id'] for n in lib.NODES if n['id'].split('-')[1] in ('COORD','CIRC','BIN','TRIG','EXP','LOG')]
mine=[i for i in mine if i in der]
print('nodes in files', len(mine), 'written', len(D))
print('missing', set(mine)-set(D), 'extra', set(D)-set(mine))
bad=0
for k,v in D.items():
    if len(v['steps'])!=der[k]: print('STEPS', k, len(v['steps']), der[k]); bad+=1
    try: exec(v['chk'], {'sp':sp})
    except Exception as e: print('CHK', k, repr(e)); bad+=1
    texts=[v['intro'],v['statement'],v['example']['question'],v['example']['answer']]+v['example']['lines']+v['steps']+v.get('symbols',[])+[v.get('exam_plain','')]
    for t in texts:
        for s in re.split(r'(?<=[.?!])\s+(?=\S)', t):
            n=len(s.split())
            if n>30: print('LONG', k, n, s); bad+=1
        if re.search(r'\b(simply|obviously|clearly|trivially|just|i\.e\.|e\.g\.|iff|wlog|imagine|like)\b', t, re.I): print('WORD', k, t[:80]); bad+=1
        if re.search(r'\b[NFSR]-[A-Z]{2,}', t): print('ID', k, t[:80]); bad+=1
out=REPO+'/tools/builds/map/plain/b-coords-binomial-trig-explog.json'
json.dump({k:D[k] for k in mine if k in D}, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('bad', bad, 'wrote', out)
