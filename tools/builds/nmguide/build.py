import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = '/home/user/aslevelmathspastpapers'
import content1, content2, content3

nm = {}
lens = {}
for n in (1, 2):
    d = json.load(open(f'{ROOT}/analysis/nearmiss/p{n}.json'))
    for it in d['items']:
        nm[it['id']] = (n, it)
    lens[n] = d['leniencies']

valid = {}
for n in (1, 2):
    for f in os.listdir(f'{ROOT}/analysis'):
        m = re.match(rf'p{n}-(\w+)\.json$', f)
        if m:
            a = json.load(open(f'{ROOT}/analysis/{f}'))
            valid[(n, m.group(1))] = {p['q'] for p in a['parts']}

SEV = {'low': 0, 'medium': 1, 'high': 2}
ORDER = ['dr-working', 'show-that', 'solutions', 'exact-accuracy', 'form-notation', 'inequalities',
         'sketches', 'proof', 'hypothesis-tests', 'stats-wording', 'modelling', 'mechanics', 'marking-rules']
chs = {c['id']: c for c in content1.CH + content2.CH}
problems = []
used = []
out_ch = []

def ref_ok(n, slug, q):
    if q not in valid.get((n, slug), set()):
        problems.append(f'bad ref P{n} {slug} {q}')

def wc(s): return len(s.split())

for cid in ORDER:
    c = chs[cid]
    traps = []
    for t in c['traps']:
        refs, seen = [], set()
        sev = 0
        for sid in t['src']:
            n, it = nm[sid]
            used.append(sid)
            sev = max(sev, SEV[it['severity']])
            for r in it['refs']:
                key = (n, r['slug'], r['q'])
                if key not in seen:
                    seen.add(key); refs.append({'paper': n, 'slug': r['slug'], 'q': r['q']})
                    ref_ok(*key)
        for key in t.get('extra', []):
            if key not in seen:
                seen.add(key); refs.append({'paper': key[0], 'slug': key[1], 'q': key[2]}); ref_ok(*key)
        sessions = len({r['slug'] for r in refs})
        # severity: recompute rule floor (>=3 sessions -> high)
        if sessions >= 3: sev = 2
        if wc(t['rule']) > 60: problems.append(f"rule too long {t['id']} {wc(t['rule'])}")
        if wc(t['why']) > 50: problems.append(f"why too long {t['id']} {wc(t['why'])}")
        o = {'id': t['id'], 'source_ids': t['src'], 'title': t['title'],
             'severity': ['low', 'medium', 'high'][sev], 'sessions': sessions,
             'marks_at_stake': t['marks'], 'rule': t['rule'], 'why': t['why'],
             'lost': t['lost'], 'scores': t['scores'], 'check': t['check']}
        if 'drift' in t: o['drift'] = t['drift']
        o['refs'] = refs
        traps.append(o)
    out_ch.append({'id': c['id'], 'title': c['title'], 'summary': c['summary'], 'traps': traps})

allids = set(nm)
missing = allids - set(used)
dups = {x for x in used if used.count(x) > 1}
if missing: problems.append(f'unused source ids {sorted(missing)}')
if dups: problems.append(f'duplicate source ids {sorted(dups)}')

len_out, lused = [], []
for rule, meaning, srcs in content3.LEN:
    refs, seen = [], set()
    for n, i in srcs:
        lused.append((n, i))
        for r in lens[n][i]['refs']:
            key = (n, r['slug'], r['q'])
            if key not in seen:
                seen.add(key); refs.append({'paper': n, 'slug': r['slug'], 'q': r['q']}); ref_ok(*key)
    len_out.append({'rule': rule, 'meaning': meaning, 'refs': refs})
for n in (1, 2):
    for i in range(len(lens[n])):
        if (n, i) not in lused: problems.append(f'unused leniency P{n} #{i}')

drift = []
for d in content3.DRIFT:
    for n, s, q in d['refs']: ref_ok(n, s, q)
    drift.append({'rule': d['rule'], 'history': d['history'], 'safe_habit': d['safe_habit'],
                  'refs': [{'paper': n, 'slug': s, 'q': q} for n, s, q in d['refs']]})

iw = wc(content3.INTRO)
if not 150 <= iw <= 250: problems.append(f'intro words {iw}')
if not 15 <= len(content3.CHECKLIST) <= 25: problems.append('checklist size')

ids = [t['id'] for c in out_ch for t in c['traps']]
if len(ids) != len(set(ids)): problems.append('duplicate trap ids')

guide = {'title': 'Near misses: how correct mathematics still loses marks',
         'papers': 'OCR AS Level Mathematics A (H230) Papers 1 and 2, specimen to June 2026',
         'intro': content3.INTRO, 'chapters': out_ch, 'drift': drift,
         'leniencies': len_out, 'checklist': content3.CHECKLIST}
print('intro words', iw)
for c in out_ch: print(c['id'], len(c['traps']))
print('traps', len(ids), 'leniencies', len(len_out))
if problems:
    print('\n'.join(problems)); sys.exit(1)
json.dump(guide, open(f'{ROOT}/data/nearmiss-guide.json', 'w'), ensure_ascii=False, indent=1)
print('written')
