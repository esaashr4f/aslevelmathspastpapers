import json,re,sys,importlib.util,glob
F='data/knowledge-working-B.json'
d=json.load(open('scratchpad/kwB-why/orig.json'))
items={it['id']:it for it in d['items']}
def slot(it,k,i):
    w=it['working']
    if k=='E': return w['what_examiners_expect'],i
    if k=='A': return w['accepted_alternatives'],i
    if k=='R': return w['refused'],i
    if k=='T': return it['traps'],i
    if k=='DR': return w,'dr'
    if k=='ML': return w['mark_lines'][i],'why'
    if k=='WE': return it['worked_example']['lines'][i],'why'
    if k=='RC': return it['reasoning_checks'][i],'answer'
    raise KeyError(k)
TOK=re.compile(r"\d+(?:\.\d+)?|\b(?:jun|nov)\d{4}\b|specimen|\b[MABE]\d\*?|\bcao\b|\bisw\b|\boe\b|\bsoi\b|\bwww\b|\bBC\b|\bDR\b|\bSC\b|'[^']{1,60}'|\b[PQ]\d+\b")
bad=0;n=0
files=sys.argv[1:]
for f in files:
    spec=importlib.util.spec_from_file_location('m',f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    for (iid,k,i),new in m.NEW.items():
        c,key=slot(items[iid],k,i)
        old=c[key]
        lost=set(TOK.findall(old))-set(TOK.findall(new))
        if lost:
            print('LOST',iid,k,i,lost); bad+=1
        c[key]=new; n+=1
json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('applied',n,'bad',bad)
