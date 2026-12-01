# Resume note: interactive simulations

## Status: done and verified (2026-12-01)
- app/sims/sims.js: all 14 sims (transformations, quadratic, circle-line, chord-to-tangent, riemann, stationary, exp-log, unit-circle, binomial, vectors, suvat-vt, kinematics-calculus, pulley, venn) + SIM_GUIDES (template/knowledge ids validated against app/data).
- app/sims/demo.html (test bench with theme toggle), app/sims/README.md.
- Not yet wired into app/index.html (that file belongs to the restyle work).

## Theme
- All sim colours and fonts come from CSS custom properties. The scoped CSS reads private aliases (`--s-ink`, `--s-surface`, `--s-rule`, `--s-accent`, `--s-amber`, `--s-mono`, ...) set on `.sim`, and each alias accepts either the demo names (`--surface`, `--rule`, `--accent`, `--amber`, `--font-*`) or the app's names (`--sheet`, `--line`, `--learn`, `--prac`, `--f-mono`/`--f-body`/`--f-write`). Hex values are only last-resort fallbacks.
- Canvas colours come from `readTheme()` (TOKENS alias lists, now including `--prac`, `--ref`, `--f-*`). Changes to `data-theme`/`class`/`style` on `<html>` or to prefers-color-scheme trigger a re-read and redraw.

## Polish applied this round
1. transformations: "3 sin(2(x + 30)) + 1" (no space before the bracket; space after a numeric coefficient for sin/ln).
2. unit-circle cos symmetry: "θ = −107.46° (same as 360° − 107.46° = 252.54°)".
3. vectors parallel test: "(zero exactly when the components are in the same ratio)".
4. venn: no repeated fraction when already simplest ("17/45 = 0.3778"); compound labels bracketed ("n(C ∩ (A ∪ B))").
5. Visual fixes after reviewing screenshots: y-axis tick labels no longer drawn under the axis name when the labels sit right of the axis (binomial/exp-log at 390 px); circle-line and vectors plots allowed taller (maxH 600) so the equal-scale grid is not stretched to ±20 at desktop width.

## Verification (all passing)
- tools/builds/sims/test.js: Playwright at 1280 and 390 px, light and dark, in two modes: `demo` (demo.html tokens) and `app` (the token blocks read live from app/index.html, with the demo names switched off). No console errors or warnings, no horizontal overflow, every control exercised. Screenshots go to tools/builds/sims/shots/ (`-app` suffix for app mode). Run: `node tools/builds/sims/test.js [demo,app]`.
- tools/builds/sims/verify.js: 39 states' readouts written to tools/builds/sims/readouts.json; values previously checked against Python (quadratic, circle-line, chords, Riemann sums, stationary points, exp-log regression, trig solutions, binomial critical regions, vectors, suvat, kinematics, pulley, Venn) and spot-checked again after this round (unchanged).

## Known minor items (left as is)
- Some point labels can sit on a line at 390 px (e.g. "(2, 1)" in circle-line, "minimum" in stationary); they have a paper-coloured halo and stay readable.
- If app/index.html renames tokens again, add the new names to TOKENS and the `.sim{--s-*}` alias line in sims.js; test.js app mode will show it.
