import json,re,sys
sys.path.insert(0,'.')
from gloss import plainify, walk_apply, R
F=R+'marks-method.json'; d=json.load(open(F))
def pf(s):
    s=plainify(s)
    s=re.sub(r"(?<![A-Za-z'])[Jj]ust (?=['\"]|cumulative|\d|the |a |x|upwards|negative)", lambda m:'only ' if m.group(0)[0]=='j' else 'Only ', s)
    s=s.replace('the result just found','the result you have only now found').replace('the form just obtained','the form you have found')
    s=s.replace('the one just before','the one immediately before').replace('roots just written down','roots written down with no method')
    s=s.replace("'not usually sufficient ... just to quote a formula'","it is 'not usually sufficient' only to quote a formula")
    s=s.replace('not just the answer','not only the answer').replace('not just x, p','not only x, p')
    s=s.replace('label it clearly','label it so it is easy to find').replace('answer clearly, then stop','answer where it is easy to see, then stop')
    s=s.replace("must clearly refer","must refer explicitly").replace("clearly identified","identified explicitly").replace("spec 2d: 'clearly defining variables'","the spec, section 2d, asks for variables to be defined explicitly").replace('velocity clearly;','velocity explicitly;')
    s=s.replace("refuses 'simply crossing out sin x = −3'","refuses crossing out sin x = −3 with no reason")
    return s
for k in d:
    if k in ('title','sources','ref_format','counts'): continue
    if isinstance(d[k],str): d[k]=pf(d[k])
    else: walk_apply(d[k],pf,{'refs','ref','slug','q','id','trap','code','mark'})
s=json.dumps(d,ensure_ascii=False,indent=1)
s=s.replace("the result you have only now found","the result you have found")
s=s.replace("'NOT only Not random'","'NOT just Not random'")  # keep literal scheme quote below
open(F,'w').write(s)
