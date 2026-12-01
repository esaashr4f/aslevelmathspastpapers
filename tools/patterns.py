"""Position/timing, topic links, content trends, question order, and a statistical outlook -> analysis/patterns.json
Run: python3 -I tools/patterns.py"""
import collections as C, glob, itertools, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ORDER = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']
spec = json.load(open(os.path.join(ROOT, 'spec/outcomes.json')))
SEC = spec['sections']
P = []
for f in glob.glob(os.path.join(ROOT, 'analysis/p[12]-*.json')):
    d = json.load(open(f))
    for i, p in enumerate(d['parts']):
        P.append(dict(p, paper=d['paper'], slug=d['slug'], idx=i, qn=int(re.match(r'\d+', p['q']).group())))
real = [p for p in P if p['slug'] != 'specimen']
out = {}
# 1. Position in the paper: split each paper into thirds by cumulative marks
pos = {n: C.defaultdict(lambda: C.Counter()) for n in (1, 2)}
for n in (1, 2):
    for s in {p['slug'] for p in real if p['paper'] == n}:
        parts = sorted([p for p in real if p['paper'] == n and p['slug'] == s], key=lambda p: p['idx'])
        cum = 0
        for p in parts:
            third = min(2, int(3 * cum / 75)); cum += p['marks']
            pos[n][third][p['difficulty']] += p['marks']
            pos[n][third]['section_' + p['section']] += p['marks']
out['position'] = {f'p{n}': {['first third', 'middle third', 'last third'][t]: dict(c) for t, c in sorted(pos[n].items())} for n in (1, 2)}
# hard marks by question number bucket within each section
qpos = C.defaultdict(C.Counter)
for p in real:
    secq = sorted({x['qn'] for x in real if x['paper'] == p['paper'] and x['slug'] == p['slug'] and x['section'] == p['section']})
    rank = secq.index(p['qn']) / max(1, len(secq) - 1)
    b = 'start' if rank < 0.34 else 'middle' if rank < 0.67 else 'end'
    qpos[f"p{p['paper']}-{p['section']}-{b}"][p['difficulty']] += p['marks']
out['position_by_section'] = {k: dict(v) for k, v in sorted(qpos.items())}
out['timing'] = {'minutes_per_mark': round(90 / 75, 2),
                 'section_minutes': {f'p{n}-{s}': round(90 * sum(p['marks'] for p in real if p['paper'] == n and p['section'] == s) /
                                                     sum(p['marks'] for p in real if p['paper'] == n), 1) for n in (1, 2) for s in 'AB'}}
# 2. Topic links: pairs of spec sections inside one part, and inside one question; weighted by marks, hard vs all
pair_part, pair_q, pair_hard = C.Counter(), C.Counter(), C.Counter()
for p in P:
    secs = sorted({c[:4] for c in p['spec']})
    for a, b in itertools.combinations(secs, 2):
        pair_part[(a, b)] += p['marks']
        if p['difficulty'] == 3: pair_hard[(a, b)] += p['marks']
qs = C.defaultdict(set)
for p in P:
    for c in p['spec']: qs[(p['paper'], p['slug'], p['qn'])].add(c[:4])
for k, secs in qs.items():
    for a, b in itertools.combinations(sorted(secs), 2): pair_q[(a, b)] += 1
fmt = lambda c: [{'a': a, 'b': b, 'a_title': SEC.get(a), 'b_title': SEC.get(b), 'value': v} for (a, b), v in c.most_common(20)]
out['links_within_part'] = fmt(pair_part); out['links_within_part_hard'] = fmt(pair_hard); out['links_within_question'] = fmt(pair_q)
# 3. Content trends: marks per section per session (both papers), early (2018-2021) vs recent (2022-2026)
sess = [s for s in ORDER if s != 'specimen']
by = C.defaultdict(C.Counter)
for p in real: by[p['slug']][p['spec'][0][:4]] += p['marks']
tot = {s: sum(by[s].values()) for s in sess}
early = [s for s in sess if s in ('jun2018', 'jun2019', 'nov2020', 'nov2021')]
recent = [s for s in sess if s not in early and s != 'jun2026']  # jun2026 has Paper 1 only
trend = {}
for sec in SEC:
    e = sum(by[s][sec] for s in early) / sum(tot[s] for s in early) * 100
    r = sum(by[s][sec] for s in recent) / sum(tot[s] for s in recent) * 100
    trend[sec] = {'title': SEC[sec], 'early_pct': round(e, 1), 'recent_pct': round(r, 1), 'change': round(r - e, 1),
                  'per_session': {s: by[s][sec] for s in sess}}
