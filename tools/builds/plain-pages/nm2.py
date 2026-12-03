import json,sys
sys.path.insert(0,'.')
from gloss import split_semis, walk_apply, R
f=sys.argv[1]; P=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
F=R+f; n=json.load(open(F))
walk_apply(n,split_semis,P|{'id','refs','slug','q','lost','scores','marks_at_stake','title','keys','model','t','text','mark','question'})
open(F,'w').write(json.dumps(n,ensure_ascii=False,indent=1))
