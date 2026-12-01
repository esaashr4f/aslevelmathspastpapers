import re, sys, json, os, glob
S = sys.argv[1]
out = {}
qre = re.compile(r'^\s{0,10}(\d{1,2})\s{2,}(\S.*)$|^\s{0,10}(\d{1,2})\s*$')
pre = re.compile(r'^\s*\((i{1,3}|iv|v|vi{1,3}|ix|x|[a-h])\)\s+(.*)$')
mre = re.compile(r'\[(\d{1,2})\]\s*$')
for f in sorted(glob.glob(S+'/txt/*.txt')):
    name = os.path.basename(f)[:-4]
    pages = open(f).read().split('\f')
    parts = []; curq=None; cursub=None; cursub2=None; buf=[]; lastq=0
    def flush(marks, page):
        global parts
    for pi, pg in enumerate(pages, 1):
        for line in pg.split('\n'):
            if 'OCR' in line and ('©' in line or 'Turn over' in line): continue
            m = qre.match(line)
            if m:
                n = int(m.group(1) or m.group(3))
                if n == lastq+1 and pi>1:
                    curq=n; lastq=n; cursub=None; cursub2=None
                    buf=[(m.group(2) or '')]
                    continue
            if curq is None: continue
            pm = pre.match(line)
            if pm:
                lab = pm.group(1)
                if lab in ('a','b','c','d','e','f','g','h') : cursub=lab; cursub2=None
                else:
                    cursub2=lab
                buf.append('<'+lab+'> '+pm.group(2))
            else:
                buf.append(line.strip())
            mm = mre.search(line)
            if mm:
                lab = str(curq)
                if cursub: lab += '('+cursub+')'
                if cursub2: lab += '('+cursub2+')'
                txt = ' '.join(x for x in buf if x)
                txt = re.sub(r'\s+',' ',txt)
                parts.append({'q':lab,'page':pi,'marks':int(mm.group(1)),'text':txt})
                buf=[]
    out[name]=parts
json.dump(out, open(S+'/parsed.json','w'), indent=0)
for k,v in out.items():
    print(k, len(v), sum(p['marks'] for p in v), max([int(re.match(r'\d+',p['q']).group()) for p in v] or [0]))
