import sys,re
from tb import pages
terms=sys.argv[1:]
for t in terms:
    pat=re.compile(t,re.I)
    ps=[p for p in range(1,1339) if pat.search(pages.get(p,'').replace('\n',' '))]
    ch=[p for p in ps if 12<=p<=745]; oth=[p for p in ps if p>745]
    print(f'{t!r}: ch={ch[:40]} other={oth[:15]}{"..." if len(oth)>15 else ""}')
