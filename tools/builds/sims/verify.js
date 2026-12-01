const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const cases = [
  ['transformations', { base: 'sq', a: 2, b: 1, c: -1, d: -3 }],
  ['transformations', { base: 'sin', a: 3, b: 2, c: 30, d: 1 }],
  ['quadratic', { a: 2, b: -3, c: -5 }],
  ['quadratic', { a: 1, b: 4, c: 4 }],
  ['quadratic', { a: 1, b: 2, c: -4 }],
  ['circle-line', { a: 2, b: 1, r: 3, m: 1, k: 0 }],
  ['circle-line', { a: 2, b: 1, r: 3, m: 1, k: 0 }, 'Tangent above'],
  ['chord-to-tangent', { curve: 'sq', x: 1, s: -1 }],
  ['chord-to-tangent', { curve: 'cube', x: 1, s: -1 }],
  ['chord-to-tangent', { curve: 'exp', x: 0, s: -2, left: true }],
  ['riemann', { curve: 'sq', a: 0, b: 3, n: 10, method: 'left' }],
  ['riemann', { curve: 'sq', a: 0, b: 3, n: 10, method: 'mid' }],
  ['riemann', { curve: 'cub2', a: 0, b: 4, n: 8, method: 'right' }],
  ['riemann', { curve: 'cub', a: -2, b: 2, n: 4, method: 'left' }],
  ['stationary', { c: [1, 9, -6, 1, 0] }],
  ['stationary', { c: [0, 0, 0, 0, 1] }],
  ['stationary', { c: [0, 0, 0, 1, 0] }],
  ['stationary', { c: [0, 0, 0, -4, 1] }],
  ['exp-log', { mode: 'exp', A: 5, k: 0.3, sigma: 0.08, N: 8, seed: 7 }],
  ['exp-log', { mode: 'pow', A: 3, n: 1.5, sigma: 0, N: 6, seed: 7 }],
  ['unit-circle', { fn: 'sin', k: 0.5, m: 3, iv: 'a' }],
  ['unit-circle', { fn: 'cos', k: -0.3, m: 1, iv: 'b' }],
  ['unit-circle', { fn: 'tan', k: 2, m: 2, iv: 'a' }],
  ['unit-circle', { fn: 'sin', k: -1, m: 1, iv: 'c' }],
  ['binomial', { n: 20, p: 0.3, x: 3, mode: 'prob' }],
  ['binomial', { n: 20, p: 0.3, x: 2, mode: 'test', tail: 'lower', level: 0.05 }],
  ['binomial', { n: 20, p: 0.3, x: 9, mode: 'test', tail: 'upper', level: 0.05 }],
  ['binomial', { n: 20, p: 0.5, x: 15, mode: 'test', tail: 'two', level: 0.1 }],
  ['vectors', { ax: 3, ay: 4, bx: 6, by: 8 }],
  ['vectors', { ax: 3, ay: 1, bx: -2, by: 5 }],
  ['suvat-vt', { u: 2, a: 1.5, t: 4 }],
  ['suvat-vt', { u: 10, a: -2, t: 8 }],
  ['suvat-vt', { multi: true }],
  ['kinematics-calculus', {}],
  ['pulley', { m1: 3, m2: 2, h: 2, tb: 1 }],
  ['pulley', { m1: 2, m2: 5, h: 0.5, tb: 3 }],
  ['venn', {}],
  ['venn', { n2: { 1: 12, 3: 8, 2: 12, 0: 18 }, ev: 0, given: 1 }],
  ['venn', { sets: 3, ev: 2, given: 9 }],
];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.setContent('<!doctype html><meta charset=utf-8><div id=x></div>');
  await page.addScriptTag({ path: '/home/user/aslevelmathspastpapers/app/sims/sims.js' });
  const out = [];
  for (const [id, state, btn] of cases) {
    const txt = await page.evaluate(async ([id, state, btn]) => {
      const host = document.getElementById('x'); host.innerHTML = '';
      const m = SIMS[id].mount(host, { state: JSON.parse(JSON.stringify(state)) });
      if (btn) [...host.querySelectorAll('button')].find(b => b.textContent === btn).click();
      await new Promise(r => requestAnimationFrame(() => r()));
      const t = host.querySelector('.sim-out').innerText;
      m.destroy();
      return t;
    }, [id, state, btn]);
    out.push({ id, state, btn, txt });
  }
  require('fs').writeFileSync(__dirname + '/readouts.json', JSON.stringify(out, null, 1));
  console.log('cases', out.length, 'errors', JSON.stringify(errs));
  await browser.close();
})();
