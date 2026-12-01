import json,glob,os,re,runpy
R='/home/user/aslevelmathspastpapers/'
D=os.path.dirname(os.path.abspath(__file__))
IDS='F-binomial-series R-indices R-surds R-quadratic-formula R-discriminant R-completed-square R-factor-theorem R-inequality-rules R-proportion R-transformations R-curve-shapes R-line-equations R-parallel-perp R-circle-equation R-circle-properties R-trig-exact R-sine-rule R-cosine-rule R-trig-identities R-trig-graphs R-log-definition R-log-laws R-exp-derivative R-exp-graphs R-log-linear R-vector-magnitude R-vector-geometry T-expand-factorise T-simplify-fractions T-solve-quadratic T-complete-square T-simultaneous T-solve-inequality T-poly-division T-sketch-curve T-line-circle T-trig-equations T-triangle-solving T-exp-equations T-exp-modelling T-log-graph T-binomial-coefficient T-vectors T-proof-deduction T-proof-exhaustion T-counter-example'.split()
ki={i['id']:i for i in json.load(open(R+'data/knowledge-index.json'))['items']}
tpl={t['id'] for t in json.load(open(R+'data/templates.json'))['templates']}
TOK=re.compile(r'\[P([12]) ([a-z0-9]+) ([^\]]+)\]')
items={};errs=[];nref=0;refset=set()
for f in sorted(glob.glob(D+'/items/*.py')):
    it=runpy.run_path(f,init_globals={'null':None,'true':True,'false':False})['ITEM']; items[it['id']]=it
for i in IDS:
    if i not in items: continue
    it=items[i]; parts={(p['paper'],p['slug'],p['q']) for p in ki[i]['parts']}
    it['questions']=ki[i]['n_parts']
    req=['id','name','premises','concrete_case','derivation','statement','beyond_as','history','uses','working','worked_example','traps','reasoning_checks','questions']
    for k in req:
        if k not in it: errs.append(f'{i}: missing {k}')
    for p in it['premises']:
        if p['kind'] not in ('definition','convention','established result'): errs.append(f'{i}: bad kind {p}')
    w=it['working']
    for k in ['what_examiners_expect','mark_lines','accepted_alternatives','refused','dr']:
        if k not in w: errs.append(f'{i}: working missing {k}')
    for ml in w['mark_lines']:
        e=ml['evidence']; k=(e['paper'],e['slug'],e['q'])
        nref+=1; refset.add((i,)+k)
        if k not in parts: errs.append(f'{i}: bad evidence {k}')
        if not re.match(r'^(M|A|B|E)\d|^(M|A|B|E)1', ml['mark']): errs.append(f'{i}: odd mark {ml["mark"]}')
    s=json.dumps(it,ensure_ascii=False)
    for m in TOK.finditer(s):
        k=(int(m.group(1)),m.group(2),m.group(3)); nref+=1; refset.add((i,)+k)
        if k not in parts: errs.append(f'{i}: bad token {m.group(0)}')
    for u in it['uses']:
        for t in re.findall(r'\{([a-z0-9-]+)\}',u):
            if t not in tpl: errs.append(f'{i}: bad template {t}')
    if len(it['reasoning_checks'])<2: errs.append(f'{i}: few checks')
out={'group':'A','items':[items[i] for i in IDS if i in items]}
json.dump(out,open(R+'data/knowledge-working-A.json','w'),ensure_ascii=False,indent=1)
print('items',len(out['items']),'/',len(IDS),'refs',nref,'distinct',len(refset))
print('todo',[i for i in IDS if i not in items])
print('\n'.join(errs) or 'OK')
