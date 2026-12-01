# WARNING: rebuilding data/memorise.json from scratch wipes the why/beyond_as/reasoning_check enrichment and two fixes.
# After any rebuild, re-run tools/builds/memorise-enrich/apply.py.
import json, glob, re, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from cards import SECTIONS

REPO = "/home/user/aslevelmathspastpapers"
os.chdir(REPO)

# ---------- corpus of parts
parts = {}  # (paper, slug, q) -> dict(needs, text, ru)
order = {}
for f in sorted(glob.glob("analysis/p[12]-*.json")):
    a = json.load(open(f))
    km = json.load(open(f.replace("analysis/", "analysis/knowmap/")))
    for i, p in enumerate(a["parts"]):
        key = (a["paper"], a["slug"], p["q"])
        k = km["parts"][p["q"]]
        ru = " ; ".join(p.get("results_used", []))
        txt = " ; ".join([k.get("assumed", ""), k.get("detail", ""), " ".join(k.get("given", [])), ru,
                          p.get("context", ""), str(p.get("answer", "")), p.get("topic", ""),
                          " ".join(m["point"] for m in p.get("marking_points", []))])
        parts[key] = dict(needs=set(k["needs"]), text=txt, ru=ru)
        order[key] = i

SLUG_ORDER = ["specimen", "jun2018", "jun2019", "nov2020", "nov2021", "jun2022", "jun2023", "jun2024", "jun2025", "jun2026"]
def sortkey(key):
    return (SLUG_ORDER.index(key[1]), key[0], order[key])

knowledge = {i["id"]: i for i in json.load(open("data/knowledge.json"))["items"]}
gaps = {g["id"]: g for g in json.load(open("data/gaps.json"))}
spec = {o["code"] for o in json.load(open("spec/outcomes.json"))["outcomes"]}

def match_parts(c):
    rx = re.compile(c["rx"], re.I) if c["rx"] else None
    hits = set()
    for key, p in parts.items():
        if set(c["k"]) & p["needs"]:
            if rx is None or rx.search(p["text"]):
                hits.add(key)
        elif c["wide"] and p["ru"] and re.search(c["wide"], p["ru"], re.I):
            hits.add(key)
    for g in c["gaps"]:
        for w in gaps[g]["seen_where"]:
            key = (w["paper"], w["slug"], w["q"])
            assert key in parts, (g, key)
            hits.add(key)
    return sorted(hits, key=sortkey)

errors = []
out_sections = []
allcards = []
ids = set()
for s in SECTIONS:
    cards = []
    for c in s["cards"]:
        if c["id"] in ids: errors.append("dup id " + c["id"])
        ids.add(c["id"])
        for k in c["k"]:
            if k not in knowledge: errors.append(f"{c['id']}: bad knowledge {k}")
        for sp in c["s"]:
            if sp not in spec: errors.append(f"{c['id']}: bad spec {sp}")
        nw = len(c["back"].split())
        if nw > 40: errors.append(f"{c['id']}: back {nw} words")
        hits = match_parts(c)
        card = {"id": c["id"], "front": c["front"], "back": c["back"]}
        if c["note"]: card["note"] = c["note"]
        card.update({"knowledge": c["k"], "spec": c["s"], "freq": len(hits),
                     "refs": [{"paper": p, "slug": sl, "q": q} for p, sl, q in hits]})
        cards.append(card)
        allcards.append((s["title"], card))
    out_sections.append({"id": s["id"], "title": s["title"], "cards": cards})

def kfreq(kid):
    return sum(1 for p in parts.values() if kid in p["needs"])

def krefs(kid):
    return [{"paper": a, "slug": b, "q": c} for a, b, c in sorted([k for k, p in parts.items() if kid in p["needs"]], key=sortkey)]

