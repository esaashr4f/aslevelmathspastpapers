# Combination Papers: writer brief (OCR AS Mathematics A, H230)

Esa asked for two more pairs of Paper 1 + Paper 2, called **Combination Papers**. The aim is to make him comfortable recalling *what to do* when a question looks unfamiliar. To build them, we analysed how real papers combine topics within a question and between the two papers of a session, so that we could predict what the next real pair will feel like. These papers follow that prediction and are deliberately harder to *decode* than real ones.

Read claude-paper/source/BRIEF.md first. Its format, house style, schema, typesetter and every rule still apply. This file only adds to it.

## What real H230 papers do (analysis/combos.json; tools/claude-paper-analysis/combos.py)
- **Within a question.** Questions stay in one topic area as a story; algebra is the glue. They average 1.3 spec sections by primary code and 1.8 counting every code. The pairings that recur:
  - algebra + differentiation (23 questions)
  - algebra + integration (19)
  - algebra + coordinate geometry (15)
  - differentiation + integration (12)
  - algebra + exp/log (11)
  - distributions + hypothesis testing (10)
  - coordinate geometry + differentiation (10)
  - kinematics + forces (9)
  - differentiation + kinematics (9)
  - sampling + data presentation (8)
  - probability + distributions (7)
  - algebra + trig (7)
  - vectors + forces (6)

  Section B questions draw on pure in about 1 in 4 cases: calculus in kinematics, vectors in forces, binomial expansion in distributions.
- **Paper 1 shape (Pure and Statistics).**
  - Section A: about 8 questions of about 6 marks. It opens with algebra, differentiation or trig, and ends algebra-heavy (often a proof).
  - Section B: about 4–5 questions of about 6 marks. It opens with data presentation, sampling or probability. It has a hypothesis test every session (6–8 marks) and data presentation every session (6–15 marks), with the Large Data Set about once a session.
- **Paper 2 shape (Pure and Mechanics).**
  - Section A: about 8 questions. It opens with algebra in 6 of 9 sessions.
  - Section B: about 3–4 questions of about 7.5 marks. It opens with forces and ends with kinematics; the biggest question sits late (position 0.81 through the paper).
- **The two papers in a session share out pure topics.**
  - Correlations between Paper 1 and Paper 2 marks per section across sessions: vectors −0.97, integration −0.70, trig −0.67, sequences/binomial −0.62, coordinate geometry −0.58.
  - Vectors never appear substantially in both papers of a session; neither do proof or sequences.
  - Algebra and trig appear in both papers in almost every session.
- **Rotation memory is weak.** A spec point recurs next session 68% of the time, against a base rate of 58%. *Which* topic comes up is not very predictable; the *shape* and the combination style are.
- **Per paper.** About 2 questions are marked "detailed reasoning" (DR). There are 1.5–2.5 show-thats and 4–5 "hence" parts. Hard marks average 20% on Paper 1 and 28% on Paper 2, with no clear trend.
- **Real parts** average 2.05 moves. 35% of marks are scaffolded (the question leads you through the route). Command words: Find 140, Determine 84, State 43, Show that 36, Explain 33, Solve 21.

## The predicted next-pair profile, which every Combination Paper must follow
- **Paper 1.**
  - Section A, about 49–50 marks in 7–8 questions: opens with algebra or differentiation, ends with proof or an algebra-heavy question.
  - Section B, about 25–26 marks in 4 questions: opens with data or sampling, includes one Large Data Set question, and ends with a full hypothesis test or a distribution question.
- **Paper 2.**
  - Section A, about 50 marks in 7–8 questions: opens with algebra.
  - Section B, about 25 marks in 3 questions: opens with forces, ends with kinematics, and the biggest question is late.
- **Split within a pair.**
  - Vectors appear in one paper only.
  - Integration, sequences/binomial, coordinate geometry and proof each lean to one paper.
  - Algebra and trig appear in both.

