import json, re, collections
from sel import P, sel, ID, R as RULES
import content1, content2, content3, content4
ROOT='/home/user/aslevelmathspastpapers'
LESSONS = content1.L + content2.L + content3.L + content4.L
ORDER = ['specimen','jun2018','jun2019','nov2020','nov2021','jun2022','jun2023','jun2024','jun2025','jun2026']
SPEC = {o['code']: o for o in json.load(open(f'{ROOT}/spec/outcomes.json'))['outcomes']} if isinstance(json.load(open(f'{ROOT}/spec/outcomes.json')),dict) and 'outcomes' in json.load(open(f'{ROOT}/spec/outcomes.json')) else None
if SPEC is None:
    d=json.load(open(f'{ROOT}/spec/outcomes.json')); SPEC={o['code']:o for o in (d if isinstance(d,list) else list(d.values())[0])}
BYID = {ID(p): p for p in P}
errs = []
assert [l['id'] for l in LESSONS] == list(RULES), ([l['id'] for l in LESSONS], list(RULES))

def where(S):
    cnt = collections.Counter(); mk = collections.Counter()
    for p in S:
        t = SPEC[p['spec'][0]]['section_title']; cnt[t] += 1; mk[t] += p['marks']
    items = sorted(cnt, key=lambda k: (-mk[k], k))
    return '; '.join(f"{k}: {cnt[k]} part{'s' if cnt[k]>1 else ''} ({mk[k]} mark{'s' if mk[k]>1 else ''})" for k in items)

out_lessons = []
for L in LESSONS:
    S = sel(L['id'])
    com = [p for p in S if p['perf']]
    poor = sum(p['perf'] == 'poor' for p in com)
    evd = {"parts": len(S), "marks": sum(p['marks'] for p in S),
           "sessions": len({p['slug'] for p in S}),
           "poor_rate": round(poor/len(com), 2) if com else None,
           "where": where(S) + f". Examiners' reports comment on {len(com)} of these parts; {poor} {'was' if poor==1 else 'were'} rated poorly answered."}
    S2 = sorted(S, key=lambda p: (p['difficulty'], p['marks'], ORDER.index(p['slug']), p['paper'], p['q']))
    practice = [{"paper": p['paper'], "slug": p['slug'], "q": p['q'], "marks": p['marks'], "difficulty": p['difficulty']} for p in S2]
    o = {"id": L['id'], "title": L['title'], "organising_idea": L['organising_idea'], "evidence": evd}
    for k in ["spot", "why_it_works", "method", "worked", "variations", "traps", "exam_technique", "reasoning_checks"]:
        o[k] = L[k]
    o["practice"] = practice
    out_lessons.append(o)
    # validation
    if len(L['worked']) < 2: errs.append((L['id'], 'fewer than 2 worked'))
    for w in L['worked']:
        tot = sum(int(n) for n in re.findall(r'\[(\d+)\]', w['question']))
        got = sum(1 for ln in w['lines'] if ln['mark'])
        for ln in w['lines']:
            if ln['mark'] not in ('M1','A1','B1','E1',''): errs.append((L['id'], 'bad mark', ln['mark']))
            if not ln['text'].strip(): errs.append((L['id'], 'empty line'))
        if tot != got: errs.append((L['id'], 'mark total', tot, got, w['question'][:50]))
    for tr in L['traps']:
        e = tr['evidence']; k = (e['paper'], e['slug'], e['q'])
        if k not in BYID: errs.append((L['id'], 'bad trap ref', k))
    for i, m in enumerate(L['method'], 1):
        if m['step'] != i: errs.append((L['id'], 'step numbering'))
    for p in practice:
        if (p['paper'], p['slug'], p['q']) not in BYID: errs.append((L['id'], 'bad practice ref', p))
    if len(L['reasoning_checks']) < 2: errs.append((L['id'], 'checks'))

