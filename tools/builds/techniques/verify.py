import math
from sympy import *
from scipy.stats import binom
x,t,u,k,a,b,m,c,y,n=symbols('x t u k a b m c y n')
def close(v,w,tol=5e-4): assert abs(float(v)-float(w))<tol,(v,w)
ok=[]
def chk(name): ok.append(name)
# L1
assert set(solve(2*u**2-5*u-3,u))=={Rational(-1,2),3}; assert 2*exp(2*log(3))==18 and 5*3+3==18; chk('L1W1')
assert set(solve(2*u**2+u-6,u))=={Rational(3,2),-2}; assert 2*Rational(9,4)+sqrt(Rational(9,4))-6==0; chk('L1W2')
r=sorted([float(v) for v in solve(4.9*t**2-7*t-3,t)]); close(r[1],1.7738); close(r[0],-0.3452); close((7+sqrt(107.8))/9.8,1.7738); chk('L1W3')
assert set(solve(u**2-4*u+3,u))=={1,3}; assert 1-3-4!=0 and 16-12-4==0; assert set(solve(u**2-3*u-4,u))=={4,-1}
assert [r for r in solve(x**6+7*x**3-8,x) if r.is_real]==[-2,1] or set(r for r in solve(x**6+7*x**3-8,x) if r.is_real)=={-2,1}; chk('L1RC')
# L2
f=6*sqrt(x)-8/x**2; assert simplify(diff(f,x)-(3*x**Rational(-1,2)+16*x**-3))==0; assert simplify(diff(4*x**Rational(3,2)+8/x,x)-f)==0; chk('L2W1')
assert integrate((x**2-2)/sqrt(x),(x,1,4))==Rational(42,5); chk('L2W2')
assert diff(800+3000/t,t).subs(t,10)==-30; chk('L2W3')
assert diff(sqrt(x)*(x-4),x).subs(x,4)==2; assert diff(Rational(3,2)/x**2,x).subs(x,1)==-3; chk('L2RC')
# L3
yy=x**2-8*sqrt(x)+3; assert yy.subs(x,4)==3 and diff(yy,x).subs(x,4)==6
assert expand(6*(-(Rational(1,6))*(x-4)+3) - (22 - x))==0; chk('L3W1')  # 6y = 22 - x  => x+6y-22=0
C=x**3-3*x**2+2; assert set(solve(diff(C,x)-9,x))=={3,-1}; assert C.subs(x,3)==2 and C.subs(x,-1)==-2; assert solve(9*x-25,x)==[Rational(25,9)]; chk('L3W2')
assert set(solve(-a**2+4,a))=={2,-2}; chk('L3RC')
# L4
Y=x**3-3*x**2-9*x+5; assert set(solve(diff(Y,x),x))=={3,-1}; assert Y.subs(x,3)==-22 and Y.subs(x,-1)==10; assert diff(Y,x,2).subs(x,3)==12 and diff(Y,x,2).subs(x,-1)==-12; chk('L4W1')
A=4*x**2+216/x; hh=36/x**2; assert simplify(2*(2*x*x)+2*(2*x*hh)+2*(x*hh)-A)==0; assert [r for r in solve(diff(A,x),x) if r.is_real]==[3]; assert A.subs(x,3)==108 and diff(A,x,2).subs(x,3)==24; chk('L4W2')
q=x**4-4*x**3; assert diff(q,x,2).subs(x,3)==36 and q.subs(x,3)==-27 and diff(q,x).subs(x,-1)==-16 and diff(q,x).subs(x,1)==-8
assert (x**2+16/x).subs(x,2)==12; assert (6*t-t**2).subs(t,3)==9; chk('L4RC')
# L5
assert solve(integrate(k*x**2-4*x+1,(x,0,3))-12,k)==[3]; chk('L5W1')
cc=solve(3*(c-1)-(c+2),c)[0]; assert cc==Rational(5,2); Cv=2*x**2-3*x+cc
assert set(solve(Cv-(x+5),x))=={Rational(5,2),Rational(-1,2)}; assert Cv.subs(x,Rational(5,2))==Rational(15,2) and Cv.subs(x,Rational(-1,2))==Rational(9,2); chk('L5W2')
av=9-4*sqrt(2); assert simplify(integrate(1/sqrt(x)+1,(x,1,av))-4)==0; assert float(av)>1; chk('L5W3')
assert integrate(2*x-4,(x,0,4))==0; chk('L5RC')
# L6
Y=x**3-4*x**2+3*x; assert integrate(Y,(x,0,1))==Rational(5,12) and integrate(Y,(x,1,3))==Rational(-8,3); assert Rational(5,12)+Rational(8,3)==Rational(37,12); assert integrate(Y,(x,0,3))==Rational(-9,4); chk('L6W1')
v=t**2-5*t+4; I=[integrate(v,(t,0,1)),integrate(v,(t,1,4)),integrate(v,(t,4,5))]; assert I==[Rational(11,6),Rational(-9,2),Rational(11,6)]; assert sum(abs(i) for i in I)==Rational(49,6) and sum(I)==Rational(-5,6); chk('L6W2')
assert 2*integrate(x**3,(x,0,3))==Rational(81,2); s=4*t-t**2/2; assert s.subs(t,6)==6 and s.subs(t,4)==8
g=(x-1)*(x-5); P3=[integrate(g,(x,0,1)),integrate(g,(x,1,5)),integrate(g,(x,5,6))]; assert P3==[Rational(7,3),Rational(-32,3),Rational(7,3)] and sum(P3)==-6 and sum(abs(p) for p in P3)==Rational(46,3); chk('L6RC')
assert integrate(x**3-4*x,(x,-2,0))==4 and integrate(x**3-4*x,(x,0,2))==-4
assert integrate(x**3-13*x-12,(x,-3,-1))==8 and integrate(x**3-13*x-12,(x,-1,4))==Rational(-375,4); assert 8+Rational(375,4)==Rational(407,4)
assert integrate(4/x**2-1,(x,1,2))==1 and integrate(4/x**2-1,(x,2,5))==Rational(-9,5)
vv=t*(t-3)*(8-t); assert integrate(vv,(t,0,3))==Rational(-117,4) and integrate(vv,(t,3,6))==Rational(261,4)
vv=(2*t+1)*(3-t); assert integrate(vv,(t,0,3))==Rational(27,2) and integrate(vv,(t,3,4))==Rational(-25,6) and Rational(27,2)+Rational(25,6)==Rational(53,3)
vv=2*t**2-9*t+9; assert integrate(vv,(t,0,Rational(3,2)))==Rational(45,8) and integrate(vv,(t,Rational(3,2),3))==Rational(-9,8); chk('L6traps')
# L7
circ=x**2+y**2-6*x+4*y+k; assert expand(circ.subs(y,x-1))==expand(2*x**2-4*x+k-3); assert solve(16-8*(k-3),k)==[5]
assert solve(2*x**2-4*x+2,x)==[1]; assert (1-3)**2+(0+2)**2==8==13-5; chk('L7W1')
q=expand((x**2+y**2-8*x+12).subs(y,m*x)); assert expand(q-((1+m**2)*x**2-8*x+12))==0
sol=solve(64-48*(1+m**2),m); assert set(sol)=={-1/sqrt(3),1/sqrt(3)} or set(simplify(s_) for s_ in sol)=={-sqrt(3)/3,sqrt(3)/3}; close(math.tan(math.radians(30)),1/math.sqrt(3)); chk('L7W2')
assert (5-2)**2+(1+3)**2==25; assert expand(4*(y-1)+3*(x-5)-(3*x+4*y-19))==0; chk('L7W3')
assert (2**2+1-9)==-4; assert solve((-2)**2+4*c,c)==[-1]; chk('L7RC')
# L8
ang=math.degrees(math.asin(1/3)); close(ang,19.47,0.01); close(180-ang,160.53,0.01)
for X in [ang,180-ang]: close(3*math.cos(math.radians(X))**2+7*math.sin(math.radians(X))-5,0,1e-9)
assert set(solve(3*u**2-7*u+2,u))=={Rational(1,3),2}; chk('L8W1')
for th in [30,90,150]:
    r_=math.radians(2*th); close(2*math.sin(r_)**2-(1+math.cos(r_)),0,1e-9)
