import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2]))
def walk(o,p=()):
    if isinstance(o,str): yield p,o
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+(i,))
    elif isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+(k,))
B=dict(walk(b));n=0
for p,s in walk(a):
    if B.get(p)!=s:
        n+=1; print('##','/'.join(map(str,p)));print('- ',s);print('+ ',B.get(p));print()
print('changed',n,file=sys.stderr)
