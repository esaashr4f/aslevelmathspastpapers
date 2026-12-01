import sys,glob
from common import *
ann=load_ann(sorted(glob.glob('ann_*.txt')))
for unit in ['M1','S1']:
  for sess,f in files(unit):
    a=ann.get((unit,sess))
    if a is None: print('MISSING',unit,sess); continue
    p=[(x['q'],x['marks']) for x in parse(f)]
    q=[(x['q'],x['marks']) for x in a]
    if p!=q: print('DIFF',unit,sess,'\n parse',p,'\n ann  ',q, sum(x['marks'] for x in a))
