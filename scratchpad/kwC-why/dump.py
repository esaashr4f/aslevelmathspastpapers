import json,sys
d=json.load(open('data/knowledge-working-C.json'))
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+[k])
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+[i])
    elif isinstance(o,str): yield p,o
ids=sys.argv[1:]
for it in d['items']:
    if ids and it['id'] not in ids: continue
    print('#####',it['id'])
    for p,s in walk(it,[]):
        ps='/'.join(map(str,p))
        if p[0] in('working','traps') or (p[0] in ('premises','worked_example') and ('means' in s or ' is a' in s)) :
            if p[-1] in ('line','text','mark','paper','slug','q','kind'): continue
            print(ps,'::',s)
