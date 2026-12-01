import json,sys,importlib.util,os
S=os.path.dirname(os.path.abspath(__file__))
E={}
for i in range(1,8):
    p=f'{S}/e{i}.py'
    if os.path.exists(p):
        g={}; exec(open(p).read(),g); E.update(g['E'])
OFF={"N":"Normal distribution (not in H230 AS)","P":"Poisson distribution (not in H230 AS)",
"C":"Continuous random variable / pdf (not in H230 AS)","SM":"Sampling distribution of the mean / Central Limit Theorem (not in H230 AS)",
"TM":"Hypothesis test on a mean (A level only, not H230 AS)","UV":"Unbiased estimates of population mean/variance (not in H230 AS)",
"NA":"Normal approximation (to binomial or Poisson) (not in H230 AS)","PA":"Poisson approximation to the binomial (not in H230 AS)",
"T2":"Type II error / power calculation (beyond the AS idea in spec 2.05c)","EX":"Binomial expectation np (not in H230 AS)",
"HG":"Selection without replacement needing combinations counting (hypergeometric) (not in H230 AS)"}
order=['specimen','jun2005','jun2006','jan2007','jun2007','jan2008','jan2009','jun2009','jan2010','jun2010','jan2011','jun2011','jan2012','jun2012','jan2013','jun2013','jun2014','jun2015','jun2016']
mon={'jan':'january','jun':'june'}
def fn(s,k):
    if s=='specimen': return f'past-papers/old-spec/s2-ocr/specimen-{k}---s2-ocr.pdf'
    return f'past-papers/old-spec/s2-ocr/{mon[s[:3]]}-{s[3:]}-{k}---s2-ocr.pdf'
NOTES=json.load(open(f'{S}/notes.json')) if os.path.exists(f'{S}/notes.json') else {}
Q=[]
for s in order:
    if s not in E: continue
    for (q,pg,m,k,t,d,summ,note) in E[s]:
        on=k=='ON'
        key=f'{s} {q}'
        Q.append(dict(unit="S2",session=s,file=fn(s,'qp'),ms_file=fn(s,'ms'),q=q,page=pg,marks=m,on_spec=on,
          off_reason=None if on else OFF[k],template=t if on else None,difficulty=d if on else None,summary=summ,
          note=(NOTES.get(key) or note or None)))
json.dump(Q,open(f'{S}/questions.json','w'),indent=1)
print(len(Q))
