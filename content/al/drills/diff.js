// Fresh-number practice for "Differentiation". Every answer is computed and tested inside make().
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

module.exports = [
{ id: 'chord', section: 'gradient', name: 'Find a chord gradient and what it tends to', level: 1, make(r) {
  const a = r.int(1, 6), k = r.pick([1, 2, 3]), h = r.pick([0.1, 0.01]), f = x => k * x * x, y0 = f(a), y1 = +f(a + h).toFixed(6), g = +((y1 - y0) / h).toFixed(4);
  must(near(g, 2 * k * a + k * h) && near(slope(f, a), 2 * k * a, 1e-5), 'chord');
  return { q: `$P$ and $Q$ are the points on $y=${sum([[k, 'x^2']])}$ with $x=${a}$ and $x=${+(a + h).toFixed(2)}$. Find the gradient of the chord $PQ$. What does the chord gradient tend to as $Q$ moves towards $P$?`,
    a: `$${g}$. It tends to $${2 * k * a}$.`,
    steps: [m(`P(${a},\\ ${y0}),\\quad Q(${+(a + h).toFixed(2)},\\ ${y1})`, 'Put each $x$ into the curve.'), m(`\\dfrac{${y1}-${y0}}{${h}}=${g}`, 'Change in $y$ divided by change in $x$.'), m(`${Y}=${2 * k}x=${2 * k * a}\\text{ at }x=${a}`, 'The limit of the chord gradients is the gradient of the curve at $P$.')] };
} },
{ id: 'fp-quad', section: 'firstprinciples', name: 'Differentiate a quadratic from first principles', level: 2, make(r) {
  const a = r.int(1, 6), b = r.nz(-9, 9), f = x => a * x * x + b * x, x0 = r.int(1, 5), h = 0.5;
  must(near((f(x0 + h) - f(x0)) / h, 2 * a * x0 + a * h + b), 'fp');
  const fx = sum([[a, 'x^2'], [b, 'x']]), xh = `${sum([[a, '(x+h)^2'], [b, '(x+h)']])}`;
  return { q: `Differentiate $${F}(x)=${fx}$ from first principles.`, a: `$${F}'(x)=${sum([[2 * a, 'x'], [b, '']])}$`,
    steps: [m(`${F}'(x)=\\lim_{h\\to0}\\dfrac{${xh}-(${fx})}{h}`, `Replace each $x$ by $x+h$. Keep all of $${F}(x)$ in a bracket.`), m(`=\\lim_{h\\to0}\\dfrac{${sum([[a, 'x^2'], [2 * a, 'xh'], [a, 'h^2'], [b, 'x'], [b, 'h'], [-a, 'x^2'], [-b, 'x']])}}{h}`, 'Expand every bracket.'), m(`=\\lim_{h\\to0}\\dfrac{${sum([[2 * a, 'xh'], [a, 'h^2'], [b, 'h']])}}{h}`, 'The terms with no $h$ cancel.'), m(`=\\lim_{h\\to0}\\left(${sum([[2 * a, 'x'], [a, 'h'], [b, '']])}\\right)`, 'Divide every term by $h$.'), m(`=${sum([[2 * a, 'x'], [b, '']])}`, 'Let $h$ tend to 0.')] };
} },
{ id: 'fp-cubic', section: 'firstprinciples', name: 'Prove the derivative of a cubic from first principles', level: 3, make(r) {
  const a = r.int(1, 4), b = r.nz(-7, 7), f = x => a * x ** 3 + b * x, x0 = r.int(1, 4), h = 0.5, fx = sum([[a, 'x^3'], [b, 'x']]);
  must(near((f(x0 + h) - f(x0)) / h, 3 * a * x0 * x0 + 3 * a * x0 * h + a * h * h + b), 'fp3');
  return { q: `Prove from first principles that the derivative of $${fx}$ is $${sum([[3 * a, 'x^2'], [b, '']])}$.`, a: `$${F}'(x)=${sum([[3 * a, 'x^2'], [b, '']])}$, as required`,
    steps: [m('(x+h)^3=x^3+3x^2h+3xh^2+h^3', 'Binomial expansion.'), m(`${F}(x+h)-${F}(x)=${sum([[a, 'x^3'], [3 * a, 'x^2h'], [3 * a, 'xh^2'], [a, 'h^3'], [b, 'x'], [b, 'h']])}-(${fx})`, a === 1 ? 'Expand, and keep the bracket.' : `Multiply all four terms by ${a}, and keep the bracket.`), m(`=${sum([[3 * a, 'x^2h'], [3 * a, 'xh^2'], [a, 'h^3'], [b, 'h']])}`, 'Every term left has an $h$.'), m(`${F}'(x)=\\lim_{h\\to0}\\left(${sum([[3 * a, 'x^2'], [3 * a, 'xh'], [a, 'h^2'], [b, '']])}\\right)`, 'Divide by $h$ and write the limit in full.'), m(`${F}'(x)=${sum([[3 * a, 'x^2'], [b, '']])}`, 'Terms with $h$ tend to 0.')] };
} },
{ id: 'powers-sum', section: 'powers', name: 'Differentiate roots and fractions', level: 1, make(r) {
  const n = r.int(2, 5), a = r.int(2, 7), b = r.nz(-8, 8), p = r.int(1, 3), c = 2 * r.nz(-6, 6), d = r.int(1, 9), f = x => a * x ** n + b / x ** p + c * Math.sqrt(x) + d;
  const xp = p === 1 ? 'x' : `x^${p}`; must(near(slope(f, 1.3), n * a * 1.3 ** (n - 1) - p * b * 1.3 ** (-p - 1) + c / 2 / Math.sqrt(1.3), 1e-5), 'powers');
  const ans = sum([[n * a, n === 2 ? 'x' : `x^${n - 1}`], [-p * b, `x^{-${p + 1}}`], [c / 2, 'x^{-\\frac12}']]);
  return { q: `Find $${Y}$ when $y=${sum([[a, `x^${n}`]])}${b < 0 ? '-' : '+'}\\dfrac{${Math.abs(b)}}{${xp}}${sum([[1, ''], [c, '\\sqrt{x}'], [d, '']]).slice(1)}$.`, a: `$${ans}$`,
    steps: [m(`y=${sum([[a, `x^${n}`], [b, `x^{-${p}}`], [c, 'x^{\\frac12}'], [d, '']])}`, 'Write every term as a number times a power of $x$.'), m(`${Y}=${ans}`, `Multiply by the power, then take 1 off it. The power $-${p}$ becomes $-${p + 1}$. The constant gives 0.`)] };
} },
{ id: 'split', section: 'powers', name: 'Split a fraction, then differentiate', level: 2, make(r) {
  const b = r.nz(-9, 9), c = r.nz(-9, 9), f = x => (x * x + b * x + c) / Math.sqrt(x);
  must(near(slope(f, 2), 1.5 * Math.sqrt(2) + b / 2 / Math.sqrt(2) - c / 2 * 2 ** -1.5, 1e-5), 'split');
  const ans = sum([[[3, 2], 'x^{\\frac12}'], [[b, 2], 'x^{-\\frac12}'], [[-c, 2], 'x^{-\\frac32}']]);
  return { q: `Differentiate $y=\\dfrac{${sum([[1, 'x^2'], [b, 'x'], [c, '']])}}{\\sqrt{x}}$, where $x>0$.`, a: `$${ans}$`,
    steps: [m(`y=${sum([[1, 'x^{\\frac32}'], [b, 'x^{\\frac12}'], [c, 'x^{-\\frac12}']])}`, 'Divide each term on top by $x^{\\frac12}$, so take $\\frac12$ off each power.'), m(`${Y}=${ans}`, 'Use the power rule on each term.')] };
} },
{ id: 'constants', section: 'powers', name: 'Find constants from f and f′', level: 2, make(r) {
  const p = r.pick([-2, -1, 1, 2, 3]), a = r.nz(-5, 5), b = r.nz(-9, 9), k = r.int(1, 3), f = x => k * x ** 3 + a * x * x + b, g = 3 * k * p * p + 2 * a * p, v = f(p);
  must(near(slope(f, p), g, 1e-5), 'constants');
  return { q: `$${F}(x)=${sum([[k, 'x^3']])}+ax^2+b$. Given that $${F}'(${p})=${g}$ and $${F}(${p})=${v}$, find $a$ and $b$.`, a: `$a=${a}$, $b=${b}$`,
    steps: [m(`${F}'(x)=${3 * k}x^2+2ax`, 'Differentiate before you substitute. $b$ gives 0.'), m(`${sum([[3 * k * p * p, ''], [2 * p, 'a']])}=${g}\\ \\Rightarrow\\ a=${a}`, `Put $x=${p}$ into $${F}'$.`), m(`${k * p ** 3 + a * p * p === 0 ? '0+' : k * p ** 3 + a * p * p + '+'}b=${v}\\ \\Rightarrow\\ b=${b}`, `Put $x=${p}$ and $a=${a}$ into $${F}$.`)] };
} },
{ id: 'rate', section: 'rate', name: 'Find a rate and say what it means', level: 1, make(r) {
  const a = r.int(1, 4), t0 = r.int(2, 6), b = 2 * a * (t0 + r.int(1, 6)), c = a * 0 + b * 8, g = 2 * a * t0 - b, up = r.pick([true, false]); must(g < 0, 'sign');
  const s = up ? -1 : 1, V = x => s * (a * x * x - b * x) + (up ? 20 : c); must(near(slope(V, t0), s * g, 1e-5) && V(t0) > 0, 'rate');
  return { q: `A tank holds $V=${up ? sum([[20, ''], [b, 't'], [-a, 't^2']]) : sum([[c, ''], [-b, 't'], [a, 't^2']])}$ litres of water after $t$ minutes. Find $\\dfrac{\\mathrm{d}V}{\\mathrm{d}t}$ when $t=${t0}$ and interpret it.`, a: `$${s * g}$. The volume is ${up ? 'increasing' : 'decreasing'} at ${Math.abs(g)} litres per minute.`,
    steps: [m(`\\dfrac{\\mathrm{d}V}{\\mathrm{d}t}=${up ? sum([[b, ''], [-2 * a, 't']]) : sum([[-b, ''], [2 * a, 't']])}`, 'Differentiate with respect to $t$.'), m(`t=${t0}:\\quad ${s * g}`, 'Substitute after differentiating.'), t(`The volume of water is ${up ? 'increasing' : 'decreasing'} at a rate of ${Math.abs(g)} litres per minute.`, 'The sign gives the word. Then give the size and the units.')] };
} },
{ id: 'tangent', section: 'tangents', name: 'Find the equation of a tangent', level: 1, make(r) {
  const b = r.nz(-5, 5), c = r.int(1, 8), p = r.pick([-2, -1, 1, 2, 3]), f = x => x ** 3 + b * x * x + c, y0 = f(p), g = 3 * p * p + 2 * b * p; must(near(slope(f, p), g, 1e-5), 'tangent');
  return { q: `Find the equation of the tangent to $y=${sum([[1, 'x^3'], [b, 'x^2'], [c, '']])}$ at the point where $x=${p}$.`, a: `$${lineY(g, 1, p, y0)}$`,
    steps: [m(`y=${y0}`, `Put $x=${p}$ into the curve. The point is $(${p},${y0})$.`), m(`${Y}=${sum([[3, 'x^2'], [2 * b, 'x']])}`, 'Differentiate.'), m(`x=${p}:\\quad ${Y}=${g}`, 'The gradient must be a number.'), m(`${lineY(g, 1, p, y0)}`, 'Use $y-y_1=m(x-x_1)$ and simplify.')] };
} },
{ id: 'normal', section: 'tangents', name: 'Find a normal in the form ax + by + c = 0', level: 2, make(r) {
  const p = r.pick([1, 2, 3]), k = r.nz(-4, 4), c = p * p * k, b = r.nz(-3, 3), f = x => b * x * x + c / x, y0 = f(p), g = 2 * b * p - k; if (g === 0) return this.make(r); must(near(slope(f, p), g, 1e-5), 'normal');
  return { q: `Find the equation of the normal to $y=${sum([[b, 'x^2']])}${c < 0 ? '-' : '+'}\\dfrac{${Math.abs(c)}}{x}$ at the point where $x=${p}$. Give it in the form $ax+by+c=0$ with integers $a$, $b$ and $c$.`, a: `$${lineABC(-1, g, p, y0)}$`,
    steps: [m(`y=${y0}`, 'Find the point first.'), m(`${Y}=${sum([[2 * b, 'x'], [-c, 'x^{-2}']])}`, `Write the fraction as $${sum([[c, 'x^{-1}']])}$, then use the power rule.`), m(`x=${p}:\\quad ${Y}=${g}`, 'This is the gradient of the tangent.'), m(`m=${fr(-1, g)}`, 'For the normal, turn it over and change the sign.'), m(lineABC(-1, g, p, y0), `Line through $(${p},${y0})$. Clear the fraction and collect everything on one side.`)] };
} },
{ id: 'normal-again', section: 'tangentproblems', name: 'Find where a normal meets the curve again', level: 3, make(r) {
  let p, b, g; do { p = r.nz(-3, 4); b = r.nz(-5, 5); g = 2 * p + b; } while (![1, 2, -1, -2, 4].includes(g)); const c = r.nz(-5, 6), y0 = p * p + b * p + c;
  // x^2+bx+c = y0-(x-p)/g ; sum of roots = -b-1/g
  const N = (-b - p) * g - 1, D = g, [n, d] = red(N, D), xq = n / d, yq = xq * xq + b * xq + c, [yn, yd] = red(Math.round(yq * d * d), d * d); must(near(yq, y0 - (xq - p) / g) && near(yn / yd, yq), 'again');
  const G = Math.abs(g), s = Math.sign(g); // multiply by G: G x^2 + (Gb+s)x + Gc-G y0 - s p = 0
  const q = sum([[G, 'x^2'], [G * b + s, 'x'], [G * (c - y0) - s * p, '']]); must(near(G * xq * xq + (G * b + s) * xq + G * (c - y0) - s * p, 0), 'quad');
  return { q: `The normal to $y=${sum([[1, 'x^2'], [b, 'x'], [c, '']])}$ at $P(${p},${y0})$ meets the curve again at $Q$. Determine the coordinates of $Q$.`, a: `$Q\\left(${fr(n, d)},\\ ${fr(yn, yd)}\\right)$`,
    steps: [m(`${Y}=${sum([[2, 'x'], [b, '']])}=${g}\\text{ at }x=${p}`, 'Gradient of the tangent.'), m(lineY(-1, g, p, y0), `The normal has gradient $${fr(-1, g)}$ and passes through $P$.`), m(`${q}=0`, 'Put the curve equal to the line and collect.'), m(`${brk('x', p)}${d === 1 ? brk('x', n) : `(${sum([[d, 'x'], [-n, '']])})`}${G / d === 1 ? '' : `\\times${G / d}`}=0`, `$x=${p}$ must be a root, because $P$ is on both.`), m(`x=${fr(n, d)},\\quad y=${fr(yn, yd)}`, 'The other root is $Q$.')] };
} },
{ id: 'constants-normal', section: 'tangentproblems', name: 'Find two constants from a normal', level: 3, make(r) {
  const p = r.pick([1, 2]), a = r.nz(-3, 4), k = r.nz(-3, 3), b = k * p * p, g = 2 * a * p - k, y0 = a * p * p + k * p; if (Math.abs(g) < 2) return this.make(r); const L = lineABC(-1, g, p, y0); must(near(slope(x => a * x * x + b / x, p), g, 1e-5), 'cn');
  return { q: `The line $${L}$ is the normal to $y=ax^2+\\dfrac{b}{x}$ at $(${p},${y0})$. Find $a$ and $b$.`, a: `$a=${a}$, $b=${b}$`,
    steps: [m(`${sum([[p * p, 'a'], [[1, p], 'b']])}=${y0}`, 'The point is on the curve.'), m(`${Y}=2ax-bx^{-2}=${sum([[2 * p, 'a'], [[-1, p * p], 'b']])}\\text{ at }x=${p}`, 'Differentiate and substitute straight away.'), m(`\\text{normal gradient }${fr(-1, g)}\\ \\Rightarrow\\ \\text{tangent gradient }${g}`, 'Rearrange the line to $y=\\dots$ to read its gradient. Then turn it over and change the sign.'), m(`${sum([[2 * p, 'a'], [[-1, p * p], 'b']])}=${g}`, 'The derivative is the gradient of the tangent.'), m(`a=${a},\\quad b=${b}`, 'Solve the two equations together.')] };
} },
{ id: 'external', section: 'tangentproblems', name: 'Find both tangents from a point off the curve', level: 3, make(r) {
  let u, v; do { u = r.int(-4, 3); v = r.int(u + 1, 5); } while ((u + v) % 2 || u + v === 0 || u === 0 || v === 0); const b = r.nz(-4, 4), X = (u + v) / 2, Yy = u * v + b * X; // tangent at p: y=(2p+b)x-p^2
  for (const p of [u, v]) must(near((2 * p + b) * X - p * p, Yy), 'ext'); const T = p => 'y=' + sum([[2 * p + b, 'x'], [-p * p, '']]);
  return { q: `Find the equations of the two tangents to $y=${sum([[1, 'x^2'], [b, 'x']])}$ that pass through $(${X},${Yy})$.`, a: `$${T(u)}$ and $${T(v)}$`,
    steps: [m(`\\text{at }x=p:\\quad y=${sum([[1, 'p^2'], [b, 'p']])},\\quad ${Y}=${sum([[2, 'p'], [b, '']])}`, 'You do not know where they touch, so call it $p$.'), m(`y=(${sum([[2, 'p'], [b, '']])})x-p^2`, 'The tangent at that point, simplified.'), m(`${Yy}=${X === 1 ? '' : X === 0 ? '0' : X === -1 ? '-' : X}${X === 0 ? '' : `(${sum([[2, 'p'], [b, '']])})`}-p^2`, 'The given point is on the line.'), m(`${sum([[1, 'p^2'], [-(u + v), 'p'], [u * v, '']])}=0\\ \\Rightarrow\\ p=${u}\\text{ or }p=${v}`, 'Collect and solve.'), m(`${T(u)}\\qquad ${T(v)}`, 'Put each $p$ into the tangent.')] };
} },
{ id: 'inc', section: 'increasing', name: 'Find where a cubic is increasing or decreasing', level: 2, make(r) {
  let p, q; do { p = r.int(-5, 3); q = r.int(p + 1, 6); } while ((p + q) % 2); const k = r.pick([1, 2]), c = r.nz(-9, 9), inc = r.pick([true, false]); // y'=3k(x-p)(x-q)
  const A = k, B = -3 * k * (p + q) / 2, C = 3 * k * p * q, f = x => A * x ** 3 + B * x * x + C * x + c; must(near(slope(f, q + 1), 3 * k * (q + 1 - p), 1e-4), 'inc');
  const ans = inc ? `x<${p}$ or $x>${q}` : `${p}<x<${q}`;
  return { q: `Find the values of $x$ for which $y=${sum([[A, 'x^3'], [B, 'x^2'], [C, 'x'], [c, '']])}$ is ${inc ? 'increasing' : 'decreasing'}.`, a: `$${ans}$`,
    steps: [m(`${Y}=${sum([[3 * A, 'x^2'], [2 * B, 'x'], [C, '']])}`, 'Differentiate.'), m(`${sum([[3 * A, 'x^2'], [2 * B, 'x'], [C, '']])}${inc ? '>' : '<'}0`, `${inc ? 'Increasing means a positive' : 'Decreasing means a negative'} gradient.`), m(`${3 * k}${brk('x', p)}${brk('x', q)}${inc ? '>' : '<'}0`, 'Factorise to find the roots.'), t(`$${ans}$`, `The quadratic is U-shaped, so it is ${inc ? 'above the axis outside' : 'below the axis between'} the roots.`)] };
} },
{ id: 'inc-all', section: 'increasing', name: 'Prove a cubic is always increasing', level: 3, make(r) {
  const h = r.nz(-4, 4), k = r.int(1, 8), c = r.nz(-9, 9), B = -3 * h, C = 3 * h * h + k, f = x => x ** 3 + B * x * x + C * x + c; must(near(slope(f, h + 1), 3 + k, 1e-4) && near(slope(f, h), k, 1e-4), 'all'); // y'=3(x-h)^2+k
  return { q: `Show that $${F}(x)=${sum([[1, 'x^3'], [B, 'x^2'], [C, 'x'], [c, '']])}$ is increasing for all values of $x$.`, a: `$${F}'(x)=3${brk('x', h)}^2+${k}\\ge${k}>0$, so $${F}$ is increasing for all $x$.`,
    steps: [m(`${F}'(x)=${sum([[3, 'x^2'], [2 * B, 'x'], [C, '']])}`, 'You need to show that this is positive for every $x$.'), m(`=3${brk('x', h)}^2+${k}`, 'Take 3 out of the first two terms, then complete the square.'), m(`${brk('x', h)}^2\\ge0\\ \\Rightarrow\\ ${F}'(x)\\ge${k}>0`, 'A square is never negative.'), t(`So $${F}$ is increasing for all values of $x$.`, 'Write the conclusion.')] };
} },
{ id: 'classify', section: 'second', name: 'Find and classify stationary points', level: 2, make(r) {
  let p, q; do { p = r.int(-4, 3); q = r.int(p + 1, 5); } while ((p + q) % 2); const c = r.nz(-9, 9), s = r.pick([1, 1, -1]), B = -3 * s * (p + q) / 2, C = 3 * s * p * q, f = x => s * x ** 3 + B * x * x + C * x + c, d2 = x => 6 * s * x + 2 * B;
  for (const v of [p, q]) must(near(slope(f, v) + 1, 1, 1e-4), 'stat'); must(d2(p) * d2(q) < 0 && near(d2(p), 3 * s * (p - q)), 'type'); const ty = v => (d2(v) > 0 ? 'minimum' : 'maximum');
  return { q: `Find the stationary points of $y=${sum([[s, 'x^3'], [B, 'x^2'], [C, 'x'], [c, '']])}$ and determine the nature of each.`, a: `$(${p},${f(p)})$ is a ${ty(p)}. $(${q},${f(q)})$ is a ${ty(q)}.`,
    steps: [m(`${Y}=${sum([[3 * s, 'x^2'], [2 * B, 'x'], [C, '']])}=0`, 'Stationary means the gradient is 0.'), m(`${s < 0 ? '-3' : '3'}${brk('x', p)}${brk('x', q)}=0\\ \\Rightarrow\\ x=${p}\\text{ or }x=${q}`, 'Factorise.'), m(`y=${f(p)}\\text{ or }y=${f(q)}`, 'Put each $x$ into the equation of the curve.'), m(`${Y2}=${sum([[6 * s, 'x'], [2 * B, '']])}`, 'Differentiate again.'), t(`At $x=${p}$ it is $${d2(p)}$, so a ${ty(p)}. At $x=${q}$ it is $${d2(q)}$, so a ${ty(q)}.`, 'Positive means minimum. Negative means maximum.')] };
} },
{ id: 'none', section: 'stationary', name: 'Show a curve has no stationary points', level: 2, make(r) {
  const a = r.int(1, 3), b = r.nz(-4, 4), lo = Math.floor(b * b / (3 * a)) + 1, c = lo + r.int(0, 4), k = r.nz(-9, 9), D = 4 * b * b - 12 * a * c; must(D < 0, 'disc'); // y=ax^3+bx^2+cx+k
  return { q: `Show that $y=${sum([[a, 'x^3'], [b, 'x^2'], [c, 'x'], [k, '']])}$ has no stationary points.`, a: `The discriminant of $${Y}$ is $${D}<0$, so $${Y}$ is never 0.`,
    steps: [m(`${Y}=${sum([[3 * a, 'x^2'], [2 * b, 'x'], [c, '']])}`, 'Differentiate.'), t(`At a stationary point $${sum([[3 * a, 'x^2'], [2 * b, 'x'], [c, '']])}=0$.`, 'Say what you are testing.'), m(`b^2-4ac=${br(2 * b)}^2-4\\times${3 * a}\\times${c}=${D}`, 'Use the coefficients of the derivative, not of the cubic.'), t(`$${D}<0$, so there are no real roots. So the curve has no stationary points.`, 'Compare with 0, then conclude.')] };
} },
{ id: 'exp-factor', section: 'stationary', name: 'Solve f′(x) = 0 with an exponential factor', level: 2, make(r) {
  let p, q; do { p = r.nz(-6, 6); q = r.nz(-6, 6); } while (p >= q); const k = r.pick([-4, -3, -2, 2, 3, 4]), g = x => (x - p) * (x - q) * Math.exp(k * x); must(g(p) === 0 && g(q) === 0, 'zero');
  return { q: `A curve has $${Y}=(${sum([[1, 'x^2'], [-(p + q), 'x'], [p * q, '']])})${E}^{${k}x}$. Find the $x$-coordinates of its stationary points, giving a reason why there are no others.`, a: `$x=${p}$ and $x=${q}$. $${E}^{${k}x}>0$, so it gives no more.`,
    steps: [m(`(${sum([[1, 'x^2'], [-(p + q), 'x'], [p * q, '']])})${E}^{${k}x}=0`, 'A product is 0 only when one of its factors is 0.'), t(`$${E}^{${k}x}>0$ for all $x$, so this factor is never 0.`, 'This sentence has its own mark.'), m(`${brk('x', p)}${brk('x', q)}=0\\ \\Rightarrow\\ x=${p}\\text{ or }x=${q}`, 'Factorise the other factor.')] };
} },
{ id: 'test-fails', section: 'second', name: 'Classify when the second derivative is 0', level: 3, make(r) {
  const p = r.nz(-4, 4), c = r.nz(-9, 9), a = 3, f = x => 3 * x ** 4 - 4 * p * x ** 3 + c, yp = f(p), d2 = 12 * p * p; // y'=12x^2(x-p)
  const l = Math.abs(p) === 1 && p < 0 ? -0.5 : -1, u = p === 1 ? 0.5 : 1, g = x => 12 * x * x * (x - p); must(near(slope(f, u), g(u), 1e-4) && g(l) * g(u) > 0 && d2 > 0, 'fails');
  return { q: `Find and classify the stationary points of $y=${sum([[3, 'x^4'], [-4 * p, 'x^3'], [c, '']])}$.`, a: `$(${p},${yp})$ is a minimum. $(0,${c})$ is neither a maximum nor a minimum.`,
    steps: [m(`${Y}=${sum([[12, 'x^3'], [-12 * p, 'x^2']])}=12x^2${brk('x', p)}=0`, 'Factorise. Do not divide by $x^2$.'), m(`x=0\\text{ or }x=${p}`, 'Each factor can be 0.'), m(`${Y2}=${sum([[36, 'x^2'], [-24 * p, 'x']])}`, `At $x=${p}$ this is $${d2}>0$, so that point is a minimum. At $x=0$ it is 0, which tells you nothing.`), m(`x=${l}:\\ ${Y}=${g(l)}\\qquad x=${u}:\\ ${Y}=${g(u)}`, 'Test the gradient on each side of $x=0$.'), t('The gradient has the same sign on both sides, so $x=0$ is neither a maximum nor a minimum.', 'The curve is flat for a moment, then carries on the same way.')] };
} },
{ id: 'read-graph', section: 'gradientgraph', name: 'Work out f from the graph of f′', level: 2, make(r) {
  const p = r.int(-5, 1), q = r.int(p + 2, 6), up = r.pick([true, false]), k = up ? 1 : -1, g = x => k * (x - p) * (x - q); must(g((p + q) / 2) * k < 0 && g(q + 1) * k > 0, 'signs');
  const inc = up ? `x<${p}$ or $x>${q}` : `${p}<x<${q}`;
  return { q: `The graph of $y=${F}'(x)$ is a ${up ? 'U-shaped' : '∩-shaped'} parabola that crosses the $x$-axis at $x=${p}$ and $x=${q}$. State where $${F}$ is increasing, and the $x$-coordinate of the minimum point of $${F}$.`, a: `Increasing for $${inc}$. Minimum at $x=${up ? q : p}$.`,
    steps: [t(`$${F}'(x)>0$ where the drawn graph is above the $x$-axis: $${inc}$.`, 'Use the height of this graph, not its slope.'), t(`$${F}$ is stationary at $x=${p}$ and $x=${q}$.`, 'These are where the drawn graph meets the axis.'), t(`At $x=${up ? q : p}$ the drawn graph goes from below the axis to above it. So $${F}$ goes down, then up, which is a minimum.`, 'At the other one it goes from above to below, which is a maximum.')] };
} },
{ id: 'box', section: 'optimise', name: 'Find the least area of an open box', level: 3, make(r) {
  const x0 = 2 * r.int(1, 10), V = x0 ** 3 / 2, A = x => x * x + 4 * V / x; must(near(slope(A, x0) + 1, 1, 1e-4) && near(A(x0), 3 * x0 * x0) && A(x0 * 1.1) > A(x0) && A(x0 * 0.9) > A(x0), 'box');
  return { q: `An open box has a square base of side $x$ cm, no lid and a volume of ${V} cm³. Find its least surface area, and show that it is a minimum.`, a: `${3 * x0 * x0} cm², when $x=${x0}$`,
    steps: [m(`h=\\dfrac{${V}}{x^2}`, 'Use the fixed volume $x^2h$ to remove the height.'), m(`A=x^2+4xh=x^2+\\dfrac{${4 * V}}{x}`, 'One base and four sides.'), m(`\\dfrac{\\mathrm{d}A}{\\mathrm{d}x}=2x-\\dfrac{${4 * V}}{x^2}=0\\ \\Rightarrow\\ x^3=${2 * V}\\ \\Rightarrow\\ x=${x0}`, 'Differentiate, set to 0 and multiply by $x^2$.'), m(`A=${x0 * x0}+${2 * x0 * x0}=${3 * x0 * x0}`, 'The question asks for the area.'), m(`\\dfrac{\\mathrm{d}^2A}{\\mathrm{d}x^2}=2+\\dfrac{${8 * V}}{x^3}=6>0`, 'Positive, so this is a minimum.')] };
} },
{ id: 'root-max', section: 'optimise', name: 'Find the greatest value of a square root', level: 3, make(r) {
  const s = r.int(1, 7), c = 2 * s, f = x => c * x * x - x ** 4, x0 = Math.sqrt(s), k = r.int(2, 9), root = Number.isInteger(x0) ? `${x0}` : `\\sqrt{${s}}`; must(near(slope(f, x0) + 1, 1, 1e-4) && near(Math.sqrt(f(x0)), s) && f(x0 * 1.1) < f(x0) && f(x0 * 0.9) < f(x0), 'root');
  return { q: `$V=${k}\\sqrt{${c}x^2-x^4}$, where $x$ is a length in metres. Find the greatest value of $V$, giving reasons for any values of $x$ you reject.`, a: `$${k * s}$, when $x=${root}$`,
    steps: [t(`$V$ is greatest when $${F}(x)=${c}x^2-x^4$ is greatest.`, 'A bigger number has a bigger square root, and the multiplier is positive.'), m(`${F}'(x)=${2 * c}x-4x^3=4x(${s}-x^2)=0`, 'Differentiate the inside and factorise.'), t(`$x=0$ is rejected because the length would be 0 and $V=0$. $x=-${root}$ is rejected because a length is positive.`, 'Give a reason for each one.'), m(`x=${root}\\ \\Rightarrow\\ V=${k}\\sqrt{${c * s}-${s * s}}=${k * s}`, 'Put it back into $V$.'), t(`$${F}'(x)$ is positive just before $x=${root}$ and negative just after, so this is a maximum.`, `The sign of $4x(${s}-x^2)$ changes there.`)] };
} },
];
