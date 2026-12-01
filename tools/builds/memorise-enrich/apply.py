import json, copy, glob
import content_a, content_b, content_c
from common import ENTRIES

P = '/home/user/aslevelmathspastpapers/data/memorise.json'
d = json.load(open(P))
orig = copy.deepcopy(d)

bad = [k for k, v in ENTRIES.items() if not v['check']()]
assert not bad, bad

FIXES = {
  'trig-period-k': ("a sin x has amplitude |a|, range −a to a.", "a sin x has amplitude |a|, range −|a| to |a|.",
                    "For negative a, '−a to a' runs from a positive number down to a negative one; the range is −|a| to |a| (e.g. −3 sin x ranges from −3 to 3)."),
  'log-def': ("(a > 0, y > 0)", "(a > 0, a ≠ 1, y > 0)",
              "Base 1 must be excluded: 1ˣ = 1 for every x, so log₁ y is not defined."),
}
fixes = []
ids = []
for s in d['sections']:
    for c in s['cards']:
        ids.append(c['id'])
        if c['id'] in FIXES:
            old, new, why = FIXES[c['id']]
            assert c['back'].count(old) == 1, c['id']
            before = c['back']
            c['back'] = before.replace(old, new)
            fixes.append({'card': c['id'], 'field': 'back', 'before': before, 'after': c['back'], 'reason': why})
        e = ENTRIES[c['id']]
        c['why'] = e['why']
        c['beyond_as'] = e['beyond_as']
        c['reasoning_check'] = {'question': e['question'], 'answer': e['answer']}
assert len(ids) == 218 == len(set(ids)) and set(ids) == set(ENTRIES), (len(ids), set(ENTRIES) ^ set(ids))

out = {}
for key in d:
    out[key] = d[key]
    if key == 'intro':
        out['drill_modes'] = 'flip (recall) · reason (show why) · apply (reasoning check)'
out['fixes'] = fixes
json.dump(out, open(P, 'w'), ensure_ascii=False, indent=1)

# ---- validation ----
v = json.load(open(P))
idx = set()
for f in glob.glob('/home/user/aslevelmathspastpapers/analysis/p[12]-*.json'):
    a = json.load(open(f))
    for p in a['parts']:
        idx.add((a['paper'], a['slug'], p['q']))
nrefs = 0
for so, sn in zip(orig['sections'], v['sections']):
    assert {k: so[k] for k in so if k != 'cards'} == {k: sn[k] for k in sn if k != 'cards'}
    assert len(so['cards']) == len(sn['cards'])
    for co, cn in zip(so['cards'], sn['cards']):
        for k in co:
            if not (k == 'back' and co['id'] in FIXES):
                assert co[k] == cn[k], (co['id'], k)
        assert set(cn) == set(co) | {'why', 'beyond_as', 'reasoning_check'}
        assert isinstance(cn['why'], list) and 2 <= len(cn['why']) <= 6
        assert cn['beyond_as'] is None or cn['beyond_as'].startswith('⚠')
        for r in cn['refs']:
            assert (r['paper'], r['slug'], r['q']) in idx, r
            nrefs += 1
for k in ('intro', 'booklet', 'one_page'):
    assert orig[k] == v[k]
print('ok cards', sum(len(s['cards']) for s in v['sections']), 'refs checked', nrefs,
      'beyond notes', sum(1 for s in v['sections'] for c in s['cards'] if c['beyond_as']), 'fixes', len(v['fixes']))
print(list(v.keys()))
