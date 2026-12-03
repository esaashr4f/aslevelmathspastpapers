import json,re,sys
d=json.load(open(sys.argv[1]))
DEF=re.compile(r"((?:The star in M1\* means[^.]*\.)|(?:A 0 after the letter[^.]*\.)|(?:\b(M1|A1|B1|E1|cao|oe|isw|soi|www|BC|DR|SC|FT \(or ft\)) (?:is an?|means)\b[^.]*\.))")
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+f'[{i}]')
    elif isinstance(o,str): yield p,o
for it in d['items']:
    strs=list(walk(it,''))
    defs=[]
    for i,(p,s) in enumerate(strs):
        for m in DEF.finditer(s):
            code=m.group(2) or ('M1*' if 'star' in m.group(1) else 'X0')
            if code.startswith('FT'): code='FT'
            defs.append((i,p,code,s))
    for i,p,code,s in defs:
        tok={'X0':r'\b[MAB]0\b','M1*':r'M1\*','FT':r'\b(FT|ft)\b'}.get(code,r'(?<![\w*])'+re.escape(code)+r'(?![\w])')
        first=next(j for j,(pp,ss) in enumerate(strs) if re.search(tok,ss))
        flag='' if first==i or first==i-1 else f'  FIRST at {strs[first][0]}'
        print(it['id'],code,p,flag)
