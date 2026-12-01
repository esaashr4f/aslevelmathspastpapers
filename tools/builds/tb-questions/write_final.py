import json, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, 'questions.draft.json')))
c = d['comparison']
T = {r['type']: r for r in c['types']}
Df = {r['difficulty']: r for r in c['difficulty']}
M = {r['move']: r for r in c['moves']}
d['sampling'] = (
    "Scope: global pages 12-749 (chapters 1-22, 4 cross-topic review exercises, AS practice papers 1-2 on 746-749); answers, worked solutions, "
    "Gateway, Focus-on and LDS-guide pages excluded. Units: one item per WORKED EXAMPLE (all found, multi-part examples tagged by their most "
    "demanding part); ORDINARY EXERCISES: one item per numbered question (sub-parts a, b, ... merged; drills of repeated sub-parts tagged as one item), "
    "every question when the exercise has <=6 questions, otherwise the odd-numbered questions 1, 3, 5, ...; MIXED PRACTICE, REVIEW and PRACTICE "
    "PAPERS: one item per smallest printed part, like the exam files. Method: questions were segmented from the text layer (text/textbook), and "
    "type/moves/difficulty were assigned by keyword and structure rules using the docs/schema-analysis.md lists, with chapter/section giving the topic "
    "moves; ~95 exam-style items were then checked and corrected by hand. Maths is missing from the text layer, so tags rest on the wording. "
    "The same rules applied to the exam question papers agree with the human exam tags on type for 64% of parts and on difficulty for 52% "
    "(93% within one level), and rate exams slightly easier than the human tags (see comparison.calibration). "
    "marks_style = true for practice-paper parts (printed marks) and parts reproduced from a cited OCR paper; dr = the item or its exercise "
    "requires detailed reasoning.")
c['basis'] = ("Book shares are % of items (count). Exam shares: exam_marks_pct = analysis/stats.json (by marks); exam_parts_pct = % of the 531 "
              "parts in analysis/p*.json (human tags, by count); exam_auto_parts_pct = the same rules as the book applied to 357 exam parts whose "
              "text could be aligned (same-rater, like-for-like). book_exam_style = mixed practice + review + practice papers. Move shares split "
              "each item's weight across its moves (as stats.py); *_present_pct = % of items carrying that move.")
f = []
f.append("Difficulty: the book's practice is weighted to routine one-step items: %.0f%% of book items are difficulty 1 vs %.0f%% of exam parts "
         "and %.0f%% of exam marks; difficulty 2 is %.0f%% vs %.0f%% of parts and %.0f%% of marks. Rated by the same rules, the exam-style "
         "sections (mixed practice/review/papers: %.0f/%.0f/%.0f%%) match exams part-for-part (%.0f/%.0f/%.0f%%), so the gap is mostly that "
         "real papers put a quarter of their marks (%.0f%%) on long difficulty-3 parts, while worked examples and mixed practice are 52%%/57%% difficulty 1."
         % (Df['1']['book_all_pct'], Df['1']['exam_parts_pct'], Df['1']['exam_marks_pct'], Df['2']['book_all_pct'], Df['2']['exam_parts_pct'],
            Df['2']['exam_marks_pct'], Df['1']['book_exam_style_pct'], Df['2']['book_exam_style_pct'], Df['3']['book_exam_style_pct'],
            Df['1']['exam_auto_parts_pct'], Df['2']['exam_auto_parts_pct'], Df['3']['exam_auto_parts_pct'], Df['3']['exam_marks_pct']))
verbal = ['interpret', 'model-evaluate', 'explain', 'state', 'data-read']
f.append("Words, not working: interpret/model-evaluate/explain/state/data-read are %.0f%% of exam parts (%.0f%% with the book's own rules) but "
         "only %.0f%% of book items (%.0f%% in the exam-style sections). Interpret-in-context is %.1f%% of book items vs %.1f%% of exam parts; "
         "model-evaluate %.1f%% vs %.1f%%; the interpret-context move appears in %.0f%% of exam parts vs %.0f%% of book items."
         % (sum(T[t]['exam_parts_pct'] for t in verbal), sum(T[t]['exam_auto_parts_pct'] for t in verbal), sum(T[t]['book_all_pct'] for t in verbal),
            sum(T[t]['book_exam_style_pct'] for t in verbal), T['interpret']['book_all_pct'], T['interpret']['exam_parts_pct'],
            T['model-evaluate']['book_all_pct'], T['model-evaluate']['exam_parts_pct'], M['interpret-context']['exam_parts_present_pct'],
            M['interpret-context']['book_all_present_pct']))
