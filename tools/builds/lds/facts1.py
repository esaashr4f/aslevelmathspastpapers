from load import *
from collections import defaultdict
def share(rows,m): 
    t=sum(r[TOT] for r in rows); return 100*sum(num(r[m]) for r in rows)/t
print('TOTAL employed 2011',sum(r[TOT] for r in T11),'2001',sum(r[TOT] for r in T01))
print('Not in employment 2011',sum(r['Not in employment'] for r in T11))
print('pop 2011',sum(r['All usual residents'] for r in A11),'2001',sum(r['All usual residents'] for r in A01))
for m in METHODS:
    a,b=share(T11,m),share(T01,m); print(f'{m:40s} 2011 {a:5.2f} 2001 {b:5.2f} ch {a-b:+.2f}  n11 {sum(num(r[m]) for r in T11)} n01 {sum(num(r[m]) for r in T01)}')
PT=['Underground, metro, light rail, tram','Train','Bus, minibus or coach']
def p(r,m): 
    if isinstance(m,list): return 100*sum(num(r[x]) for x in m)/r[TOT]
    return 100*num(r[m])/r[TOT]
groups=defaultdict(list)
for r11,r01 in zip(T11,T01): groups[r11['Region']].append((r11,r01))
print('\nREGIONS 2011 (2001) %: drive, pass, PT, UMLRT, train, bus, cycle, foot, home')
def gshare(pairs,m,i):
    rows=[x[i] for x in pairs]; t=sum(r[TOT] for r in rows)
    ms=m if isinstance(m,list) else [m]
    return 100*sum(num(r[x]) for r in rows for x in ms)/t
keys=['Driving a car or van','Passenger in a car or van',PT,'Underground, metro, light rail, tram','Train','Bus, minibus or coach','Bicycle','On foot','Work mainly at or from home']
for g,pairs in sorted(groups.items()):
    print(f'{g:26s}',' '.join(f'{gshare(pairs,k,0):5.1f}({gshare(pairs,k,1):4.1f})' for k in keys))
tg=defaultdict(list)
for r11,r01 in zip(T11,T01): tg[r11['geography code'][:3]].append((r11,r01))
print('\nTYPES')
for g,pairs in sorted(tg.items()):
    print(f'{g:26s}',' '.join(f'{gshare(pairs,k,0):5.1f}({gshare(pairs,k,1):4.1f})' for k in keys))
# England outside London
ol=[x for x in zip(T11,T01) if x[0]['Region'] not in ('London',)]
print('outside London ',' '.join(f'{gshare(ol,k,0):5.1f}({gshare(ol,k,1):4.1f})' for k in keys))
print('\nEXTREMES 2011 by %')
for k,lab in [('Driving a car or van','drive'),(PT,'PT'),('Underground, metro, light rail, tram','UMLRT'),('Train','train'),('Bus, minibus or coach','bus'),('Bicycle','cycle'),('On foot','foot'),('Work mainly at or from home','home'),('Passenger in a car or van','passenger'),('Motorcycle, scooter or moped','motorcycle'),('Taxi','taxi')]:
    s=sorted(T11,key=lambda r:p(r,k))
    print(lab,'TOP',[(r[LA],round(p(r,k),1)) for r in s[::-1][:6]])
    print(lab,'BOT',[(r[LA],round(p(r,k),1)) for r in s[:6]])
print('\nCHANGES 2001->2011 pp')
for k,lab in [('Driving a car or van','drive'),('Bicycle','cycle'),('On foot','foot'),('Work mainly at or from home','home'),('Train','train'),('Underground, metro, light rail, tram','UMLRT'),('Bus, minibus or coach','bus')]:
    s=sorted(zip(T11,T01),key=lambda x:p(x[0],k)-p(x[1],k))
    print(lab,'UP',[(a[LA],round(p(a,k)-p(b,k),1)) for a,b in s[::-1][:6]])
    print(lab,'DOWN',[(a[LA],round(p(a,k)-p(b,k),1)) for a,b in s[:6]])
    print(lab,'n LAs increased',sum(1 for a,b in s if p(a,k)>p(b,k)))
