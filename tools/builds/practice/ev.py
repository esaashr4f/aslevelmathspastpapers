import json,sys,os
R='/home/user/aslevelmathspastpapers/'
t={x['id']:x for x in json.load(open(R+'data/templates.json'))['templates']}
for tid in sys.argv[1:]:
    x=t[tid]; s=x['stats']
    print('#####',tid,'parts',s['parts'],'poor',s['poor_rate'],'diff',s['avg_difficulty'])
    print('traps:',x['traps'])
    for ins in x['instances']:
        f=R+f"analysis/examiners/p{ins['paper']}-{ins['slug']}.json"
        a=json.load(open(R+f"analysis/p{ins['paper']}-{ins['slug']}.json"))
        ctx=[p for p in a['parts'] if p['q']==ins['q']]
        c=ctx[0]['context'][:200] if ctx else ''
        er=''
        if os.path.exists(f):
            e=json.load(open(f)); pp=e['parts'].get(ins['q'])
            if pp: er=pp.get('performance','')+': '+pp.get('summary','')[:250]
        print(f" p{ins['paper']} {ins['slug']} {ins['q']} | {c} || {er}")
