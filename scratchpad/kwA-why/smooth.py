import json,re,sys,copy
SRC='data/knowledge-working-A.json'
d=json.load(open(SRC))
ABBREV=['s.f.','d.p.','e.g.','i.e.','etc.','approx.','vs.','max.','(c.']
def split(t):
    for a in ABBREV: t=t.replace(a,a.replace('.','\x00'))
    parts=re.split(r'(?<=[.!?])\s+',t)
    return [p.replace('\x00','.') for p in parts]
# canonical definitions: family -> (regex to detect def sentence, builder(code))
G='it is given for a correct method, even if a number goes wrong later.'
DEFS=[
 ('M', r'^\s*d?M\d[\w*]* is a method mark:.*$', lambda c: f'{c} is a method mark: it is given for a correct method, even if a number goes wrong later.'),
 ('A', r'^\s*A\d[\w*]* is an accuracy mark:.*$', lambda c: f'{c} is an accuracy mark: it is given for a correct answer or value, and only if the method mark it relies on was given.'),
 ('B', r'^\s*B\d[\w*]* is an independent mark:.*$', lambda c: f'{c} is an independent mark: it is given for a correct result on its own, with no method mark needed.'),
 ('E', r'^\s*E\d[\w*]* is an explanation mark:.*$', lambda c: f'{c} is an explanation mark: it is given for a reason or conclusion written in words.'),
 ('SC', r'^\s*SC means "special case".*$', lambda c: 'SC means "special case": a fixed, reduced mark the mark scheme allows for one particular incomplete answer.'),
 ('star', r'^\s*The star in \S+ means later marks depend on this one\.$', lambda c: f'The star in {c} means later marks depend on this one.'),
 ('dep', r'^\s*\S+ is a dependent mark:.*$', lambda c: f'{c} is a dependent mark: it is given only if the earlier starred mark it depends on was given.'),
 ('zero', r'^\s*A 0 after the letter, as in \S+, means that mark is not given\.$', lambda c: f'A 0 after the letter, as in {c}, means that mark is not given.'),
 ('num', r'^\s*The number after the letter counts the marks, so \S+ is worth \d marks\.$', lambda c: f'The number after the letter counts the marks, so {c} is worth {re.sub(r"\D","",c)[:1]} marks.'),
 ('FT', r'^\s*FT \(or ft\) means "follow-through".*$', lambda c: 'FT (or ft) means "follow-through": you can earn the mark with correct work that uses your own wrong earlier answer.'),
 ('cao', r'^\s*cao means "correct answer only".*$', lambda c: 'cao means "correct answer only": only this exact answer scores, with no follow-through from an earlier error.'),
 ('isw', r'^\s*isw means "ignore subsequent working".*$', lambda c: 'isw means "ignore subsequent working": once the correct answer is written, later wrong working does not lose the mark.'),
 ('BC', r'^\s*BC means "by calculator".*$', lambda c: 'BC means "by calculator": the value may come straight from a calculator function, with no working shown.'),
 ('AG', r'^\s*AG means "answer given".*$', lambda c: 'AG means "answer given": the answer is printed in the question, so the mark is for a complete, correct route to it.'),
 ('www', r'^\s*www means "without wrong working".*$', lambda c: 'www means "without wrong working": the answer scores only if no wrong step led to it.'),
 ('nfww', r'^\s*nfww means "not from wrong working".*$', lambda c: 'nfww means "not from wrong working": the answer scores only if no wrong step led to it.'),
 ('awrt', r'^\s*awrt means "anything which rounds to".*$', lambda c: 'awrt means "anything which rounds to" the stated value.'),
 ('oe', r'^\s*oe means "or equivalent".*$', lambda c: 'oe means "or equivalent": any form that is mathematically equal is accepted.'),
 ('soi', r'^\s*soi means "seen or implied".*$', lambda c: 'soi means "seen or implied": the mark is given if the value is written, or if later correct work shows you had it.'),
 ('MR', r'^\s*MR means "misread".*$', lambda c: 'MR means "misread": you copied a number from the question wrongly, and are marked on your version, usually with marks taken off.'),
 ('DR', r'^\s*DR means "detailed reasoning".*$', lambda c: 'DR means "detailed reasoning": the question says you must show detailed reasoning, so an answer from a calculator alone scores nothing.'),
 ('condone', r'^\s*(?:To )?condone means .*$', lambda c: 'To condone means the examiner lets that slip pass without losing a mark in that part.'),
]
OCC={
 'M': r'(?<![A-Za-z])d?M[1-9]\d*(?:ft|dep\*?|\*)?s?(?![a-z\d])',
 'A': r'(?<![A-Za-z])A[1-9]\d*(?:ft|\*)?s?(?![a-z\d])',
 'B': r'(?<![A-Za-z])B[1-9]\d*(?:ft|\*)?s?(?![a-z\d])',
 'E': r'(?<![A-Za-z])E[1-9]\d*(?:ft)?(?![a-z\d])',
 'dep': r'(?<![A-Za-z])(?:dM\d|[MABE]\d+dep\*?)(?![a-z\d])',
 'star': r'(?<![A-Za-z])[MABE]\d(?:dep)?\*',
 'zero': r'(?<![A-Za-z])[MABE]0(?![a-z\d])',
 'num': r'(?<![A-Za-z])[MABE][2-9](?![a-z\d])',
 'FT': r'(?<![A-Za-z])(?:FT|ft|Ft)(?![A-Za-z])',
 'cao': r'(?i)\bcao\b','isw': r'(?i)\bisw\b','BC': r'(?<!\d )(?<!and )(?<!× )(?<![\w])BC(?![\w])(?! ×)(?! sin)(?!²)(?! =)','SC': r'(?<![\w])SC\d?(?![\w])',
 'AG': r'(?<![\w])AG(?![\w])','www': r'(?i)\bwww\b','nfww': r'(?i)\bnfww\b','awrt': r'(?i)\bawrt\b','oe': r'(?i)\boe\b',
 'soi': r'(?i)\bsoi\b','MR': r'(?<![\w])MR(?![\w])','DR': r'(?<![\w])DR(?![\w])','condone': r'(?i)\bcondon(?:e|ed|es|ing)\b',
}
# display order of locations: list of (getter path, kind) ; kind 'prose' or 'mark' (mark field, attach to sibling why)
def locs(it):
    L=[]
    rc=it.get('reasoning_checks',[])
    if rc: L+= [(('reasoning_checks',0,'question'),'p'),(('reasoning_checks',0,'answer'),'p')]
    L.append((('concrete_case',),'p'))
    for i,_ in enumerate(it['premises']): L.append((('premises',i,'statement'),'p'))
    for i,_ in enumerate(it['derivation']): L.append((('derivation',i),'p'))
    L.append((('statement',),'p'))
    for i,_ in enumerate(it['beyond_as']): L.append((('beyond_as',i),'p'))
    L.append((('history',),'p'))
    w=it['working']
    for i,_ in enumerate(w['what_examiners_expect']): L.append((('working','what_examiners_expect',i),'p'))
    for i,_ in enumerate(w['mark_lines']): L+= [(('working','mark_lines',i,'mark'),'m'),(('working','mark_lines',i,'why'),'p')]
    for k in ['accepted_alternatives','refused']:
        for i,_ in enumerate(w[k]): L.append((('working',k,i),'p'))
    if w.get('dr'): L.append((('working','dr'),'p'))
    we=it['worked_example']
    L.append((('worked_example','question'),'p'))
    for i,l in enumerate(we['lines']): L+= [(('worked_example','lines',i,'mark'),'m'),(('worked_example','lines',i,'why'),'p')]
    L.append((('worked_example','answer'),'p'))
    for i,_ in enumerate(it['traps']): L.append((('traps',i),'p'))
    for i,_ in enumerate(it['uses']): L.append((('uses',i),'p'))
    for j in range(1,len(rc)): L+= [(('reasoning_checks',j,'question'),'p'),(('reasoning_checks',j,'answer'),'p')]
    return L
