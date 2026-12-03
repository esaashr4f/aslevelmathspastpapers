"""Builds data/skills.json and analysis/skills-coverage.json (run from repo root).

Inputs: tools/builds/skills/defs/*.txt (skill definitions, examples checked with sympy),
        tools/builds/skills/mapping.txt (hand mapping: one skill token per marking point),
        tools/builds/skills/ids-frozen.txt (key -> frozen id; created on first run with --freeze),
        analysis/p{1,2}-*.json, analysis/templates-assign.json, data/knowledge.json, spec/outcomes.json.
Validates: unique ids/keys, references exist, prereqs acyclic, examined skills never depend on learn-last ones,
every marking point mapped, every spec outcome has >= 1 skill, every example check passes.
Learning order n: Kahn topological sort; among the skills whose prerequisites are all learned, the one with the
largest unlock weight comes first (its own marks_weight plus the marks_weight of every skill that depends on it,
directly or indirectly), so a low-mark foundation that unlocks many marks is not left until late;
learn-last skills (group 2 spec items and any skill with zero weight) come after all examined skills.
"""
import json,glob,re,collections,sys,os,heapq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from defs_parse import parse,verify
H=os.path.dirname(os.path.abspath(__file__))
FROZEN=os.path.join(H,'ids-frozen.txt')
errors=[]
def err(m): errors.append(m)

S=parse()
keys=[s['key'] for s in S]
for k,c in collections.Counter(keys).items():
  if c>1: err(f'duplicate key {k}')
K={s['key']:s for s in S}
areas=[]
for s in S:
  if s['area'] not in areas: areas.append(s['area'])

# ---- ids (frozen if the file exists) ----
frozen={}
if os.path.exists(FROZEN):
  for ln in open(FROZEN):
    ln=ln.strip()
    if ln and not ln.startswith('#'):
      i,k=ln.split()[:2]; frozen[k]=i
  for s in S:
    if s['key'] not in frozen: err(f'key {s["key"]} has no frozen id (ids are frozen: add a new id by hand at the end of its area)')
  for k in frozen:
    if k not in K: err(f'frozen key {k} no longer defined (frozen ids must not be removed)')
  for s in S: s['id']=frozen.get(s['key'],'S-NEW')
else:
  cnt=collections.Counter()
  for s in S:
    cnt[s['area']]+=1; s['id']=f"S-{s['area']}-{cnt[s['area']]:03d}"
ids=[s['id'] for s in S]
for i,c in collections.Counter(ids).items():
  if c>1: err(f'duplicate id {i}')
ID={s['key']:s['id'] for s in S}

# ---- reference checks ----
know={k['id'] for k in json.load(open('data/knowledge.json'))['items']}
spec=json.load(open('spec/outcomes.json'))['outcomes']; codes=[o['code'] for o in spec]
for s in S:
  for k in s['knowledge']:
    if k not in know: err(f'{s["key"]}: unknown knowledge id {k}')
  if not s['knowledge']: err(f'{s["key"]}: no knowledge ids')
  for p in s['prereqs']:
    if p not in K: err(f'{s["key"]}: unknown prereq {p}')
    if p==s['key']: err(f'{s["key"]}: self prereq')
  for c in s['spec']:
    if c not in codes: err(f'{s["key"]}: unknown spec code {c}')
  if not s['spec']: err(f'{s["key"]}: no spec code')
  for f in ('statement',):
    if not s[f]: err(f'{s["key"]}: missing {f}')
  if not s['working']: err(f'{s["key"]}: no working')
  e=s['example']
  if not(e['question'] and e['lines'] and e['answer'] and e['check']): err(f'{s["key"]}: incomplete example')
  r=verify(s); e['check_result']=r
  if r not in('ok','verbal'): err(f'{s["key"]}: example check {r}')

# ---- marking points and mapping ----
P={};paper_files={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f)); pk=f"p{d['paper']}-{d['slug']}"
  for p in d['parts']: P[(pk,p['q'])]=(d,p)
M={}
for ln in open(os.path.join(H,'mapping.txt'),encoding='utf-8'):
  ln=ln.strip()
  if not ln or ln.startswith('#'): continue
  head,toks=ln.split('|'); m=re.match(r'p(\d)(\w+?) (\S+)$',head.strip())
  k=(f"p{m.group(1)}-{m.group(2)}",m.group(3))
  if k in M: err(f'mapping: duplicate part {k}')
  M[k]=[t.split('+') for t in toks.split()]
