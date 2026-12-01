# Resume note: AS Maths app (paused for Esa's break, until 07:30)

## Done (all saved on disk)
- `tools/merge.py` builds `app/data/*.json` from the source data. Run: `python3 tools/merge.py`.
  - Reports live/WAITING per source.
  - Joins references to parts (0 unresolved, 0 region fallbacks).
  - Old spec: only `on_spec = true` parts go into `oldspec.json` (1,378, from pure, applied and S2).
- `tools/check_app.py` validates the data and the page contract. Last run: 0 errors, 0 warnings.
- `tools/test_app.js` runs Playwright on every page at 1440 px and iPhone size, light and dark, plus the flows. Last run: 584 passed, 0 failed.
  - Serve with `cd app && python3 -m http.server 8765`.
  - Run with `NODE_PATH=$(npm root -g) node tools/test_app.js [--quick] [--shots DIR]`.
- `app/index.html` (~212 KB, vanilla JS + pdf.js 3.11.174) is the single source for the page.
  - The scratchpad pieces it was assembled from are stale; edit `index.html` directly.
  - It holds every page in docs/app-spec.md, plus the cut-out viewer (bottom/footer trim, tap to zoom), search palette, phone shell, mocks, diagnostic and progress.
- `app/README.md` covers rebuild, check, test and publish.
- `app/pdf/`: local copies of 50 PDFs, git-ignored.

## Live vs waiting data
- Live: guide, statements, memorise, calculator, gaps, lds, nearmiss, diagnostic, templates, knowledge-working (113/113), marks-method, extra-lessons, techniques, practice, oldspec (pure, applied, S2).
- Waiting: `data/map.json`, `data/skills.json`, `data/question-walkthroughs.json`. Re-run merge.py when they appear.

## Half-done / provisional (exact places in app/index.html)
- **Map without `map.json`:** `mapModel()` falls back to plan-stage bands. The `map.json` adapter (field names `deps`, `requires`, `prerequisites` and similar, or an `edges` list) is untested against the real file. `knowNode()` renders knowledge-working items, not map nodes.
- **Skills and walkthroughs:** these use `genericListPage()` / `auto()`. Each needs a dedicated renderer once its shape is known.
  - Walkthroughs: merge.py links each part to its walkthrough by `pid` or `id` (`walk_by_part`). Check this against the real file.
- **Study plan order:** `build_plan()` in merge.py uses topic layers. Switch it to the Map's topological order when `map.json` lands.

## Known bugs / weak spots
- Cut-outs are small on phones (tap to zoom exists).
- The footer trim heuristic in `trimCanvas()` only drops small blocks within 80 pt of the page bottom.
- The `lds` structure and facts sections use the generic `auto()` tables: correct but plain.

## Next 5 steps
1. **TOP PRIORITY (Esa): make the design MUCH better.** It is currently too plain, with too many white boxes. Follow the Design section of docs/app-spec.md:
   - stronger squared-paper ground with a margin rule;
   - more distinct materials by role: question sheets, red-pen mark schemes, exercise-book working, index cards, red-cross and green-tick boxes, plain stats;
   - section colours used more boldly;
   - the Map drawn as a hand-drawn diagram (pencil edges, card nodes);
   - fewer identical `.sheet` boxes, and a richer warm-graphite dark theme.
   CSS tokens and material classes are at the top of `app/index.html`.
2. When `data/map.json` exists: re-run merge.py, write a dedicated Map node renderer and the why-tree links, and switch the plan order to the Map's order.
3. When `data/skills.json` exists: write a dedicated Skills page (prerequisites, completeness badge) and link skills from past-question notes.
4. When `data/question-walkthroughs.json` exists: write a dedicated walkthrough renderer, verify the `walk_by_part` linking in merge.py, and test the "Walkthrough for this part" button.
5. Re-run `check_app.py` and the full `test_app.js`, look at screenshots in both themes and both widths, then hand to the lead for publishing. Publishing means `index.html` plus `data/*.json` except `_report.json`, plus PDFs under `pdf/` in several publishes. Ask the lead about the `app/sims/` folder, which this work did not create.
