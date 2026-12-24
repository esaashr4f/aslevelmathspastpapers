"""Find every H240 question part on the page, in the question paper and the mark scheme.
The expected parts and their pages are known from analysis/al/parts, so labels are looked for in order.
Writes analysis/al/regions.json: {paper: {qp|ms: {file, size: {page: [w,h]}, units: {label: [[page,y0,y1],...]}, stems: {question or parent: segs}}}}"""
import glob, json, os, re, subprocess, sys, tempfile, importlib.util
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
sys.path.insert(0, 'tools')
sp = importlib.util.spec_from_file_location('r', 'tools/regions.py'); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
D = 'past-papers/ocr-a-h240/'
def comps(q): m = re.match(r'(\d+)(.*)', q); return [m[1]] + re.findall(r'\(\w+\)', m[2])
def band(p, kind):
    h, top, bot = p['h'], p['h'] * .045, p['h'] * .955
    for l in p['lines']:
        t = l['text']
        if (l['y'] < h * .1 and re.search(r'H240|Mark Scheme|20XX', t)) or (l['y'] < h * .058 and (re.fullmatch(r'\d+', t) and abs((l['x'] + l['x1']) / 2 - p['w'] / 2) < p['w'] * .1)): top = max(top, l['y1'] + 2)
        if l['y'] > h * .88 and (re.search(r'©|Turn over|^over$|H240|PMT', t) or (re.fullmatch(r'\d+', t) and abs((l['x'] + l['x1']) / 2 - p['w'] / 2) < p['w'] * .1)): bot = min(bot, l['y'] - 2)
        if kind == 'ms' and l['text'].startswith('Question') and l['y'] < h * .3: top = max(top, l['y1'] + 1)
    return top, bot
def tokens(p, pi, kind, qx=None):
    out = []; lim = p['w'] * (.22 if kind == 'qp' else .2); a, b = band(p, kind)
    if kind == 'ms': lim = min([w[0] - 6 for l in p['lines'] for w in l['words'] if w[4] == 'Answer' and l['y'] < p['h'] * .3] or [lim])
    for l in p['lines']:
        if not a - 14 <= l['y'] <= b: continue
        for x, y, x1, y1, t in l['words']:
            if x > lim: break
            if kind == 'ms' and re.fullmatch(r'\((\w|[ivx]+)', t): t += ')'
            m = re.fullmatch(r'(\d{1,2})?\*?((?:\(\w+\))*)\*?', t.strip()) if t.strip() else None
            if not m and kind == 'ms' and re.fullmatch(r'[a-h]|[ivx]+', t): out.append((pi, y, x, f'({t})', kind == 'ms')); continue
            if not m: break
            if m[1]: out.append((pi, y, x, m[1], True))
            for c in re.findall(r'\(\w+\)', m[2]): out.append((pi, y, x + 1, c, True))
    out.sort(key=lambda t: (t[1], t[2]))
    for i, t in enumerate(out):  # a two-digit number broken over two lines, or printed as two words
        for u in out[i + 1:]:
            if t[3] and u[3] and t[3].isdigit() and u[3].isdigit() and len(t[3]) == len(u[3]) == 1 and ((abs(t[2] - u[2]) < 3 and 5 < u[1] - t[1] < 17) or (abs(t[1] - u[1]) < 2 and 0 < u[2] - t[2] < 8)): out[i] = (*t[:3], t[3] + u[3], True); out[out.index(u)] = (*u[:3], '', True); break
    for i, t in enumerate(out):  # the number may sit a little lower than its first part letter
        if t[3].isdigit():
            for j in range(i - 1, -1, -1):
                if out[j][3].startswith('(') and 0 < t[1] - out[j][1] < 17 and out[j][2] > t[2]: t = (t[0], out[j][1] - .1, *t[2:]); out[i] = t
    return sorted([t for t in out if t[3]], key=lambda t: (t[0], round(t[1] / 7), t[2]))