def mval(code):
  mm=re.search(r'\d',code); return int(mm.group()) if mm else 1
rows=0;marks=0;crow=0;cmark=0;uncovered=[]
weight=collections.Counter();parts=collections.defaultdict(dict);co=collections.defaultdict(collections.Counter)
mapping_out=collections.defaultdict(dict)
for (pk,q),(d,p) in P.items():
  toks=M.get((pk,q))
  mp=p['marking_points']
  if toks is None or len(toks)!=len(mp):
    for i,x in enumerate(mp): rows+=1;marks+=mval(x['code']);uncovered.append({'paper':pk,'q':q,'point':i,'code':x['code'],'text':x['point']})
    if toks is not None: err(f'mapping: {pk} {q} has {len(toks)} tokens for {len(mp)} points')
    continue
  rowsout=[]
  for i,(t,x) in enumerate(zip(toks,mp)):
    v=mval(x['code']); rows+=1; marks+=v
    ok=all(k in K for k in t)
    if not ok:
      err(f'mapping: {pk} {q} point {i}: unknown skill {t}'); uncovered.append({'paper':pk,'q':q,'point':i,'code':x['code'],'text':x['point']}); continue
    crow+=1; cmark+=v
    for k in t:
      weight[k]+=v/len(t)
      e=parts[k].setdefault((pk,q),{'points':[],'marks':0}); e['points'].append(i); e['marks']+=v/len(t)
    rowsout.append({'point':i,'code':x['code'],'marks':v,'text':x['point'],'skills':[ID[k] for k in t]})
  mapping_out[pk][q]=rowsout
  ks=sorted({k for t in toks for k in t})
  for a in ks:
    for b in ks:
      if a!=b: co[a][b]+=1
for (pk,q) in M:
  if (pk,q) not in P: err(f'mapping: unknown part {pk} {q}')

# ---- templates per part ----
ta=json.load(open('analysis/templates-assign.json'))
# ---- group ----
for s in S:
  s['marks_weight']=round(weight[s['key']],2)
  if s['marks_weight']==0: s['group']='learn-last'
for s in S:
  if s['group']=='examined':
    for p in s['prereqs']:
      if K[p]['group']=='learn-last': err(f'{s["key"]}: examined skill depends on learn-last {p}')

# ---- acyclic + learning order ----
indeg={s['key']:0 for s in S}; succ=collections.defaultdict(list)
for s in S:
  for p in s['prereqs']:
    if p in K: indeg[s['key']]+=1; succ[p].append(s['key'])
desc=collections.defaultdict(set)
def descendants(k,seen=None):
  if k in desc and desc[k]: return desc[k]
  out=set()
  for nx in succ[k]: out|={nx}|descendants(nx)
  desc[k]=out; return out
unlock={k:K[k]['marks_weight']+sum(K[d]['marks_weight'] for d in descendants(k)) for k in keys}
order=[]
for grp in ('examined','learn-last'):
  heap=[(-unlock[k],keys.index(k),k) for k,v in indeg.items() if v==0 and K[k]['group']==grp]
  heapq.heapify(heap); waiting=[]
  while heap:
    _,_,k=heapq.heappop(heap); order.append(k)
    for nx in succ[k]:
      indeg[nx]-=1
      if indeg[nx]==0:
        if K[nx]['group']==grp: heapq.heappush(heap,(-unlock[nx],keys.index(nx),nx))
        else: waiting.append(nx)
  for k in waiting: indeg[k]=0
  if grp=='examined':
    for k in [k for k in keys if K[k]['group']=='learn-last' and indeg[k]==0 and k not in order]: indeg[k]=0
if len(order)!=len(S): err(f'prerequisite cycle among: {sorted(set(keys)-set(order))}')
N={k:i+1 for i,k in enumerate(order)}

# ---- spec coverage ----
spec_cov={c:[] for c in codes}
for s in S:
  for c in s['spec']: spec_cov.setdefault(c,[]).append(s['id'])
spec_missing=[c for c in codes if not spec_cov[c]]
for c in spec_missing: err(f'spec outcome {c} has no skill')

if errors:
  print('\n'.join(errors[:80])); print(len(errors),'errors'); sys.exit(1)

