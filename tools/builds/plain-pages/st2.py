import json,sys,re
sys.path.insert(0,'.')
from gloss import plainify, split_semis, R
F=R+'statements.json'; s=json.load(open(F)); o=json.load(open('orig/statements.json'))
def norm(x): 
    x=x.lower().replace('₀','0').replace('₁','1').replace('−','-').replace('–','-')
    x=re.sub(r'\s+','',x); return re.sub(r"[.,;:'\"’‘“”]",'',x)
def pf(x):
    x=plainify(x)
    x=re.sub(r"(?<![A-Za-z])just (?=['\"])","only ",x)
    x=x.replace(" just "," only ") if 'just' in x else x
    return split_semis(x)
for it,oi in zip(s['items'],o['items']):
    it['model']=pf(it['model']); it['prompt']=pf(it['prompt'])
    for r in it['refused']:
        r['t']=pf(r['t']); r['why']=pf(r['why'])
    for grp in it['keys']:
        before=any(norm(a) in norm(oi['model']) for a in grp); after=any(norm(a) in norm(it['model']) for a in grp)
        if before and not after: print('KEYLOST',it['id'],grp)
open(F,'w').write(json.dumps(s,ensure_ascii=False,indent=1))