def one(args):
    s, kind = args; f = next((D + n for n in (f'{s}-{kind}.pdf', f'{s}-qpms.pdf') if os.path.exists(D + n)))
    parts = json.load(open(f'analysis/al/parts/{s}.json'))['parts']; tmp = tempfile.mkdtemp()
    subprocess.run(['pdftotext', '-bbox-layout', f, tmp + '/b.html'], check=True); pages = R.load(tmp + '/b.html')
    key = kind + '_pages'; used = sorted({n for p in parts for n in p[key]}); used = list(range(used[0], used[-1] + 1))
    tk = [t for n in used if n <= len(pages) for t in tokens(pages[n - 1], n, kind)]
    pos, prev, starts, miss = 0, [], [], []
    for p in parts:
        c = comps(p['q']); k = 0
        while k < min(len(c), len(prev)) and c[k] == prev[k]: k += 1
        ev = c[k:]; at = []; save = pos
        for j, e in enumerate(ev):
            lo, hi = min(p[key]) - (1 if j == 0 and k == 0 else 0), max(p[key])
            i = next((i for i in range(pos, len(tk)) if tk[i][3] == e and lo <= tk[i][0] <= hi and (k + j or tk[i][2] < pages[tk[i][0] - 1]['w'] * (.11 if kind == 'qp' else .16)) and (not at or (tk[i][0], tk[i][1]) <= (at[0][0] + 1, 9e9))), None)
            if i is None: break
            at.append(tk[i]); pos = i + 1
        if len(at) < len(ev):
            miss.append(p['q']); pos = save if not at else pos
        starts.append((p['q'], c, k, at)); prev = c
    secs = [(n, l['y'] - 3) for n in used for l in pages[n - 1]['lines'] if kind == 'qp' and ((re.match(r'Section [AB]\b', l['text']) and l['x'] > pages[n - 1]['w'] * .2 and len(l['text']) < 45) or re.match(r'END OF QU|Turn over for|PLEASE DO NOT|Copyright Info', l['text']))]
    pad = 4 if kind == 'qp' else 7
    dpi = 72; subprocess.run(['pdftoppm', '-r', str(dpi), '-gray', '-f', str(used[0]), '-l', str(used[-1]), f, tmp + '/p'], check=True)
    img = {int(re.search(r'-(\d+)\.pgm', x)[1]): Image.open(x) for x in glob.glob(tmp + '/p-*.pgm')}
    def snap(pg, y):
        im = img[pg].crop((int(img[pg].width * .06), 0, int(img[pg].width * .94), img[pg].height)); z = dpi / 72; t0, _ = band(pages[pg - 1], kind)
        row = lambda v: im.crop((0, v, im.width, v + 1)).histogram()
        v = int((y - 1) * z); stop = max(int(t0 * z) - 1, int((y - (26 if kind == 'qp' else 16)) * z), 0)
        if kind == 'ms':
            for u in range(int((y + 2) * z), stop, -1):
                if sum(row(u)[:150]) > im.width * .5: return u / z + .6
            return y - pad
        run = 0
        for u in range(v, stop, -1):
            run = run + 1 if not sum(row(u)[:170]) else 0
            if run >= 3: return (u + 1) / z
        return max(y - pad, stop / z)
    starts = [(q, c, k, [(t[0], snap(t[0], t[1]) + pad, *t[2:]) for t in at]) for q, c, k, at in starts]
    marks = [(a[0][0], a[0][1] - pad) for _, _, _, a in starts if a] + secs
    def trim(pg, a, b):
        im = img[pg]; z = dpi / 72; box = im.crop((int(im.width * .04), max(0, int(a * z)), int(im.width * .96), min(im.height, int(b * z)))); bb = box.point(lambda v: 255 if v < 170 else 0).getbbox()
        if not bb: return None
        return [pg, round(max(a, a + bb[1] / z - 5), 1), round(min(b, a + bb[3] / z + 6), 1)]
    def span(a, b):
        out = []
        for pg in range(a[0], b[0] + 1):
            t, bo = band(pages[pg - 1], kind); y0 = a[1] if pg == a[0] else t; y1 = b[1] if pg == b[0] else bo
            if y1 - y0 > 5:
                r = trim(pg, y0, y1)
                if r and r[2] - r[1] > 9: out.append(r)
        return out
    units, stems = {}, {}; last = max(used)
    for i, (q, c, k, at) in enumerate(starts):
        if not at: continue
        a = (at[0][0], at[0][1] - pad); leaf = (at[-1][0], at[-1][1] - pad)
        nx = min((m for m in marks if m > a), default=None) or (last, band(pages[last - 1], kind)[1])
        if leaf >= nx: miss.append(q + '!'); leaf = a
        units[q] = span(leaf, nx) or span(a, nx)
        for j in range(len(at) - 1):
            seg = span((at[j][0], at[j][1] - pad), (at[j + 1][0], at[j + 1][1] - pad)) if (at[j + 1][0], at[j + 1][1]) > (at[j][0], at[j][1] + 9) else []
            if seg: stems[''.join(c[:k + j + 1])] = seg
    subprocess.run(['rm', '-r', tmp])
    return s, kind, dict(file=os.path.basename(f), size={str(n): [round(pages[n - 1]['w'], 1), round(pages[n - 1]['h'], 1)] for n in used if n <= len(pages)}, units=units, stems=stems), miss
if __name__ == '__main__':
    S = [os.path.basename(f)[:-5] for f in sorted(glob.glob('analysis/al/parts/*.json'))]; res = {}; bad = 0
    with ProcessPoolExecutor(3) as ex:
        for s, k, d, m in ex.map(one, [(s, k) for s in S for k in ('qp', 'ms')]):
            res.setdefault(s, {})[k] = d; bad += len(m)
            big = [q for q, v in d['units'].items() if sum(x[2] - x[1] for x in v) > (900 if k == 'qp' else 1500) or not v]
            if m or big: print(s, k, 'missed', m, 'large/empty', big)
    json.dump(res, open('analysis/al/regions.json', 'w'), separators=(',', ':')); print(bad, 'missed')
