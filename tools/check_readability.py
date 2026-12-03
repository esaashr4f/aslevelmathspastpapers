#!/usr/bin/env python3
"""Advisory readability checker for student-facing JSON text (docs/plain-writing.md).

Usage:
  python3 tools/check_readability.py [files...] [--limit N] [--strict] [--summary-only] [--glossary PATH]

With no files it checks data/*.json, data/walkthroughs/*.json, tools/builds/map/plain/*.json and
tools/builds/skills/plain/*.json. It walks only student-facing string fields: keys that hold ids,
references, code or checks are skipped, and so are strings that look like code, paths or ids.

For each file it reports:
  ids       internal ids in prose (N-…, F-…, S-ALG-007, R-…, T-…, V-…, IDEA-…, WHY-…, part ids,
            template slugs) written in running text
  long      sentences over 30 words
  banned    banned words and phrases (simply, obviously, clearly, trivially, just, i.e., e.g., cf.,
            iff, wlog, imagine, think of it like, it's like, is like a, a bit like)
  unglossed symbols, mark codes and technical terms that appear in the text but have no alias
            in data/glossary.json
then a summary, with up to --limit examples per category (default 3).
It is advisory: the exit code is 0 unless --strict is given and something was flagged.
"""
import argparse, glob, json, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DEFAULT_GLOBS = ['data/*.json', 'data/walkthroughs/*.json', 'tools/builds/map/plain/*.json',
                 'tools/builds/skills/plain/*.json']

# Keys whose values are ids, references, data or code, never prose.
SKIP_KEYS = {
    'id', 'ids', 'ref', 'refs', 'pid', 'pids', 'skill', 'skills', 'spec', 'because', 'chk', 'aliases', 'paper',
    'papers', 'q', 'hash', 'url', 'urls', 'key', 'slug', 'file', 'files', 'path', 'paths', 'checked', 'check_code',
    'sympy', 'python', 'code', 'mark', 'ao', 'kind', 'type', 'type2', 'template', 'templates', 'knowledge',
    'prereqs', 'combines_with', 'see', 'next', 'go', 'layer', 'pos', 'consequences', 'sources', 'source',
    'built', 'tags', 'qp', 'ms', 'er', 'pdf', 'img', 'page', 'pages', 'qp_pages', 'ms_pages', 'session',
    'sessions', 'slugs', 'area', 'areas', 'icon', 'nodes_used', 'uses', 'used_by', 'parts', 'evidence_refs',
    'sim', 'sims', 'techniques', 'links', 'link', 'related', 'depends', 'requires', 'qregions', 'segs', 'stats',
    'counts', 'count', 'n', 'difficulty', 'marks', 'role', 'moves', 'results_used', 'in_booklet', 'ref_format',
    'rounding', 'meta', 'trap_ids', 'nm', 'gap', 'gaps_ids', 'node', 'foundation', 'idea', 'why_id',
}
CODE_HINT = re.compile(r'\bassert\b|==|\bimport\b|\bsympy\b|\bsp\.|\blambda\b|\bdef \w+\(|^https?://|\.pdf\b|\.json\b|\.py\b|\bexpand\(|\bsolve\(')
ID_ONLY = re.compile(r'^[A-Za-z0-9_.*()/-]+$')

# ---------------- sentences ----------------
ABBREV = ['s.f.', 'd.p.', 's.d.', 'e.g.', 'i.e.', 'etc.', 'cf.', 'vs.', 'approx.', 'Fig.', 'fig.', 'no.', 'No.', 'Q.', 'Dr.', 'St.', 'p.']


def sentences(text):
    """Split text into sentences: at . ! ? followed by whitespace, ignoring common abbreviations and decimals."""
    t = text
    for a in ABBREV:
        t = re.sub(r'(?<![A-Za-z])' + re.escape(a), a.replace('.', '\x00'), t)
    parts = re.split(r'(?<=[.!?])["”’)]?\s+|\n+', t)
    return [p.replace('\x00', '.').strip() for p in parts if p and p.strip()]


