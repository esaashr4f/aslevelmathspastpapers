"""Greedy coverage baseline: best collage of real questions.
  unconstrained by budget, and constrained to the real H230 format (each paper 75 marks:
  ~50 Pure from that paper's Section A, ~25 from its Section B)."""
import json, collections, sys
from elements import tags, weights, score, W, qnum, ROOT
parts, T = tags(); w = weights(parts, T)
# units = whole questions
units = collections.defaultdict(list)
for k, p in parts.items(): units[(k[0], qnum(k[1]))].append(k)
def unit_info(u):
    ks = units[u]; m = sum(parts[k]['marks'] for k in ks)
    el = {c: set().union(*[T[k][c] for k in ks]) for c in W}
    return dict(marks=m, el=el, paper=parts[ks[0]]['paper'], section=parts[ks[0]]['section'])
UI = {u: unit_info(u) for u in units}
def gain(cov, u):
    return sum(W[c] * sum(w[c][e] for e in UI[u]['el'][c] - cov[c]) / sum(w[c].values()) for c in W)
def greedy(budget, allowed, cov=None):
    cov = cov or {c: set() for c in W}; used = 0; pick = []
    while True:
        best = max((u for u in allowed if u not in pick and used + UI[u]['marks'] <= budget),
                   key=lambda u: gain(cov, u) / UI[u]['marks'], default=None)
        if best is None or gain(cov, best) <= 0: break
        pick.append(best); used += UI[best]['marks']
        for c in W: cov[c] |= UI[best]['el'][c]
    return pick, cov, used
out = {'unconstrained': [], 'format': {}}
print('Unconstrained (any real question):')
for b in (75, 100, 150, 200, 300):
    pick, cov, used = greedy(b, list(UI))
    s, per = score(cov, w); out['unconstrained'].append(dict(budget=b, overall=s, per=per))
    print(f'  {b:3} marks: {s:.1%}  ' + '  '.join(f'{c} {v:.0%}' for c, v in per.items()))
# real format: each paper 75 marks = Section A <=50 pure from that paper, Section B <=25(+1) from that paper
cov = {c: set() for c in W}; allpick = []
for paper in (1, 2):
    for sec, b in (('A', 50), ('B', 26)):
        allowed = [u for u in UI if UI[u]['paper'] == paper and UI[u]['section'] == sec]
        pick, cov, used = greedy(b, allowed, cov); allpick += pick
        out['format'][f'p{paper}{sec}'] = dict(marks=used, questions=[f'{u[0]} Q{u[1]}' for u in pick])
s, per = score(cov, w)
out['format']['overall'] = s; out['format']['per'] = per
print(f'Real format (2 x 75 marks, sections respected): {s:.1%}  ' + '  '.join(f'{c} {v:.0%}' for c, v in per.items()))
for k, v in out['format'].items():
    if isinstance(v, dict) and 'questions' in v: print(' ', k, v['marks'], v['questions'])
json.dump(out, open(ROOT + '/analysis/claude-paper-baseline.json', 'w'), indent=1)
