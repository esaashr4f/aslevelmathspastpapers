#!/usr/bin/env node
/* Playwright checks for the AS Maths app.
 *   cd app && python3 -m http.server 8765 &      (serve the app folder)
 *   NODE_PATH=$(npm root -g) node tools/test_app.js [--base http://localhost:8765/] [--shots DIR] [--quick]
 * Every page at 1440 px and iPhone size, light and dark: horizontal overflow and console errors.
 * Flows: question -> reveal mark scheme (cut-out renders); mock -> mark -> grade -> progress;
 * flashcard modes; wording drill; Map <-> Plain list; search palette; phone swipe; diagnostic.
 * Plain-words layer: first visit lands on #start; glossary page; a glossary pop-over opens and closes;
 * a Map node, a skill and a walkthrough with a plain layer (test fixtures injected into the loaded data
 * when the real plain data are not written yet). --plain-shots DIR saves screenshots of these.
 * Original practice papers (Claude Papers, Combination Papers): a fixture built from
 * claude-paper/source/_test.json by tools/cp_fixture.py is served in place of data/coverage.json and its
 * PDFs (--cp-fixture DIR to reuse one; --cp-shots DIR for screenshots; --cp-only to run just these):
 * series chips, cut-outs and extra panels, transfers link, question-index clamp, mock with averaged
 * boundaries and plan ratings, progress panel, full papers, search, and a missing or empty coverage.json.
 */
const { chromium, devices } = require('playwright');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = arg('--base', 'http://localhost:8765/');
const SHOTS = arg('--shots', null);
const QUICK = args.includes('--quick');
const PSHOTS = arg('--plain-shots', null);
const CPSHOTS = arg('--cp-shots', null);
if (CPSHOTS) fs.mkdirSync(CPSHOTS, { recursive: true });
if (PSHOTS) fs.mkdirSync(PSHOTS, { recursive: true });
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

/* fixtures: a plain layer on one Map node, one skill and one walkthrough, and one glossary term,
   added to the data already loaded in the page (real data, when present, is kept and used too) */
const NODE = 'N-NUM-times-zero';
async function injectFixtures(page) {
  return page.evaluate(async (NODE) => {
    const [m] = await need('map');
    const n = m.nodes.find(x => x.id === NODE);
    if (n) n.plain = { // always the fixture: the test checks rendering, not the real wording
      title: 'Zero times any number is zero',
      intro: 'When you multiply any number by zero, the answer is **zero**. This page proves it using only the basic rules of arithmetic, so it is a zorblax you never have to take on trust.',
      example: { question: 'Show that 7 × 0 = 0.', lines: ['0 + 0 = 0, because adding 0 changes nothing', '[M1] 7 × (0 + 0) = 7 × 0 + 7 × 0, multiplying out the bracket', '[A1] 7 × 0 = 7 × 0 + 7 × 0, so take 7 × 0 from both sides: 7 × 0 = 0'], answer: '7 × 0 = 0' },
      statement: 'Any number multiplied by zero gives zero.',
      steps: (n.derivation || []).map((s, i) => `Plain step ${i + 1}: what this line does, in words.`),
      symbols: ['a: any real number (a number on the number line)', '×: multiply'],
      exam_plain: 'You are never asked to prove this on its own. It is used inside other answers.',
    };
    const sk = live('skills') ? (await need('skills'))[0] : null;
    const s0 = sk && skillList(sk).find(x => Array.isArray(x.working) && x.working.length);
    if (s0 && !s0.plain) { s0.plain = { plain: 'Expanding means multiplying out brackets so there are none left.', why_works: 'Multiplication spreads over addition: a(b + c) = ab + ac.', when: 'The question says expand, multiply out or simplify a product of brackets.' }; s0.working.forEach((w, i) => { if (!w.plain) w.plain = `Plain working step ${i + 1}.`; }); }
    const wk = live('walk') ? (await need('walkthroughs'))[0] : null;
    const w0 = wk && findList(wk)[0];
    if (w0 && !w0.in_plain_words) w0.in_plain_words = 'The question gives you a curve and asks where it crosses the x-axis.';
    if (live('glossary')) await glossReady();
    const fx = { id: 'zorblax-fixture', term: 'zorblax', aliases: ['zorblax'], kind: 'word', plain: 'A made-up word that only the app test uses.', example: 'One zorblax, two zorblaxes.' };
    D.core.sources.glossary = Object.assign(D.core.sources.glossary || {}, { present: true });
    D.glossary = { terms: [...(D.glossary ? glTerms(D.glossary) : []).filter(t => t.id !== fx.id), fx] };
    GL = null;
    return { node: !!n, skill: s0 ? String(s0.id) : null, walk: w0 ? String(w0.id != null ? w0.id : 0) : null };
  }, NODE);
}

