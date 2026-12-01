"""Run the same rule classifier on the exam question-paper text, to calibrate against the human tags."""
import json, glob, re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify import *
R = '/home/user/aslevelmathspastpapers/'
CH = {'1.01': 1, '1.02': 3, '1.03': 6, '1.04': 9, '1.05': 10, '1.06': 7, '1.07': 13, '1.08': 15, '1.09': 13, '1.10': 12, '2.01': 16, '2.02': 16,
      '2.03': 17, '2.04': 17, '2.05': 18, '3.01': 19, '3.02': 20, '3.03': 21}
DR = r'detailed reasoning'


def strip_maths(s):
    toks = s.split()
    keep = [t for t in toks if not re.search(r'[0-9=+\-−×÷^√π∫θ°′\']', t) and (len(t) > 1 or t in ('a', 'A'))]
    return ' '.join(keep)


def parse(path, specimen=False):
    txt = open(path).read()
    if specimen:
        txt = txt.split('SAMPLE MARK SCHEME')[0]
    parts = {}
    q = 0; stem = ''; cur = None; pa = None
    for ln in txt.split('\n'):
        if re.search(r'©\s*OCR|Turn over|BLANK PAGE|END OF QUESTION PAPER', ln):
            continue
        m = re.match(r'^\s{0,6}(\d{1,2})(?:\s{2,}(\S.*))?\s*$', ln)
        if m and int(m.group(1)) == q + 1:
            q += 1; stem = m.group(2) or ''; pa = None; cur = str(q); parts[cur] = stem
            rest = stem
            mp = re.match(r'^\(([a-h])\)\s*(?:\((i{1,3}|iv|v)\)\s*)?(.*)$', rest.strip())
            if mp:
                pa = mp.group(1); stem = ''
                cur = '%d(%s)' % (q, pa) + ('(%s)' % mp.group(2) if mp.group(2) else ''); parts[cur] = mp.group(3)
                parts['%d#stem' % q] = ''
            continue
        if q == 0:
            continue
        mp = re.match(r'^\s*\(([a-h])\)\s*(?:\((i{1,3}|iv|v|vi)\)\s*)?(.*)$', ln)
        if mp:
            if cur == str(q):
                parts['%d#stem' % q] = parts.pop(cur)
            pa = mp.group(1)
            cur = '%d(%s)' % (q, pa) + ('(%s)' % mp.group(2) if mp.group(2) else ''); parts[cur] = mp.group(3); continue
        mr = re.match(r'^\s*\((i{1,3}|iv|v|vi)\)\s*(.*)$', ln)
        if mr and pa:
            base = '%d(%s)' % (q, pa)
            if cur == base:
                parts[base + '#stem'] = parts.pop(cur)
            cur = base + '(%s)' % mr.group(1); parts[cur] = mr.group(2); continue
        if cur:
            parts[cur] += ' ' + ln
    return parts


rows = []
for f in sorted(glob.glob(R + 'analysis/p[12]-*.json')):
    d = json.load(open(f))
    slug = d['slug']; n = d['paper']
    path = R + 'text/p%d-%s-qp.txt' % (n, slug) if slug != 'specimen' else R + 'text/p%d-specimen-qpms.txt' % n
    parts = parse(path, slug == 'specimen')
    for p in d['parts']:
        if p.get('withdrawn'):
            continue
        t = parts.get(p['q'])
        if t is None:
            continue
        qn = re.match(r'\d+', p['q']).group(0)
        stem = parts.get(qn + '#stem', '') + ' ' + parts.get(re.sub(r'\((i{1,3}|iv|v|vi)\)$', '', p['q']) + '#stem', '')
        cmd = strip_maths(re.sub(r'\[\d+\]', '', t)); full = strip_maths(stem) + ' ' + cmd
        ch = CH.get(p['spec'][0][:4], 3)
        ty = ctype(cmd, full, ch, '')
        mv = cmoves(ty, cmd, full, ch, '', 'practice-paper')
        hp = '(' in p['q']
        di = cdiff(ty, mv, cmd, full, 'practice-paper', hp, False, None, None)
        mv = finalize_moves(ty, mv, di, cmd, full, 'practice-paper', hp)
        rows.append(dict(paper=n, slug=slug, q=p['q'], human_type=p['type'], human_d=p['difficulty'], human_moves=p['moves'],
                         auto_type=ty, auto_d=di, auto_moves=mv, dr=p['dr'], auto_dr=bool(re.search(DR, stem + t, re.I)), cmd=cmd[:200]))
tot = sum(1 for f in glob.glob(R + 'analysis/p[12]-*.json') for p in json.load(open(f))['parts'] if not p.get('withdrawn'))
print('matched', len(rows), 'of', tot)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'exam_auto.json'), 'w'), indent=0)
ta = sum(r['human_type'] == r['auto_type'] for r in rows)
print('type agreement %.1f%%' % (100 * ta / len(rows)))
cm = collections.Counter((r['human_d'], r['auto_d']) for r in rows)
print('difficulty human->auto', sorted(cm.items()), 'exact %.1f%%' % (100 * sum(v for (a, b), v in cm.items() if a == b) / len(rows)))
for k in ('human_d', 'auto_d'):
    c = collections.Counter(r[k] for r in rows); print(k, {x: round(100 * c[x] / len(rows), 1) for x in (1, 2, 3)})
for k in ('human_type', 'auto_type'):
    c = collections.Counter(r[k] for r in rows); print(k, {x: round(100 * v / len(rows), 1) for x, v in c.most_common()})
print('DR agreement', sum(r['dr'] == r['auto_dr'] for r in rows), len(rows))
