from helpers import *
DR='Driving a car or van'; BUS='Bus, minibus or coach'; HOME='Work mainly at or from home'; CYC='Bicycle'; FOOT='On foot'; TR='Train'
PRA=[]
def q(id,pattern,marks,question,data,ms,model):
    PRA.append({"id":f"P{len(PRA)+1:02d}","pattern":pattern,"marks":marks,"question":question,"data":data,"mark_scheme":ms,"model_answer":model,"source":"Original question; all values computed from the OCR LDS spreadsheet."})
# P1
b,h='Birmingham','Hackney'
q("bus-number-proportion","number-vs-proportion",4,
 ["(a) Which LA had more workers travelling by bus in 2011? [1]","(b) Which LA had the larger proportion of workers travelling by bus? Show your working. [2]","(c) A bus company is deciding where to add extra buses. Explain whether it should use the answer to (a) or (b). [1]"],
 {"table":[{"la":b,"code":code(b),"people_in_employment_2011":T[2011][b][TOT],"bus_minibus_coach_2011":tc(b,BUS,2011)},{"la":h,"code":code(h),"people_in_employment_2011":T[2011][h][TOT],"bus_minibus_coach_2011":tc(h,BUS,2011)}]},
 ["(a) B1 Birmingham.",f"(b) M1 dividing each bus figure by its total. A1 Hackney ({r1(tp(h,BUS,2011))}% vs {r1(tp(b,BUS,2011))}%).","(c) B1 (a), numbers: extra buses are needed where there are more passengers (capacity). Allow (b) only with a reason about where buses are a popular choice."],
 f"(a) Birmingham ({c(tc(b,BUS,2011))} vs {c(tc(h,BUS,2011))}). (b) Birmingham {c(tc(b,BUS,2011))} ÷ {c(T[2011][b][TOT])} = {round(tp(b,BUS,2011)/100,3)}; Hackney {c(tc(h,BUS,2011))} ÷ {c(T[2011][h][TOT])} = {round(tp(h,BUS,2011)/100,3)}. Hackney has the larger proportion. (c) The number in (a), because the number of buses needed depends on how many passengers there are, not on what fraction of workers they are.")
# P2 histogram
n='Rutland'; cl=[('Age 0 to 4',5),('Age 5 to 7',3),('Age 30 to 44',15)]
q("histogram-heights","diagrams-and-data-types",4,
 ["Some 2011 data for Rutland are shown. A histogram is drawn with a scale of 1 cm = 100 people per year of age on the vertical axis.","(a) Calculate the height of the bar for each class. [3]","(b) A student says 'the 30 to 44 group is about six times as big as the 5 to 7 group, so its bar should be six times as tall'. Explain why the student is wrong. [1]"],
 {"table":[{"class":a.replace('Age ',''),"frequency":ac(n,a,2011)} for a,_ in cl]},
 ["(a) M1 frequency ÷ class width with widths 5, 3 and 15 (ages at last birthday).",f"A1 {r2(ac(n,'Age 0 to 4',2011)/5/100)} cm and {r2(ac(n,'Age 5 to 7',2011)/3/100)} cm. A1 {r2(ac(n,'Age 30 to 44',2011)/15/100)} cm.","(b) B1 the class widths are different (15 years vs 3 years), so height must be frequency density; it is the area, not the height, that shows frequency."],
 f"0 to 4: {ac(n,'Age 0 to 4',2011)} ÷ 5 = {r1(ac(n,'Age 0 to 4',2011)/5)} per year → {r2(ac(n,'Age 0 to 4',2011)/500)} cm. 5 to 7: {ac(n,'Age 5 to 7',2011)} ÷ 3 = {r1(ac(n,'Age 5 to 7',2011)/3)} → {r2(ac(n,'Age 5 to 7',2011)/300)} cm. 30 to 44: {ac(n,'Age 30 to 44',2011)} ÷ 15 = {r1(ac(n,'Age 30 to 44',2011)/15)} → {r2(ac(n,'Age 30 to 44',2011)/1500)} cm. (b) The 30 to 44 class is 5 times as wide, so its bar is only about {r1((ac(n,'Age 30 to 44',2011)/15)/(ac(n,'Age 5 to 7',2011)/3))} times as tall; area represents frequency.")
