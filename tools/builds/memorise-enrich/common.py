import math
from fractions import Fraction as Fr
import sympy as sp
from scipy.stats import binom

x, y, h, k, t, n = sp.symbols('x y h k t n', real=True)
ENTRIES = {}


def E(cid, why, beyond, question, answer, check):
    assert cid not in ENTRIES, cid
    assert 2 <= len(why) <= 6, (cid, len(why))
    ENTRIES[cid] = dict(why=why, beyond_as=beyond, question=question, answer=answer, check=check)


def eq(a, b, tol=1e-9):
    return abs(float(a) - float(b)) < tol


def same(e1, e2):
    return sp.simplify(sp.expand(e1 - e2)) == 0


def r3(v):
    """round to 3 s.f."""
    v = float(v)
    if v == 0:
        return 0.0
    return round(v, -int(math.floor(math.log10(abs(v)))) + 2)


def d(deg):
    return math.radians(deg)
