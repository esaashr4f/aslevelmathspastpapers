import sys,glob,json
old,new=sys.argv[1],sys.argv[2]
for f in ['data/knowledge-working-A.json','scratchpad/kwA-why/applied.json']+glob.glob('scratchpad/kwA-why/p*.py'):
    s=open(f).read()
    if old in s:
        print(f,s.count(old)); open(f,'w').write(s.replace(old,new))