# P3 diagram choice
q("choose-diagram","diagrams-and-data-types",2,
 [f"A student wants to compare how workers travel to work in Cambridge ({c(T[2011]['Cambridge'][TOT])} people in employment) and Powys ({c(T[2011]['Powys'][TOT])}) in 2011.","(a) Explain why a histogram is not suitable. [1]","(b) Suggest a suitable diagram and explain why it allows a fair comparison. [1]"],
 {},["(a) B1 method of travel is categorical (not numerical) data.","(b) B1 e.g. two pie charts, or a bar chart of percentages, because they show proportions so the different numbers of workers do not distort the comparison."],
 "(a) The categories (car, bus, bicycle …) are not numbers, so there is no numerical scale or class width. (b) A bar chart of the percentage using each method in each LA, side by side: using percentages allows for Cambridge and Powys having different numbers of workers.")
# P4 cohort uni
a,bb='Cambridge','Chiltern'
q("cohort-students","change-and-cohorts",4,
 ["(a) Explain why it makes sense to compare the 8 to 9 age group in 2001 with the 18 to 19 age group in 2011. [1]","(b) Suggest a reason for the ratio in Cambridge. [1]","(c) Suggest a reason why the ratio in Chiltern (a prosperous commuter district in Buckinghamshire) is less than 1. [1]","(d) State one assumption needed to treat the ratio as a measure of people moving in or out. [1]"],
 {"table":[{"la":x,"age_8_to_9_2001":ac(x,'Age 8 to 9',2001),"age_18_to_19_2011":ac(x,'Age 18 to 19',2011),"ratio":r2(ac(x,'Age 18 to 19',2011)/ac(x,'Age 8 to 9',2001))} for x in (a,bb)]+[{"la":"England and Wales","age_8_to_9_2001":sum(ac(x,'Age 8 to 9',2001) for x in NAMES),"age_18_to_19_2011":sum(ac(x,'Age 18 to 19',2011) for x in NAMES),"ratio":r2(sum(ac(x,'Age 18 to 19',2011) for x in NAMES)/sum(ac(x,'Age 8 to 9',2001) for x in NAMES))}]},
 ["(a) B1 they are the same cohort: people aged 8 to 9 in 2001 are 18 to 19 in 2011.","(b) B1 university students moving into Cambridge.","(c) B1 young people leave at 18 or 19 for university or work elsewhere (and few move in at that age).","(d) B1 few deaths in this age group."],
 f"(a) Ten years separate the censuses, so these are largely the same people. (b) Cambridge has {r2(ac(a,'Age 18 to 19',2011)/ac(a,'Age 8 to 9',2001))} times as many 18 to 19s as it had 8 to 9s: thousands of students have moved in to study. (c) Chiltern's ratio is {r2(ac(bb,'Age 18 to 19',2011)/ac(bb,'Age 8 to 9',2001))}: many school-leavers move away to university. (d) Assume very few deaths between ages 8 and 19, so any change is due to people moving.")
# P5 older cohort
a,bb='Christchurch','Tower Hamlets'
q("cohort-older","change-and-cohorts",3,
 ["The table shows residents aged 65 to 74 in 2001 and aged 75 to 84 in 2011.","(a) Explain why both ratios are less than 1. [1]","(b) Suggest a reason why the ratio is much lower in Tower Hamlets (inner London) than in Christchurch (a south-coast town). [2]"],
 {"table":[{"la":x,"age_65_to_74_2001":ac(x,'Age 65 to 74',2001),"age_75_to_84_2011":ac(x,'Age 75 to 84',2011),"ratio":r2(ac(x,'Age 75 to 84',2011)/ac(x,'Age 65 to 74',2001))} for x in (a,bb)]},
 ["(a) B1 some people in this cohort died between 2001 and 2011.","(b) B1 older people move out of inner London (e.g. to retire elsewhere or to be near family). B1 Christchurch is a popular retirement area, so people of this age move in, offsetting deaths."],
 f"(a) It is the same cohort ten years older, and some have died. (b) Tower Hamlets {r2(ac(bb,'Age 75 to 84',2011)/ac(bb,'Age 65 to 74',2001))} vs Christchurch {r2(ac(a,'Age 75 to 84',2011)/ac(a,'Age 65 to 74',2001))}. Older people are likely to move out of inner London, while Christchurch, a retirement area ({r1(ap(a,O65,2011))}% of its residents are 65+, against {r1(ap(bb,O65,2011))}% in Tower Hamlets), attracts people of this age, partly replacing those who die.")
