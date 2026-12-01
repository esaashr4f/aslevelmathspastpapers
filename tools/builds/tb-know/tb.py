import sys,re,json
R='/home/user/aslevelmathspastpapers/'
offs={1:0,2:417,3:1022}
pages={}
for part in (1,2,3):
    t=open(R+f'text/textbook/part{part}.txt').read().split('\f')
    for i,pg in enumerate(t):
        pages[offs[part]+i+1]=pg
meta={r['page']:r for r in json.load(open(R+'analysis/textbook/pages.json'))}
def loc(p):
    m=meta.get(p,{}); return f"{m.get('zone')}/{m.get('chapter')}/{(m.get('section') or '')[:30]}"
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='g':  # grep: pattern [maxpage]
        pat=re.compile(sys.argv[2],re.I); lo=int(sys.argv[3]) if len(sys.argv)>3 else 1; hi=int(sys.argv[4]) if len(sys.argv)>4 else 1338
        ctx=int(sys.argv[5]) if len(sys.argv)>5 else 70
        for p in range(lo,hi+1):
            s=pages.get(p,'').replace('\n',' ')
            for m in pat.finditer(s):
                print(p,loc(p),'::',s[max(0,m.start()-ctx):m.end()+ctx]); 
    elif mode=='p':
        for a in sys.argv[2:]:
            if '-' in a: lo,hi=map(int,a.split('-'))
            else: lo=hi=int(a)
            for p in range(lo,hi+1):
                print(f'===== {p} {loc(p)}'); print(pages.get(p,''))
