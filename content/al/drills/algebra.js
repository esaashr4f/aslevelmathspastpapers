// Fresh-number practice for "Indices, surds and algebra". Every answer is computed and tested inside make().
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
const pw = (v, n, d = 1) => { [n, d] = red(n, d); return n === 0 ? '' : n === 1 && d === 1 ? v : d === 1 ? `${v}^{${n}}` : `${v}^{\\frac{${n}}{${d}}}`; };
const surd = (k, n) => `${k === 1 ? '' : k === -1 ? '-' : k}\\sqrt{${n}}`;
const surdSum = (a, b, n) => (b === 0 ? `${a}` : `${a === 0 ? '' : a}${b > 0 && a !== 0 ? '+' : ''}${surd(b, n)}`);
const mul = (p, q) => { const o = Array(p.length + q.length - 1).fill(0); p.forEach((a, i) => q.forEach((b, j) => { o[i + j] += a * b; })); return o; };
const eq = (p, q) => p.length === q.length && p.every((v, i) => v === q[i]);

module.exports = [
{ id: 'sub-negative', section: 'language', name: 'Put a negative number into a quadratic', level: 1, make(r) {
  const a = r.int(2, 5), b = r.nz(-7, 7), c = r.nz(-9, 9), x = -r.int(2, 5), v = val([a, b, c], x);
  must(v === a * x * x + b * x + c, 'value');
  return { q: `Find the value of $${poly([a, b, c])}$ when $x=${x}$.`, a: `$${v}$`,
    steps: [m(`${a}(${x})^2${b < 0 ? '-' : '+'}${Math.abs(b) === 1 ? '' : Math.abs(b)}(${x})${sg(c)}`, 'Replace each $x$ and keep the bracket round the negative number.'), m(`=${a * x * x}${sg(b * x)}${sg(c)}`, `$(${x})^2=${x * x}$ is positive. Then work out the $x$ term with its sign.`), m(`=${v}`, 'Add.')] };
} },
{ id: 'expand-two', section: 'expand', name: 'Expand two brackets', level: 1, make(r) {
  const a = r.int(2, 5), b = r.nz(-7, 7), c = r.int(1, 4), d = r.nz(-7, 7), p = mul([a, b], [c, d]);
  must(near(val(p, 3), (3 * a + b) * (3 * c + d)), 'expand');
  return { q: `Expand and simplify $${lin(a, b)}${lin(c, d)}$.`, a: `$${poly(p)}$`,
    steps: [m(sum([[a * c, 'x^2'], [a * d, 'x'], [b * c, 'x'], [b * d, '']]), 'Each term in the first bracket multiplies each term in the second. Signs travel with their terms.'), m(`=${poly(p)}`, `Collect the $x$ terms: $${a * d}${sg(b * c)}=${a * d + b * c}$.`)] };
} },
{ id: 'expand-minus-square', section: 'expand', name: 'Take away a squared bracket', level: 2, make(r) {
  const k = r.int(2, 4), a = r.nz(-5, 5), b = r.int(2, 3), c = r.nz(-5, 5), p = mul([1, a], [1, a]), q = mul([b, c], [b, c]), o = p.map((v, i) => k * v - q[i]);
  must(near(val(o, 2), k * (2 + a) ** 2 - (2 * b + c) ** 2), 'expand');
  return { q: `Expand and simplify $${k}${lin(1, a)}^2-${lin(b, c)}^2$.`, a: `$${poly(o)}$`,
    steps: [m(`${lin(1, a)}^2=${poly(p)}`, 'Square, twice the product, square.'), m(`${lin(b, c)}^2=${poly(q)}`, 'The same again. The number in front of $x$ is squared too.'), m(`${k}(${poly(p)})-(${poly(q)})`, 'Keep the second square in a bracket, because the minus applies to all of it.'), m(`=${poly(p.map(v => v * k))}${poly(q.map(v => -v))}`, `Multiply the first bracket by ${k}. Change every sign in the second.`), m(`=${poly(o)}`, 'Collect like terms.')] };
} },
{ id: 'factor-monic', section: 'factorise', name: 'Factorise a quadratic', level: 1, make(r) {
  let p, q; do { p = r.nz(-9, 9); q = r.nz(-9, 9); } while (p + q === 0 || p === q);
  must(eq(mul([1, p], [1, q]), [1, p + q, p * q]), 'factor');
  return { q: `Factorise $${poly([1, p + q, p * q])}$.`, a: `$${lin(1, p)}${lin(1, q)}$`,
    steps: [m(`${br(p)}\\times${br(q)}=${p * q},\\qquad${p}${sg(q)}=${p + q}`, `You need two numbers that multiply to $${p * q}$ and add to $${p + q}$.`), m(`${lin(1, p)}${lin(1, q)}`, 'Put them in the brackets with their signs. Expand to check.')] };
} },
{ id: 'factor-split', section: 'factorise', name: 'Factorise when x² has a number in front', level: 2, make(r) {
  let a, b, c, d; do { a = r.int(2, 4); c = r.int(1, 3); b = r.nz(-7, 7); d = r.nz(-7, 7); } while (gcd(a, b) > 1 || gcd(c, d) > 1 || a * d + b * c === 0 || a * d === b * c);
  const p = mul([a, b], [c, d]), u = a * d, v = b * c;
  must(u * v === p[0] * p[2] && u + v === p[1], 'split'); const g = v < 0 ? -1 : 1; must(b * g > 0, 'sign');
  return { q: `Factorise $${poly(p)}$.`, a: `$${lin(a, b)}${lin(c, d)}$`,
    steps: [m(`${p[0]}\\times${br(p[2])}=${p[0] * p[2]}`, 'Multiply the first and last numbers.'), m(`${br(u)}\\times${br(v)}=${u * v},\\qquad${u}${sg(v)}=${u + v}`, `These two multiply to $${u * v}$ and add to the middle number.`), m(sum([[p[0], 'x^2'], [u, 'x'], [v, 'x'], [p[2], '']]), 'Split the middle term.'), m(`=${sum([[a, 'x']])}${lin(c, d)}${sg(b)}${lin(c, d)}`.replace(/([+-])1\(/, '$1('), 'Factorise the first pair and the second pair.'), m(`=${lin(a, b)}${lin(c, d)}`, `$${lin(c, d)}$ is in both parts, so take it out.`)] };
} },
{ id: 'fraction-eq', section: 'rearrange', name: 'Solve an equation with fractions', level: 2, make(r) {
  const [p, q] = r.pick([[2, 3], [2, 5], [3, 4], [3, 5], [4, 5], [3, 2], [5, 2], [4, 3], [5, 3], [5, 4]]), a = r.pick([1, 2, 3, 4].filter(v => v % p)), c = r.pick([1, 2, 3, 4].filter(v => v % q)), x = r.nz(-6, 6);
  const u = r.int(-3, 4), k0 = r.nz(-4, 4), b = p * u - a * x, d = q * (u - k0) - c * x, k = k0; if (!b || !d || a * q === c * p || gcd(gcd(a, b), p) > 1 || gcd(gcd(c, d), q) > 1) return this.make(r);
  const A = a * q - c * p, B = b * q - d * p, R = k * p * q; must(A * x + B === R, 'root');
  const st = [m(`${q}${lin(a, b)}-${p}${lin(c, d)}=${R}`, `Multiply every term by $${p * q}$, including the right side.`), m(`${sum([[a * q, 'x'], [b * q, ''], [-c * p, 'x'], [-d * p, '']])}=${R}`, 'Expand. The minus reaches both terms of the second bracket.')];
  if (B) st.push(m(`${sum([[A, 'x'], [B, '']])}=${R}`, 'Collect like terms.'));
  if (B || A === 1) st.push(m(`${sum([[A, 'x']])}=${R - B}`, B ? 'Move the constant by doing the same to both sides.' : 'Collect like terms.')); else st.push(m(`${sum([[A, 'x']])}=${R}`, 'Collect like terms.'));
  if (A !== 1) st.push(m(`x=${x}`, `Divide both sides by $${A}$.`));
  return { q: `Solve $\\dfrac{${poly([a, b])}}{${p}}-\\dfrac{${poly([c, d])}}{${q}}=${k}$.`, a: `$x=${x}$`, steps: st };
} },
{ id: 'subject-twice', section: 'rearrange', name: 'Make x the subject when it appears twice', level: 3, make(r) {
  let a, b, d; do { a = r.int(2, 7); b = r.nz(-8, 8); d = r.nz(-6, 6); } while (a * d - b === 0);
  const f = x => (a * x + b) / (x + d), X = 11, Y = f(X); must(near((b - d * Y) / (Y - a), X), 'subject');
  const top = sum([[-d, 'y'], [b, '']]);
  return { q: `Make $x$ the subject of $y=\\dfrac{${poly([a, b])}}{${poly([1, d])}}$.`, a: `$x=\\dfrac{${top}}{y-${a}}$`,
    steps: [m(`y${lin(1, d)}=${poly([a, b])}`, `Multiply both sides by $${lin(1, d)}$.`), m(`xy${sum([[1, '#'], [d, 'y']]).slice(1)}=${poly([a, b])}`, 'Expand, because $x$ is inside the bracket.'), m(`xy-${a}x=${top}`, 'Bring the $x$ terms to the left and everything else to the right.'), m(`x(y-${a})=${top}`, 'Take $x$ out as a factor.'), m(`x=\\dfrac{${top}}{y-${a}}`, 'Divide both sides by the bracket.')] };
} },
{ id: 'index-laws', section: 'indices', name: 'Simplify a power of a bracket times a power', level: 1, make(r) {
  const k = r.int(2, 3), n = r.int(2, 3), p = r.int(2, 4), K = k ** n, d = r.pick([2, 4, 5]), c = r.int(1, 4), j = -r.int(1, 5); const e = p * n + j;
  if (e === 0 || gcd(c, d) > 1 || e === 1) return this.make(r);
  const co = red(K * c, d); must(near((k * 1.3 ** p) ** n * c / d * 1.3 ** j, co[0] / co[1] * 1.3 ** e), 'laws');
  const C = c === 1 && d === 1 ? '' : `\\tfrac{${c}}{${d}}`;
  return { q: `Simplify $(${k}a^${p})^${n}\\times${C}a^{${j}}$.`, a: `$${sum([[co, pw('a', e)]])}$`,
    steps: [m(`(${k}a^${p})^${n}=${k}^${n}\\times a^{${p}\\times${n}}=${K}a^{${p * n}}`, `The power ${n} reaches the ${k} as well.`), m(`${K}\\times${C}=${fr(co[0], co[1])}`, 'Put the numbers together.'), m(`a^{${p * n}}\\times a^{${j}}=${pw('a', e)}`, 'Multiplying adds the powers.'), m(sum([[co, pw('a', e)]]), 'Write it as one term.')] };
} },
{ id: 'frac-power', section: 'roots', name: 'Work out a fractional power of a number', level: 1, make(r) {
  const n = r.int(2, 4), b = n === 2 ? r.int(2, 9) : n === 3 ? r.int(2, 5) : r.int(2, 3); let p; do p = r.int(1, 3); while (gcd(p, n) > 1); const neg = r.pick([true, false]), N = b ** n, v = b ** p;
  must(near(N ** (p / n), v), 'power');
  const root = n === 2 ? `\\sqrt{${N}}` : `\\sqrt[${n}]{${N}}`, ex = `\\frac{${p}}{${n}}`;
  const s = [m(`${N}^{${ex}}=\\left(${root}\\right)${p > 1 ? `^${p}` : ''}`, `The bottom of the power, ${n}, is the root. The top, ${p}, is the power.`), m(p > 1 ? `=${b}^${p}=${v}` : `=${v}`, `$${b}^${n}=${N}$, so the root is ${b}.`)];
  if (neg) s.push(m(`${N}^{-${ex}}=\\dfrac{1}{${v}}`, 'A negative power means 1 over.'));
  return { q: `Find the exact value of $${N}^{${neg ? '-' : ''}${ex}}$.`, a: neg ? `$\\dfrac{1}{${v}}$` : `$${v}$`, steps: s };
} },
{ id: 'kxn', section: 'roots', name: 'Write roots and powers in the form kxⁿ', level: 2, make(r) {
  const k = r.int(2, 3), p = r.int(1, 3), n = r.int(2, 4), c = r.pick([1, 2, 4]), rt = r.int(2, 3), j = r.int(1, 2); if (j === rt) return this.make(r);
  const e1 = [(2 * p + 1) * n, 2], [en, ed] = red(e1[0] * rt - 2 * j, 2 * rt), K = c * k ** n; if (en === ed) return this.make(r);
  const x = 1.7; must(near((k * x ** p * Math.sqrt(x)) ** n * c / x ** (j / rt), K * x ** (en / ed)), 'kxn');
  const den = `${rt === 2 ? '\\sqrt' : '\\sqrt[3]'}{${pw('x', j)}}`;
  return { q: `Write $\\dfrac{${c === 1 ? '' : c}(${k}${pw('x', p)}\\sqrt{x})^${n}}{${den}}$ in the form $kx^n$.`, a: `$${K}${pw('x', en, ed)}$`,
    steps: [m(`${pw('x', p)}\\sqrt{x}=${pw('x', 2 * p + 1, 2)}`, '$\\sqrt x=x^{\\frac12}$. Add the powers inside the bracket.'), m(`\\left(${k}${pw('x', 2 * p + 1, 2)}\\right)^${n}=${k ** n}${pw('x', e1[0], 2)}`, `The outside power reaches the ${k}, and multiplies the power of $x$.`), m(`${den}=${pw('x', j, rt)}`, 'Write the bottom as a power.'), m(`${K}x^{${fr(e1[0], 2)}-${fr(j, rt)}}=${K}${pw('x', en, ed)}`.replace(/\\dfrac/g, '\\frac'), 'Dividing subtracts the powers.')] };
} },
{ id: 'undo-power', section: 'roots', name: 'Solve an equation with a fractional power', level: 3, make(r) {
  const even = r.pick([true, false]), b = r.int(2, 4), a = r.int(2, 5);
  if (!even) { let x, c; const [p, q] = r.pick([[3, 2], [3, 4]]), base = b ** q; x = r.int(1, 6); c = base - a * x; if (c === 0) return this.make(r); must(near((a * x + c) ** (p / q), b ** p), 'undo');
    return { q: `Solve $${lin(a, c)}^{\\frac{${p}}{${q}}}=${b ** p}$.`, a: `$x=${x}$`, steps: [m(`${poly([a, c])}=${b ** p}^{\\frac{${q}}{${p}}}`, `Raise both sides to the power $\\frac{${q}}{${p}}$, because $\\frac{${p}}{${q}}\\times\\frac{${q}}{${p}}=1$.`), m(`${poly([a, c])}=${b}^${q}=${base}`, `The cube root of ${b ** p} is ${b}. Then raise it to the power ${q}.`), m(`${a}x=${base - c}\\ \\Rightarrow\\ x=${x}`, 'Undo the constant, then divide.')] }; }
  const c = r.nz(-9, 9), s = b ** 3, x1 = [s - c, a], x2 = [-s - c, a]; for (const [n, d] of [x1, x2]) must(near(Math.cbrt(a * n / d + c) ** 2, b * b), 'undo2');
  return { q: `Solve $${lin(a, c)}^{\\frac23}=${b * b}$.`, a: `$x=${fr(...x1)}$ or $x=${fr(...x2)}$`, steps: [m(`\\sqrt[3]{${poly([a, c])}}=${b}\\ \\text{ or }\\ \\sqrt[3]{${poly([a, c])}}=-${b}`, `The power means cube root, then square. Undoing the square gives two values, because both square to ${b * b}.`), m(`${poly([a, c])}=${s}\\ \\text{ or }\\ ${poly([a, c])}=-${s}`, 'Cube both sides.'), m(`${a}x=${s - c}\\ \\text{ or }\\ ${a}x=${-s - c}`, 'Undo the constant.'), m(`x=${fr(...x1)}\\ \\text{ or }\\ x=${fr(...x2)}`, `Divide by ${a}.`)] };
} },
{ id: 'single-power', section: 'samebase', name: 'Combine two terms into a single power', level: 3, make(r) {
  const B = r.pick([2, 3]), n = r.int(1, B === 2 ? 5 : 3), T = B ** n, j = r.int(2, B === 2 ? 4 : 3), e = r.int(1, 2), s = r.pick([1, -1]); let A = r.int(1, 9), C = s * (T - A * B ** e);
  if (C === 0 || Math.abs(C) > 40 || A % B === 0 && C % B === 0) return this.make(r);
  const k = 2; const first = A * B ** (j * k + e), sec = (T - A * B ** e) * (B ** j) ** k; must(first + sec === B ** (j * k + n), 'single'); C = T - A * B ** e;
  const co = v => (Math.abs(v) === 1 ? '' : `${Math.abs(v)}\\times`), base = `${B}^{${j}k}`;
  return { q: `Write $${co(A)}${B}^{${j}k+${e}}${C < 0 ? '-' : '+'}${co(C)}${B ** j}^k$ as a single power of ${B}.`, a: `$${B}^{${j}k+${n}}$`,
    steps: [m(`${B}^{${j}k+${e}}=${B}^{${j}k}\\times${B ** e}`, 'Adding to the power is multiplying by that power.'), m(`${B ** j}^k=(${B}^${j})^k=${base}`, `Write ${B ** j} as a power of ${B}.`), m(`${A * B ** e}\\times${base}${C < 0 ? '-' : '+'}${co(C)}${base}=${T}\\times${base}`, 'Both terms are lots of the same thing, so add or subtract the numbers.'), m(`=${B}^${n}\\times${base}=${B}^{${j}k+${n}}`, `Write ${T} as a power of ${B} too, then add the powers.`)] };
} },
{ id: 'match-powers', section: 'samebase', name: 'Solve by matching powers', level: 2, make(r) {
  const B = r.pick([2, 3, 5]), j = r.int(2, B === 5 ? 2 : 3), a = r.nz(-4, 4), q = r.int(1, B === 2 ? 6 : B === 3 ? 4 : 3), neg = r.pick([true, false]), Q = neg ? -q : q, N = Q - j * a;
  if (N === 0) return this.make(r); must(near((B ** j) ** (N / j + a), B ** Q), 'match'); const ex = sum([[1, 'x'], [a, '']]);
  return { q: `Solve $${B ** j}^{${ex}}=${neg ? `\\dfrac{1}{${B ** q}}` : B ** q}$.`, a: `$x=${fr(N, j)}$`,
    steps: [m(`${B ** j}^{${ex}}=(${B}^${j})^{${ex}}=${B}^{${sum([[j, 'x'], [j * a, '']])}}`, `Write ${B ** j} as a power of ${B}. The ${j} multiplies the whole power.`), m(`${neg ? `\\dfrac{1}{${B ** q}}` : B ** q}=${B}^{${Q}}`, neg ? '1 over a power is a negative power.' : 'Same base on the right.'), m(`${sum([[j, 'x'], [j * a, '']])}=${Q}`, 'The bases match, so the powers are equal.'), m(`x=${fr(N, j)}`, 'Solve the linear equation.')] };
} },
{ id: 'surd-collect', section: 'surds', name: 'Simplify and collect surds', level: 1, make(r) {
  const n = r.pick([2, 3, 5, 6, 7]); let a, b, c; do { a = r.int(2, 6); b = r.int(2, 6); c = r.int(2, 6); } while (a === b || b === c || a === c || a + b - c === 0); const k = a + b - c;
  must(near(Math.sqrt(a * a * n) + Math.sqrt(b * b * n) - Math.sqrt(c * c * n), k * Math.sqrt(n)), 'surd');
  const one = v => m(`\\sqrt{${v * v * n}}=\\sqrt{${v * v}\\times${n}}=${v}\\sqrt{${n}}`, `${v * v} is the largest square number that divides ${v * v * n}.`);
  return { q: `Write $\\sqrt{${a * a * n}}+\\sqrt{${b * b * n}}-\\sqrt{${c * c * n}}$ in the form $k\\sqrt{${n}}$.`, a: `$${surd(k, n)}$`, steps: [one(a), one(b), one(c), m(`${a}\\sqrt{${n}}+${b}\\sqrt{${n}}-${c}\\sqrt{${n}}=${surd(k, n)}`, `All are lots of $\\sqrt{${n}}$, so collect them.`)] };
} },
{ id: 'surd-product', section: 'surds', name: 'Multiply two square roots with letters', level: 2, make(r) {
  const n = r.pick([2, 3, 5, 6, 7]), k = r.int(2, 5), p = r.int(1, 5); let q; do q = r.int(1, 7); while ((p + q) % 2 || p === q); const e = (p + q) / 2, x = 1.6;
  must(near(Math.sqrt(n * x ** p) * Math.sqrt(n * k * k * x ** q), n * k * x ** e), 'product');
  return { q: `Given that $x>0$, simplify fully $\\sqrt{${n}${pw('x', p)}}\\times\\sqrt{${n * k * k}${pw('x', q)}}$.`, a: `$${n * k}${pw('x', e)}$`,
    steps: [m(`=\\sqrt{${n}${pw('x', p)}\\times${n * k * k}${pw('x', q)}}`, 'Put both under one root.'), m(`=\\sqrt{${(n * k) ** 2}${pw('x', 2 * e)}}`, 'Multiply the numbers and add the powers.'), m(`=${n * k}${pw('x', e)}`, 'Take the square root of the number and halve the power.')] };
} },
{ id: 'rationalise-two', section: 'rationalise', name: 'Rationalise a two-term denominator', level: 2, make(r) {
  const n = r.pick([2, 3, 5, 6, 7]), a = r.nz(-6, 6), b = r.nz(-3, 3), c = r.int(1, 6), s = r.pick([1, -1]), D = c * c - n; if (D === 0) return this.make(r);
  const P = a * c - b * s * n, Q = b * c - a * s; if (Q === 0) return this.make(r); must(near((a + b * Math.sqrt(n)) / (c + s * Math.sqrt(n)), (P + Q * Math.sqrt(n)) / D), 'rationalise');
  const [q1, q2] = red(Q, D), rt = `\\sqrt{${n}}`, num = surdSum(a, b, n), den = surdSum(c, s, n), con = surdSum(c, -s, n), ans = P === 0 ? sum([[[q1, q2], rt]]) : `${fr(P, D)}${q1 > 0 ? '+' : ''}${sum([[[q1, q2], rt]])}`;
  return { q: `Write $\\dfrac{${num}}{${den}}$ in the form $p+q${rt}$, where $p$ and $q$ are rational.`, a: `$${ans}$`,
    steps: [m(`\\dfrac{(${num})(${con})}{(${den})(${con})}`, 'Multiply top and bottom by the same two terms with the opposite sign between them.'), m(`(${den})(${con})=${c * c}-${n}=${D}`, 'Difference of two squares, so the surds cancel.'), m(`(${num})(${con})=${surdSum(P, Q, n)}`, `Four products. Remember $${rt}\\times${rt}=${n}$.`), m(`=${ans}`, D === 1 ? 'The bottom is 1.' : `Divide each term by $${D}$.`)] };
} },
{ id: 'one-coefficient', section: 'coefficients', name: 'Find one coefficient in a product', level: 2, make(r) {
  const a = [r.int(1, 5), r.nz(-5, 5), r.nz(-5, 5)], b = [r.int(1, 5), r.nz(-5, 5), r.nz(-5, 5)], parts = [a[0] * b[2], a[1] * b[1], a[2] * b[0]], T = parts[0] + parts[1] + parts[2];
  must(T === mul(a, b)[2], 'coefficient'); const up = c => sum([[c[0], ''], [c[1], 'x'], [c[2], 'x^2']]);
  return { q: `Find the coefficient of $x^2$ in $(${up(a)})(${up(b)})$.`, a: `$${T}$`,
    steps: [m(`${a[0]}\\times${br(b[2])}=${parts[0]}`, 'Constant from the first bracket, $x^2$ from the second.'), m(`${br(a[1])}\\times${br(b[1])}=${parts[1]}`, '$x$ from each bracket.'), m(`${br(a[2])}\\times${b[0]}=${parts[2]}`, '$x^2$ from the first, constant from the second.'), m(`${parts[0]}${sg(parts[1])}${sg(parts[2])}=${T}`, 'Add them.')] };
} },
{ id: 'divide-linear', section: 'division', name: 'Divide a cubic by a linear factor', level: 2, make(r) {
  const h = r.nz(-4, 4), a = r.int(1, 3), b = r.nz(-6, 6), c = r.nz(-7, 7), f = mul([1, -h], [a, b, c]); if (f[1] === 0 || f[2] === 0) return this.make(r); must(val(f, h) === 0, 'factor');
  return { q: `$${lin(1, -h)}$ is a factor of $${poly(f)}$. Write the cubic as $${lin(1, -h)}$ times a quadratic.`, a: `$${lin(1, -h)}(${poly([a, b, c])})$`,
    steps: [m(`${poly(f)}\\equiv${lin(1, -h)}(ax^2+bx+c)`, 'A cubic is a linear factor times a quadratic.'), m(`x^3:\\quad a=${a}`, '$x^3$ comes only from $x\\times ax^2$.'), m(`\\text{constant}:\\quad ${sum([[-h, 'c']])}=${f[3]}\\ \\Rightarrow\\ c=${c}`, 'The constant comes only from the two constants.'), m(`x^2:\\quad ${sum([[1, 'b'], [-h, 'a']])}=${f[1]}\\ \\Rightarrow\\ b=${b}`, '$x^2$ comes from two products. Use the value of $a$.'), m(`x:\\quad ${sum([[1, 'c'], [-h, 'b']])}=${c}${sg(-h * b)}=${f[2]}`, 'The unused term is a check, and it matches.')] };
} },
{ id: 'unknown-factor', section: 'factortheorem', name: 'Use a factor to find an unknown constant', level: 2, make(r) {
  const h = r.pick([-3, -2, 2, 3]), a = r.int(1, 2), p = r.nz(-6, 6), c = r.nz(-7, 7), d = -(a * h ** 3 + p * h * h + c * h); if (d === 0 || Math.abs(d) > 60) return this.make(r); must(val([a, p, c, d], h) === 0, 'theorem');
  const k = a * h ** 3 + c * h + d;
  return { q: `$${lin(1, -h)}$ is a factor of $${sum([[a, 'x^3']])}+px^2${sum([[1, '#'], [c, 'x'], [d, '']]).slice(1)}$. Find $p$.`, a: `$p=${p}$`,
    steps: [m(`${a === 1 ? '' : a}(${h})^3+p(${h})^2${c < 0 ? '-' : '+'}${Math.abs(c) === 1 ? '' : Math.abs(c)}(${h})${sg(d)}=0`, `The bracket is 0 when $x=${h}$, so the cubic is 0 there too.`), m(`${a * h ** 3}+${h * h}p${sg(c * h)}${sg(d)}=0`, 'Work out each term.'), m(`${h * h}p=${-k}`, 'Collect the numbers on the right.'), m(`p=${p}`, `Divide by ${h * h}.`)] };
} },
{ id: 'cubic-full', section: 'cubic', name: 'Factorise a cubic with no factor given', level: 3, make(r) {
  let a, b, u, v; do { a = r.int(2, 3); b = r.nz(-3, 3); u = r.pick([-3, -2, -1, 1, 2, 3]); v = r.nz(-5, 5); } while (gcd(a, b) > 1 || u === v); const q = mul([a, b], [1, -v]), f = mul([1, -u], q); if (f[1] === 0 || f[2] === 0) return this.make(r);
  must(val(f, u) === 0 && val(f, v) === 0 && near(val(f, -b / a), 0), 'roots');
  return { q: `Factorise $\\mathrm{f}(x)=${poly(f)}$ completely.`, a: `$${lin(1, -u)}${lin(a, b)}${lin(1, -v)}$`,
    steps: [m(`\\mathrm{f}(${u})=${u === 1 ? '' : ''}${f[0] * u ** 3}${sg(f[1] * u * u)}${sg(f[2] * u)}${sg(f[3])}=0`, `Test small numbers that divide ${Math.abs(f[3])}. This one works, so $${lin(1, -u)}$ is a factor. You may have found $${lin(1, -v)}$ first, which leads to the same answer.`), m(`${poly(f)}=${lin(1, -u)}(${poly(q)})`, 'Divide it out by comparing coefficients. Get the first and last terms, then the middle.'), m(`${poly(q)}=${lin(a, b)}${lin(1, -v)}`, 'Factorise the quadratic.'), m(`\\mathrm{f}(x)=${lin(1, -u)}${lin(a, b)}${lin(1, -v)}`, `Write the whole product. The first terms multiply to $${a}x^3$, as they should.`)] };
} },
];
