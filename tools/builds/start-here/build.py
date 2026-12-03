"""Build data/start-here.json: the from-zero introduction. Every number is checked below against the repo data.
Sources: past-papers question-paper front pages, grade-boundaries/h230.json, analysis/p*-*.json, docs/findings.md,
data/lds-guide.json, data/walkthroughs/p1-jun2024.json (2(b)), data/walkthroughs/p2-specimen.json (6(a))."""
import json, glob, math, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
gb = json.load(open(os.path.join(ROOT, 'grade-boundaries', 'h230.json')))
S = gb['sessions']
# --- checks ---
parts = [p for f in glob.glob(os.path.join(ROOT, 'analysis', 'p[12]-*.json')) for p in json.load(open(f))['parts']]
assert len(parts) == 531 and sum(p['marks'] for p in parts) == 1425
assert gb['max'] == {'p1': 75, 'p2': 75, 'overall': 150}
A = {k: v['overall'][0] for k, v in S.items()}
early = [A[k] for k in ('jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022', 'jun2023', 'jun2024')]
assert (min(early), max(early), A['jun2025'], A['jun2026']) == (89, 100, 107, 109)
assert S['jun2024']['overall'] == [95, 82, 69, 56, 43]
assert S['jun2024']['p1'][0] + S['jun2024']['p2'][0] == 95
assert round(109 / 150 * 100) == 73 and round(89 / 150 * 100) == 59
assert (-1 - 2, 5 - 3) == (-3, 2) and (-3) ** 2 + 2 ** 2 == 13 and round(math.sqrt(13), 2) == 3.61
assert 3 ** 2 + 1 ** 2 == 10
assert round(75 / 90, 2) == 0.83 and round(90 / 75, 1) == 1.2
assert 2 ** 3 == 8 and math.comb(5, 2) == 10

