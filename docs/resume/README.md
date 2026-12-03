# Resume plan (paused ~03:50 UK at Esa's request; resume 07:30)

Read first: docs/learner-profile.md, docs/writing-standard.md, docs/old-spec-rule.md, docs/the-map.md, docs/learning-list-plan.md, docs/app-spec.md, docs/combinations.md, docs/findings.md.

## Done (committed)
All source data and analysis; knowledge-working A/B/C (113 items); marks-method; techniques (16); extra-lessons (Venn, tree, …); practice (90); memorise (218 enriched); lds-guide; calculator; statements; gaps; guide; templates (66); near-miss guide; diagnostic; old-spec overlap banks; two audits + fixes.

## Interrupted (each has a resume note in this folder; restart from the note, keep what is saved)
- app (docs/resume/app.md) — Esa: "make the design MUCH better" (currently plain white boxes). Top priority on resume: a full design pass per docs/app-spec.md Design (squared exercise-paper ground, red-pen mark schemes, exercise-book working, index cards, warm graphite dark theme, section colours, distinctive type), then wire new data, then test.
- sims (docs/resume/sims.md)
- audit of knowledge group A (docs/resume/audit-A.md) → then a fixer agent for its findings.
- skills list + completeness proof (docs/resume/skills.md; partial data/skills.json)
- the Map (docs/resume/map.md; partial data/map.json)

## Still to do after those
1. Question walkthroughs for all 531 parts (data/question-walkthroughs.json) + checker agent.
2. Audit of skills, Map and walkthroughs; fixes.
3. merge.py → app/data; app final design + test (Playwright desktop/phone, light/dark).
4. DONE: published at https://claude.ai/artifact/Hff17MJXLZPapMV71bAuYn (v2: page+data+sims+35 PDFs in v1, 15 PDFs in v2). Republish index.html with same path to update.
5. Report to Esa what changed and what is where.

## State at pause (all agents stopped cleanly)
- app: first full build done (584 checks pass); top priority on resume = MUCH better design.
- sims: 14 built and number-verified; 4 small text fixes + re-test left (tools/builds/sims/test.js, verify.js).
- audit-A: items 0–18 of 46 done (0 errors, 2 risky, 5 minor); continue 19–45, then a fixer (includes jun2026 P1 1(a) probable misreading in analysis/p1-jun2026.json too).
- skills: outline of 326 statements (tools/builds/skills/outline.txt); ids provisional; coverage counts 1415 marking-point rows worth 1425 marks.
- map: 20 foundations only (F-ARITHMETIC … F-EXAM, capitals to avoid clashing with knowledge ids like F-sd); nodes/ideas/why/order/plain_list to do. Link to skills only after skill ids are final.

## Rebuild warnings
- data/marks-method.json: about 10 audit fixes + fixes-W0 were applied to the data file directly. Do NOT regenerate it from tools/builds/marks-method without first porting those fixes into the scripts (see analysis/audit-*-fixes.json, analysis/fixes-W0.json).
- memorise: after tools/builds/memorise/build.py always re-run memorise-enrich/apply.py.
- walkthroughs: data/walkthroughs/*.json → python3 tools/combine_walkthroughs.py → data/question-walkthroughs.json → tools/merge.py.
- data/walkthroughs/*.json were patched after their builders ran (audit-W fixes + jargon expansions on first use). Do not re-run tools/builds/walkthroughs/* without porting those.
- data/knowledge.json and data/knowledge-working-{A,B,C}.json were rewritten in place for plain language (Dec 2026: plain statements in knowledge.json; mark codes and exam abbreviations explained on first use in each item; long sentences split; e.g./i.e./just/clearly and internal ids removed). These JSON files are now the source of truth. Do NOT re-run tools/builds/kw-A/assemble.py, tools/builds/kw-B/build.py or tools/builds/kw-C/build.py: they would overwrite the rewrite.

## Plain-language rewrite (started 3 Dec 2026) — rules: docs/plain-writing.md
Wave 1 (running): glossary + start-here + tools/check_readability.py; app wiring (start page, glossary popovers, plain-layer rendering); Map plain layers tools/builds/map/plain/{a-foundations-algebra,b-coords-binomial-trig-explog,c-calculus-vectors-stats,d-mechanics-lds-why-ideas}.json; skills plain layers tools/builds/skills/plain/{pure,applied}.json.
Wave 2 (next): walkthroughs in_plain_words + rewrite (2 agents by paper); technique/LDS/near-miss/guide/templates/extra-lessons/techniques/calculator/statements/gaps/memorise/practice/diagnostic text (2 agents).
Wave 3: beginner-reader review agents (read pages cold) → fixes; readability checker before/after; maths re-verification; merge, tests, republish to https://claude.ai/artifact/Hff17MJXLZPapMV71bAuYn.
- Plain-layer generator scripts (from agents' scratch) are archived in tools/builds/map/plain-src/ and tools/builds/skills/plain-src/; the JSON files in plain/ are the source of truth — edit them directly.
