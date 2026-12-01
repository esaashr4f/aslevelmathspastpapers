import json,glob,sys,collections
sys.path.insert(0,sys.argv[1])
from assign_spec import A
parts={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f))
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
seen=collections.Counter(); bad=[]
for tid,items in A.items():
  for it in items:
    k,q=it.split(' ',1); q=q.split('>')[0]; sec=it.split('>')[1] if '>' in it else None
    pn,slug=k.split('-',1); key=(int(pn),slug,q)
    if key not in parts: bad.append(('missing',tid,it))
    seen[key]+=1
    if sec and sec not in A: bad.append(('badsec',tid,it))
print('templates',len(A),'bad',bad)
print('dups',[k for k,v in seen.items() if v>1])
print('unassigned',[k for k in parts if k not in seen])
