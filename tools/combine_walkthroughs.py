"""Combine data/walkthroughs/p{n}-{slug}.json into data/question-walkthroughs.json (one record per part, id = app part id)."""
import glob, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
out = []
for f in sorted(glob.glob(os.path.join(ROOT, 'data/walkthroughs/p[12]-*.json'))):
    d = json.load(open(f))
    for p in d['parts']:
        h = re.sub(r'[()]+', '-', p['q']).strip('-')
        out.append({'id': f"{d['paper']}-{h}", 'pid': f"{d['paper']}-{p['q']}", **p})
json.dump({'count': len(out), 'walkthroughs': out}, open(os.path.join(ROOT, 'data/question-walkthroughs.json'), 'w'), ensure_ascii=False, indent=0)
print(len(out), 'walkthroughs')
