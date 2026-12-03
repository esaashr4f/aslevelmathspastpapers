import json,sys
sys.path.insert(0,'.')
from gloss import Glosser, walk_apply, fix_refs, plainify, split_semis, R
F=R+'statements.json'; s=json.load(open('orig/statements.json'))
s['note']=("Some exam marks are for a sentence, not a number: a hypothesis, a conclusion, a criticism of a model, a comment on a sample, an interpretation. "
"For these the exact wording decides the mark, because the mark scheme (the document telling examiners what earns each mark) names the idea it needs and the wordings it refuses. "
"This drill has one item per such statement, for OCR AS Level Mathematics A (H230). "
"You read the task and write your answer from memory. The app then checks it against the key phrases: each box is one required idea, and any one of its alternative wordings satisfies it. "
"It also shows the refused wordings (ones the mark schemes refuse or penalise), each with the reason. "
"The model answer is a full-mark answer, paraphrased from the schemes. "
"Each item lists the exam parts where the mark scheme marks this exact statement, and each was checked by hand against the scheme text. Items never asked directly in the papers list no parts. "
"The reason for each refused wording cites the mark scheme, or the examiners' report (written after marking) where it says so. "
"Mark codes in the reasons: B marks are independent marks for a correct statement, E marks are explanation marks, M marks are method marks and A marks are accuracy marks. The digit counts marks, so B1 B0 means the first mark was given and the second was not.")
tot=0
for it in s['items']:
    g=Glosser()
    for r in it['refused']:
        r['why']=split_semis(plainify(fix_refs(r['why'])))
        r['why']=g.gloss(r['why'])
    tot+=g.added
print('glosses',tot)
open(F,'w').write(json.dumps(s,ensure_ascii=False,indent=1))
