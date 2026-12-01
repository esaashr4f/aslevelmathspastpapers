import json, glob, collections, re, sys, os
ROOT='/home/user/aslevelmathspastpapers'
HERE=os.path.dirname(os.path.abspath(__file__))
C={}
for fn in ('content_a.py','content_b.py'):
    exec(open(os.path.join(HERE,fn)).read())
P=[]; REF=set()
for f in sorted(glob.glob(ROOT+'/analysis/p[12]-*.json')):
    d=json.load(open(f))
    for p in d['parts']:
        REF.add((d['paper'],d['slug'],p['q']))
        if p.get('withdrawn'): continue
        p['paper']=d['paper'];p['slug']=d['slug'];P.append(p)
E={}
for f in glob.glob(ROOT+'/analysis/examiners/p*.json'):
    d=json.load(open(f))
    for q,v in d['parts'].items(): E[(d['paper'],d['slug'],q)]=v
tot=sum(p['marks'] for p in P)
T=collections.defaultdict(list)
for p in P: T[p['type']].append(p)
stats=json.load(open(ROOT+'/analysis/stats.json'))
FAM=[("Calculations",["calculate","solve","find-expression","find-equation"]),
     ("Given answers and proof",["show-that","prove"]),
     ("Statistical inference",["hypothesis-test"]),
     ("Words in context",["explain","interpret","state","model-evaluate"]),
     ("Graphs and data",["sketch","data-read"])]
assert sorted(t for _,ts in FAM for t in ts)==sorted(T), (sorted(T))
def code_marks(m):
    n=0
    for tok in m.split():
        mm=re.match(r'^[MABE](\d)',tok); assert mm, m; n+=int(mm.group(1))
    return n
def check_model(t,mod):
    s=sum(code_marks(l['mark']) for l in mod['lines'] if l['mark'])
    assert s==mod['marks'], (t,s,mod['marks'],mod['question'][:40])
    assert re.search(r'\[%d\]$'%mod['marks'],mod['question']), (t,mod['question'])
    for l in mod['lines']: assert l['text'] and l['why'], (t,l)
types=[]
for t,L in sorted(T.items(),key=lambda x:-sum(p['marks'] for p in x[1])):
    m=sum(p['marks'] for p in L)
    ev=[E[(p['paper'],p['slug'],p['q'])]['performance'] for p in L if (p['paper'],p['slug'],p['q']) in E]
    c=collections.Counter(ev)
    share=round(100*m/tot,1)
    assert share==stats['types'][t], (t,share,stats['types'][t])
    cw=collections.Counter(re.sub(r'\s*\(DR\)','',p['command_word']).strip() for p in L)
    pat=collections.Counter(' '.join(mp['code'] for mp in p['marking_points']) for p in L)
    x=C[t]
    for mod in [x['model']]+x.get('extra_models',[]): check_model(t,mod)
    ex=[]
    for (pp,sl,q) in x['examples']:
        assert (pp,sl,q) in REF, (t,pp,sl,q)
        ex.append({"paper":pp,"slug":sl,"q":q})
    assert 4<=len(ex)<=8, t
    exparts={(e['paper'],e['slug'],e['q']):None for e in ex}
    diffs=sorted({p['difficulty'] for p in L if (p['paper'],p['slug'],p['q']) in exparts})
    # cited refs in 'lost' must exist
    for line in x['lost']:
        for mm in re.finditer(r'p([12]) (jun\d{4}|nov\d{4}|specimen) ([0-9]+(?:\([a-z]+\))*(?:\([ivx]+\))?)',line):
            key=(int(mm.group(1)),mm.group(2),mm.group(3))
            assert key in REF, (t,key,line)
        # also bare follow-on refs like ', 12(c)(ii)' are not checked (same session)
    entry={"type":t,"label":x['label'],"share":share,"parts":len(L),"avg_marks":round(m/len(L),2),
        "marks":m,"reviewed":len(ev),
        "poor_rate":round(100*c['poor']/len(ev),1) if ev else None,
        "well_rate":round(100*c['well']/len(ev),1) if ev else None,
        "dr_parts":sum(p['dr'] for p in L),
        "difficulty_mix":{str(k):v for k,v in sorted(collections.Counter(p['difficulty'] for p in L).items())},
        "top_command_words":[[k,v] for k,v in cw.most_common(5)],
        "top_mark_patterns":[[k,v] for k,v in pat.most_common(3)],
        "recognise":x['recognise'],"what_to_write":x['what_to_write'],"model":x['model']}
    if x.get('extra_models'): entry["extra_models"]=x['extra_models']
    entry.update({"ms_awards":x['ms_awards'],"habits":x['habits'],"lost":x['lost'],"examples":ex,
                  "example_difficulties":diffs})
    types.append(entry)
    print(f"{t:16s} share={share:5.1f} parts={len(L):3d} avg={m/len(L):.2f} poor={entry['poor_rate']} well={entry['well_rate']} dr={entry['dr_parts']} exdiff={diffs}")
fams=[]
for name,ts in FAM:
    m=sum(p['marks'] for t in ts for p in T[t])
    fams.append({"name":name,"types":sorted(ts,key=lambda t:-sum(p['marks'] for p in T[t])),"share":round(100*m/tot,1)})
fams.sort(key=lambda f:-f['share'])
for f in fams: print(f)
out={"intro":("Every part of the 19 OCR H230 papers analysed (531 parts, 1,425 marks) is tagged with one of 13 question types; this guide takes them in order of the marks they carry and says, for each, what the mark scheme pays for and exactly what to write. "
              "Each entry gives the command words and usual mark pattern, a numbered recipe, an original model answer laid out line by line with the mark each line earns, the habits that score, and where real candidates lost marks, with references to the questions."),
     "notes":["share = % of all marks in the 19 papers; avg_marks = marks per part; poor_rate and well_rate = % of parts with an examiners' report rating ('reviewed' parts) judged poorly or well answered.",
              "The schema's 'other' type is never used in the analysis: every part fits one of the 13 types.",
              "DR = 'In this question you must show detailed reasoning': an answer without the working scores 0 or a special case. 'Determine' and 'Show that' remove the rule that a correct answer implies the method.",
              "A model line marked 'M1 A1' earns both marks on that line, as in the published schemes. All model questions are original and every number in them was checked by computation."],
     "source":"analysis/p*-*.json, analysis/nearmiss/p1.json, p2.json, analysis/examiners/*.json, analysis/stats.json",
     "families":fams,"types":types}
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
# reload & validate
o=json.load(open(sys.argv[1]))
assert [x['type'] for x in o['types']]==[x['type'] for x in sorted(o['types'],key=lambda y:-y['share'])]
print('OK', len(o['types']), 'types; total share', round(sum(x['share'] for x in o['types']),1), 'families', round(sum(f['share'] for f in o['families']),1))
