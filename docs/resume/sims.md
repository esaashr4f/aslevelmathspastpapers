# Resume note: interactive simulations (paused by lead)

## Done and verified
- app/sims/sims.js: all 14 sims built (transformations, quadratic, circle-line, chord-to-tangent, riemann, stationary, exp-log, unit-circle, binomial, vectors, suvat-vt, kinematics-calculus, pulley, venn) + SIM_GUIDES (all template/knowledge ids validated against app/data).
- app/sims/demo.html (theme toggle), app/sims/README.md.
- Playwright (deviceScaleFactor 1) at 1280 and 390 px, light + dark: no console errors, no horizontal overflow; all controls exercised without errors. Screenshots reviewed; first round of layout fixes applied.
- Numbers: 39 states captured from the live readouts and checked against Python (quadratic roots/vertex, circle-line Δ/intersections/tangent k, chord gradients, Riemann sums and signed/total areas, stationary points incl. x⁴/x³ f″=0 cases, exp-log regression recomputed from its table, trig solutions incl. 3θ and tan 2θ, binomial cumulative probs/critical regions/actual levels, vector magnitudes/directions/parallel test, suvat incl. turning case distance 34, kinematics disp 20/dist 28, pulley a=1.96 T=23.52 max 3.176 and floor case, Venn fractions/independence). All matched.
- Scripts: scratchpad sims/test.js (screens) and sims/verify.js (readouts) — scratchpad may be cleared.

## Small polish not yet applied (cosmetic text only)
1. transformations equation spacing: "3sin (2(x + 30)) + 1" -> "3 sin(2(x + 30)) + 1" (BASES.sin/ln wrap + space after coefficient).
2. unit-circle cos symmetry line prints "θ = −107.46 = −107.46°": print once, plus "(same as 360° − α)".
3. vectors parallel test: why-text starting "0 exactly when…" reads as "= 0 0"; reword "(zero exactly when…)".
4. venn: "17/45 = 17/45 = 0.3778" duplicate when already simplified; bracket compound labels ("C ∩ (A ∪ B)").
5. Re-run screenshots after the round-1 layout fixes (not re-checked visually yet; syntax check passed).

## Next steps
Apply 1–4, re-run test.js and verify.js, view screenshots, then report.
