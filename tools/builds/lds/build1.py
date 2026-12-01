# part 1: start_here, glossary, what_it_is, structure, quirks
from helpers import *
G={}
nat=lambda m,y: gtp(NAMES,m,y)
DR='Driving a car or van'; BUS='Bus, minibus or coach'; HOME='Work mainly at or from home'; CYC='Bicycle'; FOOT='On foot'
emp11=sum(T[2011][n][TOT] for n in NAMES); emp01=sum(T[2001][n][TOT] for n in NAMES)
pop11=sum(A[2011][n][P] for n in NAMES); pop01=sum(A[2001][n][P] for n in NAMES)
notemp=sum(T[2011][n]['Not in employment'] for n in NAMES)

G['start_here']={
 "in_one_sentence": "The Large Data Set (LDS) is a big spreadsheet of real census numbers for every local council area in England and Wales: how many people live there, how old they are, and how the people who work get to work, in 2001 and in 2011.",
 "what_it_is": [
  "A census is a count of everyone in the country, done every 10 years. Everyone fills in a form. The LDS uses the 2001 and 2011 censuses.",
  f"The country is split into 348 areas called Local Authorities (LAs). An LA is the area run by one local council, for example Birmingham, Cornwall or Cambridge. Each row of the spreadsheet is one LA.",
  "There are four tables (called sheets): how people travel to work in 2011, the same for 2001, the ages of residents in 2011, and the same for 2001. A fifth sheet (the Information sheet) explains what the columns mean.",
  f"Example row: in 2011 Cambridge had {c(A[2011]['Cambridge'][P])} residents. {c(T[2011]['Cambridge'][TOT])} of them had a job, and {c(tc('Cambridge',CYC,2011))} of those cycled to work."
 ],
 "why_it_exists": [
  "The government wants every A level maths student to practise statistics on real, messy data, not just on made-up textbook numbers.",
  "Each exam board picked its own data set. OCR (the board for this course, H230) picked this census data.",
  "You are meant to explore it on a computer during the course: sort it, draw charts, compare places."
 ],
 "you_never_see_it_in_the_exam": [
  "You do not get the spreadsheet in the exam, and you do not need a computer.",
  "Instead, one question (usually the last statistics question on Paper 1, worth about 6 to 10 marks) shows you a small table or chart made from it.",
  "You will never be asked to remember an exact number from the spreadsheet."
 ],
 "what_familiarity_means": [
  "Knowing what the columns mean, e.g. 'Driving a car or van' means the person drove for the longest part of their journey to work.",
  "Knowing roughly what normal values look like, e.g. just over half of workers drive to work, and about 1 in 10 work mainly at or from home.",
  "Knowing what kinds of places there are (big cities, London boroughs, countryside districts, Welsh councils, university towns, seaside retirement towns) and how they differ.",
  "Knowing the traps: different-sized areas, age groups of different widths, the 10-year gap between the censuses.",
  "This background lets you explain a pattern quickly and sensibly. Students who have never looked at the data tend to give vague answers."
 ],
 "what_you_do_in_exam_questions": [
  {"step":1,"name":"Read a table or chart drawn from the LDS",
   "how":"Find the right row and column. Read the value, or the change between 2001 and 2011.",
   "tiny_example": f"In Nottingham the number of workers using 'Underground, metro, light rail, tram' went from {c(tc('Nottingham',U,2001))} in 2001 to {c(tc('Nottingham',U,2011))} in 2011. A jump like that suggests something new opened (Nottingham opened a tram line in 2004; a real exam question used exactly these figures without naming the city)."},
  {"step":2,"name":"Compare places using proportions, not just numbers",
   "how":"A number is a count (how many people). A proportion is a fraction of the whole (how many out of the total), often written as a percentage. Big places have big counts, so compare proportions when the places are different sizes.",
   "tiny_example": f"In 2011 Birmingham had {c(tc('Birmingham',BUS,2011))} bus commuters and Hackney had {c(tc('Hackney',BUS,2011))}. Birmingham has more by number. But Birmingham has {c(T[2011]['Birmingham'][TOT])} workers and Hackney only {c(T[2011]['Hackney'][TOT])}, so the proportions are {r1(tp('Birmingham',BUS,2011))}% and {r1(tp('Hackney',BUS,2011))}%. Bus is the more popular choice in Hackney."},
  {"step":3,"name":"Explain a pattern using what you know about the place (the context)",
   "how":"Context means the real-world situation behind the numbers. Give a reason that fits the kind of place: city or countryside, London or not, students, retired people.",
   "tiny_example": f"{r1(tp('Cambridge',CYC,2011))}% of Cambridge workers cycle, against {r1(nat(CYC,2011))}% in England and Wales as a whole. Reason in context: Cambridge is a compact, flat university city where many people live close to work."},
  {"step":4,"name":"Criticise a claim",
   "how":"A claim is a statement someone makes that may or may not be true. Check it against the data. Say clearly whether you agree, and quote numbers.",
   "tiny_example": f"Claim: 'The Isles of Scilly is one of the best places for cycling, because {r1(tp('Isles of Scilly',CYC,2011))}% of workers cycle.' Response: true as a proportion, but it is only {c(tc('Isles of Scilly',CYC,2011))} people out of {c(T[2011]['Isles of Scilly'][TOT])} workers on small islands, so the percentage tells us little about cycling provision."},
  {"step":5,"name":"Think about how ages shift over 10 years",
   "how":"The censuses are 10 years apart, so people aged x in 2001 are aged x + 10 in 2011 if they are still alive and still live in the same place. A group of people born around the same time is called a cohort.",
   "tiny_example": f"Cambridge had {c(ac('Cambridge','Age 8 to 9',2001))} children aged 8 to 9 in 2001 but {c(ac('Cambridge','Age 18 to 19',2011))} residents aged 18 to 19 in 2011, about {r1(ac('Cambridge','Age 18 to 19',2011)/ac('Cambridge','Age 8 to 9',2001))} times as many. The same cohort cannot have grown by itself, so lots of 18 to 19 year olds moved in: university students."}
 ],
 "how_to_use_this_guide": ["Read 'structure' to learn the columns.","Read 'facts' to get a feel for normal and extreme values.","Read 'question_patterns' and 'answer_rules' to see how marks are won and lost.","Try the 'practice' questions.","Use 'checklist' the night before."]
}

