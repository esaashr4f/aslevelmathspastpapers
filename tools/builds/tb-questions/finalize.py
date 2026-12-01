import json, glob, collections, re, os
R = '/home/user/aslevelmathspastpapers/'
D = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(os.path.join(D, 'items.json')))
TYPES = ['calculate', 'solve', 'find-expression', 'find-equation', 'show-that', 'prove', 'sketch', 'hypothesis-test',
         'data-read', 'interpret', 'model-evaluate', 'explain', 'state', 'other']
MOVES = ['algebra', 'substitute', 'complete-square', 'discriminant', 'factor-theorem', 'hence-use', 'chain', 'choose-method',
         'model-translate', 'interpret-context', 'sketch-reason', 'differentiate', 'integrate', 'trig-identity', 'trig-rule', 'logs',
         'linearise', 'binomial-expansion', 'vectors', 'proof-structure', 'probability', 'calculator-dist', 'inference',
         'stats-measure', 'sampling', 'suvat', 'newton2', 'forces-resolve', 'kin-graph', 'units', 'accuracy', 'verify']
SRC = ['worked-example', 'exercise', 'mixed-practice', 'review', 'practice-paper']
out_items = []
for it in I:
    assert it['type'] in TYPES, it
    assert all(m in MOVES for m in it['moves']) and 1 <= len(it['moves']) <= 5, it
    assert it['difficulty'] in (1, 2, 3)
    note = it.get('note') or ''
    if not note:
        bits = []
        sec = it.get('_sec')
        if sec and it['source'] in ('worked-example', 'exercise') and not sec.startswith('Focus'):
            bits.append('§' + re.sub(r'^(\d+): ', r'\1 ', sec))
        if it.get('_drill'):
            bits.append('drill, %d sub-parts' % it.get('_nparts', 0))
        elif it.get('_nparts'):
            bits.append('%d parts' % it['_nparts'])
        if it.get('dr'):
            bits.append('DR')
        if re.search(r'\bhence\b', it.get('_text', ''), re.I):
            bits.append('hence')
        if re.search(r'Choose from|following options|Which of the following', it.get('_text', '')):
            bits.append('multiple choice')
        if it.get('exam_origin'):
            bits.append('real OCR legacy question')
        note = '; '.join(bits)
        note = ' '.join(note.split()[:15])
    o = {k: it[k] for k in ('page', 'chapter', 'source', 'label', 'type', 'moves', 'difficulty', 'marks_style', 'exam_origin')}
    o['exam_origin'] = re.sub(r'^© ', '© ', o['exam_origin']).strip() if o['exam_origin'] else None
    o['dr'] = bool(it.get('dr'))
    o['note'] = note
    out_items.append(o)


def pct(c, tot):
    return {k: round(100 * v / tot, 1) for k, v in sorted(c.items(), key=lambda x: -x[1])}


def shares(items, w=lambda x: 1):
    t, d, m, mp = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
    tot = 0
    for x in items:
        wt = w(x); tot += wt
        t[x['type']] += wt; d[str(x['difficulty'])] += wt
        for mv in x['moves']:
            m[mv] += wt / len(x['moves']); mp[mv] += wt
    return dict(types=pct(t, tot), difficulty=pct(d, tot), moves=pct(m, tot), moves_present=pct(mp, tot), n=tot)


summary = {'by_type': dict(collections.Counter(x['type'] for x in out_items).most_common()),
           'by_difficulty': {str(k): v for k, v in sorted(collections.Counter(x['difficulty'] for x in out_items).items())},
           'by_moves': dict(collections.Counter(m for x in out_items for m in x['moves']).most_common()),
           'by_source': {s: sum(1 for x in out_items if x['source'] == s) for s in SRC},
           'by_source_difficulty': {s: {str(k): sum(1 for x in out_items if x['source'] == s and x['difficulty'] == k) for k in (1, 2, 3)} for s in SRC},
           'with_exam_origin': sum(1 for x in out_items if x['exam_origin']), 'dr_items': sum(1 for x in out_items if x['dr'])}

# exams
EP = []
for f in glob.glob(R + 'analysis/p[12]-*.json'):
    d = json.load(open(f))
    for p in d['parts']:
        if not p.get('withdrawn'):
            EP.append(dict(p, paper=d['paper']))