## What makes them Combination Papers
1. **Every setting is new.** Check against all real contexts in analysis/p*-*.json and the other practice papers in claude-paper/source/, and avoid their settings.
2. **Low scaffolding.** Mostly "Determine…", "Find…" and single long parts. Scaffolded marks should be at most 15%, against 35% in real papers. Fewer, longer parts.
3. **About 35–40% hard marks** (difficulty 3).
4. **At least 2.8 moves per part on average** (real: 2.05). Tag honestly.
5. **Built-in decisions.** Each structured question includes at least one of:
   - irrelevant data, which every question should have where natural;
   - a choice of method, such as completing the square vs differentiating, the factor theorem vs the discriminant, suvat vs calculus, a binomial cdf vs a sum, or an exact vs a calculator route;
   - an unfamiliar given formula or model to work with;
   - information split between the stem and a later part;
   - a disguised standard form, such as a quadratic in eˣ, sin²θ written through cos2θ, or a circle written expanded.
6. **Combinations follow the real pairings above** and stay within one area plus algebra. Use the cross-over pairings (calculus in kinematics, vectors in forces, binomial expansion in distributions) once or twice per pair, as real papers do.
7. **A `decode` object on every part**, shown only in the app, written in plain words from first principles (docs/plain-writing.md):
   ```json
   "decode": {
     "really": "what this is once the setting is stripped away, e.g. 'a quadratic in eˣ: put u = eˣ'",
     "cues": ["the words or features in the question that tell you"],
     "route": ["principle → equation/result → the order of working, 2–5 short steps"],
     "family": "the template id of the recurring real family"
   }
   ```
   The `family` must be a real template id from data/templates.json.
8. **How Esa will sit them.** Before each question he writes a 30-second plan (principle → results → route). He then checks it against the decode in the app, and then answers.

## The two pairs
The topics are split differently within each pair, and the two pairs use different combinations and settings. Writers coordinate through the blueprint below; read the other writers' files as they appear and avoid repeating a family + setting.

**Pair A**
- **Paper 1 (combo-a):**
  - Vectors live here.
  - Integration leans here: area between a line and a curve, with an unknown limit.
  - Coordinate geometry of a circle, using a tangent and a chord.
  - Exponential modelling with a given unfamiliar model.
  - A proof by exhaustion or deduction.
  - Statistics: a sampling and Large Data Set question on the 2001 vs 2011 change in a mode of travel; summary statistics with coded or combined data; probability and a discrete distribution; a two-tailed hypothesis test with a non-5% level.
- **Paper 2 (combo-a):**
  - Pure: algebra (disguised quadratic or cubic), trig (identity plus multiple angle, or a trig model in context), differentiation with optimisation, binomial expansion with an approximation, logs/linearising, the discriminant for intersection, first principles inside a longer question.
  - Mechanics: forces in i, j with Newton's second law (vectors via forces only), connected bodies in a line (car and trailer, with a tow bar thrust or tension change), kinematics with calculus and a change of direction, ending the paper.

**Pair B**
- **Paper 1 (combo-b):**
  - Sequences/binomial and proof live here; trig appears in both papers.
  - Calculus: tangent and normal plus stationary points on a curve given implicitly through a context.
  - Graph transformations with an asymptote.
  - Logs with a DR equation.
  - Statistics: a data-presentation question (histogram or box plot with a comparison); a Large Data Set question on age or regional structure; a binomial question linked to the expansion; a one-tailed hypothesis test with the critical region found first.
- **Paper 2 (combo-b):**
  - Pure: vectors are absent; integration lives here (with an unknown in the limits or the integrand, plus area); coordinate geometry lives here (a line meeting a circle, with the discriminant); a trig equation in an interval with an exact form; exponentials with ln and an exact answer; polynomial division or the factor theorem with a transformation.
  - Mechanics: a lift or vertical motion with Newton's third law; a pulley with the string breaking and the particle moving under gravity; two particles meeting, with a velocity–time graph and suvat.

## Validation targets (report them)
- 75 marks each; sections as above.
- Hard marks 35–40%.
- At least 2.8 moves per part.
- At most 15% scaffolded marks.
- Every part has a decode.
- Every structured question has a deliberate decision built in.
- The setting is new: list the closest real context and say why yours differs.
- covcheck on the pair: report it. Coverage is not the goal here, but it should stay at or above 80%.
