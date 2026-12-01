# Verify every number used in the model answers.
from fractions import Fraction as F
from math import comb, sqrt, log, isclose, asin, degrees, cos, sin, radians
def cdf(x,n,p): return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(x+1))
ok=[]
def chk(name,cond):
    assert cond, name; ok.append(name)

# calculate main: y = 3x^2 + 48/x
y=lambda x: 3*x**2+48/x; d=lambda x: 6*x-48/x**2
chk('calc x3=8', 6*8==48); chk('calc dy=0 at 2', d(2)==0); chk('calc y(2)=36', y(2)==36)
chk('calc d2 at 2 = 18 > 0', 6+96/2**3==18)
# calculate extra mechanics: A 3kg on smooth table, B 2kg hanging, g=9.8
a=2*9.8/5; T=3*a
chk('mech a=3.92', isclose(a,3.92)); chk('mech T=11.76', isclose(T,11.76)); chk('mech check B', isclose(2*9.8-T,2*a))
# calculate extra stats: 5 red 3 blue, two without replacement, one of each
p=2*F(5,8)*F(3,7); chk('prob 15/28', p==F(15,28)); chk('prob 0.536', round(float(p),3)==0.536)
chk('5/8*3/7=15/56', F(5,8)*F(3,7)==F(15,56))

# solve main: 2cos^2x + 3sinx = 0, 0<=x<360
for s in (F(-1,2),F(2)): chk('quad root %s'%s, 2*s*s-3*s-2==0)
chk('factor', all((2*s+1)*(s-2)==2*s*s-3*s-2 for s in (F(0),F(1),F(3))))
for xdeg in (210,330):
    chk('solve x=%d'%xdeg, abs(2*cos(radians(xdeg))**2+3*sin(radians(xdeg)))<1e-12)
sols=[x for x in range(0,360) if abs(2*cos(radians(x))**2+3*sin(radians(x)))<1e-9]
chk('only 210,330 integer sols', sols==[210,330])
# solve extra: 2x^2 - 5x - 12 > 0
f=lambda x: 2*x*x-5*x-12
chk('ineq roots', f(F(-3,2))==0 and f(4)==0)
chk('ineq factor', all((2*x+3)*(x-4)==f(x) for x in range(-5,6)))
chk('ineq region', f(-2)>0 and f(5)>0 and f(0)<0)
# solve extra: 5^(2x) - 7*5^x + 12 = 0
chk('u roots', 9-21+12==0 and 16-28+12==0)
x1=log(3)/log(5); x2=log(4)/log(5)
chk('x1=0.683', round(x1,3)==0.683); chk('x2=0.861', round(x2,3)==0.861)
chk('check x1', isclose(5**(2*x1)-7*5**x1+12,0,abs_tol=1e-9)); chk('check x2', isclose(5**(2*x2)-7*5**x2+12,0,abs_tol=1e-9))

# show-that main: y = kx - 2 and y = x^2 + 3x + 2 do not meet => k^2 - 6k - 7 < 0
for k in range(-5,10):
    disc=(3-k)**2-4*1*4
    chk('disc k=%d'%k, disc==k*k-6*k-7)
chk('9-6k+k^2-16', all(9-6*k+k*k-16==k*k-6*k-7 for k in range(-3,4)))
# check: no intersection iff -1<k<7  e.g. k=0: x^2+3x+4 has disc 9-16<0
chk('k=0 no meet', 9-16<0)
# show-that extra: 3 tan x sin x = 8 -> 3cos^2x + 8cos x - 3 = 0
for xdeg in (10,40,70,100):
    x=radians(xdeg); c=cos(x)
    lhs=3*sin(x)**2-8*c   # 3sin^2x = 8cos x rearranged
    chk('trig identity %d'%xdeg, isclose(3*(1-c*c)-8*c, lhs) and isclose(-(3*c*c+8*c-3), lhs))
# show-that extra: (x-3) factor of x^3-2x^2-5x+6
chk('f(3)=27-18-15+6', 27-18-15+6==0 and 3**3-2*9-5*3+6==0)
chk('factorisation', all((x-3)*(x*x+x-2)==x**3-2*x*x-5*x+6 for x in range(-4,5)))

