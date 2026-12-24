// Fresh-number practice for "Numerical methods". Every answer is computed and tested inside make().
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const fr = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); n /= g; d /= g; return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'x'],[4,'']]) -> 3x^2-x+4
const sum = ts => { let s = ''; for (const [c, v] of ts) { if (!c) continue; const a = Math.abs(c); s += (c < 0 ? '-' : s ? '+' : '') + (a === 1 && v ? '' : a) + v; } return s || '0'; };
const D = (x, n) => { const s = x.toFixed(n); return +s === 0 ? (0).toFixed(n) : s; };
const T = (x, n) => String(+x.toFixed(n));                       // rounded, no trailing zeros
const S = (x, n) => { if (!x) return '0'; const p = Math.max(0, n - 1 - Math.floor(Math.log10(Math.abs(+x.toPrecision(n))))); return x.toFixed(p); }; // n significant figures
const br = v => (Number(v) < 0 ? `(${v})` : `${v}`);
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const bis = (f, a, b) => { const s = Math.sign(f(a)); must(s && s === -Math.sign(f(b)), 'bracket'); for (let i = 0; i < 200; i++) { const c = (a + b) / 2; if (Math.sign(f(c)) === s) a = c; else b = c; } return (a + b) / 2; };
const F = '\\mathrm{f}', E = '\\mathrm{e}', DX = '\\,\\mathrm{d}x';
const iter = (g, x, n) => { const a = [x]; for (let i = 0; i < n; i++) a.push(g(a[i])); return a; };
// index after which every iterate agrees with the root to p decimal places, and two have done so
const settle = (a, root, p) => { let i = a.length - 1; while (i > 0 && a[i - 1].toFixed(p) === root.toFixed(p)) i--; return i + 1; };
const list = (a, from, to, p) => { const o = []; for (let i = from; i <= to; i++) o.push(`x_{${i + 1}}=${D(a[i], p)}`); return o.join(',\\ '); };
const trap = (y, h) => h / 2 * (y[0] + y[y.length - 1] + 2 * y.slice(1, -1).reduce((p, q) => p + q, 0));
const integral = (f, a, b) => { const n = 2000, h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; };

