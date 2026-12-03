import json,re,sys,importlib.util,glob,os
D='data/knowledge-working-A.json'
d=json.load(open(D))
byid={it['id']:it for it in d['items']}
P={}
for f in sorted(glob.glob('scratchpad/kwA-why/p*.py')):
    spec=importlib.util.spec_from_file_location('m',f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    for k,v in m.P.items():
        assert k in byid,k
        P.setdefault(k,{}).update(v)
done=json.load(open('scratchpad/kwA-why/applied.json')) if os.path.exists('scratchpad/kwA-why/applied.json') else {}
n_app=n_rep=0
for iid,ed in P.items():
    it=byid[iid];w=it['working']
    for key,txt in ed.items():
        tag=key[0];i=key[1:]
        if tag=='d': cont,idx=w,'dr'
        else:
            cont={'e':w['what_examiners_expect'],'a':w['accepted_alternatives'],'r':w['refused'],'t':it['traps']}[tag];idx=int(i)
        mark=f'{iid}:{key}'
        if done.get(mark)==txt: continue
        old=cont[idx]
        if txt.startswith('+'):
            add=txt[1:].strip()
            assert add not in old, mark
            cont[idx]=old.rstrip()+' '+add; n_app+=1
        elif txt.startswith('='):
            new=txt[1:].strip()
            for c in re.findall(r'\[P[12] [^\]]+\]',old): assert c in new,(mark,c)
            for c in re.findall(r'\d+(?:\.\d+)?',old): assert c in new,(mark,c)
            cont[idx]=new; n_rep+=1
        else: raise Exception(mark)
        done[mark]=txt
json.dump(d,open(D,'w'),ensure_ascii=False,indent=1)
json.dump(done,open('scratchpad/kwA-why/applied.json','w'),ensure_ascii=False,indent=1)
print('appended',n_app,'replaced',n_rep,'total recorded',len(done))