G['glossary']=[
 {"term":"Census","meaning":"An official count of every person in the country, done every 10 years. The LDS uses the 2001 and 2011 censuses of England and Wales."},
 {"term":"Large Data Set (LDS)","meaning":"The spreadsheet of census data that OCR chose for students to explore during the course."},
 {"term":"Local Authority (LA)","meaning":"An area run by one local council. The LDS has 348 of them. In exam questions 'Local Authority' can mean any of the five types (E06, E07, E08, E09, W06)."},
 {"term":"Region","meaning":"A large group of LAs, such as London, the North East or Wales. The LDS has 10 regions (9 in England plus Wales)."},
 {"term":"Geography code","meaning":"A 9-character code for each LA, e.g. E08000025 for Birmingham. The first three characters give the type of LA."},
 {"term":"Unitary authority","meaning":"A council that runs all local services itself. Code E06 in England, W06 in Wales."},
 {"term":"Non-metropolitan district","meaning":"An ordinary district council inside a county, often towns and countryside. Code E07."},
 {"term":"Metropolitan borough","meaning":"An LA inside one of the big city areas such as Greater Manchester or Tyne and Wear. Code E08. Usually urban with good public transport."},
 {"term":"London borough","meaning":"One of the 33 LAs in Greater London (32 boroughs plus the City of London). Code E09."},
 {"term":"Usual resident","meaning":"A person who normally lives in the LA. The age sheets count all usual residents."},
 {"term":"People in employment","meaning":"People who had a job in the week before the census. Only they appear in the method-of-travel sheets."},
 {"term":"Method of travel to work","meaning":"The way a person travels for the longest part, by distance, of their usual journey to work. Someone who walks 5 minutes to the station then takes a train for 30 miles counts as 'Train'."},
 {"term":"Age at last birthday","meaning":"Your age in whole years. 'Age 0 to 4' means from birth up to (but not including) the 5th birthday, so the class is 5 years wide."},
 {"term":"Number (count / frequency)","meaning":"How many people are in a group, e.g. 30,541 bus commuters."},
 {"term":"Proportion","meaning":"The number in a group divided by the total, e.g. 30,541 / 118,556 = 0.258. As a percentage this is 25.8%."},
 {"term":"Percentage point","meaning":"The difference between two percentages. Going from 55.2% to 54.5% is a fall of 0.7 percentage points."},
 {"term":"Cohort","meaning":"A group of people born around the same time, followed as they get older. The 8 to 9 year olds of 2001 are the 18 to 19 year olds of 2011."},
 {"term":"Migration","meaning":"People moving into or out of an area."},
 {"term":"Distribution","meaning":"How the values are spread out, e.g. how a population is split between age groups."},
 {"term":"Age profile / age structure","meaning":"The distribution of a population across age groups."},
 {"term":"Outlier","meaning":"A value that is very different from the rest, e.g. Cambridge's cycling share."},
 {"term":"Correlation","meaning":"How closely two variables move together. Positive: both go up together. Negative: one goes up as the other goes down. Correlation alone does not prove that one causes the other."},
 {"term":"Scatter diagram","meaning":"A graph with one point per item (here, per LA) plotting two variables against each other."},
 {"term":"Histogram","meaning":"A chart for grouped numerical data where the area of each bar shows the frequency. Bar height = frequency density = frequency / class width."},
 {"term":"Class width","meaning":"How wide a group is. 'Age 30 to 44' covers 15 years."},
 {"term":"Categorical (qualitative) data","meaning":"Data that are categories, not numbers, such as method of travel. Use bar charts or pie charts, never histograms."},
 {"term":"Mean","meaning":"The average found by adding up all values and dividing by how many there are."},
 {"term":"Median","meaning":"The middle value when all values are put in order."},
 {"term":"Sample","meaning":"A smaller group chosen from a larger population to study."},
 {"term":"Population (statistics)","meaning":"The whole group you are interested in, e.g. all 348 LAs."},
 {"term":"Random sample","meaning":"A sample where every member of the population has a known (often equal) chance of being chosen."},
 {"term":"Claim","meaning":"A statement someone makes that you are asked to support, oppose or comment on using the data."},
 {"term":"Context","meaning":"The real-world situation behind the numbers. 'In context' means talk about the places and people, not just the maths."},
 {"term":"Assumption","meaning":"Something you take to be true so that your argument works, e.g. 'few people moved in or out'."},
 {"term":"Non-assertive language","meaning":"Careful wording such as 'suggests' or 'is likely to', because data rarely prove anything for certain."},
 {"term":"Data cleaning","meaning":"Fixing problems in a data set (odd symbols, columns in a different order) before analysing it."},
 {"term":"UMLRT","meaning":"Short for 'Underground, metro, light rail, tram', a column in the travel sheets. Used in exam questions."}
]

