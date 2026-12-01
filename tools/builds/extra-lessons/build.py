import json, sys, os, re
from fractions import Fraction as F
from math import sin, cos, tan, asin, acos, atan, radians, degrees, pi, sqrt, log, isclose
from itertools import product
sys.path.insert(0, os.path.dirname(__file__))
from venn import venn
from tree import tree
from others import datatypes, sector, triginequal, radar, discrete

REPO = "/home/user/aslevelmathspastpapers"

# ---------------- numeric verification ----------------
def r3(x):  # 3 s.f.
    from math import floor, log10
    return round(x, -int(floor(log10(abs(x)))) + 2)

# Venn concrete
assert 18 - 7 == 11 and 12 - 7 == 5 and 30 - 23 == 7
assert F(18, 30) + F(12, 30) - F(7, 30) == F(23, 30)
assert F(16, 30) == F(8, 15)
assert F(18, 30) * F(12, 30) == F(216, 900) and F(216, 900) != F(7, 30)
assert F(7, 30) * 30 == 7 and F(18, 30) * F(12, 30) * 30 == F(36, 5)  # 7.2 students
# Venn W1
assert 45 + 30 - 68 == 7 and 38 + 7 + 23 + 12 == 80
assert F(61, 80) == F(38 + 23, 80) and F(45, 80) * F(30, 80) == F(27, 128)
assert round(7 / 45, 3) == 0.156 and round(27 / 128, 3) == 0.211
# Venn W2
reg = dict(F=25, G=17, S=23, FG=6, FS=5, GS=3, FGS=4)
assert sum(reg.values()) == 83 and 40 + 30 + 35 - 10 - 9 - 7 + 4 == 83
assert reg["F"] + reg["FG"] + reg["FS"] + 4 == 40 and reg["G"] + 6 + 3 + 4 == 30 and reg["S"] + 5 + 3 + 4 == 35
assert F(15, 18) == F(5, 6)
# Venn W3
assert isclose(0.4 + 0.5 - 0.7, 0.2)
# Venn W4
assert F(15, 33) * F(14, 32) == F(35, 176) and round(35 / 176, 3) == 0.199
# Venn practice
assert F(25 - (14 + 9 - 4), 25) == F(6, 25)
assert F(1, 10) / F(45, 100) == F(2, 9) and F(35, 100) / F(70, 100) == F(1, 2)
assert F(6, 10) * F(25, 100) == F(15, 100)
assert F(35, 100) * F(45, 100) == F(1575, 10000)
assert F(36, 100) / F(6, 10) == F(6, 10)
assert F(6, 100) / F(3, 10) == F(2, 10) and F(6, 100) / F(2, 10) == F(3, 10)
assert 22 + 25 + 20 - 9 - 7 - 8 == 43 and 7 + 9 + 6 + 8 + 6 + 7 + 1 == 44
assert 22 - 8 - 6 - 1 == 7 and 25 - 8 - 7 - 1 == 9 and 20 - 6 - 7 - 1 == 6
x = 8; assert 6 * x + 12 == 60
assert F(24, 60) * F(32, 60) == F(16, 75) and F(8, 60) == F(2, 15) and F(16, 75) != F(2, 15)
# Venn reasoning: P(A u B) >= 0.3; P(C|P), P(P|C)
assert F(7, 18) != F(7, 12)
# jun2019 Q12 check of reading
assert 7 + 25 + 12 + 3 + 8 + 10 + 20 + 15 == 100
assert F(25, 100) * F(36, 99) + F(18, 100) * F(37, 99) == F(87, 550)

# Tree concrete
assert F(5, 8) * F(4, 7) == F(20, 56) == F(5, 14)
assert F(5, 8) * F(3, 7) == F(15, 56) and F(3, 8) * F(2, 7) == F(6, 56)
assert F(20 + 6, 56) == F(13, 28) and 1 - F(5, 14) == F(9, 14) == F(36, 56)
assert F(21, 56) == F(3, 8) and F(15, 21) == F(5, 7)
assert F(5, 8) + F(3, 8) - F(15, 56) == F(41, 56)
# general P(second blue)
for r in range(1, 8):
    for b in range(1, 8):
        assert F(r, r + b) * F(b, r + b - 1) + F(b, r + b) * F(b - 1, r + b - 1) == F(b, r + b)
