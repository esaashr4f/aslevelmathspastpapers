import json, re, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-aslevelmathspastpapers/06528482-8a85-5c0f-b779-02ca85e5f239/scratchpad')
from gloss import Glosser, walk_apply, fix_refs, R, plainify

F = R + 'marks-method.json'
d = json.load(open(F))
nm = json.load(open(R + 'nearmiss-guide.json'))
TRAP = {t['id']: t['title'] for c in nm['chapters'] for t in c['traps']}


def ins_first(dct, key, val):
    items = list(dct.items())
    dct.clear()
    dct[key] = val
    for k, v in items:
        if k != key:
            dct[k] = v


def plain_ids(s):
    s = re.sub(r"'hence-route', 'fp-method' and 'factor-theorem-not-division' traps in data/nearmiss-guide\.json",
               "the near misses '%s', '%s' and '%s' in the Near misses guide" % (TRAP['hence-route'], TRAP['fp-method'], TRAP['factor-theorem-not-division']), s)
    s = re.sub(r"(?:nearmiss )?trap '([a-z0-9-]+)'", lambda m: "near miss '%s'" % TRAP[m.group(1)] if m.group(1) in TRAP else m.group(0), s)
    s = s.replace('(from data/nearmiss-guide.json)', "(from the Near misses guide in this app)")
    s = s.replace('(data/nearmiss-guide.json)', "(from the Near misses guide in this app)")
    s = s.replace('from data/nearmiss-guide.json', "from the Near misses guide in this app")
    s = s.replace('data/nearmiss-guide.json', "the Near misses guide")
    s = s.replace('(58 parts, analysis/examiners/*.json)', '(58 parts)')
    s = s.replace('(analysis/examiners/*.json: per-part \'misconceptions\' and each report\'s misconceptions box)', "(both the comments on single parts and each report's summary of misconceptions)")
    s = s.replace('analysis/examiners/*.json', "the examiners' reports")
    s = s.replace("'incomplete-solution'", "'incomplete solution'")
    s = s.replace('(table command_words below)', '(see the command-word table in section 2)')
    s = s.replace('(see setting_out_working.command_words)', '(see the command-word table in section 2)')
    s = s.replace('(More layouts: show_that.worked_examples.)', '(More layouts: the worked examples in section 5.)')
    s = s.replace(', listed in real_cases.', ', listed in the real cases below.')
    s = s.replace('computed in how_marking_works', 'worked out in section 1')
    s = s.replace('(analysis command_word counts)', '(counted from the command words of all 531 parts)')
    s = s.replace('analysis/p*.json', 'the analysis of the 19 papers')
    return s


# ---------- page head ----------
d['about'] = ("This page explains how your written answers are turned into marks, and what to write so that every mark your maths deserves is actually given. "
              "It is for OCR AS Level Mathematics A, whose exam code is H230. "
              "The exam has two papers. Each paper has questions, each question has parts such as 4(b), and each part is worth a stated number of marks. "
              "For every paper OCR publishes a mark scheme: the document that tells examiners exactly what each mark is for. "
              "Everything here comes from all 531 parts (1,425 marks) of the 19 H230 papers, from the specimen (the sample paper OCR published before the first real exam) to June 2026. "
              "It also uses the mark schemes and the examiners' reports, which are written after marking and describe what real students got wrong. "
              "This is exam technique, kept separate from the mathematics. Learn a topic first; then use this page so the examiner can see every mark you have earned.")
d['how_to_use'] = [
    "Read section 0 (the glossary of marking words) and section 1 (how marking works) once. Every later section is built on them.",
    "Use section 2 (setting out working) and section 4 (the routine for every part) on every question you practise.",
    "Use sections 5 to 7 when a part says 'Show that', 'Prove' or 'Explain'. Use sections 8 and 9 when you look back at a mark you lost. Use section 10 before you leave any part.",
    "Examples marked 'Original' were written for this page, and every number in them was checked by computer. A reference such as 'P1 June 2022 4(b)' points to a real exam part: Paper 1, the June 2022 exam, question 4, part (b).",
    "Each section ends with a reasoning problem. It asks you to apply the section's logic to a new case, rather than repeat a fact.",
]

