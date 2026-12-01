"""Deterministic statistics over the per-part analysis -> analysis/stats.json. Run: python3 -I tools/stats.py"""
import collections as C, glob, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
spec = json.load(open(os.path.join(ROOT, 'spec/outcomes.json')))
gb = json.load(open(os.path.join(ROOT, 'grade-boundaries/h230.json')))
ORDER = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']
P = []
for f in glob.glob(os.path.join(ROOT, 'analysis/p[12]-*.json')):
    d = json.load(open(f))
    for p in d['parts']:
        if not p.get('withdrawn'): P.append(dict(p, paper=d['paper'], slug=d['slug']))
real = [p for p in P if p['slug'] != 'specimen']
sessions = {n: sorted({p['slug'] for p in real if p['paper'] == n}, key=ORDER.index) for n in (1, 2)}
tot = sum(p['marks'] for p in P)


def share(parts, key, first=False):
    c = C.Counter()
    for p in parts:
        v = p[key]
        vals = (v[:1] if first else v) if isinstance(v, list) else [v]
        for x in vals: c[x] += p['marks'] / (len(vals) if not first else 1)
    t = sum(p['marks'] for p in parts)
    return {k: round(100 * v / t, 1) for k, v in c.most_common()}


out = {'parts': len(P), 'marks': tot, 'papers': len({(p['paper'], p['slug']) for p in P})}
out['types'] = share(P, 'type')
out['difficulty'] = {n: share([p for p in P if p['paper'] == n], 'difficulty') for n in (1, 2)}
out['difficulty_all'] = share(P, 'difficulty')
out['moves'] = share(P, 'moves')
out['sections'] = {}
for p in P:  # marks by spec section (first code)
    sec = p['spec'][0][:4]
    out['sections'][sec] = out['sections'].get(sec, 0) + p['marks']
out['sections'] = {k: round(100 * v / tot, 1) for k, v in sorted(out['sections'].items(), key=lambda x: -x[1])}
# mark codes and AOs
codes, aos = C.Counter(), C.Counter()
for p in P:
    for m in p['marking_points']:
        c = re.sub(r'[^A-Z]', '', m['code'].replace('dep', ''))[:1] or '?'
        n = int(re.search(r'\d', m['code']).group()) if re.search(r'\d', m['code']) else 1
        codes[c] += n
        ao = (m.get('ao') or '').split(',')[0].split('/')[0].strip()
        if ao: aos[ao[:1]] += n
out['mark_codes'] = {k: round(100 * v / sum(codes.values()), 1) for k, v in codes.most_common()}
out['ao'] = {('AO' + k): round(100 * v / sum(aos.values()), 1) for k, v in sorted(aos.items())}
# flags
for flag in ('dr', 'hence', 'exact', 'scaffolded', 'lds'):
    out['flag_' + flag] = round(100 * sum(p['marks'] for p in P if p[flag]) / tot, 1)
# spec coverage across real sessions (both papers pooled; a session = slug)
allsess = sorted({p['slug'] for p in real}, key=ORDER.index)
cov = {}
for o in spec['outcomes']:
    hits = [p for p in real if o['code'] in p['spec']]
    ss = sorted({p['slug'] for p in hits}, key=ORDER.index)
    n = len(ss)
    cls = 'almost-every' if n >= len(allsess) - 1 else 'often' if n >= len(allsess) / 2 else 'sometimes' if n >= 2 else 'once' if n == 1 else 'never'
    cov[o['code']] = {'sessions': ss, 'n_sessions': n, 'parts': len(hits),
                      'marks': round(sum(p['marks'] / len(p['spec']) for p in hits), 1),
                      'primary_marks': sum(p['marks'] for p in hits if p['spec'][0] == o['code']), 'class': cls}
out['spec_coverage'] = cov
out['coverage_classes'] = C.Counter(v['class'] for v in cov.values())
out['sessions_counted'] = allsess
# stability: marks per section per session and spread
stab = {}
for n in (1, 2):
    rows = {}
    for s in sessions[n]:
        c = C.Counter()
        for p in real:
            if p['paper'] == n and p['slug'] == s: c[p['spec'][0][:4]] += p['marks']
        rows[s] = dict(c)
    secs = sorted({k for r in rows.values() for k in r})
    stab[n] = {sec: {'mean': round(sum(r.get(sec, 0) for r in rows.values()) / len(rows), 1),
                     'min': min(r.get(sec, 0) for r in rows.values()), 'max': max(r.get(sec, 0) for r in rows.values())}
               for sec in secs}
out['stability'] = stab
# new outcomes introduced each session (chronological, both papers)
seen, newby = set(), {}
for s in allsess:
    codes_s = {c for p in real if p['slug'] == s for c in p['spec']}
    newby[s] = sorted(codes_s - seen); seen |= codes_s
out['new_outcomes_by_session'] = {k: len(v) for k, v in newby.items()}
# hard marks per paper/session
out['hard_marks'] = {f'p{n}-{s}': sum(p['marks'] for p in P if p['paper'] == n and p['slug'] == s and p['difficulty'] == 3)
                     for n in (1, 2) for s in ['specimen'] + sessions[n]}
# grade boundary summary
b = gb['sessions']
out['boundaries'] = {s: v for s, v in b.items()}
out['boundary_A_range'] = [min(v['overall'][0] for v in b.values()), max(v['overall'][0] for v in b.values())]
json.dump(out, open(os.path.join(ROOT, 'analysis/stats.json'), 'w'), indent=1)
for k in ('parts', 'marks', 'types', 'difficulty', 'difficulty_all', 'sections', 'mark_codes', 'ao', 'coverage_classes',
          'new_outcomes_by_session', 'hard_marks', 'boundary_A_range'):
    print(k, out[k])
for f in ('dr', 'hence', 'exact', 'scaffolded', 'lds'): print(f, out['flag_' + f])
print('moves', dict(list(out['moves'].items())[:14]))
