#!/usr/bin/env python3
"""Build Claude Papers / Combination Papers.

Typesets every claude-paper/source/*.json (files starting with "_" are skipped),
writes app/pdf/p{n}-{slug}-qp.pdf and -ms.pdf (and -pab.pdf with --pab), and
writes data/coverage.json.  Real-paper analysis files are only read, never written.

    python3 tools/claude-paper/build.py                 # validate + typeset all papers
    python3 tools/claude-paper/build.py --check         # validate only
    python3 tools/claude-paper/build.py --pab           # also Printed Answer Booklets
    python3 tools/claude-paper/build.py claude-paper/source/_test.json --out /tmp/x
                                                        # explicit files (even "_" ones); never in coverage

Validation (any error aborts before anything is written):
  * leaf-part marks over all sections sum to 75, or to the paper's optional "total_marks"
    (short papers such as a supplement; they also set "time", e.g. "50 minutes");
  * each part's mark-scheme codes (M1, A1, B2, E1, M1A1, A1FT, M1dep* ...) before the first
    {"alt": ...} row sum to the part's marks (each alternative block is checked too: warning);
  * questions numbered 1, 2, 3, ... consecutively across sections;
  * part labels ("q") unique, of the form <n>, <n>(a), <n>(a)(i) and starting with the question number;
  * every "transfers" entry ("p1-jun2024 3(b)") names a part that exists in analysis/p*-*.json.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOL = os.path.join(ROOT, 'tools', 'claude-paper')
SOURCE = os.path.join(ROOT, 'claude-paper', 'source')
PDF_DIR = os.path.join(ROOT, 'app', 'pdf')
COVERAGE = os.path.join(ROOT, 'data', 'coverage.json')
TOTAL = 75                      # default total marks (a full H230 paper); a paper may set "total_marks"
TIME = '1 hour 30 minutes'      # default time allowed; a paper may set "time"
SHORT_SECTIONS = ['Pure Mathematics', 'Statistics', 'Mechanics']   # headings a short paper may use, in order

TAG_KEYS = ['type', 'command_word', 'spec', 'moves', 'skills', 'knowledge', 'template', 'difficulty', 'dr', 'exact',
            'hence', 'lds', 'scaffolded', 'steps']
Q_RE = re.compile(r'^(\d+)((?:\([a-z]+\))(?:\((?:i|ii|iii|iv|v|vi|vii|viii|ix|x)\))?)?$')


def mark_count(code) -> int:
    return sum(int(n) for n in re.findall(r'[MABE](\d+)', str(code or '').replace(' ', '')))


def leaves(nodes, parent=None):
    for n in nodes or []:
        if 'parts' in n:
            yield from leaves(n['parts'], n)
        else:
            yield n, parent


def groups(nodes):
    for n in nodes or []:
        if 'parts' in n:
            yield n
            yield from groups(n['parts'])


def load_analysis():
    parts = {}
    for f in glob.glob(os.path.join(ROOT, 'analysis', 'p*-*.json')):
        pid = os.path.basename(f)[:-5]
        if not re.match(r'^p[12]-[a-z]+\d*$', pid):
            continue
        try:
            d = json.load(open(f, encoding='utf8'))
        except Exception:
            continue
        if isinstance(d, dict) and 'parts' in d:
            parts[pid] = {p.get('q') for p in d['parts']}
    return parts


def validate(paper: dict, fname: str, analysis: dict) -> tuple[list[str], list[str]]:
    errs, warns = [], []
    E = lambda m: errs.append(f'{fname}: {m}')
    W = lambda m: warns.append(f'{fname}: {m}')
    for k in ('paper', 'slug', 'title', 'sections'):
        if k not in paper:
            E(f'missing top-level "{k}"')
    if errs:
        return errs, warns
    if paper['paper'] not in (1, 2):
        E('"paper" must be 1 or 2')
    if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', str(paper['slug'])):
        E(f'bad slug {paper["slug"]!r} (lower-case letters, digits, hyphens)')
    want_total = paper.get('total_marks', TOTAL)
    if not isinstance(want_total, int) or not 1 <= want_total <= TOTAL:
        E(f'"total_marks" must be a whole number from 1 to {TOTAL}')
        want_total = TOTAL
    if 'time' in paper and not (isinstance(paper['time'], str) and paper['time'].strip()):
        E('"time" must be a non-empty string such as "50 minutes"')
    want_sections = {1: ['Pure Mathematics', 'Statistics'], 2: ['Pure Mathematics', 'Mechanics']}.get(paper['paper'])
    heads = [s.get('heading') for s in paper['sections']]
    short_ok = 'total_marks' in paper and [h for h in SHORT_SECTIONS if h in heads] == heads
    if want_sections and heads != want_sections and not short_ok:
        W(f'section headings {heads} (OCR H230/0{paper["paper"]} uses {want_sections})')
    total = 0
    expect_n = 1
    seen = set()
    for sec in paper['sections']:
        smarks = 0
        for q in sec.get('questions', []):
            n = q.get('n')
            if n != expect_n:
                E(f'question numbered {n}, expected {expect_n}')
            expect_n = (n or expect_n) + 1
            qn = str(n)
            if not q.get('parts'):
                E(f'Q{qn}: no parts')
            for g in groups(q.get('parts')):
                gq = g.get('q') or f'{qn}{g.get("label", "")}'
                if gq in seen:
                    E(f'duplicate label {gq}')
                seen.add(gq)
            for p, parent in leaves(q.get('parts')):
                lab = p.get('q')
                if not lab:
                    E(f'Q{qn}: part without "q"')
                    continue
                m = Q_RE.match(lab)
                if not m or m.group(1) != qn:
                    E(f'{lab}: label must look like {qn}, {qn}(a) or {qn}(a)(i)')
                if parent is not None and not lab.startswith(parent.get('q') or f'{qn}{parent.get("label", "")}'):
                    E(f'{lab}: not inside its group {parent.get("q")}')
                if lab in seen:
                    E(f'duplicate label {lab}')
                seen.add(lab)
                marks = p.get('marks')
                if not isinstance(marks, int) or marks < 1:
                    E(f'{lab}: marks must be a positive integer')
                    marks = 0
                smarks += marks
                ms = p.get('ms') or []
                if not ms:
                    E(f'{lab}: no mark scheme rows')
                blocks, cur = [], []
                for row in ms:
                    if 'alt' in row:
                        blocks.append(cur)
                        cur = []
                    else:
                        cur.append(row)
                blocks.append(cur)
                main = sum(mark_count(r.get('mark')) for r in blocks[0])
                if main != marks:
                    E(f'{lab}: mark scheme codes sum to {main}, part is worth {marks}')
                for i, b in enumerate(blocks[1:], 1):
                    s = sum(mark_count(r.get('mark')) for r in b)
                    if s != marks:
                        W(f'{lab}: alternative method {i} sums to {s}, part is worth {marks}')
                for r in ms:
                    if 'alt' not in r and r.get('mark') and not re.fullmatch(r'(?:[MABE]\d+(?:FT|ft)?(?:dep\*?|\*)?\s*)+(?:\s*(?:oe|cao|AG|BC))?', str(r['mark']).strip()):
                        W(f'{lab}: unusual mark code {r["mark"]!r}')
                for t in p.get('transfers') or []:
                    mt = re.match(r'^(p[12]-[a-z]+\d*)\s+(\S+)$', str(t).strip())
                    if not mt:
                        E(f'{lab}: transfer {t!r} must look like "p1-jun2024 3(b)"')
                        continue
                    pid, tq = mt.groups()
                    if pid not in analysis:
                        E(f'{lab}: transfer {t!r}: no analysis/{pid}.json')
                    elif tq not in analysis[pid] and not any(x and (x == tq or x.startswith(tq + '(')) for x in analysis[pid]):
                        E(f'{lab}: transfer {t!r}: {tq} is not a part of {pid}')
                tags = p.get('tags') or {}
                d = tags.get('difficulty')
                if d is not None and d not in (1, 2, 3):
                    E(f'{lab}: tags.difficulty must be 1, 2 or 3')
        total += smarks
    if total != want_total:
        E(f'total marks {total}, must be {want_total}' + ('' if 'total_marks' in paper else ' (or set "total_marks")'))
    return errs, warns


def coverage_parts(paper: dict) -> list[dict]:
    pid = f'p{paper["paper"]}-{paper["slug"]}'
    out = []
    for sec in paper['sections']:
        for q in sec['questions']:
            for p, parent in leaves(q['parts']):
                tags = dict(p.get('tags') or {})
                if p.get('dr') or q.get('dr'):
                    tags['dr'] = True
                rec = {'id': pid, 'paper': paper['paper'], 'slug': paper['slug'], 'series': paper.get('series', 'Claude Paper'),
                       'q': p['q'], 'qn': str(q['n']), 'section': sec['name'], 'marks': p['marks']}
                for k in TAG_KEYS:
                    rec[k] = tags.get(k)
                rec.update({
                    'answer': p.get('answer'), 'working': p.get('working') or [], 'trap': p.get('trap'),
                    'transfers': p.get('transfers') or [], 'decode': p.get('decode'), 'tags': tags,
                    'text': p.get('text'), 'lead': p.get('lead'), 'group_text': parent.get('text') if parent else None,
                    'stem': q.get('stem'), 'ms': p.get('ms') or [],
                })
                out.append(rec)
    return out


def typeset(src: str, outdir: str, pab: bool, qp_file: str, ms_file: str):
    cmd = ['node', os.path.join(TOOL, 'typeset.js'), src, outdir, '--qp-file', qp_file, '--ms-file', ms_file]
    if pab:
        cmd.append('--pab')
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f'typeset failed for {src}:\n{r.stderr or r.stdout}')
    sys.stdout.write('  ' + r.stdout)
    if r.stderr.strip():
        sys.stderr.write(r.stderr)
    return json.load(open(os.path.join(outdir, 'regions.json'), encoding='utf8'))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='*', help='paper JSON files (default: claude-paper/source/*.json, skipping _*)')
    ap.add_argument('--check', action='store_true', help='validate only')
    ap.add_argument('--pab', action='store_true', help='also build Printed Answer Booklets')
    ap.add_argument('--out', help='write PDFs here instead of app/pdf (coverage.json is then not written)')
    ap.add_argument('--force', action='store_true', help='typeset even if validation fails (coverage.json not written)')
    a = ap.parse_args()

    explicit = bool(a.files)
    files = a.files or sorted(f for f in glob.glob(os.path.join(SOURCE, '*.json')) if not os.path.basename(f).startswith('_'))
    analysis = load_analysis()
    papers, errs, warns = [], [], []
    ids = {}
    for f in files:
        try:
            paper = json.load(open(f, encoding='utf8'))
        except Exception as e:
            errs.append(f'{f}: invalid JSON: {e}')
            continue
        name = os.path.relpath(f, ROOT)
        e, w = validate(paper, name, analysis)
        if os.path.basename(f).startswith('_'):
            # test files are typeset but exempt from the 75-mark rule and never enter coverage
            e = [x for x in e if 'total marks' not in x]
        errs += e
        warns += w
        pid = f'p{paper.get("paper")}-{paper.get("slug")}'
        if pid in ids:
            errs.append(f'{name}: id {pid} already used by {ids[pid]}')
        ids[pid] = name
        papers.append((f, paper, pid))
    for w in warns:
        print('warning:', w)
    for e in errs:
        print('ERROR:', e)
    if errs and not a.force:
        raise SystemExit(f'{len(errs)} error(s); nothing written')
    print(f'{len(papers)} paper(s) valid' if not errs else f'{len(papers)} paper(s), {len(errs)} error(s) (--force)')
    if a.check:
        return

    out_dir = os.path.abspath(a.out) if a.out else PDF_DIR
    os.makedirs(out_dir, exist_ok=True)
    cov = {'papers': [], 'parts': [], 'regions': {}}
    for f, paper, pid in papers:
        print(f'{pid}: {os.path.relpath(f, ROOT)}')
        with tempfile.TemporaryDirectory() as tmp:
            qp_rel = os.path.relpath(os.path.join(out_dir, f'{pid}-qp.pdf'), ROOT)
            ms_rel = os.path.relpath(os.path.join(out_dir, f'{pid}-ms.pdf'), ROOT)
            regions = typeset(os.path.abspath(f), tmp, a.pab, qp_rel, ms_rel)
            shutil.copy(os.path.join(tmp, 'qp.pdf'), os.path.join(out_dir, f'{pid}-qp.pdf'))
            shutil.copy(os.path.join(tmp, 'ms.pdf'), os.path.join(out_dir, f'{pid}-ms.pdf'))
            if a.pab:
                shutil.copy(os.path.join(tmp, 'pab.pdf'), os.path.join(out_dir, f'{pid}-pab.pdf'))
        if os.path.basename(f).startswith('_'):
            continue
        cov['papers'].append({'paper': paper['paper'], 'slug': paper['slug'], 'id': pid,
                              'series': paper.get('series', 'Claude Paper'), 'title': paper['title'],
                              'total_marks': paper.get('total_marks', TOTAL), 'time': paper.get('time', TIME),
                              'qp': regions['qp']['file'], 'ms': regions['ms']['file'],
                              'pab': os.path.relpath(os.path.join(out_dir, f'{pid}-pab.pdf'), ROOT) if a.pab else None})
        cov['parts'] += coverage_parts(paper)
        cov['regions'][pid] = regions
    if a.out or errs or not cov['papers']:
        print('coverage.json not written' + (' (--out)' if a.out else ''))
        return
    os.makedirs(os.path.dirname(COVERAGE), exist_ok=True)
    with open(COVERAGE, 'w', encoding='utf8') as fh:
        json.dump(cov, fh, ensure_ascii=False, indent=1)
    print(f'wrote {os.path.relpath(COVERAGE, ROOT)}: {len(cov["papers"])} papers, {len(cov["parts"])} parts')


if __name__ == '__main__':
    main()
