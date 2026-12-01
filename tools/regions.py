"""Find where every question / part / sub-part sits in each question paper (qp) and mark scheme (ms),
from pdftotext -bbox-layout output in bbox/.  Writes analysis/regions.json:

{ "p1-jun2023": { "qp": {"file": "...pdf", "pageSize": {page: [w, h]},
                         "units": [{"label": "3(a)", "segs": [[page, y0, y1], ...]}, ...]},
                  "ms": {...} } }

Units exist at every level: "3", "3(a)", "3(a)(i)". y is in PDF points from the top of the page.
Run: python3 -I tools/regions.py        (regenerate bbox/ first with tools/bbox.sh)"""
import glob, html, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii']
LINE = re.compile(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', re.S)
WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>')


def load(path):
    pages = []
    for p in open(path, encoding='utf-8').read().split('<page ')[1:]:
        w, h = map(float, re.search(r'width="([\d.]+)" height="([\d.]+)"', p).groups())
        lines = []
        for m in LINE.finditer(p):
            words = [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t in WORD.findall(m.group(5))]
            if words:
                lines.append({'x': float(m.group(1)), 'y': float(m.group(2)), 'x1': float(m.group(3)),
                              'y1': float(m.group(4)), 'words': words, 'text': ' '.join(t for *_, t in words)})
        lines.sort(key=lambda l: (round(l['y']), l['x']))
        pages.append({'w': w, 'h': h, 'lines': lines})
    return pages


def label_key(q, part, sub):
    return f'{q}' + (f'({part})' if part else '') + (f'({sub})' if sub else '')


FOUND, SEEN = set(), set()  # explicit question numbers met in a first pass (see two_pass)


def two_pass(fn, pages):
    """Run a labeller twice: the first pass records every question number it meets, so the second pass
    only lets a question number be skipped (withdrawn question) when that number never appears."""
    FOUND.clear(); SEEN.clear(); SEEN.update(range(1, 40))
    fn(pages)
    SEEN.clear(); SEEN.update(FOUND)
    return fn(pages)


def order(lab):
    q, p, s = lab
    return (q, ord(p) - 96 if p else 0, ROMAN.index(s) + 1 if s else 0)


def nxt_ok(cur, new):
    """Is label tuple `new` a plausible successor of `cur`? Labels must move forward; a missed row
    is tolerated (e.g. 9 -> 10(b)(i)), but a question number may only be skipped when it never appears."""
    if cur is None:
        return new[0] in (1, 2)
    if order(new) <= order(cur):
        return False
    q0, q = cur[0], new[0]
    if q == q0:
        return True
    return q == q0 + 1 or (q == q0 + 2 and q0 + 1 not in SEEN)


def body_band(page, kind):
    """Top and bottom of the content area: skip running header and footer."""
    h, top, bot = page['h'], 0.0, page['h']
    for l in page['lines']:
        t = l['text']
        centred_num = re.fullmatch(r'\d+', t) and abs((l['x'] + l['x1']) / 2 - page['w'] / 2) < page['w'] * 0.1
        if (l['y'] < h * 0.06 and centred_num) or (l['y'] < h * 0.09 and re.search(r'H230|Mark Scheme|June|October|November|20XX', t)):
            top = max(top, l['y1'] + 2)
        if l['y'] > h * 0.88 and (re.search(r'©|OCR|Turn over|H230', t) or centred_num):
            bot = min(bot, l['y'] - 2)
    if kind == 'ms':  # table header row "Question Answer Marks ..."
        for l in page['lines']:
            if l['text'].startswith('Question') and l['y'] < h * 0.3:
                top = max(top, l['y1'] + 2)
    return top, bot


def qp_labels(pages):
    """Label tokens in a question paper: question number at the far left; (a) and (i) indented."""
    xs = [l['x'] for p in pages for l in p['lines'] if re.fullmatch(r'\d{1,2}\*?', l['words'][0][4]) and l['x'] < 80]
    if not xs: return []
    qx = sorted(xs)[len(xs) // 4]
    out, cur = [], None
    for pi, p in enumerate(pages):
        if any(l['text'].strip() in ('Formulae', 'BLANK PAGE') for l in p['lines']): continue
        top, bot = body_band(p, 'qp')
        cands = []  # (y, q, part, sub)
        for l in p['lines']:
            if not (top <= l['y'] <= bot): continue
            toks = [w[4] for w in l['words']]
            q, part, sub, i = None, None, None, 0
            if re.fullmatch(r'\d{1,2}\*?', toks[0]) and abs(l['x'] - qx) < 8:
                q = int(toks[0].rstrip('*')); i = 1
            if i < len(toks) and re.fullmatch(r'\(([a-h])\)', toks[i]) and (q or l['x'] < qx + 45):
                part = toks[i][1]; i += 1
            if i < len(toks) and re.fullmatch(r'\(([ivx]+)\)', toks[i]) and toks[i][1:-1] in ROMAN and (q or part or l['x'] < qx + 70):
                sub = toks[i][1:-1]
            if q is None and part is None and sub is None: continue
            cands.append([l['y'], q, part, sub])
        # a question number and its first part label are often a few points apart vertically
        merged = []
        for c in sorted(cands, key=lambda c: c[0]):
            if merged and abs(c[0] - merged[-1][0]) < 12 and (
                    (merged[-1][1] is not None and c[1] is None and merged[-1][2] is None and c[2] is not None) or
                    (merged[-1][1] is None and c[1] is not None and merged[-1][2] is not None)):
                m = merged[-1]
                m[0] = min(m[0], c[0]); m[1] = m[1] if m[1] is not None else c[1]
                m[2] = m[2] or c[2]; m[3] = m[3] or c[3]
            else:
                merged.append(c)
        for l in p['lines']:  # "Section B" headings end the previous unit
            if top <= l['y'] <= bot and re.fullmatch(r'Section [AB]\b.{0,30}', l['text'].strip()) and l['x'] > p['w'] * 0.3:
                merged.append([l['y'] - 3, 'SECTION', None, None])
        merged.sort(key=lambda c: c[0])
        for y, q, part, sub in merged:
            if q == 'SECTION':
                if cur is not None: out.append({'label': None, 'page': pi + 1, 'y': y})
                continue
            if q is not None: FOUND.add(q)
            if q is None and cur is None: continue
            if cur is not None:
                if q is None: q = cur[0]
                if part is None and sub is not None and q == cur[0]: part = cur[1]
            new = (q, part, sub)
            if nxt_ok(cur, new) and new != cur:
                out.append({'label': new, 'page': pi + 1, 'y': y - 3}); cur = new
    return out


def ms_labels(pages):
    """Rows of the mark-scheme table: question/part/sub-part tokens in the left columns, grouped by y.
    Only pages that carry the table header row (Question ... Answer/Marks) are read."""
    def header(p):
        for l in p['lines']:
            if l['words'][0][4] == 'Question' and l['y'] < p['h'] * 0.3:
                row = ' '.join(x['text'] for x in p['lines'] if abs(x['y'] - l['y']) < 8)
                if re.search(r'Answer|Marks|Mark', row): return l
        return None
    heads = [i for i, p in enumerate(pages) if header(p)]
    if not heads: return []
    table = list(range(heads[0], len(pages)))  # continuation pages may have no header row
    qhx = min(header(pages[i])['x'] for i in heads)
    ints = [w[0] for i in table for l in pages[i]['lines'] for w in l['words']
            if re.fullmatch(r'\d{1,2}\*?', w[4]) and w[0] < qhx + 35 and (not header(pages[i]) or l['y'] > header(pages[i])['y1'])]
    if not ints: return []
    from collections import Counter
    qcol = Counter(round(v) for v in ints).most_common(1)[0][0] - 3  # the question-number column
    out, cur, ans_x = [], None, pages[table[0]]['w'] * 0.2
    for pi in table:
        p = pages[pi]
        top, bot = body_band(p, 'ms')
        if header(p): top = header(p)['y'] + (header(p)['y1'] - header(p)['y']) * 0.5 + 1  # header boxes are tall; labels sit right under
        near = [w[0] for l in p['lines'] for w in l['words'] if re.fullmatch(r'\d{1,2}\*?', w[4])
                and abs(w[0] - (header(p)['x'] if header(p) else qcol)) < 30 and l['y'] > top]
        pq = (Counter(round(v) for v in near).most_common(1)[0][0] - 3) if near else qcol
        ans = [w[0] for l in p['lines'] for w in l['words'] if w[4] == 'Answer' and l['y'] < p['h'] * 0.3]
        if ans: ans_x = min(ans) - 4
        toks = []
        for l in p['lines']:
            if not (top <= l['y'] <= bot): continue
            for x, y, x1, y1, t in l['words']:
                if x < ans_x:
                    toks.append((y, x, t))
        toks.sort()
        groups = []
        for y, x, t in toks:
            if groups and abs(groups[-1][0] - y) < 4: groups[-1][1].append((x, t))
            else: groups.append([y, [(x, t)]])
        for y, g in groups:
            g.sort()
            q = part = sub = None
            for x, t in g:  # read left to right; stop at the first token that is not a label
                if x > pq + 110: break
                if re.fullmatch(r'\d{1,2}\*?', t) and q is None and part is None and sub is None and abs(x - pq - 3) < 10: q = int(t.rstrip('*'))
                elif re.fullmatch(r'\([a-h]\)', t) and part is None and sub is None: part = t[1]
                elif re.fullmatch(r'\([ivx]+\)', t) and t[1:-1] in ROMAN and sub is None: sub = t[1:-1]
                elif re.fullmatch(r'[a-h]', t) and q is not None and part is None: part = t
                elif re.fullmatch(r'[ivx]+', t) and part is not None and sub is None and t in ROMAN: sub = t
                else: break
            ok = True
            if not ok or (q is None and part is None and sub is None): continue
            if q is not None: FOUND.add(q)
            if cur is not None:
                if q is None: q = cur[0]
                if part is None and sub is not None: part = cur[1]
            elif q is None: continue
            new = (q, part, sub)
            if new == cur:
                continue
            if nxt_ok(cur, new) or (cur and new[0] == cur[0] and new[1] == cur[1] and new[2] is None and cur[2]):
                out.append({'label': new, 'page': pi + 1, 'y': y - 8}); cur = new  # rows can start a few points above the label
    return out


def build_units(pages, labels, kind):
    """Turn label starts into segments, then aggregate to every level."""
    if not labels: return []
    bands = [body_band(p, kind) for p in pages]
    leaf = []
    for i, lab in enumerate(labels):
        if lab['label'] is None: continue  # a section heading: only ends the previous unit
        end = labels[i + 1] if i + 1 < len(labels) else None
        segs, pg, y0 = [], lab['page'], lab['y']
        last_pg = end['page'] if end else min(lab['page'] + 1, len(pages))
        while pg <= last_pg:
            top, bot = bands[pg - 1]
            y_start = y0 if pg == lab['page'] else top
            if end and pg == end['page']:
                y_end = end['y']
            else:
                y_end = bot
                # trim at the last line of content on the final page of the last label
                if end is None:
                    ys = [l['y1'] for l in pages[pg - 1]['lines'] if y_start <= l['y'] < bot and
                          not re.search(r'END OF|BLANK PAGE|Copyright|permission', l['text'])]
                    y_end = (max(ys) + 4) if ys else y_start
            if y_end - y_start > 6:
                segs.append([pg, round(y_start, 1), round(y_end, 1)])
            pg += 1
            if end is None: break
        leaf.append((lab['label'], segs))
    units = {}
    for (q, part, sub), segs in leaf:
        for key in {label_key(q, None, None), label_key(q, part, None), label_key(q, part, sub)}:
            units.setdefault(key, []).extend(segs)
    out = []
    for k, segs in units.items():
        merged = []
        for s in sorted(segs):
            if merged and merged[-1][0] == s[0] and s[1] <= merged[-1][2] + 1: merged[-1][2] = max(merged[-1][2], s[2])
            elif s not in merged: merged.append(list(s))
        out.append({'label': k, 'segs': merged})
    def sk(u):
        q = int(re.match(r'\d+', u['label']).group())
        bits = re.findall(r'\((\w+)\)', u['label'])
        letter = next((b for b in bits if b in 'abcdefgh'), '')
        rom = next((ROMAN.index(b) + 1 for b in bits if b in ROMAN), 0)
        return (q, letter, rom)
    return sorted(out, key=sk)


def split_specimen(pages):
    """The specimen PDF holds the QP then the MS; return the index where the MS starts."""
    for i, p in enumerate(pages):
        if any('SAMPLE MARK SCHEME' in l['text'] for l in p['lines']): return i
    return len(pages)


def main():
    res = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'bbox', 'p*-*.html'))):
        name = os.path.basename(f)[:-5]
        m = re.fullmatch(r'p(\d)-(\w+)-(qp|ms|qpms)', name)
        if not m: continue
        key = f'p{m.group(1)}-{m.group(2)}'
        pdir = 'paper-1-pure-statistics' if m.group(1) == '1' else 'paper-2-pure-mechanics'
        pdf = f'past-papers/ocr-a-h230/{pdir}/{name}.pdf'
        pages = load(f)
        parts = {}
        if m.group(3) == 'qpms':
            cut = split_specimen(pages)
            qp_pages = pages[:cut] + [{'w': p['w'], 'h': p['h'], 'lines': []} for p in pages[cut:]]
            ms_pages = [{'w': p['w'], 'h': p['h'], 'lines': []} for p in pages[:cut]] + pages[cut:]
            parts['qp'], parts['ms'] = qp_pages, ms_pages
        else:
            parts[m.group(3)] = pages
        for kind, pg in parts.items():
            labels = two_pass(qp_labels if kind == 'qp' else ms_labels, pg)
            res.setdefault(key, {})[kind] = {
                'file': pdf,
                'pageSize': {str(i + 1): [round(p['w'], 1), round(p['h'], 1)] for i, p in enumerate(pg)},
                'units': build_units(pg, labels, kind)}
    json.dump(res, open(os.path.join(ROOT, 'analysis/regions.json'), 'w'), indent=None, separators=(',', ':'))
    for k, v in res.items():
        print(k, {kind: sum(1 for u in d['units'] if '(' in u['label'] or True) for kind, d in v.items()})


if __name__ == '__main__':
    main()
