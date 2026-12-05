# Supplement 2: writer brief (OCR AS Mathematics A, H230)

Esa wants to go into the exam having practised **everything the specification allows**, not only what past papers have asked. Supplement 2 closes every remaining gap after the seven existing practice papers (p1-claude, p2-claude, p1-supplement, p1/p2-combo-a, p1/p2-combo-b). It is written as four practice sets by four writers working at the same time:

| File | Writer owns | paper | slug |
|---|---|---|---|
| p1-supp2-pure-a.json | spec 1.01–1.04, 1.10 (proof, algebra, coordinate geometry, binomial expansion, vectors) | 1 | supp2-pure-a |
| p2-supp2-pure-b.json | spec 1.05–1.08 (trig, exponentials and logs, differentiation, integration) | 2 | supp2-pure-b |
| p1-supp2-stats.json | spec 2.xx and the Large Data Set (LDS-*), plus an LDS knowledge section | 1 | supp2-stats |
| p2-supp2-mech.json | spec 3.xx | 2 | supp2-mech |

Use `"series": "Supplement 2"` and a title naming the set. Set `total_marks` and `time` (about 1.2 minutes per mark, rounded to 5). Sections are up to you (e.g. one section, or "Section A: never examined", "Section B: …"). Read the existing claude-paper/source/p1-supplement.json to see how a supplement is set out.

## Read first
- claude-paper/source/BRIEF.md: format, house style, schema, rules, validation. All of it applies.
- tools/claude-paper/schema.md and README.md; docs/plain-writing.md (Esa wants first-principles explanations of what things actually are, **never analogies**).
- analysis/spec-gaps.md and analysis/spec-bullets.json: the bullet-level map. Each gap bullet has `priority` and `ask`.
- resources/text/specification-h230.txt: the official wording and guidance, including what is **excluded**. Stay inside AS.

## What your set must reach (your sections only)
1. **Every bullet in your sections with `ours_status` "missing" or "partly"** in analysis/spec-bullets.json, at every priority. High and medium ones get a proper question part, written as a real exam would most likely ask it (look at how the specification's guidance and any real paper word it). Low ones can be short 1–3 mark parts. Group related bullets into one question that tells a story, as real papers do, rather than a list of disconnected one-liners, but do not force unrelated things together.
2. **Every uncovered skill in your area.** Run
   `python3 tools/claude-paper-analysis/covcheck.py claude-paper/source/p1-claude.json claude-paper/source/p2-claude.json claude-paper/source/p1-supplement.json claude-paper/source/p1-combo-a.json claude-paper/source/p2-combo-a.json claude-paper/source/p1-combo-b.json claude-paper/source/p2-combo-b.json --missing 200`
   and take the skills in your areas (statements in data/skills.json):
   - pure-a: S-ALG-*, S-COORD-*, S-PROOF-*, S-VEC-*, S-BIN-005, S-EXAM-002
   - pure-b: S-TRIG-*, S-EXPLOG-*, S-CAL-*
   - stats: S-STATS-*, S-PROB-*, S-LDS-*, S-BIN-* other than S-BIN-005
   - mech: S-MECH-*
   Tag each part with the skills it genuinely exercises. At the end, covcheck over all seven papers plus your file must show none of your area's skills missing.
3. **Stats writer only: a Large Data Set knowledge section.** Esa may not be tested on these directly, but knowing them makes LDS questions feel familiar. Build it from data/lds-guide.json (structure, quirks, facts, checklist, question_patterns) and the real figures in resources/large-data-set-h230-h240.xlsx (read with openpyxl; every number must come from the spreadsheet). Questions should make him *use* the facts: read and interpret real rows, explain what a geography code or category means, explain the 2009 unitary mergers and their effect on comparing 2001 with 2011, what "work mainly at or from home" includes, why LA-level data has limits, typical proportions for each mode and where they differ (London, rural LAs), the mean/median age columns, using the LDS as a population. About 15–25 marks. Mark it like a real LDS question.

## Rules (in addition to BRIEF.md)
- Original set-ups and numbers. Check against analysis/p*-*.json contexts and the other practice papers; don't reuse their settings.
- Compute every number in Python. Draw any diagram with tools/claude-paper/svgkit.py and look at it as a PNG. Charts the candidate must read (cumulative frequency, stem-and-leaf, displacement–time graphs, etc.) need clear gridlines and values that can be read accurately.
- Mark schemes in OCR H230 style: credit every valid alternative method (M1*/M1dep* where dependent), accept any correct form, never apply detailed-reasoning rules to a part that isn't marked DR.
- Traps: quote examiners' reports or mark schemes **word for word only** (check against analysis/examiners/ and past-papers text). For never-examined bullets there may be no real quote: then say so plainly and explain the likely error from first principles instead of inventing a citation.
- No stem may reveal an earlier part's answer.
- Every part: answer, working (one line per step, each with its reason, plain words), trap, transfers (real parts with the same core, checked to exist; may be empty for never-examined bullets), tags with exact ids (covcheck prints unknown ids), and a `decode` object as in COMBO.md (really, cues, route, family = a real template id from data/templates.json).
- Keep JSON formatting: indent=1, ensure_ascii=False, trailing newline.

## Validate and report
- `python3 tools/claude-paper/build.py --check <your file>`, then build into your scratch folder (`--out`, with `--pab`) and look at every page as PNGs. Don't write into app/pdf.
- covcheck as above, with your file added: report the skills left in your area (should be none) and list every gap bullet of yours with the part that now tests it.
- Commit only your own files (your JSON and its fig/ folder) with the trailer lines you were given, and push. Other writers are committing at the same time: if a push is rejected, `git fetch origin claude/focused-dirac-edl2p0 && git merge --no-edit FETCH_HEAD`, then push again.
