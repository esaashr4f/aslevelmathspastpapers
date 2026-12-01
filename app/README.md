# AS Maths app (OCR H230)

A single page (`index.html`) plus data files (`data/*.json`), the simulations (`sims/sims.js`, loaded on demand) and the exam PDFs (`pdf/`), published as a private claude.ai artifact. Vanilla JS; pdf.js 3.11.174 from cdnjs renders the question and mark-scheme cut-outs.

## Design
A maths exam desk, materials by role: squared 5 mm paper with a red margin rule; white exam sheets for questions; the examiner's red pen for mark schemes; exercise-book pages (STIX Two Text, mark column) for working; index cards for drills; plain hairline tables for numbers; ⚠ margin notes; the Map as a pencil drawing. Fonts: Archivo (display), IBM Plex Sans (body), JetBrains Mono, STIX Two Text. Dark theme = warm graphite with paper grain and lamp light. Section colours: Learn blue, Exam technique red, Practise amber, Reference teal. Tokens and material classes are at the top of `index.html`; screenshots in `docs/screens/`.

## Rebuild

From the repo root:

```sh
python3 tools/merge.py        # source data -> app/data/*.json (prints live / WAITING per source)
python3 tools/check_app.py    # validates refs, regions, plan links, old-spec separation, page contract
```

`merge.py` picks up data files that appear later (`data/knowledge-working-*.json`, `techniques.json`, `map.json`, `skills.json`, `question-walkthroughs.json`, …) with no code change; the page shows a "being built" panel for any source that is still missing. Unresolved references and region fallbacks are listed in `app/data/_report.json`.

## Test

```sh
cp past-papers/ocr-a-h230/paper-*/*-{qp,ms,qpms}.pdf past-papers/ocr-a-h230/examiners-reports/*.pdf app/pdf/   # local copies, git-ignored
cd app && python3 -m http.server 8765 &
cd .. && NODE_PATH=$(npm root -g) node tools/test_app.js [--quick] [--shots DIR]
```

The test visits every page at 1440 px and iPhone size in light and dark (horizontal overflow, console errors) and runs the flows: question → reveal mark scheme; mock → mark → grade → progress; flashcard modes; wording drill; Map ⇄ Plain list; search palette; phone swipe and tabs; diagnostic → plan reorder; old-spec banner.

## Publish

Publish `index.html` with `data/*.json` (not `_report.json`) and `sims/sims.js` as files, and the PDFs under `pdf/` (several publishes if over 64 MB in one go). Old-spec PDFs are not published; old-spec items link to their source URLs.

## Storage

Per-device only, `localStorage` keys prefixed `h230:` (plan ticks, mocks, self-marks, flashcards, view choices). Every access is wrapped in try/catch.
