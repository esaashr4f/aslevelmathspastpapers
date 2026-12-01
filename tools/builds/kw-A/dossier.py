import json,glob,os,sys
R='/home/user/aslevelmathspastpapers/'
OUT=os.path.dirname(os.path.abspath(__file__))+'/dossier/'
ki={i['id']:i for i in json.load(open(R+'data/knowledge-index.json'))['items']}
kn={i['id']:i for i in json.load(open(R+'data/knowledge.json'))['items']}
an={}
for f in glob.glob(R+'analysis/p*-*.json'):
    a=json.load(open(f))
    if 'parts' not in a or 'paper' not in a: continue
    for p in a['parts']: an[(a['paper'],a['slug'],p['q'])]=p
ex={}
for f in glob.glob(R+'analysis/examiners/*.json'):
    a=json.load(open(f))
    for q,v in a.get('parts',{}).items(): ex[(a['paper'],a['slug'],q)]=v
nm={}
for pn in (1,2):
    for it in json.load(open(R+f'analysis/nearmiss/p{pn}.json'))['items']:
        for r in it['refs']: nm.setdefault((pn,r['slug'],r['q']),[]).append(it)
ids=sys.argv[1:]
missing=[]
for i in ids:
    L=[f"# {i}: {kn[i]['name']}\n{kn[i]['text']}\n"]
    for p in ki[i]['parts']:
        k=(p['paper'],p['slug'],p['q'])
        L.append(f"\n## P{p['paper']} {p['slug']} {p['q']} [{p['marks']}m role={p['role']} tpl={p['template']}]\nCTX: {p['context']}\nDETAIL: {p['detail']}")
        a=an.get(k)
        if not a: missing.append(k); L.append('!! no analysis'); continue
        L.append(f"ANS: {a.get('answer')} | DR={a.get('dr')} cmd={a.get('command_word')}")
        for m in a.get('marking_points',[]): L.append(f"  {m['code']}: {m['point']}")
        g=a.get('guidance',{})
        for kk in ('allow','reject','notes'):
            for x in g.get(kk,[]): L.append(f"  [{kk}] {x}")
        for x in a.get('pitfalls',[]): L.append(f"  [pitfall] {x}")
        e=ex.get(k) or ex.get((k[0],k[1],k[2].split('(')[0]))
        if e: L.append(f"  [ER {e.get('performance')}] {e.get('summary')} | errs: {e.get('common_errors')}")
        for it in nm.get(k,[]): L.append(f"  [NM {it['id']}] {it['topic']}: {it['why_lost']}")
    open(OUT+i+'.md','w').write('\n'.join(L))
print('missing',missing)
