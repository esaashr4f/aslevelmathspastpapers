import json,sys
m=json.load(open('/home/user/aslevelmathspastpapers/data/map.json'))
N={n['id']:n for n in m['nodes']}
for i in sys.argv[1:]:
    n=N[i]; e=n['exam']
    print('\n=====',i,n['title'],'k=',n['knowledge'],'kw?')
    for k in ('what_to_write','mark_lines','accepted_alternatives','refused','detailed_reasoning'):
        for s in e[k]:
            if isinstance(s,dict): s=f"{s.get('line')} [{s.get('mark')}] ({s.get('why')}) {s.get('evidence')}"
            print(f"  [{k[:4]}] {str(s)[:260]}")
    for k in ('note','later_note'):
        if e.get(k): print('  ',k.upper(),e[k])
