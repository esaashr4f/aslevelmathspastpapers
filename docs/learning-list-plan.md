# Plan: the complete, finite learning list (user request)

## Boundaries (goes into the guide, explained for a beginner)
- The spec lists 104 broad outcomes, not a learn-list; the tool turns it into explicit lists: knowledge items -> atomic skills, 66 templates (uses), 16 combinations (joins).
- Templates per topic are few (proof 3, algebra 13, coord geom 4, binomial expansion 2, trig 6, exp/log 4, differentiation 6, integration 4, vectors 2, sampling 1, data 6, probability 1, distributions 3, hypothesis testing 1, kinematics 6, forces 4).
- The set is closed: marks from templates never seen in an earlier session: jun2018 44%, jun2019 12%, nov2020 31%, nov2021 7%, jun2022 3%, jun2023 7%, jun2024 0%, jun2025 0%, jun2026 (P1) 0%.
- Three groups for content never examined:
  1. OUTSIDE the AS spec, avoid: radians; correlation coefficients/tests; regression equations (2.02c excludes); logistic models; normal tests; inverse-square gravity (3.03g excludes).
  2. IN the spec, never/rarely examined, learn last (small): derived units 3.01b; g varies 3.03g; deriving suvat 3.02d ("may be required to derive"); bearings in sine/cosine rule 1.05b; cumulative frequency / stem-and-leaf / box plots 2.02a; systematic/quota/cluster critique only 2.01d; unit vectors 1.10e; radioactive decay/half-life 1.06i.
  3. Examined: everything else, by frequency.

## Atomic skill list (data/skills.json)
- Break the 113 knowledge items into ~250–300 numbered can-do statements, each with: prerequisites (skill numbers), what it combines with + templates, exact working with marks + worked example (from data/knowledge-working.json), every real question (data/knowledge-index.json), group (examined / learn-last).
- Dependency order -> the study plan ("learn 1,2,3,4 then how they fit with 5,6,7,8").
- Completeness proof: map all 1425 marking points in analysis/p*.json to the skill(s) that earn them; any unmapped point = a missing skill, add it; report 100% coverage. Add group-2 spec items as learn-last skills.

## User decisions (01:55)
- The student does not use the textbook: drop the textbook guide from the app's main structure (keep the data in the repo; no pointers to the book). Venn/tree and other missing-topic lessons stay (examined content).
- Build the atomic skill list exactly as above.
- NEW separate section "Every question: which skills, and how they earn the marks" (data/question-walkthroughs.json): for EVERY one of the 531 parts in all 19 papers: the numbered skills it needs in the order used; how to recognise from the wording/set-up that those skills apply; a mark-by-mark walkthrough (each mark-scheme line -> the skill that earns it -> exactly what to write); traps; links to the real question and mark-scheme cut-outs. Built from the same marking-point -> skill mapping used for the completeness check; verified against the real mark schemes by a checker agent.
- Study plan: examined skills by dependency order and mark weight; "learn last" spec items at the end.
