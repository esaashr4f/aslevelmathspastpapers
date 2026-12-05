#!/usr/bin/env python3
"""Validate app/data (built by tools/merge.py) and app/index.html.

  python3 tools/check_app.py           # exit 1 on any error

Checks:
- every part has a question-paper and mark-scheme region (exact cut-out or a fallback), and
  every region page exists in the paper's page list;
- every {paper, slug, q} reference anywhere in app/data resolves to a part (has a 'pid');
- knowledge, template, plan and question links point at real ids;
- part marks add up to each paper's total;
- old-spec data holds only on-spec parts and nothing outside oldspec.json mentions old-spec units;
- the PDFs the page asks for exist in app/pdf (warning only: PDFs are published separately);
- page contract: <title>, viewport meta, no <html>/<head>/<body>, CDN allowlist, pinned versions,
  both dark-theme blocks, localStorage only inside try/catch helpers, page size under 16 MB.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, 'app')
DATA = os.path.join(APP, 'data')
errors, warnings = [], []
err = errors.append
warn = warnings.append


def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


def walk(o, fn, path=''):
    if isinstance(o, dict):
        fn(o, path)
        for k, v in o.items():
            walk(v, fn, f'{path}.{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, fn, f'{path}[{i}]')


def check_coverage(core, pid, papers):
    path = os.path.join(DATA, 'coverage.json')
    src = (core.get('sources') or {}).get('coverage') or {}
    if not os.path.exists(path):
        if src.get('present'):
            err('core.json says coverage is present but app/data/coverage.json is missing')
        return
    cov = load('coverage.json')
    if not src.get('present'):
        warn('app/data/coverage.json exists but core.json sources.coverage is not present (the app ignores it)')
    regions = cov.get('regions') or {}
    for pp in cov.get('papers') or []:
        cid = pp.get('id')
        if cid in papers:
            err(f'coverage: practice paper id {cid} clashes with a real paper')
        if not pp.get('series'):
            err(f'coverage: {cid} has no series')
        r = regions.get(cid)
        if not r:
            err(f'coverage: {cid} has no regions')
            continue
        units = {k: {u['label']: u for u in r[k].get('units', [])} for k in ('qp', 'ms')}
        cparts = [p for p in cov.get('parts', []) if p.get('id') == cid]
        if not cparts:
            err(f'coverage: {cid} has no parts')
        for p in cparts:
            lab = f"{cid} {p.get('q')}"
            if p.get('qn') not in units['qp']:
                err(f'coverage: {lab}: no question-paper unit for Q{p.get("qn")}')
            if p.get('q') not in units['ms']:
                err(f'coverage: {lab}: no mark-scheme unit')
            for k in ('qp', 'ms'):
                sizes = r[k].get('pageSize') or {}
                for u in (units[k].get(p.get('q')) or {}).get('segs', []):
                    if sizes and str(u[0]) not in sizes:
                        err(f'coverage: {lab}: {k} region on page {u[0]} not in the PDF page list')
            for t in p.get('transfers') or []:
                m = re.match(r'^(p[12]-\S+)\s+(\S+)$', str(t))
                if not m or not any(x == f'{m[1]}-{m[2]}' or x.startswith(f'{m[1]}-{m[2]}(') for x in pid):
                    warn(f'coverage: {lab}: transfer {t!r} matches no real part')
        for k in ('qp', 'ms', 'pab'):
            f = pp.get(k)
            if f and not os.path.exists(os.path.join(APP, 'pdf', f)):
                warn(f'coverage: {cid} {k} PDF {f} not in app/pdf')
    print(f"practice papers {len(cov.get('papers') or [])}  parts {len(cov.get('parts') or [])}")


def main():
    core = load('core.json')
    parts = load('parts.json')['parts']
    pid = {p['id']: p for p in parts}
    papers = {p['id']: p for p in core['papers']}

    # parts and regions
    for p in parts:
        pp = papers.get(f"p{p['paper']}-{p['slug']}")
        if not pp:
            err(f"{p['id']}: no paper record")
            continue
        for k in ('qp', 'ms'):
            r = p.get(k) or {}
            if not r.get('segs'):
                err(f"{p['id']}: no {k} region")
                continue
            if r.get('fallback'):
                warn(f"{p['id']}: {k} uses a whole-page fallback")
            sizes = pp.get('sizes', {}).get(k, {})
            for s in r['segs']:
                if sizes and str(s[0]) not in sizes:
                    err(f"{p['id']}: {k} region on page {s[0]} not in the PDF's page list")
                if s[2] <= s[1]:
                    err(f"{p['id']}: {k} region has y1 <= y0")
        if p['qn'] not in pp['qregions']:
            err(f"{p['id']}: no question-level cut-out for Q{p['qn']}")
        if p.get('tpl') and p['tpl'] not in {t[0] for t in core['index']['templates']}:
            err(f"{p['id']}: unknown template {p['tpl']}")
        for k in (p.get('know') or {}).get('needs', []):
            if k not in {x[0] for x in core['index']['knowledge']}:
                err(f"{p['id']}: unknown knowledge id {k}")
    for pp in core['papers']:
        tot = sum(p['marks'] for p in parts if p['id'].startswith(pp['id'] + '-') and not p.get('withdrawn'))
        if tot != pp['total']:
            err(f"{pp['id']}: parts add to {tot}, paper total {pp['total']}")

    # every reference resolves
    for f in sorted(glob.glob(os.path.join(DATA, '*.json'))):
        name = os.path.basename(f)
        if name in ('parts.json', 'core.json', '_report.json', 'oldspec.json', 'coverage.json'):
            continue
        d = load(name)
        bad = []

        def chk(o, path):
            if 'slug' in o and 'q' in o and 'paper' in o and isinstance(o.get('q'), str):
                if o.get('pid') not in pid:
                    bad.append(f"{path} p{o['paper']} {o['slug']} {o['q']}")
            if 'pid' in o and isinstance(o['pid'], str) and o['pid'] not in pid:
                bad.append(f"{path} pid {o['pid']}")
        walk(d, chk)
        for b in bad[:10]:
            err(f'{name}: unresolved reference {b}')
        if len(bad) > 10:
            err(f'{name}: {len(bad) - 10} more unresolved references')

    # original practice papers (coverage.json): kept apart from the real-question data
    check_coverage(core, pid, papers)

    # knowledge parts
    kn = load('knowledge.json')
    if len(kn['items']) != core['counts']['knowledge']:
        err('knowledge count mismatch')
    for it in kn['items']:
        for r in it.get('parts', []):
            if r['pid'] not in pid:
                err(f"knowledge {it['id']}: bad part {r['pid']}")

    # plan links
    page_ids = set(re.findall(r"page\('([a-z-]+)'", open(os.path.join(APP, 'index.html'), encoding='utf-8').read()))
    page_ids |= {'learn', 'exam', 'prac', 'ref'}
    for st in core['plan']:
        for t in st['tasks']:
            go = t['go']
            if not any(go == pg or go.startswith(pg + '-') for pg in page_ids):
                err(f"plan task {t['id']}: link #{go} matches no page")
            m = re.match(r'learn-map-(.+)', go)
            if m and m.group(1) not in {x[0] for x in core['index']['knowledge']}:
                err(f"plan task {t['id']}: unknown knowledge {m.group(1)}")
            m = re.match(r'exam-templates-(.+)', go)
            if m and m.group(1) not in {x[0] for x in core['index']['templates']}:
                err(f"plan task {t['id']}: unknown template {m.group(1)}")

    # glossary and start-here (plain-words layer, optional)
    if os.path.exists(os.path.join(DATA, 'glossary.json')):
        g = load('glossary.json')
        terms = g.get('terms', []) if isinstance(g, dict) else g
        ids = [t.get('id') for t in terms]
        for d in sorted({i for i in ids if ids.count(i) > 1}):
            err(f'glossary: duplicate id {d}')
        known = set()
        if os.path.exists(os.path.join(DATA, 'map.json')):
            mp = load('map.json')
            for k in ('foundations', 'nodes', 'ideas', 'why_like_that'):
                known |= {str(o.get('id')) for o in mp.get(k) or [] if isinstance(o, dict)}
        if os.path.exists(os.path.join(DATA, 'skills.json')):
            known |= {str(s.get('id')) for s in load('skills.json').get('skills', [])}
        known |= {x[0] for x in core['index']['knowledge']} | {str(i) for i in ids}
        for t in terms:
            if not t.get('term') or not t.get('plain'):
                err(f"glossary {t.get('id')}: term and plain are required")
            for s in t.get('see') or []:
                if str(s) not in known:
                    warn(f"glossary {t.get('id')}: see {s} matches no Map entry, skill or term")
    if os.path.exists(os.path.join(DATA, 'start-here.json')):
        st = load('start-here.json')
        secs = st.get('sections', []) if isinstance(st, dict) else []
        sids = {s.get('id') for s in secs}
        pids = set(re.findall(r"page\('([a-z-]+)'", open(os.path.join(APP, 'index.html'), encoding='utf-8').read())) | {'learn', 'exam', 'prac', 'ref'}
        for s in secs:
            nx = str(s.get('next') or '').lstrip('#')
            if nx and not (nx.startswith('q-') or nx[len('start-'):] in sids or any(nx == p or nx.startswith(p + '-') for p in pids)):
                err(f"start-here {s.get('id')}: next #{nx} matches no page or section")

    # old-spec separation
    if os.path.exists(os.path.join(DATA, 'oldspec.json')):
        old = load('oldspec.json')
        off = [o for o in old['items'] if o.get('on_spec') is False]
        if off:
            err(f'oldspec.json holds {len(off)} off-spec parts')
        if any('off_reason' in o for o in old['items']):
            err('oldspec.json carries off-spec fields')
    for f in glob.glob(os.path.join(DATA, '*.json')):
        if os.path.basename(f) in ('oldspec.json', 'core.json', '_report.json'):
            continue
        txt = open(f, encoding='utf-8').read()
        if re.search(r'past-papers/old-spec', txt):
            err(f'{os.path.basename(f)} mentions old-spec files (old spec must stay in oldspec.json)')

    # PDFs
    need = set()
    for pp in core['papers']:
        need |= {pp['qp'], pp['ms']} | ({pp['er']} if pp.get('er') else set())
    missing = [f for f in sorted(need) if not os.path.exists(os.path.join(APP, 'pdf', f))]
    if missing:
        warn(f"{len(missing)} PDFs not in app/pdf (publish them under pdf/): {', '.join(missing[:6])}…")

    # page contract
    html = open(os.path.join(APP, 'index.html'), encoding='utf-8').read()
    head = html[:8192]
    if '<title>AS Maths</title>' not in head:
        err('index.html: <title>AS Maths</title> missing from the first 8 KB')
    if 'viewport-fit=cover' not in head:
        err('index.html: viewport meta with viewport-fit=cover missing')
    if re.search(r'<(html|head|body)[\s>]', html, re.I) or '<!doctype' in html.lower():
        err('index.html: must not contain <html>, <head>, <body> or a doctype')
    for src in re.findall(r'<script[^>]+src="([^"]+)"', html):
        if not re.match(r'https://(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net/npm/|unpkg\.com|code\.jquery\.com)', src):
            err(f'index.html: script from a host outside the allowlist: {src}')
        if not re.search(r'/\d+\.\d+\.\d+/|@\d+\.\d+\.\d+', src):
            err(f'index.html: script version not pinned: {src}')
    for href in re.findall(r'<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"', html):
        if not href.startswith('https://fonts.googleapis.com'):
            err(f'index.html: stylesheet from a host outside the allowlist: {href}')
    if 'prefers-color-scheme: dark' not in html or ':root[data-theme="dark"]' not in html:
        err('index.html: both dark-theme blocks are required')
    uses = [m.start() for m in re.finditer(r'localStorage', html)]
    if len(uses) > 2:
        err(f'index.html: localStorage used outside the store helper ({len(uses)} uses)')
    if 'max(16px, env(safe-area-inset-left' not in html.replace('max(16px,env', 'max(16px, env'):
        err('index.html: 16px side gutter with max() missing')
    size = os.path.getsize(os.path.join(APP, 'index.html'))
    if size > 16 * 1024 * 1024:
        err(f'index.html is {size} bytes (> 16 MB)')
    data_size = sum(os.path.getsize(f) for f in glob.glob(os.path.join(DATA, '*.json')))

    live = [k for k, v in core['sources'].items() if v['present']]
    waiting = [k for k, v in core['sources'].items() if not v['present']]
    print(f"parts {len(parts)}  papers {len(papers)}  page {size/1024:.0f} KB  data {data_size/1024/1024:.2f} MB")
    print(f"live: {', '.join(live)}")
    print(f"waiting: {', '.join(waiting) or 'none'}")
    for w in warnings[:15]:
        print('WARN ', w)
    if len(warnings) > 15:
        print(f'WARN  … {len(warnings) - 15} more warnings')
    for e in errors:
        print('ERROR', e)
    print(f'{len(errors)} errors, {len(warnings)} warnings')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
