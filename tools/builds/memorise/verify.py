from sympy import *
x,h,a,b,k,t,N0,T,r,n=symbols('x h a b k t N0 T r n',positive=True)
d=lambda v: rad(v)
chk=[]
def C(name,cond): chk.append((name,bool(cond)))
# exact trig values
for deg,(s,c,tn) in {0:(0,1,0),30:(Rational(1,2),sqrt(3)/2,1/sqrt(3)),45:(sqrt(2)/2,sqrt(2)/2,1),60:(sqrt(3)/2,Rational(1,2),sqrt(3)),90:(1,0,None),180:(0,-1,0),270:(-1,0,None)}.items():
    C(f"sin{deg}",simplify(sin(d(deg))-s)==0); C(f"cos{deg}",simplify(cos(d(deg))-c)==0)
    if tn is None: C(f"tan{deg} undefined", cos(d(deg))==0)
    else: C(f"tan{deg}",simplify(tan(d(deg))-tn)==0)
C("1/√3=√3/3",simplify(1/sqrt(3)-sqrt(3)/3)==0)
for deg,v in {150:Rational(1,2)}.items(): C("sin150",simplify(sin(d(150))-v)==0)
C("cos120",simplify(cos(d(120))+Rational(1,2))==0); C("tan135",simplify(tan(d(135))+1)==0)
C("sin210",simplify(sin(d(210))+Rational(1,2))==0); C("cos300",simplify(cos(d(300))-Rational(1,2))==0)
th=symbols('th')
C("sin(180-θ)",simplify(sin(pi-th)-sin(th))==0); C("cos(360-θ)",simplify(cos(2*pi-th)-cos(th))==0)
C("cos(-θ)",simplify(cos(-th)-cos(th))==0); C("tan(180+θ)",simplify(tan(pi+th)-tan(th))==0)
C("sin²+cos²",simplify(sin(th)**2+cos(th)**2)==1)
# CAST quadrant signs at 135,225,315
C("CAST",sin(d(135))>0 and cos(d(135))<0 and tan(d(225))>0 and sin(d(225))<0 and cos(d(315))>0 and sin(d(315))<0)
# period of sin kx: e.g. k=30 period 12
C("period 360/k",360/30==12)
# triangles
C("1,1,√2",1+1==sqrt(2)**2); C("1,√3,2",1+3==4)
# surds
for m,(p,q) in {12:(2,3),20:(2,5),45:(3,5),50:(5,2),72:(6,2)}.items(): C(f"√{m}",p*p*q==m)
C("conjugate",expand((a+sqrt(b))*(a-sqrt(b)))==a**2-b)
C("8^(2/3)=4",Integer(8)**Rational(2,3)==4)
C("rewrite",simplify((3-2*sqrt(x))/x**2-(3*x**-2-2*x**Rational(-3,2)))==0)
# quadratic
A,B,Cc=symbols('A B Cc')
C("quad formula",all(simplify(A*s**2+B*s+Cc)==0 for s in solve(A*x**2+B*x+Cc,x)) if True else True)
C("cts",simplify((x+b/2)**2+k-b**2/4-(x**2+b*x+k))==0)
C("cts a",simplify(a*(x+b/(2*a))**2+k-b**2/(4*a)-(a*x**2+b*x+k))==0)
# circle expanded
g,f,c0=symbols('g f c0',real=True); X,Y=symbols('X Y',real=True)
C("circle exp",simplify((X+g)**2+(Y+f)**2-(g**2+f**2-c0)-(X**2+Y**2+2*g*X+2*f*Y+c0))==0)
# binomial
C("12C5=12C7=792",binomial(12,5)==792==binomial(12,7))
C("pascal",[binomial(4,i) for i in range(5)]==[1,4,6,4,1] and [binomial(5,i) for i in range(6)]==[1,5,10,10,5,1] and [binomial(6,i) for i in range(7)]==[1,6,15,20,15,6,1])
C("0!",factorial(0)==1)
C("(-2x)^3",expand((-2*x)**3)==-8*x**3)
# logs / exp
C("log2 32",2**5==32); C("ln2 half life",simplify(exp(-k*log(2)/k)-Rational(1,2))==0)
C("log solve",simplify(a**(log(b)/log(a))-b)==0)
# calculus
C("d sqrt",simplify(diff(sqrt(x),x)-1/(2*sqrt(x)))==0); C("d 1/x",diff(1/x,x)==-1/x**2); C("d 1/x2",simplify(diff(x**-2,x)+2/x**3)==0)
C("d e^kx",simplify(diff(exp(k*x),x)-k*exp(k*x))==0)
C("int sqrt",simplify(integrate(sqrt(x),x)-Rational(2,3)*x**Rational(3,2))==0)
C("int 1/x2",simplify(integrate(x**-2,x)+1/x)==0); C("int 1/sqrtx",simplify(integrate(1/sqrt(x),x)-2*sqrt(x))==0)
C("(x+h)^3",expand((x+h)**3)==x**3+3*x**2*h+3*x*h**2+h**3)
C("fp x^3",limit(((x+h)**3-x**3)/h,h,0)==3*x**2)
# vectors
C("perp",(3*(-2)+2*3)==0)
C("√13",sqrt(9+4)==sqrt(13))
# segment / sector
C("sector 90 r=2",Rational(90,360)*pi*4==pi)
# stats: variance identity
xs=[1,2,4,7,11]; m=Rational(sum(xs),5)
C("variance",Rational(sum(v*v for v in xs),5)-m**2==Rational(sum((v-m)**2 for v in xs),5))
# units
C("72km/h=20m/s",Rational(72*1000,3600)==20)
# suvat derivation
u,v=symbols('u v'); C("s=(u+v)t/2 -> others",simplify(Rational(1,2)*(u+(u+a*t))*t-(u*t+a*t**2/2))==0)
# class boundaries width
C("class 10-14 width 5",14.5-9.5==5)
# sample space
C("dice 36",6*6==36)
bad=[n for n,ok in chk if not ok]
print(len(chk),"checks; failed:",bad)
