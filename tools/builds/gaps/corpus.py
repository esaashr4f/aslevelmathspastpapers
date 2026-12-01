import json,glob,os
R='/home/user/aslevelmathspastpapers/'
def corpus():
    out=[]
    for f in sorted(glob.glob(R+'analysis/p[12]-*.json')):
        d=json.load(open(f))
        km={}
        kf=R+'analysis/knowmap/p%d-%s.json'%(d['paper'],d['slug'])
        if os.path.exists(kf): km=json.load(open(kf))['parts']
        for p in d['parts']:
            k=km.get(p['q'],{})
            qb=' '.join([p.get('topic',''),p.get('context',''),str(p.get('answer','')),' '.join(p.get('results_used',[])),' '.join(p.get('in_booklet',[])),
                 ' '.join(p.get('moves',[])),k.get('assumed',''),k.get('detail',''),' '.join(k.get('new',[])),' '.join(k.get('given',[]))])
            full=qb+' '+' '.join(m['point'] for m in p.get('marking_points',[]))+' '+' '.join(p.get('pitfalls',[]))
            out.append(dict(paper=d['paper'],slug=d['slug'],q=p['q'],spec=p.get('spec',[]),needs=k.get('needs',[]),text=qb.lower(),full=full.lower(),lds=p.get('lds',False),topic=p.get('topic','')))
    return out