# P6 identify types
names=['Newham','Powys','Cambridge']
labs=['X','Y','Z']
q("identify-types","identify-la",3,
 ["The table shows the percentage of people in employment using some methods of travel in 2011 in three LAs, X, Y and Z. One is a London borough (E09), one is a rural Welsh unitary authority (W06) and one is a university city that is a non-metropolitan district (E07).","Identify each LA type, giving a reason from the data for each. [3]"],
 {"table":[{"la":l,**{k:r1(tp(n,m,2011)) for m,k in [(DR,'driving_pct'),(U,'umlrt_pct'),(BUS,'bus_pct'),(CYC,'bicycle_pct'),(HOME,'home_pct')]}} for l,n in zip(labs,names)]},
 ["B1 X: London borough, very high UMLRT and low driving.","B1 Y: rural Welsh UA, highest driving and home working of the three, almost no public transport.","B1 Z: university city, very high cycling."],
 f"X is the London borough: {r1(tp('Newham',U,2011))}% use the Underground/metro and only {r1(tp('Newham',DR,2011))}% drive. Y is the rural Welsh UA: {r1(tp('Powys',DR,2011))}% drive, {r1(tp('Powys',HOME,2011))}% work at home (farms, self-employment) and only {r1(tp('Powys',BUS,2011))}% use buses. Z is the university city: {r1(tp('Cambridge',CYC,2011))}% cycle. (X = Newham, Y = Powys, Z = Cambridge.)")
# P7 London vs Wales change
L=[x for x in NAMES if region(x)=='London']; W=[x for x in NAMES if region(x)=='Wales']
q("explain-change-regions","change-and-cohorts",3,
 ["The percentages of people in employment driving a car or van to work were:","(a) Describe the difference in how driving changed in the two regions. [1]","(b) Suggest two reasons, in context, for the difference. [2]"],
 {"table":[{"region":"London","driving_pct_2001":r1(gtp(L,DR,2001)),"driving_pct_2011":r1(gtp(L,DR,2011))},{"region":"Wales","driving_pct_2001":r1(gtp(W,DR,2001)),"driving_pct_2011":r1(gtp(W,DR,2011))}]},
 ["(a) B1 London's proportion fell (by about 7 points) while Wales's rose (by about 3 points).","(b) B1 London: congestion charge / parking costs / expanding rail, Underground, bus and cycle provision. B1 Wales: rural and valleys areas with limited public transport, so more people (especially former car passengers) drive themselves. Two distinct contextual points needed."],
 f"(a) In London driving fell from {r1(gtp(L,DR,2001))}% to {r1(gtp(L,DR,2011))}%; in Wales it rose from {r1(gtp(W,DR,2001))}% to {r1(gtp(W,DR,2011))}%. (b) London has dense public transport (UMLRT rose from {r1(gtp(L,U,2001))}% to {r1(gtp(L,U,2011))}%) and the 2003 congestion charge made driving less attractive. Much of Wales is rural or in the valleys with poor public transport, and car passengers fell from {r1(gtp(W,'Passenger in a car or van',2001))}% to {r1(gtp(W,'Passenger in a car or van',2011))}%, suggesting people who used to share lifts now drive themselves.")
