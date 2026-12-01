import json,glob,sys,re,collections
sys.path.insert(0,sys.argv[1])
from assign_spec import A
from defs import D
from patch import steps_for, match, ncode
ORDER=['specimen','jun2018','jun2019','nov2020','nov2021','jun2022','jun2023','jun2024','jun2025','jun2026']
files={}; parts={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f)); files[(d['paper'],d['slug'])]=d
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
exam={}
for f in glob.glob('analysis/examiners/*.json'):
  d=json.load(open(f))
  for q,v in d['parts'].items(): exam[(d['paper'],d['slug'],q)]=v['performance']
assert set(A)==set(D), (set(A)^set(D))
assign={}; inst=collections.defaultdict(list)
for tid,items in A.items():
  for it in items:
    k,q=it.split(' ',1); sec=None
    if '>' in q: q,sec=q.split('>')
    pn,slug=k.split('-',1); key=(int(pn),slug,q)
    assert key in parts and key not in assign, key
    assign[key]=(tid,sec); inst[tid].append(key)
assert len(assign)==len(parts)==531
# assignment file
out={}
for (pn,slug),d in sorted(files.items(), key=lambda x:(x[0][0],ORDER.index(x[0][1]))):
  out[f"p{pn}-{slug}"]={p['q']:{"template":assign[(pn,slug,p['q'])][0],"secondary":assign[(pn,slug,p['q'])][1]} for p in d['parts']}
json.dump(out,open('analysis/templates-assign.json','w'),indent=1,ensure_ascii=False)
# recompute instances FROM the written assignment file (validation that stats derive from it)
re_inst=collections.defaultdict(list); sec_of=collections.defaultdict(list)
for fk,qs in json.load(open('analysis/templates-assign.json')).items():
  pn=int(fk[1]); slug=fk.split('-',1)[1]
  for q,v in qs.items():
    re_inst[v['template']].append((pn,slug,q))
    if v['secondary']: sec_of[v['secondary']].append((pn,slug,q))
report=[]; T=[]
for tid,df in D.items():
  ks=sorted(re_inst[tid], key=lambda k:(ORDER.index(k[1]),k[0],k[2]))
  ps=[parts[k] for k in ks]; n=len(ks)
  sess=[s for s in ORDER if any(k[1]==s for k in ks)]
  com=[exam[k] for k in ks if k in exam]
  spec=collections.Counter()
  for p in ps:
    for i,c in enumerate(p['spec']): spec[c]+= (3 if i==0 else 1)
  # mark sequence
  steps=steps_for(tid); hit=[set() for _ in steps]; codes=[collections.Counter() for _ in steps]; unmatched=0; total=0
  for k,p in zip(ks,ps):
    for m in p['marking_points']:
      total+=1; i=match(steps,m)
      if i is None: unmatched+=1; continue
      hit[i].add(k); codes[i][ncode(m['code'])]+=1
  ms=[]
  for i,st in enumerate(steps):
    if not hit[i]: report.append(f"ZERO {tid} step{i}: {st[0]}"); continue
    ms.append({"code":codes[i].most_common(1)[0][0],"for":st[0],"how_often":f"{len(hit[i])}/{n} instances"})
  report.append(f"{tid}: rows {total} unmatched {unmatched}")
  T.append({"id":tid,"name":df['name'],"section":df['section'],
    "spec":[c for c,_ in spec.most_common(4)],"one_off":df['one_off'],
    "recognise":df['recognise'],"route":df['route'],"mark_sequence":ms,
    "variations":df['variations'],"traps":df['traps'],
    "stats":{"parts":n,"marks":sum(p['marks'] for p in ps),"sessions":sess,"n_sessions":len(sess),
      "papers":sorted({k[0] for k in ks}),"last_seen":sess[-1],
      "avg_difficulty":round(sum(p['difficulty'] for p in ps)/n,2),
      "poor_rate":round(com.count('poor')/len(com),2) if com else None},
    "instances":[{"paper":k[0],"slug":k[1],"q":k[2]} for k in ks]})
T.sort(key=lambda t:(-t['stats']['marks'],t['id']))
json.dump({"templates":T},open('data/templates.json','w'),indent=1,ensure_ascii=False)
print('\n'.join(report))
