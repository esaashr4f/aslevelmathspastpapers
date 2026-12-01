import json,sys
sys.path.insert(0,'/tmp/claude-0/-home-user-aslevelmathspastpapers/06528482-8a85-5c0f-b779-02ca85e5f239/scratchpad/tb-know/build')
from k import K, R
from s import S
from g import G
ROOT='/home/user/aslevelmathspastpapers/'
pages={r['page']:r for r in json.load(open(ROOT+'analysis/textbook/pages.json'))}
def words(ps): return sum(pages[p]['words'] for p in ps)

NE = [
 ("Systematic, quota and cluster sampling (definitions, worked examples, pros/cons table)", R(556,559),
  "No part of the 19 papers asks about these three methods (statements samp-systematic, samp-quota, samp-cluster have no mark-scheme references); only simple random, opportunity and stratified sampling are examined. Spec 2.01c-d makes them fair game, so a light read is enough."),
 ("Cumulative frequency graphs and percentiles", R(481,483),
  "Never used in any paper (no cumulative-frequency or percentile part); medians and quartiles are examined from lists, tables, box plots and stem-and-leaf instead."),
 ("Stem-and-leaf diagrams (incl. back-to-back)", R(484,485),
  "Not used in any of the 19 papers."),
 ("Census as an alternative to sampling", [553],
  "Census definition and its drawbacks never asked (samp-census has no references); the only census context is the LDS itself."),
 ("Acceptance region and the probability of incorrectly rejecting H0 (actual significance level)", R(572,576),
  "Critical regions appear once (nov2021 12(c)); the 'probability of incorrectly rejecting H0' and acceptance region were never asked (hyp-significance-level has no references)."),
 ("Using the binomial expansion to approximate a number (e.g. 1.02^8)", R(249,253),
  "Gap-024 never seen: exams ask for terms/coefficients, not numerical approximations."),
 ("Half-life and doubling time", [235,263],
  "Gap-043 never seen in the papers; exponential models are examined through initial value, rate and threshold times."),
 ("Deriving the constant-acceleration formulae", R(634,639),
  "Gap-100 never seen: papers use the suvat formulae but never ask for a derivation."),
 ("Unit vectors", R(340,342),
  "Gap-057 never seen; vectors are examined through magnitude, direction, position vectors and collinearity."),
 ("Bearings in triangle problems", [325,326,333,932,933],
  "Gap-031 never seen in the papers."),
]

ENB = [
 ("Venn diagrams (incl. three sets) and conditional probability 'given that'",
  [(1,"jun2019","12"),(1,"jun2023","9(a)"),(1,"jun2023","9(b)"),(1,"jun2024","10(b)"),(1,"nov2021","10(b)(ii)")],
  "Spec 2.03b lists Venn diagrams, but the book deliberately leaves Venn diagrams and conditional probability to Student Book 2 (p526, p529). The student needs P(A|B) = n(A∩B)/n(B) from tables and Venn diagrams and filling a three-set Venn diagram, all of which must come from outside the book."),
 ("Tree diagrams and two selections without replacement",
  [(1,"jun2023","9(b)"),(1,"jun2024","10(c)"),(1,"jun2019","12")],
  "Ch17 only mentions trees (p528, p541) and defers them to Book 2; the Gateway W page is the only practice. Exams repeatedly ask for two people chosen without replacement from a sub-group."),
 ("Data types (categorical vs numerical) and why a histogram cannot be drawn",
  [(1,"jun2019","8(b)"),(1,"jun2023","10(d)")],
  "The words categorical/qualitative never appear; the LDS guide's reason ('histograms are for grouped continuous data') is the wording the scheme refuses."),
 ("Area of a sector and segment in degrees",
  [(2,"nov2020","1(b)")],
  "AS uses degrees, but sector area (θ/360)πr² and segment = sector − ½r² sin θ are not taught or revised anywhere (not in Gateway R)."),
 ("Trigonometric inequalities solved from a graph",
  [(2,"jun2019","6(b)")],
  "Ch10 never solves an inequality in sin/cos/tan; only equations."),
 ("Radar diagrams",
  [(1,"jun2018","13(i)"),(1,"jun2018","13(ii)")],
  "No radar (spider) diagram anywhere in the book; spec 2.02a allows 'other diagrams'."),
 ("Discrete uniform distribution and symmetry arguments",
  [(1,"nov2021","13(b)"),(1,"jun2024","11(b)")],
  "Ch17 never names the discrete uniform distribution; the only 'uniform' material is a continuous simulation in Focus on Modelling 3. No reasoning about spread from a distribution's shape."),
 ("LDS-specific knowledge: cohort reasoning, LA types, university towns, projections",
  [(1,"nov2021","11(a)"),(1,"nov2021","11(c)(i)"),(1,"jun2022","10(c)"),(1,"jun2022","10(a)"),(1,"jun2026","12(c)")],
  "The LDS guide has no LA type codes (E06-E09), no list of typical values or university/retirement areas, and only a passing remark on following an age group across censuses."),
 ("Command words and exam conventions (determine, hence, exact, 3 s.f.)",
  [(1,"jun2024","1"),(2,"specimen","8")],
  "The book explains 'detailed reasoning' but never the other command words or default accuracy; these are learned only from exercises."),
]

