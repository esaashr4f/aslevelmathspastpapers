"""Extract question units from the textbook text layer.
Writes units.json: list of {page, chapter, section, source, label, qnum, part, text, ctx, exam_origin}."""
import json, re, sys
ROOT = '/home/user/aslevelmathspastpapers/'
OUT = sys.argv[1]
t = [open(ROOT + 'text/textbook/part%d.txt' % i).read().split('\f') for i in (1, 2, 3)]
G = t[0][:417] + t[1][:605]
P = {p['page']: p for p in json.load(open(ROOT + 'analysis/textbook/pages.json'))}

lines = []  # (page, line)
for pg in range(12, 750):
    k = P[pg]['kind']
    if k in ('answers', 'worked-solutions', 'gateway'):
        continue
    for ln in G[pg - 1].split('\n'):
        lines.append((pg, ln))

RE_WE = re.compile(r'^\s*WORKED EXAMPLE (\d+)\.(\d+)\s*$')
RE_EX = re.compile(r'^\s*EXERCISE (\d+[A-Z])\s*$')
RE_MP = re.compile(r'^\s*Mixed practice (\d+)\s*$')
RE_REV = re.compile(r'^\s*CROSS-TOPIC REVIEW EXERCISE\s*$')
RE_PP = re.compile(r'^\s*AS PRACTICE PAPER (\d)\s*$')
RE_END = re.compile(r'^\s*(FOCUS ON|Checklist of learning|In this chapter you will learn|Focus on …\s*$|Section \d+:|Before you start|Mixed practice \d|WORKED EXAMPLE|EXERCISE \d|CROSS-TOPIC|AS PRACTICE PAPER|Section [AB]:)')
RE_Q = re.compile(r'^ {0,4}(\d{1,2})(?:\s{1,}(\S.*))?\s*$')
RE_PART = re.compile(r'^\s{1,14}([a-h])(?:\s+(i{1,3}|iv|v))?\s+(\S.*)?$')
RE_ROM = re.compile(r'^\s{2,18}(i{1,3}|iv|v|vi)\s+(\S.*)?$')
RE_COPY = re.compile(r'©\s*(OCR[^\[]*)')

units = []
DRG = {}
mode = None; cur = None; ctx = {}
last_ex = None

def close():
    global cur
    if cur:
        cur['text'] = re.sub(r'\s+', ' ', cur['text']).strip()
        if 'raw' in cur:
            st = []
            for l in cur['raw']:
                if not l.strip():
                    continue
                lead = len(l) - len(l.lstrip())
                if lead > 25 and st:
                    break
                if lead <= 25:
                    st.append(l.strip())
            cur['stmt'] = ' '.join(st)
            del cur['raw']
        units.append(cur)
    cur = None

def new(pg, source, label, qnum=None, part=None, text=''):
    global cur
    close()
    cur = dict(page=pg, chapter=P[pg]['chapter'], section=P[pg]['section'], source=source, label=label,
               qnum=qnum, part=part, text=text, ctx=ctx.get('stem', ''), exam_origin=None, group=ctx.get('group'))

