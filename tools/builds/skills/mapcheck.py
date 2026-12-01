# Quick check of mapping.txt against analysis files (token counts, missing parts, key list)
import json,glob,re,collections,sys
P={}
for f in sorted(glob.glob('analysis/p[12]-*.json')):
  d=json.load(open(f))
  for p in d['parts']: P[(f"p{d['paper']}-{d['slug']}",p['q'])]=p
M={}
for ln in open('tools/builds/skills/mapping.txt'):
  ln=ln.strip()
  if not ln or ln.startswith('#'): continue
  head,toks=ln.split('|'); head=head.strip()
  m=re.match(r'p(\d)(\w+?) (\S+)$',head); k=(f"p{m.group(1)}-{m.group(2)}",m.group(3))
  if k in M: print('DUP',k)
  M[k]=toks.split()
bad=0
for k,p in P.items():
  if k not in M: print('MISSING',k); bad+=1; continue
  if len(M[k])!=len(p['marking_points']): print('COUNT',k,len(M[k]),len(p['marking_points'])); bad+=1
for k in M:
  if k not in P: print('UNKNOWN',k)
w=collections.Counter()
for k,t in M.items():
  if k not in P: continue
  for tok,mp in zip(t,P[k]['marking_points']):
    mm=re.search(r'\d',mp['code']); v=int(mm.group()) if mm else 1
    ks=tok.split('+')
    for x in ks: w[x]+=v/len(ks)
print(len(M),'parts mapped; bad',bad,'; keys',len(w))
if '-k' in sys.argv:
  for k,v in sorted(w.items()): print(f'{k}:{v:g}',end='  ')