# P8 small numbers
n='Isles of Scilly'
q("small-numbers-claim","claims",2,
 [f"A travel website says: 'The Isles of Scilly is one of the top three places in England and Wales for cycling to work: {r1(tp(n,CYC,2011))}% of workers cycle.'","Comment on this claim. [2]"],
 {"table":[{"la":n,"people_in_employment_2011":T[2011][n][TOT],"bicycle_2011":tc(n,CYC,2011),"bicycle_2001":tc(n,CYC,2001),"people_in_employment_2001":T[2001][n][TOT]}]},
 ["B1 the percentage is correct (it is third highest, after Cambridge and Oxford).","B1 but it is based on very few people (a tiny population on small islands), so the percentage is not a fair comparison with large LAs / a change of a few people changes it a lot."],
 f"The percentage is accurate ({tc(n,CYC,2011)} out of {c(T[2011][n][TOT])} = {r1(tp(n,CYC,2011))}%, third behind Cambridge and Oxford). But only {tc(n,CYC,2011)} people cycle; with so few workers on small islands where distances are short, the proportion is not a meaningful comparison with places like Cambridge ({c(tc('Cambridge',CYC,2011))} cyclists).")
# P9 home working everywhere
q("home-working-claim","claims",2,
 [f"A newspaper says: 'Between 2001 and 2011, working from home increased in every part of England and Wales.'","Using the information below, comment on this claim. [2]"],
 {"facts":[f"Nationally, 'Work mainly at or from home' rose from {r1(gtp(NAMES,HOME,2001))}% to {r1(gtp(NAMES,HOME,2011))}% of people in employment.",f"The percentage rose in {sum(1 for x in NAMES if tp(x,HOME,2011)>tp(x,HOME,2001))} of the 348 LAs.",f"In Newham it went from {r1(tp('Newham',HOME,2001))}% to {r1(tp('Newham',HOME,2011))}%."]},
 ["B1 disagree: not every LA; e.g. Newham fell (or 28 LAs did not rise).","B1 but the claim is broadly right: it rose nationally and in the vast majority of LAs (over 90%)."],
 f"Not quite true: the proportion did not rise in {348-sum(1 for x in NAMES if tp(x,HOME,2011)>tp(x,HOME,2001))} LAs, e.g. Newham fell from {r1(tp('Newham',HOME,2001))}% to {r1(tp('Newham',HOME,2011))}%. However, it rose in {sum(1 for x in NAMES if tp(x,HOME,2011)>tp(x,HOME,2001))} of 348 LAs and nationally, so it is true for most areas.")
# P10 drivers number vs share
d1=sum(tc(x,DR,2001) for x in NAMES); d2=sum(tc(x,DR,2011) for x in NAMES); e1=sum(T[2001][x][TOT] for x in NAMES); e2=sum(T[2011][x][TOT] for x in NAMES)
q("drivers-number-share","claims",2,
 ["Ali says 'Driving to work became more popular between 2001 and 2011 because the number of drivers went up.' Use the data to comment. [2]"],
 {"table":[{"year":2001,"people_in_employment":e1,"driving":d1},{"year":2011,"people_in_employment":e2,"driving":d2}]},
 ["M1 compare with the total: workers rose too / find both proportions.",f"A1 proportion fell ({r1(100*d1/e1)}% → {r1(100*d2/e2)}%), so driving did not become more popular; the rise in number is due to more people in employment."],
 f"Drivers rose by {r1(100*(d2/d1-1))}%, but people in employment rose by {r1(100*(e2/e1-1))}%. As a proportion, driving fell from {r1(100*d1/e1)}% to {r1(100*d2/e2)}%, so it became slightly less popular; the extra drivers simply reflect more people working.")