G['what_it_is']={
 "summary":"The OCR LDS is census data (2001 and 2011) for the 348 Local Authorities of England and Wales on two topics: method of travel to work, and the age structure of the usual resident population. It is published in advance and used for teaching throughout the course.",
 "how_examined":[
  "Only on Paper 1 (H230/01, Pure Mathematics and Statistics), in the statistics section. Usually one question of about 6 to 10 marks.",
  "You get no printout of the LDS and no computer. Any data you need is printed in the question as a small table, a chart, or summary statistics.",
  "You are never tested on memorised values. You are tested on whether you understand the context, the terms on the Information sheet, and the main features of the data.",
  "Questions are written so that students who have explored the data have a real advantage: the context is not explained in full, and the interpretation would be hard in an unfamiliar context.",
  "Most marks are for interpretation (spec section 2.02: data presentation and interpretation), plus some sampling (2.01) and correlation ideas. Calculations are short.",
  "Marks are mostly AO2 (reasoning, interpreting, communicating) and AO3 (modelling, assumptions)."
 ],
 "spec_points":[
  "Spec section 2b: learners should do sampling, create diagrams, do calculations and explore the data using spreadsheets or software.",
  "Spec 2b: in the exam it is assumed that learners are familiar with the contexts, the metadata (Information sheet) and have used a spreadsheet with the data.",
  "Spec 2b: knowledge of the actual values is not required and there is no need to enter large amounts of data into a calculator.",
  "OCR's notes: the DfE requirement focuses on 'data presentation and interpretation', which is section 2.02 of the specification, so that is the focus of the assessment."
 ],
 "past_paper_count": "46 LDS parts across 10 papers (specimen, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026), always on Paper 1."
}

