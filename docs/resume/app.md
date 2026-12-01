# Resume note: AS Maths app

## State (all on disk, all checks green)
- `python3 tools/merge.py` → `app/data/*.json`; `python3 tools/check_app.py`: 0 errors, 0 warnings.
- `NODE_PATH=$(npm root -g) node tools/test_app.js` (serve `app/` on :8765): **596 passed, 0 failed** (desktop + phone, light + dark, all flows). `tools/builds/sims/test.js`: no errors with the app's tokens.
- Final screenshots (deviceScaleFactor 1): `docs/screens/` (plan, Map, Map node, question + red-pen mark scheme, question guide book page, strategy, a simulation; phone plan/question/Map/Learn; light and dark).

## Design pass (done; Esa: "make the design much better")
Identity: a maths exam desk, materials by role. CSS tokens + material classes are at the top of `app/index.html`.
- Ground: 5 mm squared exercise paper; red margin rule just left of the content (`.page::before`). Dark = warm graphite `#211E1A` with paper grain and a lamp-light gradient, cream text; materials keep their identity (cut-outs stay white paper, index cards become warm card stock).
- Type: Archivo expanded (display), IBM Plex Sans (body), JetBrains Mono (marks/data), STIX Two Text (written maths, working, mark-scheme pen). Tabular numbers throughout.
- Page header = top of an exam paper (`pageStrip()` in the router injects `.pstrip`: H230 block, section colour, page code "L03 of 10", total box).
- Materials: `.sheet` exam paper (with a second sheet under it) only for documents; `section.sheet` and non-practice `article.sheet` render loose-leaf (ruled top, no box); lists become ledgers; `.book` exercise-book page (double red margin, 8 mm rules, STIX, examiner's mark column with ticks on the right); `.redpen` mark-scheme panel; `.pen` red cross / `.tick` green tick; `.icard` index cards (try-it-first, flashcards ruled); `.stats` hairline figures; `.warnbox` = ⚠ margin note; `stmt()` centres short results as a textbook display.
- Section colours: Learn blue ink, Exam red pen, Practise amber highlighter, Reference teal: nav, strip, tab bar, rails, pressed controls (`--gc`).
- Study plan = planner: Up next (highlighter), stage list with only the current stage raised, numbers + marks share in a sticky aside.
- Hand-drawn SVG icons (`IC`), no emoji icons. Focus rings, 44 px phone targets, reduced motion kept.

## Weak spots fixed
- Phone cut-outs: rendered oversampled, blank side margins cropped, one scale for all segments; on phones never below 0.95 px/pt (the sheet scrolls sideways; swipe ignores it). `drawCut()`/`trimCanvas()`.
- LDS Structure and Facts: dedicated plain tables (`ldsStructure()`, `ldsFacts()`).
- `md()` renders Markdown tables.

## Data-driven renderers (robust to partial files)
- **Map** (`mapParts()`, `mapModel()`, `mapSvg()`, `mapEntryPage()`): reads foundations / nodes / ideas / why_like_that / order (objects or ids). With nodes: area bands in Map order, pencil edges between neighbouring bands; without: foundations row + knowledge-item layers. Node page: try-it-first card, derivation with "why?" links per step (why-tree), truth.beyond_as, exam (what_to_write, mark_lines, accepted/refused, DR, templates, techniques), evidence, builds on / used by. Foundation, idea and why pages share it. Live now: 20 foundations + 130 nodes (pure), `partial: true`.
- **Plan order**: merge.py now orders knowledge tasks within each stage by the Map's `order` (via node `knowledge`), `sources.map.plan_order = true`. `sources.<key>.partial` is passed through.
- **Skills** (`skillList()`, `skillPage()`): areas, numbering (`n` or list order), completeness badge (`coverage`/`completeness` {marks_total, marks_covered, uncovered}; "draft" while `partial`), prerequisites/leads to, knowledge, working, example, parts, templates, combines_with. Live now as the 326-statement outline.
- **Walkthroughs** (`walkPid()`, `PG['exam-walk'].render`): accepts pid / part / part_id / id / (paper, slug|session, q); skills in order (linked to skills.json), recognise, mark-by-mark book, traps. merge.py links parts by the record `id` (or index) → "Walkthrough for this part" button. Still WAITING (`data/question-walkthroughs.json` absent).
- **Simulations**: `sims/sims.js` is lazy-loaded (`loadSims()`); new page Learn › Simulations (list + guide + mount); a sim is mounted inside Map nodes/knowledge items (`SIM_GUIDES.knowledge`), template pages (`.templates`) and technique/extra lessons (templates of their practice parts). Sims read the app tokens (aliases `--paper/--surface/--rule/--accent/--amber/--teal/--font-*` are also defined).
- **Exam strategy**: Paper 1 vs Paper 2 comparison (`paperCompare()`, parsed from docs/findings.md) at the top; that section is not repeated below.

## Next
1. When `data/question-walkthroughs.json` lands: `python3 tools/merge.py`, check `sources.walk.linked` = 531, open `#exam-walk` and a part's "Walkthrough for this part".
2. When map.json is complete (ideas, why_like_that, stats/mechanics nodes) and skills.json final: re-run merge.py; the pages pick them up with no code change. Check the Map density on phone once ~230 nodes exist.
3. Publish: `index.html` + `data/*.json` (not `_report.json`) + `sims/sims.js` + PDFs under `pdf/` (several publishes).
