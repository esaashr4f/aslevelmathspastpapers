// Fresh-number practice for "Curves, convexity and inflection". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, e = 1e-7) => Math.abs(a - b) < e * (1 + Math.abs(a) + Math.abs(b));
const slope = (f, x, h = 1e-5) => (f(x + h) - f(x - h)) / (2 * h); // numerical check of a derivative
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const br = v => (v < 0 ? `(${v})` : `${v}`);
const Y = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}', Y2 = '\\dfrac{\\mathrm{d}^2y}{\\mathrm{d}x^2}', E = '\\mathrm{e}', F = '\\mathrm{f}';
// line with gradient N/D through (x0,y0), as ax+by+c=0
const lineABC = (N, D, x0, y0) => { let a = N, b = -D, c = D * y0 - N * x0; const g = gcd(gcd(a, b), c); a /= g; b /= g; c /= g; if (a < 0 || (a === 0 && b < 0)) { a = -a; b = -b; c = -c; } must(near(a * x0 + b * y0 + c, 0), 'line'); return sum([[a, 'x'], [b, 'y'], [c, '']]) + '=0'; };
// y=mx+c through (x0,y0), gradient N/D
const lineY = (N, D, x0, y0) => 'y=' + sum([[[N, D], 'x'], [[D * y0 - N * x0, D], '']]);
const brk = (v, r) => (r ? `(${sum([[1, v], [-r, '']])})` : v); // (v-r)
const D2 = (f, x, h = 1e-3) => (f(x + h) - 2 * f(x) + f(x - h)) / (h * h); // numerical check of a second derivative
const ok2 = (f, g, xs, tag) => xs.forEach(x => must(Math.abs(D2(f, x) - g(x)) < 1e-3 * (1 + Math.abs(g(x)) + Math.abs(f(x))), tag + ' at ' + x));
const FF = `${F}''`;
const quad = (a, b, c) => sum([[a, 'x^2'], [b, 'x'], [c, '']]);
const fac2 = (k, p, q) => (p === 0 ? `${k}x${brk('x', q)}` : q === 0 ? `${k}x${brk('x', p)}` : `${k}${brk('x', p)}${brk('x', q)}`);

