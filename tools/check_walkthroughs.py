"""Validate data/walkthroughs/*.json against docs/schema-walkthroughs.md."""
import glob, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SK = {s['id'] for s in (lambda d: d['skills'] if isinstance(d, dict) else d)(json.load(open(os.path.join(ROOT, 'data/skills.json'))))}
TP = json.load(open(os.path.join(ROOT, 'data/templates.json')))
TP = {t['id'] for t in (TP['templates'] if isinstance(TP, dict) else TP)}
COV = json.load(open(os.path.join(ROOT, 'analysis/skills-coverage.json')))['mapping']
MV = re.compile(r'(?:dM|M|A|B|E)(\d)')
def val(code):
    return sum(int(m.group(1)) for m in MV.finditer(code.replace('dep', '')))
def check(path):
    e = []; d = json.load(open(path)); slug = os.path.basename(path)[:-5]
    an = json.load(open(os.path.join(ROOT, 'analysis', slug + '.json')))
    want = [p['q'] for p in an['parts']]; marks = {p['q']: p['marks'] for p in an['parts']}
    got = [p.get('q') for p in d.get('parts', [])]
    if d.get('paper') != slug: e.append('paper field must be ' + slug)
    if got != want: e.append(f'labels/order differ from analysis: missing {sorted(set(want)-set(got))} extra {sorted(set(got)-set(want))}')
    for p in d.get('parts', []):
        q = p.get('q'); w = f'{q}:'
        for k, t in {'marks': int, 'skills': list, 'recognise': str, 'plan': list, 'lines': list, 'answer': str, 'dont_lose': list, 'check': str}.items():
            if not isinstance(p.get(k), t): e.append(f'{w} {k} missing/wrong type')
        if q in marks and p.get('marks') != marks[q]: e.append(f'{w} marks {p.get("marks")} != {marks[q]}')
        bad = [s for s in p.get('skills', []) if s not in SK]
        if bad: e.append(f'{w} unknown skills {bad}')
        need = {s for r in COV.get(slug, {}).get(q, []) for s in r['skills']}
        miss = need - set(p.get('skills', []))
        if miss: e.append(f'{w} skills missing from coverage map {sorted(miss)}')
        if p.get('template') not in (None, '') and p['template'] not in TP: e.append(f'{w} unknown template {p["template"]}')
        tot = sum(val(l.get('mark', '') or '') for l in p.get('lines', []))
        if q in marks and tot != marks[q] and not an['parts'][want.index(q)].get('withdrawn'): e.append(f'{w} line marks sum {tot} != {marks[q]}')
        for l in p.get('lines', []):
            if not l.get('text') or not l.get('why'): e.append(f'{w} line needs text and why')
            if l.get('skill') and l['skill'] not in SK: e.append(f'{w} line skill {l["skill"]} unknown')
        if not p.get('recognise', '').strip() or len(p.get('plan', [])) < 1: e.append(f'{w} recognise/plan empty')
    return e
files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'data/walkthroughs/*.json')))
bad = 0
for f in files:
    er = check(f); bad += bool(er)
    print(('OK  ' if not er else 'ERR ') + os.path.basename(f) + ('' if not er else f' ({len(er)})'))
    for x in er[:40]: print('   ', x)
sys.exit(1 if bad else 0)
