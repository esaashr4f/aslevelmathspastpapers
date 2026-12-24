// Fresh-number practice for "Binomial expansion". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, e = 1e-7) => Math.abs(a - b) < e * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const br = v => (v < 0 ? `(${v})` : `${v}`);
const clean = v => { v = parseFloat(v.toPrecision(12)); return `${v}`; };
// n significant figures, without exponent form
const sf = (v, n = 3) => { if (v === 0) return '0'; const p = Math.floor(Math.log10(Math.abs(v))), k = Math.max(0, n - 1 - p); let s = v.toFixed(k); if (n - 1 - p < 0) { const q = 10 ** (p - n + 1); s = `${Math.round(v / q) * q}`; } return s; };
const safe = (v, n = 3) => { const p = Math.floor(Math.log10(Math.abs(v))), u = 10 ** (p - n + 1), f = Math.abs(v / u) % 1; return Math.abs(f - 0.5) > 0.02; }; // not on a rounding edge
const C = (n, r) => { let c = 1; for (let i = 0; i < r; i++) c = c * (n - i) / (i + 1); return Math.round(c); };
const nCr = (n, r) => `{}^{${n}}\\mathrm{C}_{${r}}`;
const mul = (a, b) => red(a[0] * b[0], a[1] * b[1]), add = (a, b) => red(a[0] * b[1] + b[0] * a[1], a[1] * b[1]), pw = (a, k) => red(a[0] ** k, a[1] ** k), val = a => a[0] / a[1];
const F = a => fr(a[0], a[1]);
// coefficients of (1+cx)^(n) as exact fractions, n and c = [num,den]
const ser = (n, c, k) => { const o = [[1, 1]]; let b = [1, 1]; for (let i = 1; i <= k; i++) { b = mul(b, mul(add(n, [1 - i, 1]), [1, i])); o.push(mul(b, pw(c, i))); } return o; };
const poly = (cs, v = 'x') => sum(cs.map((c, i) => [c, i === 0 ? '' : i === 1 ? v : `${v}^${i}`]));
const at = (cs, x) => cs.reduce((s, c, i) => s + val(c) * x ** i, 0);
// check a series against the true function: the error must shrink like x^(k+1)
const good = (cs, f) => { const e = h => Math.abs(at(cs, h) - f(h)), h = 0.004; must(e(h) < 400 * Math.abs(h) ** 1.9 * (1 + Math.abs(f(0))) && (e(h) < 1e-11 || e(h) / Math.max(e(h / 2), 1e-16) > 2 ** (cs.length - 0.5)), 'series'); };
const N = n => (n[1] === 1 ? `${n[0]}` : `${n[0] < 0 ? '-' : ''}\\frac{${Math.abs(n[0])}}{${n[1]}}`);
const nx = (c, v = 'x') => sum([[c, v]]);
const inB = c => `\\left(${nx(c)}\\right)`;
const full = (n, c, k) => { let s = `1+${n[0] < 0 || n[1] > 1 ? `\\left(${N(n)}\\right)` : N(n)}${inB(c)}`, top = `\\left(${N(n)}\\right)`; for (let i = 2; i <= k; i++) { top += `\\left(${N(add(n, [1 - i, 1]))}\\right)`; s += `+\\dfrac{${top}}{${i}!}${inB(c)}^${i}`; } return s + '+\\dots'; };