# P11 sampling
regs={g:sum(1 for x in NAMES if region(x)==g) for g in set(region(x) for x in NAMES)}
q("stratified-sample","sampling",4,
 ["A student wants a sample of 40 LAs from the 348 in the LDS.","(a) She takes the first 40 rows of the spreadsheet. Explain why this sample is likely to be unrepresentative. [1]","(b) Describe how to take a simple random sample of 40 LAs. [2]","(c) She instead takes a sample stratified by region. How many LAs should come from London and how many from the North East? [1]"],
 {"table":[{"region":g,"las":regs[g]} for g in sorted(regs,key=lambda g:-regs[g])]},
 ["(a) B1 rows are grouped by region, starting with the North East (12) and North West (39), so all 40 would come from two northern regions.","(b) M1 number the LAs 1 to 348; A1 use a random number generator to choose 40 different numbers, ignoring repeats, and take those LAs.",f"(c) B1 London 33/348 × 40 = {r1(33/348*40)} → 4; North East 12/348 × 40 = {r1(12/348*40)} → 1."],
 f"(a) The first 40 rows are the 12 North East LAs and 28 of the 39 North West LAs, so no London, Wales or southern LAs. (b) Number the LAs 1 to 348, generate random integers from 1 to 348, ignore repeats until 40 different numbers are chosen, then take those LAs. (c) London: 40 × 33/348 = {r1(33/348*40)}, so 4. North East: 40 × 12/348 = {r1(12/348*40)}, so 1.")
# P12 limitation
n='Epping Forest'
q("la-level-limitation","limitations",2,
 [f"In 2011, {r1(tp(n,U,2011))}% of people in employment in Epping Forest (a non-metropolitan district in the East of England, next to London) travelled by 'Underground, metro, light rail, tram', the highest percentage outside London.","(a) Suggest why this is so high for a non-metropolitan district. [1]","(b) A councillor concludes that 'nearly one in five people across Epping Forest live near an Underground station'. Explain why the LDS cannot support this. [1]"],
 {},["(a) B1 the London Underground (Central line) extends into the district, so commuters into London use it.","(b) B1 the data are for the whole LA: it gives the method used, not where people live within the district; users may be concentrated in a few towns, or drive to the station (the longest part of the journey is counted)."],
 "(a) The Underground runs out into Epping Forest, so many people commute into London by Tube. (b) The LDS only gives one figure for the whole district. It does not say where in the district users live; they could be concentrated near a few stations, or drive several miles to a station and still be counted as Underground because that is the longest part of their journey.")
# P13 care demand numbers vs proportion
a,bb='Rother','Bromley'
q("care-demand","number-vs-proportion",3,
 ["In 2011 a company plans a care home for people aged 85 and over, opening in 2021, in either Rother or Bromley.","(a) Which LA has the larger proportion of residents aged 75 to 84? [1]","(b) Explain which LA is likely to have more demand for places in 2021. [1]","(c) State an assumption needed for (b). [1]"],
 {"table":[{"la":x,"residents_2011":A[2011][x]['All usual residents'],"age_75_to_84_2011":ac(x,'Age 75 to 84',2011),"age_85_plus_2011":ac(x,O85,2011)} for x in (a,bb)]},
 [f"(a) B1 Rother ({r1(ap(a,'Age 75 to 84',2011))}% vs {r1(ap(bb,'Age 75 to 84',2011))}%).",f"(b) B1 Bromley: it has the larger number aged 75 to 84 ({c(ac(bb,'Age 75 to 84',2011))} vs {c(ac(a,'Age 75 to 84',2011))}), who will be 85 to 94 in 2021; demand depends on numbers.","(c) B1 few people move into or out of the LAs (and similar death rates)."],
 f"(a) Rother: {r1(ap(a,'Age 75 to 84',2011))}% compared with {r1(ap(bb,'Age 75 to 84',2011))}%. (b) Bromley. In 2021 the people now aged 75 to 84 will be 85 to 94. Bromley has {c(ac(bb,'Age 75 to 84',2011))} of them, Rother only {c(ac(a,'Age 75 to 84',2011))}; the number of places needed depends on the number of people, not the proportion. (c) Assume little migration in or out and similar death rates in the two LAs.")