stats = json.load(open(R + 'analysis/stats.json'))
ex_parts = shares(EP)
ex_parts['dr'] = round(100 * sum(1 for p in EP if p['dr']) / len(EP), 1)
book_all = shares(out_items)
book_all['dr'] = round(100 * summary['dr_items'] / len(out_items), 1)
exam_style = [x for x in out_items if x['source'] in ('mixed-practice', 'review', 'practice-paper')]
book_es = shares(exam_style)
book_es['dr'] = round(100 * sum(1 for x in exam_style if x['dr']) / len(exam_style), 1)
EA = json.load(open(os.path.join(D, 'exam_auto.json')))
ex_auto = shares([dict(type=r['auto_type'], difficulty=r['auto_d'], moves=r['auto_moves']) for r in EA])
ex_auto_h = shares([dict(type=r['human_type'], difficulty=r['human_d'], moves=r['human_moves']) for r in EA])
calib = {'exam_parts_matched': len(EA), 'type_agreement_pct': round(100 * sum(r['human_type'] == r['auto_type'] for r in EA) / len(EA), 1),
         'difficulty_exact_agreement_pct': round(100 * sum(r['human_d'] == r['auto_d'] for r in EA) / len(EA), 1),
         'difficulty_within_1_pct': round(100 * sum(abs(r['human_d'] - r['auto_d']) <= 1 for r in EA) / len(EA), 1),
         'human_difficulty_on_matched': ex_auto_h['difficulty'], 'auto_difficulty_on_matched': ex_auto['difficulty'],
         'human_types_on_matched': ex_auto_h['types'], 'auto_types_on_matched': ex_auto['types']}
by_src = {s: shares([x for x in out_items if x['source'] == s]) for s in SRC}


def row(key, k, marks_src):
    r = {key: k,
         'book_all_pct': book_all[{'type': 'types', 'difficulty': 'difficulty', 'move': 'moves'}[key]].get(k, 0.0),
         'book_exam_style_pct': book_es[{'type': 'types', 'difficulty': 'difficulty', 'move': 'moves'}[key]].get(k, 0.0),
         'exam_parts_pct': ex_parts[{'type': 'types', 'difficulty': 'difficulty', 'move': 'moves'}[key]].get(k, 0.0),
         'exam_marks_pct': marks_src.get(k, 0.0)}
    for s in SRC:
        r[s + '_pct'] = by_src[s][{'type': 'types', 'difficulty': 'difficulty', 'move': 'moves'}[key]].get(k, 0.0)
    r['exam_auto_parts_pct'] = ex_auto[{'type': 'types', 'difficulty': 'difficulty', 'move': 'moves'}[key]].get(k, 0.0)
    r['gap_book_minus_exam_parts'] = round(r['book_all_pct'] - r['exam_parts_pct'], 1)
    if key == 'move':
        r['book_all_present_pct'] = book_all['moves_present'].get(k, 0.0)
        r['exam_parts_present_pct'] = ex_parts['moves_present'].get(k, 0.0)
        r['book_exam_style_present_pct'] = book_es['moves_present'].get(k, 0.0)
        r['exam_auto_present_pct'] = ex_auto['moves_present'].get(k, 0.0)
    return r


comp_types = [row('type', t, stats['types']) for t in TYPES if t != 'other']
comp_diff = [row('difficulty', str(k), {str(a): b for a, b in stats['difficulty_all'].items()}) for k in (1, 2, 3)]
comp_moves = sorted([row('move', m, stats['moves']) for m in MOVES], key=lambda r: -abs(r['gap_book_minus_exam_parts']))
json.dump(dict(book_all=book_all, book_es=book_es, ex_parts=ex_parts, by_src=by_src), open(os.path.join(D, 'shares.json'), 'w'), indent=1)
doc = {'sampling': None, 'items': out_items, 'summary': summary,
       'comparison': {'basis': None, 'n': {'book_items': len(out_items), 'book_exam_style_items': len(exam_style), 'exam_parts': len(EP),
                                           'exam_marks': stats['marks']},
                      'types': comp_types, 'difficulty': comp_diff, 'moves': comp_moves,
                      'calibration': calib, 'dr_pct': {'book_all': book_all['dr'], 'book_exam_style': book_es['dr'], 'exam_parts': ex_parts['dr']},
                      'findings': []}}
json.dump(doc, open(os.path.join(D, 'questions.draft.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(summary)[:900])
print(calib)
for r in comp_types: print(r['type'], 'AUTO', r['exam_auto_parts_pct'], r['book_all_pct'], r['book_exam_style_pct'], r['exam_parts_pct'], r['exam_marks_pct'], '| WE', r['worked-example_pct'], 'EX', r['exercise_pct'], 'MP', r['mixed-practice_pct'], 'R', r['review_pct'], 'PP', r['practice-paper_pct'])
for r in comp_diff: print(r['difficulty'], 'AUTO', r['exam_auto_parts_pct'], r['book_all_pct'], r['book_exam_style_pct'], r['exam_parts_pct'], r['exam_marks_pct'], '| WE', r['worked-example_pct'], 'EX', r['exercise_pct'], 'MP', r['mixed-practice_pct'], 'R', r['review_pct'], 'PP', r['practice-paper_pct'])
for r in comp_moves: print(r['move'], 'AUTOpres', r['exam_auto_present_pct'], 'ESpres', r['book_exam_style_present_pct'], r['book_all_pct'], r['book_exam_style_pct'], r['exam_parts_pct'], r['exam_marks_pct'], 'present', r['book_all_present_pct'], r['exam_parts_present_pct'])
print('DR', doc['comparison']['dr_pct'])