module.exports = [
{ id: 'ncr', section: 'choose', name: 'Find n from a binomial coefficient', level: 2, make(r) {
  const n = r.int(5, 20), K = n * (n - 1) / 2; must(C(n, 2) === K, 'nC2');
  return { q: `Given that ${'$' + nCr('n', 2)}=${K}$, find $n$.`.replace('{}^{n}', '{}^n').replace('_{2}', '_2'), a: `$n=${n}$`, steps: [m('\\dfrac{n!}{2!\\,(n-2)!}=\\dfrac{n(n-1)}{2}', '$n!=n(n-1)\\times(n-2)!$, so $(n-2)!$ cancels.'), m(`n(n-1)=${2 * K}\\ \\Rightarrow\\ n^2-n-${2 * K}=0`, `Set it equal to ${K} and multiply by 2.`), m(`(n-${n})(n+${n - 1})=0`, `Two numbers with product $-${2 * K}$ and sum $-1$.`), m(`n=${n}`, '$n$ must be a positive whole number.')] };
} },
{ id: 'expand-first', section: 'expand', name: 'First four terms of a whole-number power', level: 1, make(r) {
  const n = r.int(5, 9), a = r.int(1, 3), b = r.pick([-4, -3, -2, 2, 3, 4]), cs = [0, 1, 2, 3].map(k => [C(n, k) * a ** (n - k) * b ** k, 1]); if (gcd(a, b) > 1 || (a === 3 && b === 2 && n === 5)) return this.make(r);
  good(cs, x => (a + b * x) ** n); const B = `\\left(${sum([[b, 'x']])}\\right)`, A = k => (a === 1 ? '' : `\\times${a}^{${k}}`);
  return { q: `Find the first four terms of $(${sum([[a, ''], [b, 'x']])})^${n}$ in ascending powers of $x$.`, a: `$${poly(cs)}+\\dots$`, steps: [m(`${a === 1 ? 1 : `${a}^${n}`}+${n}${A(n - 1)}${B}+${C(n, 2)}${A(n - 2)}${B}^2+${C(n, 3)}${A(n - 3)}${B}^3`, `The numbers in front are $${nCr(n, 1)}=${n}$, $${nCr(n, 2)}=${C(n, 2)}$ and $${nCr(n, 3)}=${C(n, 3)}$. Keep the brackets.`), m(`=${poly(cs)}+\\dots`, `$${B}^2=${b * b}x^2$ and $${B}^3=${sum([[b ** 3, 'x^3']])}$.`)] };
} },
{ id: 'one-coeff', section: 'term', name: 'Find one coefficient', level: 1, make(r) {
  const n = r.int(6, 10), k = r.int(3, 5), a = r.int(2, 3), b = r.pick([-5, -4, -3, -2, 2, 3, 4, 5]); if (gcd(a, b) > 1 || (a === 3 && b === -2 && n === 8)) return this.make(r); const ans = C(n, k) * a ** (n - k) * b ** k;
  let p = [1]; for (let i = 0; i < n; i++) p = Array.from({ length: p.length + 1 }, (_, j) => (p[j] || 0) * a + (p[j - 1] || 0) * b); must(p[k] === ans, 'multiply out');
  return { q: `Find the coefficient of $x^${k}$ in the expansion of $(${sum([[a, ''], [b, 'x']])})^{${n}}$.`, a: `$${ans}$`, steps: [m(`${nCr(n, k)}\\times${a}^{${n - k}}\\times(${b}x)^${k}`, `$x^${k}$ needs $${b}x$ from ${k} brackets, and ${a} from the other ${n - k}.`), m(`=${C(n, k)}\\times${a ** (n - k)}\\times${br(b ** k)}x^${k}`, `The power acts on $${b}$ as well as on $x$.`), m(`=${ans}x^${k}`, 'The coefficient is the number only.')] };
} },
{ id: 'constant', section: 'term', name: 'Find a constant term', level: 3, make(r) {
  let p, q, n, k; do { p = r.int(1, 3); q = r.int(1, 2); n = r.int(5, 9); k = p * n / (p + q); } while (k % 1 || n === 6); const a = r.int(1, 3), b = r.int(1, 4), ans = C(n, k) * a ** (n - k) * b ** k; must(p * (n - k) - q * k === 0, 'power 0');
  const X = sum([[a, p === 1 ? 'x' : `x^${p}`]]), Y = `\\dfrac{${b}}{${q === 1 ? 'x' : `x^${q}`}}`;
  return { q: `Find the constant term in the expansion of $\\left(${X}+${Y}\\right)^${n}$.`, a: `${ans}`, steps: [m(`${nCr(n, 'r')}\\left(${X}\\right)^{${n}-r}\\left(${Y}\\right)^r`, 'Write the general term.'), m(`${p === 1 ? '' : p}(${n}-r)-${q === 1 ? '' : q}r=0\\ \\Rightarrow\\ r=${k}`, 'A constant term has power of $x$ equal to 0.'), m(`${nCr(n, k)}\\times${a}^{${n - k}}\\times${b}^{${k}}=${ans}`, `$${nCr(n, k)}=${C(n, k)}$. Raise both numbers to their powers.`)] };
} },
{ id: 'find-na', section: 'term', name: 'Find n and a from the first terms', level: 3, make(r) {
  const n = r.int(4, 12), a = r.pick([-3, -2, 2, 3, 4]), c1 = n * a, c2 = C(n, 2) * a * a; must(near(c2 / c1 ** 2, (n - 1) / (2 * n)), 'ratio');
  return { q: `The expansion of $(1+ax)^n$, where $n$ is a positive integer, begins $${sum([[1, ''], [c1, 'x'], [c2, 'x^2']])}$. Find $n$ and $a$.`, a: `$n=${n}$ and $a=${a}$`, steps: [m(`na=${c1},\\qquad\\dfrac{n(n-1)}{2}a^2=${c2}`, 'Match the coefficients of $x$ and $x^2$.'), m(`\\dfrac{n(n-1)}{2}\\times\\dfrac{${c1 * c1}}{n^2}=${c2}`, `Put in $a=\\dfrac{${c1}}{n}$.`), m(`${c1 * c1}(n-1)=${2 * c2}n`, 'Cancel one $n$, then multiply both sides by $2n$.'), m(`n=\\dfrac{${c1 * c1}}{${c1 * c1 - 2 * c2}}=${n},\\quad a=${a}`, 'Collect the $n$ terms, divide, then go back for $a$.')] };
} },
{ id: 'product', section: 'link', name: 'Coefficient of x² in a product', level: 2, make(r) {
  const n = r.int(4, 7), a = r.nz(-4, 4), b = r.pick([-3, -2, 2, 3]), c = r.int(2, 5), c1 = n * b, c2 = C(n, 2) * b * b, ans = c * c2 + a * c1; const f = x => (c + a * x) * (1 + b * x) ** n, h = 1e-3; must(Math.abs((f(h) + f(-h) - 2 * f(0)) / (2 * h * h) - ans) < 0.5, 'second difference');
  return { q: `Find the coefficient of $x^2$ in the expansion of $(${sum([[c, ''], [a, 'x']])})(${sum([[1, ''], [b, 'x']])})^${n}$.`, a: `$${ans}$`, steps: [m(`(${sum([[1, ''], [b, 'x']])})^${n}=${sum([[1, ''], [c1, 'x'], [c2, 'x^2']])}+\\dots`, `$${nCr(n, 1)}=${n}$ and $${nCr(n, 2)}=${C(n, 2)}$.`), m(`${c}\\times${c2}x^2=${c * c2}x^2`, 'Constant with $x^2$.'), m(`${sum([[a, 'x']])}\\times(${c1}x)=${sum([[a * c1, 'x^2']])}`, '$x$ with $x$.'), m(`${sum([[c * c2, ''], [a * c1, '']])}=${ans}`, 'Add the coefficients.')] };
} },
{ id: 'largest', section: 'prob', name: 'Find the largest term', level: 3, make(r) {
  const n = r.int(12, 60), [p, d] = r.pick([[1, 5], [1, 4], [2, 5], [3, 10], [1, 10], [1, 3]]), q = d - p, x = (p * n - q) / d; if (x < 0.5 || x % 1 < 1e-9) return this.make(r); // whole x would give two equal largest terms
  const R = Math.ceil(x), T = i => C(n, i) * (p / d) ** i * (q / d) ** (n - i), all = Array.from({ length: n + 1 }, (_, i) => T(i)); must(all.indexOf(Math.max(...all)) === R, 'largest');
  const P = `\\left(${fr(p, d)}\\right)`, Q = `\\left(${fr(q, d)}\\right)`, top = p === 1 ? `${n}-r` : `${p}(${n}-r)`, k = q === 1 ? 'r+1' : `${q}(r+1)`;
  return { q: `In the expansion of $\\left(${fr(q, d)}+${fr(p, d)}\\right)^{${n}}$, $T_r$ is the term containing $${P}^r$. Find the value of $r$ for which $T_r$ is largest.`, a: `$r=${R}$`, steps: [m(`T_r=\\dfrac{${n}!}{r!\\,(${n}-r)!}${P}^r${Q}^{${n}-r}`, 'Write the term with factorials. For $T_{r+1}$, replace every $r$ with $r+1$.'), m(`\\dfrac{r!}{(r+1)!}=\\dfrac1{r+1},\\qquad\\dfrac{(${n}-r)!}{(${n - 1}-r)!}=${n}-r`, 'Divide $T_{r+1}$ by $T_r$. Peel one factor off the larger factorial each time.'), m(`\\dfrac{T_{r+1}}{T_r}=\\dfrac{${n}-r}{r+1}\\times${fr(p, q)}`, `There is one more factor of $${fr(p, d)}$ and one fewer of $${fr(q, d)}$.`), m(`${top}>${k}\\ \\Rightarrow\\ r<${fr(p * n - q, d)}`, 'The terms grow while this ratio is more than 1. $r+1$ is positive, so the sign stays.'), t(`The last growth is from $r=${R - 1}$ to $r=${R}$. After that the terms shrink, so $T_{${R}}$ is the largest.`, `$${fr(p * n - q, d)}$ is between ${R - 1} and ${R}.`)] };
} },
{ id: 'series-neg', section: 'series', name: 'Expand (1 + bx)ⁿ with n negative', level: 1, make(r) {
  const n = [r.int(-4, -1), 1], c = [r.pick([-4, -3, -2, -1, 2, 3, 4]), 1]; if (n[0] === -2 && c[0] === -1) return this.make(r); const cs = ser(n, c, 3); good(cs, x => (1 + c[0] * x) ** n[0]);
  const b = sum([[1, ''], [c[0], 'x']]), k = -n[0];
  return { q: `Expand $\\dfrac{1}{${k === 1 ? b : `(${b})^${k}`}}$ up to the term in $x^3$.`, a: `$${poly(cs)}+\\dots$`, steps: [m(`(${b})^{${n[0]}}`, 'One over a power is a negative power.'), m(full(n, c, 3), `Use the series with $n=${n[0]}$ and $${nx(c)}$ in the place of $x$.`), m(`=${poly(cs)}+\\dots`, 'Work out each term. Raise the number in the bracket to the power too.')] };
} },
{ id: 'series-frac', section: 'series', name: 'Expand (1 + bx)ⁿ with n a fraction', level: 2, make(r) {
  const n = r.pick([[1, 2], [-1, 2], [1, 3], [-1, 3], [3, 2], [2, 3]]), c = [r.pick([-1, 1]) * r.int(1, 3) * n[1], 1], cs = ser(n, c, 2); good(cs, x => (1 + c[0] * x) ** val(n)); const b = sum([[1, ''], [c[0], 'x']]);
  return { q: `Expand $(${b})^{${N(n)}}$ up to the term in $x^2$.`, a: `$${poly(cs)}+\\dots$`, steps: [m(full(n, c, 2), `$n=${N(n)}$ and $n-1=${N(add(n, [-1, 1]))}$.`), m(`${nx(cs[1])}\\ \\text{ and }\\ ${nx(cs[2], 'x^2')}`, `$${inB(c)}^2=${c[0] ** 2}x^2$.`), m(`${poly(cs)}+\\dots`, 'Put the terms together.')] };
} },
{ id: 'valid', section: 'valid', name: 'State the range of validity', level: 1, make(r) {
  let a, b; do { a = r.int(1, 9); b = r.pick([-7, -5, -4, -3, -2, 2, 3, 4, 5, 7]); } while (gcd(a, b) > 1 || (a === 3 && b === -2) || (a === 1 && b === 3)); const n = r.pick(['-1', '-2', '\\frac12', '-\\frac13']), B = Math.abs(b); must(near(Math.abs(b * (a / B) / a), 1), 'edge');
  const st = a === 1 ? [] : [m(`${sum([[a, ''], [b, 'x']])}=${a}\\left(${sum([[1, ''], [[b, a], 'x']])}\\right)`, `Take out ${a}, so the bracket starts with 1.`)];
  return { q: `State the values of $x$ for which the expansion of $(${sum([[a, ''], [b, 'x']])})^{${n}}$ is valid.`, a: `$|x|<${fr(a, B)}$`, steps: [...st, m(`\\left|${sum([[[b, a], 'x']])}\\right|<1`, 'The part after the 1 must be between $-1$ and $1$.'), m(`|x|<${fr(a, B)}`, 'Rearrange for $x$. Keep the strict sign.')] };
} },
{ id: 'general', section: 'general', name: 'Expand (a + bx)ⁿ', level: 2, make(r) {
  const [a, n, A] = r.pick([[4, [1, 2], [2, 1]], [9, [1, 2], [3, 1]], [4, [-1, 2], [1, 2]], [9, [-1, 2], [1, 3]], [8, [1, 3], [2, 1]], [27, [1, 3], [3, 1]], [2, [-2, 1], [1, 4]], [3, [-1, 1], [1, 3]], [2, [-3, 1], [1, 8]], [4, [3, 2], [8, 1]], [16, [1, 2], [4, 1]]]); let b; do b = r.nz(-5, 5); while (gcd(a, b) > 1 || ['4,-1,-1', '4,3,3', '2,1,-3', '8,-3,1'].includes([a, b, n[0]].join()));
  const c = red(b, a), s = ser(n, c, 2), cs = s.map(v => mul(v, A)); must(near(a ** val(n), val(A)), 'front'); good(cs, x => (a + b * x) ** val(n)); const t0 = sum([[1, ''], [c, 'x']]);
  return { q: `Expand $(${sum([[a, ''], [b, 'x']])})^{${N(n)}}$ up to the term in $x^2$, and state the values of $x$ for which it is valid.`, a: `$${poly(cs)}+\\dots$ for $|x|<${fr(a, Math.abs(b))}$`, steps: [m(`${a}^{${N(n)}}\\left(${t0}\\right)^{${N(n)}}=${F(A)}\\left(${t0}\\right)^{${N(n)}}`, `Take out ${a}. It keeps the power, so the number in front is $${F(A)}$.`), m(full(n, c, 2), `Expand the bracket with $n=${N(n)}$.`), m(`=${poly(s)}+\\dots`, 'Square the whole of the bracket in the third term.'), m(`${poly(cs)}+\\dots`, `Multiply every term by $${F(A)}$.`), m(`\\left|${sum([[c, 'x']])}\\right|<1\\ \\Rightarrow\\ |x|<${fr(a, Math.abs(b))}`, 'Use the bracket that starts with 1.')] };
} },
{ id: 'quotient', section: 'combine', name: 'Expand a quotient', level: 2, make(r) {
  const a = r.int(2, 6), b = r.nz(-5, 5), k = r.int(1, 3), c = r.pick([-3, -2, 2, 3]), s = ser([-k, 1], [c, 1], 2).map(v => v[0]), cs = [a, a * s[1] + b, a * s[2] + b * s[1]].map(v => [v, 1]); if (!cs[1][0] || !cs[2][0]) return this.make(r); good(cs, x => (a + b * x) / (1 + c * x) ** k); const B = sum([[1, ''], [c, 'x']]), T = sum([[a, ''], [b, 'x']]);
  return { q: `Expand $\\dfrac{${T}}{${k === 1 ? B : `(${B})^${k}`}}$ up to the term in $x^2$.`, a: `$${poly(cs)}+\\dots$`, steps: [m(`(${T})(${B})^{-${k}}`, 'Dividing by a bracket is multiplying by its negative power.'), m(`(${B})^{-${k}}=${poly(s.map(v => [v, 1]))}+\\dots`, 'Expand the power first.'), m(`x:\\quad ${sum([[a * s[1], ''], [b, '']])}=${cs[1][0]}`, `$${a}\\times${br(s[1])}$ and $${br(b)}\\times1$.`), m(`x^2:\\quad ${sum([[a * s[2], ''], [b * s[1], '']])}=${cs[2][0]}`, `$${a}\\times${br(s[2])}$ and $${br(b)}\\times${br(s[1])}$.`), m(`${poly(cs)}+\\dots`, 'Collect.')] };
} },
{ id: 'unknowns', section: 'combine', name: 'Find a and b from the start of an expansion', level: 3, make(r) {
  const a = r.int(2, 6), b = r.nz(-5, 5), k = r.int(1, 3), c = r.pick([-3, -2, 2, 3]), s1 = -k * c, c1 = a * s1 + b; if (!c1) return this.make(r); good([[a, 1], [c1, 1]], x => (a + b * x) / (1 + c * x) ** k); const B = sum([[1, ''], [c, 'x']]);
  return { q: `The expansion of $\\dfrac{a+bx}{${k === 1 ? B : `(${B})^${k}`}}$ begins $${sum([[a, ''], [c1, 'x']])}$. Find $a$ and $b$.`, a: `$a=${a}$ and $b=${b}$`, steps: [m(`(a+bx)(${sum([[1, ''], [s1, 'x']])}+\\dots)`, `Expand $(${B})^{-${k}}$ as far as $x$.`), m(`a=${a}`, 'Match the constants.'), m(`${s1 < 0 ? '-' : ''}${Math.abs(s1) === 1 ? '' : Math.abs(s1)}a+b=${c1}`, 'Two products give an $x$ term.'), m(`b=${c1}-${br(a * s1)}=${b}`, `Put in $a=${a}$.`)] };
} },
{ id: 'two-ranges', section: 'combine', name: 'Range of validity for two series', level: 2, make(r) {
  let a, b, c, d; do { a = r.int(1, 6); b = r.int(1, 7); c = r.int(1, 6); d = r.int(1, 7); } while (gcd(a, b) > 1 || gcd(c, d) > 1 || a * d === b * c); const lo = a / b < c / d ? [a, b] : [c, d], hi = a / b < c / d ? [c, d] : [a, b]; must(val(lo) < val(hi), 'order');
  return { q: `The expansions of $(${sum([[a, ''], [b, 'x']])})^{-2}$ and $\\sqrt{${sum([[c, ''], [-d, 'x']])}}$ are multiplied together. For what values of $x$ is the result valid? Give a reason.`, a: `$|x|<${F(lo)}$`, steps: [m(`(${sum([[a, ''], [b, 'x']])})^{-2}:\\quad |x|<${fr(a, b)}`, a === 1 ? `$|${sum([[b, 'x']])}|<1$.` : `Take out ${a}, then the part after the 1 must be between $-1$ and $1$.`), m(`\\sqrt{${sum([[c, ''], [-d, 'x']])}}:\\quad |x|<${fr(c, d)}`, 'The same method. The minus sign does not matter inside the modulus.'), t(`Both must be valid. $|x|<${F(lo)}$ lies inside $|x|<${F(hi)}$, so the answer is $|x|<${F(lo)}$.`, 'State both ranges and why you chose this one.')] };
} },
{ id: 'root', section: 'approx', name: 'Estimate a square root', level: 2, make(r) {
  const s = r.int(4, 12), d = r.pick([-2, -1, 1, 2]); if (gcd(s * s, d) > 1) return this.make(r); const K = s * s + d, x = [d, s * s], X = d / (s * s), est = s * (1 + X / 2 - X * X / 8); must(Math.abs(est - Math.sqrt(K)) < 1e-3 * 0.5, 'close');
  return { q: `Use the first three terms of $\\sqrt{1+x}$ to estimate $\\sqrt{${K}}$ to 3 decimal places.`, a: `$${est.toFixed(3)}$`, steps: [m(`\\sqrt{1+x}=1+\\tfrac12x-\\tfrac18x^2+\\dots`, 'Expand first.'), m(`\\sqrt{${K}}=\\sqrt{${s * s}\\left(${sum([[1, ''], [x, '']])}\\right)}=${s}\\sqrt{${sum([[1, ''], [x, '']])}}`, `Take out ${s * s}, the nearest square number, so that $x$ is close to 0.`), m(`x=${F(x)}`, 'This is well inside $|x|<1$.'), m(`${s}\\left(1${d < 0 ? '-' : '+'}\\dfrac{${Math.abs(d) === 1 ? 1 : Math.abs(d)}}{${2 * s * s}}-\\dfrac{${d * d}}{${8 * s ** 4}}\\right)=${est.toFixed(3)}`, `Substitute, then multiply by ${s}.`)] };
} },
{ id: 'partial', section: 'patterns', name: 'Expand using partial fractions', level: 3, make(r) {
  let a, b, A, B; do { a = r.pick([-3, -2, -1, 1, 2, 3]); b = r.pick([-3, -2, -1, 1, 2, 3]); A = r.nz(-4, 5); B = r.nz(-4, 5); } while (a === b || A + B === 0 || A * a + B * b === 0 || A * a * a + B * b * b === 0 || A * b + B * a === 0);
  const cs = [A + B, -A * a - B * b, A * a * a + B * b * b].map(v => [v, 1]); good(cs, x => (A + B + (A * b + B * a) * x) / ((1 + a * x) * (1 + b * x))); const p = sum([[1, ''], [a, 'x']]), q = sum([[1, ''], [b, 'x']]), M = Math.max(Math.abs(a), Math.abs(b)), pf = `${fr(1, 1) && A < 0 ? '-' : ''}\\dfrac{${Math.abs(A)}}{${p}}${B < 0 ? '-' : '+'}\\dfrac{${Math.abs(B)}}{${q}}`;
  const e1 = `\\left(${sum([[1, ''], [-a, 'x'], [a * a, 'x^2']])}\\right)`, e2 = `\\left(${sum([[1, ''], [-b, 'x'], [b * b, 'x^2']])}\\right)`;
  return { q: `Express $\\dfrac{${sum([[A + B, ''], [A * b + B * a, 'x']])}}{(${p})(${q})}$ in partial fractions. Hence expand it up to the term in $x^2$ and state the range of validity.`, a: `$${pf}=${poly(cs)}+\\dots$ for $|x|<${fr(1, M)}$`, steps: [m(pf, `Multiply through by $(${p})(${q})$, then put in the value of $x$ that makes each bracket 0.`), m(`${sum([[A, e1], [B, e2]])}`, 'Expand each fraction as a power of $-1$.'), m(`=${poly(cs)}+\\dots`, 'Add like terms.'), m(`|x|<${fr(1, M)}`, `$|${nx([a, 1])}|<1$ and $|${nx([b, 1])}|<1$ must both hold, so take the smaller range.`)] };
} },
{ id: 'pattern', section: 'patterns', name: 'Find a function from its series', level: 3, make(r) {
  const p = r.int(2, 5), q = r.nz(-4, 5); if (p + q === 0) return this.make(r); const cs = [0, 1, 2, 3].map(k => [p * (k + 1) + q, 1]); if (cs.some(c => !c[0])) return this.make(r); good(cs, x => (p + q - q * x) / (1 - x) ** 2);
  return { q: `Given that $|x|<1$, write $${poly(cs)}+\\dots$ as a single fraction. The coefficients go up by ${p} each time.`, a: `$\\dfrac{${sum([[p + q, ''], [-q, 'x']])}}{(1-x)^2}$`, steps: [m(`${p}(1+2x+3x^2+\\dots)${q < 0 ? '-' : '+'}${Math.abs(q) === 1 ? '' : Math.abs(q)}(1+x+x^2+\\dots)`, `Going up by ${p} each time needs ${p} lots of 1, 2, 3, 4. Then adjust by $${q}$.`), m(`\\dfrac{${p}}{(1-x)^2}${q < 0 ? '-' : '+'}\\dfrac{${Math.abs(q)}}{1-x}`, 'These are the two standard series.'), m(`\\dfrac{${p}${q < 0 ? '-' : '+'}${Math.abs(q) === 1 ? '' : Math.abs(q)}(1-x)}{(1-x)^2}=\\dfrac{${sum([[p + q, ''], [-q, 'x']])}}{(1-x)^2}`, 'Use the common bottom, then expand the top.')] };
} },
];
