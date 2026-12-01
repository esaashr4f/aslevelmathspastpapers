from load import *
from collections import defaultdict
P='All usual residents'
def s(rows,cols): t=sum(r[P] for r in rows); return 100*sum(r[c] for r in rows for c in cols)/t
print('AGE national shares 2011/2001')
for a in AGES: print(f'{a:18s} {s(A11,[a]):5.2f} {s(A01,[a]):5.2f}  n11 {sum(r[a] for r in A11)} n01 {sum(r[a] for r in A01)}')
U16=AGES[:5]; O65=['Age 65 to 74','Age 75 to 84','Age 85 to 89','Age 90 and over']; O85=['Age 85 to 89','Age 90 and over']
print('under16',s(A11,U16),s(A01,U16),'65+',s(A11,O65),s(A01,O65),'85+',s(A11,O85),s(A01,O85))
print('n65+',sum(r[c] for r in A11 for c in O65),sum(r[c] for r in A01 for c in O65),'nU16',sum(r[c] for r in A11 for c in U16),sum(r[c] for r in A01 for c in U16))
# grouped mean estimate
mids={'Age 0 to 4':2.5,'Age 5 to 7':6.5,'Age 8 to 9':9,'Age 10 to 14':12.5,'Age 15':15.5,'Age 16 to 17':17,'Age 18 to 19':19,'Age 20 to 24':22.5,'Age 25 to 29':27.5,'Age 30 to 44':37.5,'Age 45 to 59':52.5,'Age 60 to 64':62.5,'Age 65 to 74':70,'Age 75 to 84':80,'Age 85 to 89':87.5}
def gm(r,top):
    m=dict(mids); m['Age 90 and over']=(90+top)/2 if top else 95
    return sum(r[a]*m[a] for a in AGES)/r[P]
def natgm(rows,top):
    T={a:sum(r[a] for r in rows) for a in AGES}; T[P]=sum(r[P] for r in rows); return gm(T,top)
print('grouped mean est nat 2011 (90+ mid 95)',natgm(A11,None),'2001',natgm(A01,None))
# compare estimated vs actual 2011 mean
diffs=[gm(r,None)-r['Mean Age'] for r in A11]; print('est-actual mean 2011: avg',sum(diffs)/348,min(diffs),max(diffs))
# mean/median extremes
for k in ('Mean Age','Median Age'):
    srt=sorted(A11,key=lambda r:r[k]); print(k,'LOW',[(r[LA],r[k]) for r in srt[:6]],'HIGH',[(r[LA],r[k]) for r in srt[::-1][:6]])
print('mean-of-LA-means',sum(r['Mean Age'] for r in A11)/348,'median of medians',sorted(r['Median Age'] for r in A11)[174])
def pr(r,cols): return 100*sum(r[c] for c in cols)/r[P]
for lab,cols in [('65+',O65),('85+',O85),('0-4',['Age 0 to 4']),('under16',U16),('18-24',['Age 18 to 19','Age 20 to 24']),('20-24',['Age 20 to 24']),('25-44',['Age 25 to 29','Age 30 to 44'])]:
    srt=sorted(A11,key=lambda r:pr(r,cols)); print(lab,'2011 TOP',[(r[LA],round(pr(r,cols),1)) for r in srt[::-1][:7]],'BOT',[(r[LA],round(pr(r,cols),1)) for r in srt[:5]])
# pop extremes and growth
srt=sorted(A11,key=lambda r:r[P]); print('POP small',[(r[LA],r[P]) for r in srt[:5]],'large',[(r[LA],r[P]) for r in srt[::-1][:6]])
g=sorted(zip(A11,A01),key=lambda x:x[0][P]/x[1][P]); print('growth top',[(a[LA],round(100*(a[P]/b[P]-1),1)) for a,b in g[::-1][:6]],'bottom',[(a[LA],round(100*(a[P]/b[P]-1),1)) for a,b in g[:6]])
print('LAs that shrank',sum(1 for a,b in g if a[P]<b[P]))
# cohort ratios 8-9 2001 -> 18-19 2011
c=sorted(zip(A11,A01),key=lambda x:x[0]['Age 18 to 19']/x[1]['Age 8 to 9'])
print('COHORT 8-9 ->18-19 top',[(a[LA],round(a['Age 18 to 19']/b['Age 8 to 9'],2)) for a,b in c[::-1][:10]])
print(' bottom',[(a[LA],round(a['Age 18 to 19']/b['Age 8 to 9'],2)) for a,b in c[:8]])
print(' national',sum(a['Age 18 to 19'] for a in A11)/sum(b['Age 8 to 9'] for b in A01))
# 0-4 2001 -> 10-14 2011
print(' 0-4->10-14 national',sum(a['Age 10 to 14'] for a in A11)/sum(b['Age 0 to 4'] for b in A01))
# 20-24 (2001)->30-34? not available. 45-59 ->? 55-69 not available. 65-74->75-84
print(' 65-74->75-84 national',sum(a['Age 75 to 84'] for a in A11)/sum(b['Age 65 to 74'] for b in A01))
print(' 75-84 ->85+ nat', sum(a[c] for a in A11 for c in O85)/sum(b['Age 75 to 84'] for b in A01))
print(' 5-7 ->15-17?')
c=sorted(zip(A11,A01),key=lambda x:x[0]['Age 75 to 84']/x[1]['Age 65 to 74'])
print(' 65-74 -> 75-84 top',[(a[LA],round(a['Age 75 to 84']/b['Age 65 to 74'],2)) for a,b in c[::-1][:6]],'bottom',[(a[LA],round(a['Age 75 to 84']/b['Age 65 to 74'],2)) for a,b in c[:6]])
# 20-24 2011 vs 10-14 2001 cohort
c=sorted(zip(A11,A01),key=lambda x:x[0]['Age 20 to 24']/x[1]['Age 10 to 14'])
print(' 10-14 -> 20-24 top',[(a[LA],round(a['Age 20 to 24']/b['Age 10 to 14'],2)) for a,b in c[::-1][:8]],'bottom',[(a[LA],round(a['Age 20 to 24']/b['Age 10 to 14'],2)) for a,b in c[:8]])
# region age
rg=defaultdict(list)
for a,b in zip(A11,A01): rg[a['Region']].append((a,b))
for g,pairs in sorted(rg.items()):
    A=[x[0] for x in pairs];B=[x[1] for x in pairs]
    print(f'{g:25s} 65+ {s(A,O65):.1f} ({s(B,O65):.1f}) u16 {s(A,U16):.1f} ({s(B,U16):.1f}) 20-44 {s(A,["Age 20 to 24","Age 25 to 29","Age 30 to 44"]):.1f} pop {sum(r[P] for r in A)} ({sum(r[P] for r in B)})')
tg=defaultdict(list)
for a in A11: tg[a['geography code'][:3]].append(a)
for g,A in sorted(tg.items()): print(g,'65+',round(s(A,O65),1),'u16',round(s(A,U16),1),'18-29',round(s(A,['Age 18 to 19','Age 20 to 24','Age 25 to 29']),1))
# count LAs where 65+ share rose
print('LAs 65+ share rose',sum(1 for a,b in zip(A11,A01) if pr(a,O65)>pr(b,O65)), 'u16 fell', sum(1 for a,b in zip(A11,A01) if pr(a,U16)<pr(b,U16)))
print('LAs where 65+ > under16 in 2011', sum(1 for a in A11 if pr(a,O65)>pr(a,U16)),'2001',sum(1 for a in A01 if pr(a,O65)>pr(a,U16)))
