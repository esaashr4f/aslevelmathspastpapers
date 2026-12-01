import re,os,glob
from parse import parse
MON={'january':'jan','june':'jun'}
def files(unit):
    out=[]
    for f in sorted(glob.glob(f'txt/*qp---{unit.lower()}-ocr.txt')):
        b=os.path.basename(f)
        m=re.match(r'(january|june)-(\d{4})-qp',b)
        sess= MON[m.group(1)]+m.group(2) if m else 'specimen'
        out.append((sess,f))
    return out
def load_ann(paths):
    d={};cur=None
    for p in paths:
        for line in open(p):
            line=line.rstrip('\n')
            if line.startswith('=='):
                _,u,s=line.split(); cur=(u,s); d.setdefault(cur,[]); continue
            if not line.strip() or cur is None: continue
            head,_,summ=line.partition('|')
            t=head.split()
            rec={'q':t[0],'marks':int(t[1]),'on':t[2]=='ON','code':t[3] if len(t)>3 else None,'diff':int(t[4]) if len(t)>4 and t[4].isdigit() else None,'summary':summ.strip()}
            d[cur].append(rec)
    return d
