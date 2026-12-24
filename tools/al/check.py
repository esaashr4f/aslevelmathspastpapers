"""A level version. Validate analysis/p{n}-{slug}.json files against docs/schema-analysis.md.
Usage: python3 -I tools/check_analysis.py [files...]   (default: all analysis/p*-*.json)"""
import glob, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CODES = set(json.load(open(os.path.join(ROOT, 'spec/codes-h240.json')))['codes'])
TYPES = {'calculate', 'solve', 'find-expression', 'find-equation', 'show-that', 'prove', 'sketch', 'hypothesis-test',
         'data-read', 'interpret', 'model-evaluate', 'explain', 'state', 'other'}
MOVES = {'algebra', 'substitute', 'complete-square', 'discriminant', 'factor-theorem', 'hence-use', 'chain',
         'choose-method', 'model-translate', 'interpret-context', 'sketch-reason', 'differentiate', 'integrate',
         'trig-identity', 'trig-rule', 'logs', 'linearise', 'binomial-expansion', 'vectors', 'proof-structure',
         'probability', 'calculator-dist', 'inference', 'stats-measure', 'sampling', 'suvat', 'newton2',
         'forces-resolve', 'kin-graph', 'units', 'accuracy', 'verify', 'radians','modulus','functions','partial-fractions','sequences','parametric','implicit','chain-rule','product-quotient','by-parts','by-substitution','differential-equation','numerical-method','small-angle','harmonic-form','contradiction','normal-dist','conditional-prob','correlation-test','moments','friction','projectile','ladder-equilibrium','variable-acceleration'}
REQ = {'q': str, 'section': str, 'marks': int, 'qp_pages': list, 'ms_pages': list, 'spec': list, 'topic': str,
       'type': str, 'command_word': str, 'dr': bool, 'context': str, 'answer': str, 'marking_points': list,
       'guidance': dict, 'pitfalls': list, 'results_used': list, 'in_booklet': list, 'difficulty': int,
       'moves': list, 'scaffolded': bool, 'steps': int, 'hence': bool, 'exact': bool, 'lds': bool, 'why': str, 'figure': bool, 'needs': list}
MARKVAL = re.compile(r'^(M|A|B|E)(\d)')


def check(path):
    errs = []
    d = json.load(open(path))
    m = re.search(r'p(\d)-(\w+)\.json$', path)
    if d.get('paper') != int(m.group(1)) or d.get('slug') != m.group(2):
        errs.append('paper/slug do not match file name')
    total, seen = 0, set()
    for i, p in enumerate(d.get('parts', [])):
        where = f"part {i} ({p.get('q')})"
        for k, t in REQ.items():
            if k not in p: errs.append(f'{where}: missing {k}')
            elif not isinstance(p[k], t) or (t is int and isinstance(p[k], bool)): errs.append(f'{where}: {k} should be {t.__name__}')
        if errs and errs[-1].startswith(where) and 'missing' in errs[-1]: continue
        if not re.fullmatch(r'\d+(\([a-z]\))?(\([ivx]+\))?', p['q']): errs.append(f'{where}: bad label')
        if p['q'] in seen: errs.append(f'{where}: duplicate label')
        seen.add(p['q'])
        if p['section'] not in ('A', 'B'): errs.append(f'{where}: section must be A or B')
        bad = [c for c in p['spec'] if c not in CODES]
        if bad or not 1 <= len(p['spec']) <= 5: errs.append(f'{where}: spec codes {p["spec"]} (unknown: {bad})')
        if p['type'] not in TYPES: errs.append(f'{where}: unknown type {p["type"]}')
        for t in p.get('type2', []):
            if t not in TYPES: errs.append(f'{where}: unknown type2 {t}')
        badm = [x for x in p['moves'] if x not in MOVES]
        if badm or not 1 <= len(p['moves']) <= 5: errs.append(f'{where}: moves {p["moves"]} (unknown: {badm})')
        if p['difficulty'] not in (1, 2, 3): errs.append(f'{where}: difficulty')
        if not 1 <= p['steps'] <= 8: errs.append(f'{where}: steps')
        if not set(p['guidance']) <= {'allow', 'reject', 'notes'}: errs.append(f'{where}: guidance keys')
        mp = 0
        for r in p['marking_points']:
            if not {'code', 'point'} <= set(r): errs.append(f'{where}: marking point needs code and point'); continue
            mm = MARKVAL.match(r['code'].replace('dM', 'M').replace('dep', ''))
            mp += int(mm.group(2)) if mm else 0
            if not mm: errs.append(f"{where}: unreadable mark code {r['code']}")
        if not p.get('withdrawn'):
            total += p['marks']
            if mp != p['marks']: errs.append(f"{where}: marking points sum {mp} != marks {p['marks']}")
        if not p['qp_pages'] or not p['ms_pages']: errs.append(f'{where}: pages missing')
    if total != d.get('total_marks'): errs.append(f'marks sum {total} != total_marks {d.get("total_marks")}')
    if d.get('total_marks') != 100 and not any(p.get('withdrawn') for p in d.get('parts', [])):
        errs.append('total_marks should be 100')
    return errs



CAUSES=set(re.findall(r'^- `([a-z-]+)`:', open(os.path.join(ROOT,'docs/schema-examiners.md')).read().split('## causes')[1], re.M))
def rest(k):
    e=[]; n,slug=k.split('-'); J=lambda d:json.load(open(os.path.join(ROOT,'analysis/al',d,k+'.json')))
    parts={p['q']:p for p in J('parts')['parts']}
    for q,p in parts.items():
        if not 1<=len(p.get('needs',[]))<=8: e.append(f'{q}: needs')
    S=J('solutions')['solutions']
    for q in parts.keys()^S.keys(): e.append(f'solutions: label mismatch {q}')
    for q,s in S.items():
        for f in ('start','lines','answer','check','trap','alt','verified'):
            if f not in s: e.append(f'solution {q}: missing {f}')
        if not s.get('verified'): e.append(f'solution {q}: not verified')
        tot=0
        for l in s.get('lines',[]):
            if l.get('kind') not in ('math','text') or not l.get('w') or 'why' not in l or 'mark' not in l: e.append(f'solution {q}: bad line {str(l)[:60]}'); continue
            if l['w'].count('{')!=l['w'].count('}'): e.append(f"solution {q}: unbalanced braces {l['w'][:50]}")
            if l['w'].count('$')%2: e.append(f"solution {q}: odd $ {l['w'][:50]}")
            tot+=sum(int(x) for x in re.findall(r'[MABE]\*?(\d)',l['mark'] or ''))
        if q in parts and tot!=parts[q]['marks'] and not parts[q].get('withdrawn'): e.append(f"solution {q}: line marks {tot} != {parts[q]['marks']}")
    if slug not in ('specimen','jun2026'):
        x=J('examiners')
        for q,v in x['parts'].items():
            if q not in parts: e.append(f'examiners: unknown part {q}')
            if v.get('performance') not in ('well','mixed','poor'): e.append(f'examiners {q}: performance')
            if v.get('performance')!='well' and (not v.get('causes') or set(v['causes'])-CAUSES): e.append(f"examiners {q}: causes {v.get('causes')}")
    return e
bad=0
for k in sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT,'analysis/al/parts/*.json'))):
    try: r=check(os.path.join(ROOT,'analysis/al/parts',k+'.json'))+rest(k)
    except Exception as x: r=[f'{type(x).__name__}: {x}']
    bad+=bool(r); print('OK ' if not r else 'ERR',k); [print('   ',x) for x in r[:40]]
sys.exit(bool(bad))
