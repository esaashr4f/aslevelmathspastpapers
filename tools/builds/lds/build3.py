from helpers import *
import json,glob
VALID={}
for f in glob.glob('/home/user/aslevelmathspastpapers/analysis/p1-*.json'):
    d=json.load(open(f))
    for p in d['parts']: VALID[(d['slug'],p['q'])]=p.get('lds',False)
def R(*ss):
    out=[]
    for s in ss:
        slug,q=s.split(' ')
        assert (slug,q) in VALID,(slug,q); out.append({"paper":1,"slug":slug,"q":q})
    return out
QP=[]
def pat(id,name,refs,asked,scores,fails,frame,also=(),example=None):
    d={"id":id,"name":name,"what_is_asked":asked,"what_scores":scores,"what_fails":fails,"model_answer_frame":frame,"refs":R(*refs),"also_seen_in":R(*also),"count":len(refs)}
    if example: d["worked_example"]=example
    QP.append(d)
pat("number-vs-proportion","Number versus proportion (different-sized areas)",
 ["jun2018 13(i)","jun2018 13(iii)","jun2023 12(c)","jun2025 10(a)","jun2025 10(b)","jun2025 10(c)","jun2026 12(a)(i)","jun2026 12(a)(ii)","nov2020 9(c)"],
 ["Compare two LAs or regions shown on charts with different scales or different totals.","Decide which LA has the larger proportion using a chart of totals and a chart of users.","Say who would care about numbers (planners: capacity) and who about proportions (campaigners: share of people persuaded).","Deduce from a number chart and a proportion chart that an LA has a large population.","Decide whether percentage-change data can show the largest change in number."],
 ["A comparison of proportions for a named group in both places, e.g. 'Liverpool has a larger proportion aged 18 to 29 than Rutland'.","Recognising that a similar count from a smaller total means a larger proportion.","Matching the measure to the purpose: numbers decide how many trains or care places; proportions show how successful a campaign has been.","Stating that percentages cannot give the largest number because population sizes are not shown."],
 ["Comparing counts when the diagrams have different scales ('Liverpool has more 18 to 29s'): rejected.","Vague statements: 'easier to see the results', 'more middle-aged people'.","Calling a population large from one estimate without comparing with other LAs.","Generic 'number vs proportion' sentences with no link to the context (scored 0 in jun2025 10(c)).","Long essays: the mark is for one precise point."],
 "Proportion: '[LA1] has a larger/smaller proportion of [group] than [LA2] ([value] vs [value]).' For numbers vs proportion: 'The number matters for [capacity/demand] because …; the proportion matters for [success of encouraging …] because ….'",
 also=["jun2019 10(a)","jun2019 10(b)","jun2023 12(b)","jun2026 12(b)"])
pat("read-and-describe","Reading values and describing the main features or changes",
 ["jun2018 13(ii)","jun2022 10(b)","nov2020 9(b)","nov2020 9(d)"],
 ["Read a value from a radar diagram or chart.","Identify the two main changes in travel patterns from a table of percentage changes.","Pick out the LAs that did best on two columns together, with a reason.","Say which categories replaced driving, supporting it with figures."],
 ["A value within the accepted range.","The biggest, consistent changes (e.g. more driving and fewer bus users in the North East), not small ones.","A reason that uses both columns named in the question (cycling AND walking).","Quoting at least two figures, totals or averages as evidence."],
 ["Picking a true but minor change (e.g. a small fall in home working).","Mentioning only cycling or only walking.","Naming extra categories (each extra loses a mark in nov2020 9(d)).","Evidence with no numbers, or 'both are positive' only."],
 "'The two largest changes are [A] (up by about x points in most LAs) and [B] (down by about y).' / '[Category] and [Category]: they have the largest totals, e.g. [value] and [value], and are positive in every LA.'")