# structure
from collections import Counter
regc=Counter(region(n) for n in NAMES); typc=Counter(code(n)[:3] for n in NAMES)
rt=Counter((region(n),code(n)[:3]) for n in NAMES)
regions=[{"region":g,"las":regc[g],"by_type":{t:rt[(g,t)] for t in ('E06','E07','E08','E09','W06') if rt[(g,t)]},
  "residents_2011":sum(A[2011][n][P] for n in NAMES if region(n)==g),"people_in_employment_2011":sum(T[2011][n][TOT] for n in NAMES if region(n)==g)} for g in sorted(regc,key=lambda g:-regc[g])]
G['structure']={
 "sheets":[
  {"sheet":"Information sheet","contents":"The metadata: what the data are, their source tables, definitions, the geography codes and the 2009 unitary authority mergers. OCR says this terminology is part of the data set and you are expected to know it."},
  {"sheet":"Method of Travel by LA 2011","rows":348,"source":"Census table CT0015EW (adjusted to match the 2001 definitions).",
   "columns":["A geography code","B Region","C local authority: district / unitary","D All Categories of people in employment","E Work mainly at or from home","F Underground, metro, light rail, tram","G Train","H Bus, minibus or coach","I Taxi","J Motorcycle, scooter or moped","K Driving a car or van","L Passenger in a car or van","M Bicycle","N On foot","O Other method of travel to work","P (blank)","Q Not in employment"]},
  {"sheet":"Method of travel by LA 2001","rows":348,"source":"Census table KS15.",
   "columns":["A geography code","B Region","C local authority","D All Categories of people in employment","E Work mainly at or from home","F Underground, metro, light rail, tram","G Train","H Bus, minibus or coach","I Motorcycle, scooter or moped","J Driving a car or van","K Passenger in a car or van","L Taxi","M Bicycle","N On foot","O Other method of travel to work"]},
  {"sheet":"Age structure by LA 2011","rows":348,"source":"Census table KS102EW.",
   "columns":["A geography code","B Region","C local authority","D All usual residents"]+[f"{a}" for a in AGES]+["Mean Age","Median Age"]},
  {"sheet":"Age Structure by LA 2001","rows":348,"source":"Census table KS02.",
   "columns":["A geography code","B Region","C local authority","D All usual residents"]+[f"{a}" for a in AGES]+["Mean Age (empty)","Median Age (empty)"]}
 ],
 "variables":[
  {"name":"Method of travel to work","definition":"The method used for the longest part, by distance, of the usual journey to work. Only applies to people in employment in the week before the census.","unit":"number of people (count)","note":"So 'Driving a car or van' does not mean 'everyone who used a car'; someone who drove 2 miles to a station and took a train for 40 miles is counted under Train."},
  {"name":"All Categories of people in employment","definition":"The total number of people in work. In 2011 OCR created it by adding the method columns; in 2001 it is unchanged from the source table. In both years it equals the sum of the 11 method columns exactly.","unit":"people"},
  {"name":"Work mainly at or from home","definition":"Counted as one of the 'methods'. It includes people whose work is based at home (e.g. many farmers, self-employed people).","unit":"people"},
  {"name":"Not in employment (2011 only)","definition":"People not in work, kept from CT0015EW 'for interest'. Checked against the age sheet: in every one of the 348 LAs, people in employment + not in employment = residents aged 16 to 74. So both travel sheets cover ages 16 to 74, and 'not in employment' includes retired people, students, carers and unemployed people.","unit":"people",
   "value_2011":notemp,"share_of_16_to_74_2011_percent":r1(100*notemp/(notemp+emp11))},
  {"name":"All usual residents","definition":"Everyone who usually lives in the LA, all ages.","unit":"people"},
  {"name":"Age groups","definition":"Age is a person's age at their last birthday (2011: at 27 March 2011, the census day). Babies under 1 count as age 0. 'Age a to b' therefore covers a ≤ exact age < b + 1.","unit":"people in each age class",
   "classes_and_widths":[{"class":"0 to 4","width":5},{"class":"5 to 7","width":3},{"class":"8 to 9","width":2},{"class":"10 to 14","width":5},{"class":"15","width":1},{"class":"16 to 17","width":2},{"class":"18 to 19","width":2},{"class":"20 to 24","width":5},{"class":"25 to 29","width":5},{"class":"30 to 44","width":15},{"class":"45 to 59","width":15},{"class":"60 to 64","width":5},{"class":"65 to 74","width":10},{"class":"75 to 84","width":10},{"class":"85 to 89","width":5},{"class":"90 and over","width":"open: up to 110 in 2001, 115 in 2011"}],
   "note":"The odd narrow classes (5-7, 8-9, 15, 16-17, 18-19) follow school stages and the ages of leaving school, so the classes are unequal widths."},
  {"name":"Mean Age and Median Age (2011 only)","definition":"Kept from KS102EW for interest. Mean is given to 1 decimal place, median as a whole number. Empty for 2001.","unit":"years"},
  {"name":"Region","definition":"The region the LA belongs to (9 English regions plus Wales).","unit":"category"},
  {"name":"Geography code","definition":"Nine-character code introduced in January 2011; the first three characters give the type of geography.","unit":"category"}
 ],
 "number_of_las":348,
 "totals":{"residents_2011":pop11,"residents_2001":pop01,"people_in_employment_2011":emp11,"people_in_employment_2001":emp01,"not_in_employment_2011":notemp},
 "geography_codes":[
  {"code":"E06","meaning":"Unitary authority in England","count":typc['E06'],"character":"Mixed: some are cities (Nottingham, Bristol, Brighton and Hove, Leicester), some are towns (Darlington, Slough), and some are huge mostly rural counties created in 2009 (Cornwall, Wiltshire, Northumberland, County Durham, Shropshire). Includes the Isles of Scilly."},
  {"code":"E07","meaning":"Non-metropolitan district in England","count":typc['E07'],"character":"The 'normal' district: towns and countryside, usually less public transport infrastructure. Includes small cities such as Cambridge, Oxford, Exeter, Norwich."},
  {"code":"E08","meaning":"Metropolitan borough in England","count":typc['E08'],"character":"Heavily urban areas in the big conurbations (Greater Manchester, Merseyside, South Yorkshire, Tyne and Wear, West Midlands, West Yorkshire) with good public transport."},
  {"code":"E09","meaning":"London borough","count":typc['E09'],"character":"The 33 LAs of Greater London (including the City of London). Share many features with metropolitan boroughs, but with far more rail and Underground use."},
  {"code":"W06","meaning":"Unitary authority in Wales","count":typc['W06'],"character":"All 22 Welsh LAs, whatever their size or character: cities (Cardiff, Swansea), former mining valleys (Blaenau Gwent, Merthyr Tydfil), and rural areas (Powys, Ceredigion, Gwynedd)."}
 ],
 "regions":regions,
 "regions_note":"London's 33 LAs are all E09; Wales's 22 are all W06. Metropolitan boroughs (E08) exist only in the North West (15), Yorkshire and The Humber (9), West Midlands (7) and North East (5). The North East has only 12 LAs; the South East has the most (67)."
}