assert set(solve(2*u**2+u-1,u))=={Rational(1,2),-1}; chk('L8W2')
for X in [15,75,135]: close(math.tan(math.radians(3*X)),1,1e-9)
chk('L8RC')
# L9
close(10**0.15,1.41,0.005); close(10**1.2,15.8,0.05); close((2.7-1.5)/8,0.15,1e-12); close(1.5-0.3,1.2,1e-12); close(10**(1.2+0.15*12),1000,1e-6)
close(10**1.15,14.1,0.05); close(1.9-0.75,1.15,1e-12)
T=20+60*exp(-Rational(1,20)*t); assert T.subs(t,0)==80 and diff(T,t).subs(t,0)==-3; close(20*math.log(2),13.9,0.05); close(T.subs(t,20*log(2)),50,1e-9)
close(math.exp(3),20.1,0.05); close(math.log10(4)/math.log10(2),2,1e-12)
n_=math.log(500/(350*1.03**2))/math.log(1.015); close(n_,19.99,0.01); close(500/(350*1.03**2),1.3466,1e-4); chk('L9')
# L10
F=2*x**3-3*x**2-11*x+6; assert F.subs(x,3)==0 and expand((x-3)*(2*x-1)*(x+2)-F)==0 and expand((x-3)*(2*x**2+3*x-2)-F)==0
for yv in [-1, math.log2(3)]: close(2*8**yv-3*4**yv-11*2**yv+6,0,1e-9)
close(math.log(3)/math.log(2),1.58,0.005); chk('L10W1')
G=x**3+x**2+2*x+2; assert G.subs(x,-1)==0 and expand((x+1)*(x**2+2)-G)==0; chk('L10W2')
H=x**3-3*x; assert set(solve(diff(H,x),x))=={1,-1} and H.subs(x,-1)==2 and H.subs(x,1)==-2; chk('L10W3')
Fk=6*x**3+k*x**2+57*x-20; assert solve(Fk.subs(x,Rational(1,2)),k)==[-37]
assert expand((x-1)*(x**2+x-6)-(x**3-7*x+6))==0; chk('L10RC')
# L11
v=3*t**2-12*t+9; assert set(solve(v,t))=={1,3}; assert diff(v,t).subs(t,2)==0 and v.subs(t,2)==-3
s=integrate(v,t); assert [s.subs(t,T_) for T_ in (1,3,4)]==[4,0,4]; chk('L11W1')
vv=integrate(6-2*t,t)+1; assert vv.subs(t,3)==10; ss=integrate(vv,t); assert ss.subs(t,0)==0 and ss.subs(t,3)==21; chk('L11W2')
s2=t**3-6*t**2; assert diff(s2,t).subs(t,6)==36
close(integrate(0.05*t**2-0.4*t+7.4,(t,0,13.1)),100.09,0.01)
s3=t**2-6*t; assert s3.subs(t,3)==-9 and s3.subs(t,5)==-5; chk('L11RC')
# L12
aa=0.2*9.8; close(aa,1.96,1e-12); close(4*(9.8+aa),47.04,1e-9); close(math.sqrt(2*aa*1.5),2.42,0.005); close(2*aa*1.5/(2*9.8),0.3,1e-9); chk('L12W1')
r=sorted([float(z) for z in solve(1.5*(t-2)**2-15*t,t)]); close(r[1],13.708,0.001); close(r[0],0.292,0.001); close(7+3*math.sqrt(5),13.708,0.001); close(15*(7+3*math.sqrt(5)),205.6,0.05); chk('L12W2')
assert solve(6*t-8*(t-3),t)==[12] and solve(6*t-8*(t+3),t)==[-12]; close(1.24/9.8,0.127,0.001)
close(4*(9.8+9.8/4)/4*4/4,12.25,1e-9)  # T for 3,5 kg: a=g/4, T=3(g+a)=36.75
close(3*(9.8+9.8/4),36.75,1e-9)
close(5.77/9.8+0.802,1.39,0.005); close(15*20-0.2*400,220,1e-9); close(80/3,26.67,0.01); chk('L12RC')
# L13
close(binom.cdf(2,40,0.15),0.0486); close(binom.pmf(2,40,0.15),0.0365); close(binom.cdf(3,40,0.15),0.130,0.001); close(binom.pmf(6,40,0.15),0.174,0.001)
close(binom.cdf(5,25,0.4),0.0294); close(binom.cdf(6,25,0.4),0.0736); close(1-binom.cdf(14,25,0.4),0.0344); close(1-binom.cdf(13,25,0.4),0.0778)
close(binom.cdf(36,250,0.2),0.0139); close(1-binom.cdf(49,60,0.75),0.0859); close(binom.cdf(6,60,0.2),0.0308); close(binom.cdf(3,50,1/6),0.0238); close(binom.cdf(4,50,1/6),0.0643)
close(1-binom.cdf(50,450,0.097),0.138,0.001); close(1-binom.cdf(17,150,0.08),0.0551,0.0005); chk('L13')
# L14
A_,C_=symbols('A_ C_')  # vectors as symbols
OM=C_+A_/2; OX=Rational(2,3)*OM; AX=expand(OX-A_); assert expand(AX-Rational(2,3)*(C_-A_))==0; chk('L14W1')
assert math.hypot(3,4)==5; close(math.degrees(math.atan2(4,3)),53.1,0.05)
assert expand((2+3*k)**2+(1+4*k)**2-50-(25*k**2+20*k-45))==0; assert set(solve(5*k**2+4*k-9,k))=={1,Rational(-9,5)}
assert ((2+3*Rational(-9,5))**2+(1+4*Rational(-9,5))**2)==50; chk('L14W2')
assert ((4-2)**2+(-3-4)**2)==53; chk('L14')
# L15
assert expand((2*k+1)**2-(2*k-1)**2)==8*k; assert expand((x-3)**2+2-(x**2-6*x+11))==0
assert simplify((a**2+b**2)/2-a*b-(a-b)**2/2)==0; assert simplify((a**2+b**2)/2-((a+b)/2)**2-(a-b)**2/4)==0
assert expand((2*k)**2+2*k+1-(2*(2*k**2+k)+1))==0 and expand((2*k+1)**2+(2*k+1)+1-(2*(2*k**2+3*k+1)+1))==0
assert 40**2+40+41==1681==41*41; assert 11**2-11+11==121; assert 9**2+4==85==5*17
assert expand(n**2+(n+1)**2+(n+2)**2-(3*(n**2+2*n+1)+2))==0; assert expand((2*k-1)*(2*k+1)+1-(2*k)**2)==0; chk('L15')
# L16
assert set(solve(u**2-6*u+8,u))=={2,4}; assert all(4**X-6*2**X+8==0 for X in (1,2))
assert expand((x-4)**2+3-(x**2-8*x+19))==0
assert expand(((x+2)**2-8)*((x+2)**2+2)-(x**4+8*x**3+18*x**2+8*x-24))==0
assert set(r for r in solve(x**4+8*x**3+18*x**2+8*x-24,x) if r.is_real)=={-2+2*sqrt(2),-2-2*sqrt(2)}
Y=x**3-6*x**2+9*x; assert set(solve(diff(Y,x),x))=={1,3} and Y.subs(x,1)==4 and Y.subs(x,3)==0
close(2*9.8+2*2.48,24.56,1e-9); chk('L16')
print('ALL OK', len(ok), ok)
