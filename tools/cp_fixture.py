#!/usr/bin/env python3
"""Test fixture for the practice-paper ("Claude Paper") parts of the app.

    python3 tools/cp_fixture.py OUTDIR

Typesets claude-paper/source/_test.json (Paper 2) with tools/claude-paper and writes, into OUTDIR:
  coverage.json         in the app's format (as tools/merge.py copies it to app/data/coverage.json)
  pdf/p2-test-*.pdf     series "Claude Paper"
  pdf/p2-test-combo-a-*.pdf   the same paper again as series "Combination Paper A", with a decode on every part

tools/test_app.js serves these in place of app/data/coverage.json and app/pdf, so the tests never
depend on which real practice papers exist. Nothing in the repository is written.
"""
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'claude-paper'))
import build  # noqa: E402

SRC = os.path.join(ROOT, 'claude-paper', 'source', '_test.json')


def main():
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'cp-fixture')
    pdf = os.path.join(out, 'pdf')
    os.makedirs(pdf, exist_ok=True)
    paper = json.load(open(SRC, encoding='utf8'))
    pid = f'p{paper["paper"]}-{paper["slug"]}'
    with tempfile.TemporaryDirectory() as tmp:
        regions = build.typeset(SRC, tmp, True, f'app/pdf/{pid}-qp.pdf', f'app/pdf/{pid}-ms.pdf')
        files = {}
        for k in ('qp', 'ms', 'pab'):
            shutil.copy(os.path.join(tmp, f'{k}.pdf'), os.path.join(pdf, f'{pid}-{k}.pdf'))
            files[k] = f'{pid}-{k}.pdf'
    cov = {'papers': [], 'parts': [], 'regions': {}}

    def add(slug, series, decode):
        p2 = dict(paper, slug=slug, series=series)
        cid = f'p{paper["paper"]}-{slug}'
        names = {}
        for k in ('qp', 'ms', 'pab'):
            names[k] = f'{cid}-{k}.pdf'
            if names[k] != files[k]:
                shutil.copy(os.path.join(pdf, files[k]), os.path.join(pdf, names[k]))
        cov['papers'].append({'paper': paper['paper'], 'slug': slug, 'id': cid, 'series': series, 'title': paper['title'],
                              'qp': names['qp'], 'ms': names['ms'], 'pab': names['pab']})
        parts = build.coverage_parts(p2)
        for i, p in enumerate(parts):
            if decode and not p.get('decode'):
                p['decode'] = {'really': f'Fixture decode for {p["q"]}: what the part really asks.',
                               'cues': ['the word "stationary"', '$y = x^3$ is given'],
                               'route': ['differentiate', 'set the derivative to zero'], 'family': 'stationary points'}
        cov['parts'] += parts
        cov['regions'][cid] = {k: dict(regions[k], file=names[k]) for k in ('qp', 'ms')}

    add(paper['slug'], 'Claude Paper', False)
    add(paper['slug'] + '-combo-a', 'Combination Paper A', True)
    with open(os.path.join(out, 'coverage.json'), 'w', encoding='utf8') as f:
        json.dump(cov, f, ensure_ascii=False)
    print(f'{out}: {len(cov["papers"])} papers, {len(cov["parts"])} parts')


if __name__ == '__main__':
    main()