module.exports = [
{ id: 'cubic-bend', section: 'bending', name: 'Where is a cubic convex?', level: 1, make(r) {
  const a = r.pick([1, 2, -1, -2]), p = r.nz(-5, 5), c = r.nz(-9, 9), d = r.int(1, 9), b = -3 * a * p, f = x => a * x ** 3 + b * x * x + c * x + d; ok2(f, x => 6 * a * x + 2 * b, [p - 1, p + 1], 'cb');
  const s = a > 0 ? '>' : '<';
  return { q: `Find the set of values of $x$ for which $y=${sum([[a, 'x^3'], [b, 'x^2'], [c, 'x'], [d, '']])}$ is convex.`, a: `$x${s}${p}$`,
    steps: [m(`${Y2}=${sum([[6 * a, 'x'], [2 * b, '']])}`, 'Differentiate twice.'), m(`${sum([[6 * a, 'x'], [2 * b, '']])}>0`, 'Convex means the second derivative is positive.'), m(`x${s}${p}`, a > 0 ? `Rearrange and divide by ${6 * a}.` : `Dividing by $${6 * a}$ reverses the inequality.`)] };
} },
{ id: 'quartic-bend', section: 'bending', name: 'Where is a quartic concave?', level: 2, make(r) {
  const s = r.int(-4, 3), q = s + 2 * r.int(1, 3) - (r.int(0, 1)), Q = q === s ? s + 1 : q, B = -2 * (s + Q), C = 6 * s * Q, d = r.nz(-9, 9), f = x => x ** 4 + B * x ** 3 + C * x * x + d * x; // f'' = 12(x-s)(x-Q)
  ok2(f, x => 12 * (x - s) * (x - Q), [s - 1, (s + Q) / 2, Q + 1], 'qb');
  return { q: `Find the set of values of $x$ for which $y=${sum([[1, 'x^4'], [B, 'x^3'], [C, 'x^2'], [d, 'x']])}$ is concave.`, a: `$${s}<x<${Q}$`,
    steps: [m(`${Y2}=${quad(12, 6 * B, 2 * C)}`, 'Differentiate twice.'), m(`${fac2(12, s, Q)}<0`, 'Concave means the second derivative is negative. Factorise.'), m(`${s}<x<${Q}`, 'The $x^2$ term is positive, so the quadratic is negative between its roots.')] };
} },
{ id: 'cubic-inf', section: 'inflection', name: 'Find the point of inflection of a cubic', level: 1, make(r) {
  const p = r.nz(-4, 4), c = r.nz(-9, 9), d = r.nz(-9, 9), b = -3 * p, f = x => x ** 3 + b * x * x + c * x + d, y = f(p); ok2(f, x => 6 * (x - p), [p, p + 1], 'ci');
  const s = sum([[6, 'x'], [2 * b, '']]);
  return { q: `Show that $y=${sum([[1, 'x^3'], [b, 'x^2'], [c, 'x'], [d, '']])}$ has exactly one point of inflection and find its coordinates.`, a: `$(${p},\\ ${y})$`,
    steps: [m(`${Y2}=${s}=0\\ \\Rightarrow\\ x=${p}`, 'Differentiate twice and set equal to 0. There is only one solution.'), m(`x=${p - 1}:\\ -6<0\\qquad x=${p + 1}:\\ 6>0`, 'Test one value on each side.'), t(`${'$'}${Y2}$ is 0 only at $x=${p}$ and changes sign there. So there is exactly one point of inflection.`, 'Write the conclusion as a sentence.'), m(`y=${y}`, `Put $x=${p}$ into the curve.`)] };
} },
{ id: 'quintic', section: 'inflection', name: 'Test each solution for a change of sign', level: 3, make(r) {
  const p = r.nz(-4, 4), k = r.int(1, 3), a = 3 * k, b = -5 * k * p, f = x => a * x ** 5 + b * x ** 4, g = x => 60 * k * x * x * (x - p); ok2(f, g, [0.5, 1.5], 'qt');
  const l = Math.min(0, p), h = Math.max(0, p), mid = (l + h) / 2, S = v => (v > 0 ? 'positive' : 'negative');
  return { q: `Find the $x$-coordinate of each point of inflection of $y=${sum([[a, 'x^5'], [b, 'x^4']])}$.`, a: `$x=${p}$ only`,
    steps: [m(`${Y2}=${sum([[60 * k, 'x^3'], [12 * b, 'x^2']])}=${60 * k}x^2${brk('x', p)}`, 'Differentiate twice and factorise.'), m(`x=0\\ \\text{ or }\\ x=${p}`, 'Both must be tested.'), t(`At $x=0$ there is no change of sign: ${Y2 && '$' + Y2 + '$'} is ${S(g(p > 0 ? mid : 1))} on both sides, because $x^2$ is never negative. This is not a point of inflection.`, `Near $x=0$ the sign comes from $${brk('x', p)}$, which does not change there.`), t(`At $x=${p}$ it changes from negative to positive, so this is a point of inflection.`, `$${brk('x', p)}$ changes sign and $x^2$ does not.`)] };
} },
{ id: 'which-stat', section: 'stationary', name: 'Which point of inflection is stationary?', level: 2, make(r) {
  const p = r.nz(-4, 4), k = r.int(1, 3), f = x => k * (x ** 4 - 2 * p * x ** 3) + 0, g = 4 * k * p ** 3 - 6 * k * p ** 3, d = r.nz(-9, 9); ok2(f, x => 12 * k * x * (x - p), [1, 2], 'ws'); must(near(slope(f, p), g, 1e-5), 'grad');
  return { q: `The curve $y=${sum([[k, 'x^4'], [-2 * p * k, 'x^3'], [d, '']])}$ has two points of inflection. Find their $x$-coordinates and decide whether each is a stationary point.`, a: `$x=0$ is stationary. $x=${p}$ is not stationary.`,
    steps: [m(`${Y}=${sum([[4 * k, 'x^3'], [-6 * p * k, 'x^2']])}`, 'Needed for the last step.'), m(`${Y2}=${sum([[12 * k, 'x^2'], [-12 * p * k, 'x']])}=${fac2(12 * k, 0, p)}`, 'Zero at $x=0$ and at $x=' + p + '$. The sign changes at each one.'), m(`x=0:\\ ${Y}=0\\qquad x=${p}:\\ ${Y}=${g}`, 'Check the gradient at each point.'), t(`Only the point at $x=0$ is stationary.`, 'Stationary means that the gradient is 0.')] };
} },
{ id: 'k-then-inf', section: 'stationary', name: 'Find a constant, then the inflection', level: 3, make(r) {
  const p = r.int(1, 2), q = r.pick([3, 5, 6, 7, 8]), k = 2 * p * q, L = 2 * (p + q); // f' = 2x - L + k/x = 2(x-p)(x-q)/x
  const f = x => x * x - L * x + k * Math.log(x), N = k / 2, R = Math.sqrt(N), whole = Number.isInteger(R), rt = whole ? `${R}` : `\\sqrt{${N}}`; must(near(slope(f, p), 0, 1e-4), 'st'); ok2(f, x => 2 - k / x / x, [R, R + 1], 'ki');
  const g = (4 * R - L), gs = whole ? `${g}` : `${g.toFixed(2)}`;
  must(Math.abs(g) > 0.05, 'not stationary');
  return { q: `The curve $y=x^2-${L}x+k\\ln x$, for $x>0$, has a stationary point where $x=${p}$. Find $k$ and the $x$-coordinate of the point of inflection. Show that the point of inflection is not a stationary point.`, a: `$k=${k}$, $x=${rt}$, where the gradient is $${gs}$${whole ? '' : ' (2 d.p.)'}`,
    steps: [m(`${Y}=2x-${L}+\\dfrac{k}{x}`, 'Differentiate with $k$ as a constant.'), m(`${2 * p}-${L}+${p === 1 ? 'k' : `\\dfrac{k}{${p}}`}=0\\ \\Rightarrow\\ k=${k}`, `The gradient is 0 at $x=${p}$.`), m(`${Y2}=2-\\dfrac{${k}}{x^2}=0\\ \\Rightarrow\\ x=${rt}`, '$x>0$, so take the positive root. The second derivative is negative just before it and positive just after it.'), m(`x=${rt}:\\quad${Y}${whole ? '=' : '\\approx'}${gs}\\ne0`, 'So the point is not stationary.')] };
} },
{ id: 'always-quad', section: 'always', name: 'Prove a quartic is always convex', level: 2, make(r) {
  const p = r.nz(-4, 4), e = r.int(1, 6), B = -4 * p, C = 6 * p * p + e, d = r.nz(-9, 9), f = x => x ** 4 + B * x ** 3 + C * x * x + d * x; ok2(f, x => 12 * (x - p) ** 2 + 2 * e, [p, p + 1], 'aq'); // f''=12(x-p)^2+2e
  return { q: `Prove that $y=${sum([[1, 'x^4'], [B, 'x^3'], [C, 'x^2'], [d, 'x']])}$ is convex for all values of $x$.`, a: `$${Y2}=12${brk('x', p)}^2+${2 * e}>0$ for all $x$`,
    steps: [m(`${Y2}=${quad(12, 6 * B, 2 * C)}`, 'Differentiate twice.'), m(`=12${brk('x', p)}^2+${2 * e}`, 'Complete the square.'), m(`${brk('x', p)}^2\\ge0\\ \\Rightarrow\\ ${Y2}\\ge${2 * e}>0`, 'Use $\\ge$, because the square can be 0.'), t('The second derivative is positive for all $x$, so the curve is convex for all $x$.', 'State the conclusion.')] };
} },
{ id: 'always-exp', section: 'always', name: 'Prove an exponential curve is always convex', level: 3, make(r) {
  const b = r.nz(-6, 6), c = r.int(2, 9), f = x => Math.exp(x * x + b * x); ok2(f, x => ((2 * x + b) ** 2 + 2) * f(x), [-b / 2, -b / 2 + 0.3], 'ae');
  const e = `${E}^{${sum([[1, 'x^2'], [b, 'x']])}}`, l = `(${sum([[2, 'x'], [b, '']])})`;
  return { q: `Prove that $y=${e}+${c}x$ is convex for all values of $x$.`, a: `$${Y2}=\\left[${l}^2+2\\right]${e}>0$ for all $x$`,
    steps: [m(`${Y}=${l}${e}+${c}`, 'Chain rule.'), m(`${Y2}=2${e}+${l}^2${e}=\\left[${l}^2+2\\right]${e}`, `Product rule. The ${c} differentiates to 0.`), t(`$${l}^2\\ge0$, so the bracket is at least 2. Also $${e}>0$.`, 'Give the sign of each factor.'), t(`So $${Y2}>0$ for all $x$ and the curve is convex.`, 'A positive times a positive is positive.')] };
} },
{ id: 'xekx', section: 'finding', name: 'Inflection of x times an exponential', level: 2, make(r) {
  const k = r.nz(-6, 6), a = r.int(2, 6), f = x => a * x * Math.exp(k * x), [n, d] = red(-2, k); ok2(f, x => a * k * (2 + k * x) * Math.exp(k * x), [0.1, 0.4], 'xe');
  const e = `${E}^{${sum([[k, 'x']])}}`, A = a === 1 ? '' : a, X = fr(n, d), ak = sum([[a * k, 'Z']]).replace('Z', ''), yv = Math.abs(2 * a) === Math.abs(k) ? `${k > 0 ? '-' : ''}${E}^{-2}` : `${fr(-2 * a, k)}${E}^{-2}`;
  return { q: `Find the exact coordinates of the point of inflection of $y=${A}x${e}$.`, a: `$\\left(${X},\\ ${yv}\\right)$`,
    steps: [m(`${Y}=${A}(${sum([[1, ''], [k, 'x']])})${e}`, 'Product rule, then factorise.'), m(`${Y2}=${ak}(${sum([[2, ''], [k, 'x']])})${e}`, 'Product rule again.'), m(`${sum([[2, ''], [k, 'x']])}=0\\ \\Rightarrow\\ x=${X}`, `$${e}$ is never 0.`), t('The bracket is linear, so it changes sign there. This is a point of inflection.', 'You need the change of sign as well as the 0.'), m(`y=${A ? A + '\\times' : ''}${n < 0 ? `\\left(${X}\\right)` : X}\\times${E}^{-2}=${yv}`, 'Put $x$ into the curve. The power is $-2$ there.')] };
} },
{ id: 'x2ln', section: 'finding', name: 'Inflection with ln x', level: 3, make(r) {
  const a = r.int(1, 4), c = r.nz(-6, 6), f = x => a * x * x * Math.log(x) + c * x * x; ok2(f, x => 2 * a * Math.log(x) + 3 * a + 2 * c, [1, 2], 'xl');
  const A = a === 1 ? '' : a, C = 3 * a + 2 * c, [n, d] = red(-C, 2 * a), pw = d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\frac{${Math.abs(n)}}{${d}}`, ex = n === 0 ? '1' : `${E}^{${pw}}`.replace(/\^\{1\}$/, '');
  return { q: `Find the exact $x$-coordinate of the point of inflection of $y=${sum([[a, 'x^2\\ln x'], [c, 'x^2']])}$, where $x>0$.`, a: `$x=${ex}$`,
    steps: [m(`${Y}=${sum([[2 * a, 'x\\ln x'], [a, 'x'], [2 * c, 'x']])}`, `Product rule. $${A}x^2\\times\\dfrac{1}{x}=${A}x$.`), m(`${Y2}=${2 * a}\\ln x+${2 * a}${sum([[1, 'x'], [a + 2 * c, '']]).slice(1)}=${sum([[2 * a, '\\ln x'], [C, '']])}`, 'Product rule on the first term.'), m(`${sum([[2 * a, '\\ln x'], [C, '']])}=0\\ \\Rightarrow\\ \\ln x=${fr(n, d)}\\ \\Rightarrow\\ x=${ex}`, 'Set equal to 0 and solve.'), t('$\\ln x$ is increasing, so the second derivative changes from negative to positive. This is a point of inflection.', 'Give a reason for the change of sign.')] };
} },
{ id: 'find-k', section: 'finding', name: 'Find a constant from a point of inflection', level: 2, make(r) {
  const p = r.nz(-4, 4), a = r.int(1, 3), k = -3 * a * p, b = r.nz(-9, 9), f = x => a * x ** 3 + k * x * x + b * x; ok2(f, x => 6 * a * x + 2 * k, [p, p + 1], 'fk');
  return { q: `The curve $y=${sum([[a, 'x^3']])}+kx^2${sum([[1, 'z'], [b, 'x']]).slice(1)}$ has a point of inflection at $x=${p}$. Find $k$.`, a: `$k=${k}$`,
    steps: [m(`${Y2}=${6 * a}x+2k`, 'Use the second derivative. The first derivative is for stationary points.'), m(`${6 * a * p}+2k=0\\ \\Rightarrow\\ k=${k}`, `It is 0 at $x=${p}$.`)] };
} },
{ id: 'root-reject', section: 'finding', name: 'Find a constant and reject a value', level: 3, make(r) {
  const p = r.int(1, 4), s = r.int(p + 1, 9), c = r.int(1, 4), k = s - p; // y = c x^2 + 2c s^2 ln(x+k): y'' = 2c - 2c s^2/(x+k)^2
  const f = x => c * x * x + 2 * c * s * s * Math.log(x + k), g = x => 2 * c - 2 * c * s * s / (x + k) ** 2; ok2(f, g, [p, p + 0.5], 'rr'); must(k > 0 && near(g(p), 0) && -s - p < 0, 'k');
  const M = 2 * c * s * s;
  return { q: `The curve $y=${sum([[c, 'x^2']])}+${M}\\ln(x+k)$, where $k$ is a positive constant, has a point of inflection at $x=${p}$. Find $k$.`, a: `$k=${k}$`,
    steps: [m(`${Y}=${2 * c}x+\\dfrac{${M}}{x+k}`, 'Chain rule for the log.'), m(`${Y2}=${2 * c}-\\dfrac{${M}}{(x+k)^2}`, 'Write the fraction as $' + M + '(x+k)^{-1}$ and differentiate.'), m(`(${p}+k)^2=${s * s}\\ \\Rightarrow\\ ${p}+k=\\pm${s}`, `Set equal to 0 at $x=${p}$ and rearrange.`), t(`$k=${k}$ or $k=${-s - p}$. $k$ is positive, so $k=${k}$.`, 'Give both values and the reason for rejecting one.')] };
} },
{ id: 'grad-graph', section: 'graphs', name: 'Read inflection from a gradient graph', level: 2, make(r) {
  const a = r.int(-5, 1), b = a + r.int(1, 4), c = b + r.int(1, 4), v = r.int(1, 9); must(a < b && b < c, 'order'); const nm = r.pick([['f', F], ['g', '\\mathrm{g}']])[1];
  return { q: `The graph of $y=${nm}'(x)$ is a smooth curve. It crosses the $x$-axis at $x=${a}$ and $x=${c}$ only. Its only turning point is a maximum at $(${b},\\ ${v})$. Write down the $x$-coordinates of the turning points of $${nm}$ and of its point of inflection. Is the point of inflection stationary?`, a: `Turning points at $x=${a}$ and $x=${c}$. Point of inflection at $x=${b}$, which is not stationary.`,
    steps: [t(`$${nm}'(x)=0$ and changes sign at $x=${a}$ and $x=${c}$, so $${nm}$ has turning points there.`, 'The height of this graph is the gradient of the original curve.'), t(`The graph turns at $x=${b}$, so $${nm}''(x)$ is 0 and changes sign there. That is the point of inflection.`, 'The gradient of this graph is the second derivative.'), m(`${nm}'(${b})=${v}\\ne0`, 'The gradient there is not 0, so it is not stationary.')] };
} },
{ id: 'trap-side', section: 'graphs', name: 'Over-estimate or under-estimate?', level: 2, make(r) {
  const w = r.int(0, 3), a = r.int(1, 3), b = a + r.int(1, 4), k = r.int(2, 6);
  const [y, d2, f, g] = [[`${k}\\ln(x+1)`, `-\\dfrac{${k}}{(x+1)^2}`, x => k * Math.log(x + 1), x => -k / (x + 1) ** 2], [`${E}^{x}+${k}`, `${E}^{x}`, x => Math.exp(x) + k, Math.exp], [`${k}\\sqrt{x}`, `-\\dfrac{${k}}{4x\\sqrt{x}}`, x => k * Math.sqrt(x), x => -k / 4 * x ** -1.5], [`\\dfrac{${k}}{x}`, `\\dfrac{${2 * k}}{x^3}`, x => k / x, x => 2 * k / x ** 3]][w];
  ok2(f, g, [a, b], 'ts'); const up = g(a) > 0; must((f(a) + f(b)) / 2 > f((a + b) / 2) === up, 'chord side');
  return { q: `The area under $y=${y}$ from $x=${a}$ to $x=${b}$ is estimated by joining points on the curve with straight lines. Is the estimate too big or too small? Give a reason.`, a: up ? 'Too big, because the curve is convex and the chords are above it.' : 'Too small, because the curve is concave and the chords are below it.',
    steps: [m(`${Y2}=${d2}`, 'Differentiate twice.'), t(`This is ${up ? 'positive' : 'negative'} for $${a}\\le x\\le${b}$, so the curve is ${up ? 'convex' : 'concave'}.`, up ? 'Positive means convex.' : 'Negative means concave.'), t(`Each chord is ${up ? 'above' : 'below'} the curve, so the estimate is too ${up ? 'big' : 'small'}.`, 'Link the bend to the side the chord is on.')] };
} },
];