def word_count(sentence):
    """Words = whitespace tokens containing a letter or digit (bare symbols such as = or × are not words)."""
    return sum(1 for tok in sentence.split() if re.search(r'[A-Za-z0-9À-ɏͰ-Ͽ]', tok))


# ---------------- banned words ----------------
BANNED = re.compile(
    r"\b(simply|obviously|clearly|trivially|just|iff|wlog|imagine|imagining)\b|(?<!\w)(i\.e\.|e\.g\.|cf\.)"
    r"|think of it (?:like|as)|it'?s (?:a bit )?like|is (?:a bit )?like a|a bit like", re.I)

# ---------------- internal ids ----------------
ID_RES = [
    re.compile(r'(?<![\w-])N-[A-Z]{2,}-[A-Za-z0-9-]+'),          # Map nodes N-LOG-definition
    re.compile(r'(?<![\w-])F-[A-Z]{3,}(?![\w-])'),                 # Map foundations F-FUNCTION
    re.compile(r'(?<![\w-])S-[A-Z]{2,}-\d{3}\b'),                  # skills S-ALG-007
    re.compile(r'(?<![\w-])(?:IDEA|WHY)-[A-Za-z0-9-]+'),           # ideas, why-entries
    re.compile(r'(?<![\w-])[FRTVSLMC]-[a-z][a-z0-9]*(?:-[a-z0-9]+)+'),  # knowledge ids R-trig-graphs, T-solve-quadratic
    re.compile(r'(?<![\w-])[RTVLMC]-[a-z]{3,}(?![\w-])'),          # one-word knowledge ids R-weight, V-exact
    re.compile(r'(?<![\w/-])p[12]-(?:specimen|jun\d{4}|nov\d{4})(?:-[\w()]+)*'),  # part / paper ids
    re.compile(r'(?<![\w-])p[12]-nm-\d+'),                         # near-miss ids
]


ORDINARY_COMPOUNDS = {'first-principles', 'curve-sketching'}  # template ids that are also ordinary hyphenated words


def load_template_slugs():
    slugs = set()
    p = os.path.join(ROOT, 'data', 'templates.json')
    try:
        d = json.load(open(p))
        for t in d.get('templates', []):
            if '-' in t.get('id', '') and t['id'] not in ORDINARY_COMPOUNDS:
                slugs.add(t['id'])
    except Exception:  # noqa: BLE001
        pass
    return slugs


# ---------------- glossary coverage ----------------
MARK_CODE = re.compile(r'(?<![\w*])(?:d?[MABE]\d(?:\s?(?:dep\*{0,2}|\*{1,2}|FT|ft|f))?|dM\d|AO[123](?:\.\d[abc]?)?|cao|cso|oe|isw|AG|soi|www|nfww|BC|DR|SC|SR|awrt|rot|BOD|MR|NR|FT|ft)(?![\w])')
SUPERSCRIPT = set('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿˣʸᵃᵇᶜᵏᵐʳᵗᵖᵘʰⁱʲᵢᵀ')
SUBSCRIPT = set('₀₁₂₃₄₅₆₇₈₉₊₋ₐₑₓₙₖᵣᵢₜᵦ')
MATH_CHARS = set('√∛±∓≈≠≤≥≡⇒⇐⇔∴→↦∞∈∉∪∩∅ℕℤℚℝΣ∑∫∝πθαβφλμσδΔ⟂⊥∥∠°✓✗⚠~^′″ȳ\u0304')

