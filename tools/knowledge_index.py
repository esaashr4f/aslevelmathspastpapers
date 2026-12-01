"""For every knowledge item, every past-paper part that needs it -> data/knowledge-index.json
Run: python3 -I tools/knowledge_index.py"""
import glob, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ORDER = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024', 'jun2025', 'jun2026']
K = json.load(open(os.path.join(ROOT, 'data/knowledge.json')))
P = {}
for f in glob.glob(os.path.join(ROOT, 'analysis/p[12]-*.json')):
    d = json.load(open(f))
    for p in d['parts']: P[(d['paper'], d['slug'], p['q'])] = p
T = json.load(open(os.path.join(ROOT, 'analysis/templates-assign.json')))
idx = {i['id']: [] for i in K['items']}
for f in glob.glob(os.path.join(ROOT, 'analysis/knowmap/p*.json')):
    d = json.load(open(f))
    for q, v in d['parts'].items():
        p = P[(d['paper'], d['slug'], q)]
        for rank, kid in enumerate(v['needs']):
            idx[kid].append({'paper': d['paper'], 'slug': d['slug'], 'q': q, 'q_printed': p.get('q_printed'),
                             'marks': p['marks'], 'difficulty': p['difficulty'], 'type': p['type'],
                             'context': p['context'], 'template': T.get(f"p{d['paper']}-{d['slug']}", {}).get(q, {}).get('template'),
                             'role': 'main' if rank == 0 else 'also', 'detail': v.get('detail', '')})
out = []
for i in K['items']:
    parts = sorted(idx[i['id']], key=lambda x: (ORDER.index(x['slug']), x['paper'], x['q']))
    out.append({'id': i['id'], 'kind': i['kind'], 'name': i['name'], 'n_parts': len(parts),
                'marks': sum(x['marks'] for x in parts), 'sessions': sorted({x['slug'] for x in parts}, key=ORDER.index),
                'parts': parts})
json.dump({'note': 'Every past-paper part that needs each knowledge item (from analysis/knowmap). role "main" = the most important item for that part.',
           'items': out}, open(os.path.join(ROOT, 'data/knowledge-index.json'), 'w'), indent=1, ensure_ascii=False)
print(len(out), 'items;', sum(o['n_parts'] for o in out), 'links;', 'unused:', [o['id'] for o in out if not o['n_parts']])
for o in sorted(out, key=lambda o: -o['n_parts'])[:8]: print(o['n_parts'], o['marks'], o['name'])
