import json,sys
d=json.load(open('data/knowledge-working-B.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for n,it in enumerate(d['items'][a:b],a):
    w=it['working']
    print(f'=== {n} {it["id"]} — {it["name"]}')
    for k,short in [('what_examiners_expect','E'),('accepted_alternatives','A'),('refused','R')]:
        for i,s in enumerate(w[k]): print(f'{short}{i}: {s}')
    if w['dr']: print('DR:',w['dr'])
    for i,s in enumerate(it['traps']): print(f'T{i}: {s}')
    print('ML marks/evidence:', '; '.join(f"{m['mark']} {m['evidence']['paper']}/{m['evidence']['slug']}/{m['evidence']['q']}" for m in w['mark_lines']))
