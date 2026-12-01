#!/usr/bin/env node
/* Playwright checks for the AS Maths app.
 *   cd app && python3 -m http.server 8765 &      (serve the app folder)
 *   NODE_PATH=$(npm root -g) node tools/test_app.js [--base http://localhost:8765/] [--shots DIR] [--quick]
 * Every page at 1440 px and iPhone size, light and dark: horizontal overflow and console errors.
 * Flows: question -> reveal mark scheme (cut-out renders); mock -> mark -> grade -> progress;
 * flashcard modes; wording drill; Map <-> Plain list; search palette; phone swipe; diagnostic.
 */
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');
const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = arg('--base', 'http://localhost:8765/');
const SHOTS = arg('--shots', null);
const QUICK = args.includes('--quick');
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });

const results = { pass: 0, fail: 0, failures: [] };
const ok = (name, cond, info = '') => { if (cond) results.pass++; else { results.fail++; results.failures.push(name + (info ? ': ' + info : '')); console.log('FAIL', name, info); } };

async function settle(page, ms = 350) {
  await page.waitForFunction(() => !document.querySelector('#main .skel'), null, { timeout: 15000 }).catch(() => {});
  await page.waitForTimeout(ms);
}
async function overflow(page) {
  return page.evaluate(() => {
    const d = document.documentElement; const over = d.scrollWidth - d.clientWidth;
    if (over <= 1) return null;
    const bad = [];
    for (const el of document.querySelectorAll('body *')) {
      const r = el.getBoundingClientRect();
      if (r.right > d.clientWidth + 1 && r.width > 0 && !el.closest('.tw,.mapwrap,.seg,.pane,dialog')) { bad.push(`${el.tagName.toLowerCase()}.${String(el.className).slice(0, 40)} right=${Math.round(r.right)}`); if (bad.length > 4) break; }
    }
    return `${over}px: ${bad.join(' | ')}`;
  });
}

async function newCtx(browser, kind, scheme) {
  const opts = kind === 'phone'
    ? { ...devices['iPhone 13'], deviceScaleFactor: 1, colorScheme: scheme }
    : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, colorScheme: scheme };
  const ctx = await browser.newContext(opts);
  const page = await ctx.newPage();
  page.errors = [];
  page.on('console', m => { if (m.type() === 'error') page.errors.push(m.text()); });
  page.on('pageerror', e => page.errors.push('pageerror: ' + e.message));
  return { ctx, page };
}

async function sweep(browser, kind, scheme) {
  const { ctx, page } = await newCtx(browser, kind, scheme);
  await page.goto(BASE + '#plan'); await settle(page, 600);
  const ids = await page.evaluate(() => PAGES.map(p => p.id));
  const extra = ['learn-map-R-log-laws', 'learn-map-F-binomial-series', 'q-p1-jun2024-9', 'q-p2-jun2018-6', 'exam-templates-ht-binomial-test', 'exam-guide-calculate', 'learn-calc-exam-setup', 'ref-papers-p2-jun2023', 'prac-mock-p1-jun2024', 'ref-spec-1.05', 'learn-lds-patterns', 'learn-lds-practice', 'learn-cards-sheet', 'learn-cards-booklet', 'exam-nearmiss-drift', 'learn-wording-hyp-hypotheses'];
  const list = QUICK ? ['plan', 'learn-map', 'prac-past'] : [...ids, ...extra];
  for (const id of list) {
    page.errors.length = 0;
    await page.goto(BASE + '#' + id); await settle(page);
    if (id.startsWith('q-') || id.startsWith('ref-papers')) await page.waitForTimeout(900);
    const o = await overflow(page);
    ok(`${kind}/${scheme} #${id} no horizontal overflow`, !o, o || '');
    const errs = page.errors.filter(e => !/favicon|fonts\.g/.test(e));
    ok(`${kind}/${scheme} #${id} no console errors`, !errs.length, errs.slice(0, 3).join(' || '));
    const failed = await page.evaluate(() => !!document.querySelector('#main .wait-state h3') && document.querySelector('#main .wait-state h3').textContent.includes('could not load'));
    ok(`${kind}/${scheme} #${id} renders`, !failed);
    if (SHOTS && (scheme === 'light' || ['plan', 'learn-map', 'q-p1-jun2024-9', 'learn-cards', 'learn-map-F-binomial-series'].includes(id))) await page.screenshot({ path: path.join(SHOTS, `${kind}-${scheme}-${id}.png`), fullPage: false });
  }
  await ctx.close();
}

