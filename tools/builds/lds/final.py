from helpers import *
import json
G=json.load(open('part1.json')); F=json.load(open('facts.json'))
DR='Driving a car or van'; HOME='Work mainly at or from home'; CYC='Bicycle'; BUS='Bus, minibus or coach'
L=[n for n in NAMES if region(n)=='London']; NL=[n for n in NAMES if region(n)!='London']
F['ten_key_facts']=[
 f"348 LAs in 10 regions; codes E06 (56), E07 (201), E08 (36), E09 (33), W06 (22). Travel data = people in employment aged 16 to 74; age data = all usual residents.",
 f"Just over half of workers drive ({r1(gtp(NAMES,DR,2011))}% in 2011, {r1(gtp(NAMES,DR,2001))}% in 2001); the share fell slightly but the number rose because employment grew {r1(100*(sum(T[2011][n][TOT] for n in NAMES)/sum(T[2001][n][TOT] for n in NAMES)-1))}%.",
 f"London is the outlier: {r1(gtp(L,DR,2011))}% drive and {r1(gtp(L,PT,2011))}% use public transport, vs {r1(gtp(NL,DR,2011))}% and {r1(gtp(NL,PT,2011))}% elsewhere; London driving fell {r1(gtp(L,DR,2001)-gtp(L,DR,2011))} points 2001→2011.",
 f"Home working is the second-biggest category ({r1(gtp(NAMES,HOME,2011))}%), highest in rural areas (West Somerset {r1(tp('West Somerset',HOME,2011))}%, Powys {r1(tp('Powys',HOME,2011))}%) and rose in 320 of 348 LAs.",
 f"Cycling is tiny nationally ({r1(gtp(NAMES,CYC,2011))}%) but huge in Cambridge ({r1(tp('Cambridge',CYC,2011))}%) and Oxford ({r1(tp('Oxford',CYC,2011))}%); it rose most in inner London (Hackney {r1(tp('Hackney',CYC,2001))}% → {r1(tp('Hackney',CYC,2011))}%).",
 f"Metropolitan boroughs have the most bus use outside London ({r1(gtp([n for n in NAMES if code(n)[:3]=='E08'],BUS,2011))}%) but bus share fell and driving rose there 2001→2011; Wales has the highest driving share ({r1(gtp([n for n in NAMES if region(n)=='Wales'],DR,2011))}%).",
 f"The population aged: 65+ {r1(gap(NAMES,O65,2001))}% → {r1(gap(NAMES,O65,2011))}%, under-16 {r1(gap(NAMES,U16,2001))}% → {r1(gap(NAMES,U16,2011))}%; 60 to 64 jumped (baby boomers).",
 f"Oldest LAs: West Somerset and North Norfolk (median 51), Christchurch ({r1(ap('Christchurch',O65,2011))}% aged 65+). Youngest: Tower Hamlets, Newham, Manchester, Oxford (median 29).",
 f"University towns stand out by 18 to 24 share (Oxford {r1(ap('Oxford',['Age 18 to 19','Age 20 to 24'],2011))}%, Cambridge {r1(ap('Cambridge',['Age 18 to 19','Age 20 to 24'],2011))}%) and cohort gains (Cambridge's 18 to 19s in 2011 = {r2(ac('Cambridge','Age 18 to 19',2011)/ac('Cambridge','Age 8 to 9',2001))} × its 8 to 9s in 2001).",
 f"Tiny LAs distort rankings: Isles of Scilly ({c(A[2011]['Isles of Scilly']['All usual residents'])} residents) and City of London ({c(A[2011]['City of London']['All usual residents'])}); the Isles of Scilly '-' is the only non-numeric cell."]
