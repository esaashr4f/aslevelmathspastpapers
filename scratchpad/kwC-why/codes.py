import json,re,sys
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data/knowledge-working-C.json'))
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+[k])
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+[i])
    elif isinstance(o,str): yield p,o
CODES=['M1','A1','B1','E1','dep','FT','cao','oe','isw','AG','soi','www','BC','DR','SC','M0','A0','B0','B2','E0']
DEFRE=re.compile(r'(?:^|[.)] |, )[\'"]?(M1|A1|B1|E1|FT|cao|oe|isw|AG|soi|www|BC|DR|SC|B2|A0|M0|B0|dep)[\'"]? (?:\(or \w+\) )?(?:means|is an? |is the)|A 0 after the letter|number after the letter')
for it in d['items']:
    first={};defs=[]
    for p,s in walk(it,[]):
        if p[-1] in ('mark','paper','slug','q','kind','id'): continue
        ps='/'.join(map(str,p))
        for c in CODES:
            if re.search(r'(?<![\w])'+re.escape(c)+r'(?![\w])',s) and c not in first: first[c]=ps
        for m in DEFRE.finditer(s): defs.append((m.group(1) or m.group(0)[:20],ps))
    print(it['id'],'FIRST:',first);print('   DEFS:',defs)
