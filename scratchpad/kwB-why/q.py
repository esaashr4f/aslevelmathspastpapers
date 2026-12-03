import json,sys,os
# usage: q.py p slug qprefix ...
args=sys.argv[1:]
for i in range(0,len(args),3):
    p,slug,qq=args[i:i+3]
    f=f'analysis/p{p}-{slug}.json'
    d=json.load(open(f))
    for pt in d['parts']:
        if pt['q'].startswith(qq):
            print(f"## P{p} {slug} {pt['q']} dr={pt['dr']}: {pt['context']}")
            print('  ans:',pt['answer'])
            print('  mp:',' | '.join(f"{m['code']}: {m['point']}" for m in pt['marking_points']))
            print('  guid:',json.dumps(pt['guidance'],ensure_ascii=False))
            print('  pit:',pt['pitfalls'])
    e=f'analysis/examiners/p{p}-{slug}.json'
    if os.path.exists(e):
        ed=json.load(open(e))
        for k,v in ed['parts'].items():
            if k.startswith(qq): print(f'  ER {k}:',json.dumps({kk:v[kk] for kk in v if kk!='performance'},ensure_ascii=False))