pat("identify-la","Identifying an LA or LA type from a data pattern",
 ["jun2019 10(a)","jun2019 10(c)","jun2022 10(a)","specimen 11(a)","specimen 11(b)","nov2021 11(c)(i)","nov2021 11(c)(ii)","nov2021 11(d)"],
 ["Which anonymous LA opened a tram, or introduced a congestion charge?","Which type of LA (from the geography code) had the biggest rise in metro use?","Ring exceptions on a scatter diagram; split LAs into groups by LA type.","Circle the points that are probably university towns; label the LA with the largest population."],
 ["The LA plus a data reason, e.g. 'LA4: UMLRT users rose from 65 to 2,495'.","A second supporting point: driving fell even though total workers rose.","Naming the type (metropolitan borough), not one LA.","Linking groups to the LDS structure: metropolitan boroughs have good bus networks; large non-urban UAs do not.","University towns: much bigger 18 to 19 count in 2011 than 8 to 9 count in 2001."],
 ["Choosing by absolute changes that only reflect more workers.","Only one piece of evidence for a 2-mark 'with a reason'.","Naming one LA when the question asks for a type.","Circling the right-most (largest population) point as a university town.","Saying points are 'outliers' without a reason."],
 "'[LA] because [column] changed from [value] to [value], a much larger relative change than in the other LAs, while [total/other column] ….' For types: '[group of points] are probably [metropolitan boroughs/large rural UAs] because [infrastructure reason].'",
 also=["jun2023 12(c)"],
 example=f"Real data behind jun2019 Q10: LA1 Hackney (driving {c(tc('Hackney','Driving a car or van',2001))} → {c(tc('Hackney','Driving a car or van',2011))} while total workers rose {c(T[2001]['Hackney'][TOT])} → {c(T[2011]['Hackney'][TOT])}), LA4 Nottingham (UMLRT {tc('Nottingham',U,2001)} → {c(tc('Nottingham',U,2011))}).")
pat("change-and-cohorts","Explaining change 2001→2011 and cohort reasoning",
 ["jun2018 13(iv)","jun2022 10(c)","jun2022 10(d)","nov2021 11(a)","nov2021 11(b)(i)","jun2024 12(a)","jun2024 12(c)(i)","jun2024 12(c)(ii)","jun2026 12(b)","jun2026 12(d)"],
 ["Why compare 8 to 9 in 2001 with 18 to 19 in 2011?","What do points near y = x mean?","Estimate the percentage of 20 to 65 year olds in 2011 who were also counted (as 10 to 55) in 2001.","Explain a change in travel using the people who entered and left the working-age band.","Use age profiles to predict births, school places, elderly care or care-home demand 5 to 45 years ahead."],
 ["'They are the same people 10 years later.'","'Few people moved into or out of the area in that age group.'","Using the correct band lengths: 35 of the 45 years → 35/45 ≈ 78%.","A reason based on the new young cohort (e.g. younger people drive more) replacing older workers.","Identifying the group of child-bearing age and contrasting both areas.","Projecting the right age band forward (in 5 to 20 years' time, people now 60 to 74 will be 80+), and using numbers for demand.","Referring to BOTH relevant age columns (0 to 9 and 10 to 19) and the right future period."],
 ["Treating an age band as the same people in both years ('the 20 to 65s got older').","Saying 'ageing population' as the reason for travel changes (rejected in jun2022 10(d)).","Wrong ratios (35/65, 20/45) or bare estimates like 'about 80%'.","Describing only one LA in a comparison.","Confusing 'largest percentage increase' with 'largest proportion'.","Choosing by current 80+ residents rather than those who will be 80+ later."],
 "'People aged [a to b] in 2001 are aged [a+10 to b+10] in 2011, so ….' / 'In [n] years the people now aged [x to y] will be [x+n to y+n]; [LA] has the largest number in [x to y] ([value]), so ….' / 'This assumes few people move in or out (and similar death rates).'",
 also=["jun2024 12(b)","nov2021 11(b)(ii)"])
pat("claims","Supporting or criticising a claim",
 ["jun2019 10(b)","jun2024 12(b)","specimen 13(b)(i)","specimen 13(b)(ii)","nov2021 11(b)(ii)"],
 ["Comment on whether a rise in bus users shows new bus routes.","Agree or disagree with an official's statement about school places.","Use data to support, then to oppose, a claim about carbon emissions.","Say whether a student is right that there is 'no causal link'."],
 ["A clear decision (agree/disagree, yes/no).","A specific value or comparison from the table backing it.","Comparing the change with the change in the total (bus users rose roughly in line with total workers, so no strong evidence of new routes).","For causation: x and y are the same people, so there is a link."],
 ["No explicit decision.","'More information is needed.'","Quoting only the rise in one column.","Reciting 'correlation does not imply causation' without thinking about the context.","Answering a nearby question (bus use rather than new routes)."],
 "'I disagree/agree. [Column] went from [a] to [b], but [total/other group] went from [c] to [d], so ….'")
