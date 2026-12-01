import json,glob,sys
sys.path.insert(0,sys.argv[1])
from assign_spec import A
parts={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f))
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
for tid,items in A.items():
  print('=== '+tid)
  for it in items:
    k,q=it.split(' ',1); q=q.split('>')[0]; pn,slug=k.split('-',1)
    p=parts[(int(pn),slug,q)]
    print(f" {pn}-{slug} {q} [{p['marks']}] "+' | '.join(f"{m['code']}:{m['point'][:55]}" for m in p['marking_points']))
