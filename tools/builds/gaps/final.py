import json, os
import build, rules
R='/home/user/aslevelmathspastpapers/'
gaps=[]
for i,g in enumerate(build.GAPS,1):
    h=build.hits(g['m'])
    gaps.append({"id":f"gap-{i:03d}","name":g['name'],"source":g['source'],"group":g['group'],"spec":g['spec'],
        "what":g['what'],"check":g['check'],"answer":g['answer'],"seen":len(h),
        "seen_where":[{"paper":x['paper'],"slug":x['slug'],"q":x['q']} for x in h],
        "priority":rules.PRIO.get(g['name'],g['priority'])})
json.dump(gaps,open(R+'data/gaps.json','w'),ensure_ascii=False,indent=1)
print(len(gaps))