# Tree W1
assert F(3, 10) * F(2, 9) == F(1, 15) and 2 * F(3, 10) * F(7, 9) == F(7, 15)
assert 1 - F(7, 10) * F(6, 9) == F(8, 15) == F(1, 15) + F(7, 15)
# W2
assert isclose(0.3 * 0.4 + 0.7 * 0.1, 0.19) and F(12, 100) / F(19, 100) == F(12, 19) and round(12 / 19, 3) == 0.632
# W3
assert 12 + 9 + 14 + 6 + 4 + 5 + 2 + 8 == 60
assert F(6, 60) * F(14, 59) + F(18, 60) * F(15, 59) == F(1, 10)
# W4
assert isclose(0.65 ** 4, 0.17850625) and r3(1 - 0.65 ** 4) == 0.821
assert isclose(log(0.05) / log(0.65), 6.954, abs_tol=1e-3)
assert 1 - 0.65 ** 6 < 0.95 <= 1 - 0.65 ** 7 and round(1 - 0.65 ** 6, 4) == 0.9246 and round(1 - 0.65 ** 7, 4) == 0.951
# Tree practice
assert F(1, 2) * F(1, 6) == F(1, 12)
assert F(16 + 36, 100) == F(13, 25) and F(12 + 30, 90) == F(7, 15)
assert r3(1 - 0.92 ** 3) == 0.221
assert isclose(0.02 * 0.95 + 0.98 * 0.04, 0.0582) and r3(0.019 / 0.0582) == 0.326
assert 1 - F(20 + 12 + 6, 132) == F(47, 66) and r3(47 / 66) == 0.712
assert 2 * F(18, 80) * F(22, 79) == F(99, 790) and r3(99 / 790) == 0.125
assert F(6, 50) * F(11, 49) + F(16, 50) * F(12, 49) == F(129, 1225) and r3(129 / 1225) == 0.105
for n in (1, 6):
    assert F(n * (n - 1) + 6, (n + 3) * (n + 2)) == F(1, 2)
assert [n for n in range(0, 50) if F(n * (n - 1) + 6, (n + 3) * (n + 2)) == F(1, 2)] == [1, 6]
assert isclose(0.5 * 0.5 * 0.2, 0.05)
sp = {1: 0.5, 2: 0.3, 3: 0.2}
assert isclose(sum(sp[a] * sp[b] * sp[c] for a, b, c in product(sp, repeat=3) if c > a + b), 0.05)
assert isclose(1 - 0.99 ** 5, 0.04901, abs_tol=1e-5)
# real-paper values quoted in the tree lesson
assert 3 * F(3, 25) ** 2 * F(1, 5) == F(27, 3125)
assert 1 - F(5, 8) ** 2 == F(39, 64)
assert 2 * F(35, 60) * F(5, 59) == F(35, 354)

# Data types
assert round(2143 / 5, 1) == 428.6 and r3(2143 / 5 / 1000) == 0.429
assert (20 / 10, 30 / 5, 24 / 15) == (2, 6, 1.6) and isclose(1.6 * 2, 3.2)
assert 3 * 6 + 5 * 1.6 == 26
assert 4180 / 5 == 836 and r3(836 / 500) == 1.67
assert (3 / 10, 4 / 20, 1 / 5) == (0.3, 0.2, 0.2)
assert [round(f / 28 * 360, 1) for f in (12, 8, 5, 3)] == [154.3, 102.9, 64.3, 38.6]
assert 35 / 5 == 7 and 45 / 15 == 3
assert [round(150 / 18, 2), round(330 / 47, 2), 120 / 25] == [8.33, 7.02, 4.8]
assert 4000 / 50000 == 0.08 and 3500 / 20000 == 0.175