# refs in free text like "P1 jun2019 7(c)" must exist
REF = re.compile(r'P([12]) (specimen|jun20\d\d|nov20\d\d) (\d+(?:\([a-z]+\))*(?:\([ivx]+\))?(?:\([a-z]\))?)')
def walk(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
QS = {}
for p in P: QS.setdefault((p['paper'], p['slug']), set()).add(p['q'])
nref = 0
for L in LESSONS:
    for s in walk({k: v for k, v in L.items()}):
        for mt in REF.finditer(s):
            pa, sl, q = int(mt.group(1)), mt.group(2), mt.group(3)
            nref += 1
            qs = QS.get((pa, sl), set())
            # a reference to a whole question (e.g. '7') is valid if any part starts with it
            if q not in qs and not any(x.startswith(q + '(') or x == q for x in qs):
                errs.append((L['id'], 'bad text ref', pa, sl, q))

# overview statistics (recomputed from the analysis files)
H = [p for p in P if p['difficulty'] == 3]
T = sum(p['marks'] for p in P)
def val(c):
    m = re.match(r'[A-Z]+(\d+)', c); return int(m.group(1)) if m else 1
pre = sum(sum(val(m['code']) for m in p['marking_points'][:-1]) for p in H)
hm = sum(p['marks'] for p in H)
cov = set()
for L in LESSONS:
    if L['id'] != 'hence-chains':
        cov |= {ID(p) for p in sel(L['id'])}
covh = cov | {ID(p) for p in sel('hence-chains')}
poorby = {}
for d in (1, 2, 3):
    c = [p for p in P if p['difficulty'] == d and p['perf']]
    poorby[d] = (sum(p['perf'] == 'poor' for p in c), len(c))
pat = json.load(open(f'{ROOT}/analysis/patterns.json'))['links_within_part_hard'][:5]
stats = {
 "total_parts": len(P), "total_marks": T,
 "hard_parts": len(H), "hard_marks": hm, "hard_share_of_marks": round(hm / T, 3),
 "hard_avg_marks": round(hm / len(H), 1), "hard_avg_steps": round(sum(p['steps'] for p in H) / len(H), 1),
 "hard_moves_share": {mv: round(sum(mv in p['moves'] for p in H) / len(H), 2) for mv in ['chain', 'algebra', 'model-translate', 'choose-method']},
 "hard_scaffolded_share": round(sum(p['scaffolded'] for p in H) / len(H), 2),
 "poor_rate_by_difficulty": {str(d): {"poor": a, "commented": b, "rate": round(a / b, 2)} for d, (a, b) in poorby.items()},
 "hard_marks_before_final_row": round(pre / hm, 2),
 "hard_topic_pairings_marks": [{"pair": f"{x['a_title']} + {x['b_title']}", "marks": x['value']} for x in pat],
 "lesson_coverage": {"parts_in_lessons_1_to_15": len(cov), "marks_in_lessons_1_to_15": sum(BYID[k]['marks'] for k in cov),
     "hard_parts_covered": sum(ID(p) in cov for p in H), "hard_marks_covered": sum(p['marks'] for p in H if ID(p) in cov),
     "hard_marks_covered_incl_hence": sum(p['marks'] for p in H if ID(p) in covh)},
}
s = stats
overview = {
 "summary": f"These 16 lessons teach the non-obvious ways AS topics join inside one exam part: a quadratic hiding in a trig or exponential equation, indices before calculus, calculus feeding a straight line, an integral that becomes an equation, forces feeding suvat across stages, and so on. They are built from every one of the {s['total_parts']} parts ({s['total_marks']} marks) of the 19 current H230 papers (specimen to June 2026; old-specification papers are not used).",
 "why_combinations_decide_the_hard_marks": [
  f"Difficulty-3 ('hard') parts are {s['hard_parts']} of {s['total_parts']} parts but carry {s['hard_marks']} of {s['total_marks']} marks ({round(100*s['hard_share_of_marks'])}%). They average {s['hard_avg_marks']} marks and {s['hard_avg_steps']} reasoning steps each, against about 3 marks for a standard part.",
  f"What makes them hard is joining, not new content: {round(100*s['hard_moves_share']['chain'])}% need a chain (one result feeding the next), {round(100*s['hard_moves_share']['algebra'])}% need non-trivial algebra inside another topic, {round(100*s['hard_moves_share']['model-translate'])}% need a context turned into equations and {round(100*s['hard_moves_share']['choose-method'])}% leave the method to you. Only {round(100*s['hard_scaffolded_share'])}% are scaffolded.",
  "The topic pairs carrying the most hard marks (analysis/patterns.json): " + '; '.join(f"{x['pair']} {x['marks']}" for x in s['hard_topic_pairings_marks']) + ".",
  f"Examiners rate hard parts poorly answered far more often: {s['poor_rate_by_difficulty']['3']['poor']} of {s['poor_rate_by_difficulty']['3']['commented']} commented difficulty-3 parts ({round(100*s['poor_rate_by_difficulty']['3']['rate'])}%), against {round(100*s['poor_rate_by_difficulty']['2']['rate'])}% at difficulty 2 and {round(100*s['poor_rate_by_difficulty']['1']['rate'])}% at difficulty 1. (docs/findings.md gives 57% / 32% / 17% from an earlier count; the figures here are recomputed from the current files.)",
  "An A cannot be reached without them: it needed between 73% (Nov 2020) and 99% (June 2019) of all the non-hard marks, and 85–92% in 2024–2025, with the A boundary rising to 107/150 (2025) and 109/150 (2026) (docs/findings.md).",
  f"But hard marks are not all-or-nothing: {round(100*s['hard_marks_before_final_row'])}% of the marks inside difficulty-3 parts sit before the final mark row. Knowing the combination gets you the method marks even when the last line goes wrong.",
  f"The 15 combination lessons (1–15) between them cover {s['lesson_coverage']['hard_parts_covered']} of the {s['hard_parts']} hard parts and {s['lesson_coverage']['hard_marks_covered']} of the {s['hard_marks']} hard marks; with the 'hence' lesson, {s['lesson_coverage']['hard_marks_covered_incl_hence']}. Overall they touch {s['lesson_coverage']['parts_in_lessons_1_to_15']} parts worth {s['lesson_coverage']['marks_in_lessons_1_to_15']} marks."
 ],
 "how_to_use": [
  "Learn the single topics first (the learning order in docs/combinations.md: algebra engine, coordinate geometry, trigonometry, exponentials and logs, calculus, vectors, statistics, mechanics). Each lesson assumes the separate pieces and teaches the join.",
  "Read a lesson in its order: the organising idea; 'spot' (the cues in the wording); 'why it works' (premises labelled as definitions, established results or empirical laws, then the argument, with ⚠ where something stops being true beyond AS); the method as numbered actions; the worked examples, where every written line is labelled with the mark it earns; then variations and traps.",
  "Do the reasoning checks before the practice: they test whether the idea is understood, not remembered.",
  "Then work through the practice list, which contains every real H230 part that needs the combination, easiest first (difficulty, then marks, then session). Mark each part against its real mark scheme.",
  "The exam-technique section is separate on purpose: it lists what the mark schemes reward and refuse for this kind of question, with the paper and question cited.",
  "Lessons overlap where questions do (a part can appear in several practice lists). The 'hence' lesson is the widest: it lists every follow-on part, because carrying a result forward is a skill in its own right."
 ],
 "evidence_definitions": {
  "parts": "Number of current-spec H230 parts (specimen to June 2026, both papers) that need the combination, selected from analysis/p*.json (moves, results_used, spec, context), analysis/knowmap (needs) and analysis/templates-assign.json, then checked by hand.",
  "marks": "Total marks of those parts.",
  "sessions": "Number of distinct exam sessions (specimen, June 2018 … June 2026) in which at least one such part appears.",
  "poor_rate": "Among those parts that an examiners' report comments on (reports exist for June 2018, June 2019, Nov 2020, June 2022–2025), the fraction rated 'poor' in analysis/examiners. null if none was commented on.",
  "where": "The spec topic (section title of each part's main spec code) the parts sit in, by marks."
 },
 "statistics": stats
}
doc = {"title": "Technique lessons: how topics combine in H230 exam questions",
       "spec": "OCR AS Level Mathematics A (H230), current specification only",
       "generated_from": ["analysis/p{1,2}-*.json", "analysis/knowmap/*.json", "analysis/templates-assign.json", "analysis/examiners/*.json", "analysis/patterns.json", "docs/combinations.md", "docs/findings.md"],
       "overview": overview, "lessons": out_lessons}
print('errors:', len(errs)); [print(e) for e in errs]
print('text refs checked:', nref)
if not errs:
    json.dump(doc, open(f'{ROOT}/data/techniques.json', 'w'), ensure_ascii=False, indent=1)
    for l in out_lessons: print(f"{l['id']:28s} parts {l['evidence']['parts']:3d} marks {l['evidence']['marks']:3d} sessions {l['evidence']['sessions']:2d} poor {l['evidence']['poor_rate']} worked {len(l['worked'])}")
    print(json.dumps(stats, indent=0)[:1500])
