import json, re, sys, importlib.util, glob
SP = '/tmp/claude-0/-home-user-aslevelmathspastpapers/06528482-8a85-5c0f-b779-02ca85e5f239/scratchpad/'
sk = {s['id']: s for s in json.load(open('/home/user/aslevelmathspastpapers/data/skills.json'))['skills']}
ALL = {}
for f in sorted(glob.glob(SP + 'pp_*.py')):
    spec = importlib.util.spec_from_file_location('m', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k in m.D:
        assert k not in ALL, k
    ALL.update(m.D)
BAN = re.compile(r"\b(simply|obviously|clearly|trivially|just|i\.e\.|e\.g\.|iff|wlog|cf\.|imagine|think of)\b", re.I)
IDS = re.compile(r"\b([SNRTVF]-[A-Za-z]+[-A-Za-z0-9]*)\b")
probs = 0
for k, v in ALL.items():
    s = sk[k]
    if len(v['working']) != len(s['working']): print(k, 'working count', len(v['working']), len(s['working'])); probs += 1
    if len(v['example_why']) != len(s['example']['lines']): print(k, 'example count'); probs += 1
    texts = [v['plain'], v['why_works'], v['when']] + v['working'] + v['example_why']
    for t in texts:
        if BAN.search(t): print(k, 'BAN', BAN.search(t).group(0), '|', t[:60]); probs += 1
        if IDS.search(t): print(k, 'ID', IDS.search(t).group(0)); probs += 1
        for sent in re.split(r'(?<=[.!?])\s+', t):
            n = len(sent.split())
            if n > 30: print(k, 'LONG', n, sent); probs += 1
areas = sys.argv[1:] or ['ALG', 'PROOF', 'COORD', 'TRIG', 'EXPLOG', 'CAL']
missing = [i for i, s in sk.items() if s['area'] in areas and i not in ALL]
print(len(ALL), 'written; missing', len(missing), missing[:200] if len(missing) < 60 else '', 'problems', probs)
if '--out' in sys.argv or True:
    json.dump(ALL, open(SP + 'pure_all.json', 'w'), ensure_ascii=False, indent=1)
