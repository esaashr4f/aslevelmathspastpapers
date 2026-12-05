#!/usr/bin/env node
// Render SVG figures to PNG so writers can check them.
//
//   node tools/claude-paper/preview.js fig.svg [out.png] [--scale 2]
//   node tools/claude-paper/preview.js a.svg b.svg c.svg --sheet sheet.png   (all on one contact sheet)
//   python3 make_fig.py | node tools/claude-paper/preview.js - out.png        (SVG on stdin)
//
// Figures are rendered on white with the same fonts as the typesetter (Tinos =
// Times New Roman metrics), at the size they will appear on the page (x scale).
'use strict';
const fs = require('fs');
const path = require('path');
const { fontCss, loadPlaywright } = require('./assets');

async function main() {
  const args = process.argv.slice(2);
  let scale = 2; let sheet = null;
  const files = [];
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--scale') scale = +args[++i];
    else if (args[i] === '--sheet') sheet = args[++i];
    else files.push(args[i]);
  }
  if (!files.length) {
    console.error('usage: node preview.js fig.svg [out.png] [--scale 2] | a.svg b.svg --sheet out.png | - out.png');
    process.exit(2);
  }
  let jobs;
  if (sheet) jobs = [{ inputs: files, out: sheet }];
  else if (files.length === 2 && /\.png$/i.test(files[1])) jobs = [{ inputs: [files[0]], out: files[1] }];
  else jobs = files.map((f) => ({ inputs: [f], out: f === '-' ? 'preview.png' : f.replace(/\.svg$/i, '') + '.png' }));
  const read = (f) => (f === '-' ? fs.readFileSync(0, 'utf8') : fs.readFileSync(f, 'utf8'));
  const { chromium } = loadPlaywright();
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: scale });
  const css = `${fontCss()} body{margin:0;background:#fff;font-family:Tinos,serif;font-size:12pt}
    .w{display:inline-block;padding:12pt;vertical-align:top} .cap{font:9pt Arimo,sans-serif;color:#555;margin-top:4pt}
    #root{display:inline-block;background:#fff}`;
  for (const job of jobs) {
    const body = job.inputs.map((f) => `<div class="w">${read(f).replace(/<\?xml[^>]*>/, '')}${job.inputs.length > 1 ? `<div class="cap">${path.basename(f)}</div>` : ''}</div>`).join('');
    await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div id="root">${body}</div></body></html>`);
    await page.evaluate(() => document.fonts.ready);
    await page.locator('#root').screenshot({ path: job.out });
    console.log(job.out);
  }
  await browser.close();
}
main().catch((e) => { console.error(e); process.exit(1); });