# Sector
assert isclose(40 / 360 * 2 * pi * 6, 4 * pi / 3) and round(4 * pi / 3, 2) == 4.19
assert round(4 * pi, 2) == 12.57 and round(18 * sin(radians(40)), 2) == 11.57
assert r3(4 * pi - 18 * sin(radians(40))) == 0.996 and round(12 * sin(radians(20)), 2) == 4.10
arc = 35 / 360 * 2 * pi * 8; chord = 16 * sin(radians(17.5))
sec = 35 / 360 * pi * 64; tri = 32 * sin(radians(35))
assert r3(arc) == 4.89 and r3(chord) == 4.81 and isclose(chord ** 2, 128 - 128 * cos(radians(35)))
assert round(sec, 3) == 19.548 or round(sec, 2) == 19.55
assert r3(sec - tri) == 1.19 and r3(arc + chord) == 9.70
th = 10 * 360 / (14 * pi); assert round(th, 2) == 81.85 and isclose(th / 360 * pi * 49, 35)
minor = 150 / 360 * pi * 25 - 12.5 * sin(radians(150)); assert r3(minor) == 26.5 and isclose(125 * pi / 12, 150 / 360 * 25 * pi)
major = pi * 25 - minor; assert r3(major) == 52.1
assert isclose(major, 210 / 360 * 25 * pi - 12.5 * sin(radians(210)))
assert isclose(75 / 360 * 24 * pi, 5 * pi) and r3(24 + 5 * pi) == 39.7
assert isclose(50 * 360 / (40 * pi), 450 / pi) and r3(sqrt(450 / pi)) == 12.0
m = 100 / 360 * 16 * pi - 8 * sin(radians(100)); assert r3(16 * pi - m) == 44.2
assert isclose(16 * pi - m, 260 / 360 * 16 * pi - 8 * sin(radians(260)))
c = (64 + 64 - 100) / 128; assert c == 0.21875; t = degrees(acos(c)); assert round(t, 1) == 77.4
assert r3(t / 360 * pi * 64 - 32 * sin(radians(t))) == 12.0
assert isclose(0.5 * 100 * sin(radians(60)), 25 * sqrt(3))
# nov2020 P2 Q1 values quoted
assert r3(2 * 9.5 * sin(radians(12.5))) == 4.11 and r3(25 / 360 * pi * 9.5 ** 2 - 0.5 * 9.5 ** 2 * sin(radians(25))) == 0.619

# Trig inequalities: brute-force each answer
def check(ineq, intervals, lo, hi, step=0.01, skip=()):
    n = int(round((hi - lo) / step))
    for i in range(n + 1):
        th = lo + i * step
        if any(abs(th - s) < 1e-9 for s in skip):
            continue
        # stay away from critical values (rounded) by 0.06 deg
        near = any(abs(th - e) < 0.06 for iv in intervals for e in iv[:2])
        if near:
            continue
        inside = any(a < th < b for a, b in intervals)
        assert ineq(th) == inside, (th, ineq(th), inside)
