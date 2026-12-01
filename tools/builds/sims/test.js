const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const OUT = path.join(__dirname, 'shots');
const URL = 'file:///home/user/aslevelmathspastpapers/app/sims/demo.html';
// The app's own token blocks (read fresh from app/index.html so a restyle there is picked up),
// with the demo's token names switched off so the sims must resolve the app's names.
const fs = require('fs');
const appCss = fs.readFileSync('/home/user/aslevelmathspastpapers/app/index.html', 'utf8');
const blocks = [];
{ const re = /(@media \(prefers-color-scheme: dark\)\{:root:not\(\[data-theme="light"\]\)\{[^}]*\}\}|:root\[data-theme="dark"\]\{[^}]*\}|:root\{[^}]*\})/g; let m; while ((m = re.exec(appCss)) && blocks.length < 3) blocks.push(m[1]); }
const APP_TOKENS = blocks.join('\n') + '\n:root:root,:root:root[data-theme]{--paper:var(--ground);--surface:initial;--rule:initial;--accent:initial;--amber:initial;--teal:initial;--font-body:initial;--font-mono:initial;--font-serif:initial}\nbody{background-color:var(--ground)}section,button.theme{background:var(--sheet);border-color:var(--line)}';
if (blocks.length !== 3) console.error('WARNING: found', blocks.length, 'token blocks in app/index.html');
const MODES = (process.argv[2] || 'demo,app').split(',');
(async () => {
  const browser = await chromium.launch();
  const results = [];
  for (const mode of MODES) for (const [w, hgt] of [[1280, 900], [390, 844]]) for (const theme of ['light', 'dark']) {
    const sfx = mode === 'app' ? '-app' : '';
    const prep = async (page) => { if (mode === 'app') { await page.addStyleTag({ content: APP_TOKENS }); await page.evaluate(t => document.documentElement.setAttribute('data-theme', t), theme); await page.waitForTimeout(200); } };
    const ctx = await browser.newContext({ viewport: { width: w, height: hgt }, deviceScaleFactor: 1, colorScheme: theme });
    const page = await ctx.newPage();
    const errs = [];
    page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ': ' + m.text()); });
    page.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await page.goto(URL + '?theme=' + theme);
    await page.waitForTimeout(500);
    await prep(page);
    const ov = await page.evaluate(() => {
      const de = document.documentElement, bad = [];
      document.querySelectorAll('.sim *').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > de.clientWidth + 0.5 && !e.closest('.sim-tablewrap')) bad.push(e.tagName + '.' + e.className + ' ' + Math.round(r.right)); });
      return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 8) };
    });
    // exercise every control once
    await page.evaluate(() => {
      document.querySelectorAll('.sim input[type=range]').forEach(i => { i.value = (+i.min + +i.max) / 2; i.dispatchEvent(new Event('input', { bubbles: true })); });
      document.querySelectorAll('.sim select').forEach(s => { const n = s.options.length; s.selectedIndex = n - 1; s.dispatchEvent(new Event('change', { bubbles: true })); s.selectedIndex = 0; s.dispatchEvent(new Event('change', { bubbles: true })); });
    });
    await page.goto(URL + '?theme=' + theme);
    await page.waitForTimeout(400);
    await prep(page);
    const ids = await page.evaluate(() => Object.keys(SIMS));
    for (const id of ids) {
      const el = await page.$('#' + id);
      await el.screenshot({ path: `${OUT}/${id}-${w}-${theme}${sfx}.png` });
    }
    results.push({ mode, w, theme, overflow: ov, errs });
    await ctx.close();
  }
  console.log(JSON.stringify(results, null, 1));
  await browser.close();
})();
