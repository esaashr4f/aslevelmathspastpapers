import json,re
d=json.load(open('data/knowledge-working-C.json'))
pat=re.compile(r'([A-Z][A-Za-z0-9 ]{0,8}|isw|oe|cao|soi|www|dep|ft) (?:is|means) (?:an? |the )?["\'“]?')
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+[k])
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+[i])
    elif isinstance(o,str): yield p,o
for it in d['items']:
    for p,s in walk(it,[]):
        for m in re.finditer(r'\b(M1|A1|B1|E1|dep|FT|ft|cao|oe|isw|AG|soi|www|BC|DR|SC|AO\d?|M0|A0|B2|SC B1)\b[^.]{0,12}\b(means|is a|is an|is the)\b',s):
            print(it['id'],'/'.join(map(str,p)),'|',m.group(0))
