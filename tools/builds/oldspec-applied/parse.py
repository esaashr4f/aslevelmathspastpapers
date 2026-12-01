import re,sys,json,os
BOILER=re.compile(r'physicsandmathstutor|© OCR|OCR is |Copyright|Turn over|whose work|Acknowledgements|opportunity\.|For queries|department of the Univ|\[Question|Cambridge Assessment|permission to reproduce|has attempted|If OCR has|BLANK PAGE|^\s*\d{4}\s+(Jan|Jun)')
ROM=r'(?:i|ii|iii|iv|v|vi|vii|viii|ix|x)'
def parse(path):
    raw=open(path,encoding='utf-8',errors='replace').read()
    pages=raw.split('\f')
    out=[];q=None;p1=None;p2=None;buf=[]
    start=False
    for pi,pg in enumerate(pages,1):
        for line in pg.split('\n'):
            if BOILER.search(line): continue
            if not start:
                if re.search(r'total number of marks|Answer all|INSTRUCTIONS|INFORMATION FOR', line): 
                    pass
                if pi==1: continue
                start=True
            s=line.strip()
            if not s: continue
            m=re.match(r'^(\d{1,2})(?:\s{2,}|\s*$|\s+(?=[A-Z(]))(.*)$',s)
            if m and len(line)-len(line.lstrip())<12 and 1<=int(m.group(1))<=12 and (q is None or int(m.group(1)) in (q+1,)):
                q=int(m.group(1)); p1=None;p2=None;buf=[];s=m.group(2)
            m=re.match(r'^\(('+ROM+r')\)\s*(.*)$',s)
            if m: p1=m.group(1);p2=None;s=m.group(2)
            m=re.match(r'^\(([a-h])\)\s*(.*)$',s)
            if m: p2=m.group(1);s=m.group(2)
            m2=re.match(r'^\(('+ROM+r')\)\s*\(([a-h])\)\s*(.*)$',line.strip())
            if m2: p1,p2=m2.group(1),m2.group(2)
            buf.append(re.sub(r'\s{2,}',' ',s))
            mk=re.search(r'\[(\d{1,2})\]\s*$',s)
            if mk and q:
                pp2=p2
                if pp2 and pp2!='a':
                    prev=str(q)+(f'({p1})' if p1 else '')+'('+chr(ord(pp2)-1)+')'
                    if not any(o['q']==prev for o in out): pp2=None
                if pp2=='a' and False: pass
                lab=str(q)+(f'({p1})' if p1 else '')+(f'({pp2})' if pp2 else '')
                out.append({'q':lab,'marks':int(mk.group(1)),'page':pi,'text':' '.join(buf)[-400:]})
                buf=[]
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        r=parse(f); print(os.path.basename(f), sum(x['marks'] for x in r), len(r))
