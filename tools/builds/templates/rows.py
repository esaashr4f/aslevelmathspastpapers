import json,glob,sys
sys.path.insert(0,sys.argv[1])
from assign_spec import A
from patch import steps_for, match
parts={}
for f in glob.glob('analysis/p[12]-*.json'):
  d=json.load(open(f))
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
for tid in sys.argv[2:]:
  st=steps_for(tid); print('==',tid)
  for it in A[tid]:
    k,q=it.split(' ',1); q=q.split('>')[0]; pn,slug=k.split('-',1)
    print(' ',k,q,' '.join(f"{m['code']}->{match(st,m)}" for m in parts[(int(pn),slug,q)]['marking_points']))
