import json,sys
d=json.load(open(f'/home/user/aslevelmathspastpapers/analysis/p2-{sys.argv[1]}.json'))
for p in d['parts']:
    print(f"== {p['q']} [{p['marks']}] {p['topic']} | type={p['type']} cw={p.get('command_word')} dr={p['dr']} exact={p['exact']} hence={p['hence']} lds={p['lds']}")
    print('  C:',p['context'])
    print('  A:',p['answer'])
    print('  MP:','; '.join(f"{m['code']} {m['point']}" for m in p['marking_points']))
    print('  R:',p['results_used'],'B:',p['in_booklet'])
    n=p['guidance'].get('notes',[])
    if n: print('  N:',' | '.join(n)[:250])
