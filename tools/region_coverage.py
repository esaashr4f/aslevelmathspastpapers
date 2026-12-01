"""How many analysed parts have a question-paper and a mark-scheme cut-out? Run after tools/regions.py."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import resolve_unit
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
reg = json.load(open(os.path.join(ROOT, 'analysis/regions.json')))
tq = tm = n = 0
for f in sorted(glob.glob(os.path.join(ROOT, 'analysis/p[12]-*.json'))):
    d = json.load(open(f)); key = f"p{d['paper']}-{d['slug']}"
    qp = {u['label']: u for u in reg.get(key, {}).get('qp', {}).get('units', [])}
    ms = {u['label']: u for u in reg.get(key, {}).get('ms', {}).get('units', [])}
    labs = [p['q'] for p in d['parts']]
    mq = [l for l in labs if l not in qp]; mm = [l for l in labs if l not in ms]
    fq = [l for l in mq if resolve_unit(l, qp)[0]]; fm = [l for l in mm if resolve_unit(l, ms)[0]]
    mq = [l + ('~' if l in fq else '') for l in mq]; mm = [l + ('~' if l in fm else '') for l in mm]
    n += len(labs); tq += len(labs) - len(mq); tm += len(labs) - len(mm)
    print(f'{key:13} parts {len(labs):3}  qp missing {mq}  ms missing {mm}')
print(f'exact: qp {tq}/{n}  ms {tm}/{n}   (~ = falls back to the enclosing part or question)')