async function plainFlows(browser) {
  for (const [kind, scheme] of [['desktop', 'light'], ['phone', 'dark']]) {
    const tag = `${kind}/${scheme}`;
    const { ctx, page } = await newCtx(browser, kind, scheme);
    page.errors.length = 0;
    await page.goto(BASE); await settle(page, 600);
    ok(`${tag} first visit lands on #start`, (await page.evaluate(() => location.hash)) === '#start', await page.evaluate(() => location.hash));
    ok(`${tag} #start renders the front cover`, await page.locator('.cover h1').count() === 1);
    if (PSHOTS) await page.screenshot({ path: path.join(PSHOTS, `plain-${kind}-${scheme}-start.png`) });
    await page.goto(BASE + '?again'); await settle(page, 600);
    ok(`${tag} later visits open the study plan`, (await page.evaluate(() => location.hash)) !== '#start');
    ok(`${tag} Start here is in the navigation`, await page.locator(kind === 'phone' ? '.startlink[href="#start"]' : '#side a[href="#start"]').count() === 1);
    const fx = await injectFixtures(page);
    // Map node with a plain layer
    await page.evaluate(n => { location.hash = 'learn-map-' + n; }, NODE); await settle(page, 600);
    const info = await page.evaluate(() => {
      const pos = sel => { const e = document.querySelector('#main ' + sel); return e ? [...document.querySelectorAll('#main *')].indexOf(e) : -1; };
      return { h1: (document.querySelector('#main h1') || {}).textContent, lede: pos('.lede'), book: pos('.book'), plainst: pos('.plainst'), formal: pos('.formal .statement'),
        steps: document.querySelectorAll('#main .chain .pstep').length, syms: document.querySelectorAll('#main .chain .sym').length, symlist: document.querySelectorAll('#main .symlist li').length,
        examplain: document.querySelectorAll('#main .examplain').length, because: [...document.querySelectorAll('#main .because')].map(a => a.textContent) };
    });
    ok(`${tag} Map node shows the plain title`, fx.node && info.h1 === 'Zero times any number is zero', info.h1);
    ok(`${tag} Map node plain order: intro, example, plain rule, formal rule`, info.lede >= 0 && info.lede < info.book && info.book < info.plainst && info.plainst < info.formal, JSON.stringify(info));
    ok(`${tag} Map node derivation: plain steps with symbols beneath`, info.steps > 0 && info.steps === info.syms, `${info.steps}/${info.syms}`);
    ok(`${tag} Map node symbols list and exam note`, info.symlist === 2 && info.examplain === 1);
    ok(`${tag} reason links never show a raw id`, info.because.length > 0 && !info.because.some(t => /^[A-Z]{1,6}-[A-Za-z0-9-]+$/.test(t.trim())), info.because.join(' | '));
    // glossary pop-over
    const gt = page.locator('.gt[data-gid="zorblax-fixture"]');
    ok(`${tag} glossary term underlined once`, await gt.count() === 1, String(await gt.count()));
    if (await gt.count()) {
      if (kind === 'phone') await gt.tap(); else await gt.click();
      await page.waitForTimeout(150);
      ok(`${tag} pop-over opens`, await page.isVisible('#glpop') && (await gt.getAttribute('aria-expanded')) === 'true');
      ok(`${tag} pop-over shows the plain meaning`, (await page.textContent('#glpop')).includes('made-up word'));
      const o = await overflow(page); ok(`${tag} pop-over causes no horizontal overflow`, !o, o || '');
      if (PSHOTS) await page.screenshot({ path: path.join(PSHOTS, `plain-${kind}-${scheme}-popover.png`) });
      await page.keyboard.press('Escape'); await page.waitForTimeout(100);
      ok(`${tag} Escape closes the pop-over`, !(await page.isVisible('#glpop')) && (await gt.getAttribute('aria-expanded')) === 'false');
      if (kind === 'desktop') {
        await page.keyboard.press('Shift+Tab'); await page.keyboard.press('Tab'); await page.waitForTimeout(100);
        ok(`${tag} keyboard focus opens the pop-over`, await page.isVisible('#glpop'));
        await page.mouse.click(5, 300); await page.waitForTimeout(100);
        ok(`${tag} clicking elsewhere closes the pop-over`, !(await page.isVisible('#glpop')));
        await gt.click(); await page.waitForTimeout(100);
        await page.click('#glpop .gp-more'); await settle(page, 500);
        ok(`${tag} pop-over "More" opens the glossary entry`, (await page.evaluate(() => location.hash)) === '#ref-glossary-zorblax-fixture' && await page.locator('.glent.hit').count() === 1);
      }
    }
    if (PSHOTS) { await page.evaluate(n => { location.hash = 'learn-map-' + n; }, NODE); await settle(page, 500); await page.screenshot({ path: path.join(PSHOTS, `plain-${kind}-${scheme}-map-node.png`), fullPage: kind === 'desktop' }); }
    // glossary page
    await page.evaluate(() => { location.hash = 'ref-glossary'; }); await settle(page, 500);
    ok(`${tag} glossary page lists terms`, await page.locator('.glent').count() >= 1);
    await page.fill('#glq', 'zorblax'); await page.waitForTimeout(100);
    ok(`${tag} glossary search filters`, await page.locator('.glent:not([hidden])').count() === 1);
    await page.fill('#glq', '');
    if (PSHOTS) await page.screenshot({ path: path.join(PSHOTS, `plain-${kind}-${scheme}-glossary.png`) });
    // skill and walkthrough plain layers
    if (fx.skill) {
      await page.evaluate(id => { location.hash = 'learn-skills-' + id; }, fx.skill); await settle(page, 400);
      ok(`${tag} skill shows What this means / Why it works / How you spot it`, await page.locator('.plainbox h4').count() === 3);
      ok(`${tag} skill working shows plain text with symbols beneath`, await page.locator('.book .sym').count() > 0);
    }
    if (fx.walk) {
      await page.evaluate(id => { location.hash = 'exam-walk-' + id; }, fx.walk); await settle(page, 400);
      ok(`${tag} walkthrough shows what the question is asking`, await page.locator('text=What the question is asking').count() === 1);
    }
    const o2 = await overflow(page); ok(`${tag} plain pages no horizontal overflow`, !o2, o2 || '');
    const errs = page.errors.filter(e => !/favicon|fonts\.g/.test(e));
    ok(`${tag} plain flows no console errors`, !errs.length, errs.slice(0, 3).join(' || '));
    await ctx.close();
  }
}


