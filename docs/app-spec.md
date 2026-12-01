# App specification — "AS Maths" revision tool (OCR H230)

Private claude.ai artifact (single HTML page + data files fetched by relative URL + the exam PDFs as published files). Read with: docs/BUILD-BRIEF.md (sections 3, 7, 8 for the shell/design/technical patterns that worked), docs/learner-profile.md, docs/writing-standard.md, docs/old-spec-rule.md, docs/the-map.md, docs/learning-list-plan.md.

## Build pipeline
- `tools/merge.py` builds `app/data/*.json` from the source data (analysis/, data/, spec/, grade-boundaries/). Large arrays: one record per line. Missing source files → the page shows "coming soon" for that section, never breaks.
- `tools/check_app.py` validates app/data (every ref resolves to a part; every part has a region or fallback).
- PDFs: publish past-papers/ocr-a-h230/paper-*/*-qp.pdf, *-ms.pdf, *-qpms.pdf and examiners-reports/*.pdf as files under `pdf/` (several publishes if over 64 MB). Old-spec PDFs are NOT published (old-spec practice shows the question text summary + links to the PMT/OCR source URL from past-papers/MANIFEST.json).
- Libraries (pinned, cdnjs): React 18.3.1 UMD + htm 3.1.1 (or vanilla JS), pdf.js 3.11.174 (worker via blob). Nothing else unless essential. KaTeX 0.16.9 (cdnjs) for maths rendering is allowed.

## Information architecture (sidebar groups on desktop; bottom tab bar on phones)
**Home: Study plan** — stages in the Map's dependency order (examined skills first, by mark weight within a stage; "learn last" spec items at the end), tickable tasks linking to the right page, "Up next", your numbers, where the marks are.

**Learn**
1. The Map (toggle: Map ⇄ Plain list) — data/map.json (when built), data/knowledge.json, data/knowledge-working-*.json, data/knowledge-index.json. Plain list = the 113 items with statement, exam working, worked example, traps, every question, "Copy for a Claude chat".
2. Skills (numbered list, data/skills.json) — prerequisites, combinations, working, every question; completeness badge (all 1425 marks covered).
3. Techniques (16 combinations, data/techniques.json).
4. Topics missing from most resources (data/extra-lessons.json: Venn, tree, …).
5. Large Data Set (data/lds-guide.json): start here, glossary, structure, quirks, facts, question patterns, rules, practice, checklist.
6. Flashcards (data/memorise.json): three modes — flip / reason (why) / apply (reasoning check); one-page sheet; booklet comparison.
7. Wording drill (data/statements.json): type your statement → model answer with key words → refused wordings → real mark-scheme cut-outs (ms_refs).
8. Calculator: fx-991CW (data/calculator.json).
9. Final gap check (data/gaps.json) + boundaries explanation (three groups: outside spec / learn last / examined).

**Exam technique** (kept separate from the maths, per the profile)
1. How marks work + setting out working (data/marks-method.json sections 0–4).
2. Show that, proofs, explain/interpret, incomplete solutions, misconceptions, end-of-part check (data/marks-method.json 5–10).
3. Near misses (data/nearmiss-guide.json chapters; drift rules; checklist).
4. Question guide by type (data/guide.json).
5. Templates — the 66 recurring set-ups with mark sequences and every instance (data/templates.json).
6. Every question, walkthroughs (data/question-walkthroughs.json): skills in order, recognise, mark-by-mark.

**Practise**
1. Past questions — paper/session selector with difficulty dots; question list; question cut-out; mark scheme hidden until revealed; notes per part (type, marks, spec, skills, template, near misses, examiner comment, root cause, walkthrough link); swipe on phone.
2. Mock exam — timed 90 min per paper; self-mark against mark-scheme cut-outs; grade from that session's boundaries (grade-boundaries/h230.json); history saved.
3. Practice set (data/practice.json) — original questions with schemes; graded → exam.
4. Diagnostic test (data/diagnostic.json) — 40 min; results reorder the study plan.
5. Extra practice — old specification (data/oldspec-*.json) — SEPARATE, warning banner, only on-spec parts, never counted anywhere (docs/old-spec-rule.md).
6. My progress — weakest skills/templates/types from mocks, practice and ticks; next steps.

**Reference**
1. Full papers (QP + MS side by side, divider; examiners' report pane).
2. Specification (spec/outcomes.json with clean maths; frequency classes; every question per outcome; never-examined list).
3. Exam strategy & findings (docs/findings.md content as a readable page: marks structure, timing/position, trends, outlook, boundaries, the corrections).
4. Grade boundaries.

## Shell & UX (from the Physics build, brief §2.31, §2.37, §8)
- Desktop: grouped left sidebar with counts, top bar with breadcrumb + search; ⌘K / `/` command palette (native <dialog>) searching pages, Map nodes, skills, templates, statements, techniques, spec codes and every question ("2024 p1 9"); deep links `#learn-map-R-log-laws`, `#q-p1-jun2024-9` (ASCII hash only).
- Phone (<900px): bottom tab bar (Plan, Learn, Technique, Practise, Library) with translucent blur, section list pages iOS inset-grouped style, back button, full-screen search with Cancel, swipe between questions, 16px inputs, 44px targets, no sticky hover.
- localStorage (prefix `h230:`) only for per-device conveniences and ticks; every access in try/catch.
- Maths typeset with KaTeX where source text has formulas; otherwise clean Unicode.

## Design (Esa liked the Physics materials-by-role approach; dislikes generic identical boxes, neon, dark navy, empty charcoal)
- Identity: a maths exam desk. Ground = 5 mm squared exercise paper (not physics graph paper: squares, faint, with a margin rule). Question paper = white sheets. Mark scheme = examiner's red pen. Working/model answers = exercise-book page with red margin line and a handwriting-adjacent serif. Where marks are lost = red-pen cross tint. Habits that score = green tick tint. Statistics = plain tabular numbers, no boxes. Flashcards/statements = index cards. The Map = a hand-drawn-feeling diagram on squared paper (SVG), nodes as small cards, edges as pencil lines.
- Type: a distinctive display face (not Inter/Space Grotesk; choose for maths character), a clear body face, a mono for data/marks, a serif for written answers. Tabular numbers.
- Themes: light = cool paper; dark = warm graphite (not navy, not flat charcoal: warm grey with subtle paper grain and lamp-light gradient). Section colours: Learn = blue ink, Exam technique = red pen, Practise = amber highlighter, Reference = teal.
- Motion only for state changes, ease-out, <250 ms, none on keyboard actions, respects reduced motion.
- Vercel guidelines: visible focus, skip link, hit targets ≥24 px (44 on phones), aria labels, empty/loading states, no `transition: all`.

## Testing
Playwright (preinstalled; deviceScaleFactor 1 for own checks): every page at 1440 px and iPhone size, light and dark; no horizontal overflow; no console errors; flows: open a question → reveal MS; mock → mark → grade → progress; flashcard modes; wording drill; Map ⇄ Plain list toggle; search palette; phone swipe.
