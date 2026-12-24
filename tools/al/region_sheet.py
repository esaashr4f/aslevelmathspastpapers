"""Contact sheet of every crop for one paper, for checking by eye: region_sheet.py p1-jun2024 qp out.png"""
import json, sys, subprocess, tempfile, glob, re
from PIL import Image, ImageDraw
s, k, o = sys.argv[1:4]; d = json.load(open('analysis/al/regions.json'))[s][k]; t = tempfile.mkdtemp(); z = 60 / 72
subprocess.run(['pdftoppm', '-r', '60', 'past-papers/ocr-a-h240/' + d['file'], t + '/p']); P = {int(re.search(r'-(\d+)\.ppm', f)[1]): Image.open(f) for f in glob.glob(t + '/*.ppm')}
C = []
for q, v in d['units'].items():
    for pg, a, b in v: C.append((q, P[pg].crop((0, int(a * z), P[pg].width, int(b * z)))))
W = max(c.width for _, c in C) + 46; cols = [[]]; H = 1500; y = 0
for c in C:
    if y + c[1].height + 6 > H and cols[-1]: cols.append([]); y = 0
    cols[-1].append(c); y += c[1].height + 6
S = Image.new('RGB', (W * len(cols), H), '#bbb')
for i, col in enumerate(cols):
    y = 0
    for q, c in col: ImageDraw.Draw(S).text((i * W + 2, y + 2), q, fill='red'); S.paste(c, (i * W + 44, y)); y += c.height + 6
S.save(o); subprocess.run(['rm', '-r', t])
