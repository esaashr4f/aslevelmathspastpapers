"""Topic pages for the full A level: every spec code sits on exactly one page. Writes spec/topics-h240.json."""
import json
def x(p, letters): return [p + c for c in letters]
T = [
# id, title, strand, codes, topics that must come first
('algebra','Indices, surds and algebra','Pure',x('1.02','abj'),[]),
('quadratics','Quadratics','Pure',x('1.02','def'),['algebra']),
('equations','Simultaneous equations and inequalities','Pure',x('1.02','cghi'),['quadratics']),
('graphs','Graphs and transformations','Pure',x('1.02','mnopqrwx'),['quadratics']),
('proof','Proof','Pure',x('1.01','abcd'),['algebra']),
('lines','Lines and circles','Pure',x('1.03','abcdef'),['quadratics']),
('functions','Functions','Pure',x('1.02','uvz'),['graphs']),
('modulus','The modulus function','Pure',x('1.02','lst'),['functions','equations']),
('fractions','Algebraic and partial fractions','Pure',x('1.02','ky'),['algebra']),
('trig','Triangles, trig graphs and equations','Pure',x('1.05','abcfjo'),['graphs']),
('radians','Radians and small angles','Pure',x('1.05','deg'),['trig']),
('trigid','Trig identities','Pure',x('1.05','hiklmnpq'),['radians','functions']),
('logs','Exponentials and logs','Pure',x('1.06','abcdefghi'),['graphs']),
('binomial','Binomial expansion','Pure',x('1.04','abcd'),['algebra','fractions']),
('sequences','Sequences and series','Pure',x('1.04','efghijk'),['logs']),
('diff','Differentiation','Pure',x('1.07','abcdegimno'),['lines','graphs']),
('diffrules','Differentiation rules','Pure',x('1.07','hjklqr'),['diff','radians','logs']),
('curves','Curves, convexity and inflection','Pure',x('1.07','fp'),['diffrules']),
('int','Integration','Pure',x('1.08','abdefg'),['diff']),
('parametric','Parametric and implicit curves','Pure',x('1.03','gh')+x('1.07','s'),['diffrules','trigid','int']),
('intmethods','Integration methods','Pure',x('1.08','chij'),['int','diffrules','fractions','trigid']),
('de','Differential equations','Pure',x('1.07','t')+x('1.08','kl'),['intmethods']),
('numerical','Numerical methods','Pure',x('1.09','abcdefg'),['diffrules','int']),
('vectors','Vectors','Pure',x('1.10','abcdefgh'),['lines','trig']),
('sampling','Sampling','Statistics',x('2.01','abcd'),[]),
('data','Data and the large data set','Statistics',x('2.02','abcdefghij'),['sampling']),
('probability','Probability','Statistics',x('2.03','abcde'),[]),
('binomdist','The binomial distribution','Statistics',x('2.04','abc'),['probability','binomial']),
('normal','The normal distribution','Statistics',x('2.04','defgh'),['binomdist','data']),
('hyp','Hypothesis tests','Statistics',x('2.05','abcdefg'),['normal']),
('kinematics','Motion in a straight line','Mechanics',x('3.01','ab')+x('3.02','abcdf'),['int']),
('motion2d','Motion in two dimensions','Mechanics',x('3.02','eghi'),['kinematics','vectors','parametric']),
('forces','Forces and Newton’s laws','Mechanics',x('3.03','abcdfghijknr'),['kinematics']),
('slopes','Resolving forces, slopes and friction','Mechanics',x('3.03','elmopqstuv'),['forces','trig','vectors']),
('moments','Moments','Mechanics',x('3.01','c')+x('3.04','abc'),['forces']),
]
O = {o['code']: o for o in json.load(open('spec/outcomes-h240.json'))['outcomes']}
used = [c for t in T for c in t[3]]
assert sorted(used) == sorted(O), (set(O) ^ set(used), len(used))
seen = set(); out = []
for i, t, s, c, n in T:
    assert set(n) <= seen, (i, set(n) - seen); seen.add(i)
    new = [k for k in c if O[k]['stage'] == 2]
    out.append(dict(id=i, title=t, strand=s, codes=c, needs=n, new=new))
json.dump(out, open('spec/topics-h240.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'pages;', sum(not t['new'] for t in out), 'all AS,', sum(len(t['new']) == len(t['codes']) for t in out), 'all new')
