# Regenerates the marking-point dumps used to design skills (by template section).
import json,glob,collections
ta=json.load(open('analysis/templates-assign.json'))
tm=json.load(open('data/templates.json'))['templates']; sec={t['id']:t['section'] for t in tm}
g=collections.defaultdict(list)
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f)); key=f"p{d['paper']}-{d['slug']}"
  km=json.load(open(f'analysis/knowmap/{key}.json'))['parts']
  for p in d['parts']:
    t=ta.get(key,{}).get(p['q'],{}); tt=t.get('template')
    L=[f"## {key} {p['q']} [{p['marks']}] {tt}/{t.get('secondary')} K={','.join(km.get(p['q'],{}).get('needs',[]))}",'   C: '+p['context'][:150]]
    L+=[f"   {i} {m['code']}: {m['point'][:140]}" for i,m in enumerate(p['marking_points'])]
    g[(sec.get(tt,'zz'),tt)].append('\n'.join(L))
secs=collections.defaultdict(list)
for (s,tt),v in sorted(g.items(),key=lambda x:(x[0][0],str(x[0][1]))): secs[s]+=[f'#### TEMPLATE {tt}']+v
for s,v in secs.items(): open(f'tools/builds/skills/by-{s}.txt','w').write('\n'.join(v))
