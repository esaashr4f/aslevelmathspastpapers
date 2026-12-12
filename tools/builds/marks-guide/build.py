"""Build data/marks-guide.json: the 'How marks work' page as one ordered guide.
Each section uses only words defined in an earlier section. Numbers come from data/marks-method.json
(itself counted from the 19 mark schemes). Plain writing, no analogies (docs/plain-writing.md)."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
mm = json.load(open(os.path.join(ROOT, 'data', 'marks-method.json')))
sh = {r['type']: r for r in mm['how_marking_works']['mark_type_shares']['rows']}
TOTAL = mm['how_marking_works']['mark_type_shares']['total_marks']
pc = lambda t: round(sh[t]['share_percent'])
assert (pc('M'), pc('A'), pc('B'), pc('E')) == (35, 35, 28, 2)
ill = mm['how_marking_works']['worked_illustration']
assert ill['three_scripts'][2]['marks'].startswith('M1 A0')

L = lambda text, mark='', why='': {'text': text, 'mark': mark, 'why': why}

doc = {
 'title': 'How marks work',
 'intro': 'How your written answer is turned into marks, and what to write so you get every mark your maths deserves. Read it top to bottom once: each section only uses words explained in the sections before it. Then use section 8, the routine, on every question you practise.',
 'sections': [
  {'id': 'what-is-marked', 'title': 'What the examiner actually marks',
   'body': [
    'Each question is split into parts, such as 4(a) and 4(b). Each part shows its marks in square brackets, for example **[5]**.',
    'Those 5 marks are not given for “the answer” as a whole. Each one is given for one specific line the examiner expects to see on your page. The list of those lines is the **mark scheme**: a document OCR writes for every paper, telling examiners exactly what earns each mark.',
    'Here is a real example. Paper 1, June 2022, question 4(b), was worth 5 marks: solve 5 sin x − 1 = 2cos²x for 0° ≤ x ≤ 360°, with detailed reasoning (every step shown). The mark scheme gave its 5 marks for these 5 lines:',
   ],
   'lines': [
    L('5 sin x − 1 = 2(1 − sin²x)', 'M1', 'replacing cos²x by 1 − sin²x'),
    L('2sin²x + 5 sin x − 3 = 0, so (2 sin x − 1)(sin x + 3) = 0', 'M1', 'solving the quadratic by factorising'),
    L('sin x = 0.5', 'A1', 'the correct value (marked A1ft: follow-through allowed)'),
    L('sin x = −3 has no solutions, since sin x is always between −1 and 1', 'B1', 'rejecting the impossible value, with a reason'),
    L('x = 30°, 150°', 'A1', 'both angles, and no extra ones'),
   ],
   'after': ['Five lines, five marks. **If a line is not on your page, its mark cannot be given**, even if your final answer is right. That single fact explains almost everything else on this page.']},

  {'id': 'mark-types', 'title': 'The four kinds of mark',
   'body': ['Every mark in a mark scheme has a code such as M1 or A1. The letter says what kind of mark it is. The number counts marks: M1 means one method mark was given, M0 means it was not.'],
   'table': {'head': ['Code', 'Name', 'What it is given for', 'Share of all marks'],
             'rows': [
              ['M', 'Method mark', 'Using a correct method on this question, shown on the page. It is still given if you then make an arithmetic slip.', f'{pc("M")}%'],
              ['A', 'Accuracy mark', 'A correct value. It is only given if the M mark before it was earned.', f'{pc("A")}%'],
              ['B', 'Independent mark', 'A correct fact or value on its own, whatever method you used, for example a stated hypothesis or a point read off a graph.', f'{pc("B")}%'],
              ['E', 'Explanation mark', 'A correct reason or conclusion written in words.', f'{pc("E")}%'],
             ]},
   'after': [
    f'Counted over all {TOTAL:,} marks in the 19 past papers. M and A marks together are **{pc("M") + pc("A")}%** of the exam, and both need your method written down. So how you write decides most of your score, not only whether the final number is right.',
    'Two more rules connect the marks:',
   ],
   'list': [
    '**A needs M.** A correct answer reached with no visible method, or a wrong method, gets no A mark when the method has to be shown (see section 4).',
    '**Follow-through.** Where the scheme writes **ft**, you can still earn the mark for correct work that uses your own wrong answer from earlier. So never give up on part (c) because your answer to (b) looks wrong: use your value and carry on.',
    '**Dependent marks.** A mark written M1dep* (or dM1) is only given if the earlier mark labelled with a star * was given. Most M marks are not dependent, so if you get stuck after the first step, the next method mark is usually still available.',
   ]},

  {'id': 'why-write-method', 'title': 'Why you write the method even when you know the answer',
   'body': ['This example was written for this page. The question: find, to 3 significant figures, the positive root of x² − 4x − 3 = 0. It is worth 2 marks: M1 for the method, A1 for the answer. Three students answer it:'],
   'table': {'head': ['What the student wrote', 'Marks', 'Why'],
             'rows': [[s['script'], s['marks'].replace('/', ' out of '), w] for s, w in zip(ill['three_scripts'], [
              'Correct. The word “Find” allows an answer from the calculator with no working, so a correct answer is taken to include the method.',
              'Wrong, and there is no method to give a mark for.',
              'The formula was used correctly on this equation, so M1 is given. Only the last calculation slipped (the true value is 4.65), so only the A1 is lost.'])]},
   'after': ['Writing the method turns a 0 into a 1 whenever your final number goes wrong. It costs about 30 seconds. **In any part worth 2 or more marks, write the method, not only the answer.**']},

  {'id': 'command-words', 'title': 'How much working each question needs',
   'body': ['The first word of a part, the **command word**, tells you how much working must be written. Some parts also print the sentence “In this question you must show detailed reasoning”, shortened to **DR**. From the least working to the most:'],
   'table': {'head': ['The part says', 'What you must write'],
             'rows': [
              ['State, Give, Write down', 'Only the answer. No working or reason is needed. Usually 1 B mark per item.'],
              ['Find, Calculate, Solve', 'A correct answer alone can score full marks, and the calculator may do the work. But a wrong answer alone scores 0, so write the method anyway (section 3).'],
              ['Sketch', 'A graph, not to scale, showing the main features: where it crosses the axes, turning points, and what happens for large x.'],
              ['Explain, Comment, Suggest', 'One specific point per mark, written about the situation in the question (the people, cars or days it describes), not a general statement.'],
              ['Hence', 'You must use the result you have just found. A different method, even a correct one, can score 0.'],
              ['Hence or otherwise', 'Any correct method scores. Using the previous result is usually quicker.'],
              ['Determine', 'Every result justified: method lines, conditions and reasons. Treat it like DR.'],
              ['Show that, Verify', 'The answer is printed in the question, so the marks are for the steps that reach it. Every step, including the line just before the printed answer, then the answer exactly as printed.'],
              ['Prove, Disprove', 'A complete argument: say what each letter stands for, do correct algebra, and end with a conclusion sentence. Checking examples never proves a general statement; one example that fails does disprove one.'],
              ['Detailed reasoning (DR)', 'Every step on the page by a method you could do by hand: factorise, use the formula, complete the square, use logs. An answer from the calculator alone scores 0, even if it is correct.'],
             ]},
   'after': ['Real example: in Paper 1, June 2022, question 4 carried DR. Students who reached 2sin²x + 5 sin x − 3 = 0 and then wrote down the solutions without factorising or using the formula lost a method mark, though their answers were right. Others lost the B mark for not saying why sin x = −3 is impossible. “Show that”, proofs and explanations have their own page: [Show that, proofs, explanations](#exam-writing).']},

  {'id': 'setting-out', 'title': 'How to set out working',
   'body': ['Setting out means arranging your lines so the examiner can find each marked line quickly. These rules make every M and A mark visible:'],
   'list': [
    '**One step per line**, written under each other with the = signs lined up.',
    '**Rule, then numbers, then value.** Write the rule or formula, then the same line with this question’s numbers put in, then work it out. The line with the numbers in is usually the M mark.',
    '**Label each result**: dy/dx = …, AB = …, P(X ≥ 8) = …, T = … (tension).',
    '**Keep exact or full values until the last line.** Keep fractions, surds (such as √7) and ln 3 as they are, or store the full calculator value. Round only the final answer.',
    '**Put the final answer on its own line**, in the form the question asks for, with units.',
    '**Draw a labelled diagram** in mechanics (every force, its direction, which way is positive) and in geometry and vectors.',
    '**Give reasons as short sentences** using “so” or “since”, for example: sin x = −3 has no solutions, since −1 ≤ sin x ≤ 1.',
   ],
   'example_title': 'A set-out answer, with the mark each line earns',
   'example_question': 'Find the coordinates of the stationary point on the curve y = x² − 8x + 21, and show that it is a minimum. [4 marks]',
   'lines': [
    L('dy/dx = 2x − 8', 'B1', 'the derivative, labelled'),
    L('At a stationary point dy/dx = 0, so 2x − 8 = 0, so x = 4', 'M1', 'the rule written, then used'),
    L('y = 4² − 8(4) + 21 = 5, so the stationary point is (4, 5)', 'A1', 'both coordinates, as asked'),
    L('d²y/dx² = 2 > 0, so (4, 5) is a minimum', 'B1', 'the test, with the conclusion in words'),
   ],
   'after': ['This layout is typical of how such a question is marked; the exact codes vary between papers. What does **not** count as working: a formula quoted but never used with numbers, saying what you plan to do without doing it, and numbers that appear from the calculator with no line saying what they are.']},

  {'id': 'accuracy', 'title': 'Accuracy, exact answers and notation',
   'list': [
    '**3 significant figures** unless the question asks for something else. Significant figures are counted from the first digit that is not zero: 4.6458 is 4.65 to 3 s.f., and 0.004562 is 0.00456.',
    '**Exact** means no rounding at all: √7, 2/3, ln 2 or π/3, not 2.65 or 0.667. If the question says “exact”, a decimal scores no A mark.',
    '**Use g = 9.8** for gravity in every mechanics question, unless the question says otherwise.',
    '**Give every solution in the range asked** (for example both 30° and 150°), reject impossible ones with a reason, and add no extra ones.',
    '**Answer exactly what is asked**: the term, not just its coefficient; y = …, not just an expression; both coordinates; the vector, not its length; + c on an indefinite integral.',
    '**Write maths notation, not calculator notation:**',
   ],
   'table': {'head': ['Write', 'Not'], 'rows': [[r['write'], r['not']] for r in mm['setting_out_working']['notation_table']]}},

  {'id': 'crossing-out', 'title': 'Mistakes, second attempts and extra work',
   'list': [
    '**If you redo a part, put one neat line through the attempt you reject**, so it can still be read. If two different answers are left standing, the examiner marks the last one, not the better one.',
    '**Once you have written the answer asked for, stop.** Extra working after a correct answer is ignored (schemes write **isw**, “ignore subsequent working”), but changing the answer can lose the mark.',
    '**Copy the numbers carefully.** Misreading a number in the question usually costs about 1 mark. Miscopying one of your own lines can cost every A mark after it.',
    '**If you run out of space**, continue elsewhere and label it, for example “Q7(b) continued”.',
   ]},

  {'id': 'routine', 'title': 'The routine for every part',
   'body': ['Do these steps in this order on every part you practise, until they are automatic. Each one is here because skipping it cost real students marks.'],
   'list': [
    '**Read the whole part, then its last line twice.** Underline the command word, any DR sentence, the word “exact”, the accuracy asked, the units, the range of values (such as 0° ≤ x < 360°) and the form asked (such as y = mx + c).',
    '**Decide how much working is needed** from the command word (section 4).',
    '**Look at the marks.** They count the lines the examiner wants: 1 or 2 marks means one or two facts; 4 to 6 marks means a chain of set-up, method, middle result, answer and conclusion. If the part says “Hence”, start from the previous part.',
    '**Plan in one line**: what you are finding, and which rule connects it to what you are given. Draw a diagram for mechanics, geometry, vectors and probability.',
    '**Write it out**: rule, numbers, value, one step per line, each result labelled (section 5).',
    '**Keep full values** until the final line.',
    '**Solve completely**: both ± roots, every angle in the range, every stage of a motion. Then reject what is impossible, with a reason.',
    '**Answer in the form asked**, with units and the right accuracy (section 6).',
    '**Write the conclusion in words** when the part asks for a decision, a proof, a show-that, a comparison or an answer about the situation.',
    '**Check**: reread the last line of the question against your final line, and check one number a second way (substitute it back, or re-enter it on the calculator).',
    '**If stuck, write what you can** (the set-up line, the method with your own values), move on, and come back at the end.',
   ],
   'after': ['**Timing:** 75 marks in 90 minutes is 1.2 minutes per mark, so a 5-mark part should take about 6 minutes.']},

  {'id': 'scheme-words', 'title': 'Short forms you will see in mark schemes',
   'body': ['When you mark your own practice papers, the mark schemes use these short forms. You only need them for reading mark schemes, not for the exam itself.'],
   'table': {'head': ['Short form', 'Meaning'],
             'rows': [
              ['ft', 'Follow-through: the mark can be given for correct work using your own earlier wrong answer.'],
              ['dep*, dM1', 'Dependent: only given if the earlier starred (*) mark was given.'],
              ['AG', 'Answer given: the answer is printed in the question, so the mark is for the working that reaches it.'],
              ['isw', 'Ignore subsequent working: once the correct answer is written, later work is not marked.'],
              ['soi', 'Seen or implied: given if the step is written, or if a later correct line shows it was done.'],
              ['BC', 'By calculator: the value may come straight from a calculator function with no working.'],
              ['awrt', 'Answers which round to: any answer that rounds to the stated value scores.'],
              ['cao', 'Correct answer only: exactly this answer, with no follow-through.'],
              ['oe', 'Or equivalent: any equivalent form is accepted.'],
              ['www', 'Without wrong working: the answer only scores if no wrong working led to it.'],
              ['SC', 'Special case: a fixed partial mark for a named incomplete answer, such as “answer only: SC B1”.'],
              ['AO1, AO2, AO3', 'Assessment objective: the kind of skill a mark tests. AO1 is using standard methods, AO2 is reasoning and explaining, AO3 is solving problems and modelling real situations.'],
             ]}},

  {'id': 'next', 'title': 'Where to go next',
   'body': [
    '[Show that, proofs, explanations](#exam-writing): how to write the answers where the working is the whole point.',
    '[Near misses](#exam-nearmiss): the checklist of how real students lost marks on questions they could do.',
    '[Wording drill](#learn-wording): the exact sentences for hypotheses, conclusions and criticisms of a model.',
    'The full evidence behind this page, with every OCR marking rule and the real mark-scheme references, is in the reference section below.',
   ]},
 ],
}
for s in doc['sections']:
    assert s.get('body') or s.get('list') or s.get('table'), s['id']
out = os.path.join(ROOT, 'data', 'marks-guide.json')
json.dump(doc, open(out, 'w'), indent=1, ensure_ascii=False)
open(out, 'a').write('\n')
print('wrote', out, len(doc['sections']), 'sections')
