"""python3 -I tools/al/checktopic.py <id>... : checks topic pages and drills."""
import json, sys, subprocess, re, glob
T = {t['id']: t for t in json.load(open('spec/topics-h240.json'))}
KIND = dict(text=['t'], result=['name','tex','t','status'], derive=['title','lines'], example=['title','q','start','lines','answer','check'], trap=['wrong','right','why'], beyond=['t'], steps=['title','items'], table=['head','rows'], graph=['title','t','x','y'], **{'def': ['term','t']})
P = {}
for f in glob.glob('analysis/al/parts/*.json'):
    for p in json.load(open(f))['parts']: P[f"{f.split('/')[-1][:-5]} {p['q']}"] = set(p['spec'])
NODE = r'''
const fs=require('fs');const id=process.argv[1];const errs=[];const D=require(process.cwd()+'/content/al/drills/'+id+'.js');const ids=new Set();const secs=new Set(JSON.parse(process.argv[2]));let n=0;
for(const d of D){for(const k of['id','section','name','level','make'])if(!(k in d))errs.push(d.id+' missing '+k);if(ids.has(d.id))errs.push('dup '+d.id);ids.add(d.id);if(!secs.has(d.section))errs.push(d.id+' unknown section '+d.section);const seen=new Set();
 for(let s=1;s<=300;s++){let x=s*7919;const R=()=>{x=(x*1103515245+12345)%2147483648;return x/2147483648};const r={int:(a,b)=>a+Math.floor(R()*(b-a+1)),nz:(a,b)=>{let v;do v=r.int(a,b);while(!v);return v},pick:a=>a[r.int(0,a.length-1)]};
  try{const o=d.make(r);const j=JSON.stringify(o);seen.add(o.q);n++;if(!o.q||!o.a||!o.steps||!o.steps.length)throw Error('empty');if(/NaN|undefined|Infinity|\[object/.test(j))throw Error('bad value: '+j.slice(0,160));if(/\+ ?-\d|- ?-\d|(?<![\d.])1x(?![a-z])|\{0\}\}|\d\.\d{9}/.test(j))throw Error('untidy: '+j.match(/.{30}(\+ ?-\d|- ?-\d|(?<![\d.])1x|\{0\}\}|\d\.\d{9}).{20}/)?.[0]);for(const q of o.steps)if(!q.w||!q.kind||!q.why)throw Error('step field')}catch(e){errs.push(d.id+' seed '+s+': '+e.message);break}}
 if(seen.size<8)errs.push(d.id+' only '+seen.size+' versions')}
let katex;try{katex=require('/tmp/katex/node_modules/katex')}catch{errs.push('KaTeX missing: npm i --prefix /tmp/katex katex@0.16.9')}
const tex=(s,w)=>{try{katex.renderToString(s,{throwOnError:true,strict:'ignore'})}catch(e){errs.push('LaTeX '+w+': '+e.message.slice(0,140))}};const inl=(s,w)=>{const a=String(s).split('$');if(a.length%2===0)errs.push('odd $ in '+w+': '+s.slice(0,80));a.forEach((x,i)=>i%2&&tex(x,w))};
if(katex){const J=JSON.parse(fs.readFileSync('content/al/topics/'+id+'.json'));const go=(o,w)=>{if(typeof o==='string')inl(o,w);else if(Array.isArray(o))o.forEach((x,i)=>go(x,w+'['+i+']'));else if(o&&typeof o==='object'){if(o.k==='graph'){inl(o.title,w);inl(o.t,w);return}for(const k in o)if(k==='covers')continue;else if(k==='tex'||(k==='w'&&o.kind==='math'))tex(o[k],w+'.'+k);else if(k==='q'&&o.options&&!String(o.q).includes('$')&&/\\/.test(o.q))tex(o.q,w+'.q');else go(o[k],w+'.'+k)}};go(J,id);
 for(const d of D){try{let x=99;const r={int:(a,b)=>a+(x=(x*31+7)%997)%(b-a+1),nz:(a,b)=>{let v;do v=r.int(a,b);while(!v);return v},pick:a=>a[r.int(0,a.length-1)]};for(let i=0;i<5;i++)go(d.make(r),d.id)}catch(e){errs.push(d.id+': '+e.message)}}}
console.log(JSON.stringify({errs,n,drills:D.length}));'''
bad = 0
for id in sys.argv[1:]:
    e = []
    try:
        d = json.load(open(f'content/al/topics/{id}.json')); t = T[id]; secs = [s['id'] for s in d['sections']]
        if len(set(secs)) != len(secs): e.append('duplicate section ids')
        miss = set(t['codes']) - {c for s in d['sections'] for c in s['codes']}
        if miss: e.append(f'codes not taught: {sorted(miss)}')
        for s in d['sections']:
            for i, b in enumerate(s['blocks']):
                w = f"{s['id']}[{i}]"
                if b.get('k') not in KIND: e.append(f'{w} unknown kind {b.get("k")}'); continue
                for f in KIND[b['k']]:
                    if f not in b: e.append(f'{w} {b["k"]} missing {f}')
                for l in b.get('lines', []):
                    if not l.get('w') or not l.get('why') or l.get('kind') not in ('math', 'text'): e.append(f'{w} line incomplete: {str(l)[:70]}')
        need = {r for r, s in P.items() if s & set(t['codes'])}; have = d['covers']
        if need - set(have): e.append(f'{len(need-set(have))} parts not covered: {sorted(need-set(have))[:12]}')
        if set(have) - need: e.append(f'covers unknown: {sorted(set(have)-need)[:8]}')
        for r, v in have.items():
            if not v or set(v) - set(secs): e.append(f'covers {r}: {v}')
        refs = [r for g in ('patterns', 'mistakes') for x in d['exam'][g] for r in x.get('refs', [])]
        for r in refs:
            if r not in P: e.append(f'unknown ref {r}')
            if 'jun2026' in r: e.append(f'June 2026 must stay unseen: {r}')
        body = json.dumps({k: v for k, v in d.items() if k != 'covers'}, ensure_ascii=False)
        if re.search(r'jun2026|June 2026', body): e.append('mentions June 2026')
        for b in {x['topic'] for x in d['before']} - set(t['needs']): 
            if b not in T: e.append(f'before: unknown topic {b}')
        if not 6 <= len(d['first']) <= 12: e.append(f'{len(d["first"])} first moves')
        for f in d['first']:
            if len(f['options']) != 4 or not 0 <= f['right'] < 4 or len(set(f['options'])) != 4: e.append(f'first move: {f["q"][:50]}')
        if not d['recall']: e.append('no recall cards')
        r = subprocess.run(['node', '-e', NODE, id, json.dumps(secs)], capture_output=True, text=True)
        if r.returncode: e.append(r.stderr[-600:])
        else:
            j = json.loads(r.stdout.strip().split('\n')[-1]); e += j['errs']
            if not 8 <= j['drills'] <= 24: e.append(f"{j['drills']} drills")
    except Exception as x: e.append(f'{type(x).__name__}: {x}')
    print(('ERR ' if e else 'OK  ') + id); [print('    ' + str(x)) for x in e[:40]]; bad |= bool(e)
sys.exit(bad)