def get(o,p):
    for k in p: o=o[k]
    return o
def put(o,p,v):
    for k in p[:-1]: o=o[k]
    o[p[-1]]=v
report=[]
for it in d['items']:
    L=[(p,k) for p,k in locs(it) if isinstance(get(it,p),str)]
    present=set(); removed=[]
    # strip defs from prose
    sents={}
    for p,k in L:
        if k!='p': continue
        ss=split(get(it,p)); keep=[]
        for s in ss:
            hit=None
            for fam,rx,_ in DEFS:
                if re.match(rx,s.strip()): hit=fam;break
            if hit: present.add(hit); removed.append((p,s.strip()))
            else: keep.append(s)
        sents[p]=keep
    if not present: continue
    # find first occurrence per family, in display order, searching the stripped text
    inserts={}  # p -> {sentence_index: [defs]}
    for fam,rx,build in DEFS:
        if fam not in present: continue
        found=None
        for p,k in L:
            if k=='m':
                m=re.search(OCC[fam],get(it,p))
                if m: found=(p[:-1]+('why',),None,m.group(0),-1);break
            else:
                for si,s in enumerate(sents[p]):
                    m=re.search(OCC[fam],s)
                    if m: found=(p,si,m.group(0),m.start());break
                if found: break
        if not found:
            report.append((it['id'],fam,'NO USE FOUND - dropped')); continue
        p,si,code,pos=found
        code=re.sub(r'(\d)s$',r'\1',code)
        if fam=='M' and code.startswith('dM'): code=code
        txt=build(code)
        if fam in 'MABE' and re.match(r'[MABE]0$',code): pass
        if p not in sents: sents[p]=split(get(it,p))
        if si is None: si=len(sents[p])-1
        inserts.setdefault(p,{}).setdefault(si,[]).append((pos,txt))
        report.append((it['id'],fam,'/'.join(map(str,p)),si,code))
    for p,keep in sents.items():
        ins=inserts.get(p,{})
        out=[]
        for si,s in enumerate(keep):
            add=[t for _,t in sorted(ins.get(si,[]),key=lambda x:x[0])]
            if add and s.strip() and s.strip()[-1] not in '.!?': s=s.rstrip()+'.'
            if add and re.fullmatch(r'[A-Za-z]+\.',s.strip()) and any(a.lower().startswith(s.strip()[:-1].lower()+' means') for a in add):
                out+=add; continue
            out.append(s.strip())
            out+=add
        if not keep and ins: out=[t for _,t in sorted(sum(ins.values(),[]))]
        orig=get(it,p)
        if [x.strip() for x in split(orig)]==out: continue
        new=' '.join(x for x in out if x)
        put(it,p,new)
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for r in report: print(r)
