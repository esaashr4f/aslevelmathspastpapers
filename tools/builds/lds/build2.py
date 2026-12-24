from helpers import *
DR='Driving a car or van'; BUS='Bus, minibus or coach'; HOME='Work mainly at or from home'; CYC='Bicycle'; FOOT='On foot'; PAS='Passenger in a car or van'; TR='Train'
nat=lambda m,y: gtp(NAMES,m,y)
F={}
F['national_travel']={"note":"Percentage of all people in employment in England and Wales using each method; change in percentage points.",
 "methods":[{"method":m,"pct_2011":r2(nat(m,2011)),"pct_2001":r2(nat(m,2001)),"change_pp":r2(nat(m,2011)-nat(m,2001)),"number_2011":sum(tc(n,m,2011) for n in NAMES),"number_2001":sum(tc(n,m,2001) for n in NAMES)} for m in METHODS],
 "public_transport_combined":{"definition":"UMLRT + train + bus","pct_2011":r1(nat(PT,2011)),"pct_2001":r1(nat(PT,2001))},
 "headlines":[
  f"Just over half of workers drive: {r1(nat(DR,2011))}% in 2011, down slightly from {r1(nat(DR,2001))}% in 2001 (but the number of drivers still rose, from {c(sum(tc(n,DR,2001) for n in NAMES))} to {c(sum(tc(n,DR,2011) for n in NAMES))}).",
  f"Working mainly at or from home is the second-largest category: {r1(nat(HOME,2011))}% (up from {r1(nat(HOME,2001))}%). It rose in {sum(1 for n in NAMES if tp(n,HOME,2011)>tp(n,HOME,2001))} of the 348 LAs.",
  f"On foot {r1(nat(FOOT,2011))}%, bus {r1(nat(BUS,2011))}%, train {r1(nat(TR,2011))}%, car passenger {r1(nat(PAS,2011))}%, UMLRT {r1(nat(U,2011))}%, bicycle {r1(nat(CYC,2011))}%.",
  f"Biggest falls: car passenger ({r1(nat(PAS,2001))}% → {r1(nat(PAS,2011))}%), driving, motorcycle ({r1(nat('Motorcycle, scooter or moped',2001))}% → {r1(nat('Motorcycle, scooter or moped',2011))}%). Biggest rises: home working, train ({r1(nat(TR,2001))}% → {r1(nat(TR,2011))}%), UMLRT ({r1(nat(U,2001))}% → {r1(nat(U,2011))}%).",
  f"Bicycle share hardly changed nationally ({r2(nat(CYC,2001))}% → {r2(nat(CYC,2011))}%), but it rose strongly in inner London (Hackney +7.6 points) and fell in several flat eastern towns such as Boston and Hull."]}
