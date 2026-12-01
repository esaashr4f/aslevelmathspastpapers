import json,glob,os,re
R='/home/user/aslevelmathspastpapers'
TA=json.load(open(f'{R}/analysis/templates-assign.json'))
def load():
    P=[]
    for f in sorted(glob.glob(f'{R}/analysis/p[12]-*.json')):
        d=json.load(open(f)); key=os.path.basename(f)[:-5]
        km=json.load(open(f'{R}/analysis/knowmap/{key}.json'))['parts']
        exf=f'{R}/analysis/examiners/{key}.json'
        ex=json.load(open(exf))['parts'] if os.path.exists(exf) else {}
        for p in d['parts']:
            if p.get('withdrawn'): continue
            q=p['q']; t=TA.get(key,{}).get(q,{})
            P.append(dict(p, paper=d['paper'], slug=d['slug'], key=key, needs=km.get(q,{}).get('needs',[]),
              kdetail=km.get(q,{}).get('detail',''), template=t.get('template'), template2=t.get('secondary'),
              perf=ex.get(q,{}).get('performance'), exsum=ex.get(q,{}).get('summary',''), hasreport=os.path.exists(exf)))
    return P