# P14 school places
n='Barking and Dagenham'
q("school-places","change-and-cohorts",2,
 [f"In 2011, {r1(ap(n,'Age 0 to 4',2011))}% of the residents of {n} (London) were aged 0 to 4, the highest in England and Wales (national figure {r1(gap(NAMES,'Age 0 to 4',2011))}%).","(a) Explain what this suggests about the need for secondary school places in this LA around 2021. [1]","(b) Give one reason why the actual need might be different. [1]"],
 {"table":[{"la":n,"age_0_to_4_2011":ac(n,'Age 0 to 4',2011),"age_10_to_14_2011":ac(n,'Age 10 to 14',2011)}]},
 ["(a) B1 the 0 to 4s of 2011 will be 10 to 14 in 2021 (secondary age); there are more of them than current 10 to 14s, so more places are likely to be needed.","(b) B1 families may move in or out (e.g. move out of London as children grow)."],
 f"(a) The {c(ac(n,'Age 0 to 4',2011))} children aged 0 to 4 in 2011 will be aged 10 to 14 in 2021. That is more than the {c(ac(n,'Age 10 to 14',2011))} aged 10 to 14 in 2011, so extra secondary places are likely to be needed. (b) Families with children may move out of (or into) the area, changing the numbers.")
# P15 correlation
x1=[ap(x,'Age 0 to 4',2011) for x in NAMES]; y1=[ap(x,O65,2011) for x in NAMES]
q("correlation-ages","correlation",3,
 [f"For all 348 LAs in 2011, a scatter diagram of x = percentage of residents aged 0 to 4 against y = percentage aged 65 and over has correlation coefficient {r2(pearson(x1,y1))}.","(a) Describe the correlation. [1]","(b) Give a reason, in context, for this correlation. [1]","(c) A student says 'having more old people causes fewer babies to be born'. Comment. [1]"],
 {"range_x_pct":[r1(min(x1)),r1(max(x1))],"range_y_pct":[r1(min(y1)),r1(max(y1))]},
 ["(a) B1 strong negative correlation.","(b) B1 LAs with many older people (retirement areas) have few adults of child-bearing age, so few young children; LAs with many young adults (cities) have many babies and few older people.","(c) B1 not a direct cause: both depend on a third factor, the proportion of young adults (or the type of area)."],
 f"(a) Strong negative. (b) Retirement areas such as Christchurch ({r1(ap('Christchurch',O65,2011))}% aged 65+) have few young families, so few under-5s; young areas such as Barking and Dagenham ({r1(ap('Barking and Dagenham','Age 0 to 4',2011))}% under 5) have many young parents and few older people. (c) Wrong: the link is through the age structure of the area (how many people of child-bearing age live there), not older people causing fewer births.")
# P16 Manchester growth
n='Manchester'
q("change-vs-total","claims",2,
 [f"Bus users living in {n} rose from {c(tc(n,BUS,2001))} in 2001 to {c(tc(n,BUS,2011))} in 2011. A councillor claims this shows bus travel became more popular.","Use the data to comment on the claim. [2]"],
 {"table":[{"year":y,"people_in_employment":T[y][n][TOT],"bus_minibus_coach":tc(n,BUS,y)} for y in (2001,2011)]},
 [f"M1 comparing with the rise in the total ({r1(100*(T[2011][n][TOT]/T[2001][n][TOT]-1))}% vs {r1(100*(tc(n,BUS,2011)/tc(n,BUS,2001)-1))}%) or finding both proportions.",f"A1 the proportion stayed about the same ({r1(tp(n,BUS,2001))}% → {r1(tp(n,BUS,2011))}%), so no evidence it became more popular."],
 f"Bus users rose by {r1(100*(tc(n,BUS,2011)/tc(n,BUS,2001)-1))}%, but people in employment rose by {r1(100*(T[2011][n][TOT]/T[2001][n][TOT]-1))}%. The proportion using buses was {r1(tp(n,BUS,2001))}% in 2001 and {r1(tp(n,BUS,2011))}% in 2011, almost unchanged, so the increase is explained by Manchester's growing workforce, not by buses becoming more popular.")
