import json,sys
for i in sys.argv[1:]:
    print('=====',i)
    for l in open(f'packs/{i}.txt'):
        o=json.loads(l); r=o['ref']
        g=o['guid'] or {}
        s=f"P{r[0]} {r[1]} {r[2]} [{o['role']},{o['template']}{',DR' if o['dr'] else ''}] {o['context'][:160]} => {str(o['answer'])[:80]}\n   MP: {' | '.join(o['mp'] or [])[:600]}"
        if g.get('allow'): s+=f"\n   ALLOW: {' | '.join(g['allow'])[:300]}"
        if g.get('reject'): s+=f"\n   REJ: {' | '.join(g['reject'])[:300]}"
        if g.get('notes'): s+=f"\n   NOTE: {' | '.join(g['notes'])[:300]}"
        if o['er']: s+=f"\n   ER: {o['er']['summary'][:200]} ERR: {'; '.join(o['er']['common_errors'])[:200]}"
        print(s)
