import json,glob,os,sys
R='/home/user/aslevelmathspastpapers/'
S=os.path.dirname(os.path.abspath(__file__))
ids='F-first-principles F-suvat R-distance-midpoint R-triangle-area R-power-rule-diff R-tangent-normal R-stationary R-increasing R-power-rule-int R-definite-area R-newton-laws R-weight R-kinematics-calculus R-kin-graphs R-units-si T-intersections T-differentiate T-first-principles T-stationary-points T-optimisation T-integrate T-area T-force-diagram T-n2l T-connected-particles T-equilibrium T-suvat-problems T-variable-acceleration T-kin-graph V-intervals M-particle M-string-pulley M-smooth-rough M-air-resistance'.split()
ki={i['id']:i for i in json.load(open(R+'data/knowledge-index.json'))['items']}
an={}
for f in glob.glob(R+'analysis/p*-*.json'):
    a=json.load(open(f)); 
    if 'parts' not in a: continue
    for p in a['parts']: an[(a['paper'],a['slug'],p['q'])]=p
ex={}
for f in glob.glob(R+'analysis/examiners/*.json'):
    a=json.load(open(f)); ex[(a['paper'],a['slug'])]=a
nm={}
for p in (1,2):
    for it in json.load(open(R+f'analysis/nearmiss/p{p}.json'))['items']:
        for r in it['refs']: nm.setdefault((p,r['slug'],r['q']),[]).append(it['topic']+' :: '+it['why_lost']+' :: '+it['what_scores'])
os.makedirs(S+'/packs',exist_ok=True)
for i in ids:
    out=[]
    for pt in ki[i]['parts']:
        key=(pt['paper'],pt['slug'],pt['q'])
        a=an.get(key)
        e=ex.get(key[:2],{}).get('parts',{}).get(pt['q'])
        out.append({'ref':key,'role':pt['role'],'template':pt.get('template'),'detail':pt.get('detail'),
          'context':a['context'] if a else pt['context'],'answer':a and a.get('answer'),'dr':a and a.get('dr'),
          'mp':a and [m['code']+': '+m['point'] for m in a['marking_points']],'guid':a and a['guidance'],'pit':a and a['pitfalls'],
          'er':e and {k:e[k] for k in ('summary','common_errors','good_practice')},'nm':nm.get(key)})
        if not a: print('MISSING analysis',i,key)
    with open(f'{S}/packs/{i}.txt','w') as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