keys=[(DR,'driving'),(PAS,'passenger'),(PT,'public_transport'),(U,'umlrt'),(TR,'train'),(BUS,'bus'),(CYC,'bicycle'),(FOOT,'on_foot'),(HOME,'home')]
regs=sorted(set(region(n) for n in NAMES))
F['regions_travel']=[{"region":g,**{k+'_2011':r1(gtp([n for n in NAMES if region(n)==g],m,2011)) for m,k in keys},**{k+'_2001':r1(gtp([n for n in NAMES if region(n)==g],m,2001)) for m,k in keys}} for g in regs]
F['types_travel']=[{"code":t,**{k+'_2011':r1(gtp([n for n in NAMES if code(n)[:3]==t],m,2011)) for m,k in keys},**{k+'_2001':r1(gtp([n for n in NAMES if code(n)[:3]==t],m,2001)) for m,k in keys}} for t in ('E06','E07','E08','E09','W06')]
L=[n for n in NAMES if region(n)=='London']; NL=[n for n in NAMES if region(n)!='London']; W=[n for n in NAMES if region(n)=='Wales']
E08=[n for n in NAMES if code(n)[:3]=='E08']; E07=[n for n in NAMES if code(n)[:3]=='E07']
F['regional_patterns']=[
 f"London is completely different from everywhere else: only {r1(gtp(L,DR,2011))}% drive (rest of England and Wales {r1(gtp(NL,DR,2011))}%), while {r1(gtp(L,PT,2011))}% use public transport ({r1(gtp(L,U,2011))}% UMLRT, {r1(gtp(L,TR,2011))}% train, {r1(gtp(L,BUS,2011))}% bus) against {r1(gtp(NL,PT,2011))}% elsewhere.",
 f"London moved further away from cars between 2001 and 2011: driving fell from {r1(gtp(L,DR,2001))}% to {r1(gtp(L,DR,2011))}%, public transport rose from {r1(gtp(L,PT,2001))}% to {r1(gtp(L,PT,2011))}%, and cycling rose from {r1(gtp(L,CYC,2001))}% to {r1(gtp(L,CYC,2011))}%. Outside London, driving went slightly up ({r1(gtp(NL,DR,2001))}% → {r1(gtp(NL,DR,2011))}%).",
 f"Metropolitan boroughs (E08) have the most bus use outside London ({r1(gtp(E08,BUS,2011))}% vs {r1(gtp(E07,BUS,2011))}% in non-metropolitan districts) and the least home working ({r1(gtp(E08,HOME,2011))}% vs {r1(gtp(E07,HOME,2011))}%). Bus share fell in E08 areas ({r1(gtp(E08,BUS,2001))}% → {r1(gtp(E08,BUS,2011))}%) while driving rose ({r1(gtp(E08,DR,2001))}% → {r1(gtp(E08,DR,2011))}%).",
 f"UMLRT outside London is only significant where there is a metro or tram: Tyne and Wear Metro (South Tyneside {r1(tp('South Tyneside',U,2011))}%, North Tyneside {r1(tp('North Tyneside',U,2011))}%, Newcastle {r1(tp('Newcastle upon Tyne',U,2011))}%), Manchester Metrolink (Trafford {r1(tp('Trafford',U,2011))}%, Bury {r1(tp('Bury',U,2011))}%), Nottingham tram (opened 2004: {c(tc('Nottingham',U,2001))} → {c(tc('Nottingham',U,2011))} users), and LAs on the edge of London served by the Underground (Epping Forest {r1(tp('Epping Forest',U,2011))}%, Three Rivers {r1(tp('Three Rivers',U,2011))}%).",
 f"Train commuting is highest in outer London and the commuter belt around it: Bromley {r1(tp('Bromley',TR,2011))}%, Lewisham {r1(tp('Lewisham',TR,2011))}%; in the South East and East of England regions train is {r1(gtp([n for n in NAMES if region(n)=='South East'],TR,2011))}% and {r1(gtp([n for n in NAMES if region(n)=='East of England'],TR,2011))}%, against {r1(gtp([n for n in NAMES if region(n)=='North East'],TR,2011))}% in the North East.",
 f"Wales has the highest driving share of any region ({r1(gtp(W,DR,2011))}%, up from {r1(gtp(W,DR,2001))}%), low public transport ({r1(gtp(W,PT,2011))}%) and the lowest cycling ({r1(gtp(W,CYC,2011))}%). The former mining valleys had the biggest rises in driving anywhere (Blaenau Gwent +{r1(tp('Blaenau Gwent',DR,2011)-tp('Blaenau Gwent',DR,2001))} points). Car passenger share in Wales fell from {r1(gtp(W,PAS,2001))}% to {r1(gtp(W,PAS,2011))}%.",
 f"The South West has the most walking ({r1(gtp([n for n in NAMES if region(n)=='South West'],FOOT,2011))}%) and the most home working ({r1(gtp([n for n in NAMES if region(n)=='South West'],HOME,2011))}%) of any region; rural areas with farms and self-employment have high home working.",
 f"The North East had the biggest fall in bus share ({r1(gtp([n for n in NAMES if region(n)=='North East'],BUS,2001))}% → {r1(gtp([n for n in NAMES if region(n)=='North East'],BUS,2011))}%) and a big rise in driving ({r1(gtp([n for n in NAMES if region(n)=='North East'],DR,2001))}% → {r1(gtp([n for n in NAMES if region(n)=='North East'],DR,2011))}%), the pattern tested in jun2022 Q10."
]
def ex(m,k=5,names=None):
    names=names or NAMES
    return {"highest":top(lambda n:tp(n,m,2011),k,True,names),"lowest":top(lambda n:tp(n,m,2011),k,False,names)}
