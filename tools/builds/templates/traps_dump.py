import json,glob,sys,collections
sys.path.insert(0,sys.argv[1])
from assign_spec import A
inv={}
for tid,items in A.items():
  for it in items:
    k,q=it.split(' ',1); q=q.split('>')[0]; pn,slug=k.split('-',1); inv[(int(pn),slug,q)]=tid
nm=collections.defaultdict(list)
for pn in (1,2):
  d=json.load(open(f'analysis/nearmiss/p{pn}.json'))
  for it in d['items']:
    ts=set(inv.get((pn,r['slug'],r['q'])) for r in it['refs'])
    for t in ts:
      if t: nm[t].append(f"[{it['severity']}] {it['looks_right']} -> {it['why_lost']} || {it['what_scores']}")
ex=collections.defaultdict(list)
for f in glob.glob('analysis/examiners/*.json'):
  d=json.load(open(f))
  for q,v in d['parts'].items():
    t=inv.get((d['paper'],d['slug'],q))
    if not t: print('EXUNMATCHED',d['paper'],d['slug'],q); continue
    if v['performance']!='well':
      ex[t].append(f"{v['performance']}: {v.get('what_went_wrong','')} | errs: {'; '.join(v.get('common_errors',[]))[:200]}")
for t in A:
  print('=== '+t)
  for x in sorted(nm[t])[:4]: print('  NM '+x[:190])
  for x in ex[t][:4]: print('  EX '+x[:190])
