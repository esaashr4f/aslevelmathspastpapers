import json,sys
d=json.load(open(f'/home/user/aslevelmathspastpapers/analysis/p1-{sys.argv[1]}.json'))
for p in d['parts']:
    mp='; '.join(f"{m['code']}:{m['point']}" for m in p['marking_points'])
    g=p['guidance']; gs=' | '.join(x for k in ('allow','reject','notes') for x in g.get(k,[]))
    print(f"## {p['q']} [{p['marks']}m] {p['command_word']} dr={p['dr']} exact={p['exact']} hence={p['hence']} type={p['type']}")
    print('CTX:',p['context']); print('ANS:',p['answer']); print('MP:',mp)
    print('RES:',p['results_used'],'BOOK:',p['in_booklet'])
    if gs: print('G:',gs[:400])