module.exports = [
{ id: 'num-sign', section: 'zero', name: 'Show that a root lies between two whole numbers', level: 1, make(r) {
  const a = r.int(1, 9), k = r.int(1, 3), lo = k ** 3 + a * k, hi = (k + 1) ** 3 + a * (k + 1), c = r.int(lo + 1, hi - 1), f = x => x ** 3 + a * x - c;
  must(f(k) < 0 && f(k + 1) > 0, 'signs');
  return { q: `Show that the equation $${sum([[1, 'x^3'], [a, 'x']])}=${c}$ has a root between $${k}$ and $${k + 1}$.`, a: `$${F}(${k})=${f(k)}<0$ and $${F}(${k + 1})=${f(k + 1)}>0$: change of sign, $${F}$ continuous, so a root lies between.`,
    steps: [m(`${F}(x)=${sum([[1, 'x^3'], [a, 'x'], [-c, '']])}`, 'Get 0 on one side first.'), m(`${F}(${k})=${k ** 3}+${a * k}-${c}=${f(k)}`, `Put in $x=${k}$.`), m(`${F}(${k + 1})=${(k + 1) ** 3}+${a * (k + 1)}-${c}=${f(k + 1)}`, `Put in $x=${k + 1}$.`), t(`There is a change of sign and $${F}$ is continuous, so there is a root between $${k}$ and $${k + 1}$.`, 'All of this sentence is needed.')] };
} },
{ id: 'num-sign-mixed', section: 'zero', name: 'Find the whole numbers either side of a root', level: 2, make(r) {
  const b = r.int(1, 4), c = r.int(b + 4, 30), kind = r.pick(['e', 'ln']), f = kind === 'e' ? x => Math.exp(x) + b * x - c : x => b * x + 4 * Math.log(x) - c;
  let k = kind === 'e' ? 0 : 1; while (f(k + 1) < 0) k++; must(f(k) < 0 && f(k + 1) > 0, 'signs');
  const eq = kind === 'e' ? `${E}^x+${sum([[b, 'x']])}=${c}` : `${sum([[b, 'x']])}+4\\ln x=${c}`;
  return { q: `The equation $${eq}$ has one root. Find two consecutive whole numbers that it lies between, and justify your answer.`, a: `Between $${k}$ and $${k + 1}$`,
    steps: [m(`${F}(x)=${eq.split('=')[0]}-${c}`, 'Get 0 on one side.'), m(`${F}(${k})=${S(f(k), 3)}`, 'Try whole numbers in order until the sign changes. The Table app is quick.'), m(`${F}(${k + 1})=${S(f(k + 1), 3)}`, 'The next one has the opposite sign.'), t(`There is a change of sign and $${F}$ is continuous here, so the root is between $${k}$ and $${k + 1}$.`, 'State the conclusion.')] };
} },
{ id: 'num-verify', section: 'accuracy', name: 'Prove a root to 2 decimal places', level: 2, make(r) {
  const a = r.int(1, 8), c = r.int(a + 3, 40), f = x => x ** 3 + a * x - c, x0 = bis(f, 0, 4), R = x0.toFixed(2), L = (+R - 0.005).toFixed(3), U = (+R + 0.005).toFixed(3);
  if (f(Math.round(x0)) === 0 || Math.abs(f(+L)) < 1e-3 || Math.abs(f(+U)) < 1e-3) return module.exports.find(d => d.id === 'num-verify').make(r);
  must(f(+L) < 0 && f(+U) > 0, 'bounds');
  return { q: `Show that $x=${R}$ is a root of $${sum([[1, 'x^3'], [a, 'x'], [-c, '']])}=0$ correct to 2 decimal places.`, a: `$${F}(${L})=${S(f(+L), 2)}<0$ and $${F}(${U})=${S(f(+U), 2)}>0$, so the root rounds to $${R}$.`,
    steps: [m(`${L}\\le x<${U}`, `These are the numbers that round to $${R}$. Go $0.005$ each way.`), m(`${F}(${L})=${S(f(+L), 2)}`, 'Lower bound.'), m(`${F}(${U})=${S(f(+U), 2)}`, 'Upper bound.'), t(`There is a change of sign and $${F}$ is continuous, so the root is between $${L}$ and $${U}$. Every number between them rounds to $${R}$.`, 'This links the interval to the accuracy.')] };
} },
{ id: 'num-hunt', section: 'accuracy', name: 'Use the sign change method to find a root', level: 3, make(r) {
  const b = r.int(2, 6), c = r.int(b + 2, 24), f = x => Math.log(x) + b * x - c, x0 = bis(f, 0.5, 13), R = x0.toFixed(1), k = Math.floor(x0), one = Math.floor(x0 * 10) / 10, mid = one + 0.05, L = (+R - 0.05).toFixed(2), U = (+R + 0.05).toFixed(2);
  must(k >= 1 && f(k) < 0 && f(k + 1) > 0 && f(+L) < 0 && f(+U) > 0, 'hunt');
  return { q: `Use the sign change method to find, to 1 decimal place, the root of $\\ln x+${sum([[b, 'x']])}=${c}$.`, a: `$x=${R}$`,
    steps: [m(`${F}(x)=\\ln x+${b}x-${c}`, 'Get 0 on one side.'), m(`${F}(${k})=${S(f(k), 3)},\\qquad ${F}(${k + 1})=${S(f(k + 1), 3)}`, 'Whole numbers first. The sign changes between these.'), m(`${F}(${D(one, 1)})=${S(f(+D(one, 1)), 2)},\\qquad ${F}(${D(one + 0.1, 1)})=${S(f(+D(one + 0.1, 1)), 2)}`, 'Then narrow it to one decimal place.'), m(`${F}(${D(mid, 2)})=${S(f(+D(mid, 2)), 2)}`, `The halfway value decides the rounding. The root is ${x0 < mid ? 'below' : 'above'} it.`), t(`The sign changes between $${x0 < mid ? D(one, 1) : D(mid, 2)}$ and $${x0 < mid ? D(mid, 2) : D(one + 0.1, 1)}$, and every number between these rounds to $${R}$. So $x=${R}$ to 1 decimal place.`, 'Finish with the reason for the rounding.')] };
} },
{ id: 'num-fail', section: 'signfail', name: 'Decide what a sign test tells you', level: 1, make(r) {
  const p = r.int(2, 7), k = r.int(1, 9), a = p - 1, b = p + 1, kind = r.pick(['touch', 'asym']);
  if (kind === 'touch') { const f = x => k * (x - p) ** 2; must(f(a) > 0 && f(b) > 0 && f(p) === 0, 'touch');
    return { q: `$${F}(x)=${k === 1 ? '' : k}(x-${p})^2$. A student tests $x=${a}$ and $x=${b}$ to look for a root. What do they find, and what is true?`, a: `Both values are $${k}$, so there is no change of sign. But $x=${p}$ is a root.`,
      steps: [m(`${F}(${a})=${k},\\qquad ${F}(${b})=${k}`, 'Work out both values.'), m(`${F}(${p})=0`, 'There is a root between them.'), t(`The curve touches the $x$-axis at $x=${p}$ without crossing. $${F}(x)$ is positive on both sides, so the sign does not change.`, 'Link the picture to the sign of $\\mathrm{f}(x)$.')] }; }
  const f = x => k / (x - p); must(f(a) < 0 && f(b) > 0, 'asym');
  return { q: `$${F}(x)=\\dfrac{${k}}{x-${p}}$. A student finds a change of sign between $x=${a}$ and $x=${b}$ and says there is a root between them. Is the student right?`, a: `No. $${F}$ is not continuous at $x=${p}$, and $${F}(x)$ is never 0.`,
    steps: [m(`${F}(${a})=${-k},\\qquad ${F}(${b})=${k}`, 'There is a change of sign.'), t(`$${F}$ is not defined at $x=${p}$, which is between $${a}$ and $${b}$. The graph has a vertical asymptote there.`, 'The test needs a continuous function on the whole interval.'), t(`The top of the fraction is $${k}$, which is never 0, so there is no root.`, 'A fraction is 0 only when its top is 0.')] };
} },
{ id: 'num-rearrange', section: 'rearrange', name: 'Rearrange into x = g(x)', level: 2, make(r) {
  const a = r.int(2, 6), b = r.int(2, 9), c = r.int(b + 2, 40), kind = r.pick(['exp', 'log', 'asin', 'cube']);
  if (kind === 'exp') { const x = bis(z => Math.exp(a * z) + b * z - c, 0, 4); must(Math.abs(Math.log(c - b * x) / a - x) < 1e-8, 'exp');
    return { q: `Show that $${E}^{${a}x}+${b}x=${c}$ can be written as $x=\\dfrac1{${a}}\\ln(${c}-${b}x)$.`, a: 'As printed', steps: [m(`${E}^{${a}x}=${c}-${b}x`, 'Get the exponential on its own.'), m(`${a}x=\\ln(${c}-${b}x)`, 'Take $\\ln$ of both sides.'), m(`x=\\dfrac1{${a}}\\ln(${c}-${b}x)`, `Divide by ${a}.`)] }; }
  if (kind === 'log') { const x = bis(z => a * Math.log(z - 1) + b * z - c, 1.0001, 40); must(Math.abs(1 + Math.exp((c - b * x) / a) - x) < 1e-6, 'log');
    return { q: `The equation $${a}\\ln(x-1)+${b}x=${c}$ can be written as $x=p+${E}^{q+rx}$. Find $p$, $q$ and $r$.`, a: `$p=1,\\ q=${fr(c, a)},\\ r=${fr(-b, a)}$`, steps: [m(`\\ln(x-1)=\\dfrac{${c}-${b}x}{${a}}`, `Subtract $${b}x$, then divide by ${a}. The $\\ln$ must be alone.`), m(`x-1=${E}^{\\frac{${c}-${b}x}{${a}}}`, `Raise $${E}$ to each side.`), m(`p=1,\\quad q=${fr(c, a)},\\quad r=${fr(-b, a)}`, 'Add 1, then split the power into two fractions.')] }; }
  if (kind === 'asin') { if (b * Math.PI / 2 >= a * a) return module.exports.find(d => d.id === 'num-rearrange').make(r); const x = bis(z => b * Math.asin(z / a) - z * z, 0.01, a); must(Math.abs(a * Math.sin(x * x / b) - x) < 1e-7, 'asin');
    return { q: `Rearrange $${b}\\arcsin\\left(\\dfrac{x}{${a}}\\right)=x^2$ into the form $x=p\\sin(qx^2)$.`, a: `$x=${a}\\sin\\left(${fr(1, b)}x^2\\right)$`, steps: [m(`\\arcsin\\left(\\dfrac{x}{${a}}\\right)=${fr(1, b)}x^2`, `Divide by ${b} so that $\\arcsin$ is alone.`), m(`\\dfrac{x}{${a}}=\\sin\\left(${fr(1, b)}x^2\\right)`, 'Take $\\sin$ of both sides. It undoes $\\arcsin$.'), m(`x=${a}\\sin\\left(${fr(1, b)}x^2\\right)`, `Multiply by ${a}.`)] }; }
  const x = bis(z => z ** 3 + a * z * z - c, 0, 10); must(Math.abs(Math.sqrt(c / (x + a)) - x) < 1e-8, 'cube');
  return { q: `Show that the positive root of $x^3+${a}x^2=${c}$ satisfies $x=\\sqrt{\\dfrac{${c}}{x+${a}}}$.`, a: 'As printed', steps: [m(`x^2(x+${a})=${c}`, 'Take out the common factor $x^2$.'), m(`x^2=\\dfrac{${c}}{x+${a}}`, 'Divide by the bracket.'), m(`x=\\sqrt{\\dfrac{${c}}{x+${a}}}`, 'Take the positive square root, because the root is positive.')] };
} },
{ id: 'num-iterate', section: 'iterate', name: 'Iterate to 3 decimal places', level: 1, make(r) {
  const a = r.int(2, 9), b = r.int(1, 9), s = r.int(1, 6), kind = r.pick(['root', 'ln']), g = kind === 'root' ? x => Math.cbrt(a * x + b) : x => a + Math.log(x + b), gt = kind === 'root' ? `\\sqrt[3]{${a}x_n+${b}}` : `${a}+\\ln(x_n+${b})`;
  const A = iter(g, s, 60), R = A[60], n = Math.max(3, settle(A, R, 3)); must(Math.abs(g(R) - R) < 1e-9 && n < 40 && A[n].toFixed(3) === R.toFixed(3) && A[n - 1].toFixed(3) === R.toFixed(3), 'settle');
  if (n > 12) return module.exports.find(d => d.id === 'num-iterate').make(r);
  return { q: `Use $x_{n+1}=${gt}$ with $x_1=${s}$ to find a root to 3 decimal places. Write down each iterate.`, a: `$x=${D(R, 3)}$`,
    steps: [t(`Type $${s}$ [EXE], then the formula with [Ans] in place of $x_n$.`, 'Each press of [EXE] gives the next value.'), m(list(A, 1, Math.min(4, n), 5), 'Keep at least one more place than you need.')].concat(n > 4 ? [m(list(A, 5, n, 5), 'Go on until the value rounded to 3 decimal places stops changing.')] : []).concat([m(`x=${D(R, 3)}\\ (3\\text{ d.p.})`, 'State the root, not the last iterate.')]) };
} },
{ id: 'num-iterate-trig', section: 'iterate', name: 'Iterate with a trig function, in radians', level: 2, make(r) {
  const a = r.int(5, 30) / 10, b = r.int(2, 6) / 10, c = r.pick(['sin', 'cos']), g = x => a + b * Math[c](x), s = Math.round(a), A = iter(g, s, 60), R = A[60], n = Math.max(3, settle(A, R, 3));
  must(Math.abs(g(R) - R) < 1e-9, 'fixed'); if (n > 14) return module.exports.find(d => d.id === 'num-iterate-trig').make(r);
  return { q: `Use $x_{n+1}=${a}+${b}\\${c} x_n$ with $x_1=${s}$, in radians, to find the root of $x=${a}+${b}\\${c} x$ to 3 decimal places.`, a: `$x=${D(R, 3)}$`,
    steps: [t('Set the calculator to radians, and check for the R at the top.', 'In degrees every value would be wrong.'), m(list(A, 1, Math.min(4, n), 5), `Type $${s}$ [EXE], then the formula with [Ans].`)].concat(n > 4 ? [m(list(A, 5, n, 5), 'Go on until the rounded value settles.')] : []).concat([m(`x=${D(R, 3)}\\ (3\\text{ d.p.})`, 'State the root to the accuracy asked.')]) };
} },
{ id: 'num-limit', section: 'iterate', name: 'Find the exact limit of an iteration', level: 3, make(r) {
  const p = r.int(2, 9), q = r.int(1, 6), P = p - q, Q = p * q; if (P < 1) return module.exports.find(d => d.id === 'num-limit').make(r);
  const g = x => Math.sqrt(P * x + Q), A = iter(g, p + 1, 200); must(Math.abs(A[200] - p) < 1e-6 && p * p === P * p + Q, 'limit');
  return { q: `The iteration $x_{n+1}=\\sqrt{${sum([[P, 'x_n'], [Q, '']])}}$ with $x_1=${p + 1}$ converges to $\\alpha$. Find the exact value of $\\alpha$.`, a: `$\\alpha=${p}$`,
    steps: [m(`\\alpha=\\sqrt{${sum([[P, '\\alpha'], [Q, '']])}}`, 'When the values settle, $x_n$ and $x_{n+1}$ are both $\\alpha$.'), m(`\\alpha^2${sum([[-P, '\\alpha'], [-Q, '']])}=0`, 'Square and collect the terms.'), m(`(\\alpha-${p})(\\alpha+${q})=0`, 'Factorise.'), m(`\\alpha=${p}`, `A square root is not negative, so reject $-${q}$.`)] };
} },
{ id: 'num-type', section: 'diagrams', name: 'Staircase or cobweb from the numbers', level: 1, make(r) {
  const root = r.int(10, 60) / 10, k = r.pick([-0.6, -0.5, -0.4, 0.4, 0.5, 0.6]), d = r.pick([-1, 1]) * r.int(3, 8) / 10, A = iter(x => root + k * (x - root), root + d, 4), alt = k < 0;
  must((A[1] - root) * (A[0] - root) * (alt ? -1 : 1) > 0, 'side');
  return { q: `An iteration gives $${A.map(x => D(x, 3)).join(',\\ ')}$, and it is converging to $${D(root, 1)}$. State the type of convergence, with a reason. What is the sign of the gradient of $y=\\mathrm{g}(x)$ at the root?`, a: alt ? 'Cobweb: the iterates alternate above and below the root. The gradient is negative.' : 'Staircase: the iterates all stay on one side of the root. The gradient is positive.',
    steps: [t(`Compare each value with $${D(root, 1)}$: ${A.slice(0, 4).map(x => (x > root ? 'above' : 'below')).join(', ')}.`, 'The type depends on which side of the root the values are.'), t(alt ? 'They alternate, so it is a cobweb.' : 'They stay on one side, so it is a staircase.', 'Give what the values do as the reason, not the look of the picture.'), t(`So the gradient at the root is ${alt ? 'negative' : 'positive'}.`, 'Each step multiplies the distance from the root by about the gradient. A negative number changes the side.')] };
} },
{ id: 'num-converge', section: 'converge', name: 'Use the gradient to decide on convergence', level: 2, make(r) {
  const kind = r.pick(['ln', 'exp', 'cube']), b = r.int(2, 5), c = r.int(8, 24); let f, g1, q, d, how;
  if (kind === 'ln') { const x = bis(z => Math.exp(z) + b * z - c, 0, 4); f = +x.toFixed(1); g1 = -b / (c - b * f); q = `\\ln(${c}-${b}x_n)`; d = `\\dfrac{-${b}}{${c}-${b}x}`; how = 'The derivative of the inside over the inside.'; must(Math.abs(Math.log(c - b * x) - x) < 1e-8, 'root'); }
  else if (kind === 'exp') { const x = bis(z => Math.exp(z) + b * z - c, 0, 4); f = +x.toFixed(1); g1 = -Math.exp(f) / b; q = `\\dfrac{${c}-${E}^{x_n}}{${b}}`; d = `-\\dfrac{${E}^x}{${b}}`; how = `The constant part goes, and $${E}^x$ differentiates to itself.`; }
  else { const x = bis(z => z ** 3 + b * z - c, 0, 4); f = +x.toFixed(1); g1 = -3 * f * f / b; q = `\\dfrac{${c}-x_n^3}{${b}}`; d = `-\\dfrac{3x^2}{${b}}`; how = 'Differentiate the power, and keep the division.'; }
  if (Math.abs(Math.abs(g1) - 1) < 0.15) return module.exports.find(z => z.id === 'num-converge').make(r); const ok = Math.abs(g1) < 1;
  return { q: `The iteration $x_{n+1}=${q}$ is used to look for a root $\\alpha$ close to $${D(f, 1)}$. By considering a gradient, decide whether it converges to $\\alpha$.`, a: ok ? `It converges: $|\\mathrm{g}'(${D(f, 1)})|=${S(Math.abs(g1), 3)}<1$` : `It does not converge to $\\alpha$: $|\\mathrm{g}'(${D(f, 1)})|=${S(Math.abs(g1), 3)}>1$`,
    steps: [m(`\\mathrm{g}'(x)=${d}`, how), m(`\\mathrm{g}'(${D(f, 1)})=${S(g1, 3)}`, 'Use the value close to the root.'), t(`$|\\mathrm{g}'(${D(f, 1)})|=${S(Math.abs(g1), 3)}${ok ? '<1$, so it converges' : '>1$, so it does not converge'} to $\\alpha$.`, 'Compare the size with 1. The minus sign is not the reason.')] };
} },
{ id: 'num-never', section: 'converge', name: 'Show that an iteration cannot converge', level: 3, make(r) {
  const p = r.int(1, 3), b = r.int(2, 3 * p * p + 1), lo = p ** 3 + b * p, hi = (p + 1) ** 3 + b * (p + 1), c = r.int(lo + 1, hi - 1); if (3 * p * p <= b) return module.exports.find(z => z.id === 'num-never').make(r);
  const x = bis(z => z ** 3 + b * z - c, p, p + 1); must(3 * x * x / b > 1, 'steep');
  return { q: `The equation $x^3+${b}x=${c}$ has one root $\\alpha$, with $${p}<\\alpha<${p + 1}$. Show that $x_{n+1}=\\dfrac{${c}-x_n^3}{${b}}$ cannot converge to $\\alpha$, however close the start is.`, a: `$\\mathrm{g}'(\\alpha)<-${fr(3 * p * p, b)}<-1$, so $|\\mathrm{g}'(\\alpha)|>1$`,
    steps: [m(`\\mathrm{g}'(x)=-\\dfrac{3x^2}{${b}}`, 'Differentiate the right-hand side.'), m(`\\alpha>${p}\\ \\Rightarrow\\ \\alpha^2>${p * p}`, 'Both sides are positive, so squaring keeps the order.'), m(`\\mathrm{g}'(\\alpha)<-\\dfrac{3\\times${p * p}}{${b}}=-${fr(3 * p * p, b)}`, 'Multiplying by a negative number reverses the inequality.'), t(`This is less than $-1$, so $|\\mathrm{g}'(\\alpha)|>1$ and the iteration cannot converge to $\\alpha$.`, 'Trying starting values would not prove this.')] };
} },
{ id: 'num-newton', section: 'newton', name: 'Use Newton-Raphson on a cubic', level: 1, make(r) {
  const a = r.int(1, 9), k = r.int(1, 3), c = r.int(k ** 3 + a * k + 1, (k + 1) ** 3 + a * (k + 1) - 1), f = x => x ** 3 + a * x - c, g = x => x - f(x) / (3 * x * x + a), A = iter(g, k, 30), R = A[30], n = Math.max(2, settle(A, R, 4)); must(Math.abs(f(R)) < 1e-7 && n < 12, 'newton');
  return { q: `Use the Newton-Raphson method with $x_1=${k}$ to find the root of $${sum([[1, 'x^3'], [a, 'x'], [-c, '']])}=0$ to 4 decimal places.`, a: `$x=${D(R, 4)}$`,
    steps: [m(`${F}'(x)=3x^2+${a}`, `$${F}(x)$ is the left side, because the right side is 0.`), m(`x_{n+1}=x_n-\\dfrac{x_n^3+${sum([[a, 'x_n']])}-${c}}{3x_n^2+${a}}`, 'Write the formula with both put in. It shows the method.'), m(`x_2=${k}-\\dfrac{${f(k)}}{${3 * k * k + a}}=${D(A[1], 6)}`, 'First step.'), m(list(A, 2, n, 6), 'Use [Ans] and keep pressing [EXE].'), m(`x=${D(R, 4)}\\ (4\\text{ d.p.})`, 'Two in a row agree when rounded.')] };
} },
{ id: 'num-newton-fail', section: 'newton', name: 'Find the starting values that fail', level: 2, make(r) {
  const p = r.int(-4, 4); let q; do q = p + 2 * r.int(1, 3); while (p + q === 0 && p * q === 0); const b = -3 * (p + q) / 2, c = 3 * p * q, d = r.nz(-9, 9), f1 = x => 3 * x * x + 2 * b * x + c; must(f1(p) === 0 && f1(q) === 0, 'stationary');
  return { q: `$${F}(x)=${sum([[1, 'x^3'], [b, 'x^2'], [c, 'x'], [d, '']])}$. Find the two values of $x_1$ for which the Newton-Raphson method cannot give an $x_2$, and explain why.`, a: `$x_1=${p}$ and $x_1=${q}$, because $${F}'(x_1)=0$`,
    steps: [m(`${F}'(x)=${sum([[3, 'x^2'], [2 * b, 'x'], [c, '']])}`, `The method divides by $${F}'(x_1)$.`), m(`${sum([[3, 'x^2'], [2 * b, 'x'], [c, '']])}=0\\ \\Rightarrow\\ ${sum([[1, 'x^2'], [2 * b / 3, 'x'], [c / 3, '']])}=0`, 'It fails when this is 0. Divide by 3.'), m(`x=${p}\\ \\text{ or }\\ x=${q}`, 'Factorise.'), t('At these values the formula divides by 0. They are stationary points, so the tangent is horizontal and never meets the $x$-axis.', 'Give the calculation and what it means.')] };
} },
{ id: 'num-newton-form', section: 'newtonuse', name: 'Show a Newton-Raphson formula as one fraction', level: 3, make(r) {
  const a = r.int(1, 4), b = r.nz(-6, 6), c = r.nz(-9, 9), k = r.pick([1.3, 2.7, 3.1]), f = x => a * x ** 3 + b * x * x + c, d = x => 3 * a * x * x + 2 * b * x; if (Math.abs(d(k)) > 1e-6) must(Math.abs(k - f(k) / d(k) - (2 * a * k ** 3 + b * k * k - c) / d(k)) < 1e-9, 'form');
  const X = 'x_n', fn = sum([[a, X + '^3'], [b, X + '^2'], [c, '']]), dn = sum([[3 * a, X + '^2'], [2 * b, X]]);
  return { q: `Show that the Newton-Raphson formula for $${sum([[a, 'x^3'], [b, 'x^2'], [c, '']])}=0$ can be written as $x_{n+1}=\\dfrac{${sum([[2 * a, X + '^3'], [b, X + '^2'], [-c, '']])}}{${dn}}$.`, a: 'As printed',
    steps: [m(`${F}'(x)=${sum([[3 * a, 'x^2'], [2 * b, 'x']])}`, 'Differentiate. The constant goes.'), m(`x_{n+1}=x_n-\\dfrac{${fn}}{${dn}}`, 'Put both into the booklet formula.'), m(`=\\dfrac{x_n(${dn})-(${fn})}{${dn}}`, 'Give $x_n$ the same denominator. Keep the second bracket.'), m(`=\\dfrac{${sum([[3 * a, X + '^3'], [2 * b, X + '^2'], [-a, X + '^3'], [-b, X + '^2'], [-c, '']])}}{${dn}}`, 'Multiply out, and change every sign in the bracket being subtracted.'), m(`=\\dfrac{${sum([[2 * a, X + '^3'], [b, X + '^2'], [-c, '']])}}{${dn}}`, 'Collect like terms.')] };
} },
{ id: 'num-newton-sp', section: 'newtonuse', name: 'Find a stationary point with Newton-Raphson', level: 3, make(r) {
  const a = r.int(1, 4), b = r.int(2 * a + 4, 24), y = x => Math.exp(x) + a * x * x - b * x, f = x => Math.exp(x) + 2 * a * x - b, d = x => Math.exp(x) + 2 * a, s = Math.max(1, Math.round(bis(f, 0, 4))), A = iter(x => x - f(x) / d(x), s, 30), R = A[30], n = Math.max(2, settle(A, R, 3)); must(Math.abs(f(R)) < 1e-9 && y(R) < y(R + 0.1) && y(R) < y(R - 0.1), 'min');
  return { q: `The curve $y=${E}^x+${sum([[a, 'x^2'], [-b, 'x']])}$ has one stationary point. Use the Newton-Raphson method with $x_1=${s}$ to find its coordinates to 3 decimal places.`, a: `$(${D(R, 3)},\\ ${D(y(R), 3)})$`,
    steps: [m(`${F}(x)=\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=${E}^x+${2 * a}x-${b}`, 'This is 0 at a stationary point, so this is the function to use.'), m(`${F}'(x)=${E}^x+${2 * a}`, 'Differentiate it again.'), m(`x_{n+1}=x_n-\\dfrac{${E}^{x_n}+${2 * a}x_n-${b}}{${E}^{x_n}+${2 * a}}`, 'Substitute into the booklet formula.'), m(list(A, 1, n, 5), 'Iterate until 3 decimal places settle.'), m(`x=${D(R, 3)},\\quad y=${D(y(R), 3)}`, 'Put the unrounded $x$ into the curve for $y$.')] };
} },
{ id: 'num-rect', section: 'rectangles', name: 'Find rectangle bounds for an integral', level: 2, make(r) {
  const [nm, f, up] = r.pick([['\\sqrt{x+K}', k => x => Math.sqrt(x + k), true], ['\\dfrac{K}{x+1}', k => x => k / (x + 1), false], ['\\ln(x+K)', k => x => Math.log(x + k), true], ['\\dfrac{1}{x^2+K}', k => x => 1 / (x * x + k), false]]), k = r.int(2, 9), h = r.pick([0.25, 0.5, 1]), a = r.int(0, 3), b = a + 4 * h, g = f(k), X = [0, 1, 2, 3, 4].map(i => a + i * h), y = X.map(g), sm = z => z.reduce((p, q) => p + q, 0), L = h * sm(y.slice(0, 4)), R = h * sm(y.slice(1)), lo = up ? L : R, hi = up ? R : L, I = integral(g, a, b); must(lo < I && I < hi, 'bounds');
  const fx = nm.replace('K', k), Lt = y.slice(0, 4).map(v => D(v, 4)).join('+'), Rt = y.slice(1).map(v => D(v, 4)).join('+');
  return { q: `Use four rectangles of equal width to find a lower and an upper bound for $\\displaystyle\\int_{${a}}^{${b}}${fx}${DX}$. Give each to 3 significant figures.`, a: `Lower $${S(lo, 3)}$, upper $${S(hi, 3)}$`,
    steps: [m(`h=${h},\\quad x=${X.map(v => T(v, 2)).join(',\\ ')}`, `$(${b}-${a})\\div4$, and four strips have five edges.`), m(`y=${y.map(v => D(v, 4)).join(',\\ ')}`, 'Work out the five heights.'), t(`The curve is ${up ? 'increasing, so left-hand heights give the lower bound' : 'decreasing, so right-hand heights give the lower bound'}.`, 'Decide this before adding anything.'), m(`\\text{Lower}=${h}(${up ? Lt : Rt})=${S(lo, 3)}`, `Leave out the ${up ? 'last' : 'first'} height.`), m(`\\text{Upper}=${h}(${up ? Rt : Lt})=${S(hi, 3)}`, `Leave out the ${up ? 'first' : 'last'} height.`)] };
} },
{ id: 'num-trap', section: 'trapezium', name: 'Use the trapezium rule', level: 1, make(r) {
  const [nm, f] = r.pick([['\\sqrt{x^3+K}', k => x => Math.sqrt(x ** 3 + k)], [`${E}^{-x^2/K}`, k => x => Math.exp(-x * x / k)], ['\\ln(x^2+K)', k => x => Math.log(x * x + k)], ['\\dfrac{K}{x^2+1}', k => x => k / (x * x + 1)]]), k = r.int(2, 9), h = r.pick([0.25, 0.5]), n = r.int(3, 5), a = r.int(0, 2), b = a + n * h, g = f(k), X = Array.from({ length: n + 1 }, (_, i) => a + i * h), y = X.map(g), A = trap(y, h); must(Math.abs(A - integral(g, a, b)) < 0.12 * A, 'close');
  return { q: `Use the trapezium rule with ${n} strips to estimate $\\displaystyle\\int_{${a}}^{${T(b, 2)}}${nm.replace('K', k)}${DX}$ to 3 significant figures.`, a: `$${S(A, 3)}$`,
    steps: [m(`h=\\dfrac{${T(b, 2)}-${a}}{${n}}=${h},\\quad x=${X.map(v => T(v, 2)).join(',\\ ')}`, `${n} strips need ${n + 1} heights.`), m(`y=${y.map(v => D(v, 4)).join(',\\ ')}`, 'Put each $x$ into the function.'), m(`\\tfrac12(${h})\\{(${D(y[0], 4)}+${D(y[n], 4)})+2(${y.slice(1, -1).map(v => D(v, 4)).join('+')})\\}`, 'Ends once, middles twice, all in one big bracket.'), m(`=${S(A, 3)}`, 'Round only at the end.')] };
} },
{ id: 'num-trap-exact', section: 'trapezium', name: 'Give a trapezium estimate as one logarithm', level: 3, make(r) {
  const a = r.int(2, 6), n = r.int(2, 3), v = Array.from({ length: n + 1 }, (_, i) => a + i), mid = v.slice(1, -1).reduce((p, q) => p * q, 1), N = v[0] * v[n] * mid * mid; must(Math.abs(trap(v.map(Math.log), 1) - 0.5 * Math.log(N)) < 1e-9, 'log');
  return { q: `Use the trapezium rule with ${n} strips to show that $\\displaystyle\\int_{${a}}^{${a + n}}\\ln x${DX}\\approx\\tfrac12\\ln${N}$.`, a: 'As printed',
    steps: [m(`h=1,\\quad y=${v.map(z => `\\ln${z}`).join(',\\ ')}`, 'Keep the heights exact, because the target is exact.'), m(`\\tfrac12\\{\\ln${v[0]}+\\ln${v[n]}+2${n === 2 ? `\\ln${v[1]}` : `(${v.slice(1, -1).map(z => `\\ln${z}`).join('+')})`}\\}`, 'Ends once, middles twice.'), m(`=\\tfrac12\\{\\ln${v[0] * v[n]}+\\ln${mid}^2\\}`, 'Adding logs multiplies the numbers. A 2 in front becomes a power.'), m(`=\\tfrac12\\ln(${v[0] * v[n]}\\times${mid * mid})=\\tfrac12\\ln${N}`, 'Add the last two logs.')] };
} },
{ id: 'num-shape', section: 'shape', name: 'Decide between over-estimate and under-estimate', level: 2, make(r) {
  const k = r.int(2, 9), a = r.int(1, 4), b = a + r.int(1, 4), [nm, f, d2, conv, why] = r.pick([[`${k}\\sqrt x`, x => k * Math.sqrt(x), `-${k === 4 ? '' : fr(k, 4)}x^{-3/2}`, false, '$x^{-3/2}$ is positive, so this is negative.'], [`\\dfrac{${k}}{x}`, x => k / x, `\\dfrac{${2 * k}}{x^3}`, true, '$x^3$ is positive here.'], [`${E}^{-x/${k}}`, x => Math.exp(-x / k), `\\dfrac1{${k * k}}${E}^{-x/${k}}`, true, 'An exponential is always positive.'], [`${k}\\ln x`, x => k * Math.log(x), `-\\dfrac{${k}}{x^2}`, false, '$x^2$ is positive, so this is negative.']]);
  const h = (b - a) / 4, est = trap([0, 1, 2, 3, 4].map(i => f(a + i * h)), h), I = integral(f, a, b); must(conv ? est > I : est < I, 'shape');
  return { q: `The trapezium rule is used to estimate $\\displaystyle\\int_{${a}}^{${b}}${nm}${DX}$. Without finding the integral, state whether the estimate is too big or too small, and give a reason.`, a: conv ? 'Too big: the curve is convex, so the tops of the trapezia are above it.' : 'Too small: the curve is concave, so the tops of the trapezia are below it.',
    steps: [m(`\\dfrac{\\mathrm{d}^2y}{\\mathrm{d}x^2}=${d2}`, 'The second derivative gives the shape.'), t(`For $${a}\\le x\\le${b}$ this is ${conv ? 'positive, so the curve is convex' : 'negative, so the curve is concave'}.`, why), t(`The chords lie ${conv ? 'above' : 'below'} the curve, so the estimate is too ${conv ? 'big' : 'small'}.`, 'Say what the shape does to the trapezia.')] };
} },
{ id: 'num-context', section: 'context', name: 'Estimate a distance from speed readings', level: 2, make(r) {
  const h = r.pick([2, 5, 10]), n = r.int(4, 6), v = [r.int(0, 6)]; for (let i = 1; i <= n; i++) v.push(v[i - 1] + r.int(1, 5)); const A = trap(v, h), mid = v.slice(1, -1); must(A > h * v.slice(0, n).reduce((p, q) => p + q) && A < h * v.slice(1).reduce((p, q) => p + q), 'between');
  return { q: `A car's speed is recorded every ${h} seconds: $${v.join(',\\ ')}$ m s$^{-1}$. Use the trapezium rule to estimate the distance travelled between the first reading and the last.`, a: `$${A}$ m`,
    steps: [t(`The distance is the area under the speed-time graph. There are ${n + 1} readings, so ${n} strips of width ${h}.`, 'Count the heights, then take away 1 for the strips.'), m(`\\tfrac12(${h})\\{(${v[0]}+${v[n]})+2(${mid.join('+')})\\}`, 'Ends once, middles twice.'), m(`=${T(h / 2, 1)}\\{${v[0] + v[n]}+${2 * mid.reduce((p, q) => p + q)}\\}=${A}`, 'Metres per second times seconds gives metres.')] };
} },
];