BS = [
 ("Radians in an optimisation exercise", [427], "Ex 14C Q14 gives a sector angle in radians: radian measure is A Level only (H230 uses degrees)."),
 ("Hypothesis tests of a correlation coefficient", [1324,1325,1333,1334], "LDS guide Q29e, Q30b/e/g test r for significance (A Level H240 2.10); also assumes bivariate normality."),
 ("Hypothesis test for a population mean", [1328,1335], "LDS guide Q34 tests a mean age using a normal model: A Level / Student Book 2."),
 ("Numerical correlation coefficient r (PMCC) and its interpretation", R(505,511), "AS only needs informal interpretation of correlation; values of r and Spearman/Kendall (Explore) are beyond H230 but harmless."),
 ("Air resistance proportional to v or v², with given solution formulae", R(740,741), "Focus on Modelling 4 uses resistance models and verifies solutions of a differential equation: beyond AS mechanics."),
 ("Modulus function and the triangle inequality", [32], "Ex 1E Q10 uses |x| (A Level, Student Book 2)."),
 ("Continuous uniform distribution and simulation", R(584,585), "Focus on Modelling 3: continuous distributions and simulation are A Level / Further Maths ideas."),
 ("Logistic growth model", [230,260], "Ch8 exercise and Focus on Modelling 1 introduce the logistic function: beyond the AS exponential-model content."),
 ("Explore boxes: unbiased variance estimates, Type I/II errors", [554,574], "Pointers to Further Maths Statistics and A Level ideas; not needed for H230."),
]

ERR = [
 (566, "Key point 18.11 writes the alternative hypotheses as p < α, p > α and p ≠ α.", "α is the conventional symbol for the significance level, but here it stands for the hypothesised proportion. This invites the error the mark schemes penalise (confusing the significance level with the value of p in H0).", "misleading"),
 (576, "Chapter 18 checklist: cluster sampling selects some clusters and then takes a simple random sample from each cluster.", "Contradicts Key point 18.6 (p558), where clusters are chosen at random and then studied, and omits that the clusters themselves are chosen randomly. Two different definitions in one chapter.", "misleading"),
 (576, "Chapter 18 checklist: the two possible conclusions are 'insufficient/sufficient evidence that the value of the population parameter has changed'.", "After a one-tailed H1 the conclusion must be directional ('has increased'); 'has changed' is a wording the OCR schemes refuse. The worked examples are correct; the checklist summary is not safe to copy.", "misleading"),
 (565, "Advice to conclude 'there is sufficient evidence that the new drug is less effective' rather than 'that the proportion is less than 78%'.", "OCR schemes want the conclusion stated about the proportion/probability in context; dropping the parameter loses the mark in several schemes.", "misleading"),
 (1311, "The LDS is described as covering local authorities across England.", "The OCR H230 large data set covers local authorities in England and Wales (the guide itself later refers to England and Wales).", "misleading"),
]

