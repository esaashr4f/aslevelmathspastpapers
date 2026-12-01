import sys,re
from corpus import corpus
C=corpus()
for pat in sys.argv[1:]:
    r=re.compile(pat)
    hits=[x for x in C if r.search(x['text'])]
    print('##',pat,len(hits))
    for x in hits[:12]: 
        m=r.search(x['text']); print('  ',x['paper'],x['slug'],x['q'],x['topic'][:50],'|',x['text'][max(0,m.start()-40):m.end()+40].replace('\n',' '))
