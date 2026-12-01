# Findings log (raw notes from the analyses; feeds the strategy pages)

## Papers and marking
- Every paper is 75 marks / 90 min; 19 papers, 531 parts, 1425 marks.
- Formulae booklet only: binomial series, first principles, standard deviation, binomial distribution, suvat. Everything else is recall.
- Mark codes: M 35%, A 35%, B 28%, E 2%. AO1 59%, AO2 20%, AO3 21%.
- 17% of marks sit under "show detailed reasoning" (DR); 23% are "hence"/follow-on parts; 9% require exact answers.
- No new spec outcomes have appeared since 2021 except one in 2023 and one in 2025: the content is now predictable.
- Overall A boundary 89–100/150 (2018–2024), then 107 (2025) and 109 (2026).

## Marking-rule drift between mark schemes (Paper 2 near-miss agent)
- g = 9.8: Nov 2020, Nov 2021 and June 2023–2025 penalise final answers from g = 9.81 or 10; the specimen and June 2022 say no penalty; 2018/2019 silent.
- Accuracy/units: specimen, June 2018 and June 2022 use the older wording (units not penalised unless asked; agree to 2 s.f.); the rest require 3 s.f.
  => Safe rule: always use g = 9.8 and give 3 s.f.

## Top Paper 2 near misses (by severity)
- DR: calculator-only answers score 0 (16 refs, every session).
- Show-that: jumping to the printed result loses the final A1 (16 refs).
- Invalid roots (negative time, impossible values) must be explicitly rejected (13 refs).
- Multi-stage motion: leaving out a phase or a delay loses the total.
- N2L for the right body with all its forces; after a string breaks, find a new acceleration.
- Final answers need "y =" ; lines with integer coefficients "= 0" when asked; circle with r² on the right.

## Top Paper 1 near misses (78 items, 28 leniencies)
- Hypothesis tests dominate: p not defined (B1B0, 9 sessions); P(X = x) instead of the cumulative tail (9); assertive conclusion "proves"/"is not greater" loses the last A1 (9); hypotheses not about the parameter, e.g. "H0 = 0.08" (6); wrong number of tails (6).
- Binomial conditions must be in context; "the probability is independent" is refused (8 sessions).
- DR answered without working scores 0 or only a special case (8 sessions).
- Extra solutions inside the interval cost the A1 (7); impossible roots must be rejected with a reason, not crossed out (6).
- Large Data Set questions: compare with a contrast, not one column (6). Missing + c (6). Line before a given answer must be shown (6).
- Drift: "reject H1" accepted in 2019/2022, refused 2024–2026. Integral sign/dx left in the answer penalised in 2018, ignored in 2019. 2018 accepts 2 s.f., later schemes 3 s.f.

## Paper 2 examiners' reports (7 reports, 183 parts: 42 well, 83 mixed, 58 poor)
- Top causes: incomplete-solution 30, misconception 30, mechanics-setup 25, wrong-method 21, accuracy-form 18; method-not-shown and proof-rigour 17 each (DR calculator-only answers criticised in every report).
- Repeat errors across years: integrating velocity without splitting where direction changes (distance vs displacement: nov2020, jun2022, jun2023);
  new acceleration after a string breaks/slackens (2018, 2019, 2022, 2023, 2025); set/interval notation (2022–2025); exact answers ignored (2022, 2024, 2025).
- Nov 2020 report is brief (lists of challenging vs well-done questions), so its verdicts are coarser.

## Paper 2 knowledge tags (233 parts)
- Most needed by marks: T-solve-quadratic 107, V-detailed-reasoning 101, V-show-that 91, R-power-rule-diff 87, R-power-rule-int 83, V-exact 83, then suvat/kinematics/N2L.
- Reconcile at merge: P2 agent used V-determine ONLY for "describe fully" transformation parts; apply the same rule to P1 tags.
- Possible new items: sector area in degrees, prism surface area/volume, average speed; trig models in context (period/range).

## Examiners' verdicts (both papers, 374 parts commented on)
- Poorly answered: 17% of difficulty-1 parts, 32% of difficulty-2, 57% of difficulty-3. Well answered: 50% / 12% / 4%.
- By type: explain 65% poor (0% well), prove 56% poor, find-equation 40%, sketch 36%, calculate 31%; find-expression 55% well, data-read 57% well.
- Causes weighted by marks: incomplete-solution 185, misconception 153, method-not-shown 146, algebra-slip 143, wrong-method 131, proof-rigour 98, misread-question 89, notation 86.
- Paper 1 top cause by part count is context-interpretation (34).

## Corrections (verified with the data)
- "A without hard questions" is FALSE. An A needs 73% (Nov 2020) to 99% (June 2019) of all non-hard marks; 85–92% in 2024–2025.
  But 80% of marks inside hard (difficulty-3) parts come before the final mark row: start every hard part.
