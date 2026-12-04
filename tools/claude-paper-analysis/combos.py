"""How real H230 papers combine topics: within questions, paper shape, how the pair shares topics,
rotation memory, features per paper. Writes analysis/combos.json."""
import json, collections, itertools, statistics as st, re
from elements import load_parts, qnum, ROOT
parts = load_parts()
SEC = json.load(open(ROOT + '/app/data/spec.json'))['sections']
def sec(code): return code[:4]
sessions = sorted({p["slug"] for p in parts.values() if p["paper"]==1} & {p["slug"] for p in parts.values() if p["paper"]==2})
out = {}
# ---- questions
Q = collections.defaultdict(list)
for k, p in parts.items(): Q[(p['paper'], p['slug'], int(qnum(p['q'])))].append(p)
qinfo = {}
for k, ps in Q.items():
    secs = collections.Counter()
    for p in ps:
        if p.get('spec'): secs[sec(p['spec'][0])] += p['marks']   # primary code of each part
    allsecs = {sec(c) for p in ps for c in (p.get('spec') or [])}
    qinfo[k] = dict(marks=sum(p['marks'] for p in ps), secs=secs, allsecs=allsecs, section=ps[0]['section'],
                    hard=sum(p['marks'] for p in ps if p['difficulty'] == 3), nparts=len(ps),
                    dr=any(p.get('dr') for p in ps), lds=any(p.get('lds') for p in ps),
                    show=any('show' in (p.get('command_word') or '').lower() for p in ps),
                    prove=any('prove' in (p.get('command_word') or '').lower() or p['type'] in ('proof',) for p in ps),
                    hence=any(p.get('hence') for p in ps), type=collections.Counter(p['type'] for p in ps))
# within-question combinations (primary codes) and all codes
pair = collections.Counter(); pair_all = collections.Counter(); nsec = []
for k, q in qinfo.items():
    s = sorted(q['secs']); nsec.append(len(s))
    for a, b in itertools.combinations(s, 2): pair[(a, b)] += 1
    for a, b in itertools.combinations(sorted(q['allsecs']), 2): pair_all[(a, b)] += 1
nq = len(qinfo)
out['within'] = dict(questions=nq,
    multi_section_primary=sum(1 for n in nsec if n > 1), mean_sections_primary=st.mean(nsec),
    mean_sections_any=st.mean(len(q['allsecs']) for q in qinfo.values()),
    top_pairs_primary=[(f'{a} {SEC[a]} + {b} {SEC[b]}', n) for (a, b), n in pair.most_common(15)],
    top_pairs_any=[(f'{a} {SEC[a]} + {b} {SEC[b]}', n) for (a, b), n in pair_all.most_common(15)],
    cross_section=sum(1 for q in qinfo.values() if q['section'] == 'B' and any(s.startswith('1.') for s in q['allsecs'])),
    sectionB_questions=sum(1 for q in qinfo.values() if q['section'] == 'B'))
