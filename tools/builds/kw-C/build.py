import json, re, sys, importlib
sys.path.insert(0, '.')
R = '/home/user/aslevelmathspastpapers/'
IDS = 'F-sd F-binomial-dist R-prob-rules R-stats-measures R-outliers R-histogram T-probability T-binomial-calc T-hypothesis-test T-critical-region T-data-diagrams T-stats-calc T-sampling-select V-exact V-accuracy V-show-that V-hence V-detailed-reasoning V-determine V-logic V-context S-sampling-terms S-sampling-methods S-binomial-conditions S-hypothesis-language S-correlation S-diagram-choice M-model-critique L-lds-structure L-lds-reasoning C-binomial C-stats-mode C-equation-solver'.split()
ki = {x['id']: x for x in json.load(open(R + 'data/knowledge-index.json'))['items']}
kn = {x['id']: x for x in json.load(open(R + 'data/knowledge.json'))['items']}
tids = {t['id'] for t in json.load(open(R + 'data/templates.json'))['templates']}
an = {}
def part_exists(p, s, q):
    k = (p, s)
    if k not in an:
        try:
            an[k] = {x['q'] for x in json.load(open(R + f'analysis/p{p}-{s}.json'))['parts']}
        except FileNotFoundError:
            an[k] = set()
    return q in an[k]

items = []
for mod in sys.argv[1:]:
    items += importlib.import_module(mod).ITEMS
errs = []
TOK = re.compile(r'^(?:[MABE]\d(?:dep|ft|FT|f)?\*?|SC|—)$')
seen = set()
for it in items:
    i = it['id']
    if i in seen: errs.append(f'{i}: duplicate')
    seen.add(i)
    if i not in IDS: errs.append(f'{i}: not in group')
    for k in ['id','name','premises','concrete_case','derivation','statement','beyond_as','history','uses','working','worked_example','traps','reasoning_checks']:
        if k not in it: errs.append(f'{i}: missing {k}')
    if it['name'] != kn[i]['name']: errs.append(f'{i}: name mismatch')
    for p in it['premises']:
        if p['kind'] not in ('definition','convention','established result','mark-scheme rule'): errs.append(f'{i}: bad kind {p["kind"]}')
    for b in it['beyond_as']:
        if not b.startswith('⚠'): errs.append(f'{i}: beyond_as without ⚠')
    used = [t for t in tids if t in ' '.join(it['uses'])]
    if ki[i]['n_parts'] and not used: errs.append(f'{i}: no template id in uses')
    w = it['working']
    for k in ['what_examiners_expect','mark_lines','accepted_alternatives','refused','dr']:
        if k not in w: errs.append(f'{i}: working missing {k}')
    allowed = {(p['paper'], p['slug'], p['q']) for p in ki[i]['parts']}
    for m in w['mark_lines']:
        for tok in m['mark'].split():
            if not TOK.match(tok): errs.append(f'{i}: bad mark token {tok}')
        ev = m['evidence']
        if ev is None:
            if allowed: errs.append(f'{i}: mark line without evidence: {m["line"][:40]}')
            continue
        key = (ev['paper'], ev['slug'], ev['q'])
        if key not in allowed: errs.append(f'{i}: evidence {key} not in index')
        if not part_exists(*key): errs.append(f'{i}: evidence {key} not in analysis')
    we = it['worked_example']
    if not we['question'].startswith('ORIGINAL'): errs.append(f'{i}: question not ORIGINAL')
    for l in we['lines']:
        for tok in l['mark'].split():
            if not TOK.match(tok): errs.append(f'{i}: bad line mark {tok}')
    if len(it['reasoning_checks']) < 3: errs.append(f'{i}: <3 reasoning checks')
    it['questions'] = ki[i]['n_parts']
    if not ki[i]['n_parts']:
        it['questions_note'] = 'No past-paper part in data/knowledge-index.json is tagged with this item.'

missing = [x for x in IDS if x not in seen]
print('items', len(items), 'missing', missing)
print('\n'.join(errs) or 'no errors')
order = {x: n for n, x in enumerate(IDS)}
items.sort(key=lambda x: order[x['id']])
out = {'group': 'C', 'items': items}
json.dump(out, open('knowledge-working-C.partial.json', 'w'), ensure_ascii=False, indent=1)
if not missing and not errs and '--write' in sys.argv[0:1] + sys.argv:
    pass
