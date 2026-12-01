import json,sys
slug,inf=sys.argv[1],sys.argv[2]
parts={}
for line in open(inf,encoding='utf-8'):
    line=line.strip()
    if not line or line.startswith('#'): continue
    f=[x.strip() for x in line.split('|',5)]
    assert len(f)==6,line
    sp=lambda s,sep:[x.strip() for x in s.split(sep) if x.strip()]
    for k,t in (('assumed',f[4]),('detail',f[5])):
        if len(t.split())>25: print('LONG',f[0],k,len(t.split()))
    parts[f[0]]={'needs':sp(f[1],','),'given':sp(f[2],';'),'new':sp(f[3],';'),'assumed':f[4],'detail':f[5]}
json.dump({'paper':2,'slug':slug,'parts':parts},open(f'/home/user/aslevelmathspastpapers/analysis/knowmap/p2-{slug}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('wrote',slug,len(parts))
