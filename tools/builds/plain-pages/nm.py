import json,sys,re
sys.path.insert(0,'.')
from gloss import Glosser, walk_apply, fix_refs, plainify, R
F=R+'nearmiss-guide.json'; n=json.load(open('orig/nearmiss-guide.json'))
n['intro']=("A near miss is an answer whose mathematics is sound but which still loses marks. It loses them because it breaks a rule in the mark scheme: the document OCR gives examiners saying what earns each mark. "
"Typical causes are a missing line, the wrong form, an unstated reason, or a conclusion that sounds too certain. "
"This page matters because these marks are the cheapest to win back: you already know the maths. "
"Marks come in four kinds, each with a letter code. The digit after the letter counts marks, so M1 is one mark given and M0 is none. "
"M marks are method marks: for a method applied to this problem (quoting a formula is not enough). "
"A marks are accuracy marks, for a correct value. They need the M mark they belong to, so M0 A1 is never awarded. "
"B marks are independent marks for a fact or result. E marks are for an explanation or a conclusion in words. "
"A mark labelled dep (or M1dep*) is only available if the starred mark before it was earned. So one bad setup can cost a whole chain. "
"ft (follow-through) lets a later mark use your wrong earlier value, but only where the scheme says ft. "
"isw (ignore subsequent working) means that once a correct answer appears, later slips are ignored. "
"Two exceptions: a part that says 'do not isw', and a right value reached by wrong working. www means 'without wrong working'. "
"cao means correct answer only, with no follow-through. awrt means 'answers which round to', so any value in the stated range scores. "
"AG marks an answer given in the question: you earn marks only for a complete, valid route to it. "
"DR is short for the printed instruction 'In this question you must show detailed reasoning'. "
"Without DR, 'Determine' or 'Show', a correct answer normally implies the method. But a wrong answer with no working scores 0. "
"P1 and P2 mean Paper 1 (pure maths and statistics) and Paper 2 (pure maths and mechanics).")
n['checklist']=[plainify(x) for x in n['checklist']]
gi=Glosser(); gi.define(n['intro'])
n['checklist']=[gi.gloss(x) for x in n['checklist']]
PROTECT={'id','source_ids','title','severity','sessions','marks_at_stake','lost','scores','refs','slug','q','paper','printed'}
tot=gi.added
for c in n['chapters']:
    walk_apply(c,lambda s: plainify(fix_refs(s)),PROTECT)
    g=Glosser()
    c['summary']=g.gloss(c['summary'])
    for t in c['traps']:
        for k in ['rule','why','check','drift']:
            if t.get(k): t[k]=g.gloss(t[k])
    tot+=g.added
for sec in ['drift','leniencies']:
    walk_apply(n[sec],lambda s: plainify(fix_refs(s)),PROTECT)
    g=Glosser(); walk_apply(n[sec],g.gloss,PROTECT); tot+=g.added
print('glosses',tot)
open(F,'w').write(json.dumps(n,ensure_ascii=False,indent=1))
