// Fresh-number practice for “Radians and small angles”. Every answer is computed and tested inside make().
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, tol = 1e-7) => Math.abs(a - b) <= tol * (1 + Math.abs(a) + Math.abs(b));
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
// Short symbols are turned into LaTeX here, so the drills below stay readable.
const SUB = [['°', '^\\circ '], ['θ', '\\theta '], ['α', '\\alpha '], ['π', '\\pi '], ['×', '\\times '], ['÷', '\\div '], ['≤', '\\le '], ['≥', '\\ge '], ['≠', '\\ne '], ['≈', '\\approx '], ['≡', '\\equiv '], ['√', '\\sqrt '], ['⇒', '\\ \\Rightarrow\\ '], ['…', '\\ldots '], ['±', '\\pm '], ['²', '^2'], ['³', '^3'], ['⁴', '^4'], ['½', '\\tfrac12 '], ['∠', '\\angle '], ['→', '\\to '], [' or ', '\\ \\text{ or }\\ ']];
const mx = s => SUB.reduce((q, [a, b]) => q.split(a).join(b), s).replace(/(\\ |\s)+$/, '').trim();
const tx = s => s.split('$').map((p, i) => (i % 2 ? mx(p) : p)).join('$');
const m = (w, why) => ({ w: mx(w), kind: 'math', why: tx(why) });
const t = (w, why) => ({ w: tx(w), kind: 'text', why: tx(why) });
const out = (q, a, ...steps) => ({ q: tx(q), a: tx(a), steps });
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x²'],[-1,'x'],[4,'']]) gives 3x²-x+4
const sum = ts => { let s = ''; for (const [c, v] of ts) { if (!c) continue; const a = Math.abs(c); s += (c < 0 ? '-' : s ? '+' : '') + (a === 1 && v ? '' : a) + v; } return s || '0'; };
const D = Math.PI / 180, sin = d => Math.sin(d * D), cos = d => Math.cos(d * D), tan = d => Math.tan(d * D);
const asin = v => Math.asin(v) / D, acos = v => Math.acos(v) / D, atan = v => Math.atan(v) / D;
const s3 = v => (Math.abs(v) >= 100 ? String(+v.toPrecision(3)) : v.toPrecision(3));
// a multiple of π: pi(5,6) gives \dfrac{5π}{6}
const pi = (n, d = 1) => { [n, d] = red(n, d); if (!n) return '0'; const a = Math.abs(n), T = `${a === 1 ? '' : a}π`; return (n < 0 ? '-' : '') + (d === 1 ? T : `\\dfrac{${T}}{${d}}`); };
const P = Math.PI, EX = { sin: { 6: '\\dfrac12', 4: '\\dfrac{√2}{2}', 3: '\\dfrac{√3}{2}' }, cos: { 6: '\\dfrac{√3}{2}', 4: '\\dfrac{√2}{2}', 3: '\\dfrac12' }, tan: { 6: '\\dfrac{√3}{3}', 4: '1', 3: '√3' } };
const FN = { sin: Math.sin, cos: Math.cos, tan: Math.tan };
const poly = (...c) => sum(c.map((v, i) => [v, ['', 'θ', 'θ²', 'θ³', 'θ⁴'][i]]));