LDS = ("The 25-page guide (p1311-1335) is a set of open investigation questions with brief answers, built on the correct OCR census LDS (travel to work and age structure, 2001/2011). "
 "It prepares well for several exam habits: comparing proportions rather than raw numbers when LAs differ in size (Q11, Q17, Q20, Q24; exam nov2020 9(c), jun2023 12(c), jun2025 10), treating London and the City of London as atypical (Q17, Q26, Q30, Q31; specimen 11 subgroups), cleaning data with the Isles of Scilly '-' value (Q28), outliers in LA data, the 'longest part of the journey' and 'work from home' definitions (Q27), people counted where they live rather than work (answers 6b, 7; exam nov2020 9(a), jun2025 10(d)), the car-occupancy/passenger reasoning behind specimen 13(a), and the 2009 County Durham merger (Q25c). "
 "Gaps against the 46 LDS-flagged exam parts: (1) almost no cohort reasoning, i.e. following the same people ten years on and assuming little migration, which drives nov2021 11(a), jun2022 10(c)-(d), jun2024 12(d) and jun2026 12(b)-(d); (2) no LA type codes (E06-E09) or typical values (national travel shares, university towns, retirement areas) needed for jun2022 10(a), nov2021 11(c) and jun2019 10; (3) no radar diagrams (jun2018 13) and no explanation that method-of-travel data are categorical (jun2019 8(b)); (4) no planning-style 'number matters for demand' questions (jun2024 12, jun2025 10(b), jun2026 12). "
 "Several questions are beyond AS (significance tests for correlation, Q29-30; a normal test for a mean, Q34) and many need spreadsheet work rather than exam-style reasoning without the data. The exam gives extracts and asks for short contextual judgements; the guide practises calculation and exploration more than those one-mark explanations. Overall: good familiarity with the data's structure, weak on the reasoning patterns the papers actually reward.")

k=json.load(open(ROOT+'data/knowledge.json'))['items']; s=json.load(open(ROOT+'data/statements.json'))['items']; g=json.load(open(ROOT+'data/gaps.json'))
kid=[x['id'] for x in k]; sid=[x['id'] for x in s]; gid=[x['id'] for x in g]
Kd={x[0]:x for x in K}; Sd={x[0]:x for x in S}
assert set(Kd)==set(kid), (set(kid)-set(Kd), set(Kd)-set(kid))
assert set(Sd)==set(sid), (set(sid)-set(Sd), set(Sd)-set(sid))
assert set(G)==set(gid), (set(gid)-set(G), set(G)-set(gid))
out={
 "knowledge":[{"id":i,"coverage":Kd[i][1],"pages":sorted(set(Kd[i][2])),"note":Kd[i][3]} for i in kid],
 "statements":[{"id":i,"book_wording":Sd[i][1],"verdict":Sd[i][2],"why":Sd[i][3]} for i in sid],
 "gaps":[{"id":i,"coverage":G[i][0],"pages":sorted(set(G[i][1]))} for i in gid],
 "not_examined":[{"topic":t,"pages":ps,"words":words(ps),"note":n} for t,ps,n in NE],
 "exam_not_in_book":[{"topic":t,"evidence":[{"paper":a,"slug":b,"q":c} for a,b,c in ev],"note":n} for t,ev,n in ENB],
 "beyond_spec":[{"topic":t,"pages":ps,"note":n} for t,ps,n in BS],
 "errors":[{"page":p,"claim":c,"problem":pr,"severity":sv} for p,c,pr,sv in ERR],
 "lds_guide":LDS,
}
# validate
for sec in ('knowledge','gaps'):
    for e in out[sec]:
        assert e['coverage'] in ('full','partial','absent')
        assert all(1<=p<=1338 for p in e['pages'])
        if e['coverage']!='absent': assert e['pages'], e
for e in out['statements']: assert e['verdict'] in ('safe','risky','absent')
import glob
parts=set()
for f in glob.glob(ROOT+'analysis/p[12]-*.json'):
    p=json.load(open(f))
    for x in p['parts']: parts.add((p['paper'],p['slug'],x['q']))
for e in out['exam_not_in_book']:
    for ev in e['evidence']: assert (ev['paper'],ev['slug'],ev['q']) in parts, ev
json.dump(out,open(ROOT+'analysis/textbook/coverage.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print('knowledge',Counter(e['coverage'] for e in out['knowledge']))
print('statements',Counter(e['verdict'] for e in out['statements']))
print('gaps',Counter(e['coverage'] for e in out['gaps']))
print([e['id'] for e in out['statements'] if e['verdict']!='safe'])
