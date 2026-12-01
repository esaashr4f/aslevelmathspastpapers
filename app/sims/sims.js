/* sims.js — hand-written interactive canvas simulations for the H230 revision app.
   Plain script (no modules, no libraries). Defines:
     window.SIMS       = { id: { title, mount(el, opts) -> { destroy } } }
     window.SIM_GUIDES = { id: { what_it_shows, try_this: [...], exam_link, templates: [...], knowledge: [...] } }
   Colours come only from CSS custom properties on :root, read at mount and re-read when the theme changes. */
(function () {
  'use strict';

  /* =====================================================================
     1. Numbers and formatting
     ===================================================================== */
  var MINUS = '−';
  var DEG = Math.PI / 180;

  function num(x, dp) {
    if (dp === undefined) dp = 3;
    if (x !== x) return 'undefined';
    if (!isFinite(x)) return x > 0 ? '∞' : MINUS + '∞';
    if (Math.abs(x) < 0.5 * Math.pow(10, -dp)) x = 0;
    var s = x.toFixed(dp);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    if (s === '-0') s = '0';
    return s.replace('-', MINUS);
  }
  function sig(x, n) {
    if (n === undefined) n = 4;
    if (x === 0) return '0';
    if (!isFinite(x)) return num(x);
    var v = Number(x.toPrecision(n));
    var s = Math.abs(v) >= 1e-6 && Math.abs(v) < 1e9 ? String(v) : v.toExponential(n - 1);
    return s.replace('-', MINUS);
  }
  /* wrap negatives in brackets for substitution lines */
  function pn(x, dp) { var s = num(x, dp === undefined ? 4 : dp); return x < 0 && s !== '0' ? '(' + s + ')' : s; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  function toFrac(x, maxDen) {
    maxDen = maxDen || 1000;
    if (!isFinite(x)) return null;
    for (var d = 1; d <= maxDen; d++) {
      var n = Math.round(x * d);
      if (Math.abs(n / d - x) < 1e-9 * Math.max(1, Math.abs(x))) return [n, d];
    }
    return null;
  }
  /* exact fraction if it has a small denominator, otherwise a decimal */
  function frac(x, maxDen) {
    var f = toFrac(x, maxDen || 1000);
    if (!f) return num(x, 4);
    if (f[1] === 1) return num(f[0], 0);
    return (f[0] < 0 ? MINUS : '') + Math.abs(f[0]) + '/' + f[1];
  }
  /* "3/8 = 0.375" when it is not an integer */
  function fracDec(x) {
    var f = toFrac(x, 1000);
    if (f && f[1] === 1) return num(x, 0);
    if (f) return frac(x) + ' = ' + num(x, 4);
    return num(x, 4);
  }
  function ratio(n, d) { /* n/d simplified, as text */
    if (d === 0) return 'undefined';
    var g = gcd(n, d) || 1; n /= g; d /= g;
    if (d < 0) { n = -n; d = -d; }
    return d === 1 ? num(n, 0) : (n < 0 ? MINUS : '') + Math.abs(n) + '/' + d;
  }
  function surd(n) { /* integer n >= 0 -> [k, m] with sqrt(n) = k sqrt(m) */
    var k = 1, m = n;
    for (var i = 2; i * i <= m; i++) while (m % (i * i) === 0) { m /= i * i; k *= i; }
    return [k, m];
  }
  function surdStr(n) {
    if (n === 0) return '0';
    var s = surd(n);
    if (s[1] === 1) return String(s[0]);
    return (s[0] === 1 ? '' : s[0]) + '√' + s[1];
  }
  function fix(x, dp) { return x.toFixed(dp).replace('-', MINUS); }
  var SUPD = '⁰¹²³⁴⁵⁶⁷⁸⁹', SUBD = '₀₁₂₃₄₅₆₇₈₉';
  function supNum(n) { return String(n).split('').map(function (c) { return SUPD[+c]; }).join(''); }
  function subNum(n) { return String(n).split('').map(function (c) { return SUBD[+c]; }).join(''); }
  function nice(raw) {
    var p = Math.pow(10, Math.floor(Math.log10(raw))), f = raw / p;
    return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 5 ? 5 : 10) * p;
  }
  function decimalsOf(step) {
    if (step >= 1) return 0;
    return Math.min(6, Math.ceil(-Math.log10(step) - 1e-9));
  }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  var SUP = { 2: '²', 3: '³', 4: '⁴' };
  /* coefficients low -> high, e.g. [1, 9, -6, 1] -> "x³ − 6x² + 9x + 1" */
  function polyStr(cs, v) {
    v = v || 'x';
    var s = '';
    for (var i = cs.length - 1; i >= 0; i--) {
      var c = cs[i];
      if (Math.abs(c) < 1e-12) continue;
      var a = Math.abs(c);
      var pow = i === 0 ? '' : i === 1 ? v : v + SUP[i];
      var body = (a === 1 && i > 0 ? '' : num(a, 4)) + pow;
      if (!s) s = (c < 0 ? MINUS : '') + body;
      else s += (c < 0 ? ' ' + MINUS + ' ' : ' + ') + body;
    }
    return s || '0';
  }
  /* " + 3" / " − 3" */
  function plusTerm(x, dp) { return x < 0 ? ' ' + MINUS + ' ' + num(-x, dp === undefined ? 4 : dp) : ' + ' + num(x, dp === undefined ? 4 : dp); }

  /* ---- polynomials (coefficients low -> high) ---- */
  function pEval(c, x) { var s = 0; for (var i = c.length - 1; i >= 0; i--) s = s * x + c[i]; return s; }
  function pDer(c) { var d = []; for (var i = 1; i < c.length; i++) d.push(c[i] * i); return d.length ? d : [0]; }
  function pTrim(c) { c = c.slice(); while (c.length > 1 && Math.abs(c[c.length - 1]) < 1e-14) c.pop(); return c; }
  /* all real roots (distinct), exact formula up to degree 2, isolation by critical points above */
  function pRoots(c) {
    c = pTrim(c);
    var deg = c.length - 1;
    if (deg < 1) return [];
    if (deg === 1) return [-c[0] / c[1]];
    if (deg === 2) {
      var C = c[0], B = c[1], A = c[2], D = B * B - 4 * A * C;
      var tol = 1e-11 * Math.max(B * B, Math.abs(4 * A * C), 1e-300);
      if (D < -tol) return [];
      if (D <= tol) return [-B / (2 * A)];
      var s = Math.sqrt(D), q = -0.5 * (B + (B >= 0 ? s : -s));
      return [q / A, C / q].sort(function (a, b) { return a - b; });
    }
    var lo = -1e4, hi = 1e4;
    var crit = pRoots(pDer(c));
    var pts = [lo].concat(crit.filter(function (r) { return r > lo && r < hi; }), [hi]);
    var scale = 0; for (var i = 0; i < c.length; i++) scale = Math.max(scale, Math.abs(c[i]));
    var roots = [];
    for (var j = 0; j < pts.length - 1; j++) {
      var a = pts[j], b = pts[j + 1], fa = pEval(c, a), fb = pEval(c, b);
      if (j > 0 && Math.abs(fa) <= 1e-10 * scale * Math.max(1, Math.pow(Math.abs(a), deg))) { roots.push(a); continue; }
      if (fa * fb < 0) {
        for (var k = 0; k < 200; k++) {
          var m = (a + b) / 2, fm = pEval(c, m);
          if (fm === 0) { a = b = m; break; }
          if (fa * fm < 0) { b = m; fb = fm; } else { a = m; fa = fm; }
        }
        roots.push((a + b) / 2);
      }
    }
    roots.sort(function (a, b) { return a - b; });
    return roots.filter(function (r, i) { return i === 0 || Math.abs(r - roots[i - 1]) > 1e-9; });
  }

  /* seeded random numbers (mulberry32) and a normal variate (Box–Muller) */
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function normal(r) { var u = 1 - r(), v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

  /* =====================================================================
     2. Theme tokens (read from CSS custom properties)
     ===================================================================== */
  var TOKENS = {
    ink: ['--ink'], muted: ['--ink-2', '--muted', '--ink-soft'], paper: ['--paper'], surface: ['--surface', '--sheet'],
    grid: ['--grid'], rule: ['--rule', '--line'], accent: ['--accent', '--blue', '--learn'], pen: ['--pen', '--red'],
    tick: ['--tick', '--green'], amber: ['--amber', '--prac', '--practise'], teal: ['--teal', '--ref', '--reference'],
    mono: ['--font-mono', '--f-mono'], body: ['--font-body', '--f-body'], serif: ['--font-serif', '--f-write']
  };
  var FONTS = { mono: 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace', body: 'system-ui, -apple-system, "Segoe UI", sans-serif', serif: 'Georgia, "Times New Roman", serif' };
  var LIGHT = { ink: '#1b1f24', muted: '#59616c', paper: '#f3f5f8', surface: '#ffffff', grid: 'rgba(56,92,150,0.13)', rule: 'rgba(30,40,60,0.18)', accent: '#1F56C9', pen: '#C8312B', tick: '#2E7D46', amber: '#A86A0C', teal: '#2B7A70' };
  var DARK = { ink: '#EFE9E0', muted: '#ABA295', paper: '#171513', surface: '#221F1C', grid: 'rgba(239,233,224,0.08)', rule: 'rgba(239,233,224,0.16)', accent: '#96B6F2', pen: '#F08C7E', tick: '#8FCF9F', amber: '#E5B566', teal: '#7EC0B5' };
  var T = {};
  function isDark() {
    var t = document.documentElement.getAttribute('data-theme');
    if (t === 'dark' || t === 'light') return t === 'dark';
    return !!(window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
  }
  function readTheme() {
    var cs = getComputedStyle(document.documentElement), fb = isDark() ? DARK : LIGHT;
    for (var k in TOKENS) {
      var v = '';
      for (var i = 0; i < TOKENS[k].length && !v; i++) v = cs.getPropertyValue(TOKENS[k][i]).trim();
      T[k] = v || fb[k] || FONTS[k];
    }
    return T;
  }
  var livePlots = new Set(), themeWired = false;
  function wireTheme() {
    if (themeWired) return;
    themeWired = true;
    var fire = function () { requestAnimationFrame(function () { readTheme(); livePlots.forEach(function (p) { p.draw(); }); }); };
    new MutationObserver(fire).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'class', 'style'] });
    if (window.matchMedia) {
      var mq = matchMedia('(prefers-color-scheme: dark)');
      if (mq.addEventListener) mq.addEventListener('change', fire); else if (mq.addListener) mq.addListener(fire);
    }
  }
  function reducedMotion() { return !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches); }

  /* =====================================================================
     3. CSS (scoped under .sim, every colour from the app's tokens)
     ===================================================================== */
  var CSS = [
    /* private aliases: accept the demo token names and the app's (--sheet, --line, --learn, --prac, --f-*) */
    '.sim{--s-ink:var(--ink,#1b1f24);--s-ink2:var(--ink-2,var(--muted,#59616c));--s-surface:var(--surface,var(--sheet,#fff));--s-rule:var(--rule,var(--line,rgba(120,120,120,.3)));--s-grid:var(--grid,rgba(56,92,150,.13));--s-accent:var(--accent,var(--learn,#1F56C9));--s-pen:var(--pen,#C8312B);--s-tick:var(--tick,#2E7D46);--s-amber:var(--amber,var(--prac,#A86A0C));--s-mono:var(--font-mono,var(--f-mono,ui-monospace,monospace));--s-body:var(--font-body,var(--f-body,system-ui,-apple-system,"Segoe UI",sans-serif));--s-serif:var(--font-serif,var(--f-write,Georgia,serif))}',
    '.sim{container:sim/inline-size;display:grid;gap:14px;min-width:0;color:var(--s-ink);font:15px/1.5 var(--s-body)}',
    '.sim *,.sim *::before,.sim *::after{box-sizing:border-box}',
    '.sim-stage{display:grid;gap:12px;grid-template-columns:minmax(0,1fr);min-width:0}',
    '.sim-plot{min-width:0;border:1px solid var(--s-rule);border-radius:6px;overflow:hidden;background:var(--s-surface)}',
    '.sim-plot canvas{display:block;width:100%}',
    '.sim-panel{display:grid;gap:16px;grid-template-columns:minmax(0,1fr);min-width:0}',
    '.sim-controls{display:grid;gap:10px 18px;grid-template-columns:minmax(0,1fr);align-content:start;min-width:0}',
    '.sim-ctl{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:0 10px;min-width:0}',
    '.sim-ctl label{font-size:13.5px;color:var(--s-ink2);min-width:0}',
    '.sim-ctl output{font-family:var(--s-mono);font-variant-numeric:tabular-nums;font-size:14px;color:var(--s-ink);text-align:right;white-space:nowrap}',
    '.sim-ctl input[type=range]{grid-column:1/-1;width:100%;margin:0;height:30px;accent-color:var(--s-accent);touch-action:manipulation;background:transparent}',
    '.sim-sel label{grid-column:1/-1}',
    '.sim-ctl select,.sim-nums input{grid-column:1/-1;width:100%;min-height:40px;font:inherit;font-size:16px;color:var(--s-ink);background:var(--s-surface);border:1px solid var(--s-rule);border-radius:6px;padding:4px 8px}',
    '.sim-check{display:flex;align-items:center;gap:8px;font-size:14px;min-height:32px}',
    '.sim-check input{width:20px;height:20px;accent-color:var(--s-accent);margin:0}',
    '.sim-btns{display:flex;flex-wrap:wrap;gap:8px}',
    '.sim-btn{font:inherit;font-size:14px;min-height:40px;padding:6px 14px;border:1px solid var(--s-rule);border-radius:6px;background:var(--s-surface);color:var(--s-ink);cursor:pointer;touch-action:manipulation}',
    '.sim-btn:hover{border-color:var(--s-accent)}',
    '.sim-btn[disabled]{opacity:.5;cursor:default}',
    '.sim input:focus-visible,.sim select:focus-visible,.sim button:focus-visible{outline:2px solid var(--s-accent);outline-offset:2px}',
    '.sim-group{display:grid;gap:10px;grid-template-columns:minmax(0,1fr);padding:10px 0 0;border-top:1px solid var(--s-rule);min-width:0}',
    '.sim-group>h4{margin:0;font-size:13.5px;font-weight:600;color:var(--s-ink)}',
    '.sim-out{min-width:0;display:grid;gap:12px;align-content:start}',
    '.sim-kv{margin:0;display:grid;grid-template-columns:minmax(0,1fr);border-top:1px solid var(--s-rule)}',
    '.sim-kv>div{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:4px 0;border-bottom:1px solid var(--s-rule)}',
    '.sim-kv dt{color:var(--s-ink2);font-size:14px;min-width:0}',
    '.sim-kv dd{margin:0;font-family:var(--s-mono);font-variant-numeric:tabular-nums;font-size:14px;text-align:right;overflow-wrap:anywhere;min-width:0}',
    '.sim-work{position:relative;margin:0;padding:0 10px 0 34px;background-color:var(--s-surface);background-image:repeating-linear-gradient(to bottom,transparent 0 27px,var(--s-grid) 27px 28px);border:1px solid var(--s-rule);border-radius:4px;font-family:var(--s-serif);font-size:15.5px;line-height:28px;overflow-wrap:anywhere;font-variant-numeric:tabular-nums}',
    '.sim-work::before{content:"";position:absolute;left:24px;top:0;bottom:0;width:1.5px;background:var(--s-pen);opacity:.55}',
    '.sim-work p{margin:0}',
    '.sim-work .h{font-family:var(--s-body);font-weight:600;font-size:13.5px}',
    '.sim-work .why{color:var(--s-ink2);font-size:13.5px}',
    '.sim-verdict{margin:0;padding:6px 10px;border-radius:4px;font-weight:600;font-size:14.5px}',
    '.sim-verdict.ok{background:color-mix(in srgb,var(--s-tick) 15%,transparent);color:var(--s-tick)}',
    '.sim-verdict.no{background:color-mix(in srgb,var(--s-pen) 13%,transparent);color:var(--s-pen)}',
    '.sim-verdict.mid{background:color-mix(in srgb,var(--s-amber) 15%,transparent);color:var(--s-amber)}',
    '.sim-note{margin:0;font-size:13.5px;color:var(--s-ink2)}',
    '.sim-warn{margin:0;font-size:13.5px;padding-left:1.4em;text-indent:-1.4em}',
    '.sim-warn::before{content:"\\26A0\\FE0E";color:var(--s-amber);display:inline-block;width:1.4em;text-indent:0}',
    '.sim-tablewrap{overflow-x:auto;max-width:100%;max-height:300px;overflow-y:auto}',
    '.sim-table{border-collapse:collapse;width:100%;font-family:var(--s-mono);font-variant-numeric:tabular-nums;font-size:13px}',
    '.sim-table th{font-family:var(--s-body);font-weight:600;color:var(--s-ink2);text-align:right;padding:3px 8px;border-bottom:1px solid var(--s-rule);white-space:nowrap;position:sticky;top:0;background:var(--s-surface)}',
    '.sim-table td{text-align:right;padding:3px 8px;border-bottom:1px solid var(--s-rule);white-space:nowrap}',
    '.sim-table tr.hi td{background:color-mix(in srgb,var(--s-accent) 10%,transparent)}',
    '.sim-nums{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px 10px}',
    '.sim-nums label{display:grid;gap:2px;font-size:13px;color:var(--s-ink2)}',
    '.sim-nums input{font-family:var(--s-mono);font-variant-numeric:tabular-nums}',
    '.sim-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}',
    '.sim-key{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:var(--s-ink2);margin:0}',
    '.sim-key span::before{content:"";display:inline-block;width:14px;height:3px;border-radius:2px;margin-right:6px;vertical-align:middle;background:var(--c)}',
    '@container sim (min-width:700px){',
    ' .sim-stage.two{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}',
    ' .sim-stage.circ{grid-template-columns:minmax(0,2fr) minmax(0,3fr)}',
    ' .sim-panel{grid-template-columns:minmax(0,5fr) minmax(0,7fr)}',
    '}'
  ].join('\n');
  function injectCSS() {
    if (document.getElementById('sims-css')) return;
    var s = document.createElement('style');
    s.id = 'sims-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  /* =====================================================================
     4. DOM helpers and controls
     ===================================================================== */
  var UID = 0;
  function uid() { return 'sim-' + (++UID); }
  function h(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function stepDp(s) { var t = String(s); return t.indexOf('.') >= 0 ? t.split('.')[1].length : 0; }

  /* <input type=range> with a label and a live <output> */
  function slider(parent, o) {
    var row = h('div', 'sim-ctl'), id = uid();
    var lab = h('label', null, o.label); lab.setAttribute('for', id);
    var out = h('output'); out.setAttribute('for', id);
    var inp = document.createElement('input'); inp.type = 'range'; inp.id = id;
    row.appendChild(lab); row.appendChild(out); row.appendChild(inp);
    parent.appendChild(row);
    var cfg = {};
    function get() {
      if (cfg.values) return cfg.values[+inp.value];
      return +(+inp.value).toFixed(stepDp(cfg.step));
    }
    function show() {
      var t = (cfg.fmt || function (x) { return num(x, 4); })(get());
      out.textContent = t;
      inp.setAttribute('aria-valuetext', t);
    }
    function set(v) {
      if (cfg.values) {
        var bi = 0;
        for (var i = 0; i < cfg.values.length; i++) if (Math.abs(cfg.values[i] - v) < Math.abs(cfg.values[bi] - v)) bi = i;
        inp.value = bi;
      } else inp.value = v;
      show();
    }
    function configure(c) {
      for (var k in c) cfg[k] = c[k];
      if (cfg.values) { inp.min = 0; inp.max = cfg.values.length - 1; inp.step = 1; }
      else { inp.min = cfg.min; inp.max = cfg.max; inp.step = cfg.step; }
      if (c.value !== undefined) set(c.value);
      show();
    }
    inp.addEventListener('input', function () { show(); if (cfg.onInput) cfg.onInput(get()); });
    configure(o);
    return { get: get, set: set, configure: configure, input: inp, row: row, out: out };
  }
  function select(parent, label, options, value, onChange) {
    var row = h('div', 'sim-ctl sim-sel'), id = uid();
    var lab = h('label', null, label); lab.setAttribute('for', id);
    var s = document.createElement('select'); s.id = id;
    options.forEach(function (op) { var e = document.createElement('option'); e.value = op[0]; e.textContent = op[1]; s.appendChild(e); });
    s.value = value;
    s.addEventListener('change', function () { onChange(s.value); });
    row.appendChild(lab); row.appendChild(s); parent.appendChild(row);
    return s;
  }
  function checkbox(parent, label, value, onChange) {
    var row = h('label', 'sim-check');
    var c = document.createElement('input'); c.type = 'checkbox'; c.checked = !!value;
    c.addEventListener('change', function () { onChange(c.checked); });
    row.appendChild(c); row.appendChild(document.createTextNode(label)); parent.appendChild(row);
    return c;
  }
  function button(parent, label, onClick) {
    var b = h('button', 'sim-btn', label); b.type = 'button';
    b.addEventListener('click', onClick); parent.appendChild(b);
    return b;
  }
  function group(parent, title) { var g = h('div', 'sim-group'); if (title) g.appendChild(h('h4', null, title)); parent.appendChild(g); return g; }

  /* readout HTML builders */
  function kv(rows) {
    return '<dl class="sim-kv">' + rows.map(function (r) { return '<div><dt>' + r[0] + '</dt><dd>' + r[1] + '</dd></div>'; }).join('') + '</dl>';
  }
  function work(lines) { return '<div class="sim-work">' + lines.map(function (l) { return '<p>' + l + '</p>'; }).join('') + '</div>'; }
  function why(t) { return ' <span class="why">' + t + '</span>'; }
  function head(t) { return '<span class="h">' + t + '</span>'; }
  function verdict(cls, t) { return '<p class="sim-verdict ' + cls + '">' + t + '</p>'; }
  function note(t) { return '<p class="sim-note">' + t + '</p>'; }
  function warn(t) { return '<p class="sim-warn">' + t + '</p>'; }
  function table(headRow, rows, hiRow) {
    return '<div class="sim-tablewrap" tabindex="0"><table class="sim-table"><thead><tr>' +
      headRow.map(function (x) { return '<th scope="col">' + x + '</th>'; }).join('') + '</tr></thead><tbody>' +
      rows.map(function (r, i) { return '<tr' + (i === hiRow ? ' class="hi"' : '') + '>' + r.map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('') +
      '</tbody></table></div>';
  }
  function key(items) { return '<p class="sim-key">' + items.map(function (it) { return '<span style="--c:' + it[1] + '">' + it[0] + '</span>'; }).join('') + '</p>'; }

  /* =====================================================================
     5. Plot: a canvas that tracks its container width and devicePixelRatio
     ===================================================================== */
  var PAD = 10;
  function Plot(parent, o) {
    this.o = Object.assign({ aspect: 0.62, minH: 230, maxH: 470 }, o);
    this.wrap = h('div', 'sim-plot');
    parent.appendChild(this.wrap);
    this.cv = document.createElement('canvas');
    this.cv.setAttribute('role', 'img');
    this.cv.setAttribute('aria-label', this.o.label || 'graph');
    this.wrap.appendChild(this.cv);
    this.ctx = this.cv.getContext('2d');
    this.w = 0; this.h = 0; this.w0 = 0; this.dpr = 1;
    this.v = { x0: -5, x1: 5, y0: -5, y1: 5, box: { l: 0, t: 0, r: 1, b: 1 } };
    this.handles = [];
    var self = this;
    this.ro = new ResizeObserver(function () {
      var w = Math.floor(self.wrap.clientWidth);
      var dpr = window.devicePixelRatio || 1;
      if (w > 0 && (w !== self.w0 || dpr !== self.dpr)) { self.w0 = w; self.resize(w, dpr); }
    });
    this.ro.observe(this.wrap);
    livePlots.add(this);
  }
  Plot.prototype.resize = function (w, dpr) {
    var o = this.o;
    var hh = Math.round(clamp(w * o.aspect, o.minH, o.maxH));
    this.w = w; this.h = hh; this.dpr = dpr;
    this.cv.style.height = hh + 'px';
    this.cv.width = Math.round(w * dpr); this.cv.height = Math.round(hh * dpr);
    this.draw();
  };
  Plot.prototype.destroy = function () { this.ro.disconnect(); livePlots.delete(this); if (this.offPtr) this.offPtr(); };
  Plot.prototype.draw = function () {
    if (!this.w0) return;
    var c = this.ctx;
    c.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    c.globalAlpha = 1; c.setLineDash([]);
    c.fillStyle = T.surface; c.fillRect(0, 0, this.w, this.h);
    this.o.draw(this, c);
  };
  Plot.prototype.box = function (l, t, r, b) { return { l: l, t: t, r: r, b: b }; };
  Plot.prototype.view = function (x0, x1, y0, y1, equal, box) {
    box = box || { l: PAD, t: PAD, r: this.w - PAD, b: this.h - PAD };
    if (equal) {
      var pw = box.r - box.l, ph = box.b - box.t, sx = pw / (x1 - x0), sy = ph / (y1 - y0), c, half;
      if (sx < sy) { c = (y0 + y1) / 2; half = ph / sx / 2; y0 = c - half; y1 = c + half; }
      else { c = (x0 + x1) / 2; half = pw / sy / 2; x0 = c - half; x1 = c + half; }
    }
    this.v = { x0: x0, x1: x1, y0: y0, y1: y1, box: box };
  };
  Plot.prototype.X = function (x) { var v = this.v, b = v.box; return b.l + (x - v.x0) / (v.x1 - v.x0) * (b.r - b.l); };
  Plot.prototype.Y = function (y) { var v = this.v, b = v.box; return b.b - (y - v.y0) / (v.y1 - v.y0) * (b.b - b.t); };
  Plot.prototype.iX = function (px) { var v = this.v, b = v.box; return v.x0 + (px - b.l) / (b.r - b.l) * (v.x1 - v.x0); };
  Plot.prototype.iY = function (py) { var v = this.v, b = v.box; return v.y0 + (b.b - py) / (b.b - b.t) * (v.y1 - v.y0); };
  Plot.prototype.clipBox = function () { var b = this.v.box, c = this.ctx; c.beginPath(); c.rect(b.l, b.t, b.r - b.l, b.b - b.t); c.clip(); };
  Plot.prototype.style = function (st) {
    var c = this.ctx; st = st || {};
    c.strokeStyle = st.color || T.ink; c.fillStyle = st.fill || st.color || T.ink;
    c.lineWidth = st.width || 2; c.globalAlpha = st.alpha == null ? 1 : st.alpha;
    c.setLineDash(st.dash || []); c.lineCap = 'round'; c.lineJoin = 'round';
  };
  Plot.prototype.axes = function (o) {
    o = o || {};
    var c = this.ctx, v = this.v, b = v.box, self = this;
    var xs = o.xstep || nice((v.x1 - v.x0) * (o.xpx || 64) / (b.r - b.l));
    var ys = o.ystep || nice((v.y1 - v.y0) * (o.ypx || 38) / (b.b - b.t));
    var gx = o.xgrid || xs, gy = o.ygrid || ys, i;
    c.save(); this.clipBox();
    c.strokeStyle = T.grid; c.lineWidth = 1; c.globalAlpha = 1; c.setLineDash([]);
    c.beginPath();
    for (i = Math.ceil(v.x0 / gx - 1e-9); i * gx <= v.x1 + 1e-9; i++) { var px = Math.round(this.X(i * gx)) + 0.5; c.moveTo(px, b.t); c.lineTo(px, b.b); }
    for (i = Math.ceil(v.y0 / gy - 1e-9); i * gy <= v.y1 + 1e-9; i++) { var py = Math.round(this.Y(i * gy)) + 0.5; c.moveTo(b.l, py); c.lineTo(b.r, py); }
    c.stroke(); c.restore();
    var oy = Math.round(clamp(this.Y(0), b.t, b.b)) + 0.5, ox = Math.round(clamp(this.X(0), b.l, b.r)) + 0.5;
    c.save();
    c.strokeStyle = T.ink; c.globalAlpha = 0.8; c.lineWidth = 1.25; c.setLineDash([]);
    c.beginPath();
    if (!o.noX) { c.moveTo(b.l, oy); c.lineTo(b.r, oy); }
    if (!o.noY) { c.moveTo(ox, b.t); c.lineTo(ox, b.b); }
    c.stroke();
    c.globalAlpha = 1; c.fillStyle = T.muted; c.font = '11px ' + T.mono;
    var xf = o.xfmt || function (x) { return num(x, decimalsOf(xs)); };
    var yf = o.yfmt || function (y) { return num(y, decimalsOf(ys)); };
    var below = o.xBelow || oy < b.b - 16;
    c.textAlign = 'center'; c.textBaseline = below ? 'top' : 'bottom';
    var lastR = -1e9;
    if (!o.noX && !o.noXLabels) for (i = Math.ceil(v.x0 / xs - 1e-9); i * xs <= v.x1 + 1e-9; i++) {
      var x = i * xs, pxx = this.X(x);
      if (i === 0 && !o.noY && Math.abs(pxx - ox) < 2) continue;
      var txt = xf(x), tw = c.measureText(txt).width;
      if (pxx - tw / 2 < lastR + 4 || pxx - tw / 2 < b.l || pxx + tw / 2 > b.r) continue;
      lastR = pxx + tw / 2;
      this.halo(txt, pxx, below ? oy + 4 : oy - 4);
    }
    var left = ox > b.l + 34;
    c.textAlign = left ? 'right' : 'left'; c.textBaseline = 'middle';
    if (!o.noY && !o.noYLabels) for (i = Math.ceil(v.y0 / ys - 1e-9); i * ys <= v.y1 + 1e-9; i++) {
      var y = i * ys, pyy = this.Y(y);
      if (i === 0 && !o.noX && Math.abs(pyy - oy) < 2) continue;
      if (pyy < b.t + 6 || pyy > b.b - 6) continue;
      if (!left && o.ylabel && !o.noY && pyy < b.t + 22) continue; /* would sit under the axis name */
      this.halo(yf(y), left ? ox - 5 : ox + 5, pyy);
    }
    c.font = 'italic 13px ' + T.serif; c.fillStyle = T.ink;
    if (o.xlabel && !o.noX) { c.textAlign = 'right'; c.textBaseline = below ? 'bottom' : 'top'; self.halo(o.xlabel, b.r - 4, below ? oy - 4 : oy + 4); }
    if (o.ylabel && !o.noY) { c.textAlign = left ? 'left' : 'left'; c.textBaseline = 'top'; self.halo(o.ylabel, ox + 6, b.t + 2); }
    c.restore();
  };
  /* text with a paper-coloured halo so it stays readable over lines */
  Plot.prototype.halo = function (txt, px, py) {
    var c = this.ctx, a = c.globalAlpha;
    c.save(); c.globalAlpha = 1; c.setLineDash([]); c.lineJoin = 'round';
    c.strokeStyle = T.surface; c.lineWidth = 3.5; c.strokeText(txt, px, py);
    c.restore(); c.globalAlpha = a;
    c.fillText(txt, px, py);
  };
  Plot.prototype.label = function (txt, x, y, o) {
    o = o || {};
    var c = this.ctx;
    c.save();
    c.font = (o.bold ? '600 ' : '') + (o.size || 12) + 'px ' + (o.serif ? T.serif : T.mono);
    c.fillStyle = o.color || T.ink; c.globalAlpha = o.alpha == null ? 1 : o.alpha;
    c.textAlign = o.align || 'left'; c.textBaseline = o.base || 'bottom';
    var px = (o.px ? x : this.X(x)) + (o.dx || 0), py = (o.px ? y : this.Y(y)) + (o.dy || 0);
    if (o.keepIn) {
      var w = c.measureText(txt).width, b = this.v.box;
      var left = c.textAlign === 'center' ? px - w / 2 : c.textAlign === 'right' ? px - w : px;
      if (left < b.l + 2) px += b.l + 2 - left;
      if (left + w > b.r - 2) px -= left + w - (b.r - 2);
      py = clamp(py, b.t + 14, b.b - 2);
    }
    this.halo(txt, px, py);
    c.restore();
  };
  Plot.prototype.fn = function (f, st) {
    st = st || {};
    var c = this.ctx, b = this.v.box;
    c.save(); this.clipBox(); this.style(st);
    c.beginPath();
    var pen = false, last = 0;
    var p0 = st.from != null ? Math.max(b.l, this.X(st.from)) : b.l, p1 = st.to != null ? Math.min(b.r, this.X(st.to)) : b.r;
    for (var px = p0; px <= p1 + 0.01; px += 0.75) {
      var x = this.iX(Math.min(px, p1)), y = f(x), py = this.Y(y);
      if (!isFinite(y) || Math.abs(py) > 1e5) { pen = false; continue; }
      if (pen && Math.abs(py - last) > (b.b - b.t) * 1.2) pen = false;
      if (!pen) { c.moveTo(px, py); pen = true; } else c.lineTo(px, py);
      last = py;
    }
    c.stroke(); c.restore();
  };
  Plot.prototype.seg = function (x1, y1, x2, y2, st) {
    var c = this.ctx; c.save(); this.clipBox(); this.style(st);
    c.beginPath(); c.moveTo(this.X(x1), this.Y(y1)); c.lineTo(this.X(x2), this.Y(y2)); c.stroke(); c.restore();
  };
  Plot.prototype.vline = function (x, st) { var v = this.v; this.seg(x, v.y0 - 1e3 * (v.y1 - v.y0), x, v.y1 + 1e3 * (v.y1 - v.y0), st); };
  Plot.prototype.hline = function (y, st) { var v = this.v; this.seg(v.x0 - (v.x1 - v.x0), y, v.x1 + (v.x1 - v.x0), y, st); };
  Plot.prototype.dot = function (x, y, o) {
    o = o || {};
    var c = this.ctx, px = this.X(x), py = this.Y(y), b = this.v.box;
    if (px < b.l - 8 || px > b.r + 8 || py < b.t - 8 || py > b.b + 8) return;
    c.save(); c.globalAlpha = o.alpha == null ? 1 : o.alpha; c.setLineDash([]);
    c.beginPath(); c.arc(px, py, o.r || 4.5, 0, 2 * Math.PI);
    if (o.hollow) { c.fillStyle = T.surface; c.fill(); c.lineWidth = 1.75; c.strokeStyle = o.color || T.ink; c.stroke(); }
    else { c.fillStyle = o.color || T.ink; c.fill(); c.lineWidth = 1.5; c.strokeStyle = T.surface; c.stroke(); }
    c.restore();
  };
  Plot.prototype.ring = function (x, y, color) { /* drag handle */
    var c = this.ctx, px = this.X(x), py = this.Y(y);
    c.save(); c.setLineDash([]); c.globalAlpha = 1;
    c.beginPath(); c.arc(px, py, 9, 0, 2 * Math.PI); c.fillStyle = T.surface; c.globalAlpha = 0.7; c.fill();
    c.globalAlpha = 1; c.lineWidth = 2; c.strokeStyle = color; c.stroke();
    c.beginPath(); c.arc(px, py, 3, 0, 2 * Math.PI); c.fillStyle = color; c.fill();
    c.restore();
  };
  Plot.prototype.poly = function (pts, color, alpha) {
    if (pts.length < 3) return;
    var c = this.ctx; c.save(); this.clipBox();
    c.globalAlpha = alpha == null ? 0.25 : alpha; c.fillStyle = color;
    c.beginPath(); c.moveTo(this.X(pts[0][0]), this.Y(pts[0][1]));
    for (var i = 1; i < pts.length; i++) c.lineTo(this.X(pts[i][0]), this.Y(pts[i][1]));
    c.closePath(); c.fill(); c.restore();
  };
  Plot.prototype.arrow = function (x1, y1, x2, y2, st) {
    st = st || {};
    var c = this.ctx, a = this.X(x1), b = this.Y(y1), p = this.X(x2), q = this.Y(y2);
    var L = Math.hypot(p - a, q - b);
    c.save(); this.clipBox(); this.style(st);
    if (L < 1) { c.restore(); return; }
    var ux = (p - a) / L, uy = (q - b) / L, hs = Math.min(st.head || 11, L * 0.45);
    c.beginPath(); c.moveTo(a, b); c.lineTo(p - ux * hs * 0.8, q - uy * hs * 0.8); c.stroke();
    c.setLineDash([]);
    c.beginPath(); c.moveTo(p, q);
    c.lineTo(p - ux * hs - uy * hs * 0.45, q - uy * hs + ux * hs * 0.45);
    c.lineTo(p - ux * hs + uy * hs * 0.45, q - uy * hs - ux * hs * 0.45);
    c.closePath(); c.fillStyle = st.color || T.ink; c.fill();
    c.restore();
  };
  /* draggable points: hd = { get: () => [x, y], set: (x, y) => void } */
  Plot.prototype.handle = function (hd) {
    this.handles.push(hd);
    if (this.offPtr) return;
    var self = this, cv = this.cv, drag = null;
    cv.style.touchAction = 'none';
    function loc(e) { var r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    function find(p) {
      var best = null, bd = 26;
      self.handles.forEach(function (hd) { var w = hd.get(), d = Math.hypot(self.X(w[0]) - p[0], self.Y(w[1]) - p[1]); if (d < bd) { bd = d; best = hd; } });
      return best;
    }
    function down(e) { var p = loc(e); drag = find(p); if (drag) { cv.setPointerCapture(e.pointerId); e.preventDefault(); move(e); } }
    function move(e) {
      var p = loc(e);
      if (drag) { if (drag.view) self.v = drag.view(); drag.set(self.iX(p[0]), self.iY(p[1])); e.preventDefault(); }
      else cv.style.cursor = find(p) ? 'grab' : '';
    }
    function up() { drag = null; }
    cv.addEventListener('pointerdown', down); cv.addEventListener('pointermove', move);
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    this.offPtr = function () { cv.removeEventListener('pointerdown', down); cv.removeEventListener('pointermove', move); cv.removeEventListener('pointerup', up); cv.removeEventListener('pointercancel', up); };
  };

  /* =====================================================================
     6. Shell: the frame every sim mounts into
     ===================================================================== */
  function Shell(el, id, title, o) {
    o = o || {};
    injectCSS(); readTheme(); wireTheme();
    this.root = h('div', 'sim sim-' + id);
    this.root.setAttribute('role', 'group');
    this.root.setAttribute('aria-label', title);
    this.stage = h('div', 'sim-stage' + (o.stage ? ' ' + o.stage : ''));
    this.panel = h('div', 'sim-panel');
    this.controls = h('div', 'sim-controls');
    this.out = h('div', 'sim-out');
    this.live = h('p', 'sim-sr'); this.live.setAttribute('aria-live', 'polite');
    this.root.appendChild(this.stage); this.root.appendChild(this.panel); this.root.appendChild(this.live);
    this.panel.appendChild(this.controls); this.panel.appendChild(this.out);
    el.appendChild(this.root);
    this.plots = []; this.offs = [];
    this.lastSay = '';
  }
  Shell.prototype.plot = function (o) { var p = new Plot(this.stage, o); this.plots.push(p); return p; };
  Shell.prototype.redraw = function () { this.plots.forEach(function (p) { p.draw(); }); };
  Shell.prototype.say = function (t) { if (t !== this.lastSay) { this.lastSay = t; this.live.textContent = t; } };
  Shell.prototype.api = function () {
    var self = this;
    return { destroy: function () { self.offs.forEach(function (f) { f(); }); self.plots.forEach(function (p) { p.destroy(); }); self.root.remove(); } };
  };
  function merge(def, opts) { var o = {}, k; for (k in def) o[k] = def[k]; if (opts && opts.state) for (k in opts.state) o[k] = opts.state[k]; return o; }
  function range(a, b, step, skipZero) { var out = [], n = Math.round((b - a) / step); for (var i = 0; i <= n; i++) { var v = +(a + i * step).toFixed(6); if (!(skipZero && v === 0)) out.push(v); } return out; }

  /* =====================================================================
     SIM 1 — transformations
     ===================================================================== */
  var BASES = {
    sq: { name: 'x²', f: function (x) { return x * x; }, keys: [[0, 0], [1, 1], [-1, 1]], wrap: function (u) { return u === 'x' ? 'x²' : '(' + u + ')²'; } },
    cube: { name: 'x³', f: function (x) { return x * x * x; }, keys: [[0, 0], [1, 1], [-1, -1]], wrap: function (u) { return u === 'x' ? 'x³' : '(' + u + ')³'; } },
    recip: { name: '1/x', f: function (x) { return 1 / x; }, keys: [[1, 1], [-1, -1]], vasym: 0, hasym: 0, wrap: function (u) { return u === 'x' ? '1/x' : '1/(' + u + ')'; } },
    sin: { name: 'sin x (x in degrees)', deg: true, f: function (x) { return Math.sin(x * DEG); }, keys: [[0, 0], [90, 1], [270, -1]], fnName: true, wrap: function (u) { return u === 'x' ? 'sin x' : 'sin(' + u + ')'; } },
    exp: { name: 'eˣ', f: Math.exp, keys: [[0, 1], [1, Math.E]], hasym: 0, wrap: function (u) { return u === 'x' ? 'eˣ' : 'e^(' + u + ')'; } },
    ln: { name: 'ln x', f: function (x) { return x > 0 ? Math.log(x) : NaN; }, keys: [[1, 0], [Math.E, 1]], vasym: 0, fnName: true, wrap: function (u) { return u === 'x' ? 'ln x' : 'ln(' + u + ')'; } }
  };
  function mountTransformations(el, opts) {
    var S = new Shell(el, 'transformations', 'Graph transformations');
    var st = merge({ base: 'sq', a: 2, b: 1, c: -1, d: -3 }, opts);
    var p = S.plot({ aspect: 0.66, label: 'Original graph y = f(x), faint, and its image, bold' });
    p.o.draw = function (P) {
      var B = BASES[st.base];
      if (B.deg) P.view(-360, 360, -6, 6); else P.view(-6, 6, -6, 6, true);
      P.axes(B.deg ? { xstep: 90, xgrid: 45, ystep: 1, xlabel: 'x°', ylabel: 'y', ypx: 26 } : { xstep: 1, ystep: 1, xlabel: 'x', ylabel: 'y', xpx: 30, ypx: 26 });
      var a = st.a, b = st.b, c = st.c, d = st.d;
      var g = function (x) { return a * B.f(b * (x + c)) + d; };
      if (B.vasym != null) { P.vline(B.vasym, { color: T.muted, width: 1, dash: [4, 4], alpha: 0.5 }); P.vline(-c, { color: T.pen, width: 1.5, dash: [6, 5] }); }
      if (B.hasym != null) { P.hline(B.hasym, { color: T.muted, width: 1, dash: [4, 4], alpha: 0.5 }); P.hline(a * B.hasym + d, { color: T.pen, width: 1.5, dash: [6, 5] }); }
      P.fn(B.f, { color: T.muted, width: 2, alpha: 0.55, dash: [2, 4] });
      P.fn(g, { color: T.accent, width: 3 });
      B.keys.forEach(function (k) {
        var x2 = k[0] / b - c, y2 = a * k[1] + d;
        P.seg(k[0], k[1], x2, y2, { color: T.muted, width: 1, dash: [2, 3], alpha: 0.8 });
        P.dot(k[0], k[1], { hollow: true, color: T.muted, r: 4 });
        P.dot(x2, y2, { color: T.accent, r: 5 });
      });
      P.label('y = f(x)', 0, 0, { px: true, dx: P.v.box.l + 6, dy: P.v.box.b - 6, color: T.muted, serif: true, size: 13 });
    };
    var C = S.controls;
    var cS, aS, bS, dS;
    select(C, 'Base function f(x)', Object.keys(BASES).map(function (k) { return [k, BASES[k].name]; }), st.base, function (v) {
      st.base = v; st.c = 0;
      cS.configure(cCfg()); update();
    });
    function cCfg() {
      return BASES[st.base].deg ? { min: -360, max: 360, step: 15, value: st.c, fmt: function (x) { return num(x, 0) + '°'; } }
        : { min: -5, max: 5, step: 0.5, value: st.c, fmt: function (x) { return num(x, 2); } };
    }
    aS = slider(C, { label: 'a (multiplies the output)', min: -3, max: 3, step: 0.1, value: st.a, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.a = v; update(); } });
    bS = slider(C, { label: 'b (multiplies the input)', values: range(-3, 3, 0.1, true), value: st.b, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.b = v; update(); } });
    cS = slider(C, Object.assign(cCfg(), { label: 'c (added to x inside f)', onInput: function (v) { st.c = v; update(); } }));
    dS = slider(C, { label: 'd (added to the output)', min: -4, max: 4, step: 0.5, value: st.d, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.d = v; update(); } });
    var btns = h('div', 'sim-btns'); C.appendChild(btns);
    button(btns, 'Reset to y = f(x)', function () { st.a = 1; st.b = 1; st.c = 0; st.d = 0; aS.set(1); bS.set(1); cS.set(0); dS.set(0); update(); });

    function eq() {
      var B = BASES[st.base], a = st.a, b = st.b, c = st.c, d = st.d, u = B.deg ? '' : '';
      if (a === 0) return 'y = ' + num(d, 2);
      var xc = c === 0 ? 'x' : 'x ' + (c > 0 ? '+' : MINUS) + ' ' + num(Math.abs(c), 2) + u;
      var inner = b === 1 ? xc : (b === -1 ? MINUS : num(b, 2)) + (c === 0 ? 'x' : '(' + xc + ')');
      var core = B.wrap(inner), pre = a === 1 ? '' : a === -1 ? MINUS : num(a, 2);
      if (st.base === 'recip') core = (a === 1 ? '1' : a === -1 ? MINUS + '1' : num(a, 2)) + core.slice(1), pre = '';
      if (B.fnName && pre && pre !== MINUS) pre += ' ';
      return 'y = ' + pre + core + (d === 0 ? '' : plusTerm(d, 2));
    }
    function update() {
      var B = BASES[st.base], a = st.a, b = st.b, c = st.c, d = st.d, u = B.deg ? '°' : '';
      var s1 = b === 1 ? 'b = 1: no change.' : b === -1 ? 'Reflection in the y-axis (scale factor 1/b = ' + MINUS + '1).' :
        'Stretch parallel to the x-axis, scale factor 1/b = ' + (b > 0 ? fracDec(1 / b) : num(1 / -b, 4) + (', then reflection in the y-axis (b < 0)')) + '.';
      var s2 = c === 0 ? 'c = 0: no change.' : 'Translation by vector (' + num(-c, 2) + u + ', 0): ' + num(Math.abs(c), 2) + u + ' to the ' + (c > 0 ? 'left' : 'right') + '.';
      var s3 = a === 1 ? 'a = 1: no change.' : a === 0 ? 'a = 0: every output becomes 0. This is not a stretch; the graph collapses onto y = 0.' :
        a === -1 ? 'Reflection in the x-axis.' : 'Stretch parallel to the y-axis, scale factor ' + (a > 0 ? num(a, 2) : num(-a, 2) + ', then reflection in the x-axis (a < 0)') + '.';
      var s4 = d === 0 ? 'd = 0: no change.' : 'Translation by vector (0, ' + num(d, 2) + '): ' + num(Math.abs(d), 2) + ' ' + (d > 0 ? 'up' : 'down') + '.';
      var rows = B.keys.map(function (k) {
        return ['(' + num(k[0], 3) + u + ', ' + num(k[1], 3) + ')', '(' + num(k[0] / b - c, 3) + u + ', ' + num(a * k[1] + d, 3) + ')'];
      });
      var html = work([
        head(eq()),
        '1. x → bx: ' + s1,
        '2. x → x + c: ' + s2,
        '3. y → ay: ' + s3,
        '4. y → y + d: ' + s4,
        why('Order: 1 then 2 (the two changes inside f act on x), then 3 then 4 (on the output).')
      ]);
      html += kv([['Point rule', '(p, q) → (p/b ' + MINUS + ' c, aq + d)']]);
      html += table(['on y = f(x)', 'image'], rows);
      if (B.vasym != null || B.hasym != null) html += note('Asymptotes of the image (red dashed): ' + [B.vasym != null ? 'x = ' + num(-c, 2) : '', B.hasym != null ? 'y = ' + num(d, 2) : ''].filter(Boolean).join(', ') + '.');
      html += warn('Inside f the change looks "backwards": x + c moves the graph by −c, and bx divides x-distances by b. The reason: a point is on the image when its x-value, after being changed, lands on an old x-value.');
      S.out.innerHTML = html;
      S.say(eq());
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 2 — quadratic
     ===================================================================== */
  function rootsText(A, B, C) { /* exact where possible */
    var D = B * B - 4 * A * C, tol = 1e-12 * Math.max(1, B * B, Math.abs(4 * A * C));
    if (D < -tol) return { D: D, n: 0, roots: [], text: 'no real roots' };
    if (Math.abs(D) <= tol) { var r = -B / (2 * A); return { D: 0, n: 1, roots: [r], text: 'x = ' + fracDec(r) + ' (repeated)' }; }
    var s = Math.sqrt(D), r1 = (-B - s) / (2 * A), r2 = (-B + s) / (2 * A), lo = Math.min(r1, r2), hi = Math.max(r1, r2);
    var exact = toFrac(s, 400) !== null;
    var t;
    if (exact) t = 'x = ' + frac(lo) + ', x = ' + frac(hi);
    else {
      var Dt = toFrac(D, 1); var sq = Dt ? surdStr(Math.round(D)) : '√' + num(D, 4);
      t = 'x = (' + num(-B, 4) + ' ± ' + (sq.charAt(0) === '√' ? sq : sq) + ')/' + pn(2 * A) + ' = ' + num(lo, 4) + ', ' + num(hi, 4);
    }
    return { D: D, n: 2, roots: [lo, hi], text: t };
  }
  function mountQuadratic(el, opts) {
    var S = new Shell(el, 'quadratic', 'Quadratic: discriminant, roots and completed square');
    var st = merge({ a: 1, b: -2, c: -3 }, opts);
    var p = S.plot({ aspect: 0.66, label: 'Graph of y = ax² + bx + c' });
    p.o.draw = function (P) {
      P.view(-8, 8, -12, 12);
      P.axes({ xstep: 1, ystep: 2, xlabel: 'x', ylabel: 'y', xpx: 30 });
      var a = st.a, b = st.b, c = st.c, hx = -b / (2 * a), q = c - b * b / (4 * a);
      P.vline(hx, { color: T.muted, width: 1.25, dash: [6, 5] });
      P.fn(function (x) { return (a * x + b) * x + c; }, { color: T.accent, width: 3 });
      var R = rootsText(a, b, c);
      R.roots.forEach(function (r) { P.dot(r, 0, { color: T.tick, r: 5.5 }); });
      P.dot(0, c, { hollow: true, color: T.ink, r: 4.5 });
      P.dot(hx, q, { color: T.pen, r: 5.5 });
      var inView = hx > P.v.x0 && hx < P.v.x1 && q > P.v.y0 && q < P.v.y1;
      if (inView) P.label('(' + num(hx, 3) + ', ' + num(q, 3) + ')', hx, q, { dx: 8, dy: a > 0 ? 16 : -6, base: a > 0 ? 'top' : 'bottom', color: T.pen, keepIn: true });
      else P.label('vertex (' + num(hx, 2) + ', ' + num(q, 2) + ') is off the grid', 0, 0, { px: true, dx: P.v.box.l + 6, dy: P.v.box.t + 18, color: T.pen });
    };
    var C = S.controls;
    slider(C, { label: 'a (coefficient of x²)', values: range(-4, 4, 0.25, true), value: st.a, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.a = v; update(); } });
    slider(C, { label: 'b (coefficient of x)', min: -10, max: 10, step: 0.5, value: st.b, fmt: function (x) { return num(x, 1); }, onInput: function (v) { st.b = v; update(); } });
    slider(C, { label: 'c (constant)', min: -10, max: 10, step: 0.5, value: st.c, fmt: function (x) { return num(x, 1); }, onInput: function (v) { st.c = v; update(); } });
    C.insertAdjacentHTML('beforeend', key([['curve', T.accent], ['roots', T.tick], ['vertex', T.pen], ['line of symmetry', T.muted]]));
    function update() {
      var a = st.a, b = st.b, c = st.c, R = rootsText(a, b, c), D = b * b - 4 * a * c;
      var pp = b / (2 * a), q = c - b * b / (4 * a);
      var eq = 'y = ' + polyStr([c, b, a]);
      var cls = R.n === 2 ? 'ok' : R.n === 1 ? 'mid' : 'no';
      var words = R.n === 2 ? 'Δ > 0: two distinct real roots' : R.n === 1 ? 'Δ = 0: one repeated real root (the vertex touches the x-axis)' : 'Δ < 0: no real roots (the curve never meets the x-axis)';
      var ppS = frac(pp), lines = [
        head(eq),
        'Δ = b² ' + MINUS + ' 4ac = ' + pn(b) + '² ' + MINUS + ' 4 × ' + pn(a) + ' × ' + pn(c) + ' = ' + fracDec(D),
        'x = (' + MINUS + 'b ± √Δ)/(2a): ' + R.text,
        head('Completed square'),
        'y = ' + num(a, 4) + '[x²' + (b === 0 ? '' : plusTerm(b / a) + 'x') + ']' + (c === 0 ? '' : plusTerm(c)) + why('take a out of the x-terms'),
        'y = ' + num(a, 4) + '[(x' + (pp === 0 ? '' : ' ' + (pp > 0 ? '+ ' : MINUS + ' ') + frac(Math.abs(pp))) + ')² ' + MINUS + ' ' + frac(pp * pp) + ']' + (c === 0 ? '' : plusTerm(c)) + why('(x + p)² = x² + 2px + p², so p = b/(2a) = ' + ppS),
        'y = ' + (a === 1 ? '' : a === -1 ? MINUS : num(a, 4)) + (pp === 0 ? 'x²' : '(x ' + (pp > 0 ? '+ ' : MINUS + ' ') + frac(Math.abs(pp)) + ')²') + (q === 0 ? '' : ' ' + (q > 0 ? '+ ' : MINUS + ' ') + frac(Math.abs(q)))
      ];
      var html = work(lines) + verdict(cls, words);
      html += kv([
        ['Vertex', '(' + frac(-pp) + ', ' + frac(q) + ')'],
        ['Line of symmetry', 'x = ' + frac(-pp)],
        [a > 0 ? 'Minimum value' : 'Maximum value', frac(q)],
        ['y-intercept', '(0, ' + num(c, 2) + ')'],
        ['Check: q = ' + MINUS + 'Δ/(4a)', frac(-D / (4 * a))]
      ]);
      html += note('Why the two tests agree: the completed square gives q = c ' + MINUS + ' b²/(4a) = ' + MINUS + 'Δ/(4a). With a > 0 the lowest value is q, so the curve crosses y = 0 exactly when q < 0, i.e. when Δ > 0.');
      S.out.innerHTML = html;
      S.say(words);
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 3 — circle-line
     ===================================================================== */
  function mountCircleLine(el, opts) {
    var S = new Shell(el, 'circle-line', 'Circle and line: substitute, then the discriminant');
    var st = merge({ a: 2, b: 1, r: 3, m: 1, k: 0 }, opts);
    var p = S.plot({ aspect: 0.7, minH: 300, maxH: 600, label: 'Circle and straight line' });
    function solve() {
      var a = st.a, b = st.b, r = st.r, m = st.m, k = st.k;
      var A = 1 + m * m, B = 2 * m * (k - b) - 2 * a, Cc = a * a + (k - b) * (k - b) - r * r;
      var D = B * B - 4 * A * Cc, tol = 1e-9 * Math.max(1, B * B, Math.abs(4 * A * Cc));
      var n = D > tol ? 2 : D < -tol ? 0 : 1, pts = [];
      if (n === 2) { var s = Math.sqrt(D); pts = [(-B - s) / (2 * A), (-B + s) / (2 * A)]; }
      if (n === 1) pts = [-B / (2 * A)];
      return { A: A, B: B, C: Cc, D: n === 1 ? 0 : D, n: n, xs: pts };
    }
    p.o.draw = function (P) {
      P.view(-9, 9, -9, 9, true);
      P.axes({ xstep: 2, ystep: 2, xgrid: 1, ygrid: 1, xlabel: 'x', ylabel: 'y' });
      var R = solve(), c = P.ctx;
      c.save(); P.clipBox(); P.style({ color: T.teal, width: 2.5 });
      c.beginPath(); c.arc(P.X(st.a), P.Y(st.b), st.r * (P.X(1) - P.X(0)), 0, 2 * Math.PI); c.stroke(); c.restore();
      var lineCol = R.n === 1 ? T.tick : T.accent;
      P.fn(function (x) { return st.m * x + st.k; }, { color: lineCol, width: R.n === 1 ? 3 : 2.5 });
      R.xs.forEach(function (x) { P.dot(x, st.m * x + st.k, { color: R.n === 1 ? T.tick : T.pen, r: R.n === 1 ? 7 : 5.5 }); });
      if (R.n === 1) {
        var tx = R.xs[0], ty = st.m * tx + st.k;
        P.seg(st.a, st.b, tx, ty, { color: T.tick, width: 1.5, dash: [5, 4] });
        /* right-angle mark between radius and tangent */
        var L = Math.hypot(tx - st.a, ty - st.b) || 1, ux = (st.a - tx) / L, uy = (st.b - ty) / L;
        var vx = 1 / Math.sqrt(1 + st.m * st.m), vy = st.m / Math.sqrt(1 + st.m * st.m), s = 0.45;
        c.save(); P.style({ color: T.tick, width: 1.5 }); c.beginPath();
        c.moveTo(P.X(tx + ux * s), P.Y(ty + uy * s)); c.lineTo(P.X(tx + ux * s + vx * s), P.Y(ty + uy * s + vy * s)); c.lineTo(P.X(tx + vx * s), P.Y(ty + vy * s));
        c.stroke(); c.restore();
        P.label('tangent', tx, ty, { dx: 10, dy: -8, color: T.tick, bold: true, keepIn: true });
      }
      P.ring(st.a, st.b, T.teal);
      P.label('(' + num(st.a, 2) + ', ' + num(st.b, 2) + ')', st.a, st.b, { dx: 12, dy: -6, color: T.teal, keepIn: true });
    };
    p.handle({ get: function () { return [st.a, st.b]; }, set: function (x, y) { st.a = clamp(Math.round(x * 2) / 2, -5, 5); st.b = clamp(Math.round(y * 2) / 2, -5, 5); aS.set(st.a); bS.set(st.b); update(); } });
    var C = S.controls, g1 = group(C, 'Circle (x ' + MINUS + ' a)² + (y ' + MINUS + ' b)² = r²'), g2 = group(C, 'Line y = mx + k');
    var f2 = function (x) { return num(x, 2); };
    var aS = slider(g1, { label: 'a (centre x)', min: -5, max: 5, step: 0.5, value: st.a, fmt: f2, onInput: function (v) { st.a = v; update(); } });
    var bS = slider(g1, { label: 'b (centre y)', min: -5, max: 5, step: 0.5, value: st.b, fmt: f2, onInput: function (v) { st.b = v; update(); } });
    slider(g1, { label: 'r (radius)', min: 0.5, max: 6, step: 0.5, value: st.r, fmt: f2, onInput: function (v) { st.r = v; update(); } });
    slider(g2, { label: 'm (gradient)', min: -4, max: 4, step: 0.25, value: st.m, fmt: f2, onInput: function (v) { st.m = v; update(); } });
    var kS = slider(g2, { label: 'k (y-intercept)', min: -12, max: 12, step: 0.1, value: st.k, fmt: function (x) { return num(st.k, 4); }, onInput: function (v) { st.k = v; update(); } });
    var btns = h('div', 'sim-btns'); g2.appendChild(btns);
    function snap(sign) { st.k = st.b - st.m * st.a + sign * st.r * Math.sqrt(1 + st.m * st.m); kS.set(st.k); update(); }
    button(btns, 'Tangent above', function () { snap(1); });
    button(btns, 'Tangent below', function () { snap(-1); });
    g1.insertAdjacentHTML('beforeend', note('Drag the centre on the grid, or use the sliders.'));
    function update() {
      var a = st.a, b = st.b, r = st.r, m = st.m, k = st.k, R = solve();
      var words = R.n === 2 ? 'Δ > 0: the line cuts the circle at two points' : R.n === 1 ? 'Δ = 0: the line is a tangent (one point of contact)' : 'Δ < 0: the line misses the circle';
      var d = Math.abs(m * a - b + k) / Math.sqrt(1 + m * m);
      var lines = [
        head('Substitute y = ' + polyStr([k, m]) + ' into (x ' + MINUS + ' ' + pn(a, 2) + ')² + (y ' + MINUS + ' ' + pn(b, 2) + ')² = ' + num(r * r, 4)),
        '(x ' + MINUS + ' ' + pn(a, 2) + ')² + (' + polyStr([k - b, m]) + ')² = ' + num(r * r, 4),
        '(1 + m²)x² + (2m(k ' + MINUS + ' b) ' + MINUS + ' 2a)x + (a² + (k ' + MINUS + ' b)² ' + MINUS + ' r²) = 0' + why('expand both brackets and collect'),
        polyStr([R.C, R.B, R.A]) + ' = 0' + why('A = ' + num(R.A, 4) + ', B = ' + num(R.B, 4) + ', C = ' + num(R.C, 4)),
        'Δ = B² ' + MINUS + ' 4AC = ' + num(R.B * R.B, 4) + ' ' + MINUS + ' ' + pn(4 * R.A * R.C, 4) + ' = ' + num(R.D, 4)
      ];
      R.xs.forEach(function (x) { lines.push('x = ' + num(x, 4) + ', y = ' + num(m * x + k, 4)); });
      var html = work(lines) + verdict(R.n === 2 ? 'ok' : R.n === 1 ? 'mid' : 'no', words);
      html += kv([
        ['d = |ma ' + MINUS + ' b + k|/√(1 + m²)', num(d, 4)],
        ['Radius r', num(r, 4)],
        ['Comparison', Math.abs(d - r) < 1e-9 ? 'd = r (tangent)' : d < r ? 'd < r (cuts)' : 'd > r (misses)'],
        ['Tangent values of k', num(b - m * a - r * Math.sqrt(1 + m * m), 4) + ' and ' + num(b - m * a + r * Math.sqrt(1 + m * m), 4)]
      ]);
      html += note('Two methods, one fact: the quadratic in x has a repeated root exactly when the perpendicular distance from the centre to the line equals the radius. At the tangent the radius meets the line at 90° (green right-angle mark).');
      S.out.innerHTML = html;
      S.say(words);
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 4 — chord-to-tangent
     ===================================================================== */
  var CURVES4 = {
    sq: { name: 'x²', f: function (x) { return x * x; }, df: function (x) { return 2 * x; }, dfs: '2x', xr: [-2.5, 2.5, 1], view: [-3.2, 3.2, -2, 9], dom: function () { return true; },
      alg: function (x, hh) { return ['(f(x + h) ' + MINUS + ' f(x))/h = ((x + h)² ' + MINUS + ' x²)/h = (2xh + h²)/h = 2x + h', '= 2(' + num(x, 2) + ') + h = ' + num(2 * x, 4) + plusTerm(hh, 6)]; } },
    cube: { name: 'x³', f: function (x) { return x * x * x; }, df: function (x) { return 3 * x * x; }, dfs: '3x²', xr: [-1.8, 1.8, 1], view: [-2.5, 2.5, -6, 6], dom: function () { return true; },
      alg: function (x, hh) { return ['((x + h)³ ' + MINUS + ' x³)/h = (3x²h + 3xh² + h³)/h = 3x² + 3xh + h²', '= ' + num(3 * x * x, 4) + plusTerm(3 * x * hh, 6) + plusTerm(hh * hh, 8)]; } },
    sqrt: { name: '√x', f: function (x) { return x >= 0 ? Math.sqrt(x) : NaN; }, df: function (x) { return 0.5 / Math.sqrt(x); }, dfs: '1/(2√x)', xr: [0.25, 6, 1], view: [-0.6, 7, -0.6, 3.2], dom: function (x) { return x >= 0; },
      alg: function () { return ['(√(x + h) ' + MINUS + ' √x)/h = h/(h(√(x + h) + √x)) = 1/(√(x + h) + √x)', why('multiply top and bottom by √(x + h) + √x')]; } },
    exp: { name: 'eˣ', f: Math.exp, df: Math.exp, dfs: 'eˣ', xr: [-2, 1.8, 0.5], view: [-3, 2.5, -0.8, 7], dom: function () { return true; },
      alg: function () { return ['(e^(x+h) ' + MINUS + ' eˣ)/h = eˣ · (eʰ ' + MINUS + ' 1)/h', why('(eʰ ' + MINUS + ' 1)/h → 1 as h → 0: that limit is what defines e')]; } },
    ln: { name: 'ln x', f: function (x) { return x > 0 ? Math.log(x) : NaN; }, df: function (x) { return 1 / x; }, dfs: '1/x', xr: [0.25, 5, 1], view: [-0.6, 6, -3, 2.6], dom: function (x) { return x > 0; },
      alg: function () { return ['(ln(x + h) ' + MINUS + ' ln x)/h = (1/h) ln(1 + h/x)']; } },
    recip: { name: '1/x (x > 0)', f: function (x) { return x > 0 ? 1 / x : NaN; }, df: function (x) { return -1 / (x * x); }, dfs: MINUS + '1/x²', xr: [0.3, 4, 1], view: [-0.5, 5, -0.6, 4], dom: function (x) { return x > 0; },
      alg: function (x, hh) { return ['(1/(x + h) ' + MINUS + ' 1/x)/h = ' + MINUS + 'h/(hx(x + h)) = ' + MINUS + '1/(x(x + h))']; } }
  };
  function mountChord(el, opts) {
    var S = new Shell(el, 'chord-to-tangent', 'Chord gradient approaching the tangent gradient');
    var st = merge({ curve: 'sq', x: 1, s: -0.5, left: false }, opts);
    function hval() { return (st.left ? -1 : 1) * Math.pow(10, st.s); }
    var p = S.plot({ aspect: 0.66, label: 'Curve with a chord from x to x + h and the tangent at x' });
    p.o.draw = function (P) {
      var K = CURVES4[st.curve], V = K.view;
      P.view(V[0], V[1], V[2], V[3]);
      P.axes({ xstep: 1, ystep: 1, xlabel: 'x', ylabel: 'y', xpx: 30, ypx: 24 });
      var x = st.x, hh = hval(), y = K.f(x), x2 = x + hh, ok = K.dom(x2), y2 = K.f(x2), m = (y2 - y) / hh, d = K.df(x);
      P.fn(function (t) { return y + d * (t - x); }, { color: T.tick, width: 2, dash: [7, 5] });
      P.fn(K.f, { color: T.ink, width: 2.5 });
      if (ok) {
        P.fn(function (t) { return y + m * (t - x); }, { color: T.accent, width: 2.5 });
        P.seg(x, y, x2, y, { color: T.pen, width: 1.5, dash: [3, 3] });
        P.seg(x2, y, x2, y2, { color: T.pen, width: 1.5, dash: [3, 3] });
        P.label('h', (x + x2) / 2, y, { dy: y2 > y ? 14 : -4, base: y2 > y ? 'top' : 'bottom', align: 'center', color: T.pen, serif: true, size: 14 });
        P.dot(x2, y2, { color: T.accent, r: 5 });
        P.label('Q', x2, y2, { dx: 7, dy: -5, color: T.accent, bold: true });
      }
      P.dot(x, y, { color: T.ink, r: 5.5 });
      P.label('P', x, y, { dx: -14, dy: -5, color: T.ink, bold: true });
    };
    var C = S.controls;
    var xS;
    select(C, 'Curve y = f(x)', Object.keys(CURVES4).map(function (k) { return [k, CURVES4[k].name]; }), st.curve, function (v) {
      st.curve = v; var K = CURVES4[v]; st.x = K.xr[2]; xS.configure({ min: K.xr[0], max: K.xr[1], step: 0.05, value: st.x }); update();
    });
    var K0 = CURVES4[st.curve];
    xS = slider(C, { label: 'x (where the tangent touches, P)', min: K0.xr[0], max: K0.xr[1], step: 0.05, value: st.x, fmt: function (v) { return num(v, 2); }, onInput: function (v) { st.x = v; update(); } });
    slider(C, { label: 'size of h (log scale: slide left to shrink)', min: -4, max: 0.3, step: 0.05, value: st.s, fmt: function () { return 'h = ' + sig(hval(), 3); }, onInput: function (v) { st.s = v; update(); } });
    checkbox(C, 'Approach from the left (h < 0)', st.left, function (v) { st.left = v; update(); });
    C.insertAdjacentHTML('beforeend', key([['chord PQ', T.accent], ['tangent at P', T.tick], ['h and the rise', T.pen]]));
    function update() {
      var K = CURVES4[st.curve], x = st.x, hh = hval(), d = K.df(x), y = K.f(x);
      var rows = [], sg = st.left ? -1 : 1;
      [1, 0.1, 0.01, 0.001, 0.0001].forEach(function (a) {
        var h2 = sg * a, ok = K.dom(x + h2), m = ok ? (K.f(x + h2) - y) / h2 : NaN;
        rows.push([num(h2, 4), ok ? num(x + h2, 4) : 'outside domain', ok ? num(m, 6) : '–', ok ? sig(m - d, 3) : '–']);
      });
      var ok = K.dom(x + hh), m = ok ? (K.f(x + hh) - y) / hh : NaN;
      var html = work([head('f(x) = ' + K.name.replace(' (x > 0)', '') + ', P = (' + num(x, 2) + ', ' + num(y, 4) + ')')].concat(K.alg(x, hh), [
        'chord gradient at h = ' + sig(hh, 3) + ': ' + (ok ? num(m, 6) : 'x + h is outside the domain'),
        'f′(x) = ' + K.dfs + ' = ' + num(d, 6) + why('the limit as h → 0')
      ]));
      html += table(['h', 'x + h', 'chord gradient', 'minus f′(x)'], rows);
      html += note('The chord gradient is (f(x + h) ' + MINUS + ' f(x))/h. It is never evaluated at h = 0 (that would be 0/0); the derivative is the value it approaches.');
      html += warn('Only x², x³ (and similar small powers) are proved from first principles at AS. The limits for eˣ and ln x need more: AS takes d/dx(eˣ) = eˣ as given.');
      S.out.innerHTML = html;
      S.say('chord gradient ' + (ok ? num(m, 4) : 'undefined') + ', tangent gradient ' + num(d, 4));
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 5 — riemann
     ===================================================================== */
  var CURVES5 = {
    sq: { name: 'x²', c: [0, 0, 1], F: 'x³/3', xr: [-3, 3], def: [0, 3] },
    hump: { name: '6x ' + MINUS + ' x²', c: [0, 6, -1], F: '3x² ' + MINUS + ' x³/3', xr: [-1, 7], def: [0, 6] },
    cap: { name: '4 ' + MINUS + ' x²', c: [4, 0, -1], F: '4x ' + MINUS + ' x³/3', xr: [-3, 3], def: [-1, 3] },
    cub: { name: 'x³ ' + MINUS + ' 4x', c: [0, -4, 0, 1], F: 'x⁴/4 ' + MINUS + ' 2x²', xr: [-3, 3], def: [-2, 2] },
    cub2: { name: 'x³ ' + MINUS + ' 6x² + 8x', c: [0, 8, -6, 1], F: 'x⁴/4 ' + MINUS + ' 2x³ + 4x²', xr: [-1, 5], def: [0, 4] }
  };
  function antider(c) { var F = [0]; for (var i = 0; i < c.length; i++) F.push(c[i] / (i + 1)); return F; }
  function mountRiemann(el, opts) {
    var S = new Shell(el, 'riemann', 'Area under a curve as a sum of rectangles');
    var st = merge({ curve: 'sq', a: 0, b: 3, n: 6, method: 'left' }, opts);
    var p = S.plot({ aspect: 0.62, label: 'Curve with rectangles between the limits' });
    function sample(i, dx) { var xl = st.a + i * dx; return st.method === 'left' ? xl : st.method === 'right' ? xl + dx : xl + dx / 2; }
    p.o.draw = function (P) {
      var K = CURVES5[st.curve], lo = K.xr[0], hi = K.xr[1], ymin = 0, ymax = 0;
      for (var t = lo; t <= hi; t += (hi - lo) / 200) { var v = pEval(K.c, t); ymin = Math.min(ymin, v); ymax = Math.max(ymax, v); }
      var pad = (ymax - ymin) * 0.08;
      P.view(lo - 0.3, hi + 0.3, ymin - pad, ymax + pad);
      P.axes({ xstep: 1, xlabel: 'x', ylabel: 'y', xpx: 30 });
      var dx = (st.b - st.a) / st.n, c = P.ctx;
      for (var i = 0; i < st.n; i++) {
        var xs = sample(i, dx), yv = pEval(K.c, xs), xl = st.a + i * dx, col = yv >= 0 ? T.accent : T.pen;
        P.poly([[xl, 0], [xl + dx, 0], [xl + dx, yv], [xl, yv]], col, 0.22);
        if (st.n <= 60) {
          c.save(); P.clipBox(); P.style({ color: col, width: 1, alpha: 0.85 });
          c.strokeRect(P.X(xl), Math.min(P.Y(0), P.Y(yv)), P.X(xl + dx) - P.X(xl), Math.abs(P.Y(yv) - P.Y(0))); c.restore();
        }
        if (st.n <= 30) P.dot(xs, yv, { r: 2.5, color: col });
      }
      P.fn(function (x) { return pEval(K.c, x); }, { color: T.ink, width: 2.5 });
      P.vline(st.a, { color: T.amber, width: 1.5, dash: [5, 4] });
      P.vline(st.b, { color: T.amber, width: 1.5, dash: [5, 4] });
      P.label('a', st.a, P.v.y0, { dy: -2, dx: -4, align: 'right', color: T.amber, serif: true, size: 14 });
      P.label('b', st.b, P.v.y0, { dy: -2, dx: 4, color: T.amber, serif: true, size: 14 });
    };
    var C = S.controls, aS, bS;
    select(C, 'Curve y = f(x)', Object.keys(CURVES5).map(function (k) { return [k, CURVES5[k].name]; }), st.curve, function (v) {
      st.curve = v; var K = CURVES5[v]; st.a = K.def[0]; st.b = K.def[1];
      aS.configure({ min: K.xr[0], max: K.xr[1], value: st.a }); bS.configure({ min: K.xr[0], max: K.xr[1], value: st.b }); update();
    });
    var K0 = CURVES5[st.curve], f1 = function (x) { return num(x, 1); };
    aS = slider(C, { label: 'Lower limit a', min: K0.xr[0], max: K0.xr[1], step: 0.5, value: st.a, fmt: f1, onInput: function (v) { st.a = v; if (st.b <= v) { st.b = Math.min(v + 0.5, CURVES5[st.curve].xr[1]); bS.set(st.b); if (st.b <= v) { st.a = st.b - 0.5; aS.set(st.a); } } update(); } });
    bS = slider(C, { label: 'Upper limit b', min: K0.xr[0], max: K0.xr[1], step: 0.5, value: st.b, fmt: f1, onInput: function (v) { st.b = v; if (st.a >= v) { st.a = Math.max(v - 0.5, CURVES5[st.curve].xr[0]); aS.set(st.a); if (st.a >= v) { st.b = st.a + 0.5; bS.set(st.b); } } update(); } });
    slider(C, { label: 'n (number of rectangles)', min: 1, max: 100, step: 1, value: st.n, fmt: function (x) { return num(x, 0); }, onInput: function (v) { st.n = v; update(); } });
    select(C, 'Height of each rectangle taken at', [['left', 'left end'], ['right', 'right end'], ['mid', 'midpoint']], st.method, function (v) { st.method = v; update(); });
    C.insertAdjacentHTML('beforeend', key([['above the axis (+)', T.accent], ['below the axis (' + MINUS + ')', T.pen], ['limits', T.amber]]));
    function update() {
      var K = CURVES5[st.curve], F = antider(K.c), a = st.a, b = st.b, dx = (b - a) / st.n;
      var sum = 0, pos = 0, neg = 0;
      for (var i = 0; i < st.n; i++) { var v = pEval(K.c, sample(i, dx)) * dx; sum += v; if (v >= 0) pos += v; else neg += v; }
      var Fa = pEval(F, a), Fb = pEval(F, b), I = Fb - Fa;
      var cuts = [a].concat(pRoots(K.c).filter(function (r) { return r > a + 1e-12 && r < b - 1e-12; }), [b]);
      var P = 0, N = 0, rows = [];
      for (var j = 0; j < cuts.length - 1; j++) {
        var piece = pEval(F, cuts[j + 1]) - pEval(F, cuts[j]);
        if (piece >= 0) P += piece; else N -= piece;
        rows.push([num(cuts[j], 3) + ' to ' + num(cuts[j + 1], 3), fracDec(piece), piece >= 0 ? 'above' : 'below']);
      }
      var html = work([
        head('∫ from ' + num(a, 1) + ' to ' + num(b, 1) + ' of (' + K.name + ') dx'),
        '= [' + K.F + '] from ' + num(a, 1) + ' to ' + num(b, 1) + why('raise each power by 1, divide by the new power'),
        '= F(' + num(b, 1) + ') ' + MINUS + ' F(' + num(a, 1) + ') = ' + fracDec(Fb) + ' ' + MINUS + ' ' + pn(Fa) + ' = ' + fracDec(I)
      ]);
      html += kv([
        ['Rectangle sum (n = ' + st.n + ', width ' + num(dx, 4) + ')', num(sum, 6)],
        ['Exact integral (signed)', num(I, 6)],
        ['Rectangle sum ' + MINUS + ' exact', sig(sum - I, 4)],
        ['Rectangles above the axis', num(pos, 6)],
        ['Rectangles below the axis', num(neg, 6)]
      ]);
      html += table(['interval', '∫ f(x) dx', 'region'], rows);
      html += kv([['Signed integral (above ' + MINUS + ' below)', fracDec(P - N)], ['Total area between curve and x-axis', fracDec(P + N)]]);
      if (N > 0 && P > 0) html += verdict('mid', 'Part of the region is below the axis: the integral counts it as negative. For the area, integrate each piece separately and add the sizes.');
      html += warn('The integral is defined as the limit of these sums as n → ∞. The fundamental theorem of calculus (Newton, Leibniz, 1660s–80s) is what lets you get that limit from F(b) ' + MINUS + ' F(a).');
      S.out.innerHTML = html;
      S.say('Rectangle sum ' + num(sum, 4) + ', exact ' + num(I, 4));
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 6 — stationary
     ===================================================================== */
  var PRESETS6 = {
    a: { name: 'x³ ' + MINUS + ' 3x', c: [0, -3, 0, 1, 0] },
    b: { name: 'x³ ' + MINUS + ' 6x² + 9x + 1', c: [1, 9, -6, 1, 0] },
    c: { name: MINUS + 'x³ + 3x² + 2', c: [2, 0, 3, -1, 0] },
    d: { name: 'x⁴ ' + MINUS + ' 2x²', c: [0, 0, -2, 0, 1] },
    e: { name: 'x³ (f″ = 0 at the stationary point)', c: [0, 0, 0, 1, 0] },
    f: { name: 'x⁴ (f″ = 0, yet a minimum)', c: [0, 0, 0, 0, 1] },
    g: { name: 'x⁴ ' + MINUS + ' 4x³ (one inflection, one minimum)', c: [0, 0, 0, -4, 1] }
  };
  function classify(c, r, all) {
    var d1 = pDer(c), d2 = pDer(d1), f2 = pEval(d2, r);
    var scale = Math.max(1, Math.abs(r) * Math.abs(r));
    if (Math.abs(f2) > 1e-9 * scale) return { f2: f2, type: f2 > 0 ? 'minimum' : 'maximum', how: f2 > 0 ? 'f″ > 0' : 'f″ < 0' };
    var i = all.indexOf(r), dl = i > 0 ? (r - all[i - 1]) / 2 : 0.5, dr = i < all.length - 1 ? (all[i + 1] - r) / 2 : 0.5;
    var L = pEval(d1, r - Math.min(dl, 0.5)), R = pEval(d1, r + Math.min(dr, 0.5));
    var t = L < 0 && R > 0 ? 'minimum' : L > 0 && R < 0 ? 'maximum' : 'stationary point of inflection';
    return { f2: 0, type: t, how: 'f″ = 0, so test the sign of f′ either side: ' + (L > 0 ? '+' : MINUS) + ' then ' + (R > 0 ? '+' : MINUS) };
  }
  function mountStationary(el, opts) {
    var S = new Shell(el, 'stationary', 'Stationary points and their nature');
    var st = merge({ c: PRESETS6.b.c.slice(), x: 0 }, opts);
    var p = S.plot({ aspect: 0.75, minH: 340, maxH: 540, label: 'Curve with the sign of its gradient shown underneath' });
    function frame() {
      var c = st.c, sp = pRoots(pDer(c)), x0, x1;
      if (sp.length) { x0 = Math.min.apply(null, sp) - 2.5; x1 = Math.max.apply(null, sp) + 2.5; if (x1 - x0 < 6) { var m = (x0 + x1) / 2; x0 = m - 3; x1 = m + 3; } }
      else { x0 = -4; x1 = 4; }
      var ys = sp.map(function (r) { return pEval(c, r); }), y0, y1;
      if (ys.length) { y0 = Math.min.apply(null, ys); y1 = Math.max.apply(null, ys); var pad = Math.max(2.5, 0.7 * (y1 - y0)); y0 -= pad; y1 += pad; }
      else { var v0 = pEval(c, x0), v1 = pEval(c, x1); y0 = Math.max(Math.min(v0, v1), -20); y1 = Math.min(Math.max(v0, v1), 20); if (y1 - y0 < 4) { y0 -= 2; y1 += 2; } }
      return { sp: sp, x0: x0, x1: x1, y0: y0, y1: y1 };
    }
    p.o.draw = function (P, ctx) {
      var Fm = frame(), c = st.c, d1 = pDer(c);
      var stripH = 64, gb = P.h - stripH - 14;
      P.view(Fm.x0, Fm.x1, Fm.y0, Fm.y1, false, P.box(PAD, PAD, P.w - PAD, gb));
      P.axes({ xlabel: 'x', ylabel: 'y', xpx: 40 });
      var x = clamp(st.x, Fm.x0, Fm.x1), y = pEval(c, x), g = pEval(d1, x);
      P.fn(function (t) { return y + g * (t - x); }, { color: T.amber, width: 1.75, dash: [6, 5] });
      P.fn(function (t) { return pEval(c, t); }, { color: T.ink, width: 2.75 });
      Fm.sp.forEach(function (r) {
        var cl = classify(c, r, Fm.sp), col = cl.type === 'minimum' ? T.tick : cl.type === 'maximum' ? T.pen : T.amber;
        P.vline(r, { color: col, width: 1, dash: [3, 4], alpha: 0.7 });
        P.dot(r, pEval(c, r), { color: col, r: 6 });
        P.label(cl.type === 'stationary point of inflection' ? 'inflection' : cl.type, r, pEval(c, r), { dy: cl.type === 'minimum' ? 18 : -9, base: cl.type === 'minimum' ? 'top' : 'bottom', align: 'center', color: col, bold: true, keepIn: true });
      });
      P.dot(x, y, { color: T.amber, r: 5 });
      /* sign line of f'(x) */
      var top = gb + 14, mid = top + 30;
      ctx.save();
      ctx.fillStyle = T.muted; ctx.font = '12px ' + T.mono; ctx.textBaseline = 'top'; ctx.textAlign = 'left';
      ctx.fillText('sign of f′(x)', PAD + 2, top - 2);
      ctx.strokeStyle = T.ink; ctx.lineWidth = 1.25; ctx.globalAlpha = 0.8;
      ctx.beginPath(); ctx.moveTo(PAD, mid + 0.5); ctx.lineTo(P.w - PAD, mid + 0.5); ctx.stroke();
      ctx.globalAlpha = 1;
      var cuts = [Fm.x0].concat(Fm.sp, [Fm.x1]);
      for (var i = 0; i < cuts.length - 1; i++) {
        var mx = (cuts[i] + cuts[i + 1]) / 2, sgn = pEval(d1, mx), px = (P.X(cuts[i]) + P.X(cuts[i + 1])) / 2;
        var col = sgn > 0 ? T.tick : sgn < 0 ? T.pen : T.muted;
        ctx.fillStyle = col; ctx.strokeStyle = col; ctx.font = '600 16px ' + T.mono; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
        ctx.fillText(sgn > 0 ? '+' : sgn < 0 ? MINUS : '0', px, mid - 3);
        ctx.lineWidth = 2; ctx.beginPath();
        var dy = sgn > 0 ? -7 : sgn < 0 ? 7 : 0;
        ctx.moveTo(px - 12, mid + 15 - dy); ctx.lineTo(px + 12, mid + 15 + dy); ctx.stroke();
      }
      Fm.sp.forEach(function (r) {
        var px = P.X(r);
        ctx.fillStyle = T.ink; ctx.beginPath(); ctx.arc(px, mid + 0.5, 4, 0, 2 * Math.PI); ctx.fill();
        ctx.font = '11px ' + T.mono; ctx.textAlign = 'center'; ctx.textBaseline = 'top'; ctx.fillStyle = T.muted;
        ctx.fillText('0', px, mid + 6);
      });
      var cx = P.X(x); ctx.strokeStyle = T.amber; ctx.lineWidth = 1.5; ctx.setLineDash([3, 3]);
      ctx.beginPath(); ctx.moveTo(cx, top + 14); ctx.lineTo(cx, mid + 26); ctx.stroke();
      ctx.restore();
    };
    var C = S.controls, coefS = [];
    select(C, 'Preset curve', [['', 'choose a preset…']].concat(Object.keys(PRESETS6).map(function (k) { return [k, PRESETS6[k].name]; })), '', function (v) {
      if (!PRESETS6[v]) return; st.c = PRESETS6[v].c.slice(); coefS.forEach(function (s, i) { s.set(st.c[4 - i]); }); st.x = 0; xS.set(0); update();
    });
    var g = group(C, 'Coefficients of f(x) = px⁴ + qx³ + rx² + sx + t');
    ['p (x⁴)', 'q (x³)', 'r (x²)', 's (x)', 't (constant)'].forEach(function (lab, i) {
      var idx = 4 - i;
      coefS.push(slider(g, { label: lab, min: idx === 0 ? -10 : -9, max: idx === 0 ? 10 : 9, step: idx >= 3 ? 0.5 : 1, value: st.c[idx], fmt: function (x) { return num(x, 1); }, onInput: function (v) { st.c[idx] = v; update(); } }));
    });
    var xS = slider(C, { label: 'x (amber point and its tangent)', min: -6, max: 8, step: 0.05, value: st.x, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.x = v; update(); } });
    function update() {
      var c = st.c, d1 = pDer(c), d2 = pDer(d1), sp = pRoots(d1);
      var deg = pTrim(c).length - 1;
      var lines = [head('f(x) = ' + polyStr(c)), 'f′(x) = ' + polyStr(d1) + why('differentiate each term: nxⁿ⁻¹'), 'f″(x) = ' + polyStr(d2)];
      lines.push(sp.length ? 'f′(x) = 0 at x = ' + sp.map(function (r) { return fracDec(r); }).join(', ') : 'f′(x) = 0 has no real solutions: no stationary points');
      var rows = sp.map(function (r) {
        var cl = classify(c, r, sp);
        return [fracDec(r), num(pEval(c, r), 4), num(cl.f2, 4), cl.type];
      });
      var html = work(lines);
      if (deg <= 1) html += note('f is linear or constant: its gradient never changes sign, so there is nothing to classify.');
      if (sp.length) html += table(['x', 'f(x)', 'f″(x)', 'nature'], rows);
      sp.forEach(function (r) { var cl = classify(c, r, sp); if (cl.f2 === 0) html += verdict('mid', 'At x = ' + fracDec(r) + ': ' + cl.how + ' → ' + cl.type + '.'); });
      var x = st.x;
      html += kv([['At x = ' + num(x, 2) + ': f′(x)', num(pEval(d1, x), 4) + (pEval(d1, x) > 0 ? ' (increasing)' : pEval(d1, x) < 0 ? ' (decreasing)' : ' (stationary)')], ['f″(x)', num(pEval(d2, x), 4)]]);
      html += warn('f″ = 0 does not mean "point of inflection": x⁴ has f″(0) = 0 and a minimum at 0. When f″ = 0 the second-derivative test gives no answer, and you check the sign of f′ on each side.');
      S.out.innerHTML = html;
      S.say(sp.length ? sp.length + ' stationary point' + (sp.length > 1 ? 's' : '') : 'no stationary points');
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 7 — exp-log
     ===================================================================== */
  function mountExpLog(el, opts) {
    var S = new Shell(el, 'exp-log', 'Exponential data and its logarithmic straight line', { stage: 'two' });
    var st = merge({ mode: 'exp', A: 5, k: 0.3, n: -0.5, sigma: 0.08, N: 8, seed: 7 }, opts);
    var data = [], fit = {};
    function build() {
      var r = rng(st.seed);
      data = [];
      for (var i = 0; i < st.N; i++) {
        var x = st.mode === 'exp' ? i : i + 1;
        var yTrue = st.mode === 'exp' ? st.A * Math.exp(st.k * x) : st.A * Math.pow(x, st.n);
        var y = yTrue * Math.exp(st.sigma * normal(r));
        data.push({ x: x, y: y, X: st.mode === 'exp' ? x : Math.log(x), Y: Math.log(y) });
      }
      var n = data.length, mx = 0, my = 0;
      data.forEach(function (d) { mx += d.X; my += d.Y; }); mx /= n; my /= n;
      var sxx = 0, sxy = 0;
      data.forEach(function (d) { sxx += (d.X - mx) * (d.X - mx); sxy += (d.X - mx) * (d.Y - my); });
      fit = { m: sxy / sxx, c: my - (sxy / sxx) * mx };
    }
    var p1 = S.plot({ aspect: 0.75, minH: 240, maxH: 380, label: 'Data y against x with the fitted curve' });
    var p2 = S.plot({ aspect: 0.75, minH: 240, maxH: 380, label: 'ln y against x (or ln x) with the line of best fit' });
    p1.o.draw = function (P) {
      var xm = data[data.length - 1].x, ymax = 0;
      data.forEach(function (d) { ymax = Math.max(ymax, d.y); });
      P.view(-0.5, xm + 0.6, -ymax * 0.05, ymax * 1.12);
      P.axes({ xstep: 1, xlabel: 'x', ylabel: 'y', xpx: 28 });
      var Ah = Math.exp(fit.c), kh = fit.m;
      P.fn(st.mode === 'exp' ? function (x) { return Ah * Math.exp(kh * x); } : function (x) { return x > 0 ? Ah * Math.pow(x, kh) : NaN; }, { color: T.accent, width: 2.5 });
      data.forEach(function (d) { P.dot(d.x, d.y, { color: T.pen, r: 4.5 }); });
      P.label(st.mode === 'exp' ? 'y = Aeᵏˣ' : 'y = Axⁿ', 0, 0, { px: true, dx: P.X(0) + 24, dy: P.v.box.t + 16, serif: true, size: 14, color: T.ink });
    };
    p2.o.draw = function (P) {
      var X0 = Math.min(0, data[0].X), X1 = data[data.length - 1].X, Ys = data.map(function (d) { return d.Y; });
      var y0 = Math.min(0, Math.min.apply(null, Ys), fit.c), y1 = Math.max(0, Math.max.apply(null, Ys), fit.c), pad = (y1 - y0) * 0.12 + 0.1;
      P.view(X0 - (X1 - X0) * 0.08, X1 + (X1 - X0) * 0.08, y0 - pad, y1 + pad);
      P.axes({ xlabel: st.mode === 'exp' ? 'x' : 'ln x', ylabel: 'ln y', xpx: 40 });
      P.fn(function (X) { return fit.c + fit.m * X; }, { color: T.accent, width: 2.5 });
      data.forEach(function (d) { P.dot(d.X, d.Y, { color: T.pen, r: 4.5 }); });
      P.dot(0, fit.c, { color: T.tick, r: 6 });
      P.label('intercept ' + num(fit.c, 3), 0, fit.c, { dx: 10, dy: fit.m >= 0 ? 8 : -8, base: fit.m >= 0 ? 'top' : 'bottom', color: T.tick, keepIn: true });
    };
    var C = S.controls, kS;
    select(C, 'Model', [['exp', 'y = A e^(kx): plot ln y against x'], ['pow', 'y = A xⁿ: plot ln y against ln x']], st.mode, function (v) {
      st.mode = v;
      kS.configure(v === 'exp' ? { label: 'k', min: -1, max: 1, step: 0.05, value: st.k } : { min: -2, max: 3, step: 0.1, value: st.n });
      kS.row.querySelector('label').textContent = v === 'exp' ? 'true k (growth rate)' : 'true n (power)';
      update();
    });
    slider(C, { label: 'true A', min: 0.5, max: 20, step: 0.5, value: st.A, fmt: function (x) { return num(x, 1); }, onInput: function (v) { st.A = v; update(); } });
    kS = slider(C, { label: 'true k (growth rate)', min: -1, max: 1, step: 0.05, value: st.k, fmt: function (x) { return num(x, 2); }, onInput: function (v) { if (st.mode === 'exp') st.k = v; else st.n = v; update(); } });
    slider(C, { label: 'noise (sd of ln y about the true line)', min: 0, max: 0.4, step: 0.01, value: st.sigma, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.sigma = v; update(); } });
    slider(C, { label: 'number of points', min: 4, max: 15, step: 1, value: st.N, fmt: function (x) { return num(x, 0); }, onInput: function (v) { st.N = v; update(); } });
    var btns = h('div', 'sim-btns'); C.appendChild(btns);
    button(btns, 'New random data', function () { st.seed = (st.seed * 48271 + 11) % 2147483647; update(); });
    C.insertAdjacentHTML('beforeend', key([['data', T.pen], ['best fit', T.accent], ['intercept', T.tick]]));
    function update() {
      build();
      var e = st.mode === 'exp', tv = e ? st.k : st.n, Ah = Math.exp(fit.c);
      var html = work(e ? [
        head('y = A e^(kx)  ⇒  ln y = ln A + kx'),
        'Take ln of both sides; ln(ab) = ln a + ln b and ln e^(kx) = kx.',
        'So ln y against x is a straight line: gradient k, intercept ln A.'
      ] : [
        head('y = A xⁿ  ⇒  ln y = ln A + n ln x'),
        'Take ln of both sides; ln(xⁿ) = n ln x.',
        'So ln y against ln x is a straight line: gradient n, intercept ln A.'
      ]);
      html += kv([
        ['Gradient of best-fit line = ' + (e ? 'k' : 'n'), num(fit.m, 4)],
        ['Intercept = ln A', num(fit.c, 4)],
        ['A = e^intercept', num(Ah, 4)],
        ['Fitted model', e ? 'y = ' + num(Ah, 3) + 'e^(' + num(fit.m, 3) + 'x)' : 'y = ' + num(Ah, 3) + 'x^' + num(fit.m, 3)],
        ['True values used to make the data', (e ? 'k' : 'n') + ' = ' + num(tv, 2) + ', A = ' + num(st.A, 2) + ', ln A = ' + num(Math.log(st.A), 4)]
      ]);
      html += table(e ? ['x', 'y', 'ln y'] : ['x', 'ln x', 'y', 'ln y'], data.map(function (d) {
        return e ? [num(d.x, 0), fix(d.y, 4), fix(d.Y, 5)] : [num(d.x, 0), fix(d.X, 5), fix(d.y, 4), fix(d.Y, 5)];
      }));
      html += note('Line of best fit here = least squares on (' + (e ? 'x' : 'ln x') + ', ln y). In the exam you usually read two points off a given line instead; gradient = rise/run, then A = e^(intercept).');
      html += warn('Noise is multiplicative here (a percentage error), which is what makes ln y scatter evenly about a line. With additive noise the log plot would fan out at small y.');
      S.out.innerHTML = html;
      S.say('gradient ' + num(fit.m, 3) + ', intercept ' + num(fit.c, 3));
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 8 — unit-circle
     ===================================================================== */
  var TRIG = {
    sin: function (u) { return Math.sin(u * DEG); },
    cos: function (u) { return Math.cos(u * DEG); },
    tan: function (u) { var r = ((u % 180) + 180) % 180; return Math.abs(r - 90) < 1e-9 ? NaN : Math.tan(u * DEG); }
  };
  var INTERVALS = { a: [0, 360, true, '0° ≤ θ < 360°'], b: [-180, 180, false, MINUS + '180° ≤ θ ≤ 180°'], c: [0, 720, false, '0° ≤ θ ≤ 720°'], d: [-360, 360, false, MINUS + '360° ≤ θ ≤ 360°'], e: [0, 180, false, '0° ≤ θ ≤ 180°'] };
  function trigSolve(fn, k, m, iv) {
    var lo = iv[0] * m, hi = iv[1] * m, halfOpen = iv[2], base = [], period = fn === 'tan' ? 180 : 360, alpha;
    if (fn !== 'tan' && Math.abs(k) > 1) return { alpha: NaN, us: [], second: null };
    if (fn === 'sin') { alpha = Math.asin(k) / DEG; base = [alpha, 180 - alpha]; }
    else if (fn === 'cos') { alpha = Math.acos(k) / DEG; base = [alpha, -alpha]; }
    else { alpha = Math.atan(k) / DEG; base = [alpha]; }
    var us = [];
    base.forEach(function (b0) {
      for (var n = Math.floor((lo - b0) / period) - 1; n <= Math.ceil((hi - b0) / period) + 1; n++) {
        var u = b0 + n * period;
        if (u >= lo - 1e-9 && (halfOpen ? u < hi - 1e-9 : u <= hi + 1e-9)) us.push(u);
      }
    });
    us.sort(function (a, b) { return a - b; });
    us = us.filter(function (u, i) { return i === 0 || Math.abs(u - us[i - 1]) > 1e-7; });
    return { alpha: alpha, us: us, second: base[1] };
  }
  function mountUnitCircle(el, opts) {
    var S = new Shell(el, 'unit-circle', 'Unit circle, trig graphs and solving trig equations', { stage: 'circ' });
    var st = merge({ theta: 30, fn: 'sin', k: 0.5, m: 1, iv: 'a' }, opts);
    var pc = S.plot({ aspect: 1, minH: 240, maxH: 380, label: 'Unit circle with the angle and the solutions marked' });
    var pg = S.plot({ aspect: 0.62, minH: 240, maxH: 380, label: 'Graph of the trig function with the line y = k' });
    function u() { return st.m * st.theta; }
    pc.o.draw = function (P, c) {
      P.view(-1.45, 1.45, -1.45, 1.45, true);
      P.axes({ xstep: 1, ystep: 1, xgrid: 0.5, ygrid: 0.5 });
      var R = P.X(1) - P.X(0), ang = u(), cx = Math.cos(ang * DEG), sy = Math.sin(ang * DEG);
      c.save(); P.style({ color: T.ink, width: 1.75 }); c.beginPath(); c.arc(P.X(0), P.Y(0), R, 0, 2 * Math.PI); c.stroke(); c.restore();
      var sol = trigSolve(st.fn, st.k, st.m, INTERVALS[st.iv]), k = st.k;
      if (st.fn === 'sin' && Math.abs(k) <= 1) { P.hline(k, { color: T.amber, width: 1.5, dash: [6, 4] }); var w = Math.sqrt(1 - k * k); P.dot(w, k, { color: T.amber, r: 5 }); P.dot(-w, k, { color: T.amber, r: 5 }); P.vline(0, { color: T.amber, width: 1, dash: [2, 4], alpha: 0.7 }); }
      if (st.fn === 'cos' && Math.abs(k) <= 1) { P.vline(k, { color: T.amber, width: 1.5, dash: [6, 4] }); var w2 = Math.sqrt(1 - k * k); P.dot(k, w2, { color: T.amber, r: 5 }); P.dot(k, -w2, { color: T.amber, r: 5 }); P.hline(0, { color: T.amber, width: 1, dash: [2, 4], alpha: 0.7 }); }
      if (st.fn === 'tan') { var q = 1 / Math.sqrt(1 + k * k); P.seg(-2 * q, -2 * k * q, 2 * q, 2 * k * q, { color: T.amber, width: 1.5, dash: [6, 4] }); P.dot(q, k * q, { color: T.amber, r: 5 }); P.dot(-q, -k * q, { color: T.amber, r: 5 }); }
      /* angle arc */
      c.save(); P.style({ color: T.ink, width: 1.25, alpha: 0.7 }); c.beginPath();
      var a1 = ang * DEG, steps = Math.max(8, Math.abs(ang) / 4);
      for (var i = 0; i <= steps; i++) { var t = a1 * i / steps, rr = 0.22 + 0.04 * Math.abs(t) / (2 * Math.PI); var X = P.X(rr * Math.cos(t)), Y = P.Y(rr * Math.sin(t)); if (i) c.lineTo(X, Y); else c.moveTo(X, Y); }
      c.stroke(); c.restore();
      P.seg(0, 0, cx, sy, { color: T.ink, width: 2 });
      P.seg(0, 0, cx, 0, { color: T.accent, width: 4 });
      P.seg(cx, 0, cx, sy, { color: T.pen, width: 4 });
      var tn = TRIG.tan(ang);
      if (isFinite(tn) && Math.abs(tn) < 1.4) { P.seg(1, 0, 1, tn, { color: T.teal, width: 3 }); P.seg(0, 0, 1, tn, { color: T.teal, width: 1, dash: [3, 3] }); }
      P.ring(cx, sy, T.ink);
      P.label((st.m > 1 ? st.m + 'θ' : 'θ') + ' = ' + num(ang, 1) + '°', 0, 0, { px: true, dx: P.v.box.l + 4, dy: P.v.box.t + 16, color: T.ink, size: 12 });
    };
    pc.handle({ get: function () { return [Math.cos(u() * DEG), Math.sin(u() * DEG)]; }, set: function (x, y) {
      var a = Math.atan2(y, x) / DEG; if (a < 0) a += 360;
      var cur = u(), turns = Math.round((cur - a) / 360); a += turns * 360;
      st.theta = clamp(Math.round(a / st.m), -360, 720); thS.set(st.theta); update();
    } });
    pg.o.draw = function (P) {
      var iv = INTERVALS[st.iv], lo = iv[0], hi = iv[1], span = hi - lo, k = st.k, f = TRIG[st.fn], m = st.m;
      var yr = st.fn === 'tan' ? 6 : 1.5;
      P.view(lo - span * 0.06, hi + span * 0.06, -yr, yr);
      var step = span <= 180 ? 30 : span <= 360 ? 90 : 180;
      P.axes({ xstep: step, xgrid: step / 2, ystep: st.fn === 'tan' ? 2 : 0.5, xlabel: 'θ°', ylabel: 'y', xpx: 40 });
      P.poly([[P.v.x0, -yr], [lo, -yr], [lo, yr], [P.v.x0, yr]], T.muted, 0.12);
      P.poly([[hi, -yr], [P.v.x1, -yr], [P.v.x1, yr], [hi, yr]], T.muted, 0.12);
      var per = st.fn === 'tan' ? 180 : 360, sym = st.fn === 'sin' ? 90 : st.fn === 'cos' ? 0 : 90;
      for (var n = Math.floor((lo * m - 720) / 180); n <= Math.ceil((hi * m + 720) / 180); n++) {
        var th = (sym + 180 * n) / m;
        if (th < P.v.x0 || th > P.v.x1) continue;
        P.vline(th, st.fn === 'tan' ? { color: T.pen, width: 1, dash: [6, 5], alpha: 0.6 } : { color: T.teal, width: 1, dash: [2, 4], alpha: 0.9 });
      }
      P.fn(function (t) { return f(m * t); }, { color: T.ink, width: 2.5 });
      P.hline(k, { color: T.amber, width: 1.75, dash: [7, 4] });
      var sol = trigSolve(st.fn, k, m, iv);
      sol.us.forEach(function (uu, i) {
        var th = uu / m;
        P.seg(th, 0, th, k, { color: T.amber, width: 1, dash: [2, 3] });
        P.dot(th, k, { color: T.amber, r: 5 });
        P.label(num(th, 1), th, k, { align: 'center', dy: (i % 2 ? 16 : -8) * (k >= 0 ? 1 : -1), base: 'middle', color: T.amber, bold: true, size: 11, keepIn: true });
      });
      var y = f(u());
      P.vline(st.theta, { color: T.accent, width: 1.25, alpha: 0.7 });
      if (isFinite(y)) P.dot(st.theta, y, { color: T.accent, r: 5 });
    };
    var C = S.controls, kS;
    var thS = slider(C, { label: 'θ (degrees)', min: -360, max: 720, step: 1, value: st.theta, fmt: function (x) { return num(x, 0) + '°'; }, onInput: function (v) { st.theta = v; update(); } });
    var g = group(C, 'Solve f(mθ) = k');
    select(g, 'Function', [['sin', 'sin'], ['cos', 'cos'], ['tan', 'tan']], st.fn, function (v) {
      st.fn = v; if (v === 'tan') kS.configure({ min: -5, max: 5, step: 0.05 }); else { st.k = clamp(st.k, -1, 1); kS.configure({ min: -1, max: 1, step: 0.01, value: st.k }); }
      update();
    });
    kS = slider(g, { label: 'k (right-hand side)', min: -1, max: 1, step: 0.01, value: st.k, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.k = v; update(); } });
    select(g, 'Multiple angle m', [['1', 'm = 1: solve f(θ) = k'], ['2', 'm = 2: solve f(2θ) = k'], ['3', 'm = 3: solve f(3θ) = k']], String(st.m), function (v) { st.m = +v; update(); });
    select(g, 'Interval for θ', Object.keys(INTERVALS).map(function (k) { return [k, INTERVALS[k][3]]; }), st.iv, function (v) { st.iv = v; update(); });
    C.insertAdjacentHTML('beforeend', key([['cos', T.accent], ['sin', T.pen], ['tan', T.teal], ['solutions', T.amber]]));
    function update() {
      var iv = INTERVALS[st.iv], m = st.m, fn = st.fn, k = st.k, sol = trigSolve(fn, k, m, iv), ang = u();
      var s = Math.sin(ang * DEG), c = Math.cos(ang * DEG), t = TRIG.tan(ang);
      var html = kv([
        ['sin ' + (m > 1 ? m + 'θ' : 'θ'), num(s, 4)], ['cos ' + (m > 1 ? m + 'θ' : 'θ'), num(c, 4)],
        ['tan ' + (m > 1 ? m + 'θ' : 'θ'), isFinite(t) ? num(t, 4) : 'undefined (cos = 0)'],
        ['sin² + cos²', num(s * s + c * c, 6)]
      ]);
      var uv = m > 1 ? 'u' : 'θ', ulo = iv[0] * m, uhi = iv[1] * m;
      var lines = [head('Solve ' + fn + ' ' + (m > 1 ? m + 'θ' : 'θ') + ' = ' + num(k, 2) + ' for ' + iv[3])];
      if (m > 1) lines.push('Let u = ' + m + 'θ. Then ' + num(ulo, 0) + '° ≤ u ' + (iv[2] ? '<' : '≤') + ' ' + num(uhi, 0) + '°' + why('multiply the interval by ' + m + ': it is ' + m + ' times as wide, so it holds ' + m + ' times as many solutions'));
      if (fn !== 'tan' && Math.abs(k) > 1) lines.push(fn + ' is never bigger than 1 in size: no solutions.');
      else {
        var al = sol.alpha;
        lines.push('Principal value: ' + uv + ' = ' + fn + '⁻¹(' + num(k, 2) + ') = ' + num(al, 2) + '°' + why('the calculator gives one value only'));
        if (fn === 'sin') lines.push('Symmetry of sin about 90°: ' + uv + ' = 180° ' + MINUS + ' ' + pn(al, 2) + '° = ' + num(180 - al, 2) + '°');
        if (fn === 'cos') lines.push('Symmetry of cos about 0°: ' + uv + ' = ' + num(-al, 2) + '°' + why('(same as 360° ' + MINUS + ' ' + num(al, 2) + '° = ' + num(360 - al, 2) + '°)'));
        lines.push('Add or subtract ' + (fn === 'tan' ? '180°' : '360°') + ' (the period) until you leave the interval.');
        lines.push(uv + ' = ' + (sol.us.length ? sol.us.map(function (x) { return num(x, 2); }).join(', ') : 'none in the interval'));
        if (m > 1) lines.push('θ = u/' + m + ' = ' + (sol.us.length ? sol.us.map(function (x) { return num(x / m, 2); }).join(', ') : 'none'));
      }
      html += work(lines);
      html += verdict(sol.us.length ? 'ok' : 'no', sol.us.length + ' solution' + (sol.us.length === 1 ? '' : 's') + ' in ' + iv[3]);
      html += note('Dotted teal lines are the lines of symmetry of the graph (sin: θ = 90° + 180°n; cos: θ = 180°n, divided by m). Red dashed lines for tan are asymptotes, where cos = 0.');
      html += warn('Degrees are a convention (360 parts per turn, from Babylonian astronomy). Beyond AS, calculus with trig needs radians, where the angle is arc length on the unit circle.');
      S.out.innerHTML = html;
      S.say(sol.us.length + ' solutions');
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 9 — binomial
     ===================================================================== */
  function binomPmf(n, p) {
    var out = [], q = 1 - p, c = 1;
    for (var r = 0; r <= n; r++) {
      out.push(c * Math.pow(p, r) * Math.pow(q, n - r));
      c = c * (n - r) / (r + 1);
    }
    return out;
  }
  function binomTest(pmf, alpha, tail) {
    var n = pmf.length - 1, cum = [], s = 0, i;
    for (i = 0; i <= n; i++) { s += pmf[i]; cum.push(s); }
    var up = []; s = 0;
    for (i = n; i >= 0; i--) { s += pmf[i]; up[i] = s; }
    var aL = tail === 'two' ? alpha / 2 : alpha, lowC = -1, upC = n + 1;
    if (tail === 'lower' || tail === 'two') for (i = 0; i <= n; i++) if (cum[i] <= aL + 1e-12) lowC = i; else break;
    if (tail === 'upper' || tail === 'two') for (i = n; i >= 0; i--) if (up[i] <= aL + 1e-12) upC = i; else break;
    var act = (lowC >= 0 ? cum[lowC] : 0) + (upC <= n ? up[upC] : 0);
    return { cum: cum, up: up, lowC: lowC, upC: upC, actual: act, aT: aL };
  }
  function mountBinomial(el, opts) {
    var S = new Shell(el, 'binomial', 'Binomial distribution and hypothesis test');
    var st = merge({ n: 20, p: 0.3, x: 3, mode: 'prob', tail: 'lower', level: 0.05 }, opts);
    var p = S.plot({ aspect: 0.55, minH: 240, maxH: 420, label: 'Bar chart of the binomial distribution' });
    p.o.draw = function (P) {
      var pmf = binomPmf(st.n, st.p), mx = Math.max.apply(null, pmf), T2 = binomTest(pmf, st.level, st.tail);
      P.view(-0.7, st.n + 0.7, 0, mx * 1.15, false, P.box(PAD + 34, PAD, P.w - PAD, P.h - PAD - 18));
      var xs = Math.max(1, nice(st.n * 34 / (P.w - 60)));
      P.axes({ xstep: xs, ypx: 40, xBelow: true, xlabel: 'x', ylabel: 'P(X = x)', yfmt: function (y) { return num(y, 3); }, xfmt: function (x) { return num(x, 0); } });
      var bw = Math.max(1, (P.X(1) - P.X(0)) * 0.78), c = P.ctx;
      for (var r = 0; r <= st.n; r++) {
        var inCR = st.mode === 'test' && (r <= T2.lowC || r >= T2.upC), col, al;
        if (st.mode === 'test') { col = inCR ? T.pen : T.accent; al = inCR ? 0.85 : 0.4; }
        else { col = T.accent; al = r <= st.x ? 0.85 : 0.3; }
        c.save(); c.globalAlpha = al; c.fillStyle = col;
        var top = P.Y(pmf[r]), base = P.Y(0);
        c.fillRect(P.X(r) - bw / 2, top, bw, base - top); c.restore();
        if (r === st.x) { c.save(); c.strokeStyle = T.ink; c.lineWidth = 2; c.strokeRect(P.X(r) - bw / 2 - 1.5, top - 1.5, bw + 3, base - top + 3); c.restore(); }
      }
      if (st.mode === 'test') P.label('critical region', 0, 0, { px: true, dx: P.v.box.r - 4, dy: P.v.box.t + 14, align: 'right', color: T.pen, bold: true });
    };
    var C = S.controls, xS;
    select(C, 'Mode', [['prob', 'Probabilities'], ['test', 'Hypothesis test on p']], st.mode, function (v) { st.mode = v; tg.style.display = v === 'test' ? '' : 'none'; update(); });
    slider(C, { label: 'n (number of trials)', min: 1, max: 50, step: 1, value: st.n, fmt: function (x) { return num(x, 0); }, onInput: function (v) { st.n = v; xS.configure({ max: v }); st.x = Math.min(st.x, v); xS.set(st.x); update(); } });
    slider(C, { label: 'p (probability of success; p₀ under H₀ in test mode)', min: 0.01, max: 0.99, step: 0.01, value: st.p, fmt: function (x) { return num(x, 2); }, onInput: function (v) { st.p = v; update(); } });
    xS = slider(C, { label: 'x (a value of X; the observed value in test mode)', min: 0, max: st.n, step: 1, value: st.x, fmt: function (x) { return num(x, 0); }, onInput: function (v) { st.x = v; update(); } });
    var tg = group(C, 'Test');
    select(tg, 'Alternative hypothesis H₁', [['lower', 'p < p₀ (one-tailed, lower)'], ['upper', 'p > p₀ (one-tailed, upper)'], ['two', 'p ≠ p₀ (two-tailed)']], st.tail, function (v) { st.tail = v; update(); });
    select(tg, 'Significance level', [['0.01', '1%'], ['0.025', '2.5%'], ['0.05', '5%'], ['0.1', '10%']], String(st.level), function (v) { st.level = +v; update(); });
    tg.style.display = st.mode === 'test' ? '' : 'none';
    function P4(v) { return num(v, 4); }
    function update() {
      var n = st.n, pp = st.p, x = st.x, pmf = binomPmf(n, pp), R = binomTest(pmf, st.level, st.tail);
      var cum = R.cum, up = R.up, html = '';
      if (st.mode === 'prob') {
        html += work([
          head('X ~ B(' + n + ', ' + num(pp, 2) + ')'),
          'P(X = r) = ⁿCᵣ pʳ (1 ' + MINUS + ' p)ⁿ⁻ʳ' + why('choose which r of the n trials succeed, times the probability of one such sequence'),
          'P(X = ' + x + ') = ' + supNum(n) + 'C' + subNum(x) + ' × ' + num(pp, 2) + supNum(x) + ' × ' + num(1 - pp, 2) + supNum(n - x) + ' = ' + binomC(n, x) + ' × ' + num(pp, 2) + supNum(x) + ' × ' + num(1 - pp, 2) + supNum(n - x) + ' = ' + P4(pmf[x])
        ]);
        html += kv([
          ['P(X = ' + x + ')', P4(pmf[x])],
          ['P(X ≤ ' + x + ')', P4(cum[x])],
          ['P(X < ' + x + ') = P(X ≤ ' + (x - 1) + ')', P4(x > 0 ? cum[x - 1] : 0)],
          ['P(X ≥ ' + x + ') = 1 ' + MINUS + ' P(X ≤ ' + (x - 1) + ')', P4(up[x])],
          ['P(X > ' + x + ') = 1 ' + MINUS + ' P(X ≤ ' + x + ')', P4(x < n ? up[x + 1] : 0)]
        ]);
        html += note('Shaded bars: P(X ≤ ' + x + '). For "at least", switch to 1 ' + MINUS + ' P(X ≤ x ' + MINUS + ' 1): the calculator’s cumulative function only adds from 0 upwards.');
        S.say('P(X ≤ ' + x + ') = ' + P4(cum[x]));
      } else {
        var L = st.level, pc = num(L * 100, 1) + '%', tail = st.tail, lines = [
          head('H₀: p = ' + num(pp, 2) + ',  H₁: p ' + (tail === 'lower' ? '<' : tail === 'upper' ? '>' : '≠') + ' ' + num(pp, 2)),
          'Under H₀, X ~ B(' + n + ', ' + num(pp, 2) + ')' + (tail === 'two' ? why('two-tailed: each tail gets ' + num(L * 50, 2) + '%') : '')
        ];
        if (tail !== 'upper') {
          if (R.lowC >= 0) lines.push('P(X ≤ ' + R.lowC + ') = ' + P4(cum[R.lowC]) + ' ≤ ' + num(R.aT, 4) + (R.lowC < n ? ', but P(X ≤ ' + (R.lowC + 1) + ') = ' + P4(cum[R.lowC + 1]) + ' > ' + num(R.aT, 4) : ''));
          else lines.push('P(X ≤ 0) = ' + P4(cum[0]) + ' > ' + num(R.aT, 4) + ': no lower tail is possible');
        }
        if (tail !== 'lower') {
          if (R.upC <= n) lines.push('P(X ≥ ' + R.upC + ') = ' + P4(up[R.upC]) + ' ≤ ' + num(R.aT, 4) + (R.upC > 0 ? ', but P(X ≥ ' + (R.upC - 1) + ') = ' + P4(up[R.upC - 1]) + ' > ' + num(R.aT, 4) : ''));
          else lines.push('P(X ≥ ' + n + ') = ' + P4(up[n]) + ' > ' + num(R.aT, 4) + ': no upper tail is possible');
        }
        var parts = [];
        if (R.lowC >= 0) parts.push('X ≤ ' + R.lowC);
        if (R.upC <= n) parts.push('X ≥ ' + R.upC);
        var cr = parts.length ? parts.join(' or ') : 'empty (H₀ can never be rejected)';
        lines.push('Critical region: ' + cr);
        html += work(lines);
        var inCR = x <= R.lowC || x >= R.upC;
        var pv = tail === 'lower' ? cum[x] : tail === 'upper' ? up[x] : (cum[x] <= up[x] ? cum[x] : up[x]);
        var pvLab = tail === 'lower' ? 'P(X ≤ ' + x + ')' : tail === 'upper' ? 'P(X ≥ ' + x + ')' : (cum[x] <= up[x] ? 'P(X ≤ ' + x + ')' : 'P(X ≥ ' + x + ')');
        html += kv([
          ['Actual significance level P(X in CR)', P4(R.actual)],
          ['Observed x', String(x)],
          [pvLab + (tail === 'two' ? ' (compare with ' + num(R.aT, 4) + ')' : ''), P4(pv)]
        ]);
        var dir = tail === 'lower' ? 'decreased' : tail === 'upper' ? 'increased' : 'changed';
        html += verdict(inCR ? 'ok' : 'no', inCR ? 'x = ' + x + ' is in the critical region: reject H₀. There is sufficient evidence at the ' + pc + ' level to suggest that p has ' + dir + '.'
          : 'x = ' + x + ' is not in the critical region: do not reject H₀. There is insufficient evidence at the ' + pc + ' level to suggest that p has ' + dir + '.');
        html += warn('The actual significance level is below ' + pc + ' because X is discrete: you cannot cut a tail at exactly ' + pc + '. OCR takes the critical region whose probability is as close as possible to the level without exceeding it. "Insufficient evidence" is not proof that H₀ is true.');
        S.say('critical region ' + cr);
      }
      S.out.innerHTML = html;
      S.redraw();
    }
    update();
    return S.api();
  }
  function binomC(n, r) { var c = 1; for (var i = 0; i < r; i++) c = c * (n - i) / (i + 1); return Math.round(c); }

  /* =====================================================================
     SIM 10 — vectors
     ===================================================================== */
  function mountVectors(el, opts) {
    var S = new Shell(el, 'vectors', 'Vectors: sum, difference, magnitude, direction and parallel test');
    var st = merge({ ax: 3, ay: 1, bx: 1, by: 3, show: 'sum' }, opts);
    var p = S.plot({ aspect: 0.75, minH: 330, maxH: 600, label: 'Vectors a and b drawn from the origin' });
    p.o.draw = function (P) {
      P.view(-10, 10, -10, 10, true);
      P.axes({ xstep: 2, ystep: 2, xgrid: 1, ygrid: 1, xlabel: 'x', ylabel: 'y' });
      var a = [st.ax, st.ay], b = [st.bx, st.by];
      if (st.show === 'sum') {
        P.arrow(a[0], a[1], a[0] + b[0], a[1] + b[1], { color: T.teal, width: 1.75, dash: [5, 4] });
        P.arrow(b[0], b[1], a[0] + b[0], a[1] + b[1], { color: T.accent, width: 1.75, dash: [5, 4] });
        P.arrow(0, 0, a[0] + b[0], a[1] + b[1], { color: T.ink, width: 3.25 });
        P.label('a + b', a[0] + b[0], a[1] + b[1], { dx: 8, dy: -6, color: T.ink, bold: true, keepIn: true });
      } else if (st.show === 'diff' || st.show === 'ab') {
        var d = st.show === 'diff' ? [a[0] - b[0], a[1] - b[1]] : [b[0] - a[0], b[1] - a[1]];
        var from = st.show === 'diff' ? b : a, to = st.show === 'diff' ? a : b;
        P.arrow(from[0], from[1], to[0], to[1], { color: T.pen, width: 3 });
        P.arrow(0, 0, d[0], d[1], { color: T.pen, width: 1.75, dash: [5, 4], alpha: 0.7 });
        P.label(st.show === 'diff' ? 'a ' + MINUS + ' b (from B to A)' : 'b ' + MINUS + ' a = AB', (from[0] + to[0]) / 2, (from[1] + to[1]) / 2, { dx: 8, dy: -4, color: T.pen, bold: true, keepIn: true });
      }
      P.arrow(0, 0, a[0], a[1], { color: T.accent, width: 3 });
      P.arrow(0, 0, b[0], b[1], { color: T.teal, width: 3 });
      P.ring(a[0], a[1], T.accent); P.ring(b[0], b[1], T.teal);
      P.label('A', a[0], a[1], { dx: 10, dy: 14, base: 'top', color: T.accent, bold: true, keepIn: true });
      P.label('B', b[0], b[1], { dx: 10, dy: 14, base: 'top', color: T.teal, bold: true, keepIn: true });
    };
    function setter(which) { return function (x, y) { var X = clamp(Math.round(x), -9, 9), Y = clamp(Math.round(y), -9, 9); st[which + 'x'] = X; st[which + 'y'] = Y; S2[which + 'x'].set(X); S2[which + 'y'].set(Y); update(); }; }
    p.handle({ get: function () { return [st.ax, st.ay]; }, set: setter('a') });
    p.handle({ get: function () { return [st.bx, st.by]; }, set: setter('b') });
    var C = S.controls, S2 = {}, f0 = function (x) { return num(x, 0); };
    var ga = group(C, 'a = OA'), gb = group(C, 'b = OB');
    [['ax', ga, 'a: x-component (i)'], ['ay', ga, 'a: y-component (j)'], ['bx', gb, 'b: x-component (i)'], ['by', gb, 'b: y-component (j)']].forEach(function (r) {
      S2[r[0]] = slider(r[1], { label: r[2], min: -9, max: 9, step: 1, value: st[r[0]], fmt: f0, onInput: function (v) { st[r[0]] = v; update(); } });
    });
    select(C, 'Show', [['sum', 'a + b (parallelogram)'], ['diff', 'a ' + MINUS + ' b'], ['ab', 'AB = b ' + MINUS + ' a'], ['none', 'a and b only']], st.show, function (v) { st.show = v; update(); });
    C.insertAdjacentHTML('beforeend', note('Drag the arrow heads (they snap to whole numbers) or use the sliders.'));
    function mag(x, y) { var n2 = x * x + y * y; return '√(' + pn(x, 0) + '² + ' + pn(y, 0) + '²) = √' + n2 + (surd(n2)[0] > 1 || surd(n2)[1] === 1 ? ' = ' + surdStr(n2) : '') + (surd(n2)[1] !== 1 ? ' ≈ ' + num(Math.sqrt(n2), 3) : ''); }
    function dir(x, y) { if (!x && !y) return 'none (zero vector)'; var a = Math.atan2(y, x) / DEG; if (a < 0) a += 360; return num(a, 1) + '°'; }
    function ij(x, y) { return (x ? (x === 1 ? '' : x === -1 ? MINUS : num(x, 0)) + 'i' : '') + (y ? (x ? (y > 0 ? ' + ' : ' ' + MINUS + ' ') + (Math.abs(y) === 1 ? '' : num(Math.abs(y), 0)) : (y === -1 ? MINUS : y === 1 ? '' : num(y, 0))) + 'j' : '') || '0'; }
    function update() {
      var ax = st.ax, ay = st.ay, bx = st.bx, by = st.by;
      var html = kv([
        ['a', '(' + ax + ', ' + ay + ') = ' + ij(ax, ay)], ['b', '(' + bx + ', ' + by + ') = ' + ij(bx, by)],
        ['a + b', '(' + (ax + bx) + ', ' + (ay + by) + ')'], ['a ' + MINUS + ' b', '(' + (ax - bx) + ', ' + (ay - by) + ')'],
        ['AB = b ' + MINUS + ' a', '(' + (bx - ax) + ', ' + (by - ay) + ')']
      ].map(function (r) { return [r[0], r[1].replace(/-/g, MINUS)]; }));
      html += work([
        head('Magnitude: Pythagoras on the components'),
        '|a| = ' + mag(ax, ay), '|b| = ' + mag(bx, by), '|a + b| = ' + mag(ax + bx, ay + by), '|AB| = ' + mag(bx - ax, by - ay),
        head('Direction: angle anticlockwise from i'),
        'a: tan⁻¹ with quadrant check → ' + dir(ax, ay) + ';  b: ' + dir(bx, by)
      ]);
      var det = ax * by - ay * bx, par, cls;
      if ((!ax && !ay) || (!bx && !by)) { par = 'One vector is zero: it is parallel to everything, so the test says nothing.'; cls = 'mid'; }
      else if (det === 0) {
        var lam = ratio(ax * bx + ay * by, ax * ax + ay * ay);
        par = 'b = ' + lam + ' a, so a and b are parallel. They share the point O, so O, A and B are collinear.'; cls = 'ok';
      } else { par = 'No single λ makes b = λa (x needs λ = ' + (ax ? ratio(bx, ax) : 'any') + ', y needs λ = ' + (ay ? ratio(by, ay) : 'any') + '). Not parallel.'; cls = 'no'; }
      html += work([head('Parallel test: is b = λa?'), 'aₓbᵧ ' + MINUS + ' aᵧbₓ = ' + pn(ax, 0) + '×' + pn(by, 0) + ' ' + MINUS + ' ' + pn(ay, 0) + '×' + pn(bx, 0) + ' = ' + num(det, 0) + why('(zero exactly when the components are in the same ratio)')]);
      html += verdict(cls, par);
      S.out.innerHTML = html;
      S.say(par);
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 11 — suvat-vt
     ===================================================================== */
  function stageList(st) {
    var list = st.multi ? [{ a: st.a1, d: st.d1 }, { a: st.a2, d: st.d2 }, { a: st.a3, d: st.d3 }] : [{ a: st.a, d: st.t }];
    var t = 0, v = st.multi ? st.u0 : st.u, out = [];
    list.forEach(function (s) {
      var v2 = v + s.a * s.d, disp = 0.5 * (v + v2) * s.d, dist;
      if (v * v2 < 0) { var tc = -v / s.a; dist = Math.abs(0.5 * v * tc) + Math.abs(0.5 * v2 * (s.d - tc)); } else dist = Math.abs(disp);
      out.push({ t0: t, t1: t + s.d, u: v, v: v2, a: s.a, d: s.d, s: disp, dist: dist });
      t += s.d; v = v2;
    });
    return out;
  }
  function mountSuvat(el, opts) {
    var S = new Shell(el, 'suvat-vt', 'Velocity–time graph with constant acceleration');
    var st = merge({ multi: false, u: 2, a: 1.5, t: 4, u0: 0, a1: 2, d1: 5, a2: 0, d2: 10, a3: -2.5, d3: 4 }, opts);
    var p = S.plot({ aspect: 0.6, label: 'Velocity–time graph; the area under it is the displacement' });
    p.o.draw = function (P) {
      var L = stageList(st), T1 = L[L.length - 1].t1, vs = [0];
      L.forEach(function (s) { vs.push(s.u, s.v); });
      var v0 = Math.min.apply(null, vs), v1 = Math.max.apply(null, vs), pad = Math.max(1, (v1 - v0) * 0.12);
      P.view(-T1 * 0.04, T1 * 1.06, v0 - pad, v1 + pad);
      P.axes({ xlabel: 't (s)', ylabel: 'v (m s⁻¹)', xpx: 64 });
      L.forEach(function (s) {
        var pieces = [[s.t0, s.u, s.t1, s.v]];
        if (s.u * s.v < 0) { var tc = s.t0 - s.u / s.a; pieces = [[s.t0, s.u, tc, 0], [tc, 0, s.t1, s.v]]; }
        pieces.forEach(function (q) {
          var pos = q[1] + q[3] >= 0, area = 0.5 * (q[1] + q[3]) * (q[2] - q[0]);
          P.poly([[q[0], 0], [q[0], q[1]], [q[2], q[3]], [q[2], 0]], pos ? T.accent : T.pen, 0.2);
          if (Math.abs(area) > 1e-9) P.label(num(area, 2), (q[0] + q[2]) / 2, (q[1] + q[3]) / 4, { align: 'center', base: 'middle', color: pos ? T.accent : T.pen, bold: true, keepIn: true });
        });
        P.seg(s.t0, s.u, s.t1, s.v, { color: T.ink, width: 2.75 });
        P.dot(s.t1, s.v, { color: T.ink, r: 3.5 });
      });
      P.dot(0, L[0].u, { color: T.ink, r: 3.5 });
    };
    var C = S.controls, single = h('div', 'sim-controls'), multi = h('div', 'sim-controls');
    select(C, 'Journey', [['1', 'One stage (the five suvat equations)'], ['3', 'Three stages (multi-stage journey)']], st.multi ? '3' : '1', function (v) { st.multi = v === '3'; single.style.display = st.multi ? 'none' : ''; multi.style.display = st.multi ? '' : 'none'; update(); });
    C.appendChild(single); C.appendChild(multi);
    var f2 = function (x) { return num(x, 2); };
    function sl(par, key, label, mn, mx, stp, unit) { slider(par, { label: label, min: mn, max: mx, step: stp, value: st[key], fmt: function (x) { return f2(x) + ' ' + unit; }, onInput: function (v) { st[key] = v; update(); } }); }
    sl(single, 'u', 'u (initial velocity)', -10, 20, 0.5, 'm s⁻¹');
    sl(single, 'a', 'a (acceleration)', -5, 5, 0.25, 'm s⁻²');
    sl(single, 't', 't (time)', 0.5, 12, 0.5, 's');
    sl(multi, 'u0', 'starting velocity', -10, 20, 0.5, 'm s⁻¹');
    [1, 2, 3].forEach(function (i) {
      var g = group(multi, 'Stage ' + i);
      sl(g, 'a' + i, 'acceleration', -5, 5, 0.25, 'm s⁻²');
      sl(g, 'd' + i, 'duration', 0.5, 20, 0.5, 's');
    });
    (st.multi ? single : multi).style.display = 'none';
    C.insertAdjacentHTML('beforeend', key([['area above axis (+)', T.accent], ['area below axis (' + MINUS + ')', T.pen]]));
    function update() {
      var L = stageList(st), html = '';
      if (!st.multi) {
        var u = st.u, a = st.a, t = st.t, v = u + a * t, s = u * t + 0.5 * a * t * t;
        html += work([
          head('u = ' + num(u, 2) + ', a = ' + num(a, 2) + ', t = ' + num(t, 2) + ' (SI units)'),
          'v = u + at = ' + pn(u, 2) + ' + ' + pn(a, 2) + ' × ' + pn(t, 2) + ' = ' + num(v, 4) + why('no s; gradient of the line is a'),
          's = ut + ½at² = ' + pn(u, 2) + '×' + pn(t, 2) + ' + ½×' + pn(a, 2) + '×' + pn(t, 2) + '² = ' + num(s, 4) + why('no v'),
          's = ½(u + v)t = ½(' + pn(u, 2) + ' + ' + pn(v, 4) + ')×' + pn(t, 2) + ' = ' + num(0.5 * (u + v) * t, 4) + why('no a; the trapezium area'),
          'v² = u² + 2as: ' + num(v * v, 4) + ' = ' + num(u * u, 4) + ' + 2×' + pn(a, 2) + '×' + pn(s, 4) + ' = ' + num(u * u + 2 * a * s, 4) + why('no t'),
          's = vt ' + MINUS + ' ½at² = ' + pn(v, 4) + '×' + pn(t, 2) + ' ' + MINUS + ' ½×' + pn(a, 2) + '×' + pn(t, 2) + '² = ' + num(v * t - 0.5 * a * t * t, 4) + why('no u')
        ]);
        html += kv([['Final velocity v', num(v, 4) + ' m s⁻¹'], ['Displacement s (signed area)', num(s, 4) + ' m'], ['Distance travelled', num(L[0].dist, 4) + ' m']]);
        if (u * v < 0) html += verdict('mid', 'The velocity changes sign at t = ' + num(-u / a, 4) + ' s: the particle turns round, so distance (' + num(L[0].dist, 4) + ' m) is more than |displacement| (' + num(Math.abs(s), 4) + ' m).');
        html += note('All five equations come from two facts: a is the gradient of the v–t line (so v = u + at), and displacement is the area under it (so s = ½(u + v)t). The other three are these two with one letter eliminated.');
        S.say('v = ' + num(v, 3) + ', s = ' + num(s, 3));
      } else {
        var tot = 0, dist = 0;
        html += table(['stage', 't (s)', 'u', 'v', 'a', 'disp. (m)', 'dist. (m)'], L.map(function (s, i) {
          tot += s.s; dist += s.dist;
          return [i + 1, num(s.t0, 1) + '–' + num(s.t1, 1), num(s.u, 2), num(s.v, 2), num(s.a, 2), num(s.s, 3), num(s.dist, 3)];
        }));
        html += work([head('Each stage is a trapezium: s = ½(u + v)t'), L.map(function (s) { return '½(' + pn(s.u, 2) + ' + ' + pn(s.v, 2) + ')×' + num(s.d, 2); }).join(' + ') + ' = ' + num(tot, 4) + ' m']);
        html += kv([['Total time', num(L[L.length - 1].t1, 2) + ' s'], ['Total displacement', num(tot, 4) + ' m'], ['Total distance', num(dist, 4) + ' m'], ['Average velocity', num(tot / L[L.length - 1].t1, 4) + ' m s⁻¹']]);
        S.say('displacement ' + num(tot, 3) + ' m');
      }
      html += warn('Constant acceleration is a model. Real accelerations change smoothly; at the corners of this graph the acceleration jumps instantly, which no real vehicle does.');
      S.out.innerHTML = html;
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 12 — kinematics-calculus
     ===================================================================== */
  function mountKinematics(el, opts) {
    var S = new Shell(el, 'kinematics-calculus', 'Displacement, velocity and acceleration by calculus');
    var st = merge({ p: 1, q: -6, r: 9, s0: 0, T: 5, t: 2 }, opts);
    function S3() { return [st.s0, st.r, st.q, st.p]; }
    function rest() {
      var v = pDer(S3());
      if (pTrim(v).length === 1) return [];
      return pRoots(v).filter(function (t) { return t > 1e-12 && t < st.T - 1e-12; });
    }
    var p = S.plot({ aspect: 0.95, minH: 440, maxH: 640, label: 'Graphs of s, v and a against t' });
    p.o.draw = function (P, c) {
      var sc = S3(), vc = pDer(sc), ac = pDer(vc), H = P.h - 2 * PAD, gap = 10, ph = (H - 2 * gap) / 3, R = rest();
      [[sc, 's (m)', T.accent], [vc, 'v (m s⁻¹)', T.pen], [ac, 'a (m s⁻²)', T.teal]].forEach(function (row, i) {
        var lo = 0, hi = 0;
        for (var k = 0; k <= 120; k++) { var y = pEval(row[0], st.T * k / 120); lo = Math.min(lo, y); hi = Math.max(hi, y); }
        if (hi - lo < 1) { hi += 0.5; lo -= 0.5; }
        var pad = (hi - lo) * 0.1, top = PAD + i * (ph + gap);
        P.view(-st.T * 0.03, st.T * 1.04, lo - pad, hi + pad, false, P.box(PAD, top, P.w - PAD, top + ph));
        c.save(); c.strokeStyle = T.rule; c.lineWidth = 1; c.strokeRect(PAD + 0.5, top + 0.5, P.w - 2 * PAD - 1, ph - 1); c.restore();
        P.axes({ xlabel: 't (s)', ylabel: row[1], ypx: 30, xpx: 52 });
        R.forEach(function (t) { P.vline(t, { color: T.pen, width: 1, dash: [4, 4], alpha: 0.8 }); });
        P.fn(function (t) { return pEval(row[0], t); }, { color: row[2], width: 2.5, from: 0, to: st.T });
        if (i === 0) R.forEach(function (t) { P.dot(t, pEval(sc, t), { color: T.pen, r: 5 }); });
        if (i === 1) R.forEach(function (t) { P.dot(t, 0, { color: T.pen, r: 5 }); });
        P.vline(st.t, { color: T.ink, width: 1.25, alpha: 0.6 });
        P.dot(st.t, pEval(row[0], st.t), { color: T.ink, r: 4 });
      });
    };
    var C = S.controls, g = group(C, 's = pt³ + qt² + rt + s₀'), f = function (x) { return num(x, 2); }, tS;
    slider(g, { label: 'p', min: -2, max: 2, step: 0.25, value: st.p, fmt: f, onInput: function (v) { st.p = v; update(); } });
    slider(g, { label: 'q', min: -9, max: 9, step: 0.5, value: st.q, fmt: f, onInput: function (v) { st.q = v; update(); } });
    slider(g, { label: 'r', min: -15, max: 15, step: 0.5, value: st.r, fmt: f, onInput: function (v) { st.r = v; update(); } });
    slider(g, { label: 's₀ (s at t = 0)', min: -10, max: 10, step: 1, value: st.s0, fmt: f, onInput: function (v) { st.s0 = v; update(); } });
    slider(C, { label: 'Time interval: 0 ≤ t ≤ T, T =', min: 1, max: 10, step: 0.5, value: st.T, fmt: function (x) { return num(x, 1) + ' s'; }, onInput: function (v) { st.T = v; st.t = Math.min(st.t, v); tS.configure({ max: v }); tS.set(st.t); update(); } });
    tS = slider(C, { label: 'Cursor time t', min: 0, max: st.T, step: 0.05, value: st.t, fmt: function (x) { return num(x, 2) + ' s'; }, onInput: function (v) { st.t = v; update(); } });
    C.insertAdjacentHTML('beforeend', key([['s', T.accent], ['v', T.pen], ['a', T.teal], ['at rest (v = 0)', T.pen]]));
    function update() {
      var sc = S3(), vc = pDer(sc), ac = pDer(vc), R = rest(), t = st.t;
      var lines = [head('s = ' + polyStr(sc, 't')), 'v = ds/dt = ' + polyStr(vc, 't') + why('differentiate'), 'a = dv/dt = ' + polyStr(ac, 't')];
      lines.push(R.length ? 'At rest when v = 0: t = ' + R.map(fracDec).join(', ') + ' s' : 'v = 0 has no solution with 0 < t < ' + num(st.T, 1) + ': no change of direction');
      var html = work(lines);
      var cuts = [0].concat(R, [st.T]), dist = 0, rows = [];
      for (var i = 0; i < cuts.length - 1; i++) {
        var ds = pEval(sc, cuts[i + 1]) - pEval(sc, cuts[i]);
        dist += Math.abs(ds);
        rows.push([num(cuts[i], 3) + '–' + num(cuts[i + 1], 3), num(pEval(sc, cuts[i]), 4), num(pEval(sc, cuts[i + 1]), 4), num(ds, 4), num(Math.abs(ds), 4)]);
      }
      var disp = pEval(sc, st.T) - pEval(sc, 0);
      html += table(['t interval', 's start', 's end', 'change', '|change|'], rows);
      html += kv([['Displacement s(T) ' + MINUS + ' s(0)', num(disp, 4) + ' m'], ['Distance (sum of |changes|)', num(dist, 4) + ' m']]);
      if (R.length) html += verdict('mid', 'v changes sign ' + R.length + ' time' + (R.length > 1 ? 's' : '') + ': split the motion at the rest points, or the backwards parts cancel the forwards parts.');
      var v = pEval(vc, t), a = pEval(ac, t);
      html += kv([
        ['Cursor t', num(t, 2) + ' s'], ['s', num(pEval(sc, t), 4) + ' m'], ['v', num(v, 4) + ' m s⁻¹ ' + (Math.abs(v) < 1e-9 ? '(at rest)' : v > 0 ? '(moving in + direction)' : '(moving in ' + MINUS + ' direction)')],
        ['a', num(a, 4) + ' m s⁻²'], ['Speed is', Math.abs(v) < 1e-9 || Math.abs(a) < 1e-9 ? 'momentarily not changing' : v * a > 0 ? 'increasing (v and a same sign)' : 'decreasing (v and a opposite signs)']
      ]);
      html += warn('∫ v dt from 0 to T gives displacement, not distance. Distance is ∫|v| dt, which is why you split at each time v = 0.');
      S.out.innerHTML = html;
      S.say('displacement ' + num(disp, 3) + ' m, distance ' + num(dist, 3) + ' m');
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 13 — pulley
     ===================================================================== */
  function pulleyModel(st) {
    var g = 9.8, m1 = st.m1, m2 = st.m2, M = Math.max(m1, m2), m = Math.min(m1, m2), H = st.h;
    var a = (M - m) * g / (M + m), Ten = 2 * M * m * g / (M + m);
    if (a === 0) return { g: g, a: 0, T: m1 * g, eq: true, tEnd: 3, state: function () { return { yL: H, yH: H, vL: 0, vH: 0, ten: m1 * g, phase: 'equilibrium' }; } };
    var tFloor = Math.sqrt(2 * H / a), ev = st.tb < tFloor ? 'break' : 'floor', t1 = Math.min(st.tb, tFloor);
    var V = a * t1, yL1 = H + 0.5 * a * t1 * t1, yH1 = H - 0.5 * a * t1 * t1;
    var tMax = V / g, rise = V * V / (2 * g), yMax = yL1 + rise;
    var tHit = ev === 'break' ? (-V + Math.sqrt(V * V + 2 * g * yH1)) / g : 0;
    var tEnd = t1 + 2 * V / g;
    function state(t) {
      if (t <= t1) return { yL: H + 0.5 * a * t * t, yH: H - 0.5 * a * t * t, vL: a * t, vH: -a * t, ten: Ten, phase: 'connected' };
      var tau = t - t1, o = { yL: yL1 + V * tau - 0.5 * g * tau * tau, vL: V - g * tau, ten: 0, phase: 'free' };
      if (ev === 'break' && tau < tHit) { o.yH = yH1 - V * tau - 0.5 * g * tau * tau; o.vH = -(V + g * tau); }
      else { o.yH = 0; o.vH = 0; }
      return o;
    }
    return { g: g, M: M, m: m, a: a, T: Ten, ev: ev, t1: t1, tFloor: tFloor, V: V, yL1: yL1, yH1: yH1, tMax: tMax, rise: rise, yMax: yMax, tHit: tHit, tEnd: tEnd, state: state };
  }
  function mountPulley(el, opts) {
    var S = new Shell(el, 'pulley', 'Two particles over a smooth pulley, then the string breaks', { stage: 'two' });
    var st = merge({ m1: 3, m2: 2, h: 2, tb: 1, t: 0 }, opts);
    var raf = 0, playing = false, last = 0, R = pulleyModel(st);
    var heavyIsLeft = function () { return st.m1 >= st.m2; };
    var ps = S.plot({ aspect: 1, minH: 280, maxH: 420, label: 'Pulley with the two particles' });
    var pg = S.plot({ aspect: 0.85, minH: 260, maxH: 420, label: 'Heights of both particles against time' });
    function topH() { return Math.max(st.h + 1, (R.eq ? st.h : R.yMax) + 0.6); }
    ps.o.draw = function (P, c) {
      var Hp = topH(), s = R.state(st.t), left = heavyIsLeft();
      P.view(-0.6, 2.6, -0.35, Hp + 0.55, true);
      P.ctx.save(); P.ctx.fillStyle = T.muted; P.ctx.globalAlpha = 0.25; P.ctx.fillRect(P.X(-5), P.Y(0), P.X(5) - P.X(-5), P.Y(-1) - P.Y(0)); P.ctx.restore();
      P.seg(-5, 0, 5, 0, { color: T.ink, width: 2 });
      var cx = 1, cy = Hp, rr = 0.4, xl = cx - rr, xr = cx + rr;
      P.seg(cx, cy, cx, cy + 0.5, { color: T.ink, width: 2 });
      c.save(); P.style({ color: T.ink, width: 2 }); c.beginPath(); c.arc(P.X(cx), P.Y(cy), rr * (P.X(1) - P.X(0)), 0, 2 * Math.PI); c.stroke(); c.restore();
      P.dot(cx, cy, { r: 3, color: T.ink });
      var yLeft = left ? s.yH : s.yL, yRight = left ? s.yL : s.yH, mL = st.m1, mR = st.m2;
      var bs = function (mass) { return 0.16 + 0.07 * Math.cbrt(mass); };
      var taut = s.phase !== 'free';
      var strSt = { color: T.muted, width: 2 };
      c.save(); P.style(strSt); c.beginPath(); c.arc(P.X(cx), P.Y(cy), rr * (P.X(1) - P.X(0)), Math.PI, 2 * Math.PI); c.stroke(); c.restore();
      if (taut) { P.seg(xl, cy, xl, yLeft + bs(mL), strSt); P.seg(xr, cy, xr, yRight + bs(mR), strSt); }
      else if (R.ev === 'break') { P.seg(xl, cy, xl, cy - 0.35, strSt); P.seg(xr, cy, xr, cy - 0.35, strSt); P.label('string broken', cx, cy - 0.45, { align: 'center', base: 'top', color: T.pen, size: 11 }); }
      else { var sl = { color: T.muted, width: 2, dash: [3, 4] }; P.seg(xl, cy, xl, yLeft + bs(mL), sl); P.seg(xr, cy, xr, yRight + bs(mR), sl); P.label('string slack', cx, cy - 0.45, { align: 'center', base: 'top', color: T.amber, size: 11 }); }
      [[xl, yLeft, mL, left ? T.pen : T.accent, 'P'], [xr, yRight, mR, left ? T.accent : T.pen, 'Q']].forEach(function (b) {
        var w = bs(b[2]), x0 = P.X(b[0] - w), x1 = P.X(b[0] + w), y0 = P.Y(b[1] + 2 * w), y1 = P.Y(b[1]);
        c.save(); c.fillStyle = b[3]; c.globalAlpha = 0.9; c.fillRect(x0, y0, x1 - x0, y1 - y0); c.restore();
        P.label(b[4] + ' ' + num(b[2], 1) + ' kg', b[0], b[1] + w, { px: false, dx: b[0] < cx ? -(x1 - x0) / 2 - 6 : (x1 - x0) / 2 + 6, align: b[0] < cx ? 'right' : 'left', base: 'middle', size: 11, color: T.ink });
      });
      if (!R.eq) { P.hline(R.yMax, { color: T.tick, width: 1.25, dash: [6, 4] }); P.label('max ' + num(R.yMax, 3) + ' m', 2.55, R.yMax, { align: 'right', dy: -3, color: T.tick, size: 11 }); }
      P.label('t = ' + num(st.t, 2) + ' s', 0, 0, { px: true, dx: P.v.box.l + 4, dy: P.v.box.t + 14, size: 12 });
    };
    pg.o.draw = function (P) {
      var Hp = topH(), tE = R.tEnd;
      P.view(-tE * 0.04, tE * 1.05, -0.2, Hp + 0.2);
      P.axes({ xlabel: 't (s)', ylabel: 'height (m)', xpx: 44 });
      if (!R.eq) {
        P.vline(R.t1, { color: T.amber, width: 1.25, dash: [5, 4] });
        P.label(R.ev === 'break' ? 'string breaks' : 'hits floor', R.t1, P.v.y1, { dx: -4, dy: 4, align: 'right', base: 'top', color: T.amber, size: 11, keepIn: true });
        P.dot(R.t1 + R.tMax, R.yMax, { color: T.tick, r: 5.5 });
      }
      P.fn(function (t) { return t < 0 ? NaN : R.state(t).yL; }, { color: T.accent, width: 2.5 });
      P.fn(function (t) { return t < 0 ? NaN : R.state(t).yH; }, { color: T.pen, width: 2.5 });
      P.vline(st.t, { color: T.ink, width: 1.25, alpha: 0.6 });
    };
    var C = S.controls, f = function (u) { return function (x) { return num(x, 2) + ' ' + u; }; }, tS, playB;
    function rebuild() { R = pulleyModel(st); st.t = Math.min(st.t, R.tEnd); tS.configure({ max: +R.tEnd.toFixed(2) }); tS.set(st.t); update(); }
    slider(C, { label: 'Mass of P, m₁', min: 0.5, max: 10, step: 0.1, value: st.m1, fmt: f('kg'), onInput: function (v) { st.m1 = v; rebuild(); } });
    slider(C, { label: 'Mass of Q, m₂', min: 0.5, max: 10, step: 0.1, value: st.m2, fmt: f('kg'), onInput: function (v) { st.m2 = v; rebuild(); } });
    slider(C, { label: 'Start height of both particles', min: 0.5, max: 5, step: 0.1, value: st.h, fmt: f('m'), onInput: function (v) { st.h = v; rebuild(); } });
    slider(C, { label: 'String breaks at time', min: 0.1, max: 3, step: 0.05, value: st.tb, fmt: f('s'), onInput: function (v) { st.tb = v; rebuild(); } });
    tS = slider(C, { label: 'Time t', min: 0, max: +R.tEnd.toFixed(2), step: 0.01, value: st.t, fmt: f('s'), onInput: function (v) { stop(); st.t = v; update(); } });
    var btns = h('div', 'sim-btns'); C.appendChild(btns);
    function stop() { playing = false; cancelAnimationFrame(raf); if (playB) playB.textContent = 'Play'; }
    function frame(now) {
      if (!playing) return;
      var dt = Math.min(0.05, (now - last) / 1000); last = now;
      st.t = Math.min(R.tEnd, st.t + dt); tS.set(st.t); update();
      if (st.t >= R.tEnd) stop(); else raf = requestAnimationFrame(frame);
    }
    if (reducedMotion()) C.insertAdjacentHTML('beforeend', note('Reduced motion is on, so there is no animation: drag the time slider.'));
    else playB = button(btns, 'Play', function () {
      if (playing) { stop(); return; }
      if (st.t >= R.tEnd - 1e-9) st.t = 0;
      playing = true; playB.textContent = 'Pause'; last = performance.now(); raf = requestAnimationFrame(frame);
    });
    button(btns, 'Jump to max height', function () { stop(); if (!R.eq) { st.t = R.t1 + R.tMax; tS.set(st.t); update(); } });
    C.insertAdjacentHTML('beforeend', key([['lighter particle', T.accent], ['heavier particle', T.pen], ['max height', T.tick]]));
    S.offs.push(stop);
    function update() {
      var html = '', s = R.state(st.t), lN = heavyIsLeft() ? 'Q' : 'P', hN = heavyIsLeft() ? 'P' : 'Q';
      if (R.eq) {
        html += verdict('mid', 'Equal masses: the forces balance, a = 0, and T = mg = ' + num(R.T, 3) + ' N. Nothing moves.');
      } else {
        html += work([
          head('Newton’s second law for each particle (g = 9.8 m s⁻²)'),
          hN + ' (' + num(R.M, 1) + ' kg, moves down): ' + num(R.M, 1) + 'g ' + MINUS + ' T = ' + num(R.M, 1) + 'a',
          lN + ' (' + num(R.m, 1) + ' kg, moves up): T ' + MINUS + ' ' + num(R.m, 1) + 'g = ' + num(R.m, 1) + 'a',
          'Add: (' + num(R.M, 1) + ' ' + MINUS + ' ' + num(R.m, 1) + ')g = (' + num(R.M, 1) + ' + ' + num(R.m, 1) + ')a' + why('T cancels: same string, same tension'),
          'a = ' + num(R.M - R.m, 1) + ' × 9.8/' + num(R.M + R.m, 1) + ' = ' + num(R.a, 4) + ' m s⁻²',
          'T = ' + num(R.m, 1) + '(g + a) = ' + num(R.m, 1) + '(9.8 + ' + num(R.a, 4) + ') = ' + num(R.T, 4) + ' N' + why('from the equation for ' + lN),
          head(R.ev === 'break' ? 'The string breaks at t = ' + num(R.t1, 2) + ' s' : hN + ' hits the floor at t = √(2h/a) = ' + num(R.t1, 4) + ' s (before the break time)'),
          'speed then: v = at = ' + num(R.a, 4) + ' × ' + num(R.t1, 4) + ' = ' + num(R.V, 4) + ' m s⁻¹',
          lN + ' is then at height ' + num(st.h, 2) + ' + ½ × ' + num(R.a, 4) + ' × ' + num(R.t1, 4) + '² = ' + num(R.yL1, 4) + ' m',
          'Now only gravity acts on ' + lN + ': a = ' + MINUS + '9.8. At the top v = 0:',
          '0² = ' + num(R.V, 4) + '² + 2(' + MINUS + '9.8)s  ⇒  s = ' + num(R.rise, 4) + ' m' + why('v² = u² + 2as'),
          'Max height of ' + lN + ' = ' + num(R.yL1, 4) + ' + ' + num(R.rise, 4) + ' = ' + num(R.yMax, 4) + ' m, at t = ' + num(R.t1 + R.tMax, 4) + ' s'
        ]);
        if (R.ev === 'break') html += note(hN + ' falls freely from ' + num(R.yH1, 4) + ' m with speed ' + num(R.V, 4) + ' m s⁻¹ and lands at t = ' + num(R.t1 + R.tHit, 4) + ' s.');
        else html += note('After ' + hN + ' lands the string goes slack; ' + lN + ' moves freely until it falls back to ' + num(R.yL1, 3) + ' m, when the string jerks tight again (beyond AS).');
      }
      html += kv([
        ['t', num(st.t, 2) + ' s'], ['Height of P', num(heavyIsLeft() ? s.yH : s.yL, 3) + ' m'], ['Height of Q', num(heavyIsLeft() ? s.yL : s.yH, 3) + ' m'],
        ['Velocity of lighter (up +)', num(s.vL, 3) + ' m s⁻¹'], ['Tension now', num(s.ten, 3) + ' N']
      ]);
      html += warn('"Light" string: no mass, so the tension is the same all along it. "Inextensible": both particles have the same speed and |a|. "Smooth" pulley: no friction, so the tension is the same on both sides. A real pulley has mass and friction and these break down.');
      S.out.innerHTML = html;
      S.say(R.eq ? 'equilibrium' : 'acceleration ' + num(R.a, 3) + ', max height ' + num(R.yMax, 3));
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     SIM 14 — venn
     ===================================================================== */
  var VENN = {
    2: { circles: [[-0.6, 0, 1], [0.6, 0, 1]], rect: [-2.3, 2.3, -1.45, 1.45], names: ['A', 'B'],
      regions: [[1, 'A only', -1.1, 0], [3, 'A and B', 0, 0], [2, 'B only', 1.1, 0], [0, 'neither', -1.95, -1.2]] },
    3: { circles: [[-0.55, 0.35, 1], [0.55, 0.35, 1], [0, -0.5, 1]], rect: [-2.3, 2.3, -1.75, 1.6], names: ['A', 'B', 'C'],
      regions: [[1, 'A only', -1.0, 0.65], [2, 'B only', 1.0, 0.65], [4, 'C only', 0, -1.15], [3, 'A and B only', 0, 0.85], [5, 'A and C only', -0.62, -0.3], [6, 'B and C only', 0.62, -0.3], [7, 'all three', 0, 0.05], [0, 'none', -1.95, -1.45]] }
  };
  function bits(r) { return (r & 1) + ((r >> 1) & 1) + ((r >> 2) & 1); }
  var EVENTS = {
    2: [['A', function (r) { return r & 1; }], ['B', function (r) { return r & 2; }], ['A′', function (r) { return !(r & 1); }], ['B′', function (r) { return !(r & 2); }],
      ['A ∩ B', function (r) { return (r & 3) === 3; }], ['A ∪ B', function (r) { return r & 3; }], ['A ∩ B′', function (r) { return (r & 3) === 1; }],
      ['A′ ∩ B', function (r) { return (r & 3) === 2; }], ['A′ ∩ B′', function (r) { return (r & 3) === 0; }], ['exactly one of A, B', function (r) { return (r & 3) === 1 || (r & 3) === 2; }]],
    3: [['A', function (r) { return r & 1; }], ['B', function (r) { return r & 2; }], ['C', function (r) { return r & 4; }], ['A′', function (r) { return !(r & 1); }], ['C′', function (r) { return !(r & 4); }],
      ['A ∩ B', function (r) { return (r & 3) === 3; }], ['A ∩ C', function (r) { return (r & 5) === 5; }], ['B ∩ C', function (r) { return (r & 6) === 6; }],
      ['A ∩ B ∩ C', function (r) { return r === 7; }], ['A ∪ B', function (r) { return r & 3; }], ['A ∪ B ∪ C', function (r) { return r !== 0; }],
      ['(A ∪ B ∪ C)′', function (r) { return r === 0; }], ['A ∩ B ∩ C′', function (r) { return r === 3; }],
      ['exactly one', function (r) { return bits(r) === 1; }], ['at least two', function (r) { return bits(r) >= 2; }]]
  };
  function mountVenn(el, opts) {
    var S = new Shell(el, 'venn', 'Venn diagram: probabilities, conditional probability and independence');
    var st = merge({ sets: 2, n2: { 1: 12, 3: 8, 2: 10, 0: 20 }, n3: { 1: 10, 2: 8, 4: 7, 3: 4, 5: 3, 6: 5, 7: 2, 0: 6 }, ev: 0, given: -1 }, opts);
    function counts() { return st.sets === 2 ? st.n2 : st.n3; }
    function total() { var c = counts(), s = 0; for (var k in c) s += c[k]; return s; }
    function nOf(test) { var c = counts(), s = 0; for (var k in c) if (test(+k)) s += c[k]; return s; }
    var p = S.plot({ aspect: 0.66, minH: 240, maxH: 420, label: 'Venn diagram with the chosen event shaded' });
    p.o.draw = function (P, c) {
      var V = VENN[st.sets], R = V.rect, E = EVENTS[st.sets];
      P.view(R[0] - 0.05, R[1] + 0.05, R[2] - 0.05, R[3] + 0.05, true);
      var rx = P.X(R[0]), ry = P.Y(R[3]), rw = P.X(R[1]) - rx, rh = P.Y(R[2]) - ry, sc = P.X(1) - P.X(0);
      var circ = V.circles.map(function (q) { return [P.X(q[0]), P.Y(q[1]), q[2] * sc]; });
      function fillRegion(mask, color, alpha) {
        c.save();
        circ.forEach(function (q, i) {
          c.beginPath();
          if (mask >> i & 1) { c.arc(q[0], q[1], q[2], 0, 2 * Math.PI); c.clip(); }
          else { c.rect(rx, ry, rw, rh); c.arc(q[0], q[1], q[2], 0, 2 * Math.PI); c.clip('evenodd'); }
        });
        c.globalAlpha = alpha; c.fillStyle = color; c.fillRect(rx, ry, rw, rh); c.restore();
      }
      var ev = E[st.ev][1], gv = st.given >= 0 ? E[st.given][1] : null, nreg = 1 << st.sets;
      for (var r = 0; r < nreg; r++) {
        if (gv && !gv(r)) fillRegion(r, T.muted, 0.28);
        else if (ev(r)) fillRegion(r, T.accent, gv ? 0.42 : 0.3);
        else if (gv) fillRegion(r, T.amber, 0.12);
      }
      c.save(); c.strokeStyle = T.ink; c.lineWidth = 1.5; c.strokeRect(rx, ry, rw, rh);
      circ.forEach(function (q) { c.beginPath(); c.arc(q[0], q[1], q[2], 0, 2 * Math.PI); c.stroke(); });
      c.restore();
      V.circles.forEach(function (q, i) {
        var ang = st.sets === 3 && i === 2 ? -Math.PI / 2 : i === 0 ? Math.PI * 0.75 : Math.PI * 0.25;
        P.label(V.names[i], q[0] + 1.17 * Math.cos(ang), q[1] + 1.17 * Math.sin(ang), { align: 'center', base: 'middle', serif: true, size: 17, bold: true, color: T.ink });
      });
      P.label('ξ', R[0] + 0.12, R[3] - 0.08, { base: 'top', serif: true, size: 16, color: T.ink });
      var cnt = counts();
      V.regions.forEach(function (g) { P.label(String(cnt[g[0]]), g[2], g[3], { align: 'center', base: 'middle', size: 14, bold: true, color: T.ink }); });
    };
    var C = S.controls, numsBox = h('div', 'sim-nums'), evSel, gvSel;
    select(C, 'Number of sets', [['2', 'Two sets: A, B'], ['3', 'Three sets: A, B, C']], String(st.sets), function (v) { st.sets = +v; st.ev = 0; st.given = -1; buildInputs(); buildEvents(); update(); });
    var evRow = h('div', 'sim-controls'); C.appendChild(evRow);
    function buildEvents() {
      evRow.innerHTML = '';
      var E = EVENTS[st.sets];
      evSel = select(evRow, 'Event E', E.map(function (e, i) { return [String(i), e[0]]; }), String(st.ev), function (v) { st.ev = +v; update(); });
      gvSel = select(evRow, 'Given (restrict the sample space to)', [['-1', 'nothing: the whole sample space']].concat(E.map(function (e, i) { return [String(i), e[0]]; })), String(st.given), function (v) { st.given = +v; update(); });
    }
    var g = group(C, 'Counts in each region (edit them)');
    g.appendChild(numsBox);
    function buildInputs() {
      numsBox.innerHTML = '';
      var cnt = counts();
      VENN[st.sets].regions.forEach(function (rg) {
        var lab = h('label', null, rg[1]), inp = document.createElement('input');
        inp.type = 'number'; inp.min = 0; inp.step = 1; inp.inputMode = 'numeric'; inp.value = cnt[rg[0]];
        inp.addEventListener('input', function () { var v = Math.max(0, Math.floor(+inp.value || 0)); cnt[rg[0]] = v; update(); });
        lab.appendChild(inp); numsBox.appendChild(lab);
      });
    }
    buildEvents(); buildInputs();
    C.insertAdjacentHTML('beforeend', key([['event E', T.accent], ['outside the given event (removed)', T.muted]]));
    function pr(n, N) { return N ? ratio(n, N) + (n % N && N / gcd(n, N) !== 1 ? ' = ' + num(n / N, 4) : '') : 'undefined'; }
    /* "n/N = simplified = decimal", skipping a step that repeats the one before */
    function chain(n, N) { var raw = n + '/' + N, s = ratio(n, N); return raw + (s === raw ? '' : ' = ' + s) + (n % N && N / gcd(n, N) !== 1 ? ' = ' + num(n / N, 4) : ''); }
    /* bracket a compound label before joining it with ∩ */
    function br(l) { return /^\(.*\)′$/.test(l) || !/[∪,]|exactly|least/.test(l) ? l : '(' + l + ')'; }
    function update() {
      var E = EVENTS[st.sets], N = total(), ev = E[st.ev], html = '';
      var nE = nOf(ev[1]);
      var lines = [head('n(ξ) = ' + N), 'P(' + ev[0] + ') = n(' + ev[0] + ')/n(ξ) = ' + (N ? chain(nE, N) : nE + '/' + N)];
      if (st.given >= 0) {
        var gv = E[st.given], nG = nOf(gv[1]), nEG = nOf(function (r) { return ev[1](r) && gv[1](r); });
        lines.push(head('Given ' + gv[0] + ': only the ' + nG + ' outcomes in ' + gv[0] + ' are left'));
        lines.push('P(' + ev[0] + ' | ' + gv[0] + ') = n(' + br(ev[0]) + ' ∩ ' + br(gv[0]) + ')/n(' + gv[0] + ') = ' + (nG ? chain(nEG, nG) : nEG + '/' + nG + ' (undefined: the given event is empty)'));
        if (nG && N) lines.push('= P(' + br(ev[0]) + ' ∩ ' + br(gv[0]) + ')/P(' + gv[0] + ') = (' + nEG + '/' + N + ')/(' + nG + '/' + N + ')' + why('the n(ξ) cancels'));
      }
      html += work(lines);
      var pairs = st.sets === 2 ? [[0, 1]] : [[0, 1], [0, 2], [1, 2]], nm = VENN[st.sets].names, rows = [];
      pairs.forEach(function (pq) {
        var bi = 1 << pq[0], bj = 1 << pq[1];
        var nA = nOf(function (r) { return r & bi; }), nB = nOf(function (r) { return r & bj; }), nAB = nOf(function (r) { return (r & bi) && (r & bj); });
        var ind = N > 0 && nAB * N === nA * nB;
        rows.push([nm[pq[0]] + ', ' + nm[pq[1]], N ? ratio(nAB, N) : '–', N ? ratio(nA * nB, N * N) : '–', ind ? 'independent' : 'not independent']);
      });
      html += '<p class="sim-note">Independence test: are P(X ∩ Y) and P(X) × P(Y) exactly equal?</p>';
      html += table(['sets', 'P(X ∩ Y)', 'P(X)P(Y)', 'verdict'], rows);
      if (st.sets === 2 && N) {
        var nA2 = nOf(function (r) { return r & 1; }), nB2 = nOf(function (r) { return r & 2; }), nAB2 = nOf(function (r) { return (r & 3) === 3; });
        html += kv([['P(A)', pr(nA2, N)], ['P(A | B)', nB2 ? pr(nAB2, nB2) : 'undefined'], ['Same?', nB2 && nAB2 * N === nA2 * nB2 ? 'yes: knowing B does not change P(A)' : 'no: knowing B changes P(A)']]);
      }
      html += warn('Independent is not the same as mutually exclusive. If A and B are mutually exclusive (empty overlap) and both have positive probability, then P(A ∩ B) = 0 ≠ P(A)P(B), so they are not independent.');
      S.out.innerHTML = html;
      S.say('P(' + ev[0] + ') = ' + pr(nE, N));
      S.redraw();
    }
    update();
    return S.api();
  }

  /* =====================================================================
     Registry
     ===================================================================== */
  window.SIMS = {
    'transformations': { title: 'Graph transformations', mount: mountTransformations },
    'quadratic': { title: 'Quadratics: discriminant, roots and completed square', mount: mountQuadratic },
    'circle-line': { title: 'Circle meets line: substitute, then the discriminant', mount: mountCircleLine },
    'chord-to-tangent': { title: 'From chord gradient to derivative', mount: mountChord },
    'riemann': { title: 'Area under a curve: rectangles and the integral', mount: mountRiemann },
    'stationary': { title: 'Stationary points and their nature', mount: mountStationary },
    'exp-log': { title: 'Exponential data and its log straight line', mount: mountExpLog },
    'unit-circle': { title: 'Unit circle and trig equations', mount: mountUnitCircle },
    'binomial': { title: 'Binomial distribution and hypothesis tests', mount: mountBinomial },
    'vectors': { title: 'Vectors: sum, difference, magnitude, direction', mount: mountVectors },
    'suvat-vt': { title: 'Velocity–time graphs and suvat', mount: mountSuvat },
    'kinematics-calculus': { title: 'Kinematics with calculus: s, v and a', mount: mountKinematics },
    'pulley': { title: 'Connected particles over a pulley', mount: mountPulley },
    'venn': { title: 'Venn diagrams and conditional probability', mount: mountVenn }
  };

  function G(what, tries, templates, knowledge) {
    return { what_it_shows: what, try_this: tries, templates: templates, knowledge: knowledge,
      exam_link: 'Templates (data/templates.json): ' + templates.join(', ') + '. Knowledge items (data/knowledge.json): ' + knowledge.join(', ') + '.' };
  }
  window.SIM_GUIDES = {
    'transformations': G('A point (p, q) on y = f(x) moves to (p/b − c, aq + d) on y = af(b(x + c)) + d. The faint graph is the original, the bold graph the image, and dotted lines join each key point to where it goes. The four changes are applied in a fixed order and each is named in words.',
      ['Set b = 2 for y = x². Predict where (1, 1) goes before you look. Then explain why it is not (2, 1).', 'With f(x) = sin x°, find a and c so the image has a maximum at (60°, 3).', 'For ln x, the asymptote moves with c but not with a or d. Use the point rule to explain why.', 'Compare a = −1 with b = −1 for eˣ and for x². Why does b = −1 change nothing for x²?'],
      ['graph-transformations', 'curve-sketching', 'trig-model-context'], ['R-transformations', 'R-curve-shapes', 'R-trig-graphs', 'R-exp-graphs', 'T-sketch-curve']),
    'quadratic': G('The same quadratic three ways: the graph, the discriminant b² − 4ac and the completed square a(x + p)² + q. The vertex is (−p, q), and q = −Δ/(4a) is why the sign of Δ decides how many times the curve meets the x-axis.',
      ['Fix a = 1, b = 4. Find by algebra the value of c that gives exactly one root, then check it on the slider.', 'Make a negative. Does Δ > 0 still mean two roots? Use q = −Δ/(4a) to explain.', 'Find a quadratic with roots −1 and 3 and a = 2. Predict b and c first.', 'Keep b and c fixed and change only a. Which feature of the graph never moves? Why?'],
      ['complete-the-square', 'discriminant-roots', 'quadratic-inequality', 'graphical-solution-roots'], ['R-quadratic-formula', 'R-discriminant', 'R-completed-square', 'T-solve-quadratic', 'T-complete-square']),
    'circle-line': G('Substituting y = mx + k into the circle equation gives a quadratic in x. Its discriminant decides 2, 1 or 0 meeting points. The tangent case is checked a second way: the perpendicular distance from the centre equals the radius, and the radius meets the tangent at 90°.',
      ['Centre (0, 0), r = 5, m = 0. Which k values give a tangent? Check with the buttons.', 'For m = 1, find the tangent values of k by setting Δ = 0, then compare with the readout.', 'Move the centre while keeping the line fixed. Watch A: why does it never change?', 'Find a line through (0, 10) that is a tangent to the default circle.'],
      ['line-meets-curve-discriminant', 'circle-tangent-geometry', 'circle-centre-radius', 'simultaneous-line-curve'], ['R-circle-equation', 'R-circle-properties', 'R-discriminant', 'T-line-circle', 'T-intersections']),
    'chord-to-tangent': G('The gradient of the chord from x to x + h is (f(x + h) − f(x))/h. As h shrinks the chord swings onto the tangent, and the table shows the gradient settling on f′(x). For x² and x³ the algebra shows why: the h-terms cancel to leave the derivative plus terms that vanish.',
      ['For x² at x = 1, predict the chord gradient for h = 0.1 and h = −0.1 from 2x + h. Check.', 'For x³ at x = 1 the error is about 3h for small h. Use the algebra to say where 3h comes from.', 'For √x at x = 0.25, approach from the left. Why does the table say "outside domain" for big h?', 'Why can you not just put h = 0 in the chord gradient?'],
      ['first-principles', 'differentiate-powers', 'tangent-normal-curve', 'gradient-function-graph'], ['F-first-principles', 'T-first-principles', 'R-power-rule-diff', 'R-exp-derivative', 'R-tangent-normal']),
    'riemann': G('The area under a curve is approximated by n rectangles; the sum approaches the exact integral F(b) − F(a) as n grows. Rectangles below the axis count as negative, so the signed integral and the total area are shown separately.',
      ['y = x² from 0 to 3, left ends. Double n from 10 to 20: how does the error change? Now try midpoints.', 'For x³ − 4x from −2 to 2, why is the integral 0 when the area clearly is not?', 'Find b so that ∫ from 0 to b of (6x − x²) dx = 0. Check it on the sliders.', 'When is the left-end sum bigger than the exact value? Relate it to whether the curve is rising.'],
      ['area-under-curve', 'integral-condition-find-unknown', 'integrate-powers'], ['R-definite-area', 'R-power-rule-int', 'T-area', 'T-integrate']),
    'stationary': G('A curve with the sign of f′(x) drawn underneath. Stationary points are where f′ = 0; f″ there decides max (f″ < 0) or min (f″ > 0). When f″ = 0 the test is silent and the sign of f′ either side decides.',
      ['x³ − 6x² + 9x + 1: find the stationary points by hand, then check the table.', 'Choose x⁴ and x³. Both have f″(0) = 0. Explain from the sign line why one is a minimum and one is not.', 'Change only t (the constant). Which readouts change and which do not? Why?', 'Find a cubic with no stationary points. What does the discriminant of f′ tell you?'],
      ['stationary-points-nature', 'optimisation-context', 'gradient-function-graph'], ['R-stationary', 'R-increasing', 'T-stationary-points', 'T-optimisation']),
    'exp-log': G('Data following y = Ae^(kx) (or y = Axⁿ) with random percentage noise. Taking ln turns the curve into a straight line: ln y = ln A + kx. The gradient of the line gives k, the intercept gives ln A, and A = e^intercept.',
      ['Set noise to 0. Explain why the gradient and A come out exactly.', 'Pick two points from the table and work out the gradient yourself. Why is it a little different from the best-fit value?', 'Switch to y = Axⁿ. Why must the horizontal axis now be ln x instead of x?', 'With k negative, what happens to ln y? To y?'],
      ['log-linearise-model', 'exponential-model-context', 'exponential-equation', 'proportion-model'], ['R-log-linear', 'T-log-graph', 'T-exp-modelling', 'R-log-laws', 'R-exp-graphs', 'R-log-definition']),
    'unit-circle': G('sin θ and cos θ are the y- and x-coordinates of a point on the unit circle; tan θ is sin/cos. The solver finds every solution of sin, cos or tan(mθ) = k in an interval: principal value, symmetry, then the period. Multiple angles stretch the interval m times.',
      ['Solve sin θ = 0.5 for 0° ≤ θ < 360° by hand, then check. Now set m = 3: predict how many solutions.', 'Solve cos θ = −0.3 in −180° ≤ θ ≤ 180°. Why are the two answers negatives of each other?', 'Set sin with k = 1. Why is there only one solution per turn?', 'For tan, why is the period 180° and not 360°? Use the circle picture.'],
      ['trig-equation-basic', 'trig-multiple-angle', 'trig-identity-quadratic', 'trig-model-context'], ['R-trig-graphs', 'R-trig-exact', 'R-trig-identities', 'T-trig-equations']),
    'binomial': G('The distribution B(n, p) as a bar chart with exact cumulative probabilities. In test mode it finds the critical region at the chosen level (one- or two-tailed), shows the two boundary probabilities that justify it, and the actual significance level.',
      ['B(20, 0.3), lower tail at 5%. Find the critical region with the calculator, then check both boundary probabilities.', 'Two-tailed at 10% for B(20, 0.5): why is the actual level less than 10%?', 'Increase n with p fixed. What happens to the critical region as a proportion of n?', 'Find n and p where no lower critical region exists at 5%. Why does it happen?'],
      ['ht-binomial-test', 'binomial-probability', 'binomial-model-validity', 'binomial-expansion-distribution-link'], ['F-binomial-dist', 'T-binomial-calc', 'T-hypothesis-test', 'T-critical-region', 'S-hypothesis-language', 'S-binomial-conditions', 'C-binomial']),
    'vectors': G('Two position vectors a = OA and b = OB. Their sum is the diagonal of the parallelogram, AB = b − a goes from A to B, magnitudes come from Pythagoras (in exact surd form), directions are measured anticlockwise from i, and the parallel test checks whether b = λa.',
      ['a = (3, 4): predict |a| and its direction, then check.', 'Find b so that a and b are parallel but point in opposite directions.', 'Explain why AB = b − a and not a − b, using the route A → O → B.', 'Make |a + b| = |a| + |b|. What must be true about a and b?'],
      ['vectors-coordinates', 'vectors-geometry-proof', 'vector-forces-equilibrium-n2l'], ['R-vector-magnitude', 'R-vector-geometry', 'T-vectors']),
    'suvat-vt': G('A velocity–time graph for constant acceleration. The gradient is a, the signed area is the displacement, and all five suvat equations are evaluated live from u, a and t to show they agree. Multi-stage mode builds a journey from trapezia.',
      ['u = 10, a = −2, t = 8: predict when it stops and the distance travelled before you look.', 'Show from the graph why s = ½(u + v)t.', 'Make a journey whose total displacement is 0 but distance is 40 m.', 'In three-stage mode, recreate: accelerate from rest at 2 m s⁻² for 5 s, steady for 10 s, stop in 4 s. Total distance?'],
      ['suvat-constant-acceleration', 'vt-graph-journey', 'two-bodies-meet-overtake'], ['F-suvat', 'R-kin-graphs', 'T-suvat-problems', 'T-kin-graph']),
    'kinematics-calculus': G('s(t) is a cubic; v = ds/dt and a = dv/dt are drawn underneath on the same time axis. Rest points (v = 0) split the motion, so displacement and distance are computed separately.',
      ['Default s = t³ − 6t² + 9t: find when it is at rest and the distance in 0 ≤ t ≤ 5 by hand.', 'At t = 2, v and a: is the particle speeding up or slowing down? Why does the sign of v × a decide it?', 'Change only s₀: which readouts change, and which do not? Why?', 'Make the particle change direction exactly once in 0 ≤ t ≤ 4.'],
      ['kinematics-calculus', 'kinematics-total-distance'], ['R-kinematics-calculus', 'T-variable-acceleration', 'R-kin-graphs']),
    'pulley': G('Two particles joined by a light inextensible string over a smooth pulley. Newton’s second law for each gives a = (M − m)g/(M + m) and T = 2Mmg/(M + m). When the string breaks (or the heavier particle lands) the lighter particle keeps rising under gravity alone: v² = u² − 2gs gives the extra height.',
      ['m₁ = 3 kg, m₂ = 2 kg: find a and T by hand, then check.', 'Why is T between m g and M g? Check with very unequal masses.', 'Break the string at t = 1 s: predict the extra rise before looking.', 'Make the heavier particle reach the floor before the string breaks. What changes in the working?'],
      ['connected-particles-pulley', 'string-breaks-then-suvat', 'mechanics-model-assumptions'], ['T-connected-particles', 'M-string-pulley', 'R-newton-laws', 'R-weight', 'T-n2l', 'F-suvat', 'M-particle']),
    'venn': G('A Venn diagram with editable counts in each region. P(E) is a count over the total; P(E | G) restricts the sample space to G (everything else greyed out). Independence is tested exactly with fractions: P(A ∩ B) = P(A)P(B).',
      ['With the default counts find P(A | B) by hand, then check with "Given B".', 'Change one count to make A and B independent. Keep the total at 50.', 'Show that P(A | B) and P(B | A) are different here. When would they be equal?', 'Three sets: find P(C | A ∪ B) by hand.'],
      ['venn-two-way-conditional'], ['R-prob-rules', 'T-probability'])
  };
})();