F['travel_extremes_2011_percent']={"note":"Percent of people in employment, 2011. Tiny LAs (Isles of Scilly, City of London) often appear at the extremes.",
 "driving":ex(DR),"public_transport":ex(PT),"umlrt_highest_outside_london":top(lambda n:tp(n,U,2011),5,True,NL),"train":ex(TR),"bus":ex(BUS),"bus_highest_outside_london":top(lambda n:tp(n,BUS,2011),5,True,NL),"bicycle":ex(CYC),"on_foot":ex(FOOT),"home":ex(HOME),"passenger":ex(PAS)}
def chg(m,n): return tp(n,m,2011)-tp(n,m,2001)
F['travel_changes_2001_2011_pp']={"note":"Change in percentage points, 2001 to 2011.",
 **{lab:{"biggest_rises":top(lambda n,m=m:chg(m,n),5,True),"biggest_falls":top(lambda n,m=m:chg(m,n),5,False),"las_with_rise":sum(1 for n in NAMES if chg(m,n)>0)} for m,lab in [(DR,'driving'),(CYC,'bicycle'),(FOOT,'on_foot'),(HOME,'home'),(TR,'train'),(U,'umlrt'),(BUS,'bus')]},
 "comment":"Driving fell most in London boroughs and in Brighton and Hove; it rose most in the Welsh valleys and northern industrial towns. Train rose most in the Surrey/Hertfordshire commuter belt (several of the LAs in nov2020 Q9). UMLRT rose most in east London, probably reflecting new rail links there."}
# ages
P_='All usual residents'
pop11=sum(A[2011][n][P_] for n in NAMES); pop01=sum(A[2001][n][P_] for n in NAMES)
F['national_age']={"classes":[{"class":a.replace('Age ',''),"pct_2011":r2(gap(NAMES,a,2011)),"pct_2001":r2(gap(NAMES,a,2001)),"number_2011":ac_tot if False else sum(ac(n,a,2011) for n in NAMES),"number_2001":sum(ac(n,a,2001) for n in NAMES)} for a in AGES],
 "under_16_pct":{"2011":r1(gap(NAMES,U16,2011)),"2001":r1(gap(NAMES,U16,2001))},
 "aged_65_plus_pct":{"2011":r1(gap(NAMES,O65,2011)),"2001":r1(gap(NAMES,O65,2001))},
 "aged_85_plus_pct":{"2011":r2(gap(NAMES,O85,2011)),"2001":r2(gap(NAMES,O85,2001))},
 "residents":{"2011":pop11,"2001":pop01,"growth_pct":r1(100*(pop11/pop01-1))},
 "headlines":[
  f"The population is ageing: 65+ rose from {r1(gap(NAMES,O65,2001))}% to {r1(gap(NAMES,O65,2011))}% and under-16s fell from {r1(gap(NAMES,U16,2001))}% to {r1(gap(NAMES,U16,2011))}%. The 65+ share rose in {sum(1 for n in NAMES if ap(n,O65,2011)>ap(n,O65,2001))} LAs; the under-16 share fell in {sum(1 for n in NAMES if ap(n,U16,2011)<ap(n,U16,2001))}.",
  f"LAs with more 65+ than under-16s: {sum(1 for n in NAMES if ap(n,O65,2001)>ap(n,U16,2001))} in 2001, {sum(1 for n in NAMES if ap(n,O65,2011)>ap(n,U16,2011))} in 2011.",
  f"Age 60 to 64 jumped from {r1(gap(NAMES,'Age 60 to 64',2001))}% to {r1(gap(NAMES,'Age 60 to 64',2011))}%: the post-war 'baby boom' (born around 1946 to 1951) moved into this class.",
  f"Age 0 to 4 rose ({r2(gap(NAMES,'Age 0 to 4',2001))}% → {r2(gap(NAMES,'Age 0 to 4',2011))}%) while 5 to 14 fell: consistent with more births in the late 2000s than in the 1990s.",
  f"30 to 44 fell ({r1(gap(NAMES,'Age 30 to 44',2001))}% → {r1(gap(NAMES,'Age 30 to 44',2011))}%) and 45 to 59 rose ({r1(gap(NAMES,'Age 45 to 59',2001))}% → {r1(gap(NAMES,'Age 45 to 59',2011))}%) as the large 1960s birth cohort got older.",
  f"Mean age: the 348 published 2011 LA means average {r1(sum(A[2011][n]['Mean Age'] for n in NAMES)/348)}; LA medians range from {min(A[2011][n]['Median Age'] for n in NAMES)} to {max(A[2011][n]['Median Age'] for n in NAMES)}."]}
