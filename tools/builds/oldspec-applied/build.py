import json,glob,os,re
from common import *
from parse import parse
REPO='/home/user/aslevelmathspastpapers'
CODES={'KC':'kinematics-calculus','SUVAT':'suvat-constant-acceleration','VT':'vt-graph-journey','TB':'two-bodies-meet-overtake',
'SS':'summary-statistics','VF':'vector-forces-equilibrium-n2l','CBL':'connected-bodies-in-line','VENN':'venn-two-way-conditional',
'CPP':'connected-particles-pulley','BP':'binomial-probability','SC':'scatter-correlation','SB':'string-breaks-then-suvat',
'KTD':'kinematics-total-distance','MA':'mechanics-model-assumptions','DD':'discrete-distribution-combined','BMV':'binomial-model-validity',
'SAMP':'sampling-methods','HIST':'histogram','OUT':'outliers-check','HT':'ht-binomial-test'}
OFF={'INC':'Inclined plane: resolving weight along/perpendicular to a slope (A level only, not H230)',
'MU':'Friction coefficient μ and limiting friction (A level only, not H230)',
'MOM':'Momentum, impulse and collisions (not in H230)',
'RES':'Resolving forces at angles / resultant by trigonometry (A level only, not H230)',
'GEO':'Geometric distribution (not in H230)',
'SPR':"Spearman's rank correlation (not in H230)",
'REG':'Calculating regression lines / least squares theory (not in H230)',
'PMCC':'Product-moment correlation coefficient calculation or properties (not in H230 AS)',
'PERM':'Permutations and combinations counting/probability (not in H230 statistics)',
'EVAR':'Expectation and variance of a discrete random variable (not in H230)',
'BINMV':'Binomial mean and variance np, np(1−p) (not in H230 AS)'}
tids={t['id'] for t in json.load(open(f'{REPO}/data/templates.json'))['templates']}
assert set(CODES.values())<=tids, set(CODES.values())-tids
MANUAL_PAGES={('S1','jun2005'):{'1':2,'2':2,'3':2,'4':3,'5':4,'6':5,'7':5}}
ann=load_ann(sorted(glob.glob('ann_*.txt')))
qs=[];papers=[];missing=[]
order=lambda s:(0,0) if s=='specimen' else (int(s[3:]), 0 if s.startswith('jan') else 1)
for unit in ['M1','S1']:
  for sess,f in sorted(files(unit),key=lambda x:order(x[0])):
    if (unit,sess) not in ann: missing.append((unit,sess)); continue
    base=os.path.basename(f)[:-4]
    pdf=f'past-papers/old-spec/{unit.lower()}-ocr/{base}.pdf'
    ms=pdf.replace('-qp---','-ms---')
    assert os.path.exists(f'{REPO}/{pdf}'),pdf
    msx= ms if os.path.exists(f'{REPO}/{ms}') else None
    P=parse(f); bylab={x['q']:x['page'] for x in P}
    A=ann[(unit,sess)]
    for i,a in enumerate(A):
      if (unit,sess) in MANUAL_PAGES: page=MANUAL_PAGES[(unit,sess)][re.match(r'\d+',a['q']).group()]
      elif a['q'] in bylab: page=bylab[a['q']]
      else: page=P[i]['page']
      on=a['on']
      rec={'unit':unit,'session':sess,'file':pdf,'ms_file':msx,'q':a['q'],'page':page,'marks':a['marks'],
           'on_spec':on,'off_reason':None if on else OFF[a['code']],
           'template':CODES[a['code']] if on and a['code'] else None,
           'difficulty':a['diff'] if on else None,'summary':a['summary']}
      if on: assert a['diff'] in (1,2,3),(unit,sess,a)
      assert len(rec['summary'].split())<=15,(rec['summary'])
      qs.append(rec)
    tot=sum(a['marks'] for a in A)
    papers.append((unit,sess,tot))
    if tot!=72: print('TOTAL',unit,sess,tot)
def qkey(r): 
    m=re.match(r'(\d+)',r['q']); return int(m.group(1))
# keep question order within paper
import itertools
out=[]
for k,g in itertools.groupby(qs,key=lambda r:(r['unit'],r['session'])):
    g=list(g); g.sort(key=qkey); out+=g
bt={}
for r in out:
    if not r['on_spec']: continue
    t=r['template'] or 'null'
    b=bt.setdefault(t,{'count':0,'marks':0,'difficulty':{'1':0,'2':0,'3':0},'questions':[]})
    b['count']+=1;b['marks']+=r['marks'];b['difficulty'][str(r['difficulty'])]+=1
    b['questions'].append(f"{r['unit']} {r['session']} {r['q']}")
bt=dict(sorted(bt.items(),key=lambda kv:-kv[1]['count']))
for t in sorted(tids):
    pass
non=sum(1 for r in out if r['on_spec']); nm=sum(r['marks'] for r in out if r['on_spec']); tm=sum(r['marks'] for r in out)
doc={'source':'OCR legacy (pre-2017) AS Mathematics 4728 Mechanics 1 and 4732 Probability & Statistics 1 question papers and mark schemes, specimen and Jan 2005 – Jun 2016, in past-papers/old-spec/m1-ocr and s1-ocr (model answers -ma- ignored; Delphis not included).',
'notes':('Every question part of every OCR M1/S1 question paper held (20 M1 + 20 S1; Jan 2006 has a mark scheme but no question paper so is omitted). '
 'on_spec judges whether the part can be answered with H230 AS content only (spec/outcomes.json). Off spec: momentum/impulse, friction coefficient μ, inclined planes, '
 'resolving forces at angles, geometric distribution, Spearman, pmcc/regression calculation, permutations/combinations counting, E(X)/Var(X) and binomial np/npq. '
 'Kept on spec: informal interpretation of correlation and using/criticising a regression line (interpolation, extrapolation, causation); perpendicular forces added as vectors; '
 'tree-diagram and without-replacement probability; binomial problems such as "k-th success on the n-th trial" that reduce to a binomial term times p. '
 'template is the best match in data/templates.json; difficulty 1–3 follows docs/schema-analysis.md. page is the PDF page number. '
 f'{len(out)} parts, {non} on spec ({nm} of {tm} marks).'),
'questions':out,'by_template':bt}
json.dump(doc,open(f'{REPO}/data/oldspec-applied.json','w'),ensure_ascii=False,indent=1)
print(len(papers),'papers',len(out),'parts',non,'on',nm,tm,'missing',missing)
for unit in ['M1','S1']:
    u=[r for r in out if r['unit']==unit]; print(unit,len(u),sum(r['on_spec'] for r in u), sum(r['marks'] for r in u if r['on_spec']), sum(r['marks'] for r in u))
for t in sorted(tids):
    if any(x['section']!='pure' and x['id']==t for x in json.load(open(f'{REPO}/data/templates.json'))['templates']):
        print(f"{t:40s}", bt.get(t,{}).get('count',0), bt.get(t,{}).get('difficulty'))
