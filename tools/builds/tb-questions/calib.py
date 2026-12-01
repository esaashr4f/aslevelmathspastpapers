import json,glob,collections,sys
sys.path.insert(0,'.')
from classify import *
CH={'1.01':1,'1.02':3,'1.03':6,'1.04':9,'1.05':10,'1.06':7,'1.07':13,'1.08':15,'1.09':13,'1.10':12,'2.01':16,'2.02':16,'2.03':17,'2.04':17,'2.05':18,'3.01':19,'3.02':20,'3.03':21}
R='/home/user/aslevelmathspastpapers/'
ok=0;n=0;conf=collections.Counter();dd=collections.Counter();mv=collections.Counter();mvh=collections.Counter()
for f in glob.glob(R+'analysis/p[12]-*.json'):
  for p in json.load(open(f))['parts']:
    ch=CH.get(p['spec'][0][:4],3)
    cmd=p['command_word'].split(' (')[0]+' '+p['context']
    t=ctype(cmd,cmd,ch,'')
    mvs=cmoves(t,cmd,cmd,ch,'','mixed-practice')
    hp='(' in p['q']
    d=cdiff(t,mvs,cmd,cmd,'mixed-practice',hp,False,None,None)
    mvs=finalize_moves(t,mvs,d,cmd,cmd,'mixed-practice',hp)
    n+=1; ok+=t==p['type']; conf[(p['type'],t)]+=1; dd[(p['difficulty'],d)]+=1
    for x in set(mvs)|set(p['moves']): mv[x,'both' if x in mvs and x in p['moves'] else ('auto' if x in mvs else 'human')]+=1
print('type agreement',ok,n,ok/n)
print([ (k,v) for k,v in conf.most_common() if k[0]!=k[1]][:25])
print(sorted(dd.items()))
for x in MOVES: print(x, mv[x,'both'],mv[x,'auto'],mv[x,'human'])
