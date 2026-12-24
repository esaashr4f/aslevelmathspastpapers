// Fresh-number practice for "Quadratics". Every answer is computed and tested inside make().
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
const sq = n => { let s = 1; for (let i = 2; i * i <= n; i++) if (n % (i * i) === 0) s = i; return [s, n / (s * s)]; };
const root = n => { const [s, k] = sq(n); return k === 1 ? `${s}` : `${s === 1 ? '' : s}\\sqrt{${k}}`; };
const isq = n => n >= 0 && Number.isInteger(Math.sqrt(n));
// ax^2+bx+c in the form a(x+p)^2+q with p=b/2a, as LaTeX
const csq = (a, b, c, v = 'x') => { const p = red(b, 2 * a), q = red(4 * a * c - b * b, 4 * a); return `${a === 1 ? '' : a === -1 ? '-' : a}\\left(${sum([[1, v], [p, '']])}\\right)^2${q[0] ? (q[0] > 0 ? '+' : '') + fr(...q) : ''}`; };
// split ax^2+bx+c = (Ax+B)(Cx+D)
const mul = (p, q) => { const o = Array(p.length + q.length - 1).fill(0); p.forEach((a, i) => q.forEach((b, j) => { o[i + j] += a * b; })); return o; };

module.exports = [
{ id: 'from-graph', section: 'shape', name: 'Find a quadratic from its graph', level: 2, make(r) {
  const p = r.nz(-6, 4), h = r.int(1, 4), q = p + 2 * h, a = r.pick([-3, -2, 2, 3]); if (q === 0) return this.make(r); const mx = p + h, my = -a * h * h; must(near(a * (mx - p) * (mx - q), my), 'turning point');
  return { q: `A quadratic curve crosses the $x$-axis at $${p}$ and $${q}$. Its turning point has $y$-coordinate $${my}$. Find its equation in factorised form.`, a: `$y=${a}${lin(1, -p)}${lin(1, -q)}$`,
    steps: [m(`y=a${lin(1, -p)}${lin(1, -q)}`, 'Each root gives a factor. The number in front is not known yet.'), m(`x=\\dfrac{${p}${sg(q)}}{2}=${mx}`, 'The turning point is half-way between the roots.'), m(`${my}=a\\times${br(mx - p)}\\times${br(mx - q)}`, `Put in the point $(${mx},${my})$.`), m(`a=${a}`, `Divide by $${-h * h}$.`)] };
} },
{ id: 'solve-factor', section: 'factorsolve', name: 'Rearrange, factorise and solve', level: 1, make(r) {
  let p, q; do { p = r.nz(-8, 8); q = r.nz(-8, 8); } while (p === q || p + q === 0); const b = -(p + q), c = p * q; must(p * p + b * p + c === 0 && q * q + b * q + c === 0, 'roots'); const [lo, hi] = p < q ? [p, q] : [q, p];
  return { q: `Solve $x^2${c > 0 ? '+' : '-'}${Math.abs(c)}=${sum([[-b, 'x']])}$.`, a: `$x=${lo}$ or $x=${hi}$`,
    steps: [m(`${poly([1, b, c])}=0`, 'Move everything to one side, so the other side is 0.'), m(`${lin(1, -lo)}${lin(1, -hi)}=0`, `Two numbers that multiply to $${c}$ and add to $${b}$.`), m(`x=${lo}\\ \\text{ or }\\ x=${hi}`, 'One of the brackets must be 0.')] };
} },
{ id: 'solve-factor-a', section: 'factorsolve', name: 'Solve when x² has a number in front', level: 2, make(r) {
  let a, b, d; do { a = r.int(2, 5); b = r.nz(-7, 7); d = r.nz(-6, 6); } while (gcd(a, b) > 1 || a * d + b === 0 || a * d === b); const f = mul([a, b], [1, d]); must(near(val(f, -b / a), 0) && val(f, -d) === 0, 'roots');
  return { q: `Solve $${poly(f)}=0$. Show your method.`, a: `$x=${fr(-b, a)}$ or $x=${-d}$`,
    steps: [m(`${br(a * d)}\\times${br(b)}=${a * b * d},\\qquad${a * d}${sg(b)}=${f[1]}`, `Multiply the first and last numbers to get $${a * b * d}$. Find two numbers with that product that add to $${f[1]}$.`), m(`${lin(a, b)}${lin(1, d)}=0`, 'Split the middle term with those numbers and factorise in pairs.'), m(`${poly([a, b])}=0\\ \\text{ or }\\ ${poly([1, d])}=0`, 'A product is 0 only when a factor is 0.'), m(`x=${fr(-b, a)}\\ \\text{ or }\\ x=${-d}`, 'Solve each one.')] };
} },
{ id: 'complete-one', section: 'complete', name: 'Complete the square', level: 1, make(r) {
  const b = r.nz(-11, 11), c = r.nz(-9, 9), P = red(b, 2), Q = red(4 * c - b * b, 4); if (Q[0] === 0) return this.make(r); must(near((1.7 + b / 2) ** 2 + Q[0] / Q[1], 1.7 ** 2 + b * 1.7 + c), 'square');
  const s = b * b, S = red(s, 4);
  return { q: `Write $${poly([1, b, c])}$ in the form $(x+p)^2+q$.`, a: `$${csq(1, b, c)}$`,
    steps: [m(`${poly([1, b, 0])}=\\left(${sum([[1, 'x'], [P, '']])}\\right)^2-${fr(...S)}`, `Half of $${b}$ goes in the bracket. Take away its square.`), m(`=\\left(${sum([[1, 'x'], [P, '']])}\\right)^2-${fr(...S)}${sg(c)}`, 'Bring back the constant.'), m(`=${csq(1, b, c)}`, 'Combine the numbers. Check by putting $x=0$.')] };
} },
{ id: 'complete-a', section: 'completea', name: 'Complete the square with a number in front', level: 2, make(r) {
  const a = r.int(2, 5), k = r.nz(-7, 7), b = a * k, c = r.nz(-15, 30), P = red(k, 2), S = red(k * k, 4), AS = red(a * k * k, 4); if (4 * a * c === b * b) return this.make(r); must(near(a * (2.3 + k / 2) ** 2 - AS[0] / AS[1] + c, val([a, b, c], 2.3)), 'square');
  const inb = `\\left(${sum([[1, 'x'], [P, '']])}\\right)^2`;
  return { q: `Write $${poly([a, b, c])}$ in the form $a(x+p)^2+q$.`, a: `$${csq(a, b, c)}$`,
    steps: [m(`${a}\\left[${poly([1, k, 0])}\\right]${sg(c)}`, `Take ${a} out of the first two terms only.`), m(`=${a}\\left[${inb}-${fr(...S)}\\right]${sg(c)}`, `Half of $${k}$ goes in the bracket. Take away its square.`), m(`=${a}${inb}-${fr(...AS)}${sg(c)}`, `The ${a} multiplies both parts.`), m(`=${csq(a, b, c)}`, 'Combine the numbers. Check by putting $x=0$.')] };
} },
{ id: 'complete-neg', section: 'completea', name: 'Find the greatest value of a quadratic', level: 3, make(r) {
  const a = r.int(1, 4), h = r.nz(-5, 5), q = r.int(-6, 25), c = q - a * h * h, b = 2 * a * h; if (c === 0) return this.make(r); must(near(val([-a, b, c], h), q) && val([-a, b, c], h + 1) < q, 'max'); const A = a === 1 ? '' : a;
  return { q: `Express $${sum([[c, ''], [b, 'x'], [-a, 'x^2']])}$ in the form $q-r(x+p)^2$. Hence write down its greatest value, and the value of $x$ that gives it.`, a: `$${q === 0 ? '' : q}-${A}${lin(1, -h)}^2$. Greatest value $${q}$, when $x=${h}$.`,
    steps: [m(`-${A}\\left[${poly([1, -2 * h, 0])}\\right]${sg(c)}`, `Take out $-${a}$, so both signs inside the bracket change.`), m(`=-${A}\\left[${lin(1, -h)}^2-${h * h}\\right]${sg(c)}`, `Halve $${-2 * h}$ and take away the square.`), m(`=-${A}${lin(1, -h)}^2${sg(a * h * h)}${sg(c)}`, 'Minus times minus is plus.'), m(`=${q === 0 ? '' : q}-${A}${lin(1, -h)}^2`, 'Combine the numbers.'), t(`The greatest value is $${q}$, when $x=${h}$.`, 'The square is at least 0 and is taken away, so the most you can have is when it is 0.')] };
} },
{ id: 'turning-point', section: 'turning', name: 'Read a turning point', level: 1, make(r) {
  const a = r.pick([-3, -2, -1, 1, 2, 3, 4]), p = r.nz(-7, 7), q = r.nz(-9, 9), A = a === 1 ? '' : a === -1 ? '-' : a; must(a * (-p + p) ** 2 + q === q, 'point');
  return { q: `$y=${A}${lin(1, p)}^2${sg(q)}$. State the coordinates of the turning point, whether it is a maximum or a minimum, and the line of symmetry.`, a: `$(${-p},${q})$, a ${a > 0 ? 'minimum' : 'maximum'}, and $x=${-p}$`,
    steps: [m(`${poly([1, p])}=0\\ \\Rightarrow\\ x=${-p}`, 'The turning point is where the square is 0.'), m(`y=${q}`, 'Only the number outside the bracket is left.'), t(a > 0 ? 'It is a minimum.' : 'It is a maximum.', a > 0 ? 'The number in front is positive, so every other $x$ gives a larger $y$.' : 'The number in front is negative, so every other $x$ gives a smaller $y$.'), m(`x=${-p}`, 'The line of symmetry is vertical and goes through the turning point.')] };
} },
{ id: 'least-hidden', section: 'turning', name: 'Find the least value of an expression in x⁴ and x²', level: 3, make(r) {
  const h = r.int(1, 12), a = r.int(1, 3), q = r.nz(-9, 9), c = a * h * h + q; if (c === 0) return this.make(r); const s = Math.sqrt(h); must(near(a * s ** 4 - 2 * a * h * s * s + c, q), 'least');
  return { q: `Find the least value of $${sum([[a, 'x^4'], [-2 * a * h, 'x^2'], [c, '']])}$, and the exact values of $x$ that give it.`, a: `Least value $${q}$, when $x=\\pm${root(h)}$`,
    steps: [m(`${a === 1 ? '' : a}\\left(x^2-${h}\\right)^2${sg(-a * h * h)}${sg(c)}`, `It is a quadratic in $x^2$. Complete the square with $x^2$ inside the bracket.`), m(`=${a === 1 ? '' : a}\\left(x^2-${h}\\right)^2${sg(q)}`, 'Combine the numbers.'), t(`The least value is $${q}$.`, 'The square is at least 0.'), m(`x^2=${h}\\ \\Rightarrow\\ x=\\pm${root(h)}`, 'The square is 0 when its inside is 0. Both square roots count.')] };
} },
{ id: 'formula-exact', section: 'formula', name: 'Solve exactly with the formula', level: 2, make(r) {
  const a = r.int(1, 4), b = r.nz(-9, 9), c = r.nz(-6, 6), D = b * b - 4 * a * c; if (D <= 0 || isq(D) || gcd(gcd(a, b), c) > 1) return this.make(r);
  const [s, k] = sq(D), g = gcd(gcd(b, s), 2 * a), B = -b / g, S = s / g, d = 2 * a / g, x1 = (B + S * Math.sqrt(k)) / d; must(near(a * x1 * x1 + b * x1 + c, 0), 'root'); const sr = `${S === 1 ? '' : S}\\sqrt{${k}}`, ans = d === 1 ? `${B}\\pm${sr}` : `\\dfrac{${B}\\pm${sr}}{${d}}`;
  const st = [m(`a=${a},\\quad b=${b},\\quad c=${c}`, 'Read them off with their signs.'), m(`b^2-4ac=${br(b)}^2-4(${a})(${c})=${D}`, 'Work out the part under the root on its own.'), m(`x=\\dfrac{${-b}\\pm\\sqrt{${D}}}{${2 * a}}`, 'Everything is over $2a$.')];
  if (s > 1) st.push(m(`\\sqrt{${D}}=${root(D)}`, 'Take out the largest square factor.')); if (g > 1) st.push(m(`x=${ans}`, `Divide every term by ${g}.`)); else if (s > 1) st.push(m(`x=${ans}`, 'No number divides every term, so stop here.'));
  return { q: `Solve $${poly([a, b, c])}=0$, giving exact answers in their simplest form.`, a: `$x=${ans}$`, steps: st };
} },
{ id: 'count-roots', section: 'discriminant', name: 'Decide how many real roots there are', level: 1, make(r) {
  let a = r.int(1, 5), b = r.nz(-9, 9), c = r.nz(-6, 7); if (r.int(1, 3) === 1) { const u = r.int(1, 3), v = r.nz(-4, 4); a = u * u; b = 2 * u * v; c = v * v; } const D = b * b - 4 * a * c; must(D === b * b - 4 * a * c, 'D');
  const w = D > 0 ? 'two distinct real roots' : D === 0 ? 'one repeated root' : 'no real roots';
  return { q: `Find the discriminant of $${poly([a, b, c])}$, and say how many real roots $${poly([a, b, c])}=0$ has.`, a: `$${D}$, so ${w}`,
    steps: [m(`b^2-4ac=${br(b)}^2-4(${a})(${c})`, 'Put the numbers in, with brackets.'), m(`=${b * b}${sg(-4 * a * c)}=${D}`, 'Work out each part.'), t(`$${D}${D > 0 ? '>0' : D < 0 ? '<0' : ''}$, so there ${D < 0 ? 'are' : D === 0 ? 'is' : 'are'} ${w}.`, D === 0 ? 'The $\\pm$ part of the formula is 0, so both roots are the same.' : 'Compare the discriminant with 0, then give the conclusion.')] };
} },
{ id: 'k-distinct', section: 'unknown', name: 'Find k for two roots, or for none', level: 2, make(r) {
  const b = r.pick([-10, -8, -6, -4, 4, 6, 8, 10]), p = r.int(1, 3), q = r.nz(-6, 6), two = r.pick([true, false]), lim = red(b * b / 4 - q, p); if (lim[0] === 0) return this.make(r);
  const K = lim[0] / lim[1]; must(near(b * b - 4 * (p * K + q), 0) && b * b - 4 * (p * (K - 1) + q) > 0, 'limit'); const cc = sum([[p, 'k'], [q, '']]), R = b * b - 4 * q;
  return { q: `Find the values of $k$ for which $${poly([1, b, 0])}+(${cc})=0$ has ${two ? 'two distinct real roots' : 'no real roots'}.`, a: `$k${two ? '<' : '>'}${fr(...lim)}$`,
    steps: [m(`${br(b)}^2-4(1)(${cc})${two ? '>' : '<'}0`, two ? 'Two distinct real roots means $b^2-4ac>0$.' : 'No real roots means $b^2-4ac<0$.'), m(`${b * b}${sum([[1, '#'], [-4 * p, 'k'], [-4 * q, '']]).slice(1)}${two ? '>' : '<'}0`, 'The $-4$ multiplies both terms in the bracket.'), m(`${R}${two ? '>' : '<'}${4 * p}k`, `Add $${4 * p}k$ to both sides, which avoids dividing by a negative.`), m(`k${two ? '<' : '>'}${fr(...lim)}`, `Divide by ${4 * p}, and write $k$ first.`)] };
} },
{ id: 'k-equal', section: 'unknown', name: 'Find k for equal roots, with a quadratic in k', level: 3, make(r) {
  let u, v; do { u = r.nz(-6, 6); v = r.nz(-6, 6); } while (u === v || u + v === 0); const s = u + v, pr = u * v, cc = sum([[s, 'k'], [-pr, '']]); for (const k of [u, v]) must((2 * k) ** 2 - 4 * (s * k - pr) === 0, 'equal'); const [lo, hi] = u < v ? [u, v] : [v, u];
  return { q: `The equation $x^2+2kx+(${cc})=0$ has equal roots. Find the possible values of $k$.`, a: `$k=${lo}$ or $k=${hi}$`,
    steps: [m(`(2k)^2-4(1)(${cc})=0`, 'Equal roots means the discriminant is 0. Square the 2 as well as the $k$.'), m(`${poly([4, -4 * s, 4 * pr], 'k')}=0`, 'Expand with care over the signs.'), m(`${poly([1, -s, pr], 'k')}=0`, 'Divide every term by 4.'), m(`${lin(1, -lo, 'k')}${lin(1, -hi, 'k')}=0`, 'Factorise.'), m(`k=${lo}\\ \\text{ or }\\ k=${hi}`, 'Both values are possible.')] };
} },
{ id: 'tangent-line', section: 'unknown', name: 'Find k so that a line touches a curve', level: 3, make(r) {
  const x0 = r.nz(-4, 4), b = r.nz(-6, 6), c = r.nz(-9, 9), M = 2 * x0 + b, k = c - x0 * x0; if (M === 0 || M === b) return this.make(r); must(near(x0 * x0 + b * x0 + c, M * x0 + k), 'touch');
  return { q: `The line $y=${sum([[M, 'x']])}+k$ is a tangent to the curve $y=${poly([1, b, c])}$. Find $k$.`, a: `$k=${k}$`,
    steps: [m(`${poly([1, b, c])}=${sum([[M, 'x']])}+k`, 'Where they meet, the two $y$ values are equal.'), m(`${poly([1, b - M, 0])}+(${c}-k)=0`, 'Get 0 on one side. All the constants go together.'), m(`${br(b - M)}^2-4(${c}-k)=0`, 'A tangent meets the curve once, so the discriminant is 0.'), m(`${(b - M) ** 2}${sg(-4 * c)}+4k=0\\ \\Rightarrow\\ k=${k}`, 'Expand and solve. $-4\\times(-k)=+4k$.')] };
} },
{ id: 'quartic', section: 'disguised', name: 'Solve a quadratic in x²', level: 2, make(r) {
  const n = r.int(2, 5), p = n * n, q = -r.int(1, 9), a = r.pick([1, 2, 3]); if (p + q === 0) return this.make(r); const f = [a, -a * (p + q), a * p * q]; must(near(f[0] * n ** 4 + f[1] * n * n + f[2], 0), 'root');
  const st = [m(`\\text{Let }u=x^2:\\quad ${poly(f, 'u')}=0`, '$x^4=(x^2)^2=u^2$.')]; if (a > 1) st.push(m(`${poly([1, -(p + q), p * q], 'u')}=0`, `Divide every term by ${a}.`));
  return { q: `Solve $${sum([[f[0], 'x^4'], [f[1], 'x^2'], [f[2], '']])}=0$ for real $x$.`, a: `$x=${n}$ or $x=-${n}$`,
    steps: [...st, m(`${lin(1, -p, 'u')}${lin(1, -q, 'u')}=0\\ \\Rightarrow\\ u=${p}\\text{ or }u=${q}`, 'Factorise and solve for $u$.'), m(`x^2=${p}\\ \\Rightarrow\\ x=\\pm${n}`, 'Go back to $x$. There are two square roots.'), t(`$x^2=${q}$ has no real solutions, because the square of a real number is never negative.`, 'Give the reason when you reject a value.')] };
} },
{ id: 'root-x', section: 'disguised', name: 'Solve a quadratic in √x', level: 2, make(r) {
  const p = r.int(2, 7), a = r.int(1, 3), b = r.int(1, 7), f = mul([a, b], [1, -p]); if (f[1] === 0 || gcd(a, b) > 1) return this.make(r); must(near(f[0] * p * p + f[1] * p + f[2], 0), 'root');
  return { q: `Solve $${sum([[f[0], 'x'], [f[1], '\\sqrt x'], [f[2], '']])}=0$.`, a: `$x=${p * p}$`,
    steps: [m(`\\text{Let }u=\\sqrt x:\\quad ${poly(f, 'u')}=0`, '$x$ is the square of $\\sqrt x$, so $x=u^2$.'), m(`${lin(a, b, 'u')}${lin(1, -p, 'u')}=0\\ \\Rightarrow\\ u=${fr(-b, a)}\\text{ or }u=${p}`, 'Factorise and solve for $u$.'), t(`$\\sqrt x=${fr(-b, a)}$ is impossible, because $\\sqrt x\\ge0$.`, 'A square root sign never gives a negative number.'), m(`\\sqrt x=${p}\\ \\Rightarrow\\ x=${p * p}`, 'Square both sides.')] };
} },
{ id: 'bracket-bottom', section: 'disguised', name: 'Solve a quadratic in 1/(x + c)', level: 3, make(r) {
  const c = r.nz(-5, 5), p = r.pick([2, 3, 4]), q = r.pick([-3, -2, -1, 1, 2]), f = mul([p, -1], [1, -q]); if (f[1] === 0) return this.make(r);
  const br1 = poly([1, c]), x1 = p - c, x2 = red(1 - c * q, q); for (const x of [x1, x2[0] / x2[1]]) must(near(f[0] / (x + c) ** 2 + f[1] / (x + c) + f[2], 0), 'root');
  const sgn = v => (v < 0 ? '-' : '+');
  return { q: `Solve $\\dfrac{${f[0]}}{(${br1})^2}${sgn(f[1])}\\dfrac{${Math.abs(f[1])}}{${br1}}${sg(f[2])}=0$.`, a: `$x=${x1}$ or $x=${fr(...x2)}$`,
    steps: [m(`\\text{Let }u=\\dfrac{1}{${br1}}:\\quad ${poly(f, 'u')}=0`, 'The first fraction contains the square of the second.'), m(`${lin(p, -1, 'u')}${lin(1, -q, 'u')}=0\\ \\Rightarrow\\ u=\\dfrac{1}{${p}}\\text{ or }u=${q}`, 'Factorise and solve for $u$.'), m(`${br1}=${p}\\ \\Rightarrow\\ x=${x1}`, 'If $u$ is a fraction, the bracket is that fraction upside down.'), m(`${br1}=${fr(1, q)}\\ \\Rightarrow\\ x=${fr(...x2)}`, 'The same step for the other value.')] };
} },
{ id: 'power-quadratic', section: 'disguised', name: 'Solve a quadratic in 2ˣ or 3ˣ', level: 3, make(r) {
  const B = r.pick([2, 3]), n = r.int(1, B === 2 ? 5 : 3), P = B ** n, q = -r.int(1, 9), two = r.pick([true, false]), n2 = r.int(0, n - 1), Q = two ? B ** n2 : q, s = P + Q; if (s === 0) return this.make(r); must(near((B * B) ** n - s * B ** n + P * Q, 0), 'root');
  const st = [m(`\\text{Let }u=${B}^x:\\quad ${poly([1, -s, P * Q], 'u')}=0`, `$${B * B}^x=(${B}^2)^x=(${B}^x)^2=u^2$.`), m(`${lin(1, -P, 'u')}${lin(1, -Q, 'u')}=0\\ \\Rightarrow\\ u=${P}\\text{ or }u=${Q}`, 'Factorise and solve for $u$.'), m(`${B}^x=${P}\\ \\Rightarrow\\ x=${n}`, 'Match the powers.')];
  st.push(two ? m(`${B}^x=${Q}\\ \\Rightarrow\\ x=${n2}`, 'The same step for the other value.') : t(`$${B}^x=${Q}$ has no solution, because $${B}^x>0$ for every $x$.`, 'Give the reason when you reject a value.'));
  const co = Math.abs(s) === 1 ? '' : `${Math.abs(s)}\\times`;
  return { q: `Solve $${B * B}^x${s > 0 ? '-' : '+'}${co}${B}^x${sg(P * Q)}=0$.`, a: two ? `$x=${n2}$ or $x=${n}$` : `$x=${n}$ only`, steps: st };
} },
{ id: 'rectangle', section: 'context', name: 'Form a quadratic from a situation', level: 2, make(r) {
  const w = r.int(3, 9), d = r.int(1, 7), k = r.pick([1, 2]), L = k * w + d, A = w * L, f = [k, d, -A]; must(val(f, w) === 0, 'width'); const other = red(-(k * w + d), k); must(near(val(f, other[0] / other[1]), 0), 'other');
  const Lx = poly([k, d]), left = [k, k * w + d];
  return { q: `A rectangle is $x$ cm wide. Its length is ${d} cm more than ${k === 1 ? 'its width' : 'twice its width'}. Its area is $${A}\\text{ cm}^2$. Find its width.`, a: `${w} cm`,
    steps: [m(`x(${Lx})=${A}`, `The length is $${Lx}$. Area is width times length.`), m(`${poly(f)}=0`, 'Expand and get 0 on one side.'), m(`${lin(1, -w)}${lin(...left)}=0\\ \\Rightarrow\\ x=${w}\\text{ or }x=${fr(...other)}`, 'Factorise, or use the formula.'), t(`A width cannot be negative, so the width is ${w} cm.`, 'Use the context to reject a root, and say so.')] };
} },
{ id: 'journey', section: 'context', name: 'Form a quadratic from two journey times', level: 3, make(r) {
  const v = r.pick([10, 12, 15, 20, 24, 30, 40]), d = r.pick([2, 3, 4, 5, 6, 8, 10]), T = r.pick([1, 2]), S = T * v * (v + d) / d; if (!Number.isInteger(S) || S > 400) return this.make(r); must(near(S / v - S / (v + d), T), 'time');
  const c = S * d / T;
  return { q: `A cyclist travels ${S} km at $v$ km/h. At a speed ${d} km/h faster the journey would take ${T} hour${T > 1 ? 's' : ''} less. Find $v$.`, a: `$v=${v}$`,
    steps: [m(`\\dfrac{${S}}{v}-\\dfrac{${S}}{v+${d}}=${T}`, 'Time is distance divided by speed. The slower time is the longer one.'), m(`${S}(v+${d})-${S}v=${T === 1 ? '' : T}v(v+${d})`, `Multiply every term by $v(v+${d})$.`), m(`${S * d}=${T === 1 ? '' : T}v^2+${T * d}v`, `$${S}v$ cancels on the left.`), m(`v^2+${d}v-${c}=0`, T === 1 ? 'Get 0 on one side.' : `Get 0 on one side and divide by ${T}.`), m(`${lin(1, -v, 'v')}${lin(1, v + d, 'v')}=0`, 'Factorise.'), t(`$v$ is a speed, so it is positive. So $v=${v}$.`, `The other root is $-${v + d}$.`)] };
} },
];