def aex(cols,k=6,names=None): return {"highest":top(lambda n:ap(n,cols,2011),k,True,names),"lowest":top(lambda n:ap(n,cols,2011),k,False,names)}
F['age_extremes_2011']={
 "median_age":{"youngest":[{"la":n,"median":A[2011][n]['Median Age'],"mean":A[2011][n]['Mean Age']} for n in sorted(NAMES,key=lambda n:(A[2011][n]['Median Age'],A[2011][n]['Mean Age']))[:6]],
               "oldest":[{"la":n,"median":A[2011][n]['Median Age'],"mean":A[2011][n]['Mean Age']} for n in sorted(NAMES,key=lambda n:(-A[2011][n]['Median Age'],-A[2011][n]['Mean Age']))[:6]]},
 "pct_65_plus":aex(O65),"pct_85_plus":aex(O85),"pct_under_16":aex(U16),"pct_0_to_4":aex('Age 0 to 4'),
 "pct_18_to_24_university_towns":aex(['Age 18 to 19','Age 20 to 24'],8),
 "pct_25_to_44_young_workers":aex(['Age 25 to 29','Age 30 to 44']),
 "population":{"largest":[{"la":n,"residents_2011":A[2011][n][P_]} for n in sorted(NAMES,key=lambda n:-A[2011][n][P_])[:6]],"smallest":[{"la":n,"residents_2011":A[2011][n][P_]} for n in sorted(NAMES,key=lambda n:A[2011][n][P_])[:5]]},
 "population_growth_pct":{"fastest":top(lambda n:100*(A[2011][n][P_]/A[2001][n][P_]-1),6),"declining":top(lambda n:100*(A[2011][n][P_]/A[2001][n][P_]-1),6,False),"las_that_shrank":sum(1 for n in NAMES if A[2011][n][P_]<A[2001][n][P_])}}
