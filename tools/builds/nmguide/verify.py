"""Verify every number used in the lost/scores examples of data/nearmiss-guide.json."""
from math import *
import sympy as sp
from scipy.stats import binom
x, k, t, h, n, u = sp.symbols('x k t h n u')
ok = 0
def chk(name, cond):
    global ok
    if not cond: raise SystemExit('FAIL ' + name)
    ok += 1
def r(v, d): return round(float(v), d)
def sf(v, s): return float(f'{float(v):.{s}g}')

# dr-answer-only
chk('3^x quad', sp.factor(u**2-10*u+9) == (u-1)*(u-9) and 3**0 == 1 and 3**2 == 9)
# dr-analytic-method
chk('1.04^17', r(1.04**17, 3) == 1.948 and r(1.04**18, 3) == 2.026 and r(log(2)/log(1.04), 2) == 17.67)
# dr-key-line
chk('5^(5/2)', sp.simplify(sp.Integer(5)**sp.Rational(5, 2) - 25*sp.sqrt(5)) == 0)
# determine
chk('k=6', sp.solve(k**2-36, k) == [-6, 6])
# answer-only-gamble
chk('5^(x+1)=40', r(log(40)/log(5)-1, 2) == 1.29)
# prob-working
chk('15/28', sp.Rational(5, 8)*sp.Rational(3, 7)*2 == sp.Rational(15, 28))
# graph-line
rts = sorted(float(z) for z in sp.solve(x**3-2*x-1, x))
chk('x^3-2x-1', [r(z, 3) for z in rts] == [-1.0, -0.618, 1.618])
# stationary / nature
y = 4*x**2+1/x
chk('stat', sp.solve(sp.diff(y, x), x)[0] == sp.Rational(1, 2) and y.subs(x, sp.Rational(1, 2)) == 3)
chk('nature', sp.diff(y, x, 2).subs(x, sp.Rational(1, 2)) == 24)
# first principles
f = x**3-5*x
q = sp.expand(((f.subs(x, x+h)-f)/h))
chk('fp', sp.simplify(q-(3*x**2+3*x*h+h**2-5)) == 0 and sp.limit(q, h, 0) == 3*x**2-5)
# factor theorem k
chk('k=1', sp.solve((2*x**3+k*x**2+5*x-3).subs(x, sp.Rational(1, 2)), k) == [1])
q_, rem = sp.div(2*x**3+k*x**2+5*x-3, 2*x-1, x)
chk('remainder', sp.simplify(rem-(k-1)/4) == 0)
# hence route
chk('1.01^4', sp.Rational(101, 100)**4 == sp.Rational(104060401, 10**8))
# log-linear
chk('loglin', r(10**0.48, 2) == 3.02 and r(10**0.11, 2) == 1.29)
# discriminant
chk('k=±8', sp.solve(k**2-64, k) == [-8, 8])
# use-given-value
chk('v', r(2.45*3, 2) == 7.35 and r(2.4*3, 1) == 7.2)
# ag-line-before
X = sp.symbols('X')
s, c = sp.sin(x), sp.cos(x)
chk('ag', sp.simplify(3*(1-c**2)-8*c - (-(3*c**2+8*c-3))) == 0)
# factor-theorem-conclusion
g = 2*x**3+3*x**2-3*x-2
chk('f(-1/2)', g.subs(x, -sp.Rational(1, 2)) == 0 and sp.Rational(-1, 4)+sp.Rational(3, 4)+sp.Rational(3, 2)-2 == 0)
# ag-by-calculator
chk('log2', sp.solve(x*(x-2)-8, x) == [-2, 4])
# ag-inequality-sign
chk('ineq', sp.expand(4-4*k*(k-3)) == -4*k**2+12*k+4 and sp.expand((-4*k**2+12*k+4)/-4) == k**2-3*k-1)
# verify-every-condition
yv = 2*x**3-5*x**2+4
chk('verify', yv.subs(x, 1) == 1 and sp.diff(yv, x).subs(x, sp.Rational(5, 3)) == 0)
# ag-sign-reasoning
chk('u=-4', sp.solve(sp.Rational(1, 2)*(u+8)*9-18, u) == [-4])
# reject-invalid-root
chk('2sin^2', sp.factor(2*X**2+5*X-3) == (2*X-1)*(X+3) and r(degrees(asin(0.5)), 6) == 30)
# extra-solutions
a = degrees(acos(0.4)); chk('cos0.4', r(a, 1) == 66.4 and r(360-a, 1) == 293.6 and r(cos(radians(180-a)), 1) == -0.4)
# missing-solutions
a = degrees(asin(1/3)); chk('sin1/3', r(a, 1) == 19.5 and r(180-a, 1) == 160.5)
# compound-angle
sols = [v/2 for v in (30, 150, 390, 510)]
chk('sin2t', sols == [15, 75, 195, 255] and all(abs(sin(radians(2*v))-0.5) < 1e-12 for v in sols))
# second value
chk('tangent k', sp.solve(k**2-16, k) == [-4, 4] and sp.expand((k*x-1)-(x**2+3)) == -x**2+k*x-4)
# back-substitute
chk('x^(1/3)', sp.factor(u**2-5*u+4) == (u-4)*(u-1) and 4**3 == 64)
# optimisation
A = x**2+16/x
chk('opt', sp.solve(sp.diff(A, x), x)[0] == 2 and A.subs(x, 2) == 12 and sp.diff(A, x, 2).subs(x, 2) == 6)
# obtuse
sC = 10*sin(radians(30))/6; C = degrees(asin(sC))
chk('sine rule', r(sC, 3) == 0.833 and r(C, 1) == 56.4 and r(180-C, 1) == 123.6 and 180-C+30 < 180)
# radian mode
chk('radian', r(0.5*8*5*sin(radians(40)), 1) == 12.9 and r(0.5*8*5*sin(40), 1) == 14.9)
# sign-determined
chk('sinA', sp.sqrt(1-sp.Rational(4, 9)) == sp.sqrt(5)/3)
# extraneous squaring
chk('sqrt', sp.solve(x**2-11*x+18, x) == [2, 9] and sqrt(9) == 3 and sqrt(16) == 4 and sp.expand((x-5)**2-(x+7)) == x**2-11*x+18)
# area below axis
F = sp.integrate(x**2-3*x, x)
I1 = sp.integrate(x**2-3*x, (x, 0, 3)); I2 = sp.integrate(x**2-3*x, (x, 3, 4)); I = sp.integrate(x**2-3*x, (x, 0, 4))
chk('area', I1 == -sp.Rational(9, 2) and I2 == sp.Rational(11, 6) and I == -sp.Rational(8, 3) and -I1+I2 == sp.Rational(19, 3))
# exact-when-asked
chk('AB', sp.sqrt(52) == 2*sp.sqrt(13) and r(sqrt(52), 2) == 7.21)
# surd-form
e = (3+sp.sqrt(5))/(3-sp.sqrt(5))
chk('surd', sp.simplify(e-(sp.Rational(7, 2)+sp.Rational(3, 2)*sp.sqrt(5))) == 0 and sp.simplify(e-(14+6*sp.sqrt(5))/4) == 0)
# exact log
chk('ln3', abs(3*exp(2*log(3))-1-26) < 1e-9 and r(log(3), 2) == 1.10)
# exact-equality
chk('AB=AC', (5-1)**2+(9-2)**2 == 65 and (8-1)**2+(6-2)**2 == 65 and r(sqrt(65), 2) == 8.06)
# three sf
cA = (81+144-49)/216; chk('cosrule', r(cA, 5) == 0.81481 and r(degrees(acos(cA)), 1) == 35.4)
# stated precision
tt = sqrt(40/9.8); chk('fall', r(tt, 2) == 2.02 and r(tt, 1) == 2.0)
# truncation
chk('47.9', r(0.5*9.8*3.125**2, 2) == 47.85 and sf(0.5*9.8*3.125**2, 3) == 47.9)
# premature rounding
tri = 18*sin(1.2); chk('segment', r(tri, 4) == 16.7767 and r(21.6-tri, 2) == 4.82 and r(21.6-16.8, 2) == 4.80)
# graph tolerance (roots of x^2-3x+1)
chk('tol', [r(z, 2) for z in sorted([(3-sqrt(5))/2, (3+sqrt(5))/2])] == [0.38, 2.62])
# plus c
chk('+c', sp.integrate(6*x**2-4/x**3, x) == 2*x**3+2/x**2 and 2+2+1 == 5)
# coordinates
chk('coords', sp.solve(x**2-2*x-3-(x+1), x) == [-1, 4])
# vectors
chk('vec', (5-2, 2-6) == (3, -4) and hypot(3, -4) == 5)
# circle
chk('circle', (7-3)**2+(2+1)**2 == 25)
# binomial order
chk('binom', sp.expand((1-2*x)**5).coeff(x, 3) == -80)
# line integer form
L = sp.expand(3*((x-3)*sp.Rational(-1, 3)+1))  # 3y
chk('line', sp.expand(x+L-6-x-(x+3*((x-3)*sp.Rational(-1, 3)+1)-6-x)) == 0 and (3+3*1-6) == 0)
# completed square
chk('cts', sp.expand(2*(x-3)**2-13) == 2*x**2-12*x+5 and sp.expand((sp.sqrt(2)*x-3*sp.sqrt(2))**2-13) == 2*x**2-12*x+5)
# or-and
chk('or-and', sp.factor(x**2-x-6) == (x-3)*(x+2))
# boundary condition
chk('k^2-16', sp.expand((k*x-2)-(x**2+2)) == -x**2+k*x-4)
# set notation
chk('set', sp.factor(x**2+x-12) == (x-3)*(x+4))
# interval domain
chk('interval', sp.expand((x-1)*(x+2)-10) == x**2+x-12)
# increasing range
yy = x**2-2/x; dy = sp.diff(yy, x)
chk('incr', sp.simplify(dy-(2*x+2/x**2)) == 0 and dy.subs(x, -sp.Rational(1, 2)) > 0 and dy.subs(x, -2) < 0 and dy.subs(x, -1) == 0)
# trig inequality
chk('tan', r(degrees(atan(1)), 6) == 45)
# sketch intercepts
chk('sk', ((0-1)*(0+2)**2) == -4)
# intersections ln x = 2/x
from scipy.optimize import brentq
root = brentq(lambda z: z*log(z)-2, 1, 4); chk('lnx', r(root, 1) == 2.3)
# vt labels: 8, 28, 34
chk('vt', 8+20 == 28 and 28+6 == 34)
# proof conclusion
chk('f(3)', 27-18-15+6 == 0)
# explicit comparison
chk('disc', sp.expand(x**2+(x+5)**2-9) == 2*x**2+10*x+16 and 10**2-4*2*16 == -28)
# integer
chk('parity', sp.expand(x**2+(x+1)**2) == 2*x**2+2*x+1)
# examples
chk('n^3-n', sp.factor(n**3-n) == n*(n-1)*(n+1) and [m**3-m for m in (2, 3, 4)] == [6, 24, 60])
# counter-example
chk('1681', 40**2+40+41 == 1681 == 41**2)
# inequality proof
chk('x-3 sq', sp.expand((x-3)**2) == x**2-6*x+9)
# collinear
chk('col', (5, 10) == (2.5*2, 2.5*4) and (3-1, 6-2) == (2, 4) and (6-1, 12-2) == (5, 10))
# no further roots
chk('cubic', sp.expand((2*x-1)*(x**2+2)) == 2*x**3-x**2+4*x-2 and 0-4*1*2 == -8)
# name feature (3x^2+4 > 0)
chk('feature', True)
# hypothesis tests
p18 = 1-binom.cdf(17, 120, 0.1)
chk('ht point', r(binom.pmf(18, 120, 0.1), 4) == 0.0234 and r(p18, 4) == 0.0531 and r(1-binom.cdf(18, 120, 0.1), 4) == 0.0297)
chk('ht two tail', r(1-binom.cdf(18, 80, 0.15), 4) == 0.0259)
chk('ht region', r(binom.cdf(6, 40, 0.3), 4) == 0.0238 and r(binom.cdf(7, 40, 0.3), 4) == 0.0553)
chk('ht wrong p', r(1-binom.cdf(24, 150, 0.1), 4) == 0.0076 and r(1-binom.cdf(24, 150, 0.12), 4) == 0.0560)
# proportion vs number
chk('lds', 0.12*400000 == 48000 and 0.20*150000 == 30000)
# population sd
d = [4, 7, 9, 12, 13]; m = sum(d)/5; ss = sum((v-m)**2 for v in d)
chk('sd', m == 9 and ss == 54 and r(sqrt(ss/5), 2) == 3.29 and r(sqrt(ss/4), 2) == 3.67)
# outlier fences
chk('fences', 18-1.5*12 == 0 and 30+1.5*12 == 48)
# random numbers: 284, 056, 133 in 001-350
chk('rand', all(1 <= v <= 350 for v in (284, 56, 133)) and 917 > 350)
# histogram
chk('hist', 3150/5 == 630 and 630/1000 == 0.63)
# interpret parameter
chk('T0', 20+65 == 85)
# estimate quality
chk('est', r(0.625-0.592, 3) == 0.033)
# units
chk('min', 396/60 == 6.6)
# model time
tw = log(25)/0.3; chk('week', r(tw, 2) == 10.73 and 10 < tw < 11)
# mechanics
chk('mass', (20-5)/3 == 5 and r(15/(3*9.8), 2) == 0.51)
chk('connected', r(9.8/5, 2) == 1.96 and r(4*9.8/5, 2) == 7.84)
a1 = (3*9.8-2*9.8)/5; v = a1*2
chk('break', r(a1, 2) == 1.96 and r(v, 2) == 3.92 and r(v**2/(2*9.8), 3) == 0.784 and r(v**2/(2*a1), 2) == 3.92)
tl = (7+sqrt(49+4*4.9*2.5))/9.8
chk('signs', r(tl, 2) == 1.72 and r(7/9.8, 3) == 0.714 and abs(49-4*4.9*2.5) < 1e-9)
chk('decel', sp.diff(12-3*t**2, t).subs(t, 2) == -12)
a2 = (2000-300-100)/1600; chk('n2l', a2 == 1 and 100+400*a2 == 500 and 100+1600*a2 == 1700)
chk('pulley', 2*15 == 30)
chk('g terms', r(12*9.8/5, 2) == 23.52)
vv = sp.integrate(6*t-4, t); chk('var a', vv.subs(t, 3) == 15 and (6*3-4)*3 == 42)
vt = t**2-4*t+3
chk('dist', sp.integrate(vt, (t, 0, 1)) == sp.Rational(4, 3) and sp.integrate(vt, (t, 1, 3)) == -sp.Rational(4, 3)
    and sp.integrate(vt, (t, 3, 4)) == sp.Rational(4, 3) and sp.integrate(vt, (t, 0, 4)) == sp.Rational(4, 3))
chk('phases', 0.5*8*12+20*12+0.5*6*12 == 324 and r(324/34, 2) == 9.53)
chk('g', sf(0.5*9.8*2.5**2, 3) == 30.6 and sf(0.5*9.81*2.5**2, 3) == 30.7)
chk('friction', 3*9.8-2*9.8 == 9.8)
# marking rules
chk('isw', r(500*1.04**3, 2) == 562.43 and r(500*1.04**3-500, 2) == 62.43)
chk('www', sp.factor(x**2-5*x+6) == (x-2)*(x-3))
e6 = sp.expand((2+k*x/3)**6); e6w = sp.expand((2+k*x)**6)
chk('misread', e6.coeff(x, 1) == 64*k and e6.coeff(x, 2) == sp.Rational(80, 3)*k**2 and e6w.coeff(x, 1) == 192*k and e6w.coeff(x, 2) == 240*k**2)
print('all checks passed:', ok)