# ---- write ----
out=[]
for k in order:
  s=K[k]
  pl=[{'paper':pk,'q':q,'points':v['points'],'marks':round(v['marks'],2)} for (pk,q),v in sorted(parts[k].items())]
  tc=collections.Counter()
  for (pk,q) in parts[k]:
    t=ta.get(pk,{}).get(q,{})
    if t.get('template'): tc[t['template']]+=1
    if t.get('secondary'): tc[t['secondary']]+=1
  out.append({'id':s['id'],'n':N[k],'key':k,'area':s['area'],'statement':s['statement'],'knowledge':s['knowledge'],
    'prereqs':sorted((ID[p] for p in s['prereqs']),key=lambda i:N[[x for x in K if ID[x]==i][0]]),
    'combines_with':[ID[b] for b,_ in sorted(co[k].items(),key=lambda x:(-x[1],N[x[0]]))[:8]],
    'templates':[t for t,_ in tc.most_common()],
    'working':s['working'],
    'example':{x:s['example'][x] for x in ('question','lines','answer')}|{'checked':'sympy: '+s['example']['check'] if s['example']['check']!='verbal' else 'no numbers to check (verbal answer)'},
    'parts':pl,'marks_weight':s['marks_weight'],'group':s['group'],'spec':s['spec']})
# plain-language layer: tools/builds/skills/plain/*.json keyed by skill id (docs/plain-writing.md)
import glob as _glob
_PL = {}
for _f in sorted(_glob.glob('tools/builds/skills/plain/*.json')):
    _PL.update(json.load(open(_f, encoding='utf-8')))
_bad = [k for k in _PL if k not in {o['id'] for o in out}]
assert not _bad, f'plain layer: unknown skill ids {_bad}'
for _o in out:
    _ov = _PL.get(_o['id'])
    if not _ov: continue
    assert _ov.get('plain') and _ov.get('why_works'), f"plain layer {_o['id']}: needs plain and why_works"
    _o['plain'] = {k: v for k, v in _ov.items() if k not in ('working', 'example_why')}
    if _ov.get('working'):
        assert len(_ov['working']) == len(_o.get('working') or []), f"plain layer {_o['id']}: working count differs"
        for _w, _p in zip(_o['working'], _ov['working']): _w['plain'] = _p
    if _ov.get('example_why') and _o.get('example'):
        assert len(_ov['example_why']) == len(_o['example'].get('lines') or []), f"plain layer {_o['id']}: example_why count differs"
        for _l, _p in zip(_o['example']['lines'], _ov['example_why']): _l['why'] = _p
json.dump({'note':'Atomic skill list for OCR H230 (AS). ids are FROZEN (tools/builds/skills/ids-frozen.txt). n = learning order: prerequisites first, then higher marks_weight first; learn-last skills at the end. marks_weight = marks earned in the 19 current-spec papers (a mark earned jointly by k skills counts 1/k to each). Built by tools/builds/skills/build.py from defs/*.txt and mapping.txt; coverage proof in analysis/skills-coverage.json.',
  'areas':areas,'count':len(out),'skills':out},open('data/skills.json','w'),ensure_ascii=False,indent=1)
cov={'total_mark_points':rows,'total_marks':marks,'covered_mark_points':crow,'covered_marks':cmark,
  'row_coverage_pct':round(100*crow/rows,2),'mark_coverage_pct':round(100*cmark/marks,2),'uncovered':uncovered,
  'spec_outcomes':len(codes),'spec_outcomes_with_skill':len(codes)-len(spec_missing),'spec_missing':spec_missing,
  'spec_coverage':spec_cov,
  'by_skill':{ID[k]:K[k]['marks_weight'] for k in order},
  'unlock_weight':{ID[k]:round(unlock[k],2) for k in order},
  'learn_last':[ID[k] for k in order if K[k]['group']=='learn-last'],
  'method':'Every marking point of every part in analysis/p{1,2}-*.json (current H230 papers only) was read and hand-mapped to the skill(s) that earn it (tools/builds/skills/mapping.txt). A point earned jointly by k skills credits 1/k of its marks to each. B2/M2/A3 rows count their full marks.',
  'mapping':mapping_out}
json.dump(cov,open('analysis/skills-coverage.json','w'),ensure_ascii=False,indent=1)
if '--freeze' in sys.argv and not os.path.exists(FROZEN):
  with open(FROZEN,'w') as f:
    f.write('# FROZEN skill ids (id key). Never renumber or delete; the Map and walkthroughs link to these ids.\n')
    for s in S: f.write(f"{s['id']} {s['key']}\n")
print(f'{len(out)} skills; rows {crow}/{rows}; marks {cmark}/{marks}; spec {len(codes)-len(spec_missing)}/{len(codes)}; learn-last {len(cov["learn_last"])}')