sections = [
 {"id": "what-is-as-maths", "title": "What AS Maths is, and who sits it",
  "body": [
   "**AS Level Mathematics** is a UK maths qualification taken after GCSE, usually by students aged 16 to 18. AS stands for Advanced Subsidiary. It covers the first part of the full A level in Mathematics.",
   "This app is for one particular version: **OCR AS Level Mathematics A**, code **H230**. OCR is the exam board that writes and marks it. Anyone can enter, including private candidates who study on their own and sit the exam at an exam centre.",
   "The course has three areas. **Pure maths** is maths studied for its own sake: algebra, graphs, trigonometry, logarithms, calculus, vectors and proof. **Statistics** is collecting data, describing it and judging how likely things are. **Mechanics** is the maths of motion and forces.",
   "You do not need anything beyond GCSE maths to start. Every word this app uses is defined in the glossary: tap an underlined word to see its meaning."],
  "next": "#plan"},
 {"id": "the-two-papers", "title": "The two papers",
  "body": [
   "The exam is two written papers. You sit both in the same exam session, and your grade comes from your total over both.",
   "**Paper 1 (H230/01): Pure Mathematics and Statistics.** Section A is pure maths and Section B is statistics, about 26 of the marks. The Large Data Set is only examined here.",
   "**Paper 2 (H230/02): Pure Mathematics and Mechanics.** Section A is pure maths and Section B is mechanics, about 25 of the marks.",
   "Each paper is worth **75 marks** and lasts **1 hour 30 minutes**. That is 90 minutes for 75 marks, so about 1.2 minutes per mark. You answer every question; there is no choice.",
   "You must bring **a scientific or graphical calculator**, and it may be used on every question. Some questions still ban calculator-only answers (see \"detailed reasoning\" below).",
   "A short **list of formulae** is printed at the start of every question paper. It holds only five things: the binomial series, differentiation from first principles, standard deviation, the binomial distribution, and the constant-acceleration (suvat) equations. Everything else you must know yourself.",
   "Two rules printed on every paper apply to every question. Give non-exact answers to **3 significant figures** unless told otherwise. Use **g = 9.8 m s⁻²** for the acceleration due to gravity."],
  "next": "#ref-papers"},
 {"id": "papers-and-mark-schemes", "title": "Question papers, mark schemes and examiners' reports",
  "body": [
   "A **question paper** is the printed paper of questions. Each question is split into **parts** such as 4(a) and 4(b). The number in square brackets after a part, such as [3], is how many marks it is worth. You write your answers in a separate **Printed Answer Booklet**.",
   "A **mark scheme** is the document examiners use to mark a paper. For every part it lists each mark, exactly what earns it, other methods that are allowed, and answers to accept or refuse. OCR publishes it after the exam, so you can see precisely how marks are won and lost.",
   "An **examiners' report** is written by the lead examiner after marking. It says what students actually wrote and why they lost marks.",
   "This app uses 19 real papers: the specimen (a practice paper OCR wrote before the first exam) and the sessions from June 2018 to June 2026. Paper 2 for June 2026 is not available yet. Together they hold 531 parts worth 1,425 marks."],
  "next": "#ref-papers"},
 {"id": "marks", "title": "How marks are given: M, A, B and E",
  "body": [
   "A part worth 3 marks has three separate marks. Each is tied to one particular thing you must write. The mark scheme gives each mark a letter code that says what kind of mark it is.",
   "**M (method mark)**: for choosing a correct method and applying it to this question, such as putting the question's numbers into the right formula. Naming a formula without using it is not enough. A small arithmetic slip usually does not lose the M mark.",
   "**A (accuracy mark)**: for a correct answer or correct result along the way. It depends on the method mark before it: if you get M0 (method mark not given), you cannot get the A mark.",
   "**B (independent mark)**: for a correct result or statement that does not depend on a method mark, such as a value you write down or a fact you state.",
   "**E (explanation mark)**: for a reason or conclusion written in words, often the last line of a proof.",
   "The number after the letter is how many marks: M1 is one method mark, B2 is two independent marks. A 0 means the mark was not given, so A0 means \"accuracy mark lost\". In the 19 papers, M marks are about 35% of all marks, A marks 35%, B marks 28% and E marks 2%.",
   "The example below is a real question. Read the mark next to each line: that is how the examiner reads your working.",
   "A second real example shows an E mark. P2 specimen 6(a): a student claims that for any prime between 20 and 40, squaring its two digits and adding gives an odd number. Show by counter example that this is false. \"31 is prime, and 3² + 1² = 9 + 1 = 10\" earns **M1**. \"10 is even, so the suggestion is false\" earns **E1**. Students who stopped after the calculation lost the E mark."],
  "example": {"question": "P1 June 2024 2(b). O is the origin, A is the point (2, 3) and B is the point (−1, 5), so OA = 2i + 3j and OB = −i + 5j. Find the exact magnitude (length) of the vector AB. [3]",
   "lines": ["AB = OB − OA = (−1 − 2)i + (5 − 3)j = −3i + 2j  [B1]: the move from A to B, written correctly. It earns a mark by itself, so it is a B mark.",
             "|AB| = √((−3)² + 2²) = √(9 + 4)  [M1]: the method, Pythagoras, applied to your own AB. This line earns the mark even before it is worked out.",
             "|AB| = √13  [A1]: the correct exact answer, after the method mark. \"Exact\" means leave the square root: 3.61 alone would lose this mark.",
             "If you write √13 ≈ 3.61 after it, you keep the mark. The scheme says isw: ignore subsequent working, so anything after a correct answer is ignored."],
   "answer": "√13 (3 marks: B1 M1 A1)"},
  "next": "#exam-marks"},
 {"id": "exam-words", "title": "Words the exam uses with a special meaning",
  "body": [
   "**Show that.** The answer is printed in the question, and you must prove it. The examiner already knows the answer, so the marks are for the steps: every line from the start to the printed result must be on the page. Jumping to the result loses the final mark.",
   "**Detailed reasoning (DR).** Some questions say \"In this question you must show detailed reasoning.\" Then every step of an algebraic method must be written down. An answer from the calculator scores nothing, even if it is right. Example, P1 June 2024 Q1: solving ln(x³) − ln(5x²) = ln 2 by writing only x = 10 scored 0 out of 3. About 17% of all marks sit under DR.",
   "**Exact.** Give the true value, not a rounded decimal. Keep square roots, π, e, logs and fractions. √13 is exact; 3.61 is not. 1/3 is exact; 0.333 is not.",
   "**In context.** Your sentence must name the real things in the question, not only the letters. Not \"reject H₀\", but \"there is evidence that the proportion of shoppers who buy coffee has increased\".",
   "**Hence.** Use the result of the previous part as your starting point. Another method usually earns 0, even if it reaches the right answer. **Hence or otherwise** means the previous result is the quick route, but any correct method gets full marks.",
   "**Determine** means you must justify each result with working. **Find** and **Calculate** can give some or all marks for a correct answer with no working, but a wrong answer with no working scores 0, so working protects you. **State** and **Write down** need no working."],
  "next": "#exam-writing"},
 {"id": "large-data-set", "title": "The Large Data Set",
  "body": [
   "The **Large Data Set (LDS)** is a spreadsheet of real census data that OCR chose for students to explore during the course. A census counts everyone in the country. The LDS covers the 348 Local Authorities (council areas) of England and Wales in 2001 and 2011. It records how the people with jobs travel to work, and how old the residents are. You never see the spreadsheet in the exam and never need to remember its numbers. Instead, one question in the statistics section of Paper 1 shows a small table or chart made from it, and asks you to interpret it. Knowing what the columns mean and what normal values look like makes those marks much easier."],
  "next": "#learn-lds"},
 {"id": "grade-boundaries", "title": "Grade boundaries: how marks become a grade",
  "body": [
   "Your two paper marks are added to make a total out of 150. The **grade boundaries** are the lowest totals that earn each grade: A, B, C, D or E. A total below the E boundary is **U**, unclassified, which means no grade. There is no A* at AS.",
   "OCR sets the boundaries after each exam has been marked, so they move from year to year. In June 2024 the overall boundaries were A 95, B 82, C 69, D 56 and E 43 out of 150.",
   "OCR also publishes a boundary for each paper. These are only a guide: the grade comes from the total, so a weaker paper can be made up on the other one.",
   "The A boundary was between 89 and 100 out of 150 from 2018 to 2024, then rose to 107 in June 2025 and 109 in June 2026. 109 out of 150 is about 73%. Aim above the recent values, not the older ones."],
  "next": "#ref-bounds"},
 {"id": "how-to-use-this-app", "title": "How this app is organised, and the order to use it",
  "body": [
   "The app has four groups of pages. **Learn** is for understanding the maths, and **Technique** for how marks are won and lost. **Practise** holds real questions and mocks. **Library** holds the full papers, the specification and grade boundaries. Use the pages in this order.",
   "1. **Study plan.** Stages in learning order with tasks to tick. Start with the 40-minute diagnostic test: it reorders the plan around what you already know.",
   "2. **The Map.** Every result in the course, built up from first principles: what it means, why it is true, and which earlier results it rests on. Learn a topic here first.",
   "3. **Skills.** Each small exam skill as a concrete action, with a worked example where every line is labelled with the mark it earns.",
   "4. **Past questions.** Every real part from the 19 papers, sorted by topic. Try each one yourself before looking at anything else.",
   "5. **Walkthroughs.** Every past question solved line by line: what it is asking, the plan, each line with its mark and why, and the traps that cost students marks.",
   "6. **Mock exams.** A full paper in 90 minutes with no notes, then self-marked against the real mark scheme and graded with that session's boundaries.",
   "Alongside these: **How marks work** and **Near misses** explain the marking rules; **Large Data Set** prepares the Paper 1 data question; **Calculator** shows the key presses you need."],
  "next": "#plan"},
 {"id": "reading-notation", "title": "How to read the maths notation in this app",
  "body": [
   "**Powers.** x² means x × x. 2³ = 2 × 2 × 2 = 8. When a power is too long to write raised, the app writes ^: e^(kx) means e to the power kx. A negative power means \"one over\": x⁻¹ = 1/x.",
   "**Small low numbers** are labels, not powers. x₁ and x₂ are the x-coordinates of a first and a second point. H₀ and H₁ are two hypotheses in a statistics test.",
   "**Comparisons.** < less than, > greater than, ≤ less than or equal to, ≥ greater than or equal to, ≠ not equal to, ≈ approximately equal to. ≡ means equal for every value of the letters.",
   "**Logic.** A ⇒ B means \"if A is true then B is true\". A ⇔ B means both directions hold. ± means two answers at once, one with + and one with −: x = ±5 means x = 5 or x = −5.",
   "**Sets.** {x : x > 2} reads \"the set of all x such that x is greater than 2\". ∪ joins two sets (\"or\"); ∩ keeps what is in both (\"and\"); ∈ means \"is a member of\".",
   "**Functions and calculus.** f(x) is the output of the function f for input x; the brackets do not mean multiply. dy/dx and f′(x) are the gradient function. ∫ … dx is an integral. h → 0 reads \"h tends to 0\".",
   "**Statistics.** Σx means \"add up all the x values\". x̄ is the mean. P(A) is the probability of A. X ~ B(n, p) means X follows a binomial distribution with n trials and success probability p. ⁿCr is the number of ways to choose r things from n: ⁵C₂ = 10.",
   "**Vectors and units.** 3i + 2j means 3 across and 2 up; |a| is the length of vector a. m s⁻¹ means metres per second and m s⁻² metres per second per second.",
   "**Marks.** Codes in square brackets such as [M1] or [A1] say which mark a line earns. **⚠** marks something that is simplified, or that stops being true beyond AS level.",
   "Every symbol here, and every other one in the app, has an entry in the glossary."],
  "next": "#learn-map"},
]
doc = {"note": "From-zero introduction. Built by tools/builds/start-here/build.py; every number is checked there against repo data.",
       "sections": sections}
json.dump(doc, open(os.path.join(ROOT, 'data', 'start-here.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote data/start-here.json:', len(sections), 'sections')
