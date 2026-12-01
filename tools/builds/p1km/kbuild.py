import json,sys,os
here=os.path.dirname(os.path.abspath(__file__))
slug=sys.argv[1]
parts={}
for line in open(os.path.join(here,f'{slug}.txt'),encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip() or line.startswith('#'): continue
    f=line.split('|')
    assert len(f)==6,(line,len(f))
    q,needs,given,new,assumed,detail=[x.strip() for x in f]
    for k,t in (('assumed',assumed),('detail',detail)):
        if len(t.split())>25: print('LONG',q,k,len(t.split()))
    assert q not in parts,q
    parts[q]={'needs':needs.split(),'given':[x.strip() for x in given.split(';') if x.strip()],
              'new':[x.strip() for x in new.split(';') if x.strip()],'assumed':assumed,'detail':detail}
out=f'/home/user/aslevelmathspastpapers/analysis/knowmap/p1-{slug}.json'
json.dump({'paper':1,'slug':slug,'parts':parts},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('wrote',out,len(parts))
