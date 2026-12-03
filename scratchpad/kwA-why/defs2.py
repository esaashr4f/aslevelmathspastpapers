import json,re,collections
d=json.load(open('data/knowledge-working-A.json'))
def walk(o,p=()):
    if isinstance(o,str): yield p,o
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+(i,))
    elif isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+(k,))
pat=re.compile(r'(?:(?<=^)|(?<=[.!?)\]] ))(?:To condone|[A-Za-z0-9]+|"?[A-Za-z]+"?) (?:means "[^"]+"|is an? [a-z]+ mark)[^.]*\.(?: [A-Z][^.]*\.)?')
c=collections.Counter()
for it in d['items']:
    for p,s in walk(it):
        for m in pat.finditer(s): c[m.group(0)]+=1
for k,v in c.most_common(): print(v,'|',k)