/* ---------- original practice papers ---------- */
function cpFixture() {
  const dir = arg('--cp-fixture', null) || fs.mkdtempSync(path.join(os.tmpdir(), 'cp-fixture-'));
  if (!fs.existsSync(path.join(dir, 'coverage.json'))) execFileSync('python3', [path.join(__dirname, 'cp_fixture.py'), dir], { stdio: 'inherit' });
  return dir;
}
/** serve the practice data: mode 'fixture' (the fixture), '404' (core says present, file missing), 'empty' ({}) */
async function cpRoutes(ctx, mode, dir) {
  await ctx.route(/\/data\/core\.json(\?.*)?$/, async route => {
    const r = await route.fetch(); const j = await r.json();
    j.sources.coverage = { present: true, file: 'data/coverage.json' };
    await route.fulfill({ response: r, body: JSON.stringify(j), headers: { 'content-type': 'application/json' } });
  });
  await ctx.route(/\/data\/coverage\.json(\?.*)?$/, route => mode === 'fixture' ? route.fulfill({ path: path.join(dir, 'coverage.json'), contentType: 'application/json' })
    : mode === 'empty' ? route.fulfill({ body: '{}', contentType: 'application/json' }) : route.fulfill({ status: 404, body: 'not found' }));
  if (dir) await ctx.route(/\/pdf\/p2-test[^/]*\.pdf$/, route => route.fulfill({ path: path.join(dir, 'pdf', route.request().url().split('/').pop()), contentType: 'application/pdf' }));
}
const realErrs = page => page.errors.filter(e => !/favicon|fonts\.g|Failed to load resource/.test(e));

