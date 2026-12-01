const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const OUT = path.join(__dirname, 'shots');
const URL = 'file:///home/user/aslevelmathspastpapers/app/sims/demo.html';
(async () => {
  const browser = await chromium.launch();
  const results = [];
  for (const [w, hgt] of [[1280, 900], [390, 844]]) for (const theme of ['light', 'dark']) {
    const ctx = await browser.newContext({ viewport: { width: w, height: hgt }, deviceScaleFactor: 1, colorScheme: theme });
    const page = await ctx.newPage();
    const errs = [];
    page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ': ' + m.text()); });
    page.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await page.goto(URL + '?theme=' + theme);
    await page.waitForTimeout(500);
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
    const ids = await page.evaluate(() => Object.keys(SIMS));
    for (const id of ids) {
      const el = await page.$('#' + id);
      await el.screenshot({ path: `${OUT}/${id}-${w}-${theme}.png` });
    }
    results.push({ w, theme, overflow: ov, errs });
    await ctx.close();
  }
  console.log(JSON.stringify(results, null, 1));
  await browser.close();
})();