OPEN = {
 'how_marking_works': [
    "An exam answer is not marked as a whole, right or wrong. Each part carries a number of marks, printed in square brackets such as [5]. Each of those marks is given for one specific thing on your page.",
    "The mark scheme is the list of those specific things. OCR writes one for each paper, telling examiners what earns each mark, and publishes it after the exam.",
    "Every mark has a code. The letter says what kind of mark it is. The digit counts marks: M1 is one method mark given, and M0 means it was not given.",
    "M marks are method marks: given for a correct method applied to this question, even if the arithmetic then slips. A marks are accuracy marks: given for a correct value, and only if the M mark they depend on was earned.",
    "B marks are independent marks: given for a correct fact or result on its own. E marks are explanation marks: given for a correct reason or conclusion written in words.",
    "Next to each mark the scheme names an AO (assessment objective): the kind of skill the mark tests. AO1 is using standard methods, AO2 is reasoning and communicating, and AO3 is problem solving and modelling.",
    "Every scheme opens with lettered general instructions (a, b, c, …), the rules all examiners must follow. This page cites them as 'instruction c' and so on.",
    "Some parts print the sentence 'In this question you must show detailed reasoning'. Schemes shorten it to DR. In a DR part an answer with no written working can score 0 even when it is correct, because the working is what is being tested.",
    "Why this section matters: about 70% of all marks are M or A marks, and both need method you can see on the page. So how you write decides most of your score, not only whether the final number is right.",
 ],
 'setting_out_working': [
    "Working is every line you write between the question and the answer: the rule you use, the numbers put into it, and each step of algebra.",
    "Setting out means arranging those lines so an examiner can find each one quickly.",
    "It matters because an examiner can only give a method mark for a step written on the page, or one the scheme allows to be implied by a later correct line. Steps done in your head or on a calculator cannot earn it.",
    "Command words are the instruction words at the start of a part, such as 'Find', 'Determine' or 'Show that'. They decide how much working must be written, so this section goes through each one.",
 ],
 'universal_routine': [
    "A routine is a fixed list of checks you do in the same order every time.",
    "This one turns sections 1 and 2 into steps you can follow on any part, from a 1-mark 'State' to a 10-mark 'Show that'.",
    "Each step is here because skipping it cost real students marks. The counts with each step give the number of real exam parts where that happened.",
 ],
 'show_that': [
    "A 'Show that' part prints the answer for you, for example 'Show that x = 3'. Your job is to write the working that leads from the question to that printed answer.",
    "Mark schemes label the final mark of such a part AG, short for 'answer given'.",
    "Everyone can see the printed answer, so writing it down proves nothing. All the marks are for the steps. Every step must therefore be written, including the one just before the answer.",
 ],
 'explain': [
    "Some parts ask for words, not a number: 'Explain why…', 'Interpret…', 'Comment on…', 'State…'.",
    "To interpret a result means to say what it means in the real situation of the question. 'In context' means using that situation's own words (people, cars, days), not only symbols.",
    "These marks are usually B marks (one mark for one correct idea) or E marks (explanation marks, for a reason or conclusion in words). Each mark is for one specific idea that the mark scheme names.",
    "This matters because a vague sentence that would fit any question scores nothing, even when it is true. The examiner needs the one idea the scheme lists.",
 ],
 'proof': [
    "A proof is a written argument that shows a statement is true in every case it covers, not only in the cases you tried.",
    "Each line must follow from a definition (an agreed meaning, such as 'an even number is 2n for a whole number n'), a result already proved, or an earlier line.",
    "At AS level there are three methods. Proof by deduction: general algebra starting from definitions. Proof by exhaustion: checking every case in a finite list. Disproof by counter-example: one case where the statement fails.",
    "The marks sit on the setup, the algebra, the final form, the reason that form proves the claim, and a concluding sentence. A missing link is a missing mark.",
 ],
 'incomplete': [
    "An incomplete solution stops before the end, or leaves out a line the mark scheme needs, even though everything written is correct.",
    "It costs a lot for two reasons. The last mark is usually for the final answer or conclusion. And many marks are dependent: they can only be given if an earlier mark was earned.",
 ],
 'misconceptions': [
    "A misconception is a wrong idea that feels right, so a student uses it with confidence and does not notice the error.",
    "Each entry here is one that the examiners' reports (written after marking, about real students' answers) say students actually held.",
    "Each gives the wrong idea, the correct idea, the reasoning that shows why the correct idea is true, a test question, and the exam parts where it happened.",
 ],
 'end_of_part_check': [
    "A part is one lettered piece of a question, such as 4(b). The end-of-part check is a short list of things to look at before you move on from each part.",
    "Each check is here because forgetting it cost real students marks. The counts with each check say how many real exam parts it would have protected.",
 ],
}
for k, v in OPEN.items():
    ins_first(d[k], 'in_plain_words', v)

# evidence tables: add the near-miss title beside its id
def add_titles(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'evidence' and isinstance(v, list) and v and all(isinstance(x, dict) and 'trap' in x for x in v):
                o[k] = [dict([('near_miss', TRAP.get(x['trap'], x['trap']))] + list(x.items())) for x in v]
            else:
                add_titles(v)
    elif isinstance(o, list):
        for x in o:
            add_titles(x)
add_titles(d)

PROTECT = {'write', 'script', 'text', 'line', 'question', 'printed_result', 'line_before_the_result', 'scheme', 'scheme_notes',
           'scheme_allows', 'scheme_refuses', 'refused', 'refused_wordings', 'refused_in_schemes', 'accepted', 'mark', 'marks', 'code',
           'command_word', 'word', 'title', 'term', 'name', 'trap', 'near_miss', 'refs', 'ref', 'evidence_refs', 'slug', 'q', 'id', 'type',
           'source', 'score', 'result', 'not', 'frame', 'performance', 'area', 'ao', 'lost', 'scores', 'kind', 'awarded_for', 'in_plain_words'}

for k in list(d.keys()):
    if k in ('title', 'sources', 'ref_format', 'counts', 'glossary'):
        continue
    v = d[k]
    if isinstance(v, str):
        d[k] = fix_refs(plain_ids(v))
    else:
        walk_apply(v, lambda s: fix_refs(plain_ids(s)), {'refs', 'ref', 'slug', 'q', 'trap', 'id'})

total = 0
for k in list(d.keys()):
    if k in ('title', 'sources', 'ref_format', 'counts', 'glossary'):
        continue
    if isinstance(d[k], str):
        d[k] = plainify(d[k])
    else:
        walk_apply(d[k], plainify, PROTECT - {'in_plain_words'})
head = Glosser()
for s in d['how_to_use']:
    pass
for k in list(d.keys()):
    if k in ('title', 'about', 'how_to_use', 'sources', 'ref_format', 'counts', 'glossary'):
        continue
    g = Glosser()
    v = d[k]
    if isinstance(v, dict) and 'in_plain_words' in v:
        for s in v['in_plain_words']:
            g.define(s)
    if isinstance(v, list) and all(isinstance(x, str) for x in v):
        d[k] = [g.gloss(x) for x in v]
    else:
        walk_apply(v, g.gloss, PROTECT)
    total += g.added
    print(k, g.added, sorted(g.seen))
json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
print('glosses', total)
