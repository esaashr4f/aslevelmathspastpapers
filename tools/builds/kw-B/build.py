import json,glob,importlib,sys,re,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'batches'))
R='/home/user/aslevelmathspastpapers/'
ids='F-first-principles F-suvat R-distance-midpoint R-triangle-area R-power-rule-diff R-tangent-normal R-stationary R-increasing R-power-rule-int R-definite-area R-newton-laws R-weight R-kinematics-calculus R-kin-graphs R-units-si T-intersections T-differentiate T-first-principles T-stationary-points T-optimisation T-integrate T-area T-force-diagram T-n2l T-connected-particles T-equilibrium T-suvat-problems T-variable-acceleration T-kin-graph V-intervals M-particle M-string-pulley M-smooth-rough M-air-resistance'.split()
ki={i['id']:i for i in json.load(open(R+'data/knowledge-index.json'))['items']}
kn={i['id']:i for i in json.load(open(R+'data/knowledge.json'))['items']}
tids={t['id'] for t in json.load(open(R+'data/templates.json'))['templates']}
an={}
for f in glob.glob(R+'analysis/p*-*.json'):
    a=json.load(open(f))
    for p in a.get('parts',[]): an[(a['paper'],a['slug'],p['q'])]=p
items=[]
for b in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/batches/b*.py')):
    m=importlib.import_module(os.path.basename(b)[:-3]); items+=m.ITEMS
errs=[]
def fam(c):
    c=c.upper()
    for f in ('M','A','B','E'):
        if c.startswith(f): return f
    return c
KEYS=["id","name","premises","concrete_case","derivation","statement","beyond_as","history","uses","working","worked_example","traps","reasoning_checks","questions"]
seen=set()
for it in items:
    i=it['id']
    if i in seen: errs.append('dup '+i)
    seen.add(i)
    if i not in ids: errs.append('not in group '+i)
    for k in KEYS:
        if k not in it: errs.append(f'{i} missing {k}')
    if set(it)-set(KEYS): errs.append(f'{i} extra keys {set(it)-set(KEYS)}')
    for p in it['premises']:
        if p['kind'] not in ('definition','convention','established result'): errs.append(f'{i} bad kind')
    if not any('⚠' in b for b in it['beyond_as']): errs.append(f'{i} no ⚠')
    if not all(b.startswith('⚠') for b in it['beyond_as']): errs.append(f'{i} beyond_as entry without ⚠')
    w=it['working']
    for k in ('what_examiners_expect','mark_lines','accepted_alternatives','refused','dr'):
        if k not in w: errs.append(f'{i} working missing {k}')
    parts={(p['paper'],p['slug'],p['q']) for p in ki[i]['parts']}
    for l in w['mark_lines']:
        e=l['evidence']; key=(e['paper'],e['slug'],e['q'])
        if key not in parts: errs.append(f'{i} evidence {key} not in index')
        elif l['mark'] not in ('M1','A1','B1','E1'): errs.append(f'{i} bad mark {l["mark"]}')
        else:
            codes={fam(m['code']) for m in an[key]['marking_points']}
            if 'M2' in [m['code'] for m in an[key]['marking_points']]: codes.add('M')
            if fam(l['mark']) not in codes: errs.append(f'{i} {key} mark {l["mark"]} not in scheme {codes}')
    for l in it['worked_example']['lines']:
        if l['mark'] not in ('','M1','A1','B1','E1'): errs.append(f'{i} we mark {l["mark"]}')
    for u in it['uses']:
        found=re.findall(r'template ([a-z0-9-]+)',u)
        for t in found:
            if t not in tids: errs.append(f'{i} bad template {t}')
        if not found: errs.append(f'{i} use without template: {u[:50]}')
    if it['questions']!=ki[i]['n_parts']: errs.append(f'{i} questions {it["questions"]}!={ki[i]["n_parts"]}')
    if it['name']!=kn[i]['name']: errs.append(f'{i} name mismatch')
    if len(it['reasoning_checks'])<2: errs.append(f'{i} few checks')
missing=[i for i in ids if i not in seen]
items.sort(key=lambda x: ids.index(x['id']))
out={"group":"B","items":items}
json.dump(out,open(R+'data/knowledge-working-B.json','w'),ensure_ascii=False,indent=1)
print('items',len(items),'missing',len(missing),missing)
print('\n'.join(errs) or 'no errors')