S = lambda d: sin(radians(d)); C = lambda d: cos(radians(d)); Tn = lambda d: tan(radians(d))
check(lambda d: S(d) > 0.5, [(30, 150)], 0, 360)
check(lambda d: C(d) <= -0.4, [(113.58, 246.42)], 0, 360)
check(lambda d: 2 * C(d) ** 2 + 3 * S(d) - 3 > 1e-12, [(30, 90), (90, 150)], 0, 360)
check(lambda d: abs(C(2 * d)) > 1e-9 and Tn(2 * d) >= 1, [(22.5, 45), (112.5, 135)], 0, 179.99)
check(lambda d: S(d) <= 0.3, [(-1, 17.46), (162.54, 361)], 0, 360)
check(lambda d: abs(C(d)) > 1e-9 and sqrt(3) * Tn(d) < 1, [(-1, 30), (90, 210), (270, 361)], 0, 360)
check(lambda d: 6 * C(d) ** 2 - C(d) - 1 > 0, [(-1, 60), (109.47, 250.53), (300, 361)], 0, 360)
check(lambda d: 3 * C(d) ** 2 > 2 + S(d), [(0, 25.74), (154.26, 230.14), (309.86, 360)], 0.01, 359.99)
check(lambda d: abs(C(d)) > 1e-9 and 2 * S(d) > Tn(d), [(0, 60), (90, 180), (270, 300)], 0.01, 359.99, skip=(90, 270))
check(lambda d: 6 * C(d) ** 2 > S(d) + 4, [(0, 30), (150, 221.81), (318.19, 360)], 0.01, 359.99)  # jun2019 P2 6(b)
check(lambda d: S(d) > C(d), [(45, 225)], 0, 360)
check(lambda d: abs(C(d)) > 1e-9 and Tn(d) < 1, [(-1, 45), (90, 225), (270, 361)], 0, 359.99)
assert round(degrees(acos(-0.4)), 2) == 113.58 and round(degrees(asin(-2 / 3)), 2) == -41.81
assert round(degrees(acos(-1 / 3)), 2) == 109.47 and round(degrees(asin(0.3)), 2) == 17.46
s1 = (-1 + sqrt(13)) / 6; s2 = (-1 - sqrt(13)) / 6
assert round(s1, 4) == 0.4343 and round(s2, 4) == -0.7676 and round(degrees(asin(s2)), 1) == -50.1

# Radar
A = [30000, 20000, 25000, 22000, 15000, 8000]; B = [3000, 1200, 2000, 2400, 2200, 1200]
assert sum(A) == 120000 and sum(B) == 12000
assert [round(100 * a / 120000, 1) for a in A] == [25.0, 16.7, 20.8, 18.3, 12.5, 6.7]
assert [round(100 * b / 12000, 1) for b in B] == [25.0, 10.0, 16.7, 20.0, 18.3, 10.0]
assert round(100 * 3400 / 12000, 1) == 28.3 and round(100 * 23000 / 120000, 1) == 19.2
assert 45000 / 120000 == 0.375 and round(3200 / 12000 * 100, 1) == 26.7
def parea(r): return 0.5 * sin(radians(360 / len(r))) * sum(r[i] * r[(i + 1) % len(r)] for i in range(len(r)))
assert round(parea([30, 20, 25, 22, 15, 8]), 1) == 1013.2 and round(parea([30, 8, 25, 15, 20, 22]), 1) == 959.1
assert parea([4, 4, 4, 4]) == 32 or isclose(parea([4, 4, 4, 4]), 32)
Cc = [18000, 9000, 15000, 16000, 14000, 8000]; D = [1500, 1600, 1400, 1000, 700, 300]
assert sum(Cc) == 80000 and sum(D) == 6500
assert 9000 / 80000 == 0.1125 and round(1600 / 6500 * 100, 1) == 24.6 and 22000 / 80000 == 0.275 and round(1000 / 6500 * 100, 1) == 15.4
assert 14000 / 80000 == 0.175 and round(700 / 6500 * 100, 1) == 10.8