F['place_types']=[
 {"type":"University towns","signature":"Very high share aged 18 to 24, many more 18 to 19 year olds in 2011 than 8 to 9 year olds in 2001, low median age, lots of walking/cycling/bus.",
  "examples":[{"la":n,"pct_18_24":r1(ap(n,['Age 18 to 19','Age 20 to 24'],2011)),"median_age":A[2011][n]['Median Age']} for n in ['Oxford','Cambridge','Nottingham','Manchester','Newcastle upon Tyne','Exeter','Lincoln']]},
 {"type":"Retirement / coastal older areas","signature":"Very high 65+ and 85+ shares, few children, median age 48 to 51, and many residents aged 16 to 74 not in employment (retired).",
  "examples":[{"la":n,"pct_65_plus":r1(ap(n,O65,2011)),"median_age":A[2011][n]['Median Age']} for n in ['Christchurch','West Somerset','North Norfolk','Rother','East Devon','East Dorset','Tendring']]},
 {"type":"Inner London","signature":"Youngest populations, very high 25 to 44 share, tiny 65+ share, fast growth, very low driving, high UMLRT/bus/cycling.",
  "examples":[{"la":n,"pct_65_plus":r1(ap(n,O65,2011)),"pct_25_44":r1(ap(n,['Age 25 to 29','Age 30 to 44'],2011)),"driving_pct":r1(tp(n,DR,2011))} for n in ['Tower Hamlets','Newham','Hackney','Wandsworth','Lambeth']]},
 {"type":"Outer London and commuter belt","signature":"Highest train use in the country: commuters into central London.",
  "examples":[{"la":n,"train_pct":r1(tp(n,TR,2011))} for n in ['Bromley','Lewisham','Bexley','Croydon','Brentwood','Sevenoaks']]},
 {"type":"Young-family towns","signature":"Highest shares of under-5s and under-16s: places with many young families.",
  "examples":[{"la":n,"pct_under_16":r1(ap(n,U16,2011)),"pct_0_4":r1(ap(n,'Age 0 to 4',2011))} for n in ['Barking and Dagenham','Slough','Bradford','Blackburn with Darwen','Luton','Birmingham']]},
 {"type":"Rural districts","signature":"Highest home working, almost no public transport. Most people drive, but the driving share is not the highest because so many work at home.",
  "examples":[{"la":n,"home_pct":r1(tp(n,HOME,2011)),"driving_pct":r1(tp(n,DR,2011)),"pt_pct":r1(tp(n,PT,2011))} for n in ['West Somerset','Powys','Eden','Ceredigion','West Devon']]},
 {"type":"Former industrial / valleys areas","signature":"Lowest home working and cycling, high car-passenger share, rising driving; some had shrinking populations (Knowsley, South Tyneside).",
  "examples":[{"la":n,"home_pct":r1(tp(n,HOME,2011)),"cycle_pct":r1(tp(n,CYC,2011)),"passenger_pct":r1(tp(n,PAS,2011))} for n in ['Blaenau Gwent','Merthyr Tydfil','Knowsley','Kingston upon Hull, City of','Sandwell']]}]
