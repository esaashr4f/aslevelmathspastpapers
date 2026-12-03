import json,sys
sys.path.insert(0,'.')
from setp import sub
F='/home/user/aslevelmathspastpapers/data/marks-method.json'; d=json.load(open(F))
S=lambda p,o,n: sub(d,p,o,n)
S('mark_types/8/what_to_write/0',"where it is easy to see, then stop.","where it is easy to see, and write nothing more.")
S('mark_types/8/how_lost/0',"loses the mark (near miss","loses the mark. (See the near miss")
S('mark_types/8/how_lost/0',"'do not isw'').","'do not isw''.)")
S('show_that/premises/2',"cover every step.","cover every line of the working.")
S('show_that/core_rule/evidence',"in the Near misses guide: 25 parts across 14 papers in 10 exam series (P1 and P2, specimen to June 2026), listed in the real cases below.","in the Near misses guide cost marks in 25 parts. They span 14 papers in 10 exam series (P1 and P2, specimen to June 2026), listed in the real cases below.")
S('explain/subtypes/7/what_is_marked',"Examples: which value distorts the mean; why grouped values are estimates (the actual values inside each class are unknown); what a diagram","Examples: which value distorts the mean, or why grouped values are estimates (the actual values inside each class are unknown). Or what a diagram")
S('explain/subtypes/0/refused_wordings/3/why',"the scheme refuses this wording on its own ('NOT just' in the scheme): a reason in context is needed.","the scheme refuses this wording given on its own. A reason in context is needed.")
S('explain/subtypes/0/refused_wordings/4/why',"the scheme refuses 'Not random' on its own (its words: 'NOT just Not random').","the scheme refuses the answer 'Not random' given on its own.")
open(F,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
