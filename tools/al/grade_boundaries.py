"""Extract OCR H240 raw-mark grade boundaries (A B C D E) from grade-boundaries/gb-*.pdf
into grade-boundaries/h240.json. Run: python3 -I tools/al/grade_boundaries.py"""
import glob, json, os, re, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'grade-boundaries/gb-*.pdf'))):
    slug = re.search(r'gb-(\w+)\.pdf', f).group(1)
    lines = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout.splitlines()
    rows = {}
    for i, l in enumerate(lines):
        m = re.match(r'\s*H240\s+0([123])\s.*?Raw\s+100\s+((?:\d+\s+){6})0\s*$', l)
        if m:
            rows[f'p{m.group(1)}'] = [int(x) for x in m.group(2).split()]
            if m.group(1) == '3':
                for l2 in lines[i + 1:i + 4]:
                    m2 = re.match(r'\s*Overall\s+300\s+((?:\d+\s+){6})0\s*$', l2)
                    if m2: rows['overall'] = [int(x) for x in m2.group(1).split()]; break
    assert {'p1', 'p2', 'p3', 'overall'} <= rows.keys(), (slug, rows)
    out[slug] = rows
json.dump({'grades': ['A*', 'A', 'B', 'C', 'D', 'E'], 'max': {'p1': 100, 'p2': 100, 'p3': 100, 'overall': 300}, 'sessions': out},
          open(os.path.join(ROOT, 'grade-boundaries/h240.json'), 'w'), indent=1)
for k, v in out.items(): print(k, v)
