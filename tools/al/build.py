"""Build the A level app: python3 -I tools/al/build.py [outdir]. Output (app-al/dist) is not committed."""
import json, glob, os, sys, shutil, subprocess
out = sys.argv[1] if len(sys.argv) > 1 else 'app-al/dist'; [os.makedirs(f'{out}/{d}', exist_ok=True) for d in ('data/paper', 'data/topic', 'pdf')]
J = lambda f: json.load(open(f)); W = lambda f, d: json.dump(d, open(f'{out}/{f}', 'w'), ensure_ascii=False, separators=(',', ':'))
R = lambda f: open('app-al/src/' + f).read(); open(out + '/index.html', 'w').write(R('index.html').replace('/*CSS*/', R('style.css')).replace('/*JS*/', R('app.js').replace('</script', '<\\/script')))
topics = J('spec/topics-h240.json'); page = {c: t['id'] for t in topics for c in t['codes']}; reg = J('analysis/al/regions.json'); stats = {t['id']: t['mean'] for t in J('analysis/al/stats.json')['topics']}
order = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']; label = lambda s: 'Sample paper' if s == 'specimen' else {'jun': 'June ', 'nov': 'November '}[s[:3]] + s[3:]
wide = J('app-al/wide.json')  # pages where a question runs into the usual margins
notes = J('app-al/notes.json') if os.path.exists('app-al/notes.json') else {}
papers = []
for s in sorted(reg, key=lambda s: (order.index(s[3:]), s)):
    P = J(f'analysis/al/parts/{s}.json')['parts']; sol = J(f'analysis/al/solutions/{s}.json')['solutions']; e = f'analysis/al/examiners/{s}.json'; ex = J(e)['parts'] if os.path.exists(e) else {}
    papers.append(dict(id=s, paper=int(s[1]), slug=s[3:], label=label(s[3:]), order=order.index(s[3:]), parts=[dict(q=p['q'], marks=p['marks'], topic=p['topic'], t=list(dict.fromkeys(page[c] for c in p['spec'])), diff=p['difficulty']) for p in P]))
    def said(x):
        if not x: return None
        for k in ('summary', 'comment', 'what', 'note', 'text'): 
            if x.get(k): return x[k] if isinstance(x[k], str) else ' '.join(x[k])
        m = x.get('mistakes') or x.get('errors') or []; m = [i if isinstance(i, str) else i.get('what') or i.get('mistake') or i.get('text') or '' for i in m]; return ' '.join(m) or None
    for q, n in notes.get(s, {}).items(): sol[q]['dispute'] = sol[q].get('dispute') or n
    W(f'data/paper/{s}.json', dict(qp={**reg[s]['qp'], 'wide': wide.get(s, {})}, ms=reg[s]['ms'], sol={q: {k: v[k] for k in ('start', 'lines', 'answer', 'check', 'trap', 'alt', 'dispute') if v.get(k)} for q, v in sol.items()}, ex={q: said(v) for q, v in ex.items() if said(v)}))
    for k in ('qp', 'ms'):
        f = reg[s][k]['file']; shutil.copy('past-papers/ocr-a-h240/' + f, f'{out}/pdf/{f}')
first, cards, dr = [], [], ['window.DRILLS={};']; T = []
for t in topics:
    f = f"content/al/topics/{t['id']}.json"; o = dict(id=t['id'], title=t['title'], strand=t['strand'], needs=t['needs'], allnew=len(t['new']) == len(t['codes']), mean=stats[t['id']], sections=[], drills=[])
    if os.path.exists(f) and os.path.exists(f"content/al/drills/{t['id']}.js"):
        d = J(f); o['sections'] = [dict(id=s['id'], title=s['title']) for s in d['sections']]; d.pop('covers'); fm = d.pop('first'); rc = d.pop('recall'); W(f"data/topic/{t['id']}.json", d)
        first += [dict(x, id=f"{t['id']}-{i}", t=t['id']) for i, x in enumerate(fm)]; cards += [dict(x, id=f"{t['id']}-{i}", t=t['id']) for i, x in enumerate(rc)]
        j = f"content/al/drills/{t['id']}.js"; dr.append(f"DRILLS[{json.dumps(t['id'])}]=(()=>{{const module={{}};{open(j).read()}\nreturn module.exports}})();")
        o['drills'] = json.loads(subprocess.run(['node', '-e', f"console.log(JSON.stringify(require('./{j}').map(({{id,section,name,level}})=>({{id,section,name,level}}))))"], capture_output=True, text=True, check=True).stdout)
    T.append(o)
b = J('grade-boundaries/h240.json'); W('data/index.json', dict(topics=T, papers=papers, grades=['A*', 'A', 'B', 'C', 'D', 'E'], boundaries=b['sessions'], cards=[dict(id=c['id'], t=c['t']) for c in cards])); W('data/first.json', first); W('data/cards.json', cards); open(out + '/data/drills.js', 'w').write('\n'.join(dr))
n = [os.path.join(a, f) for a, _, c in os.walk(out) for f in c]; print(len(n), 'files', round(sum(map(os.path.getsize, n)) / 1e6, 1), 'MB;', sum(bool(t['sections']) for t in T), 'lessons,', len(first), 'first moves,', len(cards), 'cards')
