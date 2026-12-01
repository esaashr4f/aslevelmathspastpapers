# Parses tools/builds/skills/defs/*.txt into skill dicts and verifies every example check with sympy.
import glob,os,re
from sympy import *
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'defs')
def parse():
  out=[];cur=None
  for f in sorted(glob.glob(D+'/*.txt')):
    for raw in open(f,encoding='utf-8'):
      ln=raw.rstrip('\n')
      if not ln.strip() or ln.startswith('#'): continue
      if ln.startswith('@'):
        p=ln[1:].split(); cur={'key':p[0],'area':p[1],'group':'learn-last' if 'learn-last' in p[2:] else 'examined',
          'statement':'','knowledge':[],'prereqs':[],'spec':[],'working':[],'example':{'question':'','lines':[],'answer':'','check':''},'file':os.path.basename(f)}
        out.append(cur); continue
      tag,_,val=ln.partition(' ')
      if tag=='S': cur['statement']=val
      elif tag=='K': cur['knowledge']=val.split()
      elif tag=='P': cur['prereqs']=val.split()
      elif tag=='C': cur['spec']=val.split()
      elif tag=='W':
        m,_,act=val.partition(': '); cur['working'].append({'mark':m.strip(),'action':act.strip()})
      elif tag=='Q': cur['example']['question']=val
      elif tag=='L':
        parts=[x.strip() for x in val.split('||')]
        while len(parts)<3: parts.append('')
        cur['example']['lines'].append({'text':parts[0],'mark':parts[1],'why':parts[2]})
      elif tag=='A': cur['example']['answer']=val
      elif tag=='V': cur['example']['check']=val
      else: raise ValueError(f'{f}: bad line {ln!r}')
  return out
def env():
  e={}
  exec('from sympy import *',e)
  for s in 'x y k t h a b c m p q r u v s n T w z'.split(): e[s]=Symbol(s,real=True)
  e['X']=Symbol('X',positive=True); e['g']=Rational(98,10)
  return e
def verify(sk):
  c=sk['example']['check']
  if c=='verbal': return 'verbal'
  try:
    ok=eval(c,env())
    return 'ok' if bool(ok) is True else 'FALSE'
  except Exception as ex: return 'ERROR '+repr(ex)[:150]
if __name__=='__main__':
  S=parse(); bad=0
  for s in S:
    r=verify(s)
    if r not in('ok','verbal'): bad+=1; print(s['key'],r,'|',s['example']['check'][:120])
  print(len(S),'skills parsed;',bad,'checks failed')