i = 0
rev_n = 0
while i < len(lines):
    pg, ln = lines[i]
    m = RE_WE.match(ln)
    if m:
        if cur and cur['label'] == 'WE %s.%s' % m.groups():
            mode = 'we'; i += 1; continue
        mode = 'we'; ctx = {'group': 'WE %s.%s' % m.groups()}
        new(pg, 'worked-example', 'WE %s.%s' % m.groups()); i += 1; continue
    m = RE_EX.match(ln)
    if m:
        lab = m.group(1)
        if mode == 'ex' and last_ex == lab:
            i += 1; continue
        close(); mode = 'ex'; last_ex = lab; ctx = {'group': lab, 'prefix': lab}; i += 1; continue
    m = RE_MP.match(ln)
    if m:
        close(); mode = 'mp'; ctx = {'group': 'MP%s' % m.group(1), 'prefix': 'MP%s' % m.group(1)}; i += 1; continue
    if RE_REV.match(ln):
        close(); rev_n += 1; mode = 'rev'; ctx = {'group': 'R%d' % rev_n, 'prefix': 'R%d' % rev_n}; i += 1; continue
    m = RE_PP.match(ln)
    if m:
        close(); mode = 'pp'; ctx = {'group': 'PP%s' % m.group(1), 'prefix': 'PP%s' % m.group(1)}; i += 1; continue
    if mode in ('ex', 'mp', 'rev') and RE_END.match(ln) and not RE_COPY.search(ln):
        close(); mode = None; i += 1; continue
    if mode == 'we' and re.match(r'^\s*(FOCUS ON|Focus on|EXERCISE|Section \d+:|Checklist|Mixed practice)', ln):
        close(); mode = None; continue
    if mode is None:
        i += 1; continue
    mdr = re.search(r'In (this exercise|questions (\d+) to (\d+)), you must show detailed reasoning', ln)
    if mdr and mode in ('ex', 'mp', 'rev'):
        DRG[ctx['group']] = (int(mdr.group(2)), int(mdr.group(3))) if mdr.group(2) else (1, 99)
        i += 1; continue
    mc = RE_COPY.search(ln)
    if mc and mode in ('mp', 'rev', 'pp'):
        orig = re.sub(r'\s+', ' ', mc.group(1)).strip()
        if lines[i + 1][1].strip() and not RE_Q.match(lines[i + 1][1]) and re.match(r'^\s*\d{4}', lines[i + 1][1]):
            orig += ' ' + lines[i + 1][1].strip().split()[0]
        orig = '© ' + orig.rstrip(' ,')
        # attach to all units of this question number
        q = ctx.get('q')
        for u in units + ([cur] if cur else []):
            if u['group'] == ctx['group'] and u['qnum'] == q:
                u['exam_origin'] = orig
        i += 1; continue
    if mode == 'we':
        cur['text'] += ' ' + ln; cur.setdefault('raw', []).append(ln); i += 1; continue
    # question-mode
    if mode == 'rev' and re.match(r'^\s*\d\s*$', ln) and not ctx.get('q'):
        i += 1; continue  # review number line
    m = RE_Q.match(ln)
    if m and not re.match(r'^\s*\d+\s*(minutes|marks)', ln):
        q = int(m.group(1))
        prev = ctx.get('q') or 0
        if q == prev + 1 or (q == prev + 2 and re.match(r'[A-Z]', (m.group(2) or ''))):
            ctx['q'] = q; ctx['stem'] = ''
            rest = m.group(2) or ''
            mp = re.match(r'^([a-h])(?:\s+(i{1,3}|iv|v))?\s+(.*)$', rest)
            if mp:
                ctx['part'] = mp.group(1)
                lab = '%s Q%d(%s)' % (ctx['prefix'], q, mp.group(1)) + ('(%s)' % mp.group(2) if mp.group(2) else '')
                new(pg, {'ex': 'exercise', 'mp': 'mixed-practice', 'rev': 'review', 'pp': 'practice-paper'}[mode], lab, q, lab.split('Q')[1], mp.group(3))
            else:
                ctx['part'] = None
                new(pg, {'ex': 'exercise', 'mp': 'mixed-practice', 'rev': 'review', 'pp': 'practice-paper'}[mode], '%s Q%d' % (ctx['prefix'], q), q, None, rest)
            i += 1; continue
    m = RE_PART.match(ln)
    if m and ctx.get('q') and m.group(3) is not None or (m and ctx.get('q') and m.group(2)):
        pl = m.group(1)
        if cur and cur['part'] is None and cur['qnum'] == ctx['q']:
            ctx['stem'] = cur['text']; cur = None  # stem becomes context
        ctx['part'] = pl
        lab = '%s Q%d(%s)' % (ctx['prefix'], ctx['q'], pl) + ('(%s)' % m.group(2) if m.group(2) else '')
        new(pg, {'ex': 'exercise', 'mp': 'mixed-practice', 'rev': 'review', 'pp': 'practice-paper'}[mode], lab, ctx['q'], lab.split('Q')[1], m.group(3) or '')
        i += 1; continue
    m = RE_ROM.match(ln)
    if m and ctx.get('part') and cur and cur['qnum'] == ctx['q']:
        base = '%s Q%d(%s)' % (ctx['prefix'], ctx['q'], ctx['part'])
        if cur['label'] == base and len(cur['text'].strip()) < 3:
            pass
        elif cur['label'] == base:
            ctx['stem'] = (ctx.get('stem', '') + ' ' + cur['text']).strip(); cur = None
        lab = base + '(%s)' % m.group(1)
        new(pg, {'ex': 'exercise', 'mp': 'mixed-practice', 'rev': 'review', 'pp': 'practice-paper'}[mode], lab, ctx['q'], lab.split('Q')[1], m.group(2) or '')
        i += 1; continue
    if cur is not None:
        if re.search(r'\[\s*\d+\s*marks?\]', ln):
            cur['pp_marks'] = int(re.search(r'(\d+)', ln).group(1))
        cur['text'] += ' ' + ln
    i += 1
close()
for u in units:
    u['ctx'] = re.sub(r'\s+', ' ', u.get('ctx') or '').strip()
for u in units:
    r = DRG.get(u['group'])
    u['dr_group'] = bool(r and u['qnum'] and r[0] <= u['qnum'] <= r[1])
print('DR groups', DRG)
json.dump(units, open(OUT, 'w'), indent=0)
from collections import Counter
print(Counter(u['source'] for u in units))
