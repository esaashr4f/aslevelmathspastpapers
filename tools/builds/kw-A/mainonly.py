import sys
t=open('dossier/'+sys.argv[1]+'.md').read()
out=[]
for blk in t.split('\n## ')[1:]:
    head=blk.split('\n')[0]
    if 'role=main' in head:
        out.append('## '+'\n'.join(l for l in blk.split('\n') if not l.strip().startswith('[NM')))
    else:
        ctx=[l for l in blk.split('\n') if l.startswith('CTX')][0]
        out.append('## '+head+' | '+ctx)
print('\n'.join(out))
