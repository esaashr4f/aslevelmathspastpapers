import json,sys,os
R='/home/user/aslevelmathspastpapers/'
ki=json.load(open(R+'data/knowledge-index.json'));IT={x['id']:x for x in ki['items']}
_an={}
def an(p,s):
    k=(p,s)
    if k not in _an:
        f=R+f'analysis/p{p}-{s}.json'
        _an[k]={x['q']:x for x in json.load(open(f))['parts']} if os.path.exists(f) else {}
    return _an[k]
_ex={}
def ex(p,s):
    k=(p,s)
    if k not in _ex:
        f=R+f'analysis/examiners/p{p}-{s}.json'
        _ex[k]=json.load(open(f))['parts'] if os.path.exists(f) else {}
    return _ex[k]
def show(p,s,q,full=True):
    a=an(p,s).get(q)
    print(f'--- P{p} {s} {q}')
    if not a: print('  (no analysis)'); return
    print('  ',a['context'],'| ANS:',a.get('answer'),'| cmd:',a.get('command_word'),'dr' if a.get('dr') else '')
    for m in a['marking_points']: print('   ',m['code'],m['point'])
    g=a.get('guidance',{})
    for k in ('allow','reject','notes'):
        if g.get(k): print('   ',k.upper(),'; '.join(g[k]))
    if full:
        e=ex(p,s).get(q)
        if e: print('   ER:',e.get('summary'),'| errs:','; '.join(e.get('common_errors',[]))[:400],'| fix:',e.get('fix'))
if __name__=='__main__':
    iid=sys.argv[1]; full=len(sys.argv)<3
    for p in IT[iid]['parts']: show(p['paper'],p['slug'],p['q'],full)