# quirks
U01=[num(T[2001][n][U]) for n in NAMES]
G['quirks']=[
 {"id":"unitary-2009","title":"2009 unitary authorities and merged 2001 data",
  "detail":"Nine unitary authorities were created on 1 April 2009 by merging old districts: County Durham (7 districts), Northumberland (6), Cheshire East (3), Cheshire West and Chester (3), Shropshire (5), Bedford (1), Central Bedfordshire (2), Cornwall (6) and Wiltshire (4). The 2001 data for the old districts were added together so that both years use the same 348 areas.",
  "consequence":"You can compare 2001 with 2011, but detail is lost for 2001 (you cannot see the old districts). These merged UAs are large and mostly rural, so they behave like big E07-type areas even though their code is E06.",
  "example":f"County Durham had {c(A[2011]['County Durham'][P])} residents in 2011 and Cornwall {c(A[2011]['Cornwall'][P])}; both are among the six biggest LAs."},
 {"id":"scilly-dash","title":"Isles of Scilly '-' in 2001",
  "detail":"In 'Underground, metro, light rail, tram' the Isles of Scilly has 0 in 2011 but '-' in 2001. This is the only non-numeric value in the whole data set.",
  "consequence":f"A spreadsheet AVERAGE ignores the '-', dividing by 347 not 348: the 2001 column mean becomes {r1(sum(U01)/347)} instead of {r1(sum(U01)/348)}. Calculating a proportion for that cell gives an error. Fix: replace '-' with 0."},
 {"id":"column-order","title":"Method-of-travel columns are in a different order in 2001 and 2011",
  "detail":"In 2011 Taxi is column I (straight after Bus). In 2001 Taxi is column L (after Passenger in a car or van), so Motorcycle, Driving and Passenger are each one column further left in 2001.",
  "consequence":"Copying a formula or chart from one year to the other compares the wrong categories. Fix: move the 2001 Taxi column to column I."},
 {"id":"not-in-employment","title":"Extra 'Not in employment' column in 2011",
  "detail":"2011 has an extra column (after a blank column) for people not in employment. 2001 has no equivalent.",
  "consequence":"Do not include it when adding up methods or selecting a block of data. It cannot be compared with 2001. 'All Categories of people in employment' was made by adding the method columns."},
 {"id":"age-cutoff","title":"110 versus 115 age cut-off",
  "detail":"Dates of birth implying an age over 110 (2001) or over 115 (2011) were treated as invalid and the age imputed (estimated).",
  "consequence":"The open class 'Age 90 and over' does not have the same upper limit in the two years. It only matters when estimating a mean or drawing a histogram from grouped data."},
 {"id":"unequal-classes","title":"Unequal age classes",
  "detail":"Classes range from 1 year wide (Age 15) to 15 years wide (30 to 44, 45 to 59).",
  "consequence":"A histogram must use frequency density (frequency ÷ width), and comparing raw class frequencies is misleading: 30 to 44 always looks huge because it covers 15 years. Remember 'age 0 to 4' has width 5, not 4."},
 {"id":"mean-median-2011-only","title":"Mean and median age only for 2011",
  "detail":"The 2011 sheet includes Mean Age and Median Age from the source. They were not kept for 2001 because the merged UAs had no published mean or median.",
  "consequence":"For 2001 you can only estimate a mean from the grouped data (using class midpoints and an assumed top for '90 and over'); a median is harder to estimate well. For unchanged LAs the 2001 values exist in the original source but are not in the LDS.",
  "example":"Using midpoints (e.g. 2.5 for 0 to 4, 95 for 90 and over) on the 2011 data gives estimates that are higher than the published mean in every LA, by between 0.4 and 1.0 years (0.6 on average), because ages within a class are not spread evenly."},
 {"id":"tiny-las","title":"City of London and Isles of Scilly are tiny",
  "detail":f"Isles of Scilly: {c(A[2011]['Isles of Scilly'][P])} residents, {c(T[2011]['Isles of Scilly'][TOT])} workers (2011). City of London: {c(A[2011]['City of London'][P])} residents, {c(T[2011]['City of London'][TOT])} workers. The next smallest is West Somerset with {c(A[2011]['West Somerset'][P])} residents.",
  "consequence":f"Their percentages are extreme and unstable: e.g. City of London {r1(tp('City of London',FOOT,2011))}% walk to work, {r1(tp('City of London',DR,2011))}% drive; Isles of Scilly {r1(tp('Isles of Scilly',HOME,2011))}% work at home and {r1(tp('Isles of Scilly',CYC,2011))}% cycle. They often top or bottom a ranking, and they distort an average of LA percentages. Small counts mean a few people change the percentage a lot."},
 {"id":"residence-based","title":"Data describe where people live, not where they work",
  "detail":"Each LA's travel figures are for people in employment who live in that LA. Commuters who live elsewhere but work in (or travel through) the LA are not included.",
  "consequence":"An LA total does not tell you how busy its stations or roads are. This was a credited limitation in a real question (jun2025 10(d))."},
 {"id":"whole-la-averages","title":"An LA figure is an average over a whole area",
  "detail":"Large LAs contain both towns and countryside. A single percentage hides big differences inside the LA.",
  "consequence":f"Example: Epping Forest (E07, East of England) has {r1(tp('Epping Forest',U,2011))}% using UMLRT, the highest outside London, because part of it is served by the London Underground; most of the district is not."},
 {"id":"longest-part","title":"'Method' means longest part of the journey",
  "detail":"A person is counted once, under the method used for the longest distance.",
  "consequence":"Short stages (walk to the bus stop, drive to the station) are invisible. Loose language like 'only drivers use cars' is inaccurate."},
 {"id":"employment-only","title":"Travel data only cover people in work aged 16 to 74",
  "detail":"Children, retired people and others not in work are not in the method-of-travel columns (except the 2011 'Not in employment' count).",
  "consequence":"Areas with many retired people have a small working population relative to their residents. Use 'people in employment' as the denominator for travel proportions, not 'All usual residents'."},
 {"id":"age-at-last-birthday","title":"Ages are at last birthday",
  "detail":"Class 'a to b' runs from exact age a up to b + 1.",
  "consequence":"Class boundaries for 0 to 4 are 0 and 5, so the midpoint is 2.5 and the width 5. Many candidates used width 4 (jun2019 8(a))."},
 {"id":"ten-year-gap","title":"Ten years between censuses",
  "detail":"2001 and 2011 are exactly 10 years apart (2011 census day 27 March).",
  "consequence":"Cohort reasoning: residents aged x in 2001 are x + 10 in 2011 if they stayed and survived. Age classes of 2001 shift up by 10 years, but the classes are not all 10 apart, so only some match exactly (8 to 9 → 18 to 19; 10 to 14 → 20 to 24; 65 to 74 → 75 to 84)."},
 {"id":"names-with-commas","title":"LA names with commas and odd forms",
  "detail":"Some names include commas or inverted forms: 'Kingston upon Hull, City of', 'Bristol, City of', 'Rhondda, Cynon, Taff', 'The Vale of Glamorgan'.",
  "consequence":"These break naive CSV exports and alphabetical searches."},
 {"id":"empty-extras","title":"Empty sheet and blank row",
  "detail":"The file contains an empty 'Sheet1', and the 2011 age sheet has a blank row after the last LA. Each data sheet has 348 LAs in the same order, starting with County Durham (North East) and ending with Wrexham (Wales).",
  "consequence":"Check row counts (348) before calculating."},
 {"id":"population-change","title":"Different totals in different years",
  "detail":f"Residents rose from {c(pop01)} (2001) to {c(pop11)} (2011), +{r1(100*(pop11/pop01-1))}%; people in employment from {c(emp01)} to {c(emp11)}, +{r1(100*(emp11/emp01-1))}%.",
  "consequence":"A rise in the number using a method can simply be because there are more workers. Compare proportions, or compare the change with the change in the total (jun2019 10(b))."}
]
json.dump(G,open('part1.json','w'),ensure_ascii=False,indent=1)
print('ok')
