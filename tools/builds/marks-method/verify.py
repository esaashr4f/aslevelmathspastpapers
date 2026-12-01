"""Checks every number used in the original examples of data/marks-method.json."""
from fractions import Fraction as F
import math
import sympy as sp
from scipy.stats import binom

x, t, k, n, m, h, th = sp.symbols('x t k n m h theta')
ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1


def close(a, b, tol=1e-9):
    return abs(a - b) < tol


def r3(v):
    return float(f"{v:.3g}")

# ---- how_marking_works illustration: x^2 - 4x - 3 = 0
root = 2 + math.sqrt(7)
check(close(root, (4 + math.sqrt(28)) / 2), "root form")
check(r3(root) == 4.65, "4.65")
# ---- command words
# write down: 2(x-3)^2+5 min (3,5)
check(sp.solve(sp.diff(2*(x-3)**2+5, x), x) == [3], "tp")
# find: mean/sd of 4,7,7,9,13
d = [4, 7, 7, 9, 13]
mu = sum(d)/5; sxx = sum(v*v for v in d)
check(mu == 8 and sxx == 364, "mean, sum sq")
check(r3(math.sqrt(sxx/5 - mu**2)) == 2.97, "pop sd")
check(r3(math.sqrt(sum((v-mu)**2 for v in d)/4)) == 3.32, "sample sd")
check(sum((v-mu)**2 for v in d) == 44, "44")
# determine: 2x^3-9x^2+12x+1
y = 2*x**3-9*x**2+12*x+1
check(sp.expand(sp.diff(y, x)) == 6*x**2-18*x+12, "dy")
check(sorted(sp.solve(sp.diff(y, x), x)) == [1, 2], "roots")
check(y.subs(x, 1) == 6 and y.subs(x, 2) == 5, "ys")
# show that: x^3-3x^2+4 stationary at (2,0)
y = x**3-3*x**2+4
check(sp.diff(y, x).subs(x, 2) == 0 and y.subs(x, 2) == 0, "st pt")
# hence: x^3+2x^2-5x+2
f = x**3+2*x**2-5*x+2
check(sp.expand((x-1)*(x**2+3*x-2) - f) == 0, "factor")
check(set(sp.solve(f, x)) == {1, (-3+sp.sqrt(17))/2, (-3-sp.sqrt(17))/2}, "roots f")
check(round(float((-3+sp.sqrt(17))/2), 4) == 0.5616 and round(float((-3-sp.sqrt(17))/2), 4) == -3.5616, "0.5616")
# hence or otherwise: (x+3)^2-4
check(sp.expand((x+3)**2-4) == x**2+6*x+5 and set(sp.solve(x**2+6*x+5)) == {-1, -5}, "hoo")
# DR: 2cos^2 x + 3 sin x = 3
sols = [a for a in range(0, 361) if abs(2*math.cos(math.radians(a))**2 + 3*math.sin(math.radians(a)) - 3) < 1e-9]
check(sols == [30, 90, 150], f"DR trig {sols}")
s = sp.symbols('s')
check(sp.expand((2*s-1)*(s-1)) == 2*s**2-3*s+1, "quad")
# sketch (x-1)^2(x+2)
check(((x-1)**2*(x+2)).subs(x, 0) == 2, "yint")
# explain: h = 30 - 4.9 t^2
check(close(30-4.9*9, -14.1), "h(3)")
check(r3(math.sqrt(30/4.9)) == 2.47, "landing")
# prove: consecutive odds product
check(sp.expand((2*n+1)*(2*n+3) - (4*(n**2+2*n+1)-1)) == 0, "odd product")
# ---- mark types
check(F(12-3, 5-2) == 3, "gradient")
check(r3(math.log(20)/math.log(3)) == 2.73, "ln20/ln3")
check(close(2*9.8/5, 3.92), "connected a")
g = 2*x**3-3*x**2-3*x+2
check(g.subs(x, -1) == 0, "g(-1)")
check(sp.expand((x-3)**2+1) == x**2-6*x+10, "q=1")
check(sp.Poly(sp.expand((2-x)**5), x).coeff_monomial(x**3) == -40, "(2-x)^5")
check(sp.Poly(sp.expand((3-2*x)**4), x).coeff_monomial(x**3) == -96, "(3-2x)^4")
check(sp.Poly(sp.expand((3-2*x)**5), x).coeff_monomial(x**3) == -720, "real P1 2022 Q1")
check(r3(binom.cdf(2, 10, 0.4)) == 0.167, "B(10,0.4)")
check(close(binom.cdf(2, 10, 0.4), 0.6**10 + 10*0.4*0.6**9 + 45*0.16*0.6**8), "formula")
check(sp.binomial(6, 2)*9 == 135, "135")
check(r3(1-binom.cdf(9, 25, 0.3)) == 0.189 and round(binom.cdf(9, 25, 0.3), 4) == 0.8106, "B(25,.3)")
check(F(8, 30)*F(22, 29)*2 == F(352, 870) and r3(352/870) == 0.405, "sweets")
# ---- routine reasoning problem
yy = x**2-8*x+21
check(sp.solve(sp.diff(yy, x), x) == [4] and yy.subs(x, 4) == 5, "min (4,5)")
# ---- show-that examples
check(sp.expand(x*(3-2*x)+2) == -2*x**2+3*x+2, "elim")
check(set(sp.solve(2*x**2-3*x-2)) == {2, sp.Rational(-1, 2)}, "elim roots")
check(close(math.sin(.7)**2*0 + (math.sin(.7)+math.cos(.7))**2 + (math.sin(.7)-math.cos(.7))**2, 2.0), "identity")
check(close(2*math.sin(math.radians(60))*math.tan(math.radians(60)), 3), "2 sin tan =3 at 60")
c = sp.symbols('c')
check(set(sp.solve(2*c**2+3*c-2)) == {sp.Rational(1, 2), -2}, "cos roots")
check(F(25+64-49, 80) == F(1, 2), "cosine rule")
lhs = (sp.sqrt(12)+2)/(sp.sqrt(3)-1)
check(sp.simplify(lhs - (4+2*sp.sqrt(3))) == 0, "surd")
check(round(float(lhs), 4) == 7.4641, "7.464")
check(set(sp.solve(x**2+6*x-27)) == {3, -9}, "log quad")
check(close(math.log(3, 3)+math.log(9, 3), 3), "log check")
ff = 2*x**3-5*x**2-4*x+3
check(ff.subs(x, sp.Rational(1, 2)) == 0 and sp.expand((2*x-1)*(x-3)*(x+1)-ff) == 0, "factor thm")
check(F(2, 8)-F(5, 4)-2+3 == 0, "f(1/2) arithmetic")
check(16-4*1 > 0 and 16-36 < 0, "k disc")
check(close(3*9.8-13.4, 16) and close((3*9.8-13.4)/8, 2) and close(13.4+5*2, 23.4) and close(3*9.8-23.4, 6), "connected show")
check(F(1, 2)*F(1, 6)*2+F(1, 3)**2 == F(5, 18), "spinner 5/18")
fk = x**3-k*x**2+5*x
check(sp.solve(sp.diff(fk, x).subs(x, 1), k) == [4], "k=4")
check(sp.factor(sp.diff(fk.subs(k, 4), x)) == (x-1)*(3*x-5), "fprime factor")
check(2**3-2**2-2-2 == 0, "verify")
# real-case line-before arithmetic
check(close((32-19.6)/5, 2.48), "P2 2019 11(a)")
T = sp.symbols('T')
check(sp.expand(1000*(5*T+sp.Rational(1, 1000)*T**3-sp.Rational(708, 100)*(T-5))) == T**3-2080*T+35400, "P2 2024 11(a)")
kk = sp.symbols('kk')
check(sp.expand(-((2*kk-3)**2-4*kk*(2*kk+1))) == 4*kk**2+16*kk-9, "P2 2024 3(a)")
check(sp.nsimplify((20+25-53)/(2*sp.sqrt(20)*5)) == -2*sp.sqrt(5)/25, "P2 2022 7(a)")
check(F(16+81-49, 72) == F(2, 3), "P2 2025 3(a)")
check(sp.solve(24-4*k+4-16, k) == [3], "P2 2025 4(a)")
check(sp.expand(4*(x-3)**2-16) == 4*x**2-24*x+20, "P2 2025 7(a)")
check(sp.solve(sp.Rational(1, 2)*x*(x - 0)*0 + sp.Rational(3, 2)*k*2 - sp.Rational(3, 2), k) == [sp.Rational(1, 2)], "P2 spec 8")
check(sp.expand(((x+h)**4+2*(x+h)-x**4-2*x)/h - (4*x**3+6*x**2*h+4*x*h**2+h**3+2)) == 0, "P1 2026 5(b)")
check(sp.expand(x**2*(x-sp.Rational(3, 2))*0) == 0 and sp.expand(x**2-8*(x-sp.Rational(3, 2))) == x**2-8*x+12, "P2 2022 6(c)")
check(125+150+125+100 == 500 and 545-500 == 45, "P1 2026 10(a)")
# ---- proof layouts
check(sp.expand((2*n+3)**2-(2*n+1)**2) == 8*n+8, "diff odd squares")
kq = sp.symbols('kq', integer=True)
check(sp.expand((2*kq)**2+3*2*kq+1) == 2*(2*kq**2+3*kq)+1, "even case")
check(sp.expand((2*kq+1)**2+3*(2*kq+1)+1) == 2*(2*kq**2+5*kq+2)+1, "odd case")
check(11**2-11+11 == 121 == 11*11, "counterexample")
check(sp.simplify(sp.tan(x)+1/sp.tan(x) - 1/(sp.sin(x)*sp.cos(x))) == 0, "tan identity")
check(sp.expand((x-2)*(x**2+x+3)) == x**3-x**2+x-6 and 1-12 == -11, "only one root")
p3 = binom.pmf(3, 9, 0.4); p4 = binom.pmf(4, 9, 0.4)
check(close(p3, p4) and round(p3, 4) == 0.2508, "B(9,.4)")
check(sp.binomial(9, 3) == 84 and sp.binomial(9, 4) == 126 and F(126, 84)*F(2, 3) == 1, "ratio")
check(close(0.4**3, 0.064) and close(0.6**6, 0.046656) and close(0.4**4, 0.0256) and close(0.6**5, 0.07776), "powers")
check(F(400, 9) < 45 and r3(400/9) == 44.4, "braking")
check(F(5, 3)*3 == 5 and F(5, 3)*6 == 10, "collinear")
check(sp.simplify(x**2+4*x*(500/x**2) - (x**2+2000/x)) == 0, "box")
# ---- incomplete drills
sols = [a/2 for a in range(0, 720) if abs(math.tan(math.radians(a/2*2)) - 1) < 1e-9]
check(sols == [22.5, 112.5, 202.5, 292.5], f"tan2x {sols}")
sB = 9*math.sin(math.radians(40))/7
B1 = math.degrees(math.asin(sB))
check(round(B1, 1) == 55.7 and round(180-B1, 1) == 124.3 and 180-B1+40 < 180, "ambiguous")
check(F(5, 8)*F(3, 7)*2 == F(15, 28), "counters")
yv = 2*x**3-4*x+5
check(sp.diff(yv, x) == 6*x**2-4 and yv.subs(x, 1) == 3, "curve")
check(sp.expand(x**2+(2*x+5)**2-5) == 5*x**2+20*x+20 and sp.solve(x**2+4*x+4) == [-2] and 2*(-2)+5 == 1 and 4+1 == 5, "tangent")
check(sp.expand((2*kq+1)**2) == 4*(kq**2+kq)+1, "squares mod 4")
check(sp.solve(k**2-9, k) == [-3, 3], "k^2<9")
s_ = 6*t-t**2
check(sp.solve(6-2*t, t) == [3] and s_.subs(t, 3) == 9 and s_.subs(t, 5)-s_.subs(t, 3) == -4, "v=6-2t")
check(12-1.5*8 == 0 and 20+1.5*8 == 32, "fences")
check(math.log(2) > 0, "ln2")
# ---- explain models
check(abs(0.12*200000-24000) < 1e-6 and abs(0.18*80000-14400) < 1e-6, "care home")
check(2400/2000 == 48000/40000 == 1.2 and 2000/40000 == 0.05, "bus")
hp = [180, 185, 190, 195, 200, 205, 210, 215, 220, 1500]
check(sum(hp)/10 == 330 and (hp[4]+hp[5])/2 == 202.5, "house prices")
check(sp.expand((x-2)**2+3) == x**2-4*x+7, "translation")
check(sp.diff(x**3+3*x, x) == 3*x**2+3, "no SP")
# ---- misconceptions tests
check(41**2-41+41 == 1681 == 41**2 and 40**2+40+41 == 1681, "Euler")
check(F(27, 99) == F(3, 11), "recurring")
check(math.hypot(3, 4) == 5, "AD")
check(sp.factor(2*x**2-x-1) == (x-1)*(2*x+1), "factors")
check(4-20 == -16, "disc cubic")
uu = sp.symbols('uu')
check(set(sp.solve(uu**2-6*uu+8)) == {2, 4}, "hidden quad")
check(set(sp.solve(uu**2+7*uu-8)) == {-8, 1}, "cube root")
check(sp.simplify((x**2-4)/(x**2+2*x) - (x-2)/x) == 0, "cancel")
check(sp.expand((sp.sqrt(3)+2)**2) == 7+4*sp.sqrt(3), "square")
check(sp.solve(sp.Eq((x+2)/x, 8), x) == [sp.Rational(2, 7)], "log eq")
check(set(sp.solve(uu**2-uu-2)) == {2, -1}, "log2 quad")
check(sp.diff(5*sp.exp(-2*x), x).subs(x, 0) == -10, "exp deriv")
check(close(math.sin(math.radians(45))+math.cos(math.radians(45)), math.sqrt(2)), "pyth")
check(close(math.cos(math.radians(120)), -0.5), "cos120")
B = math.degrees(math.asin(0.8))
check(round(B, 1) == 53.1 and round(180-B, 1) == 126.9, "sine rule 2")
check(set(sp.solve(3*x**2-12)) == {-2, 2}, "increasing")
check(sp.integrate(4+3*sp.sqrt(x), x) == 4*x+2*x**sp.Rational(3, 2), "int")
check(sp.expand(8+12*(x-2)) == 12*x-16, "tangent y=x^3")
check(sp.integrate(3*x**2, (x, 1, 2)) == 7, "area 7")
check(sp.integrate(x**2-1, (x, 0, 1)) == sp.Rational(-2, 3) and sp.integrate(x**2-1, (x, 1, 2)) == sp.Rational(4, 3), "split area")
check((-9) == (3**2-6*3), "min -9")
check(sp.diff(-6*sp.exp(-sp.Rational(1, 10)*t), t) is not None and sp.diff(20+60*sp.exp(-t/10), t).subs(t, 0) == -6, "rate")
check(sp.expand((x-3)**2+(x*0)) is not None and 12+9+4 == 25, "circle")
check(round(1-binom.cdf(8, 20, 0.25), 4) == 0.0409, "B(20,.25)")
check(round(binom.pmf(30, 100, 0.3), 3) == 0.087, "B(100,.3)")
check(round(4*0.3*0.7**3, 4) == 0.4116, "B(4,.3)")
check(close(2*0.3*0.5, 0.3), "goals")
check(round(1100/12000*100, 2) == 9.17, "proportion")
check(F(2*5+8*15, 10) == 13, "grouped mean")
check(F(91, 6)-F(7, 2)**2 == F(35, 12) and round(math.sqrt(35/12), 2) == 1.71, "dice var")
check(3+1 == 4, "p=1")
check(close(60-5*9.8, 11) and close(11/5, 2.2), "crate")
check(close(2*9.8, 19.6) and close(5*9.8, 49), "tensions")
check(sp.integrate(3*t**2, (t, 0, 2)) == 8, "int v")
check(0.5*12*6 == 36, "trap")
check(round(0.06349, 3) == 0.063 and round(0.06349, 2) == 0.06, "sf dp")
check(sp.sqrt(1-sp.Rational(4, 9)) == sp.sqrt(5)/3, "exact sin")
print("all checks passed:", ok)