# Discrete
k = F(1, 10); assert k * (1 + 2 + 3 + 4) == 1
pk = {1: F(1, 10), 2: F(2, 10), 3: F(3, 10), 4: F(4, 10)}
assert pk[4] ** 2 == F(16, 100) and sum(pk[a] * pk[b] for a, b in product(pk, repeat=2) if a + b == 5) == F(1, 5)
eq = sum(v ** 2 for v in pk.values()); assert eq == F(3, 10) and (1 - eq) / 2 == F(35, 100)
assert sum(pk[a] * pk[b] for a, b in product(pk, repeat=2) if a > b) == F(35, 100)
f = {x: F(5, 100) * x * (x + 1) for x in (1, 2, 3)}; assert f == {1: F(1, 10), 2: F(3, 10), 3: F(6, 10)} and f[2] + f[3] == F(9, 10)
q = {x: F(x + 1, 10) for x in range(4)}
assert q[2] + q[3] == F(7, 10) and sum(q[a] * q[b] for a, b in product(q, repeat=2) if a * b == 0) == F(19, 100)
d2 = {1: F(15, 100), 2: F(3, 10), 3: F(35, 100), 4: F(2, 10)}; assert sum(d2.values()) == 1 and d2[1] + d2[2] == F(45, 100)
assert sum(d2[a] * d2[b] for a, b in product(d2, repeat=2) if a + b == 5) == F(27, 100)
assert F(1, 2) * (1 - F(4, 100)) == F(48, 100) and 1 / F(4, 100) == 25
spec = {1: 0.6, 2: 0.3, 3: 0.1}; assert isclose(sum(spec[a] * spec[b] for a, b in product(spec, repeat=2) if b > a), 0.27)
assert isclose(0.5 * (1 - 0.46), 0.27)
p3 = {1: F(5, 10), 2: F(3, 10), 3: F(2, 10)}
assert sum(p3[a] * p3[b] for a, b in product(p3, repeat=2) if b > a) == F(31, 100) == (1 - sum(v ** 2 for v in p3.values())) / 2
pp = {0: F(1, 10), 1: F(3, 10), 2: F(1, 5), 3: F(2, 5)}; assert sum(pp.values()) == 1
assert sum(pp[a] * pp[b] for a, b in product(pp, repeat=2) if a * b > a + b) == F(8, 25)
sp6 = {1: F(1, 3), 2: F(1, 2), 3: F(1, 6)}
dist = {}
for a, b in product(sp6, repeat=2):
    dist[a + b] = dist.get(a + b, 0) + sp6[a] * sp6[b]
assert dist == {2: F(1, 9), 3: F(1, 3), 4: F(13, 36), 5: F(1, 6), 6: F(1, 36)}
assert dist[4] * dist[2] + dist[6] * dist[3] == F(4, 81)
assert sum(dist[s] * dist[t] for s in dist for t in dist if s == 2 * t) == F(4, 81)
n20 = {1: F(4, 10), 2: F(3, 10), 3: F(2, 10), 4: F(1, 10)}
assert sum(n20[a] * n20[b] * n20[c] for a, b, c in product(n20, repeat=3) if c >= a + b) == F(193, 1000)
assert sum(n20[a] * n20[b] * n20[c] for a, b, c in product(n20, repeat=3) if c > a + b) == F(9, 125)
assert F(6, 11) * (1 + F(1, 2) + F(1, 3)) == 1
assert F(1, 2) * (1 - F(2, 100)) == F(49, 100)
# jun2026 real question numbers quoted
j = {1: F(1, 2), 2: F(1, 3), 3: F(1, 6)}
jd = {}
for a, b in product(j, repeat=2):
    jd[a + b] = jd.get(a + b, 0) + j[a] * j[b]
assert jd[5] == F(1, 9) and jd[4] * jd[2] + jd[6] * jd[3] == F(17, 216)
# jun2025 Q11 quoted answer 1/2
z = {1: F(1, 8), 2: F(3, 8), 3: F(1, 6), 4: F(1, 3)}
assert sum(z.values()) == 1 and sum(z[a] * z[b] for a, b in product(z, repeat=2) if a + b > 5) == F(1, 2)
# nov2021 Q13(a) real answer 5/12 (cross-check of the analysis)
nv = {0: F(1, 12), 1: F(1, 4), 2: F(1, 6), 3: F(1, 2)}
assert sum(nv[a] * nv[b] for a, b in product(nv, repeat=2) if a * b > a + b) == F(5, 12)
print("all numeric checks passed")

# ---------------- assemble + schema validation ----------------
lessons = [venn, tree, datatypes, sector, triginequal, radar, discrete]
KEYS = ["id", "title", "why", "premises", "words", "concrete_case", "explain", "derivations", "beyond_as", "method",
        "exam_technique", "worked", "diagram", "calculator", "traps", "reasoning_checks", "practice", "real_questions"]