async function flows(browser) {
  const { ctx, page } = await newCtx(browser, 'desktop', 'light');
  // question -> reveal MS, cut-outs render
  await page.goto(BASE + '#q-p1-jun2024-9'); await settle(page, 1500);
  ok('question cut-out renders a canvas', await page.locator('.cut:not(.ms) canvas').count() > 0);
  await page.locator('[data-act="reveal"]').first().click(); await page.waitForTimeout(1500);
  ok('reveal shows mark-scheme cut-out', await page.locator('.cut.ms canvas').count() > 0);
  ok('reveal shows marking points', await page.locator('.mp .c').count() > 0);
  await page.locator('[data-act="pqsave"]').first().click();
  // keyboard next question
  await page.keyboard.press('ArrowRight'); await settle(page);
  ok('arrow key moves to next question', (await page.evaluate(() => location.hash)).startsWith('#q-p1-jun2024-10'));
  // mock -> mark -> grade -> progress
  await page.goto(BASE + '#prac-mock-p1-jun2024'); await settle(page);
  await page.click('[data-act="mockstart"]'); await settle(page, 600);
  ok('mock timer running', /\d+:\d\d/.test(await page.textContent('#timer')));
  await page.locator('[data-act="mockfinish"]').first().click(); await settle(page, 600);
  const boxes = page.locator('[data-mpid] input[type=checkbox]');
  const n = await boxes.count();
  for (let i = 0; i < n; i += 2) await boxes.nth(i).check();
  const total = await page.textContent('#mocktotal');
  ok('mock running total updates', !/^0 \//.test(total), total);
  await page.locator('[data-act="mocksave"]').first().click(); await page.waitForTimeout(400);
  const grade = (await page.textContent('.grade') || '').trim();
  ok('mock grade shown', /^[A-EU]$/.test(grade), grade);
  await page.goto(BASE + '#prac-progress'); await settle(page);
  ok('progress shows weakest templates', await page.locator('text=Weakest templates').count() > 0);
  // flashcards
  await page.goto(BASE + '#learn-cards-flip'); await settle(page);
  await page.click('[data-act="flip"]');
  ok('flashcard flips', await page.isVisible('#cardback'));
  for (const m of ['reason', 'apply', 'sheet', 'booklet']) {
    await page.click(`[data-act="cardmode"][data-v="${m}"]`); await settle(page);
    ok(`flashcard mode ${m}`, await page.locator(`[data-act="cardmode"][data-v="${m}"][aria-pressed="true"]`).count() === 1);
  }
  await page.click('[data-act="cardmode"][data-v="flip"]'); await settle(page);
  // wording drill
  await page.goto(BASE + '#learn-wording-hyp-hypotheses'); await settle(page);
  await page.fill('textarea', 'H0: p = 0.08, H1: p > 0.08 where p is the proportion of adults');
  await page.click('[data-act="wcheck"]'); await page.waitForTimeout(1500);
  ok('wording drill ticks key phrases', await page.locator('#wres .tick').count() > 0);
  ok('wording drill shows refused wordings', await page.locator('#wres .pen').count() > 0);
  ok('wording drill shows real mark-scheme cut-out', await page.locator('#wres .cut.ms').count() > 0);
  // Map <-> Plain list
  await page.goto(BASE + '#learn-map'); await settle(page);
  ok('map svg drawn', await page.locator('#mapwrap svg .mapnode').count() > 50);
  await page.click('[data-act="mapview"][data-v="list"]'); await settle(page);
  ok('plain list shows 113 items', await page.locator('details[id^="it-"]').count() === 113);
  await page.goto(BASE + '#learn-map'); await settle(page);
  ok('plain list choice remembered', await page.locator('[data-act="mapview"][data-v="list"][aria-pressed="true"]').count() === 1);
  await page.click('[data-act="mapview"][data-v="map"]'); await settle(page);
  // search palette
  await page.keyboard.press('/'); await page.waitForTimeout(300);
  await page.fill('#palq', '2024 p1 9'); await page.waitForTimeout(2500);
  await page.fill('#palq', '2024 p1 9 '); await page.waitForTimeout(300);
  const first = await page.getAttribute('.palit[aria-selected="true"]', 'href').catch(() => null);
  ok('search finds 2024 p1 9', first && first.startsWith('#q-p1-jun2024-9'), first);
  await page.keyboard.press('Enter'); await settle(page);
  ok('search Enter navigates', (await page.evaluate(() => location.hash)).startsWith('#q-p1-jun2024-9'));
  await page.keyboard.press('Control+k'); await page.waitForTimeout(200);
  await page.fill('#palq', 'log laws'); await page.waitForTimeout(300);
  ok('search finds Map nodes', await page.locator('.palit[href^="#learn-map-"]').count() > 0);
  await page.keyboard.press('Escape');
  // diagnostic
  await page.goto(BASE + '#prac-diag'); await settle(page);
  await page.click('[data-act="diagstart"]'); await settle(page);
  await page.locator('[data-act="diagfinish"]').first().click(); await settle(page);
  await page.locator('[data-act="step"][data-d="1"]').first().click();
  await page.click('[data-act="diagsave"]'); await settle(page);
  ok('diagnostic result saved', await page.locator('text=Your result').count() > 0);
  await page.goto(BASE + '#plan'); await settle(page);
  ok('plan reordered by diagnostic', await page.locator('text=Reordered by your diagnostic').count() > 0);
  // plan tick persists
  await page.locator('[data-act="ptick"]').first().check();
  await page.reload(); await settle(page);
  ok('plan tick persists', await page.locator('[data-act="ptick"]:checked').count() >= 1);
  // old-spec page: banner, only on-spec
  await page.goto(BASE + '#prac-old-indices-surds'); await settle(page);
  ok('old-spec banner shown', await page.locator('text=Old specification (pre-2017)').count() > 0);
  await ctx.close();

  // phone: swipe and tab bar
  const ph = await newCtx(browser, 'phone', 'light');
  await ph.page.goto(BASE + '#q-p2-jun2024-3'); await settle(ph.page, 800);
  await ph.page.evaluate(() => {
    const el = document.querySelector('#qview');
    const mk = (type, x) => { const t = new Touch({ identifier: 1, target: el, clientX: x, clientY: 300 }); el.dispatchEvent(new TouchEvent(type, { touches: type === 'touchend' ? [] : [t], changedTouches: [t], bubbles: true })); };
    mk('touchstart', 320); mk('touchend', 80);
  });
  await settle(ph.page);
  ok('phone swipe goes to next question', (await ph.page.evaluate(() => location.hash)) === '#q-p2-jun2024-4', await ph.page.evaluate(() => location.hash));
  ok('phone tab bar visible', await ph.page.isVisible('#tabbar'));
  await ph.page.click('#tabbar a[data-tab="learn"]'); await settle(ph.page);
  ok('phone tab opens Learn list', (await ph.page.evaluate(() => location.hash)) === '#learn');
  ok('phone section list items', await ph.page.locator('.hubit').count() >= 8);
  await ph.page.click('#msearch'); await ph.page.waitForTimeout(200);
  ok('phone full-screen search with Cancel', await ph.page.isVisible('#palcancel'));
  await ph.page.click('#palcancel');
  const fs16 = await ph.page.evaluate(() => getComputedStyle(document.querySelector('#palq')).fontSize);
  ok('phone search input is 16px', fs16 === '16px', fs16);
  await ph.ctx.close();
}

(async () => {
  const browser = await chromium.launch();
  try {
    for (const kind of ['desktop', 'phone']) for (const scheme of ['light', 'dark']) { console.log('sweep', kind, scheme); await sweep(browser, kind, scheme); }
    console.log('flows'); await flows(browser);
  } finally { await browser.close(); }
  console.log(`\n${results.pass} passed, ${results.fail} failed`);
  if (results.fail) { console.log(results.failures.join('\n')); process.exit(1); }
})().catch(e => { console.error(e); process.exit(2); });
