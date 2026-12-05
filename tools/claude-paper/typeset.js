#!/usr/bin/env node
// Claude Paper typesetter: paper JSON -> qp.pdf, ms.pdf, (optional) pab.pdf, regions.json
// in the layout of a genuine OCR AS Level Mathematics A (H230) paper.
//
//   node tools/claude-paper/typeset.js <paper.json> <outdir> [--pab] [--html]
//        [--qp-file PATH] [--ms-file PATH]   (the "file" values written into regions.json)
//
// See README.md and schema.md for the JSON schema and markup.
'use strict';
const fs = require('fs');
const path = require('path');
const katex = require(path.join(__dirname, 'node_modules', 'katex'));
const { fontCss, loadPlaywright } = require('./assets');

// ----------------------------------------------------------------------------
// Layout constants (PDF points, y measured from the top of the page).
// Measured from H230/01 and H230/02 June 2024 (and checked on 2019-2025) with
// pdftotext -bbox-layout.  "yMin" values are the tops of pdftotext word boxes.
// ----------------------------------------------------------------------------
const A4 = { w: 595.3, h: 841.9 };
const A4L = { w: 841.9, h: 595.3 };
const QP = {
  xQnum: 49.6,          // question number (bold), also left margin of the formulae page
  xText: 72.3,          // question text / part label "(a)"
  xPartText: 95.0,      // text after "(a)"; also group-level text
  xSubRight: 106.3,     // right edge of "(i)", "(ii)" labels (right aligned)
  xSubText: 117.6,      // text after "(i)"
  xRight: 545.7,        // right edge of the [n] marks
  pageNumY: 35.1,       // page number (bold, centred)
  headY1: 58.8,         // "Section A"
  headY2: 72.8,         // "Pure Mathematics"
  topNoHead: 59.0,      // first line on a page without a section heading
  topHead: 100.8,       // first line under a section heading
  bottom: 782,          // lowest allowed text bottom
  lineH: 14,            // leading of 12 pt Times
  gapPart: 14,          // blank line between paragraphs / parts
  gapQuestion: 28,      // two blank lines between questions
  endGap: 56,           // space before END OF QUESTION PAPER
  footY: 799.0,         // footer (6 pt Arial)
  turnOverY: 793.8,     // "Turn over" (11 pt Arial bold)
};
const MS = {
  left: 41.9, right: 780.2,
  cols: [28.1, 26.9, 28.8, 210.7, 53.7, 38.7, 351.4], // Q n | (a) | (i) | Answer | Marks | AO | Guidance
  top: 67.4,            // table top on a landscape page
  bottom: 532,          // lowest table bottom
  headY: 39.2,          // running header (Arial bold 9)
  pageNumY: 545.3,
  gapTables: 12,
};
const PAB = {
  boxL: 49.0, labR: 98.0, boxR: 545.0, pitch: 22.7,
  topNoHead: 65.0, topHead: 94.5, bottom: 768.0,
};
const NOTE = 'Written for private revision. Not an OCR publication.';

// Calibration: CSS top of a one-line box (line-height = lineH) whose glyph box
// pdftotext reports at yMin.  Measured once on the output (see README).
const CAL = { times12: 2.2, arial: 1.2 };

// ----------------------------------------------------------------------------
// Markup
// ----------------------------------------------------------------------------
const MACROS = {
  '\\le': '\\leqslant', '\\ge': '\\geqslant', '\\leq': '\\leqslant', '\\geq': '\\geqslant',
  '\\d': '\\mathrm{d}', '\\e': '\\mathrm{e}', '\\iv': '\\mathbf{i}', '\\jv': '\\mathbf{j}', '\\kv': '\\mathbf{k}',
  '\\P': '\\mathrm{P}', '\\E': '\\mathrm{E}', '\\Var': '\\mathrm{Var}', '\\B': '\\mathrm{B}',
  '\\f': '\\mathrm{f}', '\\g': '\\mathrm{g}', '\\vect': '\\overrightarrow{#1}',
  '\\cvec': '\\begin{pmatrix}#1\\\\#2\\end{pmatrix}',
  '\\ms': '\\,\\mathrm{m\\,s^{-1}}', '\\mss': '\\,\\mathrm{m\\,s^{-2}}',
};
let MARKUP_CTX = '';
function tex(src, display) {
  try {
    return katex.renderToString((display ? '\\displaystyle ' : '') + src, {
      throwOnError: true, strict: 'ignore', output: 'html', macros: { ...MACROS }, trust: false,
    });
  } catch (e) {
    throw new Error(`KaTeX error in ${MARKUP_CTX}: ${e.message}\n  source: ${src}`);
  }
}
const ALLOWED_TAG = /^<\/?(b|i|u|em|strong|sup|sub|br|span|small|table|thead|tbody|tr|td|th|div|p|ul|ol|li|svg|g|path|line|text|tspan|rect|circle|polygon|polyline|ellipse|defs|marker|use|img)\b/i;
function escText(s) {
  // keep simple trusted HTML tags, escape stray "<"
  return s.replace(/<[^>]*>?/g, (m) => (ALLOWED_TAG.test(m) ? m : m.replace(/</g, '&lt;')))
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
}
function inline(s) {
  if (s == null) return '';
  s = String(s);
  let out = ''; let last = 0;
  const re = /\$\$([\s\S]+?)\$\$|\$((?:\\\$|[^$])+?)\$/g;
  let m;
  while ((m = re.exec(s))) {
    out += escText(s.slice(last, m.index)).replace(/\n/g, '<br>');
    out += m[1] != null ? tex(m[1].trim(), true) : tex(m[2], false);
    last = re.lastIndex;
  }
  out += escText(s.slice(last)).replace(/\n/g, '<br>');
  return out.replace(/\\\$/g, '$');
}