module.exports = [
{ id: 'to-rad', section: 'radian', name: 'Change between degrees and radians', level: 1, make(r) {
  const [n, d] = r.pick([[1, 12], [1, 10], [1, 9], [2, 9], [5, 12], [3, 5], [2, 3], [7, 12], [5, 6], [7, 6], [5, 4], [4, 3], [3, 2], [5, 3], [7, 4], [11, 6], [3, 10], [4, 9]]), g = n * 180 / d, x = r.int(3, 29) / 10; must(Number.isInteger(g) && near(g * D, n * P / d), 'convert');
  return r.pick([0, 1]) ? out(`Write $${g}°$ in radians, in terms of $π$.`, `$${pi(n, d)}$`, m(`${g}×\\dfrac{π}{180}`, '$180°=π$, so $1°=\\frac{π}{180}$.'), m(`=${pi(n, d)}`, 'Cancel the fraction and keep $π$.'))
    : out(`Write in degrees: (a) $${pi(n, d)}$ (b) $${x}$ radians.`, `(a) $${g}°$ (b) $${(x / D).toFixed(1)}°$`, m(`\\text{(a)}\\quad\\dfrac{${n === 1 ? '' : n + '×'}180°}{${d}}=${g}°`, 'Replace $π$ with $180°$.'), m(`\\text{(b)}\\quad${x}×\\dfrac{180}{π}=${(x / D).toFixed(1)}°`, 'There is no $π$ to replace, so multiply by $\\frac{180}{π}$.'));
} },
{ id: 'exact-rad', section: 'values', name: 'Write an exact value in radians', level: 1, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), d = r.pick([6, 4, 3]), q = r.int(2, 4), n = q === 2 ? d - 1 : q === 3 ? d + 1 : 2 * d - 1, v = FN[f](n * P / d), s = v < 0 ? '-' : '';
  must(near(Math.abs(v), FN[f](P / d)), 'value');
  return out(`Find the exact value of $\\${f}${pi(n, d)}$.`, `$${s}${EX[f][d]}$`, m(`${pi(n, d)}=${q === 2 ? 'π-' : q === 3 ? 'π+' : '2π-'}${pi(1, d)}`, 'Find how far the angle is from the $x$-axis.'), m(`\\${f}${pi(1, d)}=${EX[f][d]}`, 'The exact value for the acute angle.'), m(`\\${f}${pi(n, d)}=${s}${EX[f][d]}`, `In this quarter of the circle, ${{ sin: 'sine', cos: 'cosine', tan: 'tangent' }[f]} is ${s ? 'negative' : 'positive'}.`));
} },
{ id: 'solve-exact', section: 'equations', name: 'Solve an exact equation in radians', level: 2, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), k = r.pick([1, 2, 3]), d = r.pick([6, 4, 3]), s = r.pick([1, -1]), v = s * FN[f](P / d), T = [];
  for (let n = 1; n < k * 2 * d; n++) if (near(FN[f](n * P / d), v)) T.push(n); const X = T.map(n => pi(n, d * k)); if (T.length > 4) return this.make(r);
  must(T.length >= 2 && T.every(n => near(FN[f](k * (n * P / (d * k))), v)), 'roots'); const kx = `${k === 1 ? '' : k}x`;
  const S = [m(`\\${f}${pi(1, d)}=${EX[f][d]}`, `So every angle is $${pi(1, d)}$ from the $x$-axis, where ${{ sin: 'sine', cos: 'cosine', tan: 'tangent' }[f]} is ${s < 0 ? 'negative' : 'positive'}.`), m(`${kx}=${T.map(n => pi(n, d)).join(',\\ ')}`, k === 1 ? 'These are all the angles in one full turn.' : `Every value between 0 and $${pi(2 * k)}$.`)];
  if (k > 1) { S.unshift(m(`0<${kx}<${pi(2 * k)}`, `Multiply the interval by ${k}.`)); S.push(m(`x=${X.join(',\\ ')}`, `Divide each by ${k}.`)); }
  return out(`Solve $\\${f} ${kx}=${s < 0 ? '-' : ''}${EX[f][d]}$ for $0<x<2π$. Give exact answers.`, `$x=${X.join(',\\ ')}$`, ...S);
} },
{ id: 'solve-dec', section: 'equations', name: 'Solve a decimal equation in radians', level: 2, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), p = r.int(3, 9), q = r.nz(-p + 1, p - 1), k = q / p; if (gcd(p, q) > 1 || Math.abs(k) === .5) return this.make(r);
  const a = f === 'sin' ? Math.asin(k) : f === 'cos' ? Math.acos(k) : Math.atan(k), T = [], per = f === 'tan' ? P : 2 * P, b = f === 'sin' ? P - a : f === 'cos' ? -a : a;
  for (let j = -1; j <= 3; j++) for (const v of f === 'tan' ? [a + per * j] : [a + per * j, b + per * j]) if (v > 0 && v < 2 * P) T.push(v); T.sort((x, y) => x - y); const X = T.map(v => v / 2);
  must(T.length === 2 && X.every(x => near(p * FN[f](2 * x), q)), 'roots');
  return out(`Solve $${p}\\${f}2x=${q}$ for $0<x<π$. Give answers to 3 significant figures.`, `$x=${s3(X[0])}$ or $x=${s3(X[1])}$`, m('0<2x<2π', 'Double the interval.'), m(`\\${f}2x=${fr(q, p)}⇒\\${f}^{-1}\\left(${fr(q, p)}\\right)=${a.toFixed(4)}…`, 'Use the calculator in radians.'), m(`2x=${T.map(v => v.toFixed(4)).join('…,\\ ')}…`, { sin: 'Use $π$ minus the first angle, and add $2π$ to anything negative.', cos: 'Use $2π$ minus the first angle.', tan: 'Add $π$ until you leave the interval.' }[f]), m(`x=${s3(X[0])},\\ ${s3(X[1])}`, 'Halve the full values, then round.'));
} },
{ id: 'sector', section: 'sectors', name: 'Find the arc, area and perimeter of a sector', level: 1, make(r) {
  const R = r.int(3, 15), h = r.int(4, 28), th = h / 10, s = R * th, A = R * R * th / 2; must(near(A, s * R / 2), 'area');
  const f = v => String(+v.toFixed(2));
  return out(`A sector has radius ${R} cm and angle $${th}$ radians. Find its arc length, area and perimeter.`, `Arc $${f(s)}$ cm, area $${f(A)}$ cm², perimeter $${f(s + 2 * R)}$ cm`, m(`s=rθ=${R}×${th}=${f(s)}`, 'The angle is already in radians.'), m(`½r²θ=½×${R * R}×${th}=${f(A)}`, 'Square the radius first.'), m(`${f(s)}+${R}+${R}=${f(s + 2 * R)}`, 'The edge is the arc and two radii.'));
} },
{ id: 'two-facts', section: 'sectors', name: 'Find the radius and angle from two facts', level: 2, make(r) {
  const R = r.int(3, 12), th = r.int(3, 28) / 10, s = +(R * th).toFixed(4), A = +(s * R / 2).toFixed(4), per = r.pick([0, 1]);
  if (!per) { must(near(2 * A / s, R), 'radius'); return out(`A sector has arc length ${s} cm and area ${A} cm². Find its radius and its angle in radians.`, `$r=${R}$ cm, $θ=${th}$`, m(`rθ=${s},\\qquad½r²θ=${A}`, 'One equation from each fact.'), m(`½r×${s}=${A}`, 'Write $r²θ$ as $r×rθ$, and replace $rθ$.'), m(`r=\\dfrac{2×${A}}{${s}}=${R}`, 'Solve for $r$.'), m(`θ=\\dfrac{${s}}{${R}}=${th}`, 'Use the arc equation.')); }
  const p = +(2 * R + s).toFixed(4), o = p / 2 - R; must(near(R * (p - 2 * R) / 2, A), 'area'); if (near(o, R)) return this.make(r);
  const other = +o.toFixed(4), th2 = (p - 2 * other) / other; const ok2 = other > 0 && th2 > 0 && th2 < 2 * P;
  return out(`A sector has radius $r$ cm, perimeter ${p} cm and area ${A} cm². Show that $r²-${p / 2}r+${A}=0$, and find the possible values of $r$, given that the angle is less than $2π$.`, ok2 ? `$r=${Math.min(R, other)}$ or $r=${Math.max(R, other)}$` : `$r=${R}$`, m(`2r+rθ=${p}⇒rθ=${p}-2r`, 'Two radii and the arc.'), m(`½r(${p}-2r)=${A}`, 'The area is $½r×rθ$.'), m(`r²-${p / 2}r+${A}=0`, 'Expand and collect.'), m(`r=${R} or r=${other}`, 'Use the quadratic formula or factorise.'), m(`θ=\\dfrac{${p}-2r}{r}:\\quad${s3(th)} or ${s3(th2)}`, ok2 ? 'Both angles are less than $2π$, so both sectors are possible.' : `The second is more than $2π$, which is more than a full turn, so reject $r=${other}$.`));
} },
{ id: 'segment', section: 'segments', name: 'Find the area and perimeter of a segment', level: 2, make(r) {
  const R = r.int(4, 14), th = r.int(8, 27) / 10, sec = R * R * th / 2, tri = R * R * Math.sin(th) / 2, c = Math.sqrt(2 * R * R - 2 * R * R * Math.cos(th)); must(near(c, 2 * R * Math.sin(th / 2)) && sec > tri, 'chord');
  return out(`A chord $AB$ of a circle, centre $O$ and radius ${R} cm, has angle $AOB=${th}$ radians. Find the area and perimeter of the smaller segment.`, `Area $${s3(sec - tri)}$ cm², perimeter $${s3(R * th + c)}$ cm`, m(`½×${R}^2×${th}=${+sec.toFixed(3)}`, 'Area of the sector.'), m(`½×${R}^2×\\sin${th}=${tri.toFixed(4)}…`, 'Area of the triangle, with the calculator in radians.'), m(`\\text{area}=${s3(sec - tri)}`, 'Sector minus triangle.'), m(`AB=\\sqrt{${R}^2+${R}^2-2×${R}×${R}×\\cos${th}}=${c.toFixed(4)}…`, 'The cosine rule.'), m(`\\text{perimeter}=${R}×${th}+${c.toFixed(4)}…=${s3(R * th + c)}`, 'The arc and the chord.'));
} },
{ id: 'tangent', section: 'segments', name: 'Find a region between an arc and a tangent', level: 3, make(r) {
  const R = r.int(4, 12), th = r.int(5, 12) / 10, AC = R * Math.tan(th), OC = R / Math.cos(th), pr = R * th + AC + OC - R, ar = R * AC / 2 - R * R * th / 2; must(near(OC * OC, R * R + AC * AC) && ar > 0, 'triangle');
  return out(`$OAB$ is a sector with radius ${R} cm and angle $${th}$ radians. The tangent at $A$ meets $OB$ extended at $C$. Find the perimeter and the area of the region bounded by the arc $AB$, $BC$ and $AC$.`, `Perimeter $${s3(pr)}$ cm, area $${s3(ar)}$ cm²`, m(`AC=${R}\\tan${th}=${AC.toFixed(4)}…`, 'The tangent is at right angles to $OA$.'), m(`OC=\\dfrac{${R}}{\\cos${th}}=${OC.toFixed(4)}…`, '$OC$ is the hypotenuse.'), m(`BC=OC-${R}=${(OC - R).toFixed(4)}…`, '$OB$ is a radius.'), m(`\\text{perimeter}=${R}×${th}+AC+BC=${s3(pr)}`, 'Arc and two straight pieces.'), m(`\\text{area}=½×${R}×AC-½×${R}^2×${th}=${s3(ar)}`, 'Triangle minus sector.'));
} },
{ id: 'condition', section: 'segments', name: 'Turn a ratio of areas into an equation', level: 3, make(r) {
  const p = r.int(1, 7), q = r.int(1, 5); if (gcd(p, q) > 1) return this.make(r);
  const w = p + q, th = (() => { let lo = 1e-6, hi = P; for (let i = 0; i < 80; i++) { const c = (lo + hi) / 2; Math.sin(c) / c > p / w ? lo = c : hi = c; } return lo; })(); must(near(Math.sin(th) / (th - Math.sin(th)), p / q, 1e-6), 'ratio');
  return out(`The chord $AB$ divides sector $OAB$ into a triangle and a segment, with areas in the ratio $${p}:${q}$. Angle $AOB=θ$ radians. Show that $θ=k\\sinθ$ and state $k$.`, `$k=${fr(w, p)}$`, m('\\text{triangle}=½r²\\sinθ,\\qquad\\text{sector}=½r²θ', 'Call the radius $r$.'), m(`½r²\\sinθ=\\dfrac{${p}}{${w}}×½r²θ`, `The triangle is ${p} part${p > 1 ? 's' : ''} out of ${w}.`), m(`\\sinθ=\\dfrac{${p}}{${w}}θ`, 'Divide by $½r²$.'), m(`θ=${fr(w, p)}\\sinθ`, 'Make $θ$ the subject.'));
} },
{ id: 'trap-ineq', section: 'sandwich', name: 'Find a limit from sin θ ÷ θ', level: 2, make(r) {
  const a = r.int(2, 9), b = r.int(2, 9), t = r.pick([0, 1]), f = t ? 'tan' : 'sin'; if (a === b) return this.make(r);
  const v = FN[f](a * 1e-5) / (b * 1e-5); must(near(v, a / b, 1e-6), 'limit');
  return out(`Find the value that $\\dfrac{\\${f}${a}θ}{${b}θ}$ gets close to as $θ$ gets close to 0, with $θ$ in radians.`, `$${fr(a, b)}$`, m(`\\dfrac{\\${f}${a}θ}{${b}θ}=\\dfrac{\\${f}${a}θ}{${a}θ}×\\dfrac{${a}}{${b}}`, 'Put the same angle on the bottom as inside the function.'), m(`\\dfrac{\\${f}${a}θ}{${a}θ}→1`, `When $θ$ is small, so is $${a}θ$.`), m(`\\text{limit}=${fr(a, b)}`, 'Only the number is left.'));
} },
{ id: 'small-quad', section: 'small', name: 'Approximate an expression for small θ', level: 2, make(r) {
  const a = 2 * r.nz(-4, 4), b = r.int(1, 5), c = r.pick([1, -1]), f = r.pick(['sin', 'tan']); // a cosθ + (b + c f)^2
  const A = a + b * b, B = 2 * b * c, C = 1 - a / 2, h = 1e-3; if (C === 0) return this.make(r); must(near(a * Math.cos(h) + (b + c * FN[f](h)) ** 2, A + B * h + C * h * h, 1e-7), 'approximation');
  return out(`$θ$ is small. Find an approximation for $${sum([[a, '\\cosθ']])}+(${b}${c > 0 ? '+' : '-'}\\${f}θ)²$ in the form $p+qθ+rθ²$.`, `$${poly(A, B, C)}$`, m(`≈${sum([[a, '']])}\\left(1-½θ²\\right)+(${b}${c > 0 ? '+' : '-'}θ)²`, `Replace $\\cosθ$ and $\\${f}θ$. Show this line.`), m(`=${poly(a, 0, -a / 2)}+${poly(b * b, B, 1)}`, 'Expand both brackets. Do not forget the middle term.'), m(`=${poly(A, B, C)}`, 'Collect like terms.'));
} },
{ id: 'small-four', section: 'small', name: 'Approximate when a θ⁴ term appears', level: 3, make(r) {
  const a = r.nz(-6, 6), b = 2 * r.nz(-4, 4), c = r.int(1, 9); const A = c + a + b, C = -a - b / 2, h = 0.01; if (Math.abs(a) === 1 || C === 0) return this.make(r);
  must(near(c + a * Math.cos(h) ** 2 + b * Math.cos(h), A + C * h * h, 1e-6), 'approximation'); const e = sum([[c, ''], [b, '\\cosθ'], [a, '\\cos^2θ']]);
  return out(`Show that, for small $θ$, $${e}≈${poly(A, 0, C)}$.`, `$${poly(A, 0, C)}$, as printed`, m(`\\cos^2θ≈\\left(1-½θ²\\right)²=1-θ²+\\tfrac14θ⁴`, 'Square the whole bracket.'), m(`${e}≈${c}${b < 0 ? '-' : '+'}${Math.abs(b)}\\left(1-½θ²\\right)${a < 0 ? '-' : '+'}${Math.abs(a)}\\left(1-θ²+\\tfrac14θ⁴\\right)`, 'Replace each cosine.'), m(`=${poly(A, 0, C)}${a < 0 ? '-' : '+'}${fr(Math.abs(a), 4)}θ⁴`, 'Expand and collect.'), t('$θ$ is small, so $θ⁴$ is very small compared with $θ²$ and can be ignored.', 'Give the reason in words.'));
} },
{ id: 'small-frac', section: 'small', name: 'Approximate a fraction with multiple angles', level: 2, make(r) {
  const p = r.int(2, 8), q = r.int(2, 9), f = r.pick(['sin', 'tan']), h = 1e-4; must(near((1 - Math.cos(p * h)) / (h * FN[f](q * h)), p * p / (2 * q), 1e-4), 'fraction');
  return out(`Find the value that $\\dfrac{1-\\cos${p}θ}{θ\\${f}${q}θ}$ gets close to when $θ$ is small.`, `$${fr(p * p, 2 * q)}$`, m(`1-\\cos${p}θ≈½(${p}θ)²=${fr(p * p, 2)}θ²`, `Square the whole of $${p}θ$.`), m(`θ\\${f}${q}θ≈${q}θ²`, `$\\${f}${q}θ≈${q}θ$.`), m(`\\dfrac{${fr(p * p, 2)}θ²}{${q}θ²}=${fr(p * p, 2 * q)}`, 'The $θ²$ cancels.'));
} },
{ id: 'small-solve', section: 'small', name: 'Find a small approximate root', level: 3, make(r) {
  const a = 2 * r.int(1, 5), b = r.int(8, 30), c = a - r.int(1, 2); if (c <= 0) return this.make(r); // a cosθ - c = b sinθ
  const k = a - c, A = a / 2, x = (-b + Math.sqrt(b * b + 4 * A * k)) / (2 * A); if (x > 0.2) return this.make(r); /* keep the root small enough for the approximations to be good */ let lo = 0, hi = 0.5; for (let i = 0; i < 80; i++) { const z = (lo + hi) / 2; a * Math.cos(z) - c > b * Math.sin(z) ? lo = z : hi = z; } must(Math.abs(lo - x) < 0.002 && x > 0 && x < 0.3, 'root');
  return out(`Use small angle approximations to find an approximate solution, near 0, of $${a}\\cosθ=${c}+${b}\\sinθ$.`, `$θ≈${s3(x)}$`, m(`${a}\\left(1-½θ²\\right)=${c}+${b}θ`, 'Replace cosine and sine.'), m(`${sum([[A, 'θ²'], [b, 'θ'], [-k, '']])}=0`, 'Collect on one side.'), m(`θ=\\dfrac{-${b}+\\sqrt{${b}^2+${4 * A * k}}}{${2 * A}}=${s3(x)}`, 'The other root is negative and not small, so the approximations do not apply to it.'));
} },
];
