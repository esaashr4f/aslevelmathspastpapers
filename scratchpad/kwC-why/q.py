import json,sys
for a in sys.argv[1:]:
    pap,slug,q=a.split(':')
    d=json.load(open(f'analysis/p{pap}-{slug}.json'))
    for p in d['parts']:
        if p['q']==q or (q.endswith('*') and p['q'].startswith(q[:-1])):
            print(a,'|',p['context'],'| ANS',p['answer'],'| MP',[m['point'] for m in p['marking_points']],'| G',p['guidance'],'| PIT',p.get('pitfalls'))
    try:
        e=json.load(open(f'analysis/examiners/p{pap}-{slug}.json'))
        for k in (e if isinstance(e,list) else e.get('questions',e.get('parts',[]))):
            if isinstance(k,dict) and str(k.get('q','')).startswith(q.rstrip('*')[:2]): print('   EX',json.dumps(k,ensure_ascii=False)[:600])
    except Exception as ex: print('  noex',ex)