# Technical words a GCSE-level reader may not know. Each must be covered by some glossary alias
# (case-insensitive, whole word; a plural "s" is allowed).
TECH_TERMS = '''
asymptote binomial coefficient collinear conjugate converse counter-example cubic decreasing definite
derivative differentiate differentiation discriminant displacement equilibrium exponential extrapolation
factorise factorial gradient histogram hypothesis identity increasing indefinite inequality integral
integrate integration intercept interquartile irrational kinematics logarithm magnitude median midpoint
modulus mutually normal optimisation outlier parameter perpendicular polynomial quadrant quadratic
quartile radian rational rationalise reciprocal resultant scalar significance simultaneous stationary
stratified surd tangent tension trigonometry variance vector velocity vertex inextensible pulley particle
friction acceleration deceleration suvat cumulative quota systematic cluster opportunity census sampling
frame representative biased categorical qualitative quantitative discrete continuous frequency density
correlation causation bivariate regression percentile coding asymptotic transformation translation stretch
reflection proportional proportion consecutive divisible quotient remainder chord radius diameter semicircle
sine cosine amplitude periodic period hypotenuse acute obtuse sector arc logarithms ln exponent index indices
calculus inflection antiderivative component unit-vector position-vector cohort migration two-tailed
one-tailed critical p-value null alternative trial binomial distribution uniform independent conditional
complement venn tree-diagram expectation subscript inverse domain coordinates origin axes axis
premise convention deduction exhaustion conjecture specimen examiners mark-scheme determine verify hence
exact context significant decimal truncate rounding'''.split()


TECH_RE = re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, TECH_TERMS), key=len, reverse=True)) + r')s?(?![\w-])', re.I)


def load_glossary(path):
    try:
        g = json.load(open(path))
    except Exception:  # noqa: BLE001
        return None
    cs, ci = set(), set()
    for t in g.get('terms', []):
        for a in t.get('aliases', []):
            cs.add(a)  # every alias in its written case (mark codes are matched case-sensitively)
            ci.add(a.lower())
        ci.add(t.get('term', '').lower())
    chars = set(''.join(cs | ci))
    return {'cs': cs, 'ci': ci, 'chars': chars}


_COVER = {}


def term_covered(term, gl):
    if term in _COVER:
        return _COVER[term]
    _COVER[term] = _term_covered(term, gl)
    return _COVER[term]


def _term_covered(term, gl):
    t = term.lower().replace('-', ' ')
    for a in gl['ci']:
        al = a.lower().replace('-', ' ')
        if al == t or al == t + 's' or al + 's' == t or re.search(r'(?<!\w)' + re.escape(t) + r's?(?!\w)', al):
            return True
    return False


# ---------------- walking ----------------
HARD_SKIP = {'chk', 'checked', 'check_code', 'aliases', 'meta', 'counts', 'stats', 'qregions', 'segs', 'sources',
             'built', 'ref_format', 'rounding', 'sympy', 'python', 'code', 'url', 'urls', 'hash'}


def _is_leafy(v):
    """True for a string/number, or a list (of lists) of strings/numbers: the shape of an id or reference field."""
    if isinstance(v, (str, int, float, bool)) or v is None:
        return True
    if isinstance(v, list):
        return all(_is_leafy(x) for x in v)
    return False


def student_strings(obj, path=()):
    if isinstance(obj, dict):
        for k, v in obj.items():
            kl = str(k).lower()
            if kl in HARD_SKIP or str(k).startswith('_'):
                continue
            if kl in SKIP_KEYS and _is_leafy(v):
                continue  # an id/reference field; a list of objects under the same key is still walked
            yield from student_strings(v, path + (str(k),))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from student_strings(v, path + (str(i),))
    elif isinstance(obj, str):
        s = obj.strip()
        if not s or CODE_HINT.search(s):
            return
        yield '/'.join(path), s


