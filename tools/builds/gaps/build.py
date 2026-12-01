import re,json,sys
from corpus import corpus
import gaps_def, drop
C=corpus()
def atom(a,x):
    k,v=a.split(':',1)
    if k=='re': return re.search(v,x['text']) is not None
    if k=='any': return re.search(v,x['full']) is not None
    if k=='topic': return re.search(v,x['topic'].lower()) is not None
    if k=='need': return v in x['needs']
    if k=='spec': return v in x['spec']
    if k=='specpre': return any(s.startswith(v) for s in x['spec'])
    if k=='lds': return x['lds']
    raise ValueError(a)
def hits(rules):
    out=[]
    for x in C:
        if any(all(atom(a,x) for a in r.split(' && ')) for r in rules): out.append(x)
    return out
import rules
for _g in gaps_def.G:
    if _g["name"] in rules.R: _g["m"]=rules.R[_g["name"]]
GAPS=[x for x in gaps_def.G if x["name"] not in set(drop.DROP)]
if __name__=='__main__':
    for x in GAPS:
        h=hits(x['m'])
        print(f"{len(h):3d} {x['priority'][0]} {x['name'][:45]:45s} | "+'; '.join(f"{y['paper']}{y['slug'][:3]}{y['slug'][-2:]} {y['q']} {y['topic'][:28]}" for y in h[:4]))
