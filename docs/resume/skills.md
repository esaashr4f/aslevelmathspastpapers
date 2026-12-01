# Resume note: atomic skill list (data/skills.json)

Status at pause: DESIGN STAGE. data/skills.json holds a draft outline only ("partial": true): 326 skill statements across all 15 areas, ids provisional (S-AREA-nnn in outline order). No other fields filled. analysis/skills-coverage.json is a placeholder (mapping not started).

Done
- Read all inputs (plan, profile, writing standard, old-spec rule, the Map; knowledge.json, knowledge-working-*, templates, templates-assign, knowmap, spec/outcomes).
- Read every marking point of all 531 parts (dumps grouped by template section: tools/builds/skills/by-{pure,statistics,mechanics}.txt; regenerate with `python3 tools/builds/skills/make_dumps.py` from repo root).
- Note: the analysis files contain 1415 marking points (rows) worth 1425 marks (some rows are B2/M2/A3), not 1425 rows.
- Outline: tools/builds/skills/outline.txt (AREA|statement), designed from those marking points.

Next steps
1. Turn outline into a Python definition (tools/builds/skills/skills_def.py): per skill key, area, statement (sharpen to specific actions), knowledge ids, prereq keys, spec codes, group, working (from knowledge-working mark_lines), example with lines/marks + a sympy check. Trim/merge toward ~280-300.
2. Write tools/builds/skills/mapping.py: for every part (p{n}-{slug} q) a list of skill keys, one entry per marking point ("a+b" when two skills earn it).
3. Build script: validate (ids unique, refs exist, acyclic), compute parts/marks_weight (marks per point = digit in code, split across skills)/templates (from templates-assign of used parts)/combines_with (co-occurrence), learning order n = Kahn topological sort with max-marks_weight priority, learn-last (group-2 items + any zero-weight skill) at the end; write data/skills.json and analysis/skills-coverage.json; check every spec/outcomes.json code has ≥1 skill.
4. Iterate until uncovered = [].
