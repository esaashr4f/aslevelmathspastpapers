import json,sys,re
sys.path.insert(0,'.')
from gloss import Glosser, walk_apply, fix_refs, plainify, R
F=R+'guide.json'; g=json.load(open('orig/guide.json'))
g['intro']=("A question type is the kind of answer a question asks for: a number, a set of solutions, a printed result to reach, a proof, a sentence of explanation, and so on. "
 "The type matters because each kind is marked in its own way, so each needs its own way of writing the answer. "
 "Every part of the 19 OCR H230 papers analysed (531 parts, 1,425 marks) belongs to one of 13 types. "
 "This guide takes them in order of the marks they carry. For each type it says what the mark scheme (the document telling examiners what earns each mark) pays for, and exactly what to write. "
 "Each entry gives the command words (the instruction words such as 'Find' or 'Show that') and the usual pattern of marks. "
 "Then comes a numbered recipe and an original model answer, laid out line by line with the mark each line earns. "
 "Last come the habits that score, and where real candidates lost marks according to the examiners' reports (written after marking), with references to the questions. "
 "A reference marked 'mark scheme warns' has no examiners' report comment. That covers June 2026, November 2021, the specimen papers, and parts the brief Autumn 2020 reports do not mention. It states the rule the mark scheme applies. "
 "June 2018 parts use the analysis labels with the printed label in brackets, for example 7(b) [printed 7(ii)].")
g['notes']=[
 "The numbers on each page: 'share' is the percentage of all marks in the 19 papers. 'Marks per part' is the average marks per part. 'Poorly answered' and 'well answered' are the percentages of parts that have an examiners' report rating ('reviewed' parts) judged poor or good.",
 "The original list of types had an 'other' type, but it is never used: every part fits one of the 13 types.",
 "DR stands for the printed instruction 'In this question you must show detailed reasoning'. In a DR part an answer without the working scores 0, or only a reduced 'special case' mark. 'Determine' and 'Show that' also switch off the usual rule that a correct answer shows the method was used.",
 "Mark codes: M marks are method marks, for a correct method applied to the question. A marks are accuracy marks, for a correct value, given only after the M mark. B marks are independent marks for a fact or result. E marks are for an explanation in words. The digit counts marks, so M0 means none given.",
 "A model line marked 'M1 A1' earns both marks on that line, as in the published schemes. All model questions are original, and every number in them was checked by computer.",
]
OPEN={
'calculate':"A 'find' or 'calculate' part asks for one value: a number, a point, a probability, a force, a time or an area. It is the biggest type, carrying over a third of all marks.",
'solve':"To solve an equation or inequality means to find every value of the unknown that makes it true. The answer is usually a set of values, and missing one or adding a wrong one costs marks.",
'find-expression':"An expression is a combination of numbers, letters and operations with no equals sign, such as 3x² − 2x. These parts want such an expression as the answer, not a number.",
'show-that':"A 'show that' part prints the answer in the question. Your job is to write every step that gets from the question to that printed answer, because the steps are what is marked.",
'hypothesis-test':"A hypothesis test uses a sample to decide whether there is evidence that a claimed probability has changed. In this exam the count of successes always follows a binomial distribution: the number of successes in n independent trials with the same probability p.",
'find-equation':"These parts want the equation of a line, a tangent (a line touching a curve at a point), a normal (the line at right angles to the tangent there) or a circle. The equation must usually be in a stated form.",
'explain':"An 'explain' part asks for a reason in words: why a claim, method or result is right or wrong. It is marked on one specific idea per mark, so a vague or general sentence scores nothing.",
'interpret':"To interpret a result means to say what it means in the real situation of the question. The mark is for that real-world meaning, not for describing the graph or the algebra.",
'prove':"A proof is an argument showing a statement is true in every case it covers. To disprove a statement you need only one case where it fails, called a counter-example.",
'state':"A 'state' part asks you to recall a fact, condition, model or name. No working is needed, but the exact standard wording usually carries the mark.",
'sketch':"A sketch is a drawing that shows the correct shape and key features of a graph or diagram, without needing to be to scale. Each required feature, such as an intercept, usually earns its own mark.",
'model-evaluate':"A model is a mathematical description of a real situation that relies on simplifying assumptions. These parts ask you to criticise a model or a sampling method, or to suggest how to improve it.",
'data-read':"These parts ask you to read a value or pattern from a given table, graph or diagram, or from the Large Data Set. They are short and usually well answered.",
}
PROTECT={'text','mark','question','command_words','mark_pattern','label','type','top_command_words','top_mark_patterns','examples','slug','q','marks','printed'}
# plainify + refs on all prose
for t in g['types']:
    walk_apply(t,lambda s: plainify(fix_refs(s)),PROTECT)
g['intro']=plainify(g['intro']); g['notes']=[plainify(x) for x in g['notes']]
# gloss
gi=Glosser()
for s in [g['intro']]+g['notes']: gi.define(s)
tot=0
for t in g['types']:
    t['recognise']['notes']=OPEN[t['type']]+' '+t['recognise']['notes']
    gl=Glosser()
    gl.define(OPEN[t['type']])
    order=[('recognise',),('what_to_write',),('model',),('extra_models',),('ms_awards',),('habits',),('lost',)]
    t['recognise']['notes']=gl.gloss(t['recognise']['notes'])
    for k in ['what_to_write','model','extra_models','ms_awards','habits','lost']:
        v=t.get(k)
        if v is None: continue
        if isinstance(v,list) and all(isinstance(x,str) for x in v): t[k]=[gl.gloss(x) for x in v]
        else: walk_apply(v,gl.gloss,PROTECT)
    tot+=gl.added
print('glosses',tot)
open(F,'w').write(json.dumps(g,ensure_ascii=False,indent=1))
