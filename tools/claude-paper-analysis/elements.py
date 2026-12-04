"""Coverage elements for H230, weighted by share of real marks that need them.
Categories: spec points, knowledge items, skills, templates (question families), moves+features."""
import json, glob, collections, re
ROOT = __file__.rsplit('/tools/', 1)[0]
W = {'spec': .35, 'knowledge': .20, 'skills': .20, 'template': .10, 'moves': .15}

def load_parts():
    parts = {}
    for f in sorted(glob.glob(ROOT + '/analysis/p[12]-*.json')):
        d = json.load(open(f))
        for p in d['parts']:
            key = (f"p{d['paper']}-{d['slug']}", p['q'])
            parts[key] = dict(p, paper=d['paper'], slug=d['slug'], key=key)
    return parts

def qnum(q): return re.match(r'\d+', q).group()

def tags():
    """returns parts dict, and per part: {cat: set(elements)}"""
    parts = load_parts()
    T = {k: collections.defaultdict(set) for k in parts}
    for k, p in parts.items():
        T[k]['spec'] |= set(p.get('spec') or [])
        T[k]['moves'] |= set(p.get('moves') or [])
        for f in ('dr', 'exact', 'hence', 'lds'):
            if p.get(f): T[k]['moves'].add('feature:' + f)
        cw = (p.get('command_word') or '').lower()
        if 'show' in cw: T[k]['moves'].add('feature:show-that')
        if 'prove' in cw: T[k]['moves'].add('feature:prove')
    ki = json.load(open(ROOT + '/data/knowledge-index.json'))['items']
    for it in ki:
        for r in it['parts']:
            k = (f"p{r['paper']}-{r['slug']}", r['q'])
            if k in T: T[k]['knowledge'].add(it['id'])
    for s in json.load(open(ROOT + '/data/skills.json'))['skills']:
        for r in s['parts']:
            k = (r['paper'], r['q'])
            if k in T: T[k]['skills'].add(s['id'])
    ta = json.load(open(ROOT + '/analysis/templates-assign.json'))
    for pk, qs in ta.items():
        for q, v in qs.items():
            k = (pk, q)
            if k in T:
                for t in (v.get('template'), v.get('secondary')):
                    if t: T[k]['template'].add(t)
    return parts, T

def weights(parts, T):
    """element weight = total marks of real parts needing it"""
    w = {c: collections.Counter() for c in W}
    for k, p in parts.items():
        for c in W:
            for e in T[k][c]: w[c][e] += p['marks']
    return w

def score(covered, w):
    """covered: {cat:set} -> overall coverage and per-cat"""
    per = {}
    for c in W:
        tot = sum(w[c].values())
        per[c] = sum(w[c][e] for e in covered[c] if e in w[c]) / tot if tot else 0
    return sum(W[c] * per[c] for c in W), per
