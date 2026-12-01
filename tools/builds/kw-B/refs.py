import json,sys
seen=set()
for i in sys.argv[2:]:
    for l in open(f'packs/{i}.txt'): seen.add(tuple(json.loads(l)['ref']))
i=sys.argv[1]; print('=====',i)
for l in open(f'packs/{i}.txt'):
    o=json.loads(l); r=tuple(o['ref'])
    if r in seen: print(f"  (seen) P{r[0]} {r[1]} {r[2]} {o['role']} {o['template']}")
    else:
        g=o['guid'] or {}
        s=f"P{r[0]} {r[1]} {r[2]} [{o['role']},{o['template']}{',DR' if o['dr'] else ''}] {o['context'][:200]} => {str(o['answer'])[:100]}\n   MP: {' | '.join(o['mp'] or [])[:600]}"
        if g.get('allow'): s+=f"\n   ALLOW: {' | '.join(g['allow'])[:250]}"
        if g.get('reject'): s+=f"\n   REJ: {' | '.join(g['reject'])[:250]}"
        if g.get('notes'): s+=f"\n   NOTE: {' | '.join(g['notes'])[:250]}"
        if o['er']: s+=f"\n   ER: {o['er']['summary'][:200]} ERR: {'; '.join(o['er']['common_errors'])[:200]}"
        print(s)
