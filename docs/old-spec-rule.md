# Rule: the old specification is strictly separate (Esa's instruction)

The pre-2017 papers (C1, C2, M1, S1, S2, Solomon, Delphis) follow a different specification, different paper structure and partly different marking conventions. They must never mix with the current H230 material.

1. Every analysis, statistic, template, knowledge index, skill list, Map node, walkthrough, study plan, mock exam, progress figure and grade estimate uses ONLY the current H230 papers (analysis/p{1,2}-{slug}.json). No tool reads data/oldspec-*.json except the extra-practice feature.
2. Old-spec questions appear in ONE place only: a clearly labelled "Extra practice — old specification (pre-2017)" section, visually distinct, with a warning banner: different spec, older marking conventions; only parts judged on the current AS spec are shown; off-spec parts are hidden.
3. Each old-spec item shows its source unit and session (e.g. "Old spec C1, June 2012") and links to its own old mark scheme, with a note that marking conventions may differ from H230 (e.g. old hypothesis-test wording; old accuracy rules).
4. Old-spec items are never counted in progress, mock scores, "how often examined", templates' stats, or the study plan's priorities. They are offered only AFTER the current-spec questions for a template are done.
5. Current-spec rules (how to set out working, near misses, statements, mark-by-mark methods) come only from H230 mark schemes and reports.

6. (Esa, later) He only cares about the old spec where it OVERLAPS the current spec. tools/merge.py must copy ONLY parts with on_spec = true into app/data; off-spec parts are dropped entirely (not hidden, not listed, not counted). Notes about old marking conventions stay on the overlapping parts.
