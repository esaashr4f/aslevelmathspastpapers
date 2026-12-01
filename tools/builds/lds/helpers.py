from load import *
import math, json, glob
from collections import defaultdict
P='All usual residents'
U='Underground, metro, light rail, tram'
PT=[U,'Train','Bus, minibus or coach']
T={2011:{r[LA]:r for r in T11},2001:{r[LA]:r for r in T01}}
A={2011:{r[LA]:r for r in A11},2001:{r[LA]:r for r in A01}}
NAMES=[r[LA] for r in T11]
U16=AGES[:5]; O65=['Age 65 to 74','Age 75 to 84','Age 85 to 89','Age 90 and over']; O85=['Age 85 to 89','Age 90 and over']
def ms(m): return m if isinstance(m,list) else [m]
def tc(n,m,y): return sum(num(T[y][n][x]) for x in ms(m))
def tp(n,m,y): return 100*tc(n,m,y)/T[y][n][TOT]
def ac(n,c,y): return sum(A[y][n][x] for x in ms(c))
def ap(n,c,y): return 100*ac(n,c,y)/A[y][n][P]
def gtp(names,m,y): return 100*sum(tc(n,m,y) for n in names)/sum(T[y][n][TOT] for n in names)
def gap(names,c,y): return 100*sum(ac(n,c,y) for n in names)/sum(A[y][n][P] for n in names)
def r1(x): return round(x,1)
def r2(x): return round(x,2)
def c(n): return f"{n:,}"
def region(n): return T[2011][n]['Region']
def code(n): return T[2011][n]['geography code']
def pearson(xs,ys):
    n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    sxy=sum((a-mx)*(b-my) for a,b in zip(xs,ys)); sxx=sum((a-mx)**2 for a in xs); syy=sum((b-my)**2 for b in ys)
    return sxy/math.sqrt(sxx*syy)
def top(key,k=5,rev=True,names=None):
    names=names or NAMES
    s=sorted(names,key=key,reverse=rev)[:k]; return [{"la":n,"value":r1(key(n))} for n in s]
