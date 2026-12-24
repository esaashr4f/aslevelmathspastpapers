// Fresh-number practice for “Trig identities”. Every answer is computed and tested inside make().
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
const CO = '\\operatorname{cosec}', s1 = v => v.toFixed(1);
const s3 = v => (Math.abs(v) >= 100 ? String(+v.toPrecision(3)) : v.toPrecision(3));
const TR = [[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 15, 17], [15, 8, 17], [7, 24, 25], [24, 7, 25], [20, 21, 29], [21, 20, 29]];
const neg = (n, d) => (n < 0 ? `\\left(${fr(n, d)}\\right)` : fr(n, d));
// all solutions of f(kx + c) = v for lo ≤ x ≤ hi, in degrees
const all = (f, v, k, c, lo, hi) => { const a = f === 'sin' ? asin(v) : f === 'cos' ? acos(v) : atan(v), b = f === 'sin' ? 180 - a : f === 'cos' ? -a : a + 180, S = []; for (let n = -4; n <= 12; n++) for (const q of [a, b]) { const x = (q + 360 * n - c) / k; if (x > lo - 1e-9 && x < hi + 1e-9 && !S.some(y => near(y, x, 1e-9))) S.push(x); } return S.sort((x, y) => x - y); };
const list = X => X.map(x => s1(x) + '°').join(',\\ ');

