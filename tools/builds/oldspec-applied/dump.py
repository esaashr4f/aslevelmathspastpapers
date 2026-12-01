import sys,glob
from common import *
ann=load_ann(sorted(glob.glob('ann_*.txt')))
unit,sess=sys.argv[1],sys.argv[2]
f=dict(files(unit))[sess]
a={x['q']:x for x in ann.get((unit,sess),[])}
for x in parse(f):
    y=a.get(x['q'])
    print(f"## {x['q']} [{x['marks']}] p{x['page']} ::", (f"{'ON' if y['on'] else 'OFF'} {y['code']} {y['diff']} | {y['summary']}" if y else ''))
    print('   ',x['text'][-int(sys.argv[3]) if len(sys.argv)>3 else -300:])
