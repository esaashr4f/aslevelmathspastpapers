import json,glob,collections
ORDER=['specimen','jun2018','jun2019','nov2020','nov2021','jun2022','jun2023','jun2024','jun2025','jun2026']
parts={}
for f in glob.glob('analysis/p[12]-*.json'):
  d=json.load(open(f))
  for p in d['parts']: parts[(d['paper'],d['slug'],p['q'])]=p
asg=json.load(open('analysis/templates-assign.json')); T=json.load(open('data/templates.json'))['templates']
ids={t['id'] for t in T}; err=[]
amap={}
for fk,qs in asg.items():
  pn=int(fk[1]); slug=fk.split('-',1)[1]
  for q,v in qs.items():
    k=(pn,slug,q)
    if k not in parts: err.append(('assign-missing-part',k))
    if k in amap: err.append(('dup',k))
    amap[k]=v
    if v['template'] not in ids: err.append(('bad tmpl',k))
    if v['secondary'] is not None and (v['secondary'] not in ids or v['secondary']==v['template']): err.append(('bad sec',k))
for k in parts:
  if k not in amap: err.append(('unassigned',k))
exam={}
for f in glob.glob('analysis/examiners/*.json'):
  d=json.load(open(f))
  for q,v in d['parts'].items(): exam[(d['paper'],d['slug'],q)]=v['performance']
spec=set(x['code'] if isinstance(x,dict) else x for x in (lambda o:o if isinstance(o,list) else o.get('outcomes',list(o.keys())))(json.load(open('spec/outcomes.json'))))
seen=set(); prev=1e9
for t in T:
  ks=[(i['paper'],i['slug'],i['q']) for i in t['instances']]
  for k in ks:
    if k not in parts: err.append(('inst-missing',t['id'],k))
    if amap.get(k,{}).get('template')!=t['id']: err.append(('inst-mismatch',t['id'],k))
    seen.add(k)
  want=sorted(k for k,v in amap.items() if v['template']==t['id'])
  if sorted(ks)!=want: err.append(('instance set != assignment',t['id']))
  ps=[parts[k] for k in want]; s=t['stats']
  sess=[x for x in ORDER if any(k[1]==x for k in want)]
  com=[exam[k] for k in want if k in exam]
  exp={"parts":len(ps),"marks":sum(p['marks'] for p in ps),"sessions":sess,"n_sessions":len(sess),"papers":sorted({k[0] for k in want}),
       "last_seen":sess[-1],"avg_difficulty":round(sum(p['difficulty'] for p in ps)/len(ps),2),
       "poor_rate":round(com.count('poor')/len(com),2) if com else None}
  if s!=exp: err.append(('stats',t['id'],s,exp))
  if s['marks']>prev: err.append(('order',t['id']))
  prev=s['marks']
  for c in t['spec']:
    if spec and c not in spec: err.append(('spec',t['id'],c))
  for m in t['mark_sequence']:
    a,b=m['how_often'].split()[0].split('/')
    if int(b)!=len(ps) or not 0<int(a)<=int(b): err.append(('howoften',t['id'],m))
  for f in ['id','name','section','spec','one_off','recognise','route','mark_sequence','variations','traps','stats','instances']:
    if f not in t: err.append(('field',t['id'],f))
  if t['section'] not in ('pure','statistics','mechanics'): err.append(('section',t['id']))
print('parts',len(parts),'assigned',len(amap),'templates',len(T),'marks',sum(t['stats']['marks'] for t in T),'errors',err[:10],len(err))
