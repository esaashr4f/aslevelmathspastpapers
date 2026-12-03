// Print the visible text of app pages, for reading them as a reader would.
// Usage: (cd app && python3 -m http.server 8765 &) ; node tools/page_text.js '#start' '#learn-map-N-LOG-definition' ...
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  for (const h of process.argv.slice(2)) {
    await p.goto('http://localhost:8765/' + h); await p.waitForTimeout(1500);
    await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    await p.waitForTimeout(300);
    const t = await p.evaluate(() => (document.querySelector('main') || document.body).innerText);
    console.log('\n========== ' + h + ' ==========\n' + t);
  }
  await b.close();
})();
