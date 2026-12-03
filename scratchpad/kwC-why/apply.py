import json,re,sys,glob
src='data/knowledge-working-C.json'
d=json.load(open('scratchpad/kwC-why/orig.json'))
byid={it['id']:it for it in d['items']}
NUM=re.compile(r'\d+(?:\.\d+)?')
CIT=re.compile(r"'[^']{2,}'|\"[^\"]{2,}\"")
changed=0;errs=0
for f in sorted(glob.glob('scratchpad/kwC-why/p_*.py')):
    ns={}; exec(open(f).read(),ns)
    for iid,patch in ns['P'].items():
        it=byid[iid]
        for path,new in patch.items():
            keys=[int(k) if k.isdigit() else k for k in path.split('/')]
            o=it
            for k in keys[:-1]: o=o[k]
            old=o[keys[-1]]
            if not isinstance(old,str): print('NOT STR',iid,path); errs+=1; continue
            from collections import Counter
            on=Counter(NUM.findall(old)); nn=Counter(NUM.findall(new))
            miss=[x for x in on if nn[x]<1]
            if miss: print('NUM MISSING',iid,path,miss); errs+=1
            for code in re.findall(r'\b(?:M1|A1|B1|B2|E1|M0|A0|SC|BC|DR|AG|FT|cao|isw|oe|soi|www)\b',old):
                if not re.search(r'\b'+code+r'\b',new): print('CODE MISSING',iid,path,code); errs+=1
            for q in re.findall(r"'[^']{3,}'",old):
                if q not in new: print('QUOTE MISSING',iid,path,q)
            if re.search(r'\b(just|simply|obviously|clearly|i\.e\.|e\.g\.)\b',new,re.I): print('BANNED',iid,path)
            o[keys[-1]]=new; changed+=1
print('changed',changed,'errs',errs)
if errs==0 or '--force' in sys.argv:
    json.dump(d,open(src,'w'),ensure_ascii=False,indent=1); print('written')