G['facts']=F
G['question_patterns']=json.load(open('patterns.json'))
G['question_patterns_summary']={p['id']:p['count'] for p in G['question_patterns']}
G['answer_rules']=json.load(open('rules.json'))
G['practice']=json.load(open('practice.json'))
G['checklist']={
 "know_the_data":[
  "Two topics (travel to work, age structure) × two censuses (2001, 2011) = four sheets, plus the Information sheet.",
  "348 LAs, 10 regions. Codes: E06 English unitary, E07 non-metropolitan district, E08 metropolitan borough, E09 London borough, W06 Welsh unitary.",
  "Method of travel = longest part, by distance, of the usual journey to work; only people in employment (aged 16 to 74).",
  "Age = age at last birthday; 'a to b' has width b − a + 1; classes are unequal; '90 and over' is open (110 in 2001, 115 in 2011).",
  "Mean and median age only in 2011. 'Not in employment' only in 2011. Taxi column in a different place in 2001. Isles of Scilly '-'.",
  "2009 unitary authorities (Cornwall, Wiltshire, County Durham, Northumberland, Shropshire, Cheshire East, Cheshire West and Chester, Bedford, Central Bedfordshire): 2001 data merged."],
 "know_the_numbers_roughly":[
  "Drive ≈ 55%; home ≈ 10%; walk ≈ 10%; bus ≈ 7%; train ≈ 5%; passenger ≈ 5%; UMLRT ≈ 4% (about 88% of UMLRT users live in London); bicycle ≈ 3%.",
  "London: about a quarter drive, about half use public transport.",
  "65+ ≈ 16%, under-16 ≈ 19%; median ages range from 29 to 51."],
 "know_the_places":[
  "Inner London (Tower Hamlets, Newham, Hackney): young, fast-growing, little driving.",
  "Outer London and commuter belt (Bromley, Lewisham, Surrey districts): trains.",
  "Metro areas (Tyne and Wear, Greater Manchester, Nottingham tram): UMLRT outside London; metropolitan boroughs: buses.",
  "University towns (Oxford, Cambridge, Nottingham, Exeter): 18 to 24s, cycling and walking.",
  "Retirement coast (Christchurch, Rother, West Somerset, North Norfolk, East Devon): oldest.",
  "Rural (Powys, Eden, West Somerset): highest home working, very little public transport, and most people drive. Welsh valleys: driving rising, little cycling.",
  "Tiny outliers: Isles of Scilly, City of London."],
 "in_the_exam":[
  "Different sizes? Use proportions. Demand or capacity? Use numbers.",
  "Quote values; compare both places; compare a change with the change in the total.",
  "Give a reason about the kind of place and its people.",
  "Decide clearly (agree/disagree, name the LA). Use 'suggests', 'likely'.",
  "Ages shift +10 years between censuses; age bands contain different people each time.",
  "Usual assumption: little migration in or out (and similar death rates).",
  "Categorical data → bar or pie chart, never a histogram. Frequency density = frequency ÷ true width.",
  "Read how the data were chosen; don't treat a selection as a random sample.",
  "One clear point per mark; no extra answers."]}
G['meta']={"sources":["resources/large-data-set-h230-h240.xlsx (all numbers computed with Python/openpyxl)","resources/notes-on-the-large-data-set.docx (text/lds-notes.txt)","text/spec.txt section 2b","analysis/p1-*.json parts with lds: true (46 parts)","text/p1-*-qp.txt, text/p1-*-ms.txt, analysis/examiners/p1-*.json"],
 "rounding":"Percentages to 1 decimal place (2 where differences are small); 'pp' = percentage points; travel percentages use people in employment as the denominator; age percentages use all usual residents.",
 "ref_format":"{paper, slug, q} matching analysis/p1-{slug}.json part ids","note":"Paraphrased; nothing copied from the textbook."}
order=['meta','start_here','glossary','what_it_is','structure','quirks','facts','question_patterns','question_patterns_summary','answer_rules','practice','checklist']
out={k:G[k] for k in order}
json.dump(out,open('/home/user/aslevelmathspastpapers/data/lds-guide.json','w'),ensure_ascii=False,indent=1)
# validate refs
import glob
V=set()
for f in glob.glob('/home/user/aslevelmathspastpapers/analysis/p1-*.json'):
    d=json.load(open(f)); V|={(d['slug'],p['q']) for p in d['parts']}
def walk(o):
    if isinstance(o,dict):
        if set(o)=={'paper','slug','q'}: assert (o['slug'],o['q']) in V,o
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
d=json.load(open('/home/user/aslevelmathspastpapers/data/lds-guide.json')); walk(d)
print('valid', {k:(len(v) if isinstance(v,(list,dict)) else '') for k,v in d.items()})
print('\n'.join(F['ten_key_facts']))