O=['Age 75 to 84']
F['cohorts']={
 "rule":"Residents aged x in 2001 are aged x + 10 in 2011 if they stay and survive. Exact class matches in the LDS: 8 to 9 → 18 to 19, 10 to 14 → 20 to 24, 65 to 74 → 75 to 84, 75 to 84 → 85 and over, 0 to 4 → 10 to 14 (each match is exact: both classes cover the same people, ten years apart).",
 "national_ratios":{
   "8to9_2001_to_18to19_2011":r2(sum(ac(n,'Age 18 to 19',2011) for n in NAMES)/sum(ac(n,'Age 8 to 9',2001) for n in NAMES)),
   "0to4_2001_to_10to14_2011":r2(sum(ac(n,'Age 10 to 14',2011) for n in NAMES)/sum(ac(n,'Age 0 to 4',2001) for n in NAMES)),
   "65to74_2001_to_75to84_2011":r2(sum(ac(n,'Age 75 to 84',2011) for n in NAMES)/sum(ac(n,'Age 65 to 74',2001) for n in NAMES)),
   "75to84_2001_to_85plus_2011":r2(sum(ac(n,O85,2011) for n in NAMES)/sum(ac(n,'Age 75 to 84',2001) for n in NAMES))},
 "interpretation":"Ratio near 1: few moved in or out (and few deaths at young ages). Ratio well above 1: people of that age moved in (students, young workers). Ratio well below 1: people left (school-leavers going to university or work elsewhere) or died (older cohorts).",
 "8to9_to_18to19_highest":[{"la":n,"ratio":r2(ac(n,'Age 18 to 19',2011)/ac(n,'Age 8 to 9',2001))} for n in sorted(NAMES,key=lambda n:-ac(n,'Age 18 to 19',2011)/ac(n,'Age 8 to 9',2001))[:10]],
 "8to9_to_18to19_lowest":[{"la":n,"ratio":r2(ac(n,'Age 18 to 19',2011)/ac(n,'Age 8 to 9',2001))} for n in sorted(NAMES,key=lambda n:ac(n,'Age 18 to 19',2011)/ac(n,'Age 8 to 9',2001))[:6]],
 "10to14_to_20to24_highest":[{"la":n,"ratio":r2(ac(n,'Age 20 to 24',2011)/ac(n,'Age 10 to 14',2001))} for n in sorted(NAMES,key=lambda n:-ac(n,'Age 20 to 24',2011)/ac(n,'Age 10 to 14',2001))[:6]],
 "10to14_to_20to24_lowest":[{"la":n,"ratio":r2(ac(n,'Age 20 to 24',2011)/ac(n,'Age 10 to 14',2001))} for n in sorted(NAMES,key=lambda n:ac(n,'Age 20 to 24',2011)/ac(n,'Age 10 to 14',2001))[:6]],
 "65to74_to_75to84_highest":[{"la":n,"ratio":r2(ac(n,O,2011)/ac(n,'Age 65 to 74',2001))} for n in sorted(NAMES,key=lambda n:-ac(n,O,2011)/ac(n,'Age 65 to 74',2001))[:6]],
 "65to74_to_75to84_lowest":[{"la":n,"ratio":r2(ac(n,O,2011)/ac(n,'Age 65 to 74',2001))} for n in sorted(NAMES,key=lambda n:ac(n,O,2011)/ac(n,'Age 65 to 74',2001))[:6]],
 "comment":"University towns gain at 18 to 24 (Cambridge 3.4×, Oxford 3.0×). Affluent rural and commuter districts lose school-leavers (ratio about 0.6 to 0.8) and then regain families later. Older cohorts shrink everywhere because of deaths, but least in retirement areas (people move in) and most in inner London (older people move out)."}
F['correlations_2011']={
 "pct_0to4_vs_pct_65plus_all_LAs":r2(pearson([ap(n,'Age 0 to 4',2011) for n in NAMES],[ap(n,O65,2011) for n in NAMES])),
 "pct_0to4_vs_pct_25to44_all_LAs":r2(pearson([ap(n,'Age 0 to 4',2011) for n in NAMES],[ap(n,['Age 25 to 29','Age 30 to 44'],2011) for n in NAMES])),
 "change_driving_vs_change_home_all_LAs":r2(pearson([chg(DR,n) for n in NAMES],[chg(HOME,n) for n in NAMES])),
 "comment":"Places with many young adults have many babies (positive); places with many older people have few babies (strongly negative). These match the patterns in jun2023 Q12. Across all LAs the fall in driving is only weakly linked to the rise in home working, consistent with nov2020 9(e)."}
F['identifying_las_in_past_questions']=[
 f"jun2019 Q10 used real anonymised rows: LA1 = Hackney (London; driving fell {c(tc('Hackney',DR,2001))} → {c(tc('Hackney',DR,2011))} consistent with London's 2003 congestion charge), LA2 = County Durham, LA3 = Darlington, LA4 = Nottingham (tram).",
 "Knowing that a London borough has high UMLRT and bus use and low driving, and that a big rural UA has very high driving, makes such questions quick."]
json.dump(F,open('facts.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(F['national_travel']['headlines'],indent=0,ensure_ascii=False)); print(json.dumps(F['regional_patterns'],indent=0,ensure_ascii=False)); print(F['national_age']['headlines']); print(F['cohorts']['national_ratios'],F['correlations_2011'])
