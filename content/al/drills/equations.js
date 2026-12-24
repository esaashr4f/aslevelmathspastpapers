// Fresh-number practice for "Simultaneous equations and inequalities". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const poly = (cs, v = 'x') => sum(cs.map((c, i) => { const p = cs.length - 1 - i; return [c, p === 0 ? '' : p === 1 ? v : `${v}^${p}`]; }));
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const br = v => (v < 0 ? `(${v})` : `${v}`);
const sg = v => (v < 0 ? `-${-v}` : `+${v}`);
const val = (cs, x) => cs.reduce((s, c) => s * x + c, 0);
const lin = (a, b, v = 'x') => `(${poly([a, b], v)})`;
const mul = (p, q) => { const o = Array(p.length + q.length - 1).fill(0); p.forEach((a, i) => q.forEach((b, j) => { o[i + j] += a * b; })); return o; };
const two = (a, b, va = 'x', vb = 'y') => sum([[a, va], [b, vb]]);

module.exports = [
{ id: 'eliminate', section: 'linear-pair', name: 'Solve two linear equations', level: 1, make(r) {
  const x = r.nz(-5, 6), y = r.nz(-5, 6), a = r.int(1, 5), b = r.int(1, 4), k = r.int(2, 3), c = r.int(1, 7), d = b * k; if (a * k + c === 0) return this.make(r);
  const e = a * x + b * y, f = c * x - d * y, S = a * k + c; must(S * x === e * k + f, 'sum');
  return { q: `Solve $${two(a, b)}=${e}$ and $${two(c, -d)}=${f}$.`, a: `$x=${x},\\ y=${y}$`,
    steps: [m(`${two(a * k, b * k)}=${e * k}`, `Multiply every term of the first equation by ${k}, so the $y$ terms match.`), m(`${S}x=${br(e * k)}+${br(f)}=${e * k + f}`, 'Add the equations. The $y$ terms cancel.'), m(`x=${x}`, `Divide by ${S}.`), m(`${b === 1 ? '' : b}y=${e}-${br(a * x)}=${b * y}${b === 1 ? '' : `\\ \\Rightarrow\\ y=${y}`}`, 'Put $x$ into the first equation. Check in the second.')] };
} },
{ id: 'line-circle', section: 'line-curve', name: 'Solve a line and a circle', level: 2, make(r) {
  const k = r.pick([-2, -1, 1, 2]), x1 = r.int(-5, 5), s = 1 + k * k, c = r.nz(-6, 6), y1 = k * x1 + c, R = x1 * x1 + y1 * y1; const x2 = red(-2 * k * c - s * x1, s), X2 = x2[0] / x2[1], y2 = red(k * x2[0] + c * x2[1], x2[1]); if (near(X2, x1) || R === 0) return this.make(r); must(near(X2 ** 2 + (y2[0] / y2[1]) ** 2, R), 'on circle');
  const L = poly([k, c]), f = [s, 2 * k * c, c * c - R];
  return { q: `Solve $y=${L}$ and $x^2+y^2=${R}$. Show your method.`, a: `$x=${x1},\\ y=${y1}$, or $x=${fr(...x2)},\\ y=${fr(...y2)}$`,
    steps: [m(`x^2+(${L})^2=${R}`, `Put $${L}$ in place of $y$, in a bracket.`), m(`x^2+${poly([k * k, 2 * k * c, c * c])}=${R}`, `The middle term is $2\\times ${k < 0 ? `(${sum([[k, 'x']])})` : sum([[k, 'x']])}\\times${br(c)}$.`), m(`${poly(f)}=0`, 'Collect terms and get 0 on one side.'), m(`x=${x1}\\ \\text{ or }\\ x=${fr(...x2)}`, 'Solve by factorising or with the formula, and show it.'), m(`x=${x1}:\\ y=${y1},\\qquad x=${fr(...x2)}:\\ y=${fr(...y2)}`, 'Use the linear equation to find each partner.')] };
} },
{ id: 'line-product', section: 'line-curve', name: 'Solve a line with a product of the unknowns', level: 3, make(r) {
  const x1 = r.nz(-6, 6), y1 = r.nz(-6, 6), S = x1 + 2 * y1, y2n = S - 2 * y1, P = x1 * y1; // x = S-2y ; y(S-2y)=P ; 2y^2 - S y + P = 0 ; roots y1 and x1/2
  if (x1 === 2 * y1 || S === 0) return this.make(r); const y2 = red(x1, 2), x2 = 2 * y1; must(y2n === x1 && near(x2 * y2[0] / y2[1], P) && near(x2 + 2 * y2[0] / y2[1], S), 'pair');
  return { q: `Solve $x+2y=${S}$ and $xy=${P}$.`, a: `$x=${x1},\\ y=${y1}$, or $x=${x2},\\ y=${fr(...y2)}$`,
    steps: [m(`x=${S}-2y`, 'Make $x$ the subject, which avoids fractions.'), m(`y(${S}-2y)=${P}`, 'Substitute it into the other equation.'), m(`${poly([2, -S, P], 'y')}=0`, 'Expand and get 0 on one side, with $y^2$ positive.'), m(`${lin(1, -y1, 'y')}${lin(2, -x1, 'y')}=0`, 'Factorise.'), m(`y=${y1}:\\ x=${x1},\\qquad y=${fr(...y2)}:\\ x=${x2}`, 'Use the linear equation for each partner.')] };
} },
{ id: 'two-curves', section: 'meeting', name: 'Find where two curves meet', level: 2, make(r) {
  const p = r.int(-4, 3), q = p + r.int(1, 5), b = r.nz(-4, 4), c = r.nz(-6, 6), B = 2 * (p + q) + b, C = c - 2 * p * q; if (B === 0 || C === 0 || p + q === 0) return this.make(r); // x^2+bx+c = -x^2+Bx+C
  const f = x => x * x + b * x + c, g = x => -x * x + B * x + C; must(f(p) === g(p) && f(q) === g(q), 'meet');
  return { q: `Find the points where $y=${poly([1, b, c])}$ meets $y=${poly([-1, B, C])}$.`, a: `$(${p},${f(p)})$ and $(${q},${f(q)})$`,
    steps: [m(`${poly([1, b, c])}=${poly([-1, B, C])}`, 'At a meeting point the $y$ values are equal.'), m(`${poly([2, b - B, c - C])}=0`, 'Move everything to one side.'), m(`${poly([1, -(p + q), p * q])}=0`, 'Divide every term by 2.'), m(`${p === 0 ? 'x' : lin(1, -p)}${q === 0 ? 'x' : lin(1, -q)}=0\\ \\Rightarrow\\ x=${p}\\text{ or }x=${q}`, 'Factorise. Do not divide by $x$ if there is no constant.'), m(`x=${p}:\\ y=${f(p)},\\qquad x=${q}:\\ y=${f(q)}`, 'Put each one into either curve. Points need both coordinates.')] };
} },
{ id: 'how-many', section: 'meeting', name: 'Decide how often a line meets a curve', level: 2, make(r) {
  const b = r.nz(-5, 5), k = r.nz(-4, 4), c = r.nz(-5, 8), type = r.pick([0, 1, 2]), h = r.nz(-3, 3); const B = type === 1 ? 2 * h : b - k, bb = B + k, C = type === 1 ? h * h : r.nz(-6, 9), d = c - C; if (bb === 0 || d === 0 || B === 0) return this.make(r);
  const D = B * B - 4 * C, w = D > 0 ? 'two points' : D === 0 ? 'one point' : 'no points'; must(near(val([1, bb, c], 1.3) - (k * 1.3 + d), val([1, B, C], 1.3)), 'difference');
  return { q: `At how many points does the line $y=${poly([k, d])}$ meet the curve $y=${poly([1, bb, c])}$?`, a: `${w[0].toUpperCase()}${w.slice(1)}`,
    steps: [m(`${poly([1, bb, c])}=${poly([k, d])}`, 'Set the $y$ values equal.'), m(`${poly([1, B, C])}=0`, 'Get 0 on one side.'), m(`b^2-4ac=${br(B)}^2-4(1)(${C})=${D}`, 'The number of roots is the number of meeting points.'), t(D > 0 ? 'It is positive, so there are two points.' : D === 0 ? 'It is 0, so there is one point, and the line is a tangent.' : 'It is negative, so they do not meet.', 'Link the discriminant to the graph.')] };
} },
{ id: 'model-facts', section: 'two-facts', name: 'Find two constants from two facts', level: 1, make(r) {
  const a = r.pick([-3, -2, 2, 3, 4, 5]), b = r.nz(-6, 9), p = r.int(1, 3), q = p + r.int(1, 3), T = n => a * n * n + b * n; const e = T(p) / p, f = T(q) / q; must(e === a * p + b && f === a * q + b, 'facts');
  const E = (n, v) => m(`${two(n * n, n, 'a', 'b')}=${T(n)}${n > 1 ? `\\ \\Rightarrow\\ ${two(n, 1, 'a', 'b')}=${v}` : ''}`, n > 1 ? `Put in $n=${n}$ and divide by ${n}.` : `Put in $n=${n}$.`);
  return { q: `$T=an^2+bn$. When $n=${p}$, $T=${T(p)}$. When $n=${q}$, $T=${T(q)}$. Find $a$ and $b$.`, a: `$a=${a},\\ b=${b}$`,
    steps: [E(p, e), E(q, f), m(`${q - p === 1 ? `a=${f}-${br(e)}=${a}` : `${q - p}a=${f}-${br(e)}=${f - e}\\ \\Rightarrow\\ a=${a}`}`, 'Subtract to remove $b$.'), m(`b=${e}-${br(a * p)}=${b}`, 'Use the first equation.')] };
} },
{ id: 'divide-pair', section: 'two-facts', name: 'Solve a pair by dividing', level: 2, make(r) {
  const q = r.int(2, 5), p = r.nz(-6, 9), n = r.int(1, 3); must((p * q ** (n + 2)) / (p * q ** n) === q * q, 'ratio'); const A = p * q ** n, B = p * q ** (n + 2), e = n === 1 ? 'q' : `q^${n}`;
  const both = n % 2 === 1 ? [`$p=${p},\\ q=${q}$, or $p=${-p},\\ q=${-q}$`, -p] : [`$p=${p},\\ q=${q}$, or $p=${p},\\ q=${-q}$`, p]; must(near(both[1] * (-q) ** n, A) && near(both[1] * (-q) ** (n + 2), B), 'second');
  return { q: `Solve $p${e}=${A}$ and $pq^${n + 2}=${B}$.`, a: both[0],
    steps: [m(`\\dfrac{pq^${n + 2}}{p${e}}=\\dfrac{${B}}{${A}}`, `Divide one equation by the other. You may, because $p${e}$ is $${A}$, not 0.`), m(`q^2=${q * q}\\ \\Rightarrow\\ q=\\pm${q}`, 'Subtract the powers. Both square roots count.'), m(`p=\\dfrac{${A}}{${e}}`, 'Use the first equation for each $q$.'), m(`q=${q}:\\ p=${p},\\qquad q=${-q}:\\ p=${both[1]}`, 'Keep the pairs together.')] };
} },
{ id: 'linear-solve', section: 'linear-ineq', name: 'Solve a linear inequality', level: 1, make(r) {
  const k = r.int(2, 4), a = r.nz(-6, 6), c = k + r.int(1, 5), d = r.nz(-9, 9), [s, f] = r.pick([['<', '>'], ['\\le', '\\ge'], ['>', '<'], ['\\ge', '\\le']]), A = red(k * a - d, c - k), X = A[0] / A[1]; must(near(k * (X + a), c * X + d), 'edge');
  const big = X + 1, L = k * (big + a), R = c * big + d; must(L < R, 'side');
  return { q: `Solve $${k}${lin(1, a)}${s} ${poly([c, d])}$.`, a: `$x${f}${fr(...A)}$`,
    steps: [m(`${poly([k, k * a])}${s} ${poly([c, d])}`, 'Expand the bracket.'), m(`${k * a}${s} ${poly([c - k, d])}`, `Take $${k}x$ from both sides, which keeps the $x$ term positive.`), m(`${k * a - d}${s} ${poly([c - k, 0])}`, d > 0 ? `Take ${d} from both sides.` : `Add ${-d} to both sides.`), m(`x${f}${fr(...A)}`, `${c - k === 1 ? 'Write it' : `Divide by ${c - k}, which is positive, and write it`} with $x$ on the left.`)] };
} },
{ id: 'double', section: 'linear-ineq', name: 'Solve a double inequality', level: 2, make(r) {
  const lo = r.int(-6, 3), hi = lo + r.int(2, 7), k = r.int(2, 5), a = r.nz(-8, 9), L = a - k * hi, R = a - k * lo; must(near(a - k * (lo + hi) / 2, (L + R) / 2), 'middle');
  return { q: `Solve $${L}<${a}-${k}x\\le${R}$.`, a: `$${lo}\\le x<${hi}$`,
    steps: [m(`${L - a}<-${k}x\\le${R - a}`, a > 0 ? `Take ${a} from all three parts.` : `Add ${-a} to all three parts.`), m(`${hi}>x\\ge ${lo}`, `Divide every part by $-${k}$. Both signs turn round.`), m(`${lo}\\le x<${hi}`, 'Write it with the smaller number on the left.')] };
} },
{ id: 'quad-inside', section: 'quad-ineq', name: 'Solve a quadratic inequality', level: 1, make(r) {
  const p = r.nz(-7, 5), q = p + r.int(2, 8); if (q === 0 || p + q === 0) return this.make(r); const s = r.pick(['<', '\\le', '>', '\\ge']), inside = s === '<' || s === '\\le', f = [1, -(p + q), p * q]; must(val(f, (p + q) / 2) < 0 && val(f, q + 1) > 0, 'signs'); const rev = s === '>' ? '<' : '\\le';
  const ans = inside ? `$${p}${s}  x${s} ${q}$` : `$x${rev}${p}$ or $x${s} ${q}$`;
  return { q: `Solve $x^2${sg(p * q)}${s} ${sum([[p + q, 'x']])}$. Show your method.`, a: ans,
    steps: [m(`${poly(f)}${s} 0`, 'Get 0 on one side.'), m(`${lin(1, -p)}${lin(1, -q)}${s} 0`, 'Factorise.'), m(`x=${p}\\ \\text{ and }\\ x=${q}\\ \\text{ are the critical values}`, 'Each bracket is 0 at one of them.'), t(`The graph is U-shaped, so it is ${s.length > 1 ? 'on or ' : ''}${inside ? 'below the $x$-axis between' : 'above the $x$-axis outside'} the roots.`, 'Use the shape of the graph to choose.'), t(ans, inside ? 'One piece, so one inequality.' : 'Two pieces, so two inequalities joined by “or”.')] };
} },
{ id: 'quad-negative', section: 'quad-ineq', name: 'Solve one with a negative x² term', level: 2, make(r) {
  const a = r.int(2, 4), b = r.nz(-7, 7), d = r.nz(-5, 5); if (gcd(a, b) > 1 || a * d === b || a * d + b === 0) return this.make(r); const f = mul([a, b], [1, d]), R1 = red(-b, a), v1 = R1[0] / R1[1], v2 = -d, S = v1 < v2 ? [fr(...R1), `${v2}`] : [`${v2}`, fr(...R1)], out = r.pick([true, false]); must(near(val(f, v1), 0) && val(f, (v1 + v2) / 2) < 0, 'roots');
  const g = sum([[-f[2], ''], [-f[1], 'x'], [-f[0], 'x^2']]), ans = out ? `$x<${S[0]}$ or $x>${S[1]}$` : `$${S[0]}<x<${S[1]}$`;
  return { q: `Solve $${g}${out ? '<' : '>'}0$. Show your method.`, a: ans,
    steps: [m(`${poly(f)}${out ? '>' : '<'}0`, 'Multiply by $-1$. Every sign changes and the inequality turns round.'), m(`${lin(a, b)}${lin(1, d)}${out ? '>' : '<'}0`, 'Factorise.'), m(`x=${S[0]}\\ \\text{ and }\\ x=${S[1]}\\ \\text{ are the critical values}`, 'Each bracket is 0 at one of them.'), t(ans, `The graph is now U-shaped, so it is ${out ? 'above the axis outside' : 'below the axis between'} the roots.`)] };
} },
{ id: 'k-condition', section: 'quad-ineq', name: 'Find k when the discriminant is a quadratic', level: 3, make(r) {
  const u = r.nz(-6, 4), v = u + r.int(2, 7); if (v === 0 || u + v === 0) return this.make(r); const s = u + v, pr = u * v, cc = sum([[s, 'k'], [-pr, '']]), two2 = r.pick([true, false]), D = k => 4 * k * k - 4 * (s * k - pr); must(near(D(u), 0) && near(D(v), 0) && D((u + v) / 2) < 0, 'D');
  const ans = two2 ? `$\\{k:k<${u}\\}\\cup\\{k:k>${v}\\}$` : `$\\{k:${u}<k<${v}\\}$`;
  return { q: `$x^2+2kx+(${cc})=0$ has ${two2 ? 'two distinct real roots' : 'no real roots'}. Find the possible values of $k$, in set notation.`, a: ans,
    steps: [m(`(2k)^2-4(1)(${cc})${two2 ? '>' : '<'}0`, two2 ? 'Two distinct real roots means $b^2-4ac>0$.' : 'No real roots means $b^2-4ac<0$.'), m(`${poly([1, -s, pr], 'k')}${two2 ? '>' : '<'}0`, 'Expand, then divide every term by 4, which is positive.'), m(`${lin(1, -u, 'k')}${lin(1, -v, 'k')}${two2 ? '>' : '<'}0`, 'Factorise. The graph is U-shaped.'), t(ans, two2 ? 'Above the axis is outside the roots. Two pieces need a union.' : 'Below the axis is between the roots, which is one piece.')] };
} },
{ id: 'set-write', section: 'notation', name: 'Write a range in set and interval notation', level: 1, make(r) {
  const a = r.nz(-8, 5), b = a + r.int(2, 9), type = r.pick([0, 1]), e = r.pick([true, false]), h = r.pick([true, false]); must(a < b, 'order'); const L = e ? '\\le' : '<', H = h ? '\\le' : '<', G = h ? '\\ge' : '>';
  if (type === 0) return { q: `Write $${a}${L} x${H}${b}$ in set notation and in interval notation.`, a: `$\\{x:${a}${L} x${H}${b}\\}$ and $${e ? '[' : '('}${a},${b}${h ? ']' : ')'}$`,
    steps: [m(`\\{x:${a}${L} x${H}${b}\\}`, 'Curly brackets, the letter, a colon, then the condition.'), m(`${e ? '[' : '('}${a},${b}${h ? ']' : ')'}`, 'Square brackets include the end value. Round brackets do not.')] };
  return { q: `Write “$x${L}${a}$ or $x${G}${b}$” in set notation and in interval notation.`, a: `$\\{x:x${L}${a}\\}\\cup\\{x:x${G}${b}\\}$ and $(-\\infty,${a}${e ? ']' : ')'}\\cup${h ? '[' : '('}${b},\\infty)$`,
    steps: [m(`\\{x:x${L}${a}\\}\\cup\\{x:x${G}${b}\\}`, '“Or” is a union. Each set has its own brackets and “$x:$”.'), m(`(-\\infty,${a}${e ? ']' : ')'}\\cup${h ? '[' : '('}${b},\\infty)`, 'Square brackets include the end value. $\\infty$ always has a round bracket.')] };
} },
{ id: 'fraction-ineq', section: 'frac-ineq', name: 'Solve an inequality with x on the bottom', level: 3, make(r) {
  const k = r.int(2, 5), c = r.nz(-5, 5), e = r.nz(-5, 7), a = (k - 1) * e - k * c; // (x+a)/(x-c)<k : 0<(x-c)((k-1)x-(kc+a)) , other root e=(kc+a)/(k-1)
  if (a === 0 || a === -c || e === c) return this.make(r); must(near((e + a) / (e - c), k), 'edge'); const lo = Math.min(c, e), hi = Math.max(c, e), f = x => (x + a) / (x - c) < k; must(f(hi + 1) && f(lo - 1) && !f((lo + hi) / 2), 'side'); const bt = poly([1, -c]), tp = poly([1, a]);
  return { q: `Solve $\\dfrac{${tp}}{${bt}}<${k}$.`, a: `$x<${lo}$ or $x>${hi}$`,
    steps: [m(`(${tp})(${bt})<${k}(${bt})^2`, `$${bt}$ may be negative, so multiply by its square, which is positive.`), m(`0<(${bt})\\left[${k}(${bt})-(${tp})\\right]`, 'Get 0 on one side and take out the common factor.'), m(`0<(${bt})${lin(k - 1, -(k * c + a))}`, 'Tidy the second bracket.'), m(`x=${c}\\ \\text{ and }\\ x=${e}\\ \\text{ are the critical values}`, 'Each bracket is 0 at one of them.'), t(`$x<${lo}$ or $x>${hi}$`, 'The graph is U-shaped, so it is above the axis outside the roots.')] };
} },
{ id: 'least-n', section: 'combine', name: 'Find the least whole number', level: 2, make(r) {
  const b = r.int(2, 15), N = r.int(8, 30), T = N * N + b * N - r.int(2, 2 * N); const n = (-b + Math.sqrt(b * b + 4 * T)) / 2; must(n < N && n > N - 1 && N * N + b * N > T && (N - 1) ** 2 + b * (N - 1) <= T, 'least');
  if (Number.isInteger(n)) return this.make(r); const tr = (Math.floor(n * 100) / 100).toFixed(2);
  return { q: `Find the least whole number $n$ for which $n^2+${b}n>${T}$.`, a: `$n=${N}$`,
    steps: [m(`n^2+${b}n-${T}>0`, 'Get 0 on one side.'), m(`n=\\dfrac{-${b}\\pm\\sqrt{${b * b}+${4 * T}}}{2}`, 'Find the critical values with the formula.'), m(`n>${tr}\\ldots`, 'U-shaped, so take outside the roots. $n$ is positive, so only the larger root matters.'), m(`n=${N}`, `Check: $n=${N}$ gives ${N * N + b * N}, but $n=${N - 1}$ gives ${(N - 1) ** 2 + b * (N - 1)}.`)] };
} },
{ id: 'two-conditions', section: 'combine', name: 'Combine two conditions', level: 3, make(r) {
  const d = r.int(1, 6), lo = r.int(3, 8), hi = lo + r.int(1, 6), A = lo * (lo + d), P = 4 * hi + 2 * d; must(val([1, d, -A], lo) === 0 && 2 * hi + 2 * (hi + d) === P, 'edges');
  return { q: `A rectangle has width $x$ cm and length $(x+${d})$ cm. Its area is greater than $${A}\\text{ cm}^2$ and its perimeter is at most ${P} cm. Find the range of values of $x$.`, a: `$${lo}<x\\le${hi}$`,
    steps: [m(`2x+2(x+${d})\\le${P}\\ \\Rightarrow\\ x\\le${hi}`, '“At most” means $\\le$.'), m(`x(x+${d})>${A}\\ \\Rightarrow\\ x^2+${d === 1 ? '' : d}x-${A}>0`, '“Greater than” is strict.'), m(`${lin(1, -lo)}${lin(1, lo + d)}>0\\ \\Rightarrow\\ x<${-(lo + d)}\\text{ or }x>${lo}`, 'Factorise. U-shaped, so outside the roots.'), t(`A length is positive, so $x>${lo}$.`, 'Reject the negative piece with a reason.'), m(`${lo}<x\\le${hi}`, 'Both conditions must hold.')] };
} },
{ id: 'region-side', section: 'regions', name: 'Test whether a point is in a region', level: 1, make(r) {
  const b = r.nz(-4, 4), c = r.nz(-4, 4), k = r.nz(-3, 3), d = r.nz(-3, 9), x = r.int(-3, 3), h = val([1, b, c], x), l = k * x + d, y = r.pick([h, l]) + r.int(-2, 2); if (y === l) return this.make(r); const A = y >= h, B = y < l, ok = A && B; must(ok === (y >= x * x + b * x + c && y < k * x + d), 'test');
  return { q: `A region is given by $y\\ge ${poly([1, b, c])}$ and $y<${poly([k, d])}$. Is the point $(${x},${y})$ in it?`, a: ok ? 'Yes' : 'No',
    steps: [m(`x=${x}:\\quad ${poly([1, b, c])}=${h}`, 'Find the height of the curve.'), t(A ? `$${y}\\ge ${h}$ is true.` : `$${y}\\ge ${h}$ is false.`, 'The first inequality means on or above the curve.'), m(`x=${x}:\\quad ${poly([k, d])}=${l}`, 'Find the height of the line.'), t(B ? `$${y}<${l}$ is true.` : `$${y}<${l}$ is false.`, 'The second inequality means below the line.'), t(ok ? 'Both are true, so the point is in the region.' : 'They are not both true, so the point is not in the region.', 'A point in the region must satisfy every inequality.')] };
} },
{ id: 'region-corners', section: 'regions', name: 'Find the inequalities for a region', level: 3, make(r) {
  const p = r.int(-4, 1), q = p + r.int(2, 4), n = r.nz(-3, 3), b = r.nz(-3, 3), c = r.nz(-4, 4), k = p + q + b, d = c - p * q; if (k === 0 || d === 0) return this.make(r); // curve x^2+bx+c meets line kx+d at p,q
  const x = p + 1, h = val([1, b, c], x), l = k * x + d; must(l - h === (x - p) * (q - x) && l > h, 'gap'); const f = X => val([1, b, c], X); must(f(p) === k * p + d && f(q) === k * q + d && n !== 0, 'corners');
  return { q: `The region between the curve $y=${poly([1, b, c])}$ and the line $y=${poly([k, d])}$ is shaded, with its boundary included. Find the corners of the region, and write two inequalities for it.`, a: `Corners $(${p},${f(p)})$ and $(${q},${f(q)})$. $y\\ge ${poly([1, b, c])}$ and $y\\le ${poly([k, d])}$.`,
    steps: [m(`${poly([1, b, c])}=${poly([k, d])}\\ \\Rightarrow\\ ${poly([1, b - k, c - d])}=0`, 'The corners are where the two graphs meet.'), m(`x=${p}\\ \\text{ or }\\ x=${q}`, 'Solve the quadratic.'), m(`(${p},${f(p)})\\ \\text{ and }\\ (${q},${f(q)})`, 'Use the line to find each $y$.'), m(`x=${x}:\\ \\text{curve }${h},\\ \\text{line }${l}`, 'Test an $x$ between the corners. The line is higher.'), m(`y\\ge ${poly([1, b, c])},\\qquad y\\le ${poly([k, d])}`, 'Above the curve and below the line. The boundary is included, so use $\\ge$ and $\\le$.')] };
} },
];
