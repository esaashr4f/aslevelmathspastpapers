import json,sys,re
sys.path.insert(0,'.')
from gloss import Glosser, walk_apply, fix_refs, plainify, R
from tp_open import OPEN
F=R+'templates.json'; d=json.load(open('orig/templates.json'))
DESC={'M':"M marks are method marks, for a correct method applied to the question",'A':"A marks are accuracy marks, for a correct value, given only if the method mark was earned",'B':"B marks are independent marks, for a correct fact or result on its own",'E':"E marks are explanation marks, for a reason or conclusion in words"}
tot=0
for t in d['templates']:
    assert t['id'] in OPEN
    letters=[L for L in 'MABE' if any(m['code'].startswith(L) for m in t['mark_sequence'])]
    codes=' '.join(['In the mark sequence below:']+[DESC[L]+'.' for L in letters]+["The digit counts marks (for example, B2 is two marks). 'How often' says in how many real instances the scheme had that mark."])
    rec=t['recognise'].replace("', '","'. Or '").replace("', 'the","'. Or 'the")
    rec=rec.rstrip().rstrip('.')+'.'
    t['recognise']=OPEN[t['id']]+' How to spot it: '+rec+' '+codes
    for k in ['route','variations','traps']:
        t[k]=[plainify(fix_refs(x)) for x in t[k]]
    for m in t['mark_sequence']: m['for']=plainify(m['for'])
    t['variations']=[x.replace('curve-from-gradient',"'Find a curve from dy/dx and a point'") for x in t['variations']]
    g=Glosser(); g.define(t['recognise'])
    t['route']=[g.gloss(x) for x in t['route']]
    for m in t['mark_sequence']: m['for']=g.gloss(m['for'])
    t['variations']=[g.gloss(x) for x in t['variations']]
    t['traps']=[g.gloss(x) for x in t['traps']]
    tot+=g.added
print('glosses',tot)
open(F,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
