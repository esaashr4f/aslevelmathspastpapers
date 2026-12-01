import sys,re
t=open(sys.argv[1]).read().split('\f')
for i,p in enumerate(t,1):
  L=[re.sub(r'\s+',' ',l).strip() for l in p.splitlines()]
  L=[l for l in L if l and not re.search(r'OCR|Turn over|© |\[Turn|blank page|BLANK PAGE|Copyright|Permission|reasonable effort|University of Cambridge|physicsandmaths|^\d+$|^4733|amends at',l)]
  if i==1 and len(sys.argv)<3: continue
  if L: print('--p',i); print('\n'.join(L))
