import json,sys
d=json.load(open('data/knowledge-working-A.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for n,it in enumerate(d['items'][a:b],a):
    w=it['working']
    print(f'=== {n} {it["id"]} — {it["name"]}')
    for tag,lst in [('e',w['what_examiners_expect']),('a',w['accepted_alternatives']),('r',w['refused']),('t',it['traps'])]:
        for i,s in enumerate(lst): print(f'{tag}{i}: {s}')
    if w.get('dr'): print('d:',w['dr'])
