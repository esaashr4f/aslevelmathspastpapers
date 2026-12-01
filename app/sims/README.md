# Simulations (app/sims)

Hand-written canvas simulations for the H230 revision app. No libraries, no ES modules: `sims.js` is a plain script.

## API
- `window.SIMS[id] = { title, mount(el, opts) -> { destroy() } }`
- `opts.state` (optional) is shallow-merged into the sim's initial state (keys are listed at the top of each `mount*` function, e.g. `{ state: { n: 20, p: 0.3, mode: 'test' } }`).
- `window.SIM_GUIDES[id] = { what_it_shows, try_this: [...], exam_link, templates: [...], knowledge: [...] }` — `templates` / `knowledge` are ids in `data/templates.json` / `data/knowledge.json` (all validated).

ids: transformations, quadratic, circle-line, chord-to-tangent, riemann, stationary, exp-log, unit-circle, binomial, vectors, suvat-vt, kinematics-calculus, pulley, venn.

## Behaviour
- Colours only from CSS custom properties on `:root` (`--ink`, `--ink-2`, `--paper`, `--surface`, `--grid`, `--rule`, `--accent`, `--pen`, `--tick`, `--amber`, `--teal`, `--font-mono/body/serif`), read at mount and re-read when `data-theme`/class/style on `<html>` or `prefers-color-scheme` changes. Light/dark fallbacks if a token is missing.
- Scoped CSS injected once (`#sims-css`), everything under `.sim`. Layout uses a container query (`sim`, 700 px).
- Canvases follow container width (ResizeObserver) and devicePixelRatio. Sliders are `<input type=range>` with labels and `<output>` (tabular numbers). Drag handles (circle centre, vector heads, unit-circle point) always have slider equivalents.
- `prefers-reduced-motion`: the only animation (pulley Play) is replaced by the time slider.

## Testing
`demo.html` mounts all sims with a theme toggle (`?theme=dark`, `?sim=<id>`).
