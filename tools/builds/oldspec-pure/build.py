import json, glob, os, sys, re
S=sys.argv[1]; R='/home/user/aslevelmathspastpapers'
tids={t['id'] for t in json.load(open(R+'/data/templates.json'))['templates']}
mon={'january':'jan','june':'jun'}
Q=[]; errs=[]
for f in sorted(glob.glob(S+'/cls/*.txt')):
    b=os.path.basename(f)[:-4]
    unit='C1' if 'c1-ocr' in b else 'C2'
    m=re.match(r'(january|june)-(\d{4})',b)
    sess = mon[m.group(1)]+m.group(2) if m else 'specimen'
    d='c1-ocr' if unit=='C1' else 'c2-ocr'
    qp=f'past-papers/old-spec/{d}/{b}.pdf'; ms=qp.replace('-qp-','-ms-')
    if not os.path.exists(R+'/'+qp): errs.append('missing '+qp)
    if not os.path.exists(R+'/'+ms): errs.append('missing '+ms); ms=None
    tot=0; seen=set()
    for line in open(f):
        line=line.rstrip('\n')
        if not line.strip() or line.startswith('#'): continue
        p=line.split('|')
        if len(p)<6: errs.append(f'{b}: bad line {line}'); continue
        q,page,marks,tm,diff,summ=p[:6]; note=p[6] if len(p)>6 else None
        if q in seen: errs.append(f'{b}: dup {q}')
        seen.add(q)
        marks=int(marks); tot+=marks
        rec={'unit':unit,'session':sess,'file':qp,'ms_file':ms,'q':q,'page':int(page),'marks':marks}
        if tm.startswith('OFF:'):
            rec.update(on_spec=False, off_reason=tm[4:], template=None, difficulty=None)
        else:
            t=None if tm=='null' else tm
            if t and t not in tids: errs.append(f'{b} {q}: bad template {t}')
            rec.update(on_spec=True, off_reason=None, template=t, difficulty=int(diff))
        rec['summary']=summ
        if len(summ.split())>15: errs.append(f'{b} {q}: summary {len(summ.split())} words')
        if note: rec['note']=note
        Q.append(rec)
    if tot!=72: errs.append(f'{b}: total {tot}')
bt={}
for r in Q:
    if r['template']:
        e=bt.setdefault(r['template'],{'count':0,'items':[]}); e['count']+=1
        e['items'].append({'unit':r['unit'],'session':r['session'],'q':r['q'],'difficulty':r['difficulty']})
bt=dict(sorted(bt.items(), key=lambda kv:-kv[1]['count']))
out={'source':'OCR legacy specification Core 1 (4721) and Core 2 (4722) question papers and mark schemes, 2005-2016 plus specimens, in past-papers/old-spec/c1-ocr and c2-ocr. Every question part classified by hand against H230 AS outcomes (spec/outcomes.json) and data/templates.json.',
 'notes':open(S+'/notes.txt').read().strip() if os.path.exists(S+'/notes.txt') else '',
 'questions':Q,'by_template':bt}
json.dump(out, open(R+'/data/oldspec-pure.json','w'), ensure_ascii=False, indent=1)
print('\n'.join(errs) or 'OK'); print(len(Q),'parts', sum(r['on_spec'] for r in Q),'on spec')
