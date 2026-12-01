"""Build classified items from units.json (+ overrides.json) -> items.json"""
import json, re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify import *
D = os.path.dirname(os.path.abspath(__file__))
U = json.load(open(os.path.join(D, 'units.json')))
OV = json.load(open(os.path.join(D, 'overrides.json'))) if os.path.exists(os.path.join(D, 'overrides.json')) else {}
PRI = ['prove', 'show-that', 'hypothesis-test', 'sketch', 'find-equation', 'solve', 'find-expression', 'model-evaluate',
       'interpret', 'explain', 'data-read', 'calculate', 'state', 'other']
VERB = r'\b(find|show|prove|solve|sketch|explain|state|calculate|write|express|hence|determine|draw|describe|identify|test|' \
       r'verify|use|work out|give|how|what|which|why|simplify|expand|factorise|differentiate|integrate|evaluate|estimate|suggest|comment|deduce|is|does|can)\b'
DR = r'detailed reasoning'
items = []


def chap(u):
    return u['chapter']


def mk(u, cmd, full, has_parts, drill=False, qpos=None, qn=None, label=None):
    ch = guess_chapter(full) if u['source'] in ('review', 'practice-paper') else (chap(u) or guess_chapter(full))
    sec = u['section'] or ''
    t = ctype(cmd, full, ch, sec)
    mv = cmoves(t, cmd, full, ch, sec, u['source'])
    d = cdiff(t, mv, cmd, full, u['source'], has_parts, drill, qpos, qn)
    mv = finalize_moves(t, mv, d, cmd, full, u['source'], has_parts)
    return dict(page=u['page'], chapter=ch if u['source'] in ('review', 'practice-paper') else u['chapter'], _ch=ch, source=u['source'], label=label or u['label'], type=t, moves=mv,
                difficulty=d, marks_style=bool(u.get('pp_marks') or u['source'] == 'practice-paper' or u['exam_origin']),
                exam_origin=u['exam_origin'], dr=bool(re.search(DR, full, re.I) or u.get('dr_group')), _text=cmd[:400], _ctx=full[:600])


# ---- worked examples: one item each; command from the statement (split by parts) ----
for u in U:
    if u['source'] != 'worked-example':
        continue
    st = u.get('stmt') or u['text'][:300]
    st = re.split(r'(?<=[.?])\s+(?=[A-Z][a-z]+ [a-z])', st)  # keep sentences
    st = ' '.join(st)[:450]
    parts = re.split(r'(?:^|\s)(?=[a-e] (?:[A-Z]|i ))', st)
    cmds = [p for p in parts if re.search(VERB, p, re.I)] or [st]
    # primary: highest-priority type among parts
    best = None
    for c in cmds:
        it = mk(u, c, st + ' ' + u['text'][:600], len(cmds) > 1)
        if best is None or PRI.index(it['type']) < PRI.index(best['type']):
            mv = best['moves'] if best else []
            best = it
            best['moves'] = list(dict.fromkeys(it['moves'] + mv))[:5]
        else:
            best['moves'] = list(dict.fromkeys(best['moves'] + it['moves']))[:5]
        best['difficulty'] = max(best['difficulty'], it['difficulty'])
    best['_text'] = st[:400]
    best['_sec'] = u['section']
    best['_nparts'] = len(cmds) if len(cmds) > 1 else 0
    items.append(best)

# ---- exercises: one item per question; all questions if <=6 else odd-numbered ----
ex = collections.OrderedDict()
for u in U:
    if u['source'] == 'exercise':
        ex.setdefault(u['group'], collections.OrderedDict()).setdefault(u['qnum'], []).append(u)
for g, qs in ex.items():
    n = len(qs)
    keep = [q for q in qs if n <= 6 or q % 2 == 1]
    for q in keep:
        us = qs[q]
        stem = us[0]['ctx'] if us[0]['part'] else us[0]['text']
        ptexts = [x['text'] for x in us if x['part']]
        verbs_in_parts = [p for p in ptexts if re.search(VERB, p, re.I) and len(p) > 25]
        drill = len(ptexts) >= 2 and not verbs_in_parts
        full = (stem + ' ' + ' '.join(ptexts)).strip()
        if verbs_in_parts and len(verbs_in_parts) >= 1:
            # non-drill parts: primary type by priority, difficulty = max, moves union
            best = None
            for p in verbs_in_parts + ([stem] if re.search(VERB, stem, re.I) and len(stem) > 25 else []):
                it = mk(us[0], p if p != stem else stem, full, True, False, (q - 1) / max(1, n - 1), n,
                        label='%s Q%d' % (g, q))
                if best is None or PRI.index(it['type']) < PRI.index(best['type']):
                    if best:
                        it['moves'] = list(dict.fromkeys(it['moves'] + best['moves']))[:5]
                        it['difficulty'] = max(it['difficulty'], best['difficulty'])
                    best = it
                else:
                    best['moves'] = list(dict.fromkeys(best['moves'] + it['moves']))[:5]
                    best['difficulty'] = max(best['difficulty'], it['difficulty'])
            best['_text'] = full[:400]
        else:
            best = mk(us[0], full, full, bool(ptexts), drill, (q - 1) / max(1, n - 1), n, label='%s Q%d' % (g, q))
        best['page'] = us[0]['page']
        best['_drill'] = drill
        best['_nparts'] = len(ptexts)
        best['_sec'] = us[0]['section']
        items.append(best)

# ---- MP / review / practice paper: one item per smallest part ----
for u in U:
    if u['source'] in ('mixed-practice', 'review', 'practice-paper'):
        if not u['text'].strip() and not u['ctx']:
            continue
        cmd = u['text'] if u['text'].strip() else u['ctx']
        it = mk(u, cmd, (u['ctx'] + ' ' + u['text']).strip(), u['part'] is not None)
        items.append(it)

seen = collections.Counter()
for it in items:
    seen[it['label']] += 1
    if seen[it['label']] > 1:
        it['label'] += '#%d' % seen[it['label']]
labs = {it['label'] for it in items}
dropme = set()
for it in items:
    if it['label'] + '#2' in labs:
        dropme.add(it['label'])
items = [it for it in items if it['label'] not in dropme]
for it in items:
    if it['label'].endswith('#2') and it['label'][:-2] in dropme:
        it['label'] = it['label'][:-2]
# ---- overrides: label -> {type, difficulty, moves, note} ----
for it in items:
    o = OV.get(it['label'])
    if o:
        for k in ('type', 'difficulty', 'moves', 'note', 'drop'):
            if k in o:
                it[k] = o[k]
items = [i for i in items if not i.get('drop')]
EXTRA = [dict(page=748, chapter=5, source='practice-paper', label='PP2 Q2(a)', type='sketch', moves=['sketch-reason'], difficulty=1,
              marks_style=True, exam_origin=None, dr=False, note='sketch transformed graph (text layer lost part label)', _text='', _ctx=''),
         dict(page=748, chapter=9, source='practice-paper', label='PP2 Q4(a)', type='find-expression', moves=['binomial-expansion', 'algebra'],
              difficulty=1, marks_style=True, exam_origin=None, dr=False, note='first four terms of binomial expansion', _text='', _ctx='')]
for e in EXTRA:
    k = next(n for n, it in enumerate(items) if it['label'] == e['label'][:-3] + ('(b)'))
    items.insert(k, e)
for it in items:
    it.setdefault('note', '')
json.dump(items, open(os.path.join(D, 'items.json'), 'w'), indent=0)
print(collections.Counter(i['source'] for i in items))
print(collections.Counter(i['type'] for i in items))
print(collections.Counter(i['difficulty'] for i in items))
