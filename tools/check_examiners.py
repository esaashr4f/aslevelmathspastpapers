"""Validate analysis/examiners/*.json (see docs/schema-examiners.md)."""
import glob, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CAUSES = {'misread-question', 'method-not-shown', 'algebra-slip', 'misconception', 'wrong-method', 'incomplete-solution',
          'accuracy-form', 'notation', 'context-interpretation', 'sketch-graph', 'modelling', 'proof-rigour',
          'stats-knowledge', 'mechanics-setup'}
bad = 0
for f in sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'analysis/examiners/p*.json'))):
    e = []
    d = json.load(open(f))
    an = os.path.join(ROOT, f"analysis/p{d.get('paper')}-{d.get('slug')}.json")
    labels = {p['q'] for p in json.load(open(an))['parts']} if os.path.exists(an) else None
    for k in ('overview', 'assessment_for_learning', 'parts'):
        if k not in d: e.append('missing ' + k)
    for q, v in d.get('parts', {}).items():
        if labels is not None and q not in labels: e.append(f'{q}: label not in analysis file')
        if v.get('performance') not in ('well', 'mixed', 'poor'): e.append(f'{q}: performance')
        c = v.get('causes', [])
        if any(x not in CAUSES for x in c): e.append(f'{q}: unknown cause {c}')
        if v.get('performance') in ('mixed', 'poor') and not (1 <= len(c) <= 2 and v.get('what_went_wrong') and v.get('fix')):
            e.append(f'{q}: mixed/poor needs 1-2 causes, what_went_wrong and fix')
    bad += bool(e)
    print(('OK  ' if not e else 'ERR ') + os.path.relpath(f, ROOT), len(d.get('parts', {})), 'parts')
    for x in e[:30]: print('   ', x)
sys.exit(1 if bad else 0)