out['trends'] = dict(sorted(trend.items(), key=lambda x: -abs(x[1]['change'])))
# punch above/below weight: share of marks vs share of spec outcomes
n_out = C.Counter(o['section'] for o in spec['outcomes']); allm = sum(p['marks'] for p in real)
w = {}
for sec in SEC:
    m = sum(p['marks'] for p in real if p['spec'][0][:4] == sec) / allm
    o = n_out[sec] / len(spec['outcomes'])
    w[sec] = {'title': SEC[sec], 'marks_pct': round(100 * m, 1), 'outcomes_pct': round(100 * o, 1), 'ratio': round(m / o, 2) if o else None}
out['weight_vs_spec'] = dict(sorted(w.items(), key=lambda x: -(x[1]['ratio'] or 0)))
# 4. Question order: for each paper, the typical topic sequence (section of each question number)
seq = {}
for n in (1, 2):
    rows = {}
    for s in sess:
        qs_ = sorted({p['qn'] for p in real if p['paper'] == n and p['slug'] == s})
        if not qs_: continue
        rows[s] = [C.Counter(x['spec'][0][:4] for x in real if x['paper'] == n and x['slug'] == s and x['qn'] == q).most_common(1)[0][0] for q in qs_]
    seq[f'p{n}'] = rows
out['question_order'] = seq
# 5. Outlook: outcomes by frequency and how long since last examined (both papers pooled)
cov = json.load(open(os.path.join(ROOT, 'analysis/stats.json')))['spec_coverage']
look = []
for o in spec['outcomes']:
    c = cov[o['code']]; ss = c['sessions']
    last = max((sess.index(x) for x in ss), default=-1)
    gap = len(sess) - 1 - last if last >= 0 else None
    rate = len(ss) / len(sess)
    look.append({'code': o['code'], 'text': o['text'][:110], 'rate': round(rate, 2), 'n_sessions': len(ss),
                 'last_seen': sess[last] if last >= 0 else None, 'sessions_since': gap,
                 'flag': 'expected' if rate >= 0.75 else 'overdue' if (gap is not None and rate >= 0.3 and gap >= 3) else
                         'never-examined' if not ss else 'rare' if rate < 0.3 else 'regular'})
out['outlook'] = sorted(look, key=lambda x: (-(x['rate']), x['code']))
out['outlook_note'] = ('Statistical only: based on how often each outcome appeared in the 9 real sessions (June 2026 has Paper 1 only). '
                       'OCR can examine any outcome in any year; this is not a prediction of a specific paper.')
json.dump(out, open(os.path.join(ROOT, 'analysis/patterns.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out['position'], indent=0)); print(out['timing'])
print('pos by section', out['position_by_section'])
print('links hard', [(x['a_title'], x['b_title'], x['value']) for x in out['links_within_part_hard'][:8]])
print('links part', [(x['a_title'], x['b_title'], x['value']) for x in out['links_within_part'][:8]])
print('trends', [(v['title'], v['early_pct'], v['recent_pct'], v['change']) for v in list(out['trends'].values())[:8]])
print('weight', [(v['title'], v['marks_pct'], v['outcomes_pct'], v['ratio']) for v in out['weight_vs_spec'].values()])
print('order p1', out['question_order']['p1'].get('jun2025')); print('order p2', out['question_order']['p2'].get('jun2025'))
print('overdue', [(x['code'], x['n_sessions'], x['last_seen']) for x in out['outlook'] if x['flag'] == 'overdue'])
print('never', [x['code'] for x in out['outlook'] if x['flag'] == 'never-examined'])