module.exports = [
{ id: 'recip-value', section: 'recip', name: 'Find sec, cosec or cot exactly', level: 1, make(r) {
  const [p, q, h] = r.pick(TR), ob = r.pick([0, 1]), s = ob ? -1 : 1, g = r.pick([0, 1]); must(p * p + q * q === h * h, 'triangle'); // sin = p/h, cos = s q/h
  must(near(1 + (q / p) ** 2, (h / p) ** 2), 'identity');
  return out(`The angle $θ$ is ${ob ? 'obtuse' : 'acute'} and $${g ? `\\sinθ=${fr(p, h)}` : `${CO}θ=${fr(h, p)}`}$. Find $\\secθ$ and $\\cotθ$ exactly.`, `$\\secθ=${fr(s * h, q)}$, $\\cotθ=${fr(s * q, p)}$`, ...(g ? [] : [m(`\\sinθ=${fr(p, h)}`, 'Turn cosec over.')]), m(`\\cos^2θ=1-\\left(${fr(p, h)}\\right)²=${fr(q * q, h * h)}`, '$\\sin^2θ+\\cos^2θ=1$.'), m(`\\cosθ=${fr(s * q, h)}`, ob ? 'Cosine is negative for an obtuse angle.' : 'Cosine is positive for an acute angle.'), m(`\\secθ=\\dfrac{1}{\\cosθ}=${fr(s * h, q)}`, 'Turn it over.'), m(`\\cotθ=\\dfrac{\\cosθ}{\\sinθ}=${fr(s * q, p)}`, 'Divide cosine by sine.'));
} },
{ id: 'recip-range', section: 'recip', name: 'Find the range of a sec or cosec graph', level: 2, make(r) {
  const a = r.nz(-9, 9), b = r.int(2, 9), f = r.pick(['\\sec', CO]); must(a - b < a + b && near(a + b / cos(0), a + b), 'range');
  return out(`Find the range of $y=${a}+${b}${f} x$.`, `$y≤${a - b}$ or $y≥${a + b}$`, m(`${f} x≤-1 or ${f} x≥1`, 'It is 1 divided by a number between $-1$ and $1$.'), m(`${b}${f} x≤-${b} or ${b}${f} x≥${b}`, `Multiply by ${b}.`), m(`y≤${a - b} or y≥${a + b}`, a < 0 ? `Subtract ${-a}. Keep two separate inequalities.` : `Add ${a}. Keep two separate inequalities.`));
} },
{ id: 'inverse-solve', section: 'inverse', name: 'Solve an equation with an inverse function', level: 2, make(r) {
  const [f, d, v, e] = r.pick([['arcsin', 6, .5, '\\frac12'], ['arccos', 3, .5, '\\frac12'], ['arctan', 4, 1, '1'], ['arcsin', 2, 1, '1']]), k = r.int(2, 6), a = r.int(2, 7), b = r.nz(-6, 6), F = { arcsin: Math.asin, arccos: Math.acos, arctan: Math.atan }[f], h = v === .5 ? 2 : 1, [n, q] = red(1 - h * b, h * a);
  must(near(k * F(a * n / q + b), k * Math.PI / d), 'solution'); const [kn, kd] = red(k, d), R = `${kn === 1 ? '' : kn}π`;
  return out(`Solve $${k}\\${f}(${sum([[a, 'x'], [b, '']])})=${kd === 1 ? R : `\\dfrac{${R}}{${kd}}`}$.`, `$x=${fr(n, q)}$`, m(`\\${f}(${sum([[a, 'x'], [b, '']])})=\\dfrac{π}{${d}}`, `Divide by ${k}.`), m(`${sum([[a, 'x'], [b, '']])}=\\${f.slice(3)}\\dfrac{π}{${d}}=${e}`, `Apply ${f.slice(3)} to both sides to undo the inverse.`), m(`x=${fr(n, q)}`, 'Solve for $x$.'));
} },
{ id: 'square-quad', section: 'squares', name: 'Solve a quadratic in sec or cosec', level: 2, make(r) {
  // (sec - p)(sec - q) = 0 written with tan²
  const p = r.int(2, 6), q = r.nz(-6, 6), g = r.pick([0, 1]); if (q === p || Math.abs(q) === 1 || p + q === 0) return this.make(r);
  const f = g ? CO : '\\sec', w = g ? '\\cot' : '\\tan', o = g ? 'sin' : 'cos', S = [...all(o, 1 / p, 1, 0, 0, 360), ...all(o, 1 / q, 1, 0, 0, 360)].sort((x, y) => x - y), c = p * q + 1;
  must(S.length === 4 && S.every(x => { const z = 1 / (g ? sin(x) : cos(x)); return near(z * z - 1 + c, (p + q) * z, 1e-6); }), 'roots');
  return out(`Solve $${w}^2x=${sum([[p + q, f + ' x'], [-c, '']])}$ for $0°<x<360°$. Give answers to 1 decimal place.`, `$x=${list(S)}$`, m(`${f}^2x-1=${sum([[p + q, f + ' x'], [-c, '']])}`, `Replace $${w}^2x$ with $${f}^2x-1$.`), m(`${f}^2x${p + q > 0 ? '-' : '+'}${Math.abs(p + q) === 1 ? '' : Math.abs(p + q)}${f} x${p * q < 0 ? '-' : '+'}${Math.abs(p * q)}=0`, 'Collect on one side.'), m(`(${f} x-${p})(${f} x${q < 0 ? '+' : '-'}${Math.abs(q)})=0`, 'Factorise.'), m(`\\${o} x=${fr(1, p)} or \\${o} x=${fr(1, q)}`, 'Turn both over. Both are possible, because they are between $-1$ and $1$.'), m(`x=${list(S)}`, 'Find two angles from each.'));
} },
{ id: 'tan-quad', section: 'squares', name: 'Divide by cos to get a quadratic in tan', level: 3, make(r) {
  // a sec²x = b tan x + c with roots tan = p, q : a t² - b t + (a-c) = 0
  const a = 1, p = r.int(1, 6), q = r.nz(-6, 6); if (p === q || p + q === 0) return this.make(r); const b = p + q, c = a - p * q; if (c === 0) return this.make(r);
  const S = [...all('tan', p, 1, 0, 0, 180), ...all('tan', q, 1, 0, 0, 180)].sort((x, y) => x - y); must(S.length === 2 && S.every(x => near(1 / cos(x), b * sin(x) + c * cos(x), 1e-6)), 'roots');
  return out(`Show that $\\sec x=${sum([[b, '\\sin x'], [c, '\\cos x']])}$ can be written as $${sum([[1, '\\tan^2x'], [-b, '\\tan x'], [p * q, '']])}=0$. Hence solve it for $0°<x<180°$, to 1 decimal place.`, `$x=${list(S)}$`, m(`\\sec^2x=${sum([[b, '\\tan x'], [c, '']])}`, 'Divide every term by $\\cos x$, which is not 0.'), m(`1+\\tan^2x=${sum([[b, '\\tan x'], [c, '']])}`, '$\\sec^2x=1+\\tan^2x$.'), m(`${sum([[1, '\\tan^2x'], [-b, '\\tan x'], [p * q, '']])}=0`, 'Collect. This is the printed line.'), m(`(\\tan x-${p})(\\tan x${q < 0 ? '+' : '-'}${Math.abs(q)})=0`, 'Factorise.'), m(`x=${list(S)}`, 'One angle from each in this interval. Add $180°$ to a negative one.'));
} },
{ id: 'sum-exact', section: 'usesum', name: 'Find the sine, cosine or tangent of a sum exactly', level: 2, make(r) {
  const [a, b, h] = r.pick(TR), [c, d, k] = r.pick(TR); if (h === k) return this.make(r); const ob = r.pick([1, -1]), sg = r.pick([1, -1]), f = r.pick(['sin', 'cos']); // B obtuse if ob = -1
  const A = asin(a / h), B = ob > 0 ? asin(c / k) : 180 - asin(c / k), n = f === 'sin' ? a * d * ob + sg * b * c : b * d * ob - sg * a * c; must(near((f === 'sin' ? sin : cos)(A + sg * B), n / (h * k), 1e-9), 'sum');
  const o = sg > 0 ? '+' : '-', op = sg > 0 ? '-' : '+', cb = neg(d * ob, k);
  return out(`$A$ is acute with $\\sin A=${fr(a, h)}$. $B$ is ${ob > 0 ? 'acute' : 'obtuse'} with $\\sin B=${fr(c, k)}$. Find $\\${f}(A${o}B)$ exactly.`, `$${fr(n, h * k)}$`, m(`\\cos A=${fr(b, h)},\\qquad\\cos B=${fr(d * ob, k)}`, ob > 0 ? 'Both angles are acute, so both cosines are positive.' : 'Cosine is negative for the obtuse angle.'), m(f === 'sin' ? `\\sin(A${o}B)=\\sin A\\cos B${o}\\cos A\\sin B` : `\\cos(A${o}B)=\\cos A\\cos B${op}\\sin A\\sin B`, 'Copy the formula from the booklet.'), m(f === 'sin' ? `=${fr(a, h)}×${cb}${o}${fr(b, h)}×${fr(c, k)}` : `=${fr(b, h)}×${cb}${op}${fr(a, h)}×${fr(c, k)}`, 'Put in the four values.'), m(`=${fr(n, h * k)}`, 'Combine.'));
} },
{ id: 'line-angle', section: 'usesum', name: 'Find tan of the angle between two lines', level: 2, make(r) {
  const p = r.int(2, 7), a = r.int(1, 4), b = r.int(2, 5), [n, d] = red(a, b); if (d === 1 || n / d >= p) return this.make(r);
  const [N, K] = red(p * d - n, d + p * n); must(near(tan(atan(p) - atan(n / d)), N / K, 1e-9), 'angle');
  return out(`Find the exact value of the tangent of the acute angle between $y=${p}x$ and $y=${fr(n, d)}x$.`, `$${fr(N, K)}$`, m(`\\tan P=${p},\\qquad\\tan Q=${fr(n, d)}`, 'A gradient is tan of the angle with the $x$-axis.'), m(`\\tan(P-Q)=\\dfrac{${p}-\\frac{${n}}{${d}}}{1+${p}×\\frac{${n}}{${d}}}`, 'The angle between them is the difference. Use the tan formula.'), m(`=${fr(N, K)}`, `Multiply top and bottom by ${d}.`));
} },
{ id: 'shift-eq', section: 'usesum', name: 'Turn a shifted equation into tan x', level: 3, make(r) {
  const k = r.int(2, 9), f = r.pick(['sin', 'cos']), g = r.pick([30, 60]), h = g === 30; // f(x+g) = k * other-pure function: sin(x+g)=k cos x ; cos(x-g)=k sin x
  // sin(x+30)=k cos x: (√3/2) s = (k-1/2) c ; sin(x+60): ½ s=(k-√3/2)c ; cos(x-30): √3/2 c=(k-½)s ; cos(x-60): ½c=(k-√3/2)s
  const S = h ? '\\tfrac{√3}{2}' : '\\tfrac12', T = h ? '\\tfrac12' : '\\tfrac{√3}{2}', t = h ? (2 * k - 1) / Math.sqrt(3) : 2 * k - Math.sqrt(3), v = f === 'sin' ? t : 1 / t, x = atan(v);
  must(near(f === 'sin' ? sin(x + g) : cos(x - g), k * (f === 'sin' ? cos(x) : sin(x)), 1e-9), 'tan');
  const n = 2 * k - 1, e = f === 'sin' ? (h ? `\\dfrac{${n}}{√3}` : `${2 * k}-√3`) : h ? `\\dfrac{√3}{${n}}` : `\\dfrac{1}{${2 * k}-√3}`;
  const last = f === 'sin' ? (h ? (n % 3 ? `\\dfrac{${n}√3}{3}` : `${n === 3 ? '' : n / 3}√3`) : null) : h ? null : `\\dfrac{${2 * k}+√3}{${4 * k * k - 3}}`;
  const lastv = f === 'sin' ? (h ? n * Math.sqrt(3) / 3 : v) : h ? v : (2 * k + Math.sqrt(3)) / (4 * k * k - 3); must(near(lastv, v, 1e-9), 'rationalised');
  const A = f === 'sin' ? '\\sin x' : '\\cos x', B = f === 'sin' ? '\\cos x' : '\\sin x';
  return out(`Given that $\\${f}(x${f === 'sin' ? '+' : '-'}${g}°)=${k}\\${f === 'sin' ? 'cos' : 'sin'} x$, find $\\tan x$ exactly, with no root on the bottom.`, `$\\tan x=${last || e}$`, m(`${S}${A}+${T}${B}=${k}${B}`, 'Expand with the booklet formula and put in the exact values.'), m(h ? `√3${A}+${B}=${2 * k}${B}` : `${A}+√3${B}=${2 * k}${B}`, 'Multiply by 2.'), m(h ? `√3${A}=${n}${B}` : `${A}=(${2 * k}-√3)${B}`, 'Collect like terms.'), m(`\\tan x=${e}`, 'Divide to get $\\frac{\\sin x}{\\cos x}$.'), ...(last ? [m(`\\tan x=${last}`, 'Rationalise the denominator.')] : []));
} },
{ id: 'double-exact', section: 'double', name: 'Find exact double angles', level: 1, make(r) {
  const [a, b, h] = r.pick(TR), ob = r.pick([1, -1]), A = ob > 0 ? asin(a / h) : 180 - asin(a / h), S = 2 * a * b * ob, C2 = b * b - a * a; must(near(sin(2 * A), S / (h * h), 1e-9) && near(cos(2 * A), C2 / (h * h), 1e-9), 'double');
  return out(`$A$ is ${ob > 0 ? 'acute' : 'obtuse'} and $\\sin A=${fr(a, h)}$. Find $\\sin2A$ and $\\cos2A$ exactly.`, `$\\sin2A=${fr(S, h * h)}$, $\\cos2A=${fr(C2, h * h)}$`, m(`\\cos A=${fr(ob * b, h)}`, ob > 0 ? 'Positive for an acute angle.' : 'Negative for an obtuse angle.'), m(`\\sin2A=2×${fr(a, h)}×${neg(ob * b, h)}=${fr(S, h * h)}`, '$\\sin2A=2\\sin A\\cos A$.'), m(`\\cos2A=1-2×\\left(${fr(a, h)}\\right)²=${fr(C2, h * h)}`, '$\\cos2A=1-2\\sin^2A$.'));
} },
{ id: 'double-eq', section: 'double', name: 'Solve an equation with cos 2x', level: 2, make(r) {
  // a cos2x + b f x + c = 0 from (n f - p)(f - q)=0, one factor impossible or not
  const n = r.int(2, 5), p = r.nz(-n + 1, n - 1), q = r.nz(-3, 3), f = r.pick(['sin', 'cos']); if (gcd(n, p) > 1 || (n * q + p) === 0) return this.make(r);
  // 2[n f² - (nq+p) f + pq] = 0 ; sin: 2f² = 1-cos2x ; cos: 2f² = 1+cos2x
  const s = f === 'sin' ? -1 : 1, B = -2 * (n * q + p) * s, K = (2 * p * q + n) * s, F = f === 'sin' ? sin : cos; // n cos2x + B f + K = 0
  const X = [...all(f, p / n, 1, 0, 0, 360), ...(Math.abs(q) === 1 ? all(f, q, 1, 0, 0, 360) : [])].sort((x, y) => x - y); must(X.length >= 2 && X.every(x => near(n * cos(2 * x) + B * F(x) + K, 0, 1e-7)), 'roots');
  const g = `\\${f} x`, L = sum([[n, '\\cos2x'], [B, g], [K, '']]);
  return out(`Solve $${L}=0$ for $0°≤x≤360°$. Give answers to 1 decimal place.`, `$x=${list(X)}$`, m(f === 'sin' ? '\\cos2x=1-2\\sin^2x' : '\\cos2x=2\\cos^2x-1', `Choose the form with only ${f === 'sin' ? 'sine' : 'cosine'}.`), m(`${sum([[n, g.replace(' x', '^2x')], [-(n * q + p), g], [p * q, '']])}=0`, `Collect, and divide by ${f === 'sin' ? '$-2$' : '2'}.`), m(`(${n}${g}${p < 0 ? '+' : '-'}${Math.abs(p)})(${g}${q < 0 ? '+' : '-'}${Math.abs(q)})=0`, 'Factorise.'), m(`${g}=${fr(p, n)} or ${g}=${q}`, Math.abs(q) > 1 ? `$${g}=${q}$ is impossible, because ${f === 'sin' ? 'sine' : 'cosine'} is between $-1$ and $1$.` : 'Both are possible.'), m(`x=${list(X)}`, 'List every angle in the interval.'));
} },
{ id: 'factor-eq', section: 'double', name: 'Factorise an equation with sin 2x', level: 2, make(r) {
  const a = r.int(2, 9), b = r.int(1, 2 * a - 1), f = r.pick(['sin', 'cos']), o = f === 'sin' ? 'cos' : 'sin'; if (gcd(a, b) > 1) return this.make(r); // a sin2x = b f x
  const F = f === 'sin' ? sin : cos, X = [...all(f, 0, 1, 0, 0, 360), ...all(o, b / (2 * a), 1, 0, 0, 360)].sort((x, y) => x - y); must(X.length >= 4 && X.every(x => near(a * sin(2 * x), b * F(x), 1e-7)), 'roots');
  return out(`Solve $${a}\\sin2x=${b === 1 ? '' : b}\\${f} x$ for $0°≤x≤360°$. Give answers to 1 decimal place.`, `$x=${list(X)}$`, m(`${2 * a}\\sin x\\cos x-${b === 1 ? '' : b}\\${f} x=0`, 'Use $\\sin2x=2\\sin x\\cos x$ and bring everything to one side.'), m(`\\${f} x(${2 * a}\\${o} x-${b})=0`, `Factorise. Do not cancel $\\${f} x$.`), m(`\\${f} x=0 or \\${o} x=${fr(b, 2 * a)}`, 'Either factor can be 0.'), m(`x=${list(X)}`, 'List the solutions from both.'));
} },
{ id: 'half-tan', section: 'double', name: 'Find an exact tan from tan of twice the angle', level: 3, make(r) {
  const n = r.nz(-9, 9), d = r.int(1, 8), ob = r.pick([0, 1]); if (gcd(n, d) > 1) return this.make(r); // 2t/(1-t²)=n/d → n t² + 2d t - n = 0
  const Q = d * d + n * n; let o = 1, i = Q; for (let k = 2; k * k <= i; k++) while (i % (k * k) === 0) { i /= k * k; o *= k; }
  const R = Math.sqrt(Q), t1 = (-d + R) / n, t2 = (-d - R) / n, t = (ob ? t1 < 0 : t1 > 0) ? t1 : t2, sg = t === t1 ? 1 : -1; must(near(2 * t / (1 - t * t), n / d, 1e-8) && (ob ? t < 0 : t > 0), 'tan');
  // t = (-d + sg o√i)/n
  const N = n < 0 ? -1 : 1, D1 = Math.abs(n), e0 = -d * N, e1 = sg * o * N, w = i === 1 ? null : gcd(gcd(e0, e1), D1);
  let ans; if (i === 1) ans = fr(e0 + e1, D1); else { const x = e0 / w, y = e1 / w, z = D1 / w, top = `${x}${y < 0 ? '-' : '+'}${Math.abs(y) === 1 ? '' : Math.abs(y)}√{${i}}`; ans = z === 1 ? top : `\\dfrac{${top}}{${z}}`; must(near((x + y * Math.sqrt(i)) / z, t, 1e-9), 'surd'); }
  return out(`$θ$ is ${ob ? 'obtuse' : 'acute'} and $\\tan2θ=${fr(n, d)}$. Find $\\tanθ$ exactly.`, `$\\tanθ=${ans}$`, m(`\\dfrac{2t}{1-t²}=${fr(n, d)}`, 'Let $t=\\tanθ$.'), m(`${sum([[Math.abs(n), 't²'], [2 * d * N, 't'], [-Math.abs(n), '']])}=0`, 'Multiply out and collect.'), m(`t=${t1.toFixed(3)}… or t=${t2.toFixed(3)}…`, 'Use the quadratic formula, and keep the exact forms. The decimals show the signs.'), m(`\\tanθ=${ans}`, ob ? 'The angle is obtuse, so tan is negative. Reject the positive root.' : 'The angle is acute, so tan is positive. Reject the negative root.'));
} },
{ id: 'cubic', section: 'triple', name: 'Use a triple angle on a cubic', level: 3, make(r) {
  const k = r.pick([1, 2, 4]), c = r.pick([1, -1]), f = r.pick(['cos', 'sin']); // cos3θ = 4x³-3x = c/2 ; sin3θ = 3x-4x³ = c/2
  const F = f === 'cos' ? cos : sin, A = f === 'cos' ? (c > 0 ? [20, 100, 140] : [40, 80, 160]) : (c > 0 ? [10, 50, 250] : [70, 190, 230]), g = x => (f === 'cos' ? 4 * x ** 3 - 3 * x : 3 * x - 4 * x ** 3) - c / 2; must(A.every(a => near(g(F(a)), 0, 1e-9)), 'roots');
  const s = f === 'cos' ? 1 : -1, eq = sum([[8 * k, 'x³'], [-6 * k, 'x'], [-c * s * k, '']]); must(A.every(a => near(8 * F(a) ** 3 - 6 * F(a) - c * s, 0, 1e-9)), 'cubic');
  const id = f === 'cos' ? '\\cos3θ=4\\cos^3θ-3\\cosθ' : '\\sin3θ=3\\sinθ-4\\sin^3θ', B = all(f, c / 2, 3, 0, 0, f === 'cos' ? 180 : 260), h = (c < 0 ? '-' : '') + '\\tfrac12';
  return out(`Use $${id}$ to solve $${eq}=0$. Give the three roots to 3 decimal places.`, `$x=${A.map(a => F(a).toFixed(3)).join(',\\ ')}$`, m(f === 'cos' ? `4x³-3x=${h}` : `3x-4x³=${h}`, `Divide by ${2 * k} and rearrange to match the identity.`), m(`x=\\${f}θ⇒\\${f}3θ=${h}`, 'Replace the whole left-hand side.'), m(`θ=${B.map(b => Math.round(b) + '°').join(',\\ ')}`, 'List the values of $3θ$, then divide by 3.'), m(`x=${A.map(a => `\\${f}${a}°`).join(',\\ ')}`, 'These give three different values. A cubic has no more than three roots.'));
} },
{ id: 'harmonic', section: 'harmonic', name: 'Write a sum as a single wave', level: 1, make(r) {
  const a = r.int(1, 12), b = r.int(1, 12), F = r.int(0, 3), k = r.pick(['', '2', '3']), rad = r.pick([0, 1]); if (gcd(a, b) > 1) return this.make(r);
  // 0: a sin+b cos=R sin(+), 1: a sin-b cos=R sin(-), 2: a cos+b sin=R cos(-), 3: a cos-b sin=R cos(+)
  const f = F < 2 ? 'sin' : 'cos', o = F < 2 ? 'cos' : 'sin', sg = F % 2 ? '-' : '+', in_ = F === 0 || F === 3 ? '+' : '-', R = Math.hypot(a, b), al = atan(b / a), G = f === 'sin' ? sin : cos, H = o === 'sin' ? sin : cos;
  for (const x of [13, 77, 200]) must(near(a * G(x) + (sg === '+' ? 1 : -1) * b * H(x), R * G(x + (in_ === '+' ? 1 : -1) * al), 1e-9), 'form');
  const th = k + 'θ', A = rad ? (al * D).toPrecision(3) : s1(al) + '°', RR = Number.isInteger(R) ? `${R}` : `√{${a * a + b * b}}`, co = (n, v) => (n === 1 ? '' : n) + v;
  return out(`Write $${co(a, `\\${f}${th}`)}${sg}${co(b, `\\${o}${th}`)}$ in the form $R\\${f}(${th}${in_}α)$, where $R>0$ and $${rad ? '0<α<\\frac{π}{2}' : '0°<α<90°'}$. Give $α$ to ${rad ? '3 significant figures' : '1 decimal place'}.`, `$${RR}\\${f}(${th}${in_}${A})$`, m(f === 'sin' ? `R\\sin${th}\\cosα${in_}R\\cos${th}\\sinα` : `R\\cos${th}\\cosα${in_ === '+' ? '-' : '+'}R\\sin${th}\\sinα`, 'Expand the form you want.'), m(`R\\cosα=${a},\\qquad R\\sinα=${b}`, 'Match the numbers. Keep the $R$.'), m(`R=\\sqrt{${a}^2+${b}^2}=${RR}`, 'Square and add.'), m(`\\tanα=${fr(b, a)}⇒α=${A}`, `Divide. ${rad ? 'The interval for $α$ is in radians.' : 'The interval for $α$ is in degrees.'}`));
} },
{ id: 'harm-solve', section: 'useharmonic', name: 'Solve a sin θ + b cos θ = c', level: 2, make(r) {
  const a = r.int(1, 9), b = r.int(1, 9), R = Math.hypot(a, b), c = r.nz(-Math.floor(R - .3), Math.floor(R - .3)); if (gcd(a, b) > 1 || c === b) return this.make(r);
  const al = atan(b / a), X = all('sin', c / R, 1, al, 0, 360); if (X.some(x => x < .5 || x > 359.5)) return this.make(r); must(X.length === 2 && X.every(x => near(a * sin(x) + b * cos(x), c, 1e-8)), 'roots');
  const RR = Number.isInteger(R) ? `${R}` : `√{${a * a + b * b}}`, co = (n, v) => (n === 1 ? '' : n) + v;
  return out(`Solve $${co(a, '\\sinθ')}+${co(b, '\\cosθ')}=${c}$ for $0°<θ<360°$. Give answers to 1 decimal place.`, `$θ=${list(X)}$`, m(`${co(a, '\\sinθ')}+${co(b, '\\cosθ')}=${RR}\\sin(θ+${al.toFixed(2)}°)`, `$R\\cosα=${a}$ and $R\\sinα=${b}$.`), m(`\\sin(θ+${al.toFixed(2)}°)=\\dfrac{${c}}{${RR}}`, 'Divide by $R$.'), m(`${al.toFixed(2)}°<θ+${al.toFixed(2)}°<${(360 + al).toFixed(2)}°`, 'Change the interval to match the bracket.'), m(`θ+${al.toFixed(2)}°=${X.map(x => (x + al).toFixed(2) + '°').join(',\\ ')}`, `Start from $\\sin^{-1}$ of the value, which is $${asin(c / R).toFixed(2)}°$. Use $180°$ minus it as well, and add $360°$ where you need to.`), m(`θ=${list(X)}`, 'Subtract the shift, then round.'));
} },
{ id: 'harm-max', section: 'useharmonic', name: 'Find greatest and least values', level: 2, make(r) {
  const a = r.int(1, 9), b = r.int(1, 9), k = r.int(1, 4), R2 = a * a + b * b, c = r.int(Math.ceil(Math.sqrt(R2)) + 1, 20); if (gcd(a, b) > 1) return this.make(r);
  const R = Math.sqrt(R2), al = Math.atan(b / a), x1 = al / k, x2 = (al + Math.PI) / k, y = x => c + a * Math.cos(k * x) + b * Math.sin(k * x); must(near(y(x1), c + R) && near(y(x2), c - R), 'extremes');
  const RR = Number.isInteger(R) ? `${R}` : `√{${R2}}`, kx = `${k === 1 ? '' : k}x`, co = (n, v) => (n === 1 ? '' : n) + v, V = s => (Number.isInteger(R) ? c + s * R : `${c}${s > 0 ? '+' : '-'}${RR}`);
  return out(`$y=${c}+${co(a, `\\cos ${kx}`)}+${co(b, `\\sin ${kx}`)}$, with $x$ in radians. Find the greatest and least values of $y$, and the smallest positive $x$ for each.`, `Greatest $${V(1)}$ at $x=${s3(x1)}$, least $${V(-1)}$ at $x=${s3(x2)}$`, m(`${co(a, `\\cos ${kx}`)}+${co(b, `\\sin ${kx}`)}=${RR}\\cos(${kx}-${al.toFixed(4)})`, `$R\\cosα=${a}$ and $R\\sinα=${b}$, in radians.`), m(`\\text{greatest}=${c}+${RR}`, 'The cosine is at most 1.'), m(`${kx}-${al.toFixed(4)}=0⇒x=${s3(x1)}`, 'Cosine is 1 at 0.'), m(`\\text{least}=${c}-${RR}`, 'The cosine is at least $-1$.'), m(`${kx}-${al.toFixed(4)}=π⇒x=${s3(x2)}`, 'Cosine is $-1$ at $π$.'));
} },
{ id: 'prove', section: 'proofs', name: 'Prove an identity', level: 3, make(r) {
  const a = r.int(1, 5), k = r.int(1, 3), T = `${k === 1 ? '' : k}θ`, T2 = `${2 * k}θ`, w = r.int(0, 4), A = a === 1 ? '' : a, ok = (f, g) => [17, 31, 52].forEach(x => must(near(f(x), g(x), 1e-8), 'identity')); const s = `\\sin${T}`, c = `\\cos${T}`;
  const end = 'This is the right-hand side, so the identity is proved.';
  if (w === 0) { ok(x => a * sin(2 * k * x) / (1 + cos(2 * k * x)), x => a * tan(k * x)); return out(`Prove that $\\dfrac{${A}\\sin${T2}}{1+\\cos${T2}}≡${A}\\tan${T}$.`, 'See the steps.', m(`\\text{LHS}=\\dfrac{${2 * a}${s}${c}}{1+(2\\cos^2${T}-1)}`, 'Halve the angles. This form of cosine removes the 1.'), m(`=\\dfrac{${2 * a}${s}${c}}{2\\cos^2${T}}`, 'Collect the bottom.'), m(`=\\dfrac{${A}${s}}{${c}}`, `Cancel $2${c}$.`), m(`=${A}\\tan${T}=\\text{RHS}`, end)); }
  if (w === 1) { ok(x => a * (1 / sin(k * x) - sin(k * x)), x => a * cos(k * x) / tan(k * x)); return out(`Prove that $${A}${CO}${T}-${A}${s}≡${A}${c}\\cot${T}$.`, 'See the steps.', m(`\\text{LHS}=\\dfrac{${a}}{${s}}-${A}${s}`, 'Write cosec with sine.'), m(`=\\dfrac{${a}-${A}\\sin^2${T}}{${s}}`, 'Use one denominator.'), m(`=\\dfrac{${A}\\cos^2${T}}{${s}}`, `$1-\\sin^2${T}=\\cos^2${T}$.`), m(`=${A}${c}×\\dfrac{${c}}{${s}}=${A}${c}\\cot${T}=\\text{RHS}`, end)); }
  if (w === 2) { ok(x => a * cos(2 * k * x) / (cos(k * x) - sin(k * x)), x => a * (cos(k * x) + sin(k * x))); return out(`Prove that $\\dfrac{${A}\\cos${T2}}{${c}-${s}}≡${A === '' ? `${c}+${s}` : `${A}(${c}+${s})`}$.`, 'See the steps.', m(`\\text{LHS}=\\dfrac{${A}(\\cos^2${T}-\\sin^2${T})}{${c}-${s}}`, 'Halve the angle. The bottom suggests this form.'), m(`=\\dfrac{${A}(${c}-${s})(${c}+${s})}{${c}-${s}}`, 'Difference of two squares. Show the factors.'), m(`=${A === '' ? `${c}+${s}` : `${A}(${c}+${s})`}=\\text{RHS}`, 'Cancel the common factor. ' + end)); }
  if (w === 3) { ok(x => a / (1 - cos(k * x)) + a / (1 + cos(k * x)), x => 2 * a / sin(k * x) ** 2); return out(`Prove that $\\dfrac{${a}}{1-${c}}+\\dfrac{${a}}{1+${c}}≡${2 * a}${CO}^2${T}$.`, 'See the steps.', m(`\\text{LHS}=\\dfrac{${A}(1+${c})+${A}(1-${c})}{(1-${c})(1+${c})}`, 'Use one denominator.'), m(`=\\dfrac{${2 * a}}{1-\\cos^2${T}}`, 'The cosines on the top cancel. The bottom is a difference of two squares.'), m(`=\\dfrac{${2 * a}}{\\sin^2${T}}`, `$1-\\cos^2${T}=\\sin^2${T}$.`), m(`=${2 * a}${CO}^2${T}=\\text{RHS}`, end)); }
  ok(x => a * (1 / cos(k * x) - 1) * (1 / cos(k * x) + 1), x => a * tan(k * x) ** 2); return out(`Prove that $${A}(\\sec${T}-1)(\\sec${T}+1)≡\\dfrac{${A}\\sin^2${T}}{\\cos^2${T}}$.`, 'See the steps.', m(`\\text{LHS}=${A === '' ? `\\sec^2${T}-1` : `${A}(\\sec^2${T}-1)`}`, 'Difference of two squares.'), m(`=${A}\\tan^2${T}`, `$\\sec^2${T}=1+\\tan^2${T}$.`), m(`=\\dfrac{${A}\\sin^2${T}}{\\cos^2${T}}=\\text{RHS}`, end));
} },
{ id: 'components', section: 'context', name: 'Add two forces', level: 2, make(r) {
  const P = r.int(3, 15), Q = r.int(3, 15), a = 5 * r.int(2, 16), b = 5 * r.int(19, 34), n = P * cos(a) + Q * cos(b), e = P * sin(a) + Q * sin(b), R = Math.hypot(n, e); if (Math.abs(n) < .5) return this.make(r);
  const t = Math.atan2(e, n) / D, u = atan(e / Math.abs(n)), B = Math.round(t); must(near(R * R, P * P + Q * Q + 2 * P * Q * cos(b - a), 1e-9) && t > a && t < b, 'resultant'); const z = v => String(v).padStart(3, '0');
  return out(`Forces of ${P} N on a bearing of $${z(a)}°$ and ${Q} N on a bearing of $${z(b)}°$ act at a point. Find the size and bearing of the resultant.`, `$${s3(R)}$ N on a bearing of $${z(B)}°$`, m(`\\text{north: }${P}\\cos${a}°-${Q}\\cos${180 - b}°=${n.toFixed(4)}…`, `The second force points partly south, at $${180 - b}°$ from south.`), m(`\\text{east: }${P}\\sin${a}°+${Q}\\sin${180 - b}°=${e.toFixed(4)}…`, 'Both forces have a part to the east.'), m(`\\sqrt{(${n.toFixed(4)})²+(${e.toFixed(4)})²}=${s3(R)}`, 'Pythagoras.'), m(`\\tan^{-1}\\dfrac{${e.toFixed(4)}}{${Math.abs(n).toFixed(4)}}=${s1(u)}°`, n > 0 ? 'This is measured from north, so it is the bearing.' : `The total points south of east. This angle is from south, so the bearing is $180°-${s1(u)}°$.`));
} },
{ id: 'balance', section: 'context', name: 'Balance forces with a double angle', level: 3, make(r) {
  const p = r.int(2, 15), q = r.int(4, 25); if (q <= p || gcd(p, q) > 1) return this.make(r); // p cosθ = q cos2θ, so 2q c² - p c - q = 0
  const N = p * p + 8 * q * q, c = (p + Math.sqrt(N)) / (4 * q), c2 = (p - Math.sqrt(N)) / (4 * q), th = acos(c), W = p * sin(th) + q * sin(2 * th); must(near(p * cos(th), q * cos(2 * th), 1e-9) && th > 0 && 2 * th < 90 && c2 < 0, 'balance');
  return out(`A lamp of weight $W$ N hangs at rest from two wires. One pulls up and to the left with ${p} N, at $θ$ above the horizontal. The other pulls up and to the right with ${q} N, at $2θ$ above the horizontal. Both angles are acute. Find $θ$ to 1 decimal place and $W$ to 3 significant figures.`, `$θ=${s1(th)}°$, $W=${s3(W)}$`, m(`${p}\\cosθ=${q}\\cos2θ`, 'Balance the horizontal parts.'), m(`${2 * q}\\cos^2θ-${p}\\cosθ-${q}=0`, 'Use $\\cos2θ=2\\cos^2θ-1$ and collect.'), m(`\\cosθ=\\dfrac{${p}±\\sqrt{${p}^2+4×${2 * q}×${q}}}{${4 * q}}=${c.toFixed(4)}… or ${c2.toFixed(4)}…`, 'The quadratic formula.'), m(`θ=${th.toFixed(3)}…°=${s1(th)}°`, 'The angle is acute, so reject the negative cosine.'), m(`W=${p}\\sinθ+${q}\\sin2θ=${s3(W)}`, 'Balance the vertical parts, with the full value of $θ$.'));
} },
];