- "27 items carry half the marks" is a weighting statistic (each part's marks split across its needs). Parts FULLY covered by the
  top 27 items are only 14% of marks; top 60 → 55%; top 80 → 84%; all 112 used ids → 100%.

## How marks are structured
- Marks: M 35% (all non-final rows), A intermediate 14%, B earlier 12.5%, final-row A 21% and B 15%; final rows 38% overall.
- 163 mark rows are dependent (dep*/dM) on an earlier mark.
- DR: 59 parts, 240 marks (17%); 37 parts on Paper 1, 22 on Paper 2; 29 of them are "solve".
- Hard parts: avg 4.9 marks, 4.1 steps, 20% scaffolded; moves chain 56%, algebra 50%, model-translate 33%, choose-method 27%.
  Standard: 3.1 marks, 2.5 steps, 33% scaffolded. Easy: 1.7 marks, 1.3 steps.

## Position, timing, links, trends (tools/patterns.py -> analysis/patterns.json)
- Section A (Pure) ≈ 60 min of marks, Section B ≈ 30 min on both papers (1.2 min per mark).
- Hard marks are rare at the start of a section; they cluster at the END of Section A (both papers) and the end of Paper 2 Section B.
- Hard-part topic pairings: algebra+integration 68 marks, algebra+differentiation 32, kinematics+forces 29, algebra+coordinate geometry 26, differentiation+integration 26.
- Marks vs spec share: kinematics 2.0×, integration 1.9×, hypothesis testing 1.7×, trig 1.6×; forces 0.54×, sampling 0.27×, units 0.
- Trends (2018–21 → 2022–25): exponentials/logs 5.3% → 8.0%, proof 3.0% → 0.8%, algebra 19.7% → 16.5%, forces 5.8% → 7.3%.
- Overdue outcomes (examined ≥30% of sessions, not for ≥3): 1.01c counter-example (last jun2022), 1.02o y=k/x and k/x² (nov2020), 1.07c tangents/normals (jun2023), 2.02d (jun2023). Never examined: 3.01b, 3.03g.

## Textbook (Student Book 1) vs the exams
- Knowledge: 98 full / 14 partial / 1 absent (command words never explained). Statements: 55 safe / 18 risky / 2 absent.
- Missing from the book but examined: Venn diagrams and "given that" conditional probability (deferred to Book 2), tree diagrams without replacement (GCSE pages only), categorical data/why no histogram, sector area in degrees, trig inequalities from a graph, radar diagrams, discrete uniform distribution, LDS cohort reasoning.
- Risky book wording: hypothesis conclusion that doesn't name the proportion; "assumed data at the centre of each class"; "histograms are for continuous data"; proof WE 1.10 doesn't say the bracket is an integer; WE 1.6 never says "so the statement is false"; "units to the left" for a translation; no "point mass" for a particle.
- No mathematical errors found; 5 misleading items (α used for the H0 proportion; inconsistent cluster-sampling definition; "has changed" conclusion after a one-tailed test; p565 advice not to name the proportion; LDS guide says England only).
- Practice: book is easier (exams put 24% of marks on long difficulty-3 parts); word-answer questions 9% of book items vs 24% of exam parts; statistics 15% vs 24.5%; hypothesis tests 1.5% vs 4.6% of marks; no LDS practice in chapters (46 exam parts); DR 5.6% vs 11.3%; mechanics over-practised; proof over-supplied. All cited real exam questions are old-spec (2007–2013).

## Updated figures (after the audit fixes changed the data)
- Examiners' poor rate by difficulty, recomputed after removing the unsupported Nov 2020 P1 verdicts: difficulty 3: 54%, 2: 33%, 1: 17% (was 57/32/17).
- Hard parts scaffolded: 33% (was 20%) after "hence" parts were correctly marked as scaffolded.
- 67 hard parts carry 339 of 1425 marks (24%), avg 5.1 marks and 4.2 steps; 80% of their marks come before the final mark row.
- "Hence" parts rated poor 48% of the time (42/88 commented) vs 23% for other parts (63/280).

## Paper 1 vs Paper 2 (add as a section in the app's strategy page)
| | Paper 1 (Pure + Statistics) | Paper 2 (Pure + Mechanics) |
|---|---|---|
| Section B | Statistics ≈ 26 marks | Mechanics ≈ 25 marks |
| Parts per paper / marks per part | ≈ 30 / 2.5 | ≈ 26 / 2.9 |
| Hard (difficulty 3) marks | 20% | 28% |
| Examiners: poorly answered | 25% of parts | 32% of parts |
| A boundary /75 | 46–57 (typ. ≈ 50) | 43–53 (typ. ≈ 46) |
| calculate / show-that / exact / hence | 31% / 5% / 4% / 18% | 47% / 14% / 14% / 29% |
| DR marks | 19% | 15% |
| in-context words (parts) | 27% | 10% |
| LDS | 9% of marks | 0 |
| Top templates | ht-binomial-test, stationary points, vectors, disguised quadratics, discrete distributions, LDS | kinematics-calculus, integral with unknown, tangent/normal, string breaks, pulleys, two bodies meet |
