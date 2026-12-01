import json,glob,collections,re,sys
P=[]
for f in sorted(glob.glob('analysis/p[12]-*.json')):
    d=json.load(open(f))
    for p in d['parts']:
        if p.get('withdrawn'): continue
        p['paper']=d['paper'];p['slug']=d['slug'];P.append(p)
E={}
for f in glob.glob('analysis/examiners/p*.json'):
    d=json.load(open(f))
    for q,v in d['parts'].items(): E[(d['paper'],d['slug'],q)]=v
tot=sum(p['marks'] for p in P)
T=collections.defaultdict(list)
for p in P: T[p['type']].append(p)
out={}
for t,L in sorted(T.items(),key=lambda x:-sum(p['marks'] for p in x[1])):
    m=sum(p['marks'] for p in L)
    ev=[E[(p['paper'],p['slug'],p['q'])]['performance'] for p in L if (p['paper'],p['slug'],p['q']) in E]
    c=collections.Counter(ev)
    pat=collections.Counter(' '.join(mp['code'] for mp in p['marking_points']) for p in L)
    cw=collections.Counter(re.sub(r'\s*\(DR\)','',p['command_word']) for p in L)
    o=dict(share=round(100*m/tot,1),parts=len(L),avg=round(m/len(L),2),nev=len(ev),poor=round(c['poor']/len(ev),2) if ev else None,well=round(c['well']/len(ev),2) if ev else None,
      dr=sum(p['dr'] for p in L),exact=sum(p['exact'] for p in L),hence=sum(p['hence'] for p in L),
      diff=dict(collections.Counter(p['difficulty'] for p in L)),cw=cw.most_common(10),pat=pat.most_common(6),
      codes=dict(collections.Counter(mp['code'][0] for p in L for mp in p['marking_points'])),
      moves=collections.Counter(mv for p in L for mv in p['moves']).most_common(6),
      sec=dict(collections.Counter(f"p{p['paper']}{p['section']}" for p in L)))
    out[t]=o
    print('==',t,json.dumps(o,ensure_ascii=False))
json.dump(out,open(sys.argv[1],'w'),indent=1)
