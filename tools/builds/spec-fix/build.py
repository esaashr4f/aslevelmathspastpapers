import json, sys, re, unicodedata
sys.path.insert(0, sys.argv[1])
from data1 import D, U
path = '/home/user/aslevelmathspastpapers/spec/outcomes.json'
old = json.load(open(path))
codes = [o['code'] for o in old['outcomes']]
assert set(D) == set(codes), (set(D) ^ set(codes))
outs = []; changed = []
for oo in old['outcomes']:
    c = oo['code']; d = D[c]
    n = {"code": c, "section": c[:4], "section_title": old['sections'][c[:4]],
         "topic": d['topic'], "text": d['text'], "guidance": d['guidance'], "dfe": d['dfe']}
    for k in ('text','guidance','topic'):
        assert not any(unicodedata.category(ch) == 'Cc' for ch in n[k]), c
        assert n[k] == n[k].strip() and '  ' not in n[k], (c, k)
    assert n['text'], c
    if any(oo.get(k) != n[k] for k in ('topic','text','guidance','section','section_title')):
        changed.append((c, [k for k in ('topic','text','guidance') if oo.get(k) != n[k]]))
    outs.append(n)
unc = [{"section": u['section'], "topic": u['topic'], "text": u['text'], "dfe": u['dfe'], "follows": u['after']} for u in U]
new = {"qualification": old['qualification'], "sections": old['sections'], "outcomes": outs, "uncoded": unc}
assert [o['code'] for o in outs] == codes and len(outs) == 104
json.dump(new, open(path, 'w'), ensure_ascii=False, indent=2)
print(len(changed), 'changed')
tc = [c for c, ks in changed if 'text' in ks]; print(len(tc), 'text changed')
print('topic only', [c for c,ks in changed if ks==['topic']])
print('unchanged', [c for c in codes if c not in dict(changed)])