pat("correlation","Correlation and scatter diagrams in context",
 ["jun2023 12(a)","jun2023 12(b)","nov2020 9(e)"],
 ["Describe the kind of correlation in one word each.","Give a contextual reason for each correlation.","Without calculating, comment on a claimed strong correlation from a table."],
 ["'Positive' / 'negative'.","Reasons about people: adults aged 25 to 44 are the parents of 0 to 4s; areas with many over-60s have few young families.","Noticing that one column is ordered but the other shows no pattern, so the correlation is not strong."],
 ["Describing the correlation again instead of explaining it.","Talking about numbers when the axes are proportions.","Inaccurate claims like 'people are living longer'.","Quoting one or two LAs instead of the overall pattern."],
 "'Positive: LAs with a higher proportion of [group A] tend to have a higher proportion of [group B] because [real-life link].'",
 also=["nov2021 11(b)(ii)","specimen 11(b)"],
 example=f"Across all 348 LAs in 2011, r between % aged 0 to 4 and % aged 65+ is {r2(pearson([ap(n,'Age 0 to 4',2011) for n in NAMES],[ap(n,O65,2011) for n in NAMES]))}; between % aged 0 to 4 and % aged 25 to 44 it is {r2(pearson([ap(n,'Age 0 to 4',2011) for n in NAMES],[ap(n,['Age 25 to 29','Age 30 to 44'],2011) for n in NAMES]))}.")
pat("diagrams-and-data-types","Choosing, drawing or criticising a diagram",
 ["jun2019 8(a)","jun2019 8(b)"],
 ["Calculate a histogram bar height for an age class.","Say why a histogram cannot be drawn for method of travel.","Advantage and disadvantage of radar diagrams with different scales (jun2018 13(i))."],
 ["Width 5 for 'age 0 to 4' (0 ≤ age < 5): 2143 ÷ 5 = 428.6, scaled to 0.429 cm.","'The data are categorical (not numerical).'"],
 ["Width 4 for 0 to 4 (most candidates).","Forgetting the scale (1 cm = 1000).","'Not continuous', 'no class widths', 'too much data'."],
 "'Frequency density = frequency ÷ class width; class 0 to 4 has width 5 because ages are at last birthday.' / 'Method of travel is categorical, so use a bar chart or pie chart.'",
 also=["jun2018 13(i)"])
pat("limitations","Limitations of the data and how it was selected",
 ["nov2020 9(a)","jun2025 10(d)"],
 ["Why the listed LAs are not necessarily the 15 with the biggest decrease.","A disadvantage of using LA-level data for UMLRT use."],
 ["Using the stated selection: London LAs were excluded and could have larger decreases.","Something specific to LA data: UMLRT users who live outside those LAs are missed, or the whole LA is counted even if only part is near a station."],
 ["Treating the selection as a random sample.","Generic complaints: 'data out of date', 'sample too small'.","Mentioning London when it is irrelevant, or 'ignores buses'.","Adding a second, wrong reason."],
 "'The data only include [stated selection], so [excluded group] could ….' / 'The LDS counts people by where they live, so ….'",
 also=["nov2020 9(c)"])
pat("assumptions","Stating or criticising an assumption",
 ["jun2024 12(d)","jun2026 12(c)","specimen 13(a)"],
 ["State the assumption your predictions needed.","Explain the assumption behind doubling 'passenger in a car or van' and the adjustment needed."],
 ["'Little migration into or out of the LAs' (and similar death rates).","'Each shared car holds exactly two people (driver + one passenger); subtract passengers from the drivers to get lone drivers.'"],
 ["'The population stays constant' alone.","An assumption needed only for one part, or not needed at all ('data equally distributed in classes').","Not mentioning the 'Driving a car or van' column in the adjustment."],
 "'I assumed that few people moved into or out of [the LAs] between [year] and [year] (and that death rates were similar), so the same people are counted ten years older.'",
 also=["jun2018 13(iv)","jun2022 10(c)"])
pat("sampling","Sampling from the LDS (not yet examined in a past paper)",[],
 ["Spec 2b expects students to sample from the LDS: e.g. take a simple random sample of LAs, a stratified sample by region or type, or a systematic sample down the list."],
 ["Describe the method fully: number the 348 LAs 1 to 348, generate random numbers, ignore repeats.","Stratified: sample from each region (or type) in proportion to its number of LAs.","Explain why a sample might not represent the whole: rows are grouped by region, so taking the first n rows gives one region only."],
 ["Saying 'pick randomly' with no method.","Forgetting that LAs differ hugely in size, so a sample of LAs is not a sample of people."],
 "'Number the LAs 1 to 348; use a random number generator to choose [n] different numbers; …' / 'Stratify by region: [region] has [k] of 348 LAs, so take about n × k/348 from it.'")
