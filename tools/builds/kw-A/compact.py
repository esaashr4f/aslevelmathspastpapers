import sys,re
t=open('dossier/'+sys.argv[1]+'.md').read()
out=[]
for blk in t.split('\n## '):
    if 'role=also' in blk.split('\n')[0]:
        ls=[l for l in blk.split('\n') if not l.strip().startswith(('[NM','[ER','[pitfall','DETAIL'))]
        out.append('\n'.join(ls))
    else: out.append(blk)
print('\n## '.join(out))
