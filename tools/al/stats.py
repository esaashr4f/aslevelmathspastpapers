"""Statistics over the analysed H240 papers. Writes analysis/al/stats.json. Each part's marks go to its main (first) spec code; sample papers are left out."""
import json, glob, re, collections as C, statistics as st
T = json.load(open('spec/topics-h240.json')); O = {o['code']: o for o in json.load(open('spec/outcomes-h240.json'))['outcomes']}
page = {c: t['id'] for t in T for c in t['codes']}; info = {t['id']: t for t in T}
P = {}
for f in sorted(glob.glob('analysis/al/parts/*.json')):
    s = f.split('/')[-1][:-5]; P[s] = json.load(open(f))['parts']; assert sum(p['marks'] for p in P[s]) == 100, s
real = [s for s in P if not s.endswith('specimen')]
marks = C.defaultdict(lambda: C.defaultdict(float)); codes = C.defaultdict(lambda: [0, 0.0]); strand = C.defaultdict(lambda: C.Counter()); new = C.Counter()
types = C.Counter(); tm = C.Counter(); cmd = C.Counter(); diff = C.defaultdict(C.Counter); sizes = []; dr = C.Counter(); tick = C.Counter()
for s in real:
    n = s[1]
    for p in P[s]:
        m = p['marks']; main = page[p['spec'][0]]; marks[main][s] += m
        for i, c in enumerate(p['spec']): codes[c][0] += 1; codes[c][1] += m if i == 0 else 0
        strand[n][info[main]['strand']] += m; new[n] += m * any(O[c]['stage'] == 2 for c in p['spec'])
        types[p['type']] += 1; tm[p['type']] += m; cmd[p['command_word'].replace(' (DR)','')] += 1; diff[n][p['difficulty']] += m; sizes.append(m)
        dr[s] += m * bool(p.get('dr')); tick[n] += m * bool(p.get('hence'))
sit = sorted({s[3:] for s in real}, key=lambda x: (x[-4:], x))
top = []
for t in T:
    d = marks[t['id']]; per = [sum(d.get(f'p{n}-{y}', 0) for n in '123' if f'p{n}-{y}' in P) for y in sit]
    top.append(dict(id=t['id'], title=t['title'], strand=t['strand'], marks=sum(d.values()), per_sitting=per, mean=round(st.mean(per), 1), low=min(per), high=max(per), sittings=sum(x > 0 for x in per), papers=len(d), by_paper={n: round(sum(v for k, v in d.items() if k[1] == n) / max(1, sum(s[1] == n for s in real)), 1) for n in '123'}))
top.sort(key=lambda x: -x['mean'])
N = {n: sum(s[1] == n for s in real) for n in '123'}
out = dict(papers=len(real), sittings=sit, parts=len(sizes), topics=top, strands={n: {k: round(v / N[n], 1) for k, v in strand[n].items()} for n in strand}, second_year={n: round(new[n] / N[n], 1) for n in new},
 difficulty={n: {str(k): round(v / N[n], 1) for k, v in sorted(diff[n].items())} for n in diff}, types=[[k, v, tm[k]] for k, v in types.most_common()], commands=cmd.most_common(), detailed_reasoning=dict(mean=round(st.mean(dr[s] for s in real), 1), papers=sum(dr[s] > 0 for s in real)),
 part_sizes=dict(sorted(C.Counter(sizes).items())), codes={c: codes[c] for c in O}, never=[c for c in O if codes[c][0] == 0])
json.dump(out, open('analysis/al/stats.json', 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    print(out['papers'], 'papers', out['parts'], 'parts', sit)
    for t in top: print(f"{t['title']:42}{t['strand'][:4]:5} mean {t['mean']:5} range {t['low']}-{t['high']}  in {t['sittings']}/{len(sit)}  {t['by_paper']} {t['per_sitting']}")
    for k in ('strands', 'second_year', 'difficulty', 'detailed_reasoning', 'part_sizes', 'never'): print(k, out[k])
    print(out['types'][:14]); print(out['commands'][:14])
