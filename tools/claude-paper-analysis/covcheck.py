"""Score invented papers with the same weights as cover.py.
usage: python3 covcheck.py claude-paper/source/p1-claude.json [more.json ...] [--missing N]
Reads each part's tags {spec, knowledge, skills, template(s), moves, dr, exact, hence, lds, command_word}.
Prints overall coverage, per category, unknown ids, and the heaviest uncovered elements."""
import json, sys, collections
from elements import tags, weights, score, W
parts, T = tags(); w = weights(parts, T)
args = [a for a in sys.argv[1:] if not a.startswith('--')]
nmiss = int(sys.argv[sys.argv.index('--missing') + 1]) if '--missing' in sys.argv else 15
if '--missing' in sys.argv: args = [a for a in args if a != str(nmiss)]
cov = {c: set() for c in W}; unknown = collections.defaultdict(set); marks = 0; npart = 0
def walk(d):
    for s in d.get('sections', []):
        for q in s.get('questions', []):
            for p in q.get('parts', []): yield p
for f in args:
    d = json.load(open(f))
    for p in walk(d):
        npart += 1; marks += p.get('marks', 0); t = p.get('tags', {})
        el = {'spec': set(t.get('spec') or []), 'knowledge': set(t.get('knowledge') or []),
              'skills': set(t.get('skills') or []), 'moves': set(t.get('moves') or []),
              'template': set([t['template']] if isinstance(t.get('template'), str) else (t.get('template') or [])) | set(t.get('templates') or [])}
        for fl in ('dr', 'exact', 'hence', 'lds'):
            if t.get(fl): el['moves'].add('feature:' + fl)
        cw = (t.get('command_word') or '').lower()
        if 'show' in cw: el['moves'].add('feature:show-that')
        if 'prove' in cw: el['moves'].add('feature:prove')
        for c in W:
            for e in el[c]:
                (cov[c].add(e) if e in w[c] else unknown[c].add(e))
s, per = score(cov, w)
print(f'{len(args)} file(s), {npart} parts, {marks} marks')
print(f'OVERALL {s:.1%}  ' + '  '.join(f'{c} {v:.0%}' for c, v in per.items()))
for c in W:
    if unknown[c]: print(f'  unknown {c} ids (not in real data, ignored): {sorted(unknown[c])}')
print('Heaviest uncovered elements (marks in real papers):')
for c in W:
    miss = [(e, m) for e, m in w[c].most_common() if e not in cov[c]][:nmiss]
    print(f'  {c}: ' + ', '.join(f'{e} ({m})' for e, m in miss))
