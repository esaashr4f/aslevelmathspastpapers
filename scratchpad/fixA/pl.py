import json,glob,sys
for f in sorted(glob.glob('/home/user/aslevelmathspastpapers/tools/builds/map/plain/*.json')):
    d=json.load(open(f))
    for i in sys.argv[1:]:
        if i in d:
            print('#####',i,f.split('/')[-1]); print(json.dumps(d[i],ensure_ascii=False,indent=0))