# prove main: (2n+1)^2-(2n-1)^2 = 8n
for n in range(-6,7):
    chk('8n %d'%n, (2*n+1)**2-(2*n-1)**2==8*n)
    chk('expand1 %d'%n, (2*n+1)**2==4*n*n+4*n+1 and (2*n-1)**2==4*n*n-4*n+1)
# prove extra exhaustion: n^2+n+1 odd
for k in range(-6,7):
    n=2*k; chk('even case %d'%k, n*n+n+1==2*(2*k*k+k)+1 and n*n+n+1==4*k*k+2*k+1)
    n=2*k+1; chk('odd case %d'%k, n*n+n+1==4*k*k+6*k+3==2*(2*k*k+3*k+1)+1)
# prove extra: counter-example 2^n+1, n=3 gives 9 = 3x3
chk('2^3+1=9', 2**3+1==9==3*3)
chk('n=1,2 prime', 2**1+1==3 and 2**2+1==5)

# hypothesis test main: B(40,0.35), x=19 upper tail
P=1-cdf(18,40,0.35); chk('HT P(X>=19)=0.0699', round(P,4)==0.0699); chk('HT P(X<=18)=0.9301', round(cdf(18,40,0.35),4)==0.9301)
chk('HT > 0.05', P>0.05)
chk('expected 14', 40*0.35==14)
# extra two-tailed: B(30,0.25) x=13
P2=1-cdf(12,30,0.25); chk('2tail 0.0216', round(P2,4)==0.0216); chk('2tail < 0.025', P2<0.025)
chk('expected 7.5', 30*0.25==7.5)
# extra critical region: B(50,0.2) lower 5%
chk('CR P(X<=5)=0.0480', round(cdf(5,50,0.2),4)==0.0480); chk('CR P(X<=6)=0.1034', round(cdf(6,50,0.2),4)==0.1034)
chk('CR', cdf(5,50,0.2)<0.05<cdf(6,50,0.2))
# lower tail reject (used in recipe text): B(80,0.15) x=6
chk('lower 0.0345', round(cdf(6,80,0.15),4)==0.0345)

# find-expression: dy/dx = 6x^2 - 4x + 1 through (1,5)
c=5-(2-2+1); chk('c=4', c==4)
Y=lambda x: 2*x**3-2*x**2+x+4
chk('Y(1)=5', Y(1)==5)
chk('derivative', all(abs((Y(x+1e-6)-Y(x-1e-6))/2e-6-(6*x*x-4*x+1))<1e-4 for x in (-2,0.5,3)))

# find-equation: normal to y = x^2 - 8sqrt(x) at x = 4
yy=lambda x: x*x-8*sqrt(x); dd=lambda x: 2*x-4/sqrt(x)
chk('y(4)=0', yy(4)==0); chk('dy/dx(4)=6', dd(4)==6); chk('8-2', 2*4==8 and 4/sqrt(4)==2)
# normal: y = -(1/6)(x-4) -> x + 6y - 4 = 0
chk('normal passes (4,0)', 4+6*0-4==0); chk('normal gradient -1/6', F(-1,6)*6==-1)

# sketch: y = (x-1)^2 (x+3)
s=lambda x: (x-1)**2*(x+3)
chk('roots', s(1)==0 and s(-3)==0); chk('y-int 3', s(0)==3)
chk('positive cubic', s(10)>0 and s(-10)<0)
chk('touch at 1', s(0.9)>0 and s(1.1)>0)
chk('expand', all(s(x)==x**3+x*x-5*x+3 for x in range(-4,5)))

# explain: y = x^3, dy/dx = 3x^2
chk('gradient at -1,1 = 3', 3*(-1)**2==3 and 3*1**2==3)

# interpret: T = 20 + 65e^(-0.04t)
chk('T(0)=85', 20+65==85)
chk('T(100) near 20', 20+65*2.718281828**(-4) < 22)

# data-read: fd 2.4 on 20-30, 1.5 on 30-40; 25<x<32
chk('freq 24', round(2.4*10,9)==24); chk('5*2.4=12', round(5*2.4,9)==12); chk('2*1.5=3', 2*1.5==3); chk('15', round(5*2.4+2*1.5,9)==15)

# state: B(20, p) - nothing numeric. model-evaluate: none numeric.
print(len(ok),'checks passed')