# ---- paper shape
shape = {}
for paper in (1, 2):
    qs = {s: sorted((k, q) for k, q in qinfo.items() if k[0] == paper and k[1] == s) for s in sessions}
    qs = {s: v for s, v in qs.items() if v}
    def main(q): return q['secs'].most_common(1)[0][0] if q['secs'] else '?'
    firstA = collections.Counter(); lastA = collections.Counter(); firstB = collections.Counter(); lastB = collections.Counter()
    nA = []; nB = []; mA = []; mB = []; pos_big = []; hard = []; secmarks = collections.defaultdict(list)
    for s, v in qs.items():
        A = [q for k, q in v if q['section'] == 'A']; B = [q for k, q in v if q['section'] == 'B']
        firstA[main(A[0])] += 1; lastA[main(A[-1])] += 1; firstB[main(B[0])] += 1; lastB[main(B[-1])] += 1
        nA.append(len(A)); nB.append(len(B)); mA += [q['marks'] for q in A]; mB += [q['marks'] for q in B]
        big = max(range(len(v)), key=lambda i: v[i][1]['marks']); pos_big.append(big / (len(v) - 1))
        hard.append(sum(q['hard'] for k, q in v) / 75)
        c = collections.Counter()
        for k, q in v:
            for sct, m in q['secs'].items(): c[sct] += m
        for sct in SEC: secmarks[sct].append(c[sct])
        # marks-by-difficulty position: are hard marks at the end of each section?
    feats = collections.Counter()
    for s, v in qs.items():
        feats['dr_questions'] += sum(q['dr'] for k, q in v); feats['lds_questions'] += sum(q['lds'] for k, q in v)
        feats['show_questions'] += sum(q['show'] for k, q in v); feats['prove_questions'] += sum(q['prove'] for k, q in v)
        feats['hence_questions'] += sum(q['hence'] for k, q in v)
    ns = len(qs)
    shape[f'paper{paper}'] = dict(sessions=ns,
        questions_A=st.mean(nA), questions_B=st.mean(nB), marks_per_q_A=st.mean(mA), marks_per_q_B=st.mean(mB),
        max_q_marks=max(mA + mB), opens_A=[(f'{a} {SEC.get(a,a)}', n) for a, n in firstA.most_common(4)],
        ends_A=[(f'{a} {SEC.get(a,a)}', n) for a, n in lastA.most_common(4)],
        opens_B=[(f'{a} {SEC.get(a,a)}', n) for a, n in firstB.most_common(4)],
        ends_B=[(f'{a} {SEC.get(a,a)}', n) for a, n in lastB.most_common(4)],
        biggest_question_position=st.mean(pos_big), hard_share=[round(h, 2) for h in hard], hard_mean=st.mean(hard),
        per_session={k: round(v / ns, 2) for k, v in feats.items()},
        section_marks_mean={f'{s} {SEC[s]}': round(st.mean(v), 1) for s, v in secmarks.items() if st.mean(v) > 0},
        section_marks_range={f'{s} {SEC[s]}': (min(v), max(v)) for s, v in secmarks.items() if st.mean(v) > 0})
out['shape'] = shape
# ---- how the pair shares pure topics within a session
def secmarks(paper, s):
    c = collections.Counter()
    for k, q in qinfo.items():
        if k[0] == paper and k[1] == s:
            for sct, m in q['secs'].items():
                if sct.startswith('1.'): c[sct] += m
    return c
def overlap(a, b):
    A, B = set(a), set(b); return len(A & B) / len(A | B) if A | B else 0
pure = [s for s in SEC if s.startswith('1.')]
same = [overlap(secmarks(1, s), secmarks(2, s)) for s in sessions]
diff = [overlap(secmarks(1, s), secmarks(2, t)) for s in sessions for t in sessions if s != t]
corr = {}
for sct in pure:
    x = [secmarks(1, s)[sct] for s in sessions]; y = [secmarks(2, s)[sct] for s in sessions]
    try: corr[f'{sct} {SEC[sct]}'] = round(st.correlation(x, y), 2)
    except Exception: corr[f'{sct} {SEC[sct]}'] = None
both = collections.Counter(); one = collections.Counter()
for s in sessions:
    a, b = secmarks(1, s), secmarks(2, s)
    for sct in pure:
        if a[sct] >= 4 and b[sct] >= 4: both[sct] += 1
        elif a[sct] >= 4 or b[sct] >= 4: one[sct] += 1
out['pair'] = dict(overlap_same_session=st.mean(same), overlap_other_sessions=st.mean(diff), correlation_p1_vs_p2=corr,
    pure_marks_split={f'{s} {SEC[s]}': dict(p1=round(st.mean(secmarks(1, x)[s] for x in sessions), 1),
                      p2=round(st.mean(secmarks(2, x)[s] for x in sessions), 1), both_papers_4plus=both[s], one_paper_only=one[s]) for s in pure})
# ---- rotation memory
order = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']
def subs(s):
    return {c for p in parts.values() if p['slug'] == s for c in (p.get('spec') or [])}
rec = []; base = []
allc = set().union(*[subs(s) for s in order])
for a, b in zip(order, order[1:]):
    A, B = subs(a), subs(b)
    if A: rec.append(len(A & B) / len(A))
    base.append(len(B) / len(allc))
out['rotation'] = dict(p_recur_next=st.mean(rec), base_rate=st.mean(base))
# trend of hard share
out['trend_hard'] = {s: round(sum(q['hard'] for k, q in qinfo.items() if k[1] == s) / 150, 2) for s in order}
json.dump(out, open(ROOT + '/analysis/combos.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False)[:9000])