// A "flow" is a string (paragraphs separated by blank lines) or an array of
// strings / block objects.  Returns an array of block HTML strings.
function blocks(flow, opts = {}) {
  if (flow == null || flow === '') return [];
  if (!Array.isArray(flow)) flow = [flow];
  const out = [];
  for (const item of flow) {
    if (item == null) continue;
    if (typeof item === 'string') {
      for (const para of item.split(/\n[ \t]*\n/)) {
        if (!para.trim()) continue;
        out.push(...paraBlocks(para.trim()));
      }
    } else if (item.table) out.push(tableHtml(item.table));
    else if (item.figure !== undefined || item.svg || item.src) out.push(figureHtml(item.figure !== undefined ? item.figure : item, opts));
    else if (item.display) out.push(`<div class="blk dm">${tex(item.display, true)}</div>`);
    else if (item.bullets) out.push(`<div class="blk bul">${item.bullets.map((b) => `<div class="li"><span class="bu">•</span>${inline(b)}</div>`).join('')}</div>`);
    else if (item.html) out.push(`<div class="blk">${item.html}</div>`);
    else if (item.space) out.push(`<div class="blk" style="height:${+item.space}pt"></div>`);
    else if (item.text) out.push(...blocks(item.text, opts));
    else throw new Error(`unknown block in ${MARKUP_CTX}: ${JSON.stringify(item).slice(0, 80)}`);
  }
  return out;
}
function paraBlocks(para) {
  const lines = para.split('\n');
  const isB = (l) => /^\s*(•|-)\s+/.test(l);
  if (lines.some(isB)) {
    // runs of bullet lines become OCR bullet lists; other runs stay paragraphs (no blank line between)
    const out = []; let run = []; let kind = null;
    const flush = () => {
      if (!run.length) return;
      if (kind === 'b') out.push(`<div class="blk bul tight">${run.map((l) => `<div class="li"><span class="bu">•</span>${inline(l.replace(/^\s*(•|-)\s+/, ''))}</div>`).join('')}</div>`);
      else out.push(...paraBlocks(run.join('\n')).map((b) => b.replace(/^<(p|div) class="blk/, '<$1 class="blk tight')));
      run = [];
    };
    for (const l of lines) { const k = isB(l) ? 'b' : 'p'; if (k !== kind) { flush(); kind = k; } run.push(l); }
    flush();
    out[out.length - 1] = out[out.length - 1].replace('class="blk tight', 'class="blk');
    return out;
  }
  // split out display maths $$...$$ into their own blocks
  const out = []; let last = 0; let m;
  const re = /\$\$([\s\S]+?)\$\$/g;
  while ((m = re.exec(para))) {
    const before = para.slice(last, m.index).trim();
    if (before) out.push(`<p class="blk">${inline(before)}</p>`);
    out.push(`<div class="blk dm">${tex(m[1].trim(), true)}</div>`);
    last = re.lastIndex;
  }
  const rest = para.slice(last).trim();
  if (rest) out.push(`<p class="blk">${inline(rest)}</p>`);
  return out;
}
function tableHtml(t) {
  const rows = t.rows || [];
  const hr = t.header_rows ?? (t.header === false ? 0 : 1);
  const hc = t.header_cols ?? 0;
  const widths = t.widths || [];
  const align = t.cell_align || 'center';
  const boldHead = !!t.bold_header;
  let h = `<div class="blk tblwrap" style="text-align:${t.align === 'center' ? 'center' : 'left'}"><table class="qt">`;
  if (widths.length) h += `<colgroup>${widths.map((w) => `<col style="width:${w}pt">`).join('')}</colgroup>`;
  rows.forEach((r, i) => {
    h += '<tr>';
    let col = 0;
    for (const c of r) {
      if (c === null) { col++; continue; } // covered by a span
      const cell = typeof c === 'object' && !Array.isArray(c) ? c : { t: c };
      const tag = i < hr || col < hc ? 'th' : 'td';
      const st = [];
      const a = cell.align || (col === 0 && t.first_col_align) || align;
      st.push(`text-align:${a}`);
      if (tag === 'th' && !(boldHead || cell.bold)) st.push('font-weight:normal');
      if (cell.bold) st.push('font-weight:bold');
      h += `<${tag}${cell.colspan ? ` colspan="${cell.colspan}"` : ''}${cell.rowspan ? ` rowspan="${cell.rowspan}"` : ''} style="${st.join(';')}">${inline(cell.t ?? '')}</${tag}>`;
      col += cell.colspan || 1;
    }
    h += '</tr>';
  });
  return h + '</table></div>';
}
let BASEDIR = '.';
function figureHtml(f, opts = {}) {
  let svg; let o = {};
  if (typeof f === 'string') svg = f;
  else { o = f; svg = f.svg; }
  if (!svg && o.src) svg = fs.readFileSync(path.resolve(BASEDIR, o.src), 'utf8');
  if (typeof svg === 'string' && svg.startsWith('file:')) svg = fs.readFileSync(path.resolve(BASEDIR, svg.slice(5)), 'utf8');
  if (!svg || !/<svg[\s>]/.test(svg)) throw new Error(`figure in ${MARKUP_CTX} is not an SVG`);
  svg = svg.replace(/<\?xml[^>]*>/, '');
  const al = o.align || opts.figAlign || 'left';
  const style = [`text-align:${al}`];
  if (o.offset) style.push(`padding-left:${+o.offset}pt`);
  return `<div class="blk fig" style="${style.join(';')}"><div class="figi">${svg}</div></div>`;
}

// ----------------------------------------------------------------------------
// Paper model normalisation
// ----------------------------------------------------------------------------
const ROMAN = /^\((i|ii|iii|iv|v|vi|vii|viii|ix|x)\)$/;
function lastLabel(q) { const m = q.match(/(\([a-z]+\))$/); return m ? m[1] : ''; }
function normalise(paper) {
  const secs = paper.sections || [];
  const questions = [];
  for (const sec of secs) {
    for (const q of sec.questions) {
      q.section = sec.name;
      const leaves = [];
      const walk = (nodes, parent) => {
        for (const n of nodes) {
          if (n.parts) {
            n.q = n.q || `${q.n}${n.label}`;
            n.label = n.label ?? lastLabel(n.q);
            n.isGroup = true; n.parent = parent;
            walk(n.parts, n);
          } else {
            n.q = n.q || String(q.n);
            n.label = n.label ?? (n.q === String(q.n) ? '' : lastLabel(n.q));
            n.parent = parent;
            n.marks = +n.marks || 0;
            leaves.push(n);
          }
        }
      };
      walk(q.parts || [], null);
      q.leaves = leaves;
      const isDr = (p) => !!(p.dr || (p.tags && p.tags.dr));
      q.drAll = !!q.dr || (leaves.length > 0 && leaves.every(isDr));
      for (const l of leaves) l.drOwn = !q.drAll && isDr(l);
      questions.push(q);
    }
  }
  return questions;
}

// ----------------------------------------------------------------------------
// HTML helpers
// ----------------------------------------------------------------------------
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const pt = (v) => `${(+v).toFixed(2)}pt`;

function baseCss() {
  return `${fontCss()}
@page{size:${A4.w}pt ${A4.h}pt;margin:0}
@page land{size:${A4L.w}pt ${A4L.h}pt;margin:0}
html,body{margin:0;padding:0;background:#fff}
body{font-family:Tinos,'Times New Roman',serif;font-size:12pt;line-height:${QP.lineH}pt;color:#000;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-kerning:normal}
.page{position:relative;width:${A4.w}pt;height:${A4.h}pt;overflow:hidden;break-after:page;page-break-after:always;background:#fff}
.page:last-child{break-after:auto;page-break-after:auto}
.page.land{page:land;width:${A4L.w}pt;height:${A4L.h}pt}
.abs{position:absolute;white-space:nowrap}
.sans{font-family:Arimo,Arial,sans-serif}
.b{font-weight:bold}
.atom{position:absolute}
.blk{margin:0 0 ${QP.gapPart}pt 0}
.blk:last-child{margin-bottom:0}
.blk.tight{margin-bottom:3pt}
.bul .li + .li{margin-top:3pt}
p.blk{margin-top:0}
.dm + p.blk{margin-top:-4pt}
.dm{white-space:nowrap}
.bul .li{position:relative;padding-left:15pt}
.bul .bu{display:inline-block;width:15pt;margin-left:-15pt}
.fig svg{display:inline-block;vertical-align:top;overflow:visible}
.figi{display:inline-block}
table.qt{border-collapse:collapse;display:inline-table}
table.qt td,table.qt th{border:0.75pt solid #000;padding:5.5pt 6pt;line-height:${QP.lineH}pt;vertical-align:middle}
.hang{display:inline-block;position:relative;vertical-align:baseline}
.hang .l{position:absolute;top:0;font-weight:bold;white-space:nowrap}
.anc,.anc0{display:inline-block;width:0;height:0}
.mk{position:absolute;right:0;top:0;font-weight:bold;white-space:nowrap}
.labline{position:absolute;top:0;left:0;height:${QP.lineH}pt}
.labline .l{position:absolute;top:0;font-weight:bold;white-space:nowrap}
#measure{position:absolute;left:0;top:0;width:2000pt}
#measure .atom{position:relative}
#measure .mwrap{margin-bottom:40pt}
`;
}

// labels: [{x, text, right?}] in atom coordinates; indent = left padding of body
function hangHtml(labels, indent) {
  if (!labels.length) return '';
  const inner = labels.map((l) => (l.right
    ? `<span class="l" style="right:${pt(indent - l.x)}">${esc(l.text)}</span>`
    : `<span class="l" style="left:${pt(l.x)}">${esc(l.text)}</span>`)).join('');
  return `<span class="hang" style="margin-left:-${pt(indent)};width:${pt(indent)}">&#8203;${inner}</span>`;
}
// Insert hanging labels into the first block; figures/tables get a label line at the top.
function withLabels(bl, labels, indent) {
  if (!labels.length || !bl.length) return bl;
  const first = bl[0];
  const h = hangHtml(labels, indent);
  if (/^<p class="blk[^"]*"/.test(first)) return [first.replace(/^(<p class="blk[^"]*">)/, `$1${h}`), ...bl.slice(1)];
  if (/^<div class="blk dm"/.test(first)) return [first.replace(/^<div class="blk dm">/, `<div class="blk dm">${h}`), ...bl.slice(1)];
  // figure/table/bullets first: absolutely positioned labels at the top-left
  const lab = labels.map((l) => (l.right
    ? `<span class="l" style="left:0;width:${pt(l.x)};text-align:right">${esc(l.text)}</span>`
    : `<span class="l" style="left:${pt(l.x)}">${esc(l.text)}</span>`)).join('');
  return [first.replace(/^<div class="blk([^"]*)"/, `<div class="blk$1" style="position:relative"`).replace(/^(<div[^>]*>)/, `$1<span class="labline" style="left:-${pt(indent)}">${lab}</span>`), ...bl.slice(1)];
}
function withAnchor(bl) {
  const a = '<span class="anc"></span>';
  if (!bl.length) return [`<p class="blk mkline">${a}</p>`];
  const last = bl[bl.length - 1];
  if (/^<p class="blk/.test(last)) return [...bl.slice(0, -1), last.replace(/<\/p>$/, `${a}</p>`)];
  if (/^<div class="blk dm/.test(last)) return [...bl.slice(0, -1), last.replace(/<\/div>$/, `${a}</div>`)];
  return [...bl, `<p class="blk mkline">${a}</p>`];
}

// In-page script: place [n] marks on the last line (or a new line) and report heights.
const PAGE_JS = `
window.placeMarks = function(gapPt){
  const px = 1/0.75;
  document.querySelectorAll('.atom').forEach(atom => {
    const mk = atom.querySelector(':scope > .mk'); if (!mk || mk.dataset.done) return;
    const anc = atom.querySelector('.anc'); if (!anc) return;
    const ar = atom.getBoundingClientRect();
    const mw = mk.getBoundingClientRect().width;
    let r = anc.getBoundingClientRect();
    if (r.right + gapPt*px + mw > ar.right + 0.5) { anc.insertAdjacentHTML('beforebegin','<br class="mkbr">'); r = anc.getBoundingClientRect(); }
    const a0 = mk.querySelector('.anc0').getBoundingClientRect();
    const base = a0.bottom - mk.getBoundingClientRect().top;
    mk.style.top = (r.bottom - ar.top - base) + 'px';
    mk.dataset.done = 1;
  });
};
window.measureAtoms = function(){
  const out = {};
  document.querySelectorAll('#measure .atom').forEach(a => { out[a.dataset.id] = a.getBoundingClientRect().height*0.75; });
  return out;
};
`;

function doc(css, body) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style><script>${PAGE_JS}</script></head><body>${body}</body></html>`;
}

// ----------------------------------------------------------------------------
// Atoms (QP)
// ----------------------------------------------------------------------------
// atom: {id, kind, html (inner), left, width, gapBefore, keep, units:[labels], sectionStart, heading}
function qpAtoms(questions, sections) {
  const atoms = []; let id = 0;
  const L = QP.xQnum; const W = QP.xRight - QP.xQnum;
  const X = { text: QP.xText - L, ptext: QP.xPartText - L, subR: QP.xSubRight - L, stext: QP.xSubText - L };
  let prevSection = null;
  for (const q of questions) {
    MARKUP_CTX = `question ${q.n}`;
    const qn = String(q.n);
    let qnumPrinted = false;
    let first = true;
    const sectionStart = q.section !== prevSection;
    prevSection = q.section;
    const mk = (o) => {
      const a = { id: `a${id++}`, left: L, width: W, gapBefore: first ? QP.gapQuestion : QP.gapPart, keep: false, units: [qn], q: qn, ...o };
      if (first && sectionStart) { a.sectionStart = true; a.heading = sections.find((s) => s.name === q.section); }
      first = false; atoms.push(a); return a;
    };
    // opening
    const open = [];
    if (q.drAll) open.push('<p class="blk"><b>In this question you must show detailed reasoning.</b></p>');
    open.push(...blocks(q.stem));
    if (q.figure) open.push(figureHtml(q.figure));
    if (open.length) {
      const bl = withLabels(open, [{ x: 0, text: qn }], X.text);
      mk({ kind: 'open', html: `<div style="padding-left:${pt(X.text)}">${bl.join('')}</div>`, keep: true });
      qnumPrinted = true;
    }
    const emitLeaf = (p, groupLabelPending, inGroup) => {
      MARKUP_CTX = `part ${p.q}`;
      const units = [qn]; if (p.q !== qn) units.push(p.q);
      let g = p.parent; while (g) { units.push(g.q); g = g.parent; }
      const parts = [];
      // lead text at question indent
      const lead = blocks(p.lead);
      if (lead.length) {
        const lbl = qnumPrinted ? [] : [{ x: 0, text: qn }];
        parts.push(`<div class="blk" style="padding-left:${pt(X.text)}">${withLabels(lead, lbl, X.text).join('')}</div>`);
        if (lbl.length) qnumPrinted = true;
      }
      const body = [];
      if (p.drOwn) body.push('<p class="blk"><b>In this question you must show detailed reasoning.</b></p>');
      body.push(...blocks(p.text));
      if (p.figure) body.push(figureHtml(p.figure));
      const labels = [];
      if (!qnumPrinted) { labels.push({ x: 0, text: qn }); qnumPrinted = true; }
      let indent;
      if (inGroup) {
        if (groupLabelPending) labels.push({ x: X.text, text: groupLabelPending });
        labels.push({ x: X.subR, text: p.label, right: true });
        indent = X.stext;
      } else if (p.label) { labels.push({ x: X.text, text: p.label }); indent = X.ptext; } else indent = X.text;
      const bl = withAnchor(withLabels(body, labels, indent));
      parts.push(`<div style="padding-left:${pt(indent)}">${bl.join('')}</div>`);
      const mark = p.marks ? `<span class="mk"><span class="anc0"></span>[${p.marks}]</span>` : '';
      mk({ kind: 'part', html: parts.join('') + mark, units, part: p.q });
    };
    const emitNodes = (nodes) => {
      for (const n of nodes) {
        if (!n.isGroup) { emitLeaf(n, null, false); continue; }
        MARKUP_CTX = `part ${n.q}`;
        const units = [qn, n.q];
        const lead = blocks(n.lead);
        const body = blocks(n.text);
        if (n.figure) body.push(figureHtml(n.figure));
        let pending = n.label;
        if (lead.length || body.length) {
          const parts = [];
          if (lead.length) {
            const lbl = qnumPrinted ? [] : [{ x: 0, text: qn }];
            parts.push(`<div class="blk" style="padding-left:${pt(X.text)}">${withLabels(lead, lbl, X.text).join('')}</div>`);
            if (lbl.length) qnumPrinted = true;
          }
          if (body.length) {
            const labels = [];
            if (!qnumPrinted) { labels.push({ x: 0, text: qn }); qnumPrinted = true; }
            labels.push({ x: X.text, text: n.label });
            parts.push(`<div style="padding-left:${pt(X.ptext)}">${withLabels(body, labels, X.ptext).join('')}</div>`);
            pending = null;
          }
          mk({ kind: 'group', html: parts.join(''), units, keep: true });
        }
        n.parts.forEach((c, i) => {
          if (c.isGroup) throw new Error(`${c.q}: groups nest one level only`);
          emitLeaf(c, i === 0 ? pending : null, true);
        });
      }
    };
    emitNodes(q.parts || []);
  }
  return atoms;
}

// ----------------------------------------------------------------------------
// Pagination
// ----------------------------------------------------------------------------
// pages: [{atoms:[{atom, y}], heading}]
function paginate(atoms, heights, o) {
  const pages = [];
  let page = null; let y = 0;
  const newPage = (heading) => {
    page = { atoms: [], heading: heading || null };
    pages.push(page);
    y = o.top(page);
    if (o.onNewPage) o.onNewPage(page);
  };
  const place = (a) => { page.atoms.push({ atom: a, y: page.atoms.length ? y + a.gapBefore : y }); y = page.atoms[page.atoms.length - 1].y + heights[a.id]; };
  // chains
  const chains = []; let cur = [];
  for (const a of atoms) { cur.push(a); if (!a.keep) { chains.push(cur); cur = []; } }
  if (cur.length) chains.push(cur);
  const hOf = (ch, atTop) => ch.reduce((s, a, i) => s + heights[a.id] + (i === 0 && atTop ? 0 : a.gapBefore), 0);
  for (const ch of chains) {
    const a0 = ch[0];
    if (!page || a0.sectionStart || a0.forceNewPage) newPage(a0.heading);
    const atTop = page.atoms.length === 0;
    if (!atTop && y + hOf(ch, false) > o.bottom) newPage(o.continueHeading ? o.continueHeading(a0) : null);
    if (y + hOf(ch, page.atoms.length === 0) <= o.bottom || page.atoms.length) {
      for (const a of ch) {
        if (page.atoms.length && y + a.gapBefore + heights[a.id] > o.bottom) newPage(o.continueHeading ? o.continueHeading(a) : null);
        place(a);
      }
    } else {
      // chain taller than a page: break between its atoms
      for (const a of ch) {
        if (page.atoms.length && y + a.gapBefore + heights[a.id] > o.bottom) newPage(o.continueHeading ? o.continueHeading(a) : null);
        if (heights[a.id] > o.bottom - o.top(page)) console.warn(`warning: block ${a.part || a.q || a.id} is taller than a page (${heights[a.id].toFixed(0)}pt)`);
        place(a);
      }
    }
  }
  return pages;
}

// Region units from placed atoms.  y0 = top - 3; y1 = top of the next atom on
// the page - 3 (or bottom + pad for the last atom on the page), as in analysis/regions.json.
function regionUnits(pages, firstPage, o = {}) {
  const pad = o.pad ?? 14; const lift = o.lift ?? 3; const limit = o.limit;
  const units = new Map();
  pages.forEach((pg, pi) => {
    const pno = firstPage + pi;
    const list = pg.atoms.filter((x) => x.atom.units && x.atom.units.length);
    list.forEach((x, i) => {
      const nxt = list[i + 1];
      const top = x.y - lift;
      let bot;
      const contig = o.contig ?? true;
      if (nxt && contig) bot = nxt.y - lift; else bot = x.y + x.h + (nxt ? 0 : pad);
      if (limit) bot = Math.min(bot, limit);
      for (const u of x.atom.units) {
        // a unit ends where the next atom that does not belong to it starts
        if (!units.has(u)) units.set(u, []);
        const segs = units.get(u);
        const endHere = nxt && !nxt.atom.units.includes(u) ? nxt.y - lift : bot;
        const s = segs.find((g) => g[0] === pno);
        if (s) { s[1] = Math.min(s[1], top); s[2] = Math.max(s[2], Math.min(endHere, bot)); } else segs.push([pno, top, Math.min(endHere, bot)]);
      }
    });
  });
  const out = [];
  for (const [label, segs] of units) out.push({ label, segs: segs.map((s) => [s[0], +s[1].toFixed(1), +s[2].toFixed(1)]) });
  return out;
}

// ----------------------------------------------------------------------------
// Page furniture
// ----------------------------------------------------------------------------
function tline(x, y, text, cls = '', extra = '') { return `<div class="abs ${cls}" style="left:${pt(x)};top:${pt(y + CAL.times12)};${extra}">${text}</div>`; }
function center(y, text, cls = '', w = A4.w) { return `<div class="abs ${cls}" style="left:0;width:${pt(w)};text-align:center;top:${pt(y + CAL.times12)}">${text}</div>`; }
function sans(x, y, size, text, o = {}) {
  const st = [`top:${pt(y + CAL.arial - size * 0.06)}`, `font-size:${size}pt`, `line-height:${(size * 1.2).toFixed(2)}pt`];
  if (o.right != null) st.push(`right:${pt(o.right)}`); else st.push(`left:${pt(x)}`);
  if (o.center) st.push(`width:${pt(o.w)};text-align:center`);
  if (o.width) st.push(`width:${pt(o.width)};white-space:normal`);
  return `<div class="abs sans${o.bold ? ' b' : ''}" style="${st.join(';')}">${text}</div>`;
}
function qpFooter(pno, turnOver, code) {
  let h = sans(QP.xQnum, QP.footY, 6, esc(NOTE));
  h += sans(0, QP.footY, 6, esc(code), { center: true, w: A4.w });
  if (turnOver) h += `<div class="abs b" style="right:${pt(A4.w - 545.9)};top:${pt(QP.turnOverY + CAL.times12 - 0.6)};font-size:11pt">Turn over</div>`;
  return h;
}
// A full H230 paper is 75 marks in 1 hour 30 minutes; a short paper (e.g. a supplement) sets
// "total_marks" and "time" in its JSON (build.py checks the marks add up to total_marks).
function paperTotal(meta) { return meta.total_marks || 75; }
function paperTime(meta) { return meta.time || '1 hour 30 minutes'; }
function shortSeries(s) { return s.replace(/^Claude Paper$/i, 'Claude Paper'); }

function qpCover(meta, nPages) {
  const series = esc(meta.series);
  const ins = [
    'Use black ink. You can use an HB pencil, but only for graphs and diagrams.',
    'Write your answer to each question in the space provided in the <b>Printed Answer Booklet</b>. If you need extra space use the lined pages at the end of the Printed Answer Booklet. The question numbers must be clearly shown.',
    'Fill in the boxes on the front of the Printed Answer Booklet.',
    'Answer <b>all</b> the questions.',
    'Where appropriate, your answer should be supported with working. Marks might be given for using a correct method, even if your answer is wrong.',
    'Give non-exact numerical answers correct to <b>3</b> significant figures unless a different degree of accuracy is specified in the question.',
    'The acceleration due to gravity is denoted by <i>g</i>&#8202;m&#8202;s<sup class="cv">–2</sup>. When a numerical value is needed use <i>g</i> = 9.8 unless a different value is specified in the question.',
    'Do <b>not</b> send this Question Paper for marking. Keep it in the centre or recycle it.',
  ];
  const info = [`The total mark for this paper is <b>${paperTotal(meta)}</b>.`, 'The marks for each question are shown in brackets <b>[ ]</b>.', `This document has <b>${nPages}</b> pages.`];
  return coverCommon(meta, {
    series, code: 'QP', mustHave: ['the Printed Answer Booklet', 'a scientific or graphical calculator'],
    ins, info, advice: ['Read each question carefully before you start your answer.'], insTop: 362.6,
  });
}
function coverCommon(meta, o) {
  let h = '';
  h += sans(95.0, 104.1 + 1.5, 20.5, o.series, { bold: true });
  h += sans(95.0, 134.1 + 1, 16, 'AS Level Mathematics A', { bold: true });
  h += sans(95.0, 162.1 + 2, 13.5, `<b>H230/0${meta.paper}</b>&nbsp; ${esc(meta.title)}`);
  let yy = 186.2;
  if (o.sub) { h += sans(95.0, yy + 1.5, 14, esc(o.sub)); yy += 24; }
  h += sans(95.0, yy + 2, 11, `Time allowed: ${esc(paperTime(meta))}`, { bold: true });
  const boxTop = o.boxTop || 221; const boxH = o.boxH || 119;
  h += `<div class="abs" style="left:95pt;top:${pt(boxTop)};width:224pt;height:${pt(boxH)};border:0.75pt solid #000;border-radius:7pt"></div>`;
  h += sans(101.1, boxTop + 5.2, 9, 'You must have:', { bold: true });
  o.mustHave.forEach((m, i) => { h += sans(101.1, boxTop + 16.6 + 11 * i, 9, `•&nbsp;${esc(m)}`); });
  h += `<div class="abs sans b" style="left:389pt;top:${pt(o.codeTop || 239)};width:72pt;height:72pt;border-radius:9pt;background:#d4d4d4;color:#000;font-size:41pt;line-height:72pt;text-align:center;letter-spacing:-1pt">${o.code}</div>`;
  const list = (title, items) => `<div class="cvh">${title}</div>${items.map((it) => `<div class="cvi"><span class="cvb">•</span>${it}</div>`).join('')}`;
  h += `<div class="abs sans cvl" style="left:95pt;top:${pt(o.insTop + CAL.arial - 0.6)};width:440pt;white-space:normal">${list('INSTRUCTIONS', o.ins)}${list('INFORMATION', o.info)}${list('ADVICE', o.advice)}</div>`;
  h += sans(82.2, 784.2 + 1, 7, esc(NOTE));
  h += sans(0, 792.1 + 1, 11, 'Turn over', { right: A4.w - 537.2, bold: true });
  if (o.extra) h += o.extra;
  return `<div class="page">${h}<style>.cv{font-size:70%;vertical-align:super;line-height:0}.cvl{font-size:11pt;line-height:13pt}.cvh{font-weight:bold}.cvi{position:relative;padding-left:14.1pt}.cvb{position:absolute;left:0}.cvi:last-child{margin-bottom:13pt}.cvl .cvi + .cvh{margin-top:13pt}</style></div>`;
}

function formulaePage(meta, pno) {
  const F = (y, t, size) => `<div class="abs" style="left:${pt(QP.xQnum)};top:${pt(y)};${size ? `font-size:${size}pt;` : ''}">${tex(t, true)}</div>`;
  let h = '';
  h += center(QP.pageNumY, `<b>${pno}</b>`);
  h += center(QP.headY1, '<b>Formulae</b>');
  h += center(QP.headY2, '<b>AS Level Mathematics A (H230)</b>');
  h += tline(QP.xQnum, 114.8, '<b>Binomial series</b>');
  h += F(139.5, '(a+b)^n = a^n + {}^n\\mathrm{C}_1\\, a^{n-1}b + {}^n\\mathrm{C}_2\\, a^{n-2}b^2 + \\ldots + {}^n\\mathrm{C}_r\\, a^{n-r}b^r + \\ldots + b^n \\qquad (n\\in\\mathbb{N}),');
  h += `<div class="abs" style="left:${pt(QP.xQnum)};top:${pt(169.5)}">where ${tex('{}^n\\mathrm{C}_r = {}_n\\mathrm{C}_r = \\binom{n}{r} = \\frac{n!}{r!\\,(n-r)!}', true)}</div>`;
  h += tline(QP.xQnum, 219.1, '<b>Differentiation from first principles</b>');
  h += F(240.5, '\\mathrm{f}\'(x) = \\lim_{h\\to 0} \\frac{\\mathrm{f}(x+h)-\\mathrm{f}(x)}{h}');
  h += tline(QP.xQnum, 297.5, '<b>Standard deviation</b>');
  h += F(319.0, '\\sqrt{\\frac{\\sum (x-\\bar{x})^2}{n}} = \\sqrt{\\frac{\\sum x^2}{n} - \\bar{x}^2} \\;\\;\\text{or}\\;\\; \\sqrt{\\frac{\\sum f(x-\\bar{x})^2}{\\sum f}} = \\sqrt{\\frac{\\sum fx^2}{\\sum f} - \\bar{x}^2}');
  h += tline(QP.xQnum, 378.4, '<b>The binomial distribution</b>');
  h += `<div class="abs" style="left:${pt(QP.xQnum)};top:${pt(399)}">If ${tex('X \\sim \\mathrm{B}(n, p)', false)} then ${tex('\\mathrm{P}(X=x) = \\tbinom{n}{x} p^x (1-p)^{n-x}', true)}, mean of <i>X</i> is <i>np</i>, variance of <i>X</i> is ${tex('np(1-p)', false)}</div>`;
  h += tline(QP.xQnum, 448.4, '<b>Kinematics</b>');
  const kin = [['v = u + at', 476.4], ['s = ut + \\tfrac{1}{2}at^2', 503.5], ['s = \\tfrac{1}{2}(u+v)t', 530.5], ['v^2 = u^2 + 2as', 559.1], ['s = vt - \\tfrac{1}{2}at^2', 586.8]];
  for (const [t, y] of kin) h += `<div class="abs" style="left:${pt(QP.xQnum)};top:${pt(y - 1)}">${tex(t, false)}</div>`;
  h += qpFooter(pno, false, `H230/0${meta.paper} ${shortSeries(meta.series)}`);
  return `<div class="page">${h}</div>`;
}

function qpPageHtml(pg, pno, meta, turnOver) {
  let h = center(QP.pageNumY, `<b>${pno}</b>`);
  if (pg.heading) {
    h += center(QP.headY1, `<b>Section ${esc(pg.heading.name)}</b>`);
    h += center(QP.headY2, `<b>${esc(pg.heading.heading)}</b>`);
  }
  if (pg.blank) h += center(400, '<b>BLANK PAGE</b>');
  for (const { atom, y } of pg.atoms) {
    h += `<div class="atom" data-id="${atom.id}" style="left:${pt(atom.left)};width:${pt(atom.width)};top:${pt(y + CAL.times12)}">${atom.html}</div>`;
  }
  if (pg.end) h += center(pg.end, '<b>END OF QUESTION PAPER</b>');
  h += qpFooter(pno, turnOver, `H230/0${meta.paper} ${shortSeries(meta.series)}`);
  return `<div class="page">${h}</div>`;
}

// ----------------------------------------------------------------------------
// Browser helpers
// ----------------------------------------------------------------------------
async function measure(page, css, atoms, gap = 10) {
  const body = `<div id="measure">${atoms.map((a) => `<div class="mwrap" style="width:${pt(a.width)}"><div class="atom${a.cls ? ` ${a.cls}` : ''}" data-id="${a.id}" style="width:${pt(a.width)}">${a.html}</div></div>`).join('')}</div>`;
  await page.setContent(doc(css, body), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate((g) => window.placeMarks(g), gap);
  return page.evaluate(() => window.measureAtoms());
}
async function render(page, css, body, out, gap = 10) {
  await page.setContent(doc(css, body), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate((g) => window.placeMarks(g), gap);
  if (out.html) fs.writeFileSync(out.html, await page.content());
  await page.pdf({ path: out.pdf, preferCSSPageSize: true, printBackground: true });
}

// ----------------------------------------------------------------------------
// Question paper
// ----------------------------------------------------------------------------
async function buildQP(page, paper, questions, opts) {
  const css = baseCss();
  const atoms = qpAtoms(questions, paper.sections);
  const heights = await measure(page, css, atoms);
  const pages = paginate(atoms, heights, {
    top: (pg) => (pg.heading ? QP.topHead : QP.topNoHead),
    bottom: QP.bottom,
  });
  // END OF QUESTION PAPER
  const lastPg = pages[pages.length - 1];
  const lastA = lastPg.atoms[lastPg.atoms.length - 1];
  const lastBottom = lastA.y + heights[lastA.atom.id];
  let endY = lastBottom + QP.endGap;
  if (endY + 14 > QP.bottom + 8) endY = lastBottom + QP.gapQuestion;
  if (endY + 14 > QP.bottom + 8) { pages.push({ atoms: [], heading: null }); endY = QP.topNoHead + 40; }
  pages[pages.length - 1].end = endY;
  for (const pg of pages) for (const x of pg.atoms) x.h = heights[x.atom.id];
  // page count: cover + formulae + question pages, padded with BLANK PAGEs to a multiple of 4
  const firstQ = 3;
  let total = 2 + pages.length;
  const pad = (4 - (total % 4)) % 4;
  for (let i = 0; i < pad; i++) pages.push({ atoms: [], heading: null, blank: true });
  total += pad;
  const lastQuestionPage = firstQ + pages.findIndex((p) => p.end != null);
  let body = qpCover(paper, total) + formulaePage(paper, 2);
  pages.forEach((pg, i) => {
    const pno = firstQ + i;
    body += qpPageHtml(pg, pno, paper, pno % 2 === 1 && pno < lastQuestionPage);
  });
  await render(page, css, body, { pdf: opts.pdf, html: opts.html });
  const units = regionUnits(pages, firstQ, { limit: 791.8 });
  return { units, nPages: total };
}

// ----------------------------------------------------------------------------
// Mark scheme
// ----------------------------------------------------------------------------
function markCount(code) {
  let n = 0; const re = /([MABE])(\d+)/g; let m;
  const s = String(code || '').replace(/\s+/g, '');
  while ((m = re.exec(s))) n += +m[2];
  return n;
}
function msCss() {
  const w = MS.cols;
  return `${baseCss()}
body{font-size:11pt;line-height:13pt}
table.ms{border-collapse:collapse;table-layout:fixed;width:${pt(MS.right - MS.left)}}
table.ms td,table.ms th{border-left:0.75pt solid #000;border-right:0.75pt solid #000;padding:5pt 4.5pt 2pt;vertical-align:top;overflow-wrap:anywhere}
table.ms th{border-top:0.75pt solid #000;border-bottom:0.75pt solid #000;text-align:left;padding:6pt 4.5pt 5pt}
table.ms .qc{text-align:center;font-weight:bold;padding-left:1pt;padding-right:1pt}
table.ms .mc,table.ms .ac{text-align:center;font-weight:bold}
table.ms td.nb{border-left:none}
.msrow.first td{border-top:1.25pt solid #000;padding-top:6pt}
.msrow.alt td.sh{background:#d9d9d9}
.msrow.althead td.sh{border-top:0.75pt dashed #000}
.msrow.last td{padding-bottom:5pt}
.atom.pgend table.ms tr:last-child td,.atom.qend table.ms tr:last-child td{border-bottom:0.75pt solid #000}
.msrow p.blk,.msrow .blk{margin:0 0 3pt 0}
.msrow .blk:last-child{margin-bottom:0}
.blk.tight{margin-bottom:3pt}
.bul .li + .li{margin-top:3pt}
.msrow .dm{white-space:normal}
.msrow table.qt td,.msrow table.qt th{padding:2pt 4pt;line-height:13pt}
.gloss table{border-collapse:collapse}
.gloss td,.gloss th{border:0.75pt solid #000;padding:2.2pt 4.5pt;text-align:left;vertical-align:top;font-size:9pt;line-height:11pt}
.gloss th{font-weight:bold}
.inst{font-family:Arimo,Arial,sans-serif;font-size:8pt;line-height:9.9pt}
.inst p{margin:0 0 9.9pt 0}
.inst .it{position:relative;padding-left:22pt}
.inst .it > .k{position:absolute;left:8pt}
.inst ul{margin:0;padding-left:12pt}
.inst li{margin:0}
.inst .ind{padding-left:22pt}
`;
}
function colgroup() { return `<colgroup>${MS.cols.map((w) => `<col style="width:${pt(w)}">`).join('')}</colgroup>`; }
function msHeaderAtom(id) {
  return {
    id, kind: 'mshead', left: MS.left, width: MS.right - MS.left, gapBefore: MS.gapTables, keep: true, units: [],
    html: `<table class="ms">${colgroup()}<tr><th colspan="3">Question</th><th>Answer</th><th>Marks</th><th>AO</th><th>Guidance</th></tr></table>`,
  };
}
function msAtoms(questions) {
  const atoms = []; let id = 0;
  for (const q of questions) {
    const qn = String(q.n);
    const head = msHeaderAtom(`m${id++}`); head.q = qn; head.qStart = true; atoms.push(head);
    q.leaves.forEach((p, li) => {
      MARKUP_CTX = `mark scheme of ${p.q}`;
      const units = [qn]; if (p.q !== qn) units.push(p.q);
      let g = p.parent; while (g) { units.push(g.q); g = g.parent; }
      const labs = (p.q.slice(qn.length).match(/\([a-z]+\)/g) || []);
      const rows = [];
      let alt = false;
      const entries = (p.ms || []).slice();
      const isDr = !!(p.dr || (p.tags && p.tags.dr) || q.drAll);
      if (isDr) rows.push({ alt: false, answer: '<b>DR</b>', mark: '', ao: '', guidance: '' });
      entries.forEach((e, i) => {
        if (e.alt !== undefined) {
          alt = true;
          rows.push({ alt: true, althead: true, answer: `<b>${inline(e.alt || 'Alternative method')}</b>`, mark: '', ao: '', guidance: e.guidance ? blocks(e.guidance).join('') : '' });
          return;
        }
        const ans = blocks(e.answer).join('');
        rows.push({
          alt, answer: ans, mark: e.mark ? esc(e.mark) : '', ao: e.ao ? esc(e.ao) : '',
          guidance: blocks(e.guidance).join(''),
        });
      });
      rows.push({ total: true, alt: false, answer: '', mark: `[${p.marks}]`, ao: '', guidance: '' });
      rows.forEach((r, ri) => {
        const cls = ['msrow'];
        if (ri === 0) cls.push('first');
        if (r.alt) cls.push('alt');
        if (r.althead) cls.push('althead');
        if (ri === rows.length - 1) cls.push('last');
        const qc = ri === 0 ? [qn, labs[0] || '', labs[1] || ''] : ['', '', ''];
        const sh = r.alt ? ' sh' : '';
        const html = `<table class="ms">${colgroup()}<tr class="${cls.join(' ')}"><td class="qc">${qc[0]}</td><td class="qc">${qc[1]}</td><td class="qc">${qc[2]}</td>` +
          `<td class="${sh}">${r.answer}</td><td class="mc${sh}">${r.mark}</td><td class="ac${sh}">${r.ao}</td><td class="${sh}">${r.guidance}</td></tr></table>`;
        atoms.push({
          id: `m${id++}`, kind: 'msrow', left: MS.left, width: MS.right - MS.left, gapBefore: 0,
          keep: ri < rows.length - 1, units, q: qn, part: p.q,
          qEnd: li === q.leaves.length - 1 && ri === rows.length - 1, html,
        });
      });
    });
  }
  return atoms;
}
function msRunningHead(meta) {
  let h = sans(62.5, MS.headY - 0.5, 10, `H230/0${meta.paper}`, { bold: true });
  h += sans(0, MS.headY - 0.5, 10, 'Mark Scheme', { center: true, w: 831.6, bold: true });
  h += sans(649.4, MS.headY - 0.5, 10, esc(meta.series), { bold: true });
  return h;
}
function msPageNum(n) { return sans(0, MS.pageNumY, 9, String(n), { center: true, w: 843.4 }); }

const ANNOTATIONS = [
  ['✓ and ✗', ''], ['BOD', 'Benefit of doubt'], ['FT', 'Follow through'], ['ISW', 'Ignore subsequent working'],
  ['M0, M1', 'Method mark awarded 0, 1'], ['A0, A1', 'Accuracy mark awarded 0, 1'], ['B0, B1', 'Independent mark awarded 0, 1'],
  ['E0, E1', 'Explanation mark awarded 0, 1'], ['SC', 'Special case'], ['^', 'Omission sign'], ['MR', 'Misread'],
  ['BP', 'Blank Page'], ['Seen', ''], ['Highlighting', ''],
];
const ABBREVIATIONS = [
  ['E1', 'Mark for explaining a result or establishing a given result'],
  ['dep*', 'Mark dependent on a previous mark, indicated by *. The * may be omitted if only one previous M mark'],
  ['cao', 'Correct answer only'], ['oe', 'Or equivalent'], ['rot', 'Rounded or truncated'], ['soi', 'Seen or implied'],
  ['www', 'Without wrong working'], ['isw', 'Ignore subsequent working'], ['AG', 'Answer given'], ['awrt', 'Anything which rounds to'],
  ['BC', 'By Calculator'], ['DR', 'This question included the instruction: In this question you must show detailed reasoning.'],
];
const INSTRUCTIONS = [
  ['a.', `<p>Annotations must be used during your marking. For a response awarded zero (or full) marks a single appropriate annotation (cross, tick, M0 or ^) is sufficient, but not required.</p>
<p>For responses that are not awarded either 0 or full marks, you must make it clear how you have arrived at the mark you have awarded and all responses must have enough annotation for a reviewer to decide if the mark awarded is correct without having to mark it independently.</p>
<p>It is vital that you annotate standardisation scripts fully to show how the marks have been awarded.</p>
<p>Award NR (No Response)<br>- if there is nothing written at all in the answer space and no attempt elsewhere in the script<br>- OR if there is a comment which does not in any way relate to the question (e.g. ‘can’t do’, ‘don’t know’)<br>- OR if there is a mark (e.g. a dash, a question mark, a picture) which isn’t an attempt at the question.<br>Note: Award 0 marks only for an attempt that earns no credit (including copying out the question).</p>
<p>If a candidate uses the answer space for one question to answer another, for example using the space for 8(b) to answer 8(a), then give benefit of doubt unless it is ambiguous for which part it is intended.</p>`],
  ['b.', `<p>An element of professional judgement is required in the marking of any written paper. Remember that the mark scheme is designed to assist in marking incorrect solutions. Correct solutions leading to correct answers are awarded full marks but work must not always be judged on the answer alone, and answers that are given in the question, especially, must be validly obtained; key steps in the working must always be looked at and anything unfamiliar must be investigated thoroughly. Correct but unfamiliar or unexpected methods are often signalled by a correct result following an apparently incorrect method. Such work must be carefully assessed. When a candidate adopts a method which does not correspond to the mark scheme, escalate the question to your Team Leader who will decide on a course of action with the Principal Examiner.</p>
<p>If you are in any doubt whatsoever you should contact your Team Leader.</p>`],
  ['c.', `<p>The following types of marks are available.</p>
<p><b>M</b><br>A suitable method has been selected and applied in a manner which shows that the method is essentially understood. Method marks are not usually lost for numerical errors, algebraic slips or errors in units. However, it is not usually sufficient for a candidate just to indicate an intention of using some method or just to quote a formula; the formula or idea must be applied to the specific problem in hand, e.g. by substituting the relevant quantities into the formula. In some cases the nature of the errors allowed for the award of an M mark may be specified.<br>A method mark may usually be implied by a correct answer unless the question includes the DR statement, the command words “Determine” or “Show that”, or some other indication that the method must be given explicitly.</p>
<p><b>A</b><br>Accuracy mark, awarded for a correct answer or intermediate step correctly obtained. Accuracy marks cannot be given unless the associated Method mark is earned (or implied). Therefore M0 A1 cannot ever be awarded.</p>
<p><b>B</b><br>Mark for a correct result or statement independent of Method marks.</p>
<p><b>E</b><br>Mark for explaining a result or establishing a given result. This usually requires more working or explanation than the establishment of an unknown result.</p>
<p>Unless otherwise indicated, marks once gained cannot subsequently be lost, e.g. wrong working following a correct form of answer is ignored. Sometimes this is reinforced in the mark scheme by the abbreviation isw. However, this would not apply to a case where a candidate passes through the correct answer as part of a wrong argument.</p>`],
  ['d.', `<p>When a part of a question has two or more ‘method’ steps, the M marks are in principle independent unless the scheme specifically says otherwise; and similarly where there are several B marks allocated. (The notation ‘dep*’ is used to indicate that a particular mark is dependent on an earlier, asterisked, mark in the scheme.) Of course, in practice it may happen that when a candidate has once gone wrong in a part of a question, the work from there on is worthless so that no more marks can sensibly be given. On the other hand, when two or more steps are successfully run together by the candidate, the earlier marks are implied and full credit must be given.</p>`],
  ['e.', `<p>The abbreviation FT implies that the A or B mark indicated is allowed for work correctly following on from previously incorrect results. Otherwise, A and B marks are given for correct work only – differences in notation are of course permitted. A (accuracy) marks are not given for answers obtained from incorrect working. When A or B marks are awarded for work at an intermediate stage of a solution, there may be various alternatives that are equally acceptable. In such cases, what is acceptable will be detailed in the mark scheme. If this is not the case please, escalate the question to your Team Leader who will decide on a course of action with the Principal Examiner.</p>
<p>Sometimes the answer to one part of a question is used in a later part of the same question. In this case, A marks will often be ‘follow through’. In such cases you must ensure that you refer back to the answer of the previous part question even if this is not shown within the image zone. You may find it easier to mark follow through questions candidate-by-candidate rather than question-by-question.</p>`],
  ['f.', `<p>We are usually quite flexible about the accuracy to which the final answer is expressed; over-specification is usually only penalised where the scheme explicitly says so.</p>
<ul><li>When a value is given in the paper only accept an answer correct to at least as many significant figures as the given value.</li><li>When a value is not given in the paper accept any answer that agrees with the correct value to 3 s.f. unless a different level of accuracy has been asked for in the question, or the mark scheme specifies an acceptable range.</li></ul>
<p></p><p>Follow through should be used so that only one mark in any question is lost for each distinct accuracy error.<br>Candidates using a value of 9.80, 9.81 or 10 for <i>g</i> should usually be penalised for any final accuracy marks which do not agree to the value found with 9.8 which is given in the rubric.</p>`],
  ['g.', `<p>Rules for replaced work and multiple attempts:</p>
<ul><li>If one attempt is clearly indicated as the one to mark, or only one is left uncrossed out, then mark that attempt and ignore the others.</li><li>If more than one attempt is left not crossed out, then mark the last attempt unless it only repeats part of the first attempt or is substantially less complete.</li><li>if a candidate crosses out all of their attempts, the assessor should attempt to mark the crossed out answer(s) as above and award marks appropriately.</li></ul><p></p>`],
  ['h.', `<p>For a genuine misreading (of numbers or symbols) which is such that the object and the difficulty of the question remain unaltered, mark according to the scheme but following through from the candidate’s data. A penalty is then applied; 1 mark is generally appropriate, though this may differ for some units. This is achieved by withholding one A or B mark in the question. Marks designated as cao may be awarded as long as there are no other errors.<br>If a candidate corrects the misread in a later part, do not continue to follow through. Note that a miscopy of the candidate’s own working is not a misread but an accuracy error.</p>`],
  ['i.', `<p>If a calculator is used, some answers may be obtained with little or no working visible. Allow full marks for correct answers, provided that there is nothing in the wording of the question specifying that analytical methods are required such as the bold “In this question you must show detailed reasoning”, or the command words “Show” or “Determine”. Where an answer is wrong but there is some evidence of method, allow appropriate method marks. Wrong answers with no supporting method score zero. If in doubt, consult your Team Leader.</p>`],
  ['j.', `<p>If in any case the scheme operates with considerable unfairness consult your Team Leader.</p>`],
];

async function buildMS(page, paper, questions, opts) {
  const css = msCss();
  const meta = paper;
  // --- front matter ---
  let body = '';
  // p1 portrait cover
  {
    let h = '';
    h += sans(59.5, 150.1, 14, 'GCE', { bold: true });
    h += sans(59.5, 200.1, 16, 'Mathematics A', { bold: true });
    h += sans(59.5, 243.1, 13, `H230/0${meta.paper}: ${esc(meta.title)}`, { bold: true });
    h += sans(59.5, 296.3, 11, 'AS Level');
    h += sans(59.5, 346.9, 16, `Mark Scheme for ${esc(meta.series)}`, { bold: true });
    h += sans(59.5, 817.9, 6, esc(NOTE));
    body += `<div class="page">${h}</div>`;
  }
  // p2 portrait: about this mark scheme
  {
    const paras = [
      `This mark scheme accompanies <b>${esc(meta.series)}</b>, an original practice paper written for private revision in the style of OCR AS Level Mathematics A (H230), paper H230/0${meta.paper} ${esc(meta.title)}. It is not an OCR publication and has not been produced, checked or endorsed by OCR.`,
      'It shows the basis on which marks are awarded, using the conventions of OCR mark schemes: method (M), accuracy (A), independent (B) and explanation (E) marks, follow through (FT) and the other abbreviations listed on the following pages.',
      'Alternative correct answers and unexpected approaches must be given marks that fairly reflect the relevant knowledge and skills demonstrated.',
      'Mark schemes should be read in conjunction with the question paper.',
    ];
    let h = `<div class="abs sans" style="left:351.5pt;top:132pt;width:190pt;font-size:8pt;line-height:9.9pt;white-space:normal">${paras.map((p) => `<p style="margin:0 0 7pt">${p}</p>`).join('')}</div>`;
    h += sans(59.5, 817.9, 6, esc(NOTE));
    body += `<div class="page">${h}</div>`;
  }
  let pno = 3;
  const land = (inner) => { const s = `<div class="page land">${msRunningHead(meta)}${inner}${msPageNum(pno)}</div>`; pno++; return s; };
  const gloss = (head, rows, w1, w2) => `<table><tr><th style="width:${pt(w1)}">${head[0]}</th><th style="width:${pt(w2)}">${head[1]}</th></tr>${rows.map((r) => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td></tr>`).join('')}</table>`;
  body += land(`${sans(62.5, 68.8, 9, '1.&nbsp;&nbsp;Annotations', { bold: true })}<div class="abs gloss sans" style="left:62.5pt;top:92pt;white-space:normal">${gloss(['Annotation', 'Meaning'], ANNOTATIONS, 128, 390)}</div>`);
  body += land(`<div class="abs gloss sans" style="left:62.5pt;top:67pt;white-space:normal">${gloss(['Other abbreviations in mark scheme', 'Meaning'], ABBREVIATIONS, 158, 360)}</div>`);
  // subject-specific marking instructions: paginate measured paragraphs
  const instAtoms = INSTRUCTIONS.map(([k, html], i) => ({
    id: `i${i}`, left: 62.5, width: 717, gapBefore: 9.9, keep: false, units: [], cls: 'inst',
    html: `<div class="it"><span class="k">${k}</span>${html}</div>`,
  }));
  instAtoms.unshift({ id: 'ih', left: 62.5, width: 717, gapBefore: 0, keep: true, units: [], cls: 'inst', html: '<p style="margin:0"><b>2.&nbsp;&nbsp;Subject Specific Marking Instructions</b></p>' });
  const ih = await measure(page, css, instAtoms);
  const ipages = paginate(instAtoms, ih, { top: () => 68.8, bottom: 528 });
  for (const pg of ipages) body += land(pg.atoms.map(({ atom, y }) => `<div class="atom inst" style="left:${pt(atom.left)};width:${pt(atom.width)};top:${pt(y)}">${atom.html}</div>`).join(''));

  // --- tables ---
  const atoms = msAtoms(questions);
  const probe = msHeaderAtom('hprobe');
  const heights = await measure(page, css, [...atoms, probe]);
  // A page that starts mid-question gets the header row repeated above its first
  // row, so reserve that height when paginating; the last row's bottom rule
  // (.pgend, 0.75 pt) is drawn outside the measured box, so reserve it too.
  const contHead = heights[probe.id];
  let hid = 0;
  const extraHeads = [];
  const pages = paginate(atoms, heights, {
    top: (pg) => MS.top + (pg.heading === 'cont' ? contHead : 0),
    bottom: MS.bottom - 1,
    continueHeading: (a) => (a.kind === 'mshead' ? null : 'cont'),
    onNewPage: () => {},
  });
  // repeat the header row on pages that start mid-question
  for (const pg of pages) {
    const f = pg.atoms[0];
    if (f && f.atom.kind !== 'mshead') {
      const hd = msHeaderAtom(`h${hid++}`); hd.q = f.atom.q;
      extraHeads.push(hd);
      pg.atoms.unshift({ atom: hd, y: MS.top });
      // shift the rest down by the header height
    }
  }
  if (extraHeads.length) Object.assign(heights, await measure(page, css, extraHeads));
  for (const pg of pages) {
    if (pg.atoms[0] && extraHeads.includes(pg.atoms[0].atom)) {
      const dh = heights[pg.atoms[0].atom.id];
      for (let i = 1; i < pg.atoms.length; i++) pg.atoms[i].y += dh;
      // overflow check: move trailing atoms to a new page if needed (rare)
    }
    // gap only before headers that start a new question table, not at the top
    let y = MS.top;
    pg.atoms.forEach((x, i) => {
      const g = i === 0 ? 0 : x.atom.gapBefore;
      x.y = y + g; y = x.y + heights[x.atom.id]; x.h = heights[x.atom.id];
    });
    if (y > MS.bottom) console.warn(`warning: mark scheme table runs to ${y.toFixed(1)}pt, below ${MS.bottom}pt (page footer)`);
  }
  const firstTablePage = pno;
  for (const pg of pages) {
    const inner = pg.atoms.map((x, i) => {
      const cls = ['atom'];
      const nxt = pg.atoms[i + 1];
      if (!nxt || x.atom.qEnd || (nxt && nxt.atom.kind === 'mshead')) cls.push('pgend');
      return `<div class="${cls.join(' ')}" style="left:${pt(x.atom.left)};width:${pt(x.atom.width)};top:${pt(x.y)}">${x.atom.html}</div>`;
    }).join('');
    body += land(inner);
  }
  await render(page, css, body, { pdf: opts.pdf, html: opts.html });
  const units = regionUnits(pages, firstTablePage, { lift: 0, pad: 0, contig: false });
  return { units, nPages: pno - 1, firstTablePage };
}

// ----------------------------------------------------------------------------
// Printed Answer Booklet
// ----------------------------------------------------------------------------
async function buildPAB(page, paper, questions, opts) {
  const css = baseCss() + `
.pabl{position:absolute;font-weight:bold;text-align:right;white-space:nowrap}
.hr{position:absolute;height:0;border-top:0.75pt solid #000}
.vr{position:absolute;width:0;border-left:0.75pt solid #000}
`;
  // items: per leaf part, lines + optional figure/text
  const items = [];
  const extras = [];
  for (const q of questions) {
    for (const p of q.leaves) {
      const pab = p.pab || {};
      const marks = p.marks || 1;
      const pageLines = Math.floor((PAB.bottom - PAB.topNoHead) / PAB.pitch);
      const lines = pab.lines || p.answer_lines || Math.min(pageLines, Math.max(6, Math.round(4.5 * marks)));
      let preH = 0; let preHtml = '';
      const pre = [];
      if (pab.text) pre.push(...blocks(pab.text));
      if (pab.figure) pre.push(figureHtml(pab.figure));
      if (pre.length) {
        preHtml = pre.join('');
        extras.push({ id: `x${extras.length}`, left: 0, width: PAB.boxR - PAB.labR - 8, html: preHtml, gapBefore: 0, keep: false, units: [] });
        items.push({ q: p.q, section: q.section, lines, pre: extras[extras.length - 1] });
      } else items.push({ q: p.q, section: q.section, lines });
      void preH;
    }
  }
  const eh = extras.length ? await measure(page, css, extras) : {};
  for (const it of items) if (it.pre) it.preLines = Math.ceil((eh[it.pre.id] + 8) / PAB.pitch);
  // paginate in lines
  const pages = [];
  let pg = null; let free = 0; let prevSection = null;
  const cap = (head) => Math.floor(((PAB.bottom) - (head ? PAB.topHead : PAB.topNoHead)) / PAB.pitch);
  const newPage = (head) => { pg = { head, segs: [] }; pages.push(pg); free = cap(head); };
  for (const it of items) {
    const need = it.lines + (it.preLines || 0);
    if (it.section !== prevSection) {
      if (pg && free > 0) {
        if (free >= 4) pg.dnw = true; else if (pg.segs.length) pg.segs[pg.segs.length - 1].lines += free;
      }
      newPage((paper.sections.find((s) => s.name === it.section)));
      prevSection = it.section;
    } else if (need > free) {
      if (need <= cap(null) || free < 6) {
        if (pg.segs.length) pg.segs[pg.segs.length - 1].lines += free; // extend previous answer space
        newPage(null);
      }
    }
    let remaining = need; let firstSeg = true;
    while (remaining > 0) {
      if (free === 0) newPage(null);
      const take = Math.min(remaining, free);
      pg.segs.push({ q: it.q, lines: take, label: firstSeg, pre: firstSeg ? it.pre : null, preLines: firstSeg ? (it.preLines || 0) : 0 });
      free -= take; remaining -= take; firstSeg = false;
    }
  }
  if (pg && free > 0) { if (free >= 4) pg.dnw = true; else pg.segs[pg.segs.length - 1].lines += free; }
  // extra answer space pages: at least 2, total pages multiple of 4
  let total = 1 + pages.length + 2;
  total += (4 - (total % 4)) % 4;
  const nExtra = total - 1 - pages.length;
  for (let i = 0; i < nExtra; i++) {
    const p2 = { head: null, extra: i === 0, segs: [] };
    const top = i === 0 ? 105 : PAB.topNoHead;
    p2.segs.push({ q: '', lines: Math.floor((PAB.bottom - top) / PAB.pitch), label: false });
    p2.top = top;
    pages.push(p2);
  }
  // cover
  let body = coverCommon(paper, {
    series: esc(paper.series), code: 'AB', sub: 'Printed Answer Booklet', boxTop: 245, boxH: 76, codeTop: 225,
    mustHave: [`the Question Paper H230/0${paper.paper}`, 'a scientific or graphical calculator'],
    ins: [
      'Use black ink. You can use an HB pencil, but only for graphs and diagrams.',
      'Write your answer to each question in the space provided in the <b>Printed Answer Booklet</b>. If you need extra space use the lined pages at the end of the Printed Answer Booklet. The question numbers must be clearly shown.',
      'Answer <b>all</b> the questions.',
      'Where appropriate, your answer should be supported with working. Marks might be given for using a correct method, even if your answer is wrong.',
      'Give non-exact numerical answers correct to <b>3</b> significant figures unless a different degree of accuracy is specified in the question.',
      'The acceleration due to gravity is denoted by <i>g</i>&#8202;m&#8202;s<sup class="cv">–2</sup>. When a numerical value is needed use <i>g</i> = 9.8 unless a different value is specified in the question.',
    ],
    info: [`The total mark for this paper is <b>${paperTotal(paper)}</b>.`, 'The marks for each question are shown in brackets <b>[ ]</b>.', `This document has <b>${total}</b> pages.`],
    advice: ['Read each question carefully before you start your answer.'],
    insTop: 470,
    extra: (() => {
      let h = '<div class="abs" style="left:95pt;top:336pt;width:430pt;height:118pt;border:0.75pt solid #000;border-radius:7pt"></div>';
      h += sans(103, 344, 9, 'Please write clearly in black ink.');
      h += sans(103, 368, 9, 'Centre number');
      for (let i = 0; i < 5; i++) h += `<div class="abs" style="left:${pt(175 + 17 * i)};top:362pt;width:17pt;height:20pt;border:0.75pt solid #000;box-sizing:border-box"></div>`;
      h += sans(300, 368, 9, 'Candidate number');
      for (let i = 0; i < 4; i++) h += `<div class="abs" style="left:${pt(385 + 17 * i)};top:362pt;width:17pt;height:20pt;border:0.75pt solid #000;box-sizing:border-box"></div>`;
      h += sans(103, 400, 9, 'First name(s)');
      h += '<div class="abs" style="left:175pt;top:411pt;width:340pt;border-top:0.75pt solid #000"></div>';
      h += sans(103, 424, 9, 'Last name');
      h += '<div class="abs" style="left:175pt;top:435pt;width:340pt;border-top:0.75pt solid #000"></div>';
      return h;
    })(),
  });
  pages.forEach((p, i) => {
    const pno = i + 2;
    let h = center(42.2, `<b>${pno}</b>`);
    let top = p.top || (p.head ? PAB.topHead : PAB.topNoHead);
    if (p.head) { h += center(62.5, `<b>Section ${esc(p.head.name)}</b>`); h += center(76.5, `<b>${esc(p.head.heading)}</b>`); }
    if (p.extra) {
      h += center(58.5, '<b>EXTRA ANSWER SPACE</b>');
      h += `<div class="abs" style="left:49pt;top:${pt(73)};width:496pt;white-space:normal">If you need extra space use these lined pages. You must write the question numbers clearly in the margin.</div>`;
    }
    let y = top;
    const x0 = PAB.boxL; const x1 = PAB.labR; const x2 = PAB.boxR;
    h += `<div class="hr" style="left:${pt(x0)};top:${pt(y)};width:${pt(x2 - x0)}"></div>`;
    for (const s of p.segs) {
      if (s.label) h += `<div class="pabl" style="left:${pt(x0)};width:${pt(92 - x0)};top:${pt(y + 2.0 + CAL.times12)}">${esc(s.q)}</div>`;
      if (s.pre) h += `<div class="abs" style="left:${pt(x1 + 5)};top:${pt(y + 4)};width:${pt(x2 - x1 - 8)};white-space:normal">${s.pre.html}</div>`;
      for (let k = 1; k <= s.lines; k++) {
        const yy = y + k * PAB.pitch;
        const full = k === s.lines;
        if (k <= s.preLines && !full) continue;
        h += `<div class="hr" style="left:${pt(full ? x0 : x1)};top:${pt(yy)};width:${pt(x2 - (full ? x0 : x1))}${full ? ';border-top-width:1.25pt' : ''}"></div>`;
      }
      y += s.lines * PAB.pitch;
    }
    h += `<div class="vr" style="left:${pt(x0)};top:${pt(top)};height:${pt(y - top)}"></div>`;
    h += `<div class="vr" style="left:${pt(x1)};top:${pt(top)};height:${pt(y - top)}"></div>`;
    h += `<div class="vr" style="left:${pt(x2)};top:${pt(top)};height:${pt(y - top)}"></div>`;
    if (p.dnw) h += center(y + 26, '<b>DO NOT WRITE IN THIS SPACE</b>');
    h += sans(60.9, 777.7, 6, esc(NOTE));
    if (pno % 2 === 1 && pno < total) h += `<div class="abs b" style="right:${pt(A4.w - 530.1)};top:${pt(773.7 + CAL.times12 - 0.6)};font-size:11pt">Turn over</div>`;
    body += `<div class="page">${h}</div>`;
  });
  await render(page, css, body, { pdf: opts.pdf, html: opts.html });
  return { nPages: total };
}

// ----------------------------------------------------------------------------
function pdfPageSizes(file, fallback) {
  try {
    const { execFileSync } = require('child_process');
    const out = execFileSync('pdfinfo', ['-f', '1', '-l', '999', file], { encoding: 'utf8' });
    const sizes = {};
    for (const m of out.matchAll(/Page\s+(\d+) size:\s+([\d.]+) x ([\d.]+)/g)) sizes[m[1]] = [+(+m[2]).toFixed(1), +(+m[3]).toFixed(1)];
    if (Object.keys(sizes).length) return sizes;
  } catch (e) { /* no pdfinfo */ }
  return fallback;
}

async function typeset(paperOrPath, outDir, opts = {}) {
  const paper = typeof paperOrPath === 'string' ? JSON.parse(fs.readFileSync(paperOrPath, 'utf8')) : paperOrPath;
  BASEDIR = typeof paperOrPath === 'string' ? path.dirname(path.resolve(paperOrPath)) : (opts.baseDir || '.');
  paper.series = paper.series || 'Claude Paper';
  fs.mkdirSync(outDir, { recursive: true });
  const questions = normalise(paper);
  const { chromium } = loadPlaywright();
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const qpPdf = path.join(outDir, 'qp.pdf');
    const msPdf = path.join(outDir, 'ms.pdf');
    const qp = await buildQP(page, paper, questions, { pdf: qpPdf, html: opts.html && path.join(outDir, 'qp.html') });
    const ms = await buildMS(page, paper, questions, { pdf: msPdf, html: opts.html && path.join(outDir, 'ms.html') });
    let pab = null;
    if (opts.pab) pab = await buildPAB(page, paper, questions, { pdf: path.join(outDir, 'pab.pdf'), html: opts.html && path.join(outDir, 'pab.html') });
    const fallbackQ = {}; for (let i = 1; i <= qp.nPages; i++) fallbackQ[i] = [A4.w, A4.h];
    const fallbackM = {}; for (let i = 1; i <= ms.nPages; i++) fallbackM[i] = i <= 2 ? [A4.w, A4.h] : [A4L.w, A4L.h];
    const order = (units, qs) => {
      // order: question, then its parts in document order (as analysis/regions.json)
      const idx = new Map(); let k = 0;
      for (const q of qs) {
        idx.set(String(q.n), k++);
        const walk = (ns) => { for (const n of ns) { idx.set(n.q, k++); if (n.parts) walk(n.parts); } };
        walk(q.parts || []);
      }
      return units.filter((u) => idx.has(u.label)).sort((a, b) => idx.get(a.label) - idx.get(b.label));
    };
    const regions = {
      qp: { file: opts.qpFile || 'qp.pdf', pageSize: pdfPageSizes(qpPdf, fallbackQ), units: order(qp.units, questions) },
      ms: { file: opts.msFile || 'ms.pdf', pageSize: pdfPageSizes(msPdf, fallbackM), units: order(ms.units, questions) },
    };
    fs.writeFileSync(path.join(outDir, 'regions.json'), JSON.stringify(regions));
    return { regions, qpPages: qp.nPages, msPages: ms.nPages, pabPages: pab && pab.nPages };
  } finally {
    await browser.close();
  }
}

module.exports = { typeset, markCount, normalise };

if (require.main === module) {
  const args = process.argv.slice(2);
  const flag = (f) => { const i = args.indexOf(f); if (i >= 0) { args.splice(i, 1); return true; } return false; };
  const val = (f) => { const i = args.indexOf(f); if (i >= 0) { const v = args[i + 1]; args.splice(i, 2); return v; } return null; };
  const opts = { pab: flag('--pab'), html: flag('--html'), qpFile: val('--qp-file'), msFile: val('--ms-file') };
  if (args.length < 2) {
    console.error('usage: node typeset.js <paper.json> <outdir> [--pab] [--html] [--qp-file P] [--ms-file P]');
    process.exit(2);
  }
  typeset(args[0], args[1], opts).then((r) => {
    console.log(`qp ${r.qpPages} pages, ms ${r.msPages} pages${r.pabPages ? `, pab ${r.pabPages} pages` : ''} -> ${args[1]}`);
  }).catch((e) => { console.error(e.message || e); process.exit(1); });
}