def check_file(fp, gl, slugs, tech_present):
    res = defaultdict(list)
    try:
        data = json.load(open(fp))
    except Exception as ex:  # noqa: BLE001
        res['error'].append(('', str(ex)))
        return res, 0
    nstr = 0
    for where, s in student_strings(data):
        nstr += 1
        prose = ' ' in s and not ID_ONLY.match(s)
        if prose:
            # internal ids in running text
            for rx in ID_RES:
                for m in rx.finditer(s):
                    res['ids'].append((where, m.group(0)))
            if slugs:
                for tok in re.findall(r'(?<![\w{-])[a-z0-9]+(?:-[a-z0-9]+)+(?![\w}-])', s):
                    if tok in slugs:
                        res['ids'].append((where, tok))
            for sent in sentences(s):
                n = word_count(sent)
                if n > 30:
                    res['long'].append((where, f'{n} words: {sent[:90]}…'))
            for m in BANNED.finditer(s):
                res['banned'].append((where, m.group(0).lower()))
        if gl is not None:
            for m in MARK_CODE.finditer(s):
                tok = m.group(0)
                base = re.sub(r'\s', '', tok)
                core = re.sub(r'(dep\*{0,2}|\*{1,2}|FT|ft|f)$', '', base)
                one = re.sub(r'^(d?[MABE])\d$', r'\g<1>1', core)  # B4 is covered by the entry that explains B1/B2
                if not ({tok, base, core, one} & gl['cs']):
                    res['unglossed'].append((where, tok))
            for ch in set(s) & MATH_CHARS:
                if ch not in gl['chars']:
                    res['unglossed'].append((where, ch))
            if set(s) & SUPERSCRIPT and not (gl['chars'] & SUPERSCRIPT):
                res['unglossed'].append((where, 'superscript'))
            if set(s) & SUBSCRIPT and not (gl['chars'] & SUBSCRIPT):
                res['unglossed'].append((where, 'subscript'))
            for term in {m.group(1).lower() for m in TECH_RE.finditer(s)}:
                tech_present[term] += 1
                if not term_covered(term, gl):
                    res['unglossed'].append((where, term))
    return res, nstr


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='*')
    ap.add_argument('--limit', type=int, default=3, help='examples per category per file (default 3)')
    ap.add_argument('--strict', action='store_true', help='exit 1 if anything is flagged')
    ap.add_argument('--summary-only', action='store_true', help='print only the per-file counts and totals')
    ap.add_argument('--glossary', default=os.path.join(ROOT, 'data', 'glossary.json'))
    a = ap.parse_args()

    files = a.files or sorted(f for g in DEFAULT_GLOBS for f in glob.glob(os.path.join(ROOT, g)))
    gl = load_glossary(a.glossary)
    slugs = load_template_slugs()
    cats = ['ids', 'long', 'banned', 'unglossed']
    totals, tech_present = Counter(), Counter()
    by_value = {c: Counter() for c in cats}
    rows = []
    for fp in files:
        res, nstr = check_file(fp, gl, slugs, tech_present)
        rel = os.path.relpath(fp, ROOT)
        counts = {c: len(res.get(c, [])) for c in cats}
        for c in cats:
            totals[c] += counts[c]
            for _, v in res.get(c, []):
                by_value[c][v if c != 'long' else 'long'] += 1
        rows.append((rel, nstr, counts, res))

    print('Readability check (advisory) — docs/plain-writing.md')
    if gl is None:
        print(f'  (no glossary at {os.path.relpath(a.glossary, ROOT)}: glossary coverage not checked)')
    print(f'{"file":58} {"strings":>8} {"ids":>6} {"long":>6} {"banned":>7} {"unglossed":>10}')
    for rel, nstr, counts, res in rows:
        print(f'{rel:58} {nstr:8} {counts["ids"]:6} {counts["long"]:6} {counts["banned"]:7} {counts["unglossed"]:10}')
        if 'error' in res:
            print(f'    ERROR: {res["error"][0][1]}')
        if a.summary_only:
            continue
        for c in cats:
            for where, v in res.get(c, [])[:a.limit]:
                print(f'    [{c}] {where}: {v}')
    print('-' * 100)
    print(f'TOTAL {len(files)} files: ids {totals["ids"]}, long sentences {totals["long"]}, '
          f'banned {totals["banned"]}, unglossed {totals["unglossed"]}')
    for c, title in (('ids', 'most frequent internal ids'), ('banned', 'banned words'), ('unglossed', 'unglossed symbols/terms')):
        if by_value[c]:
            top = ', '.join(f'{k} ×{n}' for k, n in by_value[c].most_common(max(a.limit * 5, 10)))
            print(f'  {title}: {top}')
    flagged = sum(totals.values())
    sys.exit(1 if (a.strict and flagged) else 0)


if __name__ == '__main__':
    main()