booklet = [
    {"item": "Binomial series and ⁿCr", "knowledge": "F-binomial-series",
     "given": "(a + b)ⁿ = aⁿ + ⁿC₁aⁿ⁻¹b + ⁿC₂aⁿ⁻²b² + … + bⁿ for positive integer n, with ⁿCr = n!/(r!(n − r)!).",
     "not_given": "0! = 1, ⁿC₀ = 1 and ⁿCr = ⁿC₍ₙ₋ᵣ₎; that the term in xʳ uses ⁿCr with (bx)ʳ including b's sign and power; the term in xʳ is the (r + 1)th term; multiplying by another bracket for a product's coefficient; choosing x to approximate; the link to binomial probabilities via (q + p)ⁿ."},
    {"item": "Differentiation from first principles", "knowledge": "F-first-principles",
     "given": "f′(x) = lim h→0 [f(x + h) − f(x)]/h.",
     "not_given": "The expansions of (x + h)² and (x + h)³; the layout (substitute, expand, cancel f(x), divide by h, then let h → 0, writing 'lim' on each line until h is removed); the chord-gradient meaning; the power rule for everything else."},
    {"item": "Standard deviation", "knowledge": "F-sd",
     "given": "sd = √(Σ(x − x̄)²/n) = √(Σx²/n − x̄²) and the frequency versions √(Σf(x − x̄)²/Σf) = √(Σfx²/Σf − x̄²).",
     "not_given": "Mean x̄ = Σx/n or Σfx/Σf; variance = sd²; class midpoints for grouped data (giving estimates); use σₓ (divisor n) on the calculator; outlier rules (x̄ ± 2sd, 1.5 × IQR); median, quartiles and IQR; effects of outliers and coding."},
    {"item": "Binomial distribution B(n, p)", "knowledge": "F-binomial-dist",
     "given": "P(X = x) = ⁿCₓ pˣ(1 − p)ⁿ⁻ˣ; mean np; variance np(1 − p).",
     "not_given": "The four modelling conditions and how to criticise them in context; P(X ≥ x) = 1 − P(X ≤ x − 1) and P(X < x) = P(X ≤ x − 1) for the calculator's cumulative function; hypothesis-test language (H₀, H₁, p-value, critical region, conclusion in context); correct notation in place of calculator syntax."},
    {"item": "Constant acceleration (suvat)", "knowledge": "F-suvat",
     "given": "v = u + at, s = ut + ½at², s = ½(u + v)t, v² = u² + 2as, s = vt − ½at².",
     "not_given": "They hold only for constant acceleration (otherwise use v = ds/dt, a = dv/dt and integrals); choosing a positive direction and the equation missing the unwanted variable; g = 9.8 m s⁻² and a = −g when up is positive; unit conversions; v–t graph gradient and area; deriving them from a v–t graph."},
]
for b in booklet:
    b["freq"] = kfreq(b["knowledge"])
    b["refs"] = krefs(b["knowledge"])