# coverage
used=set((r['slug'],r['q']) for p in QP for r in p['refs'])
lds=set(k for k,v in VALID.items() if v)
assert used==lds,(lds-used,used-lds)
assert sum(p['count'] for p in QP)==46
json.dump(QP,open('patterns.json','w'),ensure_ascii=False,indent=1)
print([(p['id'],p['count']) for p in QP])
RU=[]
def rule(t,why,refs): RU.append({"rule":t,"why":why,"refs":R(*refs)})
rule("When places have different sizes, compare proportions (or percentages), not numbers.","Counts mostly reflect size. Mark schemes reject 'more' or 'amount' comparisons on proportion questions.",["jun2018 13(iii)","jun2023 12(b)","jun2025 10(a)","jun2019 10(a)","jun2026 12(a)(i)","nov2020 9(c)"])
rule("But use numbers when the question is about demand or capacity (trains, care places, school places).","Planners need to know how many people; a high proportion of a small LA can be fewer people.",["jun2025 10(b)","jun2026 12(b)","jun2026 12(d)"])
rule("Quote specific values from the table or chart.","'With a reason taken from the data' and 'support your answer' marks need figures.",["nov2020 9(d)","jun2019 10(a)","specimen 13(b)(i)","specimen 13(b)(ii)"])
rule("In a comparison, mention both sides (both LAs, both age columns, both methods).","Many lost a mark by describing only one area or one column.",["jun2018 13(iv)","jun2024 12(c)(i)","jun2024 12(c)(ii)","nov2020 9(b)"])
rule("Compare a change with the change in the total.","A rise in users may just be a rise in workers; a fall while the total rose is strong evidence.",["jun2019 10(b)","jun2019 10(c)"])
rule("Give a reason in the context of the kind of place and its people.","'In context' gets no credit without context; LDS knowledge (city vs rural, students, retired, metro areas) is what is rewarded.",["jun2023 12(b)","specimen 11(b)","nov2021 11(c)(ii)","jun2022 10(d)"])
rule("Make a clear decision: agree/disagree, yes/no, name the LA.","Answers without a decision were not credited.",["jun2024 12(b)","jun2025 10(c)","nov2021 11(b)(ii)","jun2024 12(a)"])
rule("Use careful, non-assertive language ('suggests', 'could be', 'is likely').","Questions ask you to 'suggest'; the data cannot prove an event happened.",["jun2019 10(a)","jun2019 10(c)","jun2018 13(iv)"])
rule("Read how the data were selected before commenting.","Treating a chosen list as a random sample was a common error.",["nov2020 9(a)","nov2020 9(c)","jun2025 10(d)"])
rule("Age 'a to b' means a ≤ age < b + 1: use the true widths.","Width 4 for '0 to 4' and wrong band lengths cost marks.",["jun2019 8(a)","jun2022 10(c)"])
rule("An age band in 2001 and 2011 contains different people; follow cohorts forward 10 years.","Assuming the 20 to 65s were the same people was a named misconception.",["jun2022 10(d)","nov2021 11(a)","jun2026 12(b)"])
rule("Answer the exact question asked, for the right time period.","Discussing bus use instead of new routes, or 2001 to 2011 instead of 2012 to 2020, scored nothing.",["jun2019 10(b)","jun2024 12(c)(ii)","jun2022 10(b)"])
rule("Keep it short: one precise point per mark; two distinct points for 2 marks.","Long answers often missed the key idea; repeated points do not score twice.",["jun2018 13(i)","jun2025 10(c)","nov2020 9(a)"])
rule("Do not add extra answers 'just in case'.","Extra categories or an extra wrong reason can lose marks.",["nov2020 9(d)","nov2020 9(a)","nov2021 11(c)(i)"])
rule("State an assumption the whole argument needs (usually: little migration in or out).","Vague or irrelevant assumptions were rejected.",["jun2024 12(d)","jun2026 12(c)","specimen 13(a)"])
rule("Categorical data (method of travel) never go on a histogram.","The only accepted reason was 'not numerical'.",["jun2019 8(b)"])
json.dump(RU,open('rules.json','w'),ensure_ascii=False,indent=1)
print(len(RU))