# P17 not in employment
a,bb='Christchurch','Tower Hamlets'
def ne(x): return 100*T[2011][x]['Not in employment']/(T[2011][x]['Not in employment']+T[2011][x][TOT])
q("not-in-employment","identify-la",2,
 [f"In 2011, residents aged 16 to 74 who were not in employment made up {r1(ne(a))}% of that age group in Christchurch and {r1(ne(bb))}% in Tower Hamlets.","Suggest a different reason for the high figure in each LA, using the age data. [2]"],
 {"table":[{"la":x,"pct_65_plus":r1(ap(x,O65,2011)),"pct_20_to_29":r1(ap(x,['Age 20 to 24','Age 25 to 29'],2011)),"median_age":A[2011][x]['Median Age']} for x in (a,bb)]},
 ["B1 Christchurch: many residents aged 65 to 74 are retired (high 65+ share, median 49).","B1 Tower Hamlets: young population, so likely many students (and/or unemployment); not retirement since few are 65+."],
 f"Christchurch: {r1(ap(a,O65,2011))}% of residents are 65+ and the median age is {A[2011][a]['Median Age']}, so many of the 16 to 74s are retired people aged 65 to 74. Tower Hamlets: only {r1(ap(bb,O65,2011))}% are 65+ and the median age is {A[2011][bb]['Median Age']}, so the people not in work are more likely to be students or unemployed young adults.")
# P18 data cleaning dash
U01=[num(T[2001][x][U]) for x in NAMES]
q("data-cleaning","diagrams-and-data-types",2,
 ["In the 2001 travel sheet, the Isles of Scilly entry for 'Underground, metro, light rail, tram' is '-' rather than 0.",f"A student uses a spreadsheet AVERAGE function on this column and gets {r1(sum(U01)/347)}. Another student gets {r1(sum(U01)/348)}.","(a) Explain the difference. [1]","(b) Explain why taking the 2001 Taxi column and the 2011 Taxi column from the same column letter would give wrong results. [1]"],
 {},["(a) B1 AVERAGE ignores the '-', dividing the same total by 347 instead of 348; replacing '-' with 0 gives the second value.","(b) B1 the columns are in a different order: Taxi is column I in 2011 but column L in 2001, so the same letter is a different category (in 2001 column I is Motorcycle)."],
 f"(a) The column total is {c(sum(U01))}. The '-' is not counted as a value, so the first student divided by 347 ({r1(sum(U01)/347)}) and the second by 348 ({r1(sum(U01)/348)}). (b) The 2001 sheet has Taxi after 'Passenger in a car or van' (column L), but 2011 has it after Bus (column I). Column I in 2001 is Motorcycle, so the comparison would be between different methods.")
# P19 mean/median 2001 + merged UA
n='Cornwall'
q("mean-median-merged","read-and-describe",2,
 [f"The 2011 age sheet gives Cornwall's mean age as {A[2011][n]['Mean Age']} and median age as {A[2011][n]['Median Age']}. The 2001 sheet has no mean or median.","(a) Explain why OCR could not simply include the 2001 mean and median for Cornwall. [1]","(b) Explain why an estimate of the 2001 mean from the grouped data would only be approximate. [1]"],
 {},["(a) B1 Cornwall UA was created in 2009 by merging six districts; the 2001 data were added together, and a mean/median for the merged area was not published.","(b) B1 grouped data: the exact ages within each class are unknown (midpoints assumed), and the top class '90 and over' is open-ended (up to 110 in 2001)."],
 "(a) In 2001 Cornwall was six separate districts. Their counts can be added, but their means and medians cannot simply be added; a mean could be rebuilt using each district's population, but a median cannot. (b) Only the class totals are known, so you must assume everyone is at the class midpoint, and you must guess a midpoint for '90 and over'. (Checking with 2011 data: the midpoint method overestimates the published mean in every LA, by 0.4 to 1.0 years.)")
assert 15<=len(PRA)<=20
json.dump(PRA,open('practice.json','w'),ensure_ascii=False,indent=1)
print(len(PRA))
for p in PRA: print(p['id'],p['model_answer'][:160])