one_page = [
    {"section": "Algebra", "lines": [
        "aᵐaⁿ = aᵐ⁺ⁿ, aᵐ/aⁿ = aᵐ⁻ⁿ, (aᵐ)ⁿ = aᵐⁿ, a⁰ = 1, a⁻ⁿ = 1/aⁿ, a^(m/n) = (ⁿ√a)ᵐ",
        "√(ab) = √a√b; rationalise 1/(a + √b) with (a − √b)",
        "x = (−b ± √(b² − 4ac))/2a; b² − 4ac >, =, < 0: 2, 1 (repeated/tangent), 0 real roots",
        "a(x + p)² + q: turning point (−p, q), min if a > 0",
        "(x − a) factor ⇔ f(a) = 0; (ax − b) factor ⇔ f(b/a) = 0",
        "(x − a)(x − b) > 0: x < a or x > b;  < 0: a < x < b; ×(−1) flips the sign",
        "f(x) + a up; f(x + a) left; af(x) stretch ×a in y; f(ax) stretch ×1/a in x; −f(x), f(−x) reflect in x-, y-axis",
        "y = k/x: asymptotes both axes; y = k/x²: both branches above; (x − a)² touches, (x − a)³ inflects",
        "y ∝ x ⇒ y = kx; y ∝ 1/x ⇒ y = k/x"]},
    {"section": "Coordinate geometry", "lines": [
        "m = Δy/Δx; y − y₁ = m(x − x₁); parallel m₁ = m₂; perpendicular m₁m₂ = −1",
        "distance √(Δx² + Δy²); midpoint ((x₁ + x₂)/2, (y₁ + y₂)/2)",
        "(x − a)² + (y − b)² = r²; x² + y² + 2gx + 2fy + c = 0: centre (−g, −f), r = √(g² + f² − c)",
        "semicircle angle 90°; perpendicular from centre bisects chord; tangent ⟂ radius"]},
    {"section": "Trigonometry", "lines": [
        "sin 30 = 1/2, cos 30 = √3/2, tan 30 = 1/√3; sin 45 = cos 45 = 1/√2, tan 45 = 1; sin 60 = √3/2, cos 60 = 1/2, tan 60 = √3",
        "sin(180 − θ) = sin θ; cos(360 − θ) = cos θ; tan(180 + θ) = tan θ; CAST",
        "sin, cos period 360°, range [−1, 1]; tan period 180°, asymptotes 90° + 180°n; sin kx period 360/k",
        "tan θ = sin θ/cos θ; sin²θ + cos²θ = 1",
        "a/sin A = b/sin B; a² = b² + c² − 2bc cos A; area ½ab sin C (ambiguous case: 180° − θ)",
        "sector (θ/360)πr², arc (θ/360)2πr"]},
    {"section": "Exponentials and logs", "lines": [
        "y = aˣ ⇔ x = logₐ y; logₐ a = 1, logₐ 1 = 0; ln = logₑ, e^(ln x) = x",
        "log ab = log a + log b; log(a/b) = log a − log b; log aᵏ = k log a",
        "aˣ = b ⇒ x = ln b/ln a; reject roots giving log(≤ 0); eˣ > 0",
        "aˣ through (0, 1), asymptote y = 0; ln x through (1, 0), asymptote x = 0",
        "d/dx e^(kx) = ke^(kx); half-life ln 2/k; e^(−kt) → 0",
        "y = axⁿ: log y = n log x + log a;  y = kbˣ: log y = x log b + log k"]},
    {"section": "Calculus", "lines": [
        "d/dx kxⁿ = knxⁿ⁻¹; ∫kxⁿ dx = kxⁿ⁺¹/(n + 1) + c (n ≠ −1); rewrite as powers first",
        "tangent y − y₁ = f′(a)(x − a); normal gradient −1/f′(a)",
        "stationary: dy/dx = 0; d²y/dx² > 0 min, < 0 max; increasing f′ > 0",
        "∫ₐᵇ f dx = F(b) − F(a); area below axis is negative: split at roots"]},
    {"section": "Vectors", "lines": [
        "|xi + yj| = √(x² + y²); direction tan θ = y/x from i; components r cos θ i + r sin θ j",
        "AB = b − a; midpoint ½(a + b); parallel ⇔ a = λb; unit vector a/|a|"]},
    {"section": "Statistics", "lines": [
        "population, sample, census, sampling frame; SRS, systematic, stratified, opportunity, cluster, quota",
        "FD = frequency/width; area ∝ frequency; median (n + 1)/2th; IQR = Q3 − Q1",
        "x̄ = Σfx/Σf; variance = Σx²/n − x̄²; outlier: beyond Q1 − 1.5IQR, Q3 + 1.5IQR or x̄ ± 2sd",
        "correlation ≠ causation; don't extrapolate; compare location and spread in context",
        "P(A ∪ B) = P(A) + P(B) − P(A ∩ B); ME: P(A ∩ B) = 0; independent: P(A ∩ B) = P(A)P(B); P(A|B) = P(A ∩ B)/P(B)",
        "B(n, p): fixed n, two outcomes, independent, constant p; P(X ≥ x) = 1 − P(X ≤ x − 1)",
        "H₀: p = p₀, H₁: p < / > / ≠ p₀; reject H₀ if p-value < α (α/2 each tail); 'sufficient evidence to suggest …' in context"]},
    {"section": "Mechanics", "lines": [
        "kg, m, s; N = kg m s⁻²; km h⁻¹ ÷ 3.6 = m s⁻¹; g = 9.8 m s⁻²",
        "v = ds/dt, a = dv/dt; s = ∫v dt, v = ∫a dt (+ c); suvat only for constant a",
        "s–t gradient = v; v–t gradient = a, area = displacement; at rest v = 0, max v when a = 0",
        "N1: no resultant force ⇔ constant velocity; N2: F = ma; N3: equal and opposite; W = mg",
        "light: same tension; inextensible: same acceleration; smooth: no friction; particle: no size/rotation"]},
]

intro = ("Everything you must know by heart for OCR AS Mathematics A (H230). The formulae booklet gives only the binomial series and ⁿCr, "
         "differentiation from first principles, the standard deviation formulae, B(n, p) with its mean and variance, and the suvat equations; "
         "everything else here must be recalled. Each card has a prompt (front) and an exact answer (back), with the knowledge items and spec points it "
         "covers and how many of the 531 past-paper parts (19 papers, specimen to June 2026) used it (freq, with refs). Drill the cards by covering the back, "
         "start with the most-used ones, then learn the one-page sheet and what the booklet leaves out.")

out = {"intro": intro, "sections": out_sections, "booklet": booklet, "one_page": one_page}

# ---------- validation
for s in out["sections"]:
    for c in s["cards"]:
        assert c["freq"] == len(c["refs"])
        for r in c["refs"]:
            assert (r["paper"], r["slug"], r["q"]) in parts
for b in booklet:
    for r in b["refs"]:
        assert (r["paper"], r["slug"], r["q"]) in parts
if errors:
    print("\n".join(errors)); sys.exit(1)

json.dump(out, open("data/memorise.json", "w"), ensure_ascii=False, indent=1)
json.load(open("data/memorise.json"))
print("parts", len(parts), "cards", len(allcards))
for s in out_sections:
    print(f"  {s['id']:9s} {len(s['cards']):3d}  freq-sum {sum(c['freq'] for c in s['cards'])}")
print("zero-freq:", [c["id"] for _, c in allcards if c["freq"] == 0])
print("TOP 25")
for t, c in sorted(allcards, key=lambda x: -x[1]["freq"])[:25]:
    print(f"  {c['freq']:3d} {c['id']:20s} {t}: {c['front'][:60]}")
print("booklet", [(b["item"], b["freq"]) for b in booklet])
