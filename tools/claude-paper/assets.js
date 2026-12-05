// Shared assets for the Claude Paper typesetter: fonts (inlined as data: URIs),
// KaTeX CSS with Times-like overrides, and a Playwright loader.
//
// Body text and maths use Tinos (metric-compatible with Times New Roman), the
// cover/footers use Arimo (metric-compatible with Arial). KaTeX keeps its own
// fonts for big delimiters, radicals and symbols; letters, digits and Greek
// are remapped to Tinos so maths looks like the MathType/Times maths of real
// OCR papers.
'use strict';
const fs = require('fs');
const path = require('path');

const NM = path.join(__dirname, 'node_modules');

function dataUri(file) {
  const ext = path.extname(file).slice(1);
  const mime = ext === 'woff2' ? 'font/woff2' : ext === 'woff' ? 'font/woff' : 'font/ttf';
  return `data:${mime};base64,${fs.readFileSync(file).toString('base64')}`;
}

// Fontsource CSS -> @font-face rules with inlined woff2 (only the subsets we need).
function fontsourceFaces(pkg, family, subsets = ['latin', 'latin-ext', 'greek']) {
  const dir = path.join(NM, '@fontsource', pkg);
  let out = '';
  for (const f of ['400.css', '700.css', '400-italic.css', '700-italic.css']) {
    const css = fs.readFileSync(path.join(dir, f), 'utf8');
    for (const block of css.split('@font-face').slice(1)) {
      const m = block.match(/url\(\.\/files\/([^)]+\.woff2)\)/);
      if (!m) continue;
      const fileSub = m[1].replace(new RegExp(`^${pkg}-`), '').replace(/-\d{3}-(normal|italic)\.woff2$/, '');
      if (!subsets.includes(fileSub)) continue;
      const style = /font-style:\s*italic/.test(block) ? 'italic' : 'normal';
      const weight = (block.match(/font-weight:\s*(\d+)/) || [])[1] || '400';
      const range = (block.match(/unicode-range:\s*([^;]+);/) || [])[1];
      out += `@font-face{font-family:'${family}';font-style:${style};font-weight:${weight};font-display:block;` +
        `src:url(${dataUri(path.join(dir, 'files', m[1]))}) format('woff2');${range ? `unicode-range:${range};` : ''}}\n`;
    }
  }
  return out;
}

// Same faces re-registered under KaTeX's family names (declared after katex.css so
// they win for the characters in their unicode-range; everything else falls
// back to KaTeX's own font).
function katexOverrideFaces() {
  const dir = path.join(NM, '@fontsource', 'tinos');
  const ranges = {
    latin: 'U+0020-007E,U+00A0-00FF,U+2018-201F,U+2026',
    greek: 'U+0370-03FF',
  };
  const file = (sub, w, st) => path.join(dir, 'files', `tinos-${sub}-${w}-${st}.woff2`);
  const face = (fam, sub, w, st, cssStyle = st, cssW = w) =>
    `@font-face{font-family:'${fam}';font-style:${cssStyle};font-weight:${cssW};font-display:block;src:url(${dataUri(file(sub, w, st))}) format('woff2');unicode-range:${ranges[sub]};}\n`;
  let out = '';
  for (const sub of ['latin', 'greek']) {
    out += face('KaTeX_Main', sub, 400, 'normal');
    out += face('KaTeX_Main', sub, 700, 'normal');
    out += face('KaTeX_Main', sub, 400, 'italic');
    out += face('KaTeX_Main', sub, 700, 'italic');
    out += face('KaTeX_Math', sub, 400, 'italic');
    out += face('KaTeX_Math', sub, 700, 'italic', 'italic', 700);
    out += face('KaTeX_SansSerif', sub, 400, 'normal');
  }
  // Upright Greek capitals inside KaTeX_Main normal are fine; KaTeX_Math (italic) is used for variables.
  return out;
}

function katexCss() {
  const dist = path.join(NM, 'katex', 'dist');
  let css = fs.readFileSync(path.join(dist, 'katex.min.css'), 'utf8');
  // inline woff2 only; drop woff/ttf alternatives
  css = css.replace(/src:url\(fonts\/([^)]+\.woff2)\) format\("woff2"\)(,url\([^)]+\) format\("[^"]+"\))*/g,
    (_, f) => `src:url(${dataUri(path.join(dist, 'fonts', f))}) format("woff2")`);
  return css;
}

let _css = null;
function fontCss() {
  if (_css) return _css;
  _css = fontsourceFaces('tinos', 'Tinos') + fontsourceFaces('arimo', 'Arimo') + katexCss() + katexOverrideFaces() +
    `.katex{font-size:1em;text-rendering:geometricPrecision}
.katex .mathnormal{font-family:KaTeX_Math}
.katex .mathbf{font-family:KaTeX_Main;font-weight:bold}
`;
  return _css;
}

function loadPlaywright() {
  try { return require('playwright'); } catch (e) { /* fall through */ }
  const { execSync } = require('child_process');
  const roots = [];
  try { roots.push(execSync('npm root -g', { encoding: 'utf8' }).trim()); } catch (e) { /* ignore */ }
  roots.push('/usr/local/lib/node_modules', '/opt/node22/lib/node_modules', '/usr/lib/node_modules');
  for (const r of roots) {
    try { return require(path.join(r, 'playwright')); } catch (e) { /* next */ }
  }
  throw new Error('playwright not found (require("playwright") failed and no global install found)');
}

module.exports = { fontCss, loadPlaywright, dataUri };
