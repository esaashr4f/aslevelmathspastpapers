import json,glob,sys,re
sys.path.insert(0,sys.argv[1])
from assign_spec import A
from defs import D
from patch import steps_for, match
parts={}
for f in glob.glob('analysis/p[12]-*.json'):
  d=json.load(open(f))
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
def ncode(c):
  m=re.match(r'([A-Z]+)(\d)',c.replace(' ','')); return m.group(1)+m.group(2) if m else c
for tid,items in A.items():
  steps=steps_for(tid)
  for it in items:
    k,q=it.split(' ',1); q=q.split('>')[0]; pn,slug=k.split('-',1)
    for m in parts[(int(pn),slug,q)]['marking_points']:
      if match(steps,m) is None: print(f"UNM {tid} | {k} {q} | {m['code']}: {m['point']}")
