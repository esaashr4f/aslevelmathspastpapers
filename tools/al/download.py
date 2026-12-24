"""Download the OCR A Level Mathematics A (H240) papers, mark schemes, examiners' reports and specification, and check each one."""
import subprocess as sp, re, sys, json, pathlib
from concurrent.futures import ThreadPoolExecutor as TP
R=pathlib.Path(__file__).resolve().parents[2]; P=R/'past-papers/ocr-a-h240'; O='https://www.ocr.org.uk/Images/'
N={1:'pure-mathematics',2:'pure-mathematics-and-statistics',3:'pure-mathematics-and-mechanics'}
# session: ids for papers 1-3 of question paper, answer book, mark scheme, examiners' report
S={'jun2018':((535607,535611,535617),(535608,535616,535618),(535621,535622,535623),(537970,537971,537972)),
'jun2019':((621197,621199,621201),(621196,621198,621200),(621389,621390,621391),(622883,622884,622885)),
'nov2020':((643526,643528,643530),(643525,643527,643529),(643532,643533,643534),(650724,650725,650726)),
'nov2021':((667253,667255,667257),(667252,667254,667256),(667259,667260,667261),(670936,670937,670938)),
'jun2022':((676845,676847,676849),(676844,676846,676848),(677005,677006,677007),(687931,687930,687929)),
'jun2023':((703866,703868,703870),None,(704008,704009,704010),(703511,703510,703509)),
'jun2024':((726654,726656,726658),None,(726795,726796,726797),(726298,726297,726296)),
'jun2025':((752329,752331,752333),None,(752469,752470,752471),(751977,751976,751975))}
K=(('qp','question-paper'),('ab','question-paper'),('ms','mark-scheme'),('er','examiners-report')); J=[]
for s,t in S.items():
    for (k,w),ids in zip(K,t):
        for p,i in enumerate(ids or (),1):
            tail=N[p]+('-answer-booklet' if k=='ab' and i==535616 else '-answer-book' if k=='ab' else '-' if i in(537970,650724,670936) else '')
            J.append((f'p{p}-{s}-{k}.pdf',f'{O}{i}-{w}-{tail}.pdf'))
for p in N: J.append((f'p{p}-specimen-qpms.pdf',f'{O}{308723+p}-unit-h240-0{p}-{N[p]}-sample-assessment-material.pdf'))
E='https://www.exampaperspractice.co.uk/wp-content/uploads/OCR-A-Level-Mathematics-'
for p in N:  # third-party copies, never committed
    for k,w in(('qp','Question-paper'),('ms','Mark-scheme')): J.append((f'p{p}-jun2026-{k}.pdf',f'{E}{w}-June-2026-H240-0{p}.pdf'))
def get(j):
    n,u=j; d=P/n
    if not d.exists() or d.read_bytes()[:4]!=b'%PDF':
        sp.run(['curl','-sL','-m','80','--retry','2','-o',str(d),u])
        if not d.exists() or d.read_bytes()[:4]!=b'%PDF': d.unlink(missing_ok=True); return n,'MISSING',u
    t=sp.run(['pdftotext','-layout',str(d),'-'],capture_output=True,text=True).stdout; f=' '.join(t[:6000].split()); p=n[1]
    y=re.search(r'(jun|nov)(\d{4})',n); ok=f'H240/0{p}' in f and (not y or y[2] in f)
    return n,'ok' if ok else 'CHECK '+f[:160],u
if __name__=='__main__':
    P.mkdir(parents=True,exist_ok=True)
    with TP(8) as x: r=list(x.map(get,J))
    json.dump({n:u for n,s,u in r if s!='MISSING'},open(P/'MANIFEST.json','w'),indent=1)
    for n,s,u in r:
        if s!='ok': print(n,s,u if s=='MISSING' else '')
    print(sum(s=='ok' for _,s,_ in r),'ok of',len(r))
