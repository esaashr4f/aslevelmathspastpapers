import json,re,sys
d=json.load(open(sys.argv[1]))
pat=re.compile(r"[^.]*\b(M1|A1|B1|E1|dep|FT|cao|oe|isw|AG|soi|www|BC|DR|SC|M0|A0|B0|ft)\b[^.]*\b(means|is an?|stands for)\b[^.]*\.")
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+f'[{i}]')
    elif isinstance(o,str): yield p,o
for it in d['items']:
    for p,s in walk(it,''):
        for m in pat.finditer(s):
            print(it['id'],p,'|',m.group(0).strip()[:160])
