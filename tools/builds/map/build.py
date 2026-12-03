"""Build data/map.json from the content files c00..c99 in this folder.

Run: python3 tools/builds/map/build.py [--partial]
Then: python3 tools/builds/map/verify.py
"""
import glob, importlib, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
import lib  # noqa: E402

for f in sorted(glob.glob(os.path.join(HERE, 'c[0-9][0-9]_*.py'))):
    importlib.import_module(os.path.basename(f)[:-3])


def load(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as fh:
        return json.load(fh)


KN = load('data', 'knowledge.json')
KITEMS = {it['id']: it for it in KN['items']}
WORK = {}
for g in 'ABC':
    for it in load('data', f'knowledge-working-{g}.json')['items']:
        WORK[it['id']] = it
KIDX = {it['id']: it for it in load('data', 'knowledge-index.json')['items']}
TPL = {t['id']: t for t in load('data', 'templates.json')['templates']}
TECH = load('data', 'techniques.json')['lessons']
SPEC = {o['code']: o for o in load('spec', 'outcomes.json')['outcomes']}
MEMO = load('data', 'memorise.json')

FOUND = {f['id']: f for f in lib.FOUNDATIONS}
pkey = lambda p: (p['paper'], p['slug'], str(p['q']))
REF_RE = re.compile(r'\[P(\d) ([a-z]+\d*) ([^\]]+)\]')


def refs_in(text):
    return {(int(a), b, c.strip()) for a, b, c in REF_RE.findall(text)}


# ---------- evidence ----------
def node_parts(n):
    if n['tpl'] == []:
        return []
    out, seen = [], set()
    for k in n['k']:
        for p in KIDX.get(k, {}).get('parts', []):
            if n['tpl'] and p['template'] not in n['tpl']:
                continue
            if n['kw'] and not re.search(n['kw'], (p.get('context') or '') + ' ' + (p.get('detail') or ''), re.I):
                continue
            if pkey(p) in seen:
                continue
            seen.add(pkey(p))
            out.append(dict(p, knowledge=k))
    return out


NODES = lib.NODES
EVID = {n['id']: node_parts(n) for n in NODES}

# coverage fallback: every part of every knowledge item appears on at least one node that lists that item
for k, it in KIDX.items():
    holders = [n for n in NODES if k in n['k']]
    if not holders:
        continue
    covered = {pkey(p) for n in holders for p in EVID[n['id']] if p['knowledge'] == k or k in n['k']}
    missing = [p for p in it['parts'] if pkey(p) not in covered]
    if not missing:
        continue
    prim = [n for n in holders if n['k'][0] == k and n['tpl'] != []] or [n for n in holders if n['tpl'] != []] or holders
    tgt = prim[0]
    have = {pkey(p) for p in EVID[tgt['id']]}
    for p in missing:
        if pkey(p) not in have:
            EVID[tgt['id']].append(dict(p, knowledge=k))
            have.add(pkey(p))

sess_order = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']
for v in EVID.values():
    v.sort(key=lambda p: (sess_order.index(p['slug']) if p['slug'] in sess_order else 99, p['paper'], p['q']))

# ---------- dependency graph ----------
def because_ids(n):
    return [b for _, b in n['der']] + list(n['extra_deps'])


DEPS = {}
for n in NODES:
    ds = []
    for b in because_ids(n):
        if b not in ds:
            ds.append(b)
    DEPS[n['id']] = ds
NODE_BY = {n['id']: n for n in NODES}
USED_BY = defaultdict(list)
for n in NODES:
    for d in DEPS[n['id']]:
        if d in NODE_BY:
            USED_BY[d].append(n['id'])

# ---------- exam layer ----------
def exam_layer(n, parts):
    keys = {pkey(p) for p in parts}
    keys3 = {(a, b, c) for a, b, c in keys}
    ml, wt, alt, ref, dr = [], [], [], [], []
    for k in n['k']:
        w = WORK.get(k, {}).get('working', {})
        for m in w.get('mark_lines', []):
            e = m.get('evidence') or {}
            if (e.get('paper'), e.get('slug'), str(e.get('q'))) in keys and m not in ml:
                ml.append(dict(m, knowledge=k))
        for src, dst in (('what_examiners_expect', wt), ('accepted_alternatives', alt), ('refused', ref)):
            for s in w.get(src, []):
                txt = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
                if refs_in(txt) & keys3 and s not in dst:
                    dst.append(s)
        d = w.get('dr')
        if d and keys3 and isinstance(d, (str, list)):
            items = d if isinstance(d, list) else [d]
            for s in items:
                txt = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
                if refs_in(txt) & keys3 and s not in dr:
                    dr.append(s)
    tpls = []
    for p in parts:
        t = p['template']
        if t and t not in [x['id'] for x in tpls]:
            tpls.append({'id': t, 'name': TPL.get(t, {}).get('name', t)})
    techs = [l['id'] for l in TECH if {pkey(dict(q, q=str(q['q']))) for q in l.get('practice', [])} & keys]
    out = {
        'what_to_write': list(n['what']) + wt,
        'mark_lines': ml,
        'accepted_alternatives': alt,
        'refused': ref,
        'detailed_reasoning': dr,
        'templates': tpls,
        'techniques': techs,
    }
    if not parts:
        out['note'] = ('Not examined on its own. It is a step inside: ' +
                       ', '.join(NODE_BY[u]['title'] for u in USED_BY[n['id']][:8]) + '.') if USED_BY[n['id']] else 'Not examined on its own.'
    return out


def hist(n):
    h = n['hist']
    if h == 'K':
        return WORK.get(n['k'][0], {}).get('history')
    return h


AREA_LAYER = {
    'Number and proof': 1, 'Proof': 1, 'Indices and surds': 2, 'Algebra': 2, 'Quadratics': 2, 'Inequalities': 2,
    'Polynomials': 2, 'Graphs': 2, 'Transformations': 2, 'Coordinate geometry': 3, 'Circles': 3,
    'Binomial expansion': 2, 'Trigonometry': 4, 'Exponentials and logarithms': 5, 'Differentiation': 6,
    'Integration': 6, 'Vectors': 7, 'Sampling': 8, 'Data': 8, 'Probability': 8, 'Distributions': 8,
    'Hypothesis testing': 8, 'Large Data Set': 8, 'Units and kinematics': 9, 'Kinematics': 9, 'Forces': 9,
    'Modelling': 9, 'Exam conventions': 10,
}

out_nodes = []
for n in NODES:
    parts = EVID[n['id']]
    beyond = list(n['beyond'])
    if n['ib']:
        beyond += [b for b in WORK.get(n['k'][0], {}).get('beyond_as', []) if b not in beyond]
    prompt, h1, h2, h3, ans = n['tf']
    out_nodes.append({
        'id': n['id'], 'title': n['title'], 'area': n['area'], 'layer': AREA_LAYER.get(n['area'], 10),
        'knowledge': n['k'], 'spec': n['spec'],
        'try_first': {'prompt': prompt, 'hints': [h1, h2, h3], 'answer': ans},
        'derivation': [{'step': s, 'because': b,
                        'because_title': (NODE_BY[b]['title'] if b in NODE_BY else FOUND[b]['id'] if b in FOUND else None),
                        'because_kind': 'node' if b in NODE_BY else 'foundation' if b in FOUND else 'MISSING'}
                       for s, b in n['der']],
        'statement': n['statement'],
        'truth': {'statement': n['statement'], 'beyond_as': beyond, 'notes': n['notes'] or None},
        'exam': exam_layer(n, parts),
        'evidence': [{k: p.get(k) for k in ('paper', 'slug', 'q', 'marks', 'difficulty', 'template', 'context', 'detail', 'role', 'knowledge')} for p in parts],
        'marks': sum(p.get('marks') or 0 for p in parts),
        'history': hist(n),
        'depends_on': DEPS[n['id']],
        'used_by': USED_BY[n['id']],
        'skills': [],
        'verified_by': 'tools/builds/map/verify.py (Python/sympy check of every number in try_first and the derivation)' if n['chk'] else None,
    })

# ---------- order: Kahn, layer first, then downstream marks ----------
node_ids = [n['id'] for n in out_nodes]
OUT = {n['id']: n for n in out_nodes}
down = {}


def downstream(i, seen=None):
    if i in down:
        return down[i]
    tot = set([i])
    for u in USED_BY[i]:
        tot |= downstream(u)
    down[i] = tot
    return tot


for i in node_ids:
    downstream(i)
weight = {i: sum(OUT[j]['marks'] for j in down[i]) for i in node_ids}
indeg = {i: len([d for d in DEPS[i] if d in OUT]) for i in node_ids}
ready = [i for i in node_ids if indeg[i] == 0]
order = []
while ready:
    ready.sort(key=lambda i: (OUT[i]['layer'], -weight[i], node_ids.index(i)))
    i = ready.pop(0)
    order.append(i)
    for u in USED_BY[i]:
        indeg[u] -= 1
        if indeg[u] == 0:
            ready.append(u)
order_out = [{'pos': k + 1, 'id': i, 'title': OUT[i]['title'], 'area': OUT[i]['area'], 'layer': OUT[i]['layer'],
              'marks_here': OUT[i]['marks'], 'marks_downstream': weight[i]} for k, i in enumerate(order)]

# ---------- skills ----------
frozen = os.path.join(ROOT, 'tools', 'builds', 'skills', 'ids-frozen.txt')
skills_note = 'data/skills.json was not final (no ids-frozen.txt) when the Map was built; skills are empty.'
if os.path.exists(frozen):
    try:
        sk = load('data', 'skills.json')
        frozen_ids = {l.strip().split()[0] for l in open(frozen, encoding='utf-8') if l.strip() and not l.startswith('#')}
        byk = defaultdict(list)
        sk_tpl = {}
        for s in sk.get('skills', []):
            if s['id'] not in frozen_ids:
                continue
            sk_tpl[s['id']] = set(s.get('templates') or [])
            for k in s.get('knowledge', []) or []:
                kid = k if isinstance(k, str) else k.get('id')
                byk[kid].append(s['id'])
        for n in out_nodes:
            ntpl = {t['id'] for t in n['exam']['templates']}
            ss = []
            for k in n['knowledge']:
                for s in byk.get(k, []):
                    # share a knowledge id; when both sides name templates, they must also share one
                    if ntpl and sk_tpl.get(s) and not (ntpl & sk_tpl[s]):
                        continue
                    if s not in ss:
                        ss.append(s)
            n['skills'] = ss
        skills_note = 'Skills linked by shared knowledge ids (data/skills.json, frozen ids).'
    except Exception as e:  # pragma: no cover
        skills_note = f'Skill linking failed: {e}'

# ---------- plain list ----------
KIND_ORDER = [('F', 'Formulae booklet'), ('R', 'Results to recall'), ('T', 'Techniques'), ('V', 'Exam conventions'),
              ('S', 'Statistics conventions'), ('M', 'Modelling'), ('L', 'Large Data Set'), ('C', 'Calculator')]
memo_spec = defaultdict(list)
for sct in MEMO.get('sections', []):
    for c in sct.get('cards', []):
        for k in c.get('knowledge', []):
            for sp_ in c.get('spec', []):
                if sp_ not in memo_spec[k]:
                    memo_spec[k].append(sp_)


def item_spec(k):
    s = list(memo_spec.get(k, []))
    for n in NODES:
        if n['k'] and n['k'][0] == k:
            for c in n['spec']:
                if c not in s:
                    s.append(c)
    if not s:
        for p in KIDX.get(k, {}).get('parts', []):
            for c in TPL.get(p['template'], {}).get('spec', [])[:1]:
                if c not in s:
                    s.append(c)
    return sorted(s)


def copy_prompt(it, spec):
    return ("I'm studying OCR AS Level Maths (H230) on my own. Explain this from first principles: start from labelled premises "
            "(definition / convention / established result), then derive it one justified step at a time, flag with ⚠ anything "
            "that stops being true beyond AS, and end with a reasoning problem for me.\n\n"
            f"Topic: {it['name']}\nStatement: {it['text']}\nSpec codes: {', '.join(spec) if spec else 'none'}")


plain = []
for kind, label in KIND_ORDER:
    grp = {'kind': kind, 'label': label, 'description': KN['kinds'][kind], 'items': []}
    for it in KN['items']:
        if it['kind'] != kind:
            continue
        w = WORK.get(it['id'], {})
        spec = item_spec(it['id'])
        grp['items'].append({
            'id': it['id'], 'name': it['name'], 'statement': it['text'], 'booklet': it.get('booklet', False), 'spec': spec,
            'working': w.get('working'), 'worked_example': w.get('worked_example'), 'traps': w.get('traps', []),
            'questions': [{k: p.get(k) for k in ('paper', 'slug', 'q', 'marks', 'template', 'context', 'detail', 'role')}
                          for p in KIDX.get(it['id'], {}).get('parts', [])],
            'map_nodes': [n['id'] for n in NODES if it['id'] in n['k']],
            'copy_prompt': copy_prompt(it, spec),
        })
    plain.append(grp)

# ---- plain-language layer (tools/builds/map/plain/*.json, keyed by id; see docs/plain-writing.md) ----
import glob as _glob
PLAIN = {}
for _f in sorted(_glob.glob(os.path.join(ROOT, 'tools', 'builds', 'map', 'plain', '*.json'))):
    PLAIN.update(json.load(open(_f, encoding='utf-8')))
_ftitle = {k: v['title'] for k, v in PLAIN.items() if k.startswith('F-') and v.get('title')}
_ntitle = {n['id']: n.get('title') for n in out_nodes}
def _apply(rec, steps_key=None):
    ov = PLAIN.get(rec['id'])
    if not ov:
        return
    rec['plain'] = {k: v for k, v in ov.items() if k not in ('chk', 'steps')}
    if steps_key and ov.get('steps'):
        for st, ps in zip(rec.get(steps_key) or [], ov['steps']):
            if isinstance(st, dict):
                st['plain'] = ps
for _r in lib.FOUNDATIONS:
    _apply(_r)
    if _r['id'] in _ftitle:
        _r['title'] = _ftitle[_r['id']]
for _r in lib.IDEAS:
    _apply(_r)
for _r in out_nodes:
    _apply(_r, 'derivation')
    for st in _r.get('derivation') or []:
        if isinstance(st, dict) and st.get('because_kind') == 'foundation' and st.get('because') in _ftitle:
            st['because_title'] = _ftitle[st['because']]
def _why(w):
    r = {'id': w['id'], 'question': w['question'],
         'answer_steps': [{'step': s, 'because': b} if isinstance(s, str) else s for s, b in w['answer_steps']],
         'depends_on': w['depends_on']}
    _apply(r, 'answer_steps')
    for st in r['answer_steps']:
        b = st.get('because')
        if isinstance(b, str):
            st['because_title'] = _ftitle.get(b) or _ntitle.get(b) or b
    return r
partial = '--partial' in sys.argv
mp = {
    'partial': partial,
    'note': ('The Map: foundations → nodes (each with try-it-first, a derivation whose every step names the rule that justifies it, '
             'truth/⚠, exam layer and evidence), organising ideas, "why is it like that?" proofs, the learning order, and the plain list. '
             'Built by tools/builds/map/build.py; verified by tools/builds/map/verify.py. ' + skills_note),
    'counts': {'foundations': len(lib.FOUNDATIONS), 'nodes': len(out_nodes), 'ideas': len(lib.IDEAS),
               'why_like_that': len(lib.WHY), 'plain_list_items': sum(len(g['items']) for g in plain)},
    'view_toggle': {'views': ['map', 'list'], 'default': 'map', 'remember': 'per device (localStorage key "mapview")'},
    'foundations': lib.FOUNDATIONS,
    'ideas': lib.IDEAS,
    'nodes': out_nodes,
    'why_like_that': [_why(w) for w in lib.WHY],
    'order': order_out,
    'plain_list': plain,
}
with open(os.path.join(ROOT, 'data', 'map.json'), 'w', encoding='utf-8') as fh:
    json.dump(mp, fh, ensure_ascii=False, indent=1)
print(json.dumps(mp['counts']), 'partial' if partial else 'complete')