async function practiceFlows(browser) {
  const dir = cpFixture();
  const { ctx, page } = await newCtx(browser, 'desktop', 'light');
  await cpRoutes(ctx, 'fixture', dir);
  await page.goto(BASE + '#q-p2-test-1'); await settle(page, 1500);
  // isolation: nothing from coverage.json in the real-question indexes or counts
  const iso = await page.evaluate(() => ({ cp: Object.keys(CP.paper), ixParts: Object.keys(IX.parts).filter(k => k.includes('test')).length, ixPaper: Object.keys(IX.paper).filter(k => k.includes('test')).length,
    byPaper: Object.keys(IX.byPaper).filter(k => k.includes('test')).length, counts: D.core.counts.parts, papers: D.core.papers.length, parts: D.parts.parts.length }));
  ok('practice: fixture papers loaded', iso.cp.join() === 'p2-test,p2-test-combo-a', iso.cp.join());
  ok('practice: never in the real-question indexes', !iso.ixParts && !iso.ixPaper && !iso.byPaper, JSON.stringify(iso));
  ok('practice: real counts unchanged', iso.counts === iso.parts && iso.papers === 19, JSON.stringify(iso));
  // chips: one per series, dashed, after the real sessions, only for the paper the series exists for
  const chips = await page.$$eval('.navonly-desk .sessgrid .sess.cp', l => l.map(a => [a.textContent.trim(), getComputedStyle(a).borderTopStyle, !!a.previousElementSibling]));
  ok('practice: series chips on Paper 2', chips.length === 2 && /^Claude Paper/.test(chips[0][0]) && /^Combination A/.test(chips[1][0]), JSON.stringify(chips));
  ok('practice: chips are dashed and come after the real sessions', chips.every(c => c[1] === 'dashed' && c[2]), JSON.stringify(chips));
  ok('practice: chip note says these are not real OCR papers', /not set them|did not set/.test(await page.textContent('.navonly-desk .cpnote')));
  ok('practice: current chip marked', await page.locator('.navonly-desk .sess.cp[data-cp="p2-test"][aria-current="true"]').count() === 1);
  // a practice part: question cut-out, then mark-scheme cut-out and the extra panels
  ok('practice: question cut-out renders a canvas', await page.locator('#qview > .cut:not(.ms) canvas').count() > 0);
  if (CPSHOTS) await page.screenshot({ path: path.join(CPSHOTS, 'desktop-practice-top.png') });
  await page.locator('.cpcard [data-act="reveal"]').first().click(); await page.waitForTimeout(1500);
  const card = page.locator('.cpcard').first();
  ok('practice: mark-scheme cut-out renders a canvas', await card.locator('.cut.ms canvas').count() > 0);
  const panels = await card.locator('[data-panel]').evaluateAll(l => l.map(d => d.dataset.panel));
  ok('practice: worked solution, trap and transfers panels', ['working', 'trap', 'transfers'].every(k => panels.includes(k)), panels.join());
  ok('practice: no decode panel on a Claude Paper part without one', !panels.includes('decode'));
  await card.locator('[data-panel="working"] summary').click();
  ok('practice: worked solution draws the maths', await card.locator('[data-panel="working"] .tx sup').count() > 0);
  await page.locator('[data-act="step"][data-d="1"]').first().click(); await page.locator('[data-act="cpqsave"]').first().click();
  const store1 = await page.evaluate(() => ({ pqKeys: Object.keys(store.get('pq', {})).filter(k => k.includes('test')).length, cpq2: store.get('cpq', {}) }));
  ok('practice: self-mark stored apart from real parts', store1.cpq2['p2-test-1(a)'] === 1 && store1.pqKeys === 0, JSON.stringify(store1));
  if (CPSHOTS) { await card.locator('[data-panel="trap"] summary').click(); await card.locator('[data-panel="transfers"] summary').click(); await page.waitForTimeout(300); await card.screenshot({ path: path.join(CPSHOTS, 'desktop-practice-part.png') }); await page.screenshot({ path: path.join(CPSHOTS, 'desktop-practice-viewer.png') }); }
  // transfers link jumps to the real part
  if (!(await card.locator('[data-panel="transfers"]').evaluate(d => d.open))) await card.locator('[data-panel="transfers"] summary').click();
  await card.locator('[data-transfer="p2-jun2024-5(a)"]').click(); await settle(page, 600);
  ok('practice: transfers link jumps to the real question', (await page.evaluate(() => location.hash)) === '#q-p2-jun2024-5-a' && /Question 5/.test(await page.textContent('#qview h1')), await page.evaluate(() => location.hash));
  ok('practice: real question shows no practice note', await page.locator('#qview .cpnote').count() === 0);
  // decode on a Combination Paper part
  await page.goto(BASE + '#q-p2-test-combo-a-2'); await settle(page, 800);
  ok('practice: Combination chip opens its paper', /Question 2/.test(await page.textContent('#qview h1')));
  await page.locator('.cpcard [data-act="reveal"]').first().click(); await page.waitForTimeout(300);
  const dc = page.locator('.cpcard').first().locator('[data-panel="decode"]');
  ok('practice: decode panel on a Combination Paper part', await dc.count() === 1);
  await dc.locator('summary').click();
  ok('practice: decode shows really, cues, route and family', (await dc.locator('.cpxb b').allTextContents()).length === 4 && await dc.locator('ol li').count() === 2);
  // clamp: a late real question, then a practice paper with fewer questions
  await page.goto(BASE + '#q-p2-jun2024-11'); await settle(page, 400);
  page.errors.length = 0;
  await page.locator('.navonly-desk .sess.cp[data-cp="p2-test"]').click(); await settle(page, 600);
  ok('practice: switching from Q11 to a 2-question paper shows Q1', /Question 1/.test(await page.textContent('#qview h1')) && !realErrs(page).length, realErrs(page).join(' | '));
  await page.evaluate(() => { store.set('sel', { id: 'p2-test', q: '9' }); location.hash = 'prac-past'; }); await settle(page, 400);
  ok('practice: a stored question number beyond the paper is clamped', /Question 1/.test(await page.textContent('#qview h1')));
  await page.click('.navonly-desk [data-act="go"][data-h^="q-p1-"]'); await settle(page, 400);
  ok('practice: Paper 1 button from a Paper 2 series goes to a real session', /^#q-p1-(specimen|jun|nov)\d*/.test(await page.evaluate(() => location.hash)) && !realErrs(page).length, await page.evaluate(() => location.hash));
  ok('practice: no chips on Paper 1 (no Paper 1 series)', await page.locator('.sess.cp').count() === 0);
  await page.goto(BASE + '#q-p2-test-combo-a-2'); await settle(page, 300);
  await page.keyboard.press('ArrowLeft'); await settle(page, 300);
  ok('practice: arrow keys move within a practice paper', (await page.evaluate(() => location.hash)) === '#q-p2-test-combo-a-1');
  // full papers
  await page.goto(BASE + '#ref-papers-p2-test'); await settle(page, 1500);
  ok('practice: full papers chips', await page.locator('.sess.cp').count() === 2);
  ok('practice: full papers panes render the practice PDFs', await page.locator('#papers .pane[data-file="p2-test-qp.pdf"] canvas').count() > 0 && await page.locator('#papers .pane[data-file="p2-test-ms.pdf"] canvas').count() > 0);
  ok('practice: answer booklet available', await page.locator('[data-act="fullEr"]').count() === 1 && await page.locator('[data-pdf="pab"]').count() === 1);
  await page.click('[data-act="fullEr"]'); await settle(page, 1000);
  ok('practice: answer booklet pane', await page.locator('#papers .pane[data-file="p2-test-pab.pdf"] canvas').count() > 0);
  await page.click('[data-act="fullEr"]'); await settle(page, 200);
  // search
  await page.keyboard.press('Control+k'); await page.waitForTimeout(300);
  await page.fill('#palq', 'combination 1(b)'); await page.waitForTimeout(2500); await page.fill('#palq', 'combination 1(b) '); await page.waitForTimeout(300);
  const hit = await page.$$eval('.palit', l => l.map(a => [a.getAttribute('href'), a.textContent]));
  ok('practice: search finds practice parts labelled with their series', hit.some(([h, t]) => h === '#q-p2-test-combo-a-1-b' && /Combination A/.test(t)), JSON.stringify(hit.slice(0, 3)));
  await page.keyboard.press('Escape');
  // mock on a Combination Paper: time limit, plan ratings, averaged boundaries
  const before = await page.evaluate(() => ({ mocks: store.get('mocks', []).length }));
  await page.goto(BASE + '#prac-mock'); await settle(page, 300);
  ok('practice: mock list shows practice papers', await page.locator('.sess.cp[href="#prac-mock-p2-test-combo-a"]').count() === 1);
  await page.goto(BASE + '#prac-mock-p2-test-combo-a'); await settle(page, 300);
  await page.click('[data-act="mockstart"]'); await settle(page, 600);
  const exp = await page.evaluate(() => { const pp = CP.paper['p2-test-combo-a']; return { total: pp.total, mins: pp.total === 75 ? 90 : Math.round(1.2 * pp.total) }; });
  const tm = await page.textContent('#timer');
  ok('practice: mock timer uses 1.2 minutes per mark (90 for 75 marks)', new RegExp(`^(${exp.mins}:00|${exp.mins - 1}:5\\d)$`).test(tm), `${tm} vs ${exp.mins}`);
  await page.locator('[data-act="mockfinish"]').first().click(); await settle(page, 600);
  ok('practice: mark-scheme cut-outs while marking', await page.locator('[data-mpid] .cut.ms').count() === 9);
  ok('practice: a plan question after each question', await page.locator('.cpplan').count() === 2 && await page.locator('.cpplan [data-panel="decode"]').count() === 2);
  const boxes = page.locator('[data-mpid] input[type=checkbox]'); const nb = await boxes.count();
  for (let i = 0; i < nb; i += 2) await boxes.nth(i).check();
  await page.click('[data-act="cpplan"][data-q="1"][data-v="right"]'); await page.click('[data-act="cpplan"][data-q="2"][data-v="wrong"]');
  ok('practice: plan rating shows as pressed', await page.locator('[data-act="cpplan"][aria-pressed="true"]').count() === 2);
  if (CPSHOTS) await page.locator('.cpplan').first().screenshot({ path: path.join(CPSHOTS, 'desktop-plan-rating.png') });
  const score = +(await page.textContent('#mocktotal')).split('/')[0];
  await page.locator('[data-act="mocksave"]').first().click(); await page.waitForTimeout(400);
  const want = await page.evaluate(([total, score]) => { // independent: mean of every real session's Paper 2 boundaries
    const B = D.core.boundaries; const rows = Object.values(B.sessions).map(s => s.p2).filter(Boolean);
    const row = rows[0].map((_, i) => Math.round(total / B.max.p2 * rows.reduce((a, r) => a + r[i], 0) / rows.length));
    const gi = row.findIndex(b => score >= b); return { row, grade: gi < 0 ? 'U' : B.grades[gi] };
  }, [exp.total, score]);
  const grade = (await page.textContent('.grade')).trim();
  ok('practice: mock graded with the averaged real boundaries', grade === want.grade && (await page.textContent('#cpbounds')).includes(want.row.map((b, i) => `${['A', 'B', 'C', 'D', 'E'][i]} ${b}`).join(' · ')), `${grade} vs ${JSON.stringify(want)} score ${score}`);
  const after = await page.evaluate(() => ({ mocks: store.get('mocks', []).length, cp: store.get('cpmocks', []) }));
  ok('practice: attempt stored apart with its plan ratings', after.mocks === before.mocks && after.cp.length === 1 && after.cp[0].plan['1'] === 'right' && after.cp[0].plan['2'] === 'wrong' && after.cp[0].score === score, JSON.stringify(after).slice(0, 300));
  await page.goto(BASE + '#prac-progress'); await settle(page, 300);
  ok('practice: My progress has the planning panel', await page.locator('#cpplanning').count() === 1 && /50%/.test(await page.textContent('#cpplanning')));
  ok('practice: planning panel lists the wrong plan', await page.locator('#cpplanning a.li[href="#q-p2-test-combo-a-2"]').count() === 1);
  ok('practice: mock not in the real progress tables', !(await page.locator('table').first().textContent().catch(() => '')).includes('Combination') || await page.locator('section:has(h2:text-is("Mocks"))').count() === 0);
  if (CPSHOTS) await page.locator('#cpplanning').screenshot({ path: path.join(CPSHOTS, 'desktop-planning-panel.png') });
  const o = await overflow(page); ok('practice: no horizontal overflow', !o, o || '');
  ok('practice: no console errors', !realErrs(page).length, realErrs(page).slice(0, 3).join(' || '));
  await ctx.close();

  // phone
  const ph = await newCtx(browser, 'phone', 'light');
  await cpRoutes(ph.ctx, 'fixture', dir);
  await ph.page.goto(BASE + '#q-p2-test-1'); await settle(ph.page, 1200);
  await ph.page.locator('.cpcard [data-act="reveal"]').first().click(); await ph.page.waitForTimeout(1200);
  for (const k of ['working', 'trap', 'transfers']) await ph.page.locator(`.cpcard [data-panel="${k}"] summary`).first().click();
  await ph.page.waitForTimeout(300);
  const po = await overflow(ph.page); ok('practice phone: no horizontal overflow', !po, po || '');
  ok('practice phone: chips in the Change panel', await ph.page.locator('details.phoneonly .sess.cp').count() === 2);
  if (CPSHOTS) { await ph.page.screenshot({ path: path.join(CPSHOTS, 'phone-practice-viewer.png') }); await ph.page.locator('.cpcard').first().screenshot({ path: path.join(CPSHOTS, 'phone-practice-part.png') }); }
  ok('practice phone: no console errors', !realErrs(ph.page).length, realErrs(ph.page).slice(0, 3).join(' || '));
  await ph.ctx.close();

  // missing (404) or empty coverage.json: everything works as before, with no chips
  for (const mode of ['404', 'empty']) {
    const m = await newCtx(browser, 'desktop', 'light');
    await cpRoutes(m.ctx, mode, null);
    await m.page.goto(BASE + '#plan'); await settle(m.page, 400);
    await m.page.evaluate(() => { store.set('sel', { id: 'p2-test-combo-a', q: '2' }); store.set('fullsel', 'p2-test'); store.set('mocklive', { id: 'p2-test', start: Date.now(), phase: 'run', limit: 28 }); });
    for (const h of ['prac-past', 'q-p2-jun2024-11', 'q-p2-test-1', 'ref-papers', 'prac-mock', 'prac-progress']) {
      await m.page.goto(BASE + '#' + h); await settle(m.page, 400);
      const failed = await m.page.evaluate(() => !!document.querySelector('#main .wait-state h3') && document.querySelector('#main .wait-state h3').textContent.includes('could not load'));
      ok(`practice ${mode} coverage: #${h} renders`, !failed);
    }
    ok(`practice ${mode} coverage: no chips`, await m.page.locator('.sess.cp').count() === 0);
    await m.page.goto(BASE + '#q-p2-jun2024-3'); await settle(m.page, 600);
    ok(`practice ${mode} coverage: real question still renders`, /Question 3/.test(await m.page.textContent('#qview h1')) && await m.page.locator('.sess.cp').count() === 0);
    ok(`practice ${mode} coverage: no page errors`, !realErrs(m.page).length, realErrs(m.page).slice(0, 3).join(' || '));
    await m.ctx.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  try {
    if (!args.includes('--plain-only') && !args.includes('--cp-only')) {
      for (const kind of ['desktop', 'phone']) for (const scheme of ['light', 'dark']) { console.log('sweep', kind, scheme); await sweep(browser, kind, scheme); }
      console.log('flows'); await flows(browser);
    }
    if (!args.includes('--cp-only')) { console.log('plain flows'); await plainFlows(browser); }
    if (!args.includes('--plain-only')) { console.log('practice papers'); await practiceFlows(browser); }
  } finally { await browser.close(); }
  console.log(`\n${results.pass} passed, ${results.fail} failed`);
  if (results.fail) { console.log(results.failures.join('\n')); process.exit(1); }
})().catch(e => { console.error(e); process.exit(2); });
