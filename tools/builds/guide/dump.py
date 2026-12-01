import json,glob,collections,sys
P={};E={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
    d=json.load(open(f))
    for p in d['parts']:
        p['paper']=d['paper'];p['slug']=d['slug'];P[(d['paper'],d['slug'],p['q'])]=p
for f in glob.glob('analysis/examiners/p*.json'):
    d=json.load(open(f))
    for q,v in d['parts'].items(): E[(d['paper'],d['slug'],q)]=v
NM=collections.defaultdict(list)
for n in (1,2):
    d=json.load(open(f'analysis/nearmiss/p{n}.json'))
    for it in d['items']:
        for r in it['refs']:
            k=(n,r['slug'],r['q'])
            if k in P: NM[P[k]['type']].append(it)
for t in sorted(set(p['type'] for p in P.values())):
    with open(f'{sys.argv[1]}/ev-{t}.txt','w') as o:
        for k,p in P.items():
            if p['type']!=t: continue
            e=E.get(k,{})
            o.write(f"\n## p{k[0]} {k[1]} {k[2]} [{p['marks']}] d{p['difficulty']} dr={p['dr']} ex={p['exact']} cw={p['command_word']} | {p['context']} | ans: {p['answer']}\n")
            o.write('  MP: '+' ; '.join(f"{m['code']} {m['point']}" for m in p['marking_points'])+'\n')
            g=p['guidance'];o.write(f"  G: allow={g['allow']} reject={g['reject']} notes={g['notes']}\n  PIT: {p['pitfalls']}\n")
            if e: o.write(f"  EX[{e['performance']}]: {e.get('what_went_wrong','')} | errs={e.get('common_errors')} | good={e.get('good_practice')} | fix={e.get('fix')}\n")
        o.write('\n\n#### NEARMISS\n')
        seen=set()
        for it in NM[t]:
            if it['id'] in seen: continue
            seen.add(it['id'])
            o.write(f"- {it['id']} [{it['category']}] {it['topic']}: LR={it['looks_right']} | WHY={it['why_lost']} | SCORE={it['what_scores']} | refs={[r['slug']+' '+r['q'] for r in it['refs']]}\n")