MARK = re.compile(r"^((M|A|B|E)\d(dep)?( (M|A|B|E)\d)*)?$")
for ls in lessons:
    assert list(ls.keys()) == KEYS, (ls["id"], list(ls.keys()))
    for p_ in ls["premises"]:
        assert set(p_) == {"statement", "kind"} and p_["kind"] in ("definition", "convention", "established result")
    for w in ls["words"]:
        assert set(w) == {"term", "meaning"}
    for d_ in ls["derivations"]:
        assert set(d_) == {"result", "steps"} and d_["steps"]
    for i, m_ in enumerate(ls["method"], 1):
        assert m_["step"] == i and set(m_) == {"step", "do", "why"}
    for wk in ls["worked"]:
        for ln in wk["lines"]:
            assert set(ln) == {"text", "mark", "why"} and MARK.match(ln["mark"]), ln["mark"]
        assert any(ln["mark"] for ln in wk["lines"])
    for pr in ls["practice"]:
        assert pr["level"] in ("graded", "exam") and isinstance(pr["marks"], int) and pr["solution"]
    for tr in ls["traps"]:
        assert set(tr) == {"wrong", "right", "evidence"}
    nw, npr = len(ls["worked"]), len(ls["practice"])
    if ls["id"] in ("venn", "tree"):
        assert nw >= 3 and npr >= 8, ls["id"]
    else:
        assert nw >= 2 and npr >= 4, ls["id"]
    assert all(x["level"] == "graded" for x in ls["practice"][:2])
    assert ls["practice"][-1]["level"] == "exam"

# refs: every real question must exist in the analysis files
for ls in lessons:
    for rq in ls["real_questions"]:
        fn = f"{REPO}/analysis/p{rq['paper']}-{rq['slug']}.json"
        parts = {p_["q"] for p_ in json.load(open(fn))["parts"]}
        assert rq["q"] in parts, (ls["id"], rq)
    assert len({json.dumps(r_) for r_ in ls["real_questions"]}) == len(ls["real_questions"])
# paper/question refs quoted in text: check they exist
txt = json.dumps(lessons, ensure_ascii=False)
for m_ in re.finditer(r"(jun20\d\d|nov20\d\d|specimen) (P[12] )?Q(\d+(\([a-z]+\))?(\([ivx]+\))?)", txt):
    slug, paper, q = m_.group(1), m_.group(2), m_.group(3)
    papers = [int(paper[1])] if paper else [1, 2]
    found = False
    for pnum in papers:
        fn = f"{REPO}/analysis/p{pnum}-{slug}.json"
        if os.path.exists(fn):
            qs = {p_["q"] for p_ in json.load(open(fn))["parts"]}
            if q in qs or any(x_.startswith(q + "(") or x_ == q for x_ in qs):
                found = True
    assert found, m_.group(0)
assert "⚠" in txt
for ls in lessons:
    assert any("⚠" in b for b in ls["beyond_as"]), ls["id"]

out = {
 "title": "Extra lessons for examined topics with no other source",
 "qualification": "OCR AS Level Mathematics A (H230)",
 "written_for": "docs/learner-profile.md and docs/writing-standard.md: premises labelled, results derived, concrete case first, exam technique separate, ⚠ where AS simplifies.",
 "verification": "Every number in these lessons was checked in Python (scratchpad build.py), with exact fractions for probabilities and brute-force interval checks for every trigonometric inequality. Real-question references were checked against analysis/p{1,2}-*.json; traps cite the mark schemes (text/p*-ms.txt) and the examiners' reports (analysis/examiners/).",
 "schema": {"lesson_keys": KEYS, "mark_codes": "M1, A1, B1, E1 (several codes separated by spaces when one line earns more than one mark); empty string for a line that earns no mark on its own"},
 "lessons": lessons
}
with open(f"{REPO}/data/extra-lessons.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
json.load(open(f"{REPO}/data/extra-lessons.json"))
print("written", {ls["id"]: (len(ls["worked"]), len(ls["practice"]), len(ls["real_questions"])) for ls in lessons})