f.append("Statistics is under-practised: 15%% of book items (18%% of the exam-style sections) vs 24.5%% of exam parts and 18%% of exam marks; "
         "hypothesis tests are %.1f%% of book items vs %.1f%% of exam marks (tests are few, high-mark parts), and no item in scope uses Large Data "
         "Set data, while 46 exam parts (8.7%%) do. Mechanics is the opposite: 20%% of book items vs 15%% of exam parts/16%% of marks."
         % (T['hypothesis-test']['book_all_pct'], T['hypothesis-test']['exam_marks_pct']))
f.append("Detailed reasoning (DR): %.1f%% of book items vs %.1f%% of exam parts. The book's DR instructions cover just 8 exercises "
         "(3F, 7A Q6-11, 7B, 7C, 10E, 10F, Mixed practice 3 and 7) plus two Review 1 questions. Apart from one statistics worked example "
         "(WE 16.7) there is no DR practice outside algebra, logs and trig, yet real papers also set DR on integration (5 parts), vectors, "
         "binomial-distribution and kinematics parts."
         % (c['dr_pct']['book_all'], c['dr_pct']['exam_parts']))
f.append("Show that: %.1f%% of book items vs %.1f%% of exam parts and %.1f%% of exam marks. Worked examples almost never model an "
         "answer-given part (%.1f%%), while the review exercises are rich in them (%.1f%%)."
         % (T['show-that']['book_all_pct'], T['show-that']['exam_parts_pct'], T['show-that']['exam_marks_pct'], T['show-that']['worked-example_pct'],
            T['show-that']['review_pct']))
f.append("Scaffolded 'hence' chains: %.0f%% of book items use an earlier result (%.0f%% of exam-style parts) vs %.0f%% of exam parts by the human tags. "
         "With the book's own rules the exam figure is %.0f%%, so the exam-style sections are in line, but worked examples and exercises "
         "rarely practise building on a previous part."
         % (M['hence-use']['book_all_present_pct'], M['hence-use']['book_exam_style_present_pct'], M['hence-use']['exam_parts_present_pct'],
            M['hence-use']['exam_auto_present_pct']))
f.append("Proof is better covered in the book than the exams need: prove items are %.1f%% of book items vs %.1f%% of exam parts and %.1f%% of marks "
         "(chapter 1 and trig identities). Sketch items are in line (%.1f%% vs %.1f%% of parts)."
         % (T['prove']['book_all_pct'], T['prove']['exam_parts_pct'], T['prove']['exam_marks_pct'], T['sketch']['book_all_pct'], T['sketch']['exam_parts_pct']))
f.append("Real past-paper content is old-spec only: 105 items (40 questions) are cited from legacy OCR papers 4721-4733 (2007-2013, the pre-2017 "
         "C1/C2/M1/S1 units), none from H230. The two AS practice papers (40 parts, 150 marks) are the only fully exam-formatted practice, "
         "so the book alone gives little practice in reading H230 command words such as 'Determine' or 'In this question you must show detailed reasoning'.")
f.append("Caveat: tags come from the text layer with maths missing and from rules checked by hand only for exam-style items. Where the book-vs-exam gap "
         "shrinks under same-rater scoring (calculate %.0f%% vs %.0f%% human / %.0f%% same-rater; hence-use; interpret-context), treat it as partly "
         "a method effect. Differences that survive both comparisons (verbal/context types, statistics and LDS, DR, marks concentrated in hard parts) are robust."
         % (T['calculate']['book_all_pct'], T['calculate']['exam_parts_pct'], T['calculate']['exam_auto_parts_pct']))
c['findings'] = f
R = '/home/user/aslevelmathspastpapers/analysis/textbook/questions.json'
json.dump(d, open(R, 'w'), indent=1, ensure_ascii=False)
x = json.load(open(R))
assert len(x['items']) == sum(x['summary']['by_source'].values())
print(len(x['items']), x['summary']['by_source'])
for s in f: print('-', s)
