import re, sys, glob, os
S=sys.argv[1]
os.makedirs(S+'/clean', exist_ok=True)
bad = re.compile(r'(©|Turn over|PMT|OCR is|Copyright|Cambridge|BLANK PAGE|permission|www\.|UCLES|candidate|Candidate|INSTRUCTIONS|INFORMATION|^\s*\d\s*$|Printed Answer|acknowledg|reproduc|Invigilator|INVIGILATOR|Do not|opportunity|Duration|materials|ADVICE|You are|NO QUESTIONS)')
for f in sorted(glob.glob(S+'/txt/*.txt')):
    pages=open(f).read().split('\f')
    o=[]
    for i,p in enumerate(pages,1):
        if i==1: continue
        lines=[re.sub(r'\s{2,}','  ',l.strip()) for l in p.split('\n')]
        lines=[l for l in lines if l and not bad.search(l)]
        if lines: o.append('=== p%d'%i); o+=lines
    open(S+'/clean/'+os.path.basename(f),'w').write('\n'.join(o)+'\n')
