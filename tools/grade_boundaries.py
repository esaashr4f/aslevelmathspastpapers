"""Extract OCR H230 raw-mark grade boundaries (A B C D E) from grade-boundaries/gb-*.pdf
into grade-boundaries/h230.json. Run: python3 -I tools/grade_boundaries.py"""
import glob, json, os, re, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'grade-boundaries/gb-[jn]*.pdf'))):
    slug = re.search(r'gb-(\w+)\.pdf', f).group(1)
    lines = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout.splitlines()
    rows = {}
    for i, l in enumerate(lines):
        m = re.match(r'\s*H230\s+0([12])\s.*?Raw\s+75\s+((?:\d+\s+){5})0\s*$', l)
        if m:
            rows[f'p{m.group(1)}'] = [int(x) for x in m.group(2).split()]
            if m.group(1) == '2':
                for l2 in lines[i + 1:i + 4]:
                    m2 = re.match(r'\s*Overall\s+150\s+((?:\d+\s+){5})0\s*$', l2)
                    if m2: rows['overall'] = [int(x) for x in m2.group(1).split()]; break
    assert {'p1', 'p2', 'overall'} <= rows.keys(), (slug, rows)
    out[slug] = rows
json.dump({'grades': ['A', 'B', 'C', 'D', 'E'], 'max': {'p1': 75, 'p2': 75, 'overall': 150}, 'sessions': out},
          open(os.path.join(ROOT, 'grade-boundaries/h230.json'), 'w'), indent=1)
for k, v in out.items(): print(k, v)
