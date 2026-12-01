import json, re, collections
from common import TEMPLATES, code_marks
import b1_pure, b2_mech, b3_stats, b4_explain, b5_show
ALL = b1_pure.Q + b2_mech.Q + b3_stats.Q + b4_explain.Q + b5_show.Q
out = []
for i, q in enumerate(ALL, 1):
    q = dict(id=f'p{i:03d}', **q)
    assert q['template'] in TEMPLATES
    labels = [p['label'] for p in q['parts']]
    assert len(set(labels)) == len(labels) and set(q['answers']) == set(labels) == set(q['worked'])
    assert q['marks'] == sum(p['marks'] for p in q['parts'])
    for p in q['parts']:
        sc = [s for s in q['scheme'] if s['part'] == p['label']]
        assert sum(code_marks(s['code']) for s in sc) == p['marks']
        tags = [re.match(r'^\[([^\]]+)\]', l).group(1) for l in q['worked'][p['label']]]
        assert [t for t in tags if t != 'no mark'] == [s['code'] for s in sc], (q['id'], p['label'])
        assert p['text'].strip() and q['answers'][p['label']].strip()
    for s in q['scheme']:
        assert s['point'].strip()
    out.append(q)
stems = [q['stem'] + q['parts'][0]['text'] for q in out]
assert len(set(stems)) == len(stems)
# order keys as requested
keys = ['id','template','level','difficulty','paper','marks','stem','parts','scheme','answers','worked','why','target']
out = [{k: q[k] for k in keys} for q in out]
doc = {'meta': {'description': 'Original OCR H230-style practice questions with full mark schemes, targeted at templates with scarce real practice and at the worst-answered question types. Not real OCR questions. Every number verified in Python (scratchpad builders).',
                'targets': {'scarce-template': 'templates with few real H230 instances and no/few old-spec items',
                            'binomial-ht': 'binomial hypothesis tests',
                            'lds': 'Large Data Set (figures from data/lds-guide.json facts)',
                            'explain-interpret': 'explain / interpret / model-evaluate parts',
                            'show-dr-proof': 'show-that, detailed reasoning and proof'},
                'mark_line_format': "worked lines start with [CODE] for the mark they earn, or [no mark] for setup lines",
                'g': 9.8, 'count': len(out)},
       'questions': out}
json.dump(doc, open('/home/user/aslevelmathspastpapers/data/practice.json', 'w'), ensure_ascii=False, indent=1)
c = collections.Counter(q['target'] for q in out); print(c, len(out), sum(q['marks'] for q in out))
print(collections.Counter(q['template'] for q in out if q['target']=='scarce-template'))
print(collections.Counter((q['level']) for q in out), collections.Counter(q['paper'] for q in out))
