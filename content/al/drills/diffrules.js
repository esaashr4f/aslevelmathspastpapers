// Fresh-number practice for "Differentiation rules". Every answer is computed and tested inside make().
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
const ex = (k, v = 'x') => `${E}^{${sum([[k, v]])}}`; // e^{kx}
const lin = (a, b, v = 'x') => sum([[a, v], [b, '']]);
const ok = (f, g, xs, tag) => xs.forEach(x => must(near(slope(f, x), g(x), 2e-4), tag + ' at ' + x));

module.exports = [
{ id: 'exp-sum', section: 'exponentials', name: 'Differentiate exponentials', level: 1, make(r) {
  const a = r.nz(-6, 6), k = r.nz(-5, 5), b = r.int(2, 6), c = r.pick([2, 3, 5, 7]), n = r.int(1, 4);
  ok(x => a * Math.exp(k * x) + b * c ** (n * x), x => a * k * Math.exp(k * x) + b * n * Math.log(c) * c ** (n * x), [0, 0.2], 'exp');
  const p = `${c}^{${sum([[n, 'x']])}}`, y = `${sum([[a, ex(k)]])}+${b}\\times${p}`, T1 = sum([[a * k, ex(k)]]);
  return { q: `Differentiate $y=${y}$.`, a: `$${T1}+${b * n}\\ln${c}\\times${p}$`,
    steps: [m(`${sum([[a, ex(k)]])}\\ \\to\\ ${T1}`, `The power stays the same. Multiply by $${k}$.`), m(`${b}\\times${p}\\ \\to\\ ${b * n}\\ln${c}\\times${p}`, `The rule is $a^{kx}\\to k\\,a^{kx}\\ln a$, with $k=${n}$ and $a=${c}$.`)] };
} },
{ id: 'exp-rate', section: 'exponentials', name: 'Find a rate of decay', level: 2, make(r) {
  const A = 10 * r.int(4, 30), k = r.int(2, 15) / 100, T = r.int(3, 15), rate = A * k * Math.exp(-k * T), Ak = +(A * k).toFixed(2);
  must(near(slope(x => A * Math.exp(-k * x), T), -rate, 1e-5), 'rate'); const s = rate.toPrecision(3).replace(/e.*/, '');
  return { q: `The mass of a substance after $t$ days is $M=${A}${E}^{-${k}t}$ grams. Find the rate at which the mass is decreasing when $t=${T}$.`, a: `$${s}$ grams per day (3 s.f.)`,
    steps: [m(`\\dfrac{\\mathrm{d}M}{\\mathrm{d}t}=-${Ak}${E}^{-${k}t}`, `$${A}\\times(-${k})=-${Ak}$.`), m(`t=${T}:\\quad-${Ak}${E}^{-${+(k * T).toFixed(2)}}=-${rate.toFixed(4)}\\ldots`, 'Rate means the derivative, so put $t$ into that and not into $M$.'), t(`The mass is decreasing at $${s}$ grams per day.`, 'The word “decreasing” replaces the minus sign.')] };
} },
{ id: 'sin-fp', section: 'sineproof', name: 'Sine or cosine from first principles', level: 3, make(r) {
  const k = r.int(1, 6), s = r.pick([0, 1]), K = k === 1 ? '' : k, f = x => k * (s ? Math.sin(x) : Math.cos(x)); ok(f, x => k * (s ? Math.cos(x) : -Math.sin(x)), [0.4], 'fp');
  const fn = s ? '\\sin' : '\\cos', d = s ? `${K}\\cos x` : `-${K}\\sin x`, exp = s ? '\\sin x\\cos h+\\cos x\\sin h' : '\\cos x\\cos h-\\sin x\\sin h', op = K ? '\\times' : '';
  const L = z => (K ? `${K}\\lim_{h\\to0}${z}` : `\\lim_{h\\to0}${z}`);
  return { q: `Prove from first principles that the derivative of $${K}${fn} x$ is $${d}$.`, a: `$${F}'(x)=${d}$, as required`,
    steps: [m(`${F}'(x)=${L(`\\dfrac{${fn}(x+h)-${fn} x}{h}`)}`, K ? `The definition. The ${k} multiplies everything, so it can stay in front.` : 'The definition, with the limit written.'), m(`=${L(`\\dfrac{${exp}-${fn} x}{h}`)}`, 'The compound angle formula.'), t('For small $h$, $\\sin h\\approx h$ and $\\cos h\\approx1-\\dfrac{h^2}2$.', 'Say which results you are using.'), m(`=${L(s ? '\\dfrac{h\\cos x-\\frac{h^2}2\\sin x}{h}' : '\\dfrac{-h\\sin x-\\frac{h^2}2\\cos x}{h}')}`, `The two $${fn} x$ terms cancel.`), m(`=${K ? `${K}\\lim_{h\\to0}` : '\\lim_{h\\to0}'}\\left(${s ? '\\cos x-\\tfrac h2\\sin x' : '-\\sin x-\\tfrac h2\\cos x'}\\right)=${d}`, 'Divide by $h$, then let $h\\to0$.')] };
} },
{ id: 'sinc', section: 'sineproof', name: 'Use the limit of sin θ over θ', level: 2, make(r) {
  const p = r.int(2, 9), q = r.int(2, 9); must(near(Math.sin(p * 1e-5) / (q * 1e-5), p / q, 1e-6), 'limit');
  return { q: `Given that $\\lim\\limits_{\\theta\\to0}\\dfrac{\\sin\\theta}{\\theta}=1$, find $\\lim\\limits_{h\\to0}\\dfrac{\\sin${p}h}{${q}h}$.`, a: `$${fr(p, q)}$`,
    steps: [m(`\\dfrac{\\sin${p}h}{${q}h}=${p === q ? '' : fr(p, q) + '\\times'}\\dfrac{\\sin${p}h}{${p}h}`, p === q ? 'The angle and the bottom already match.' : 'Make the bottom match the angle, and correct for it with a number in front.'), m(`${p === q ? '' : fr(p, q) + '\\times'}1${p === q ? '' : '=' + fr(p, q)}`, `As $h\\to0$, $${p}h\\to0$ too. So the fraction tends to 1.`)] };
} },
{ id: 'trig-sum', section: 'trig', name: 'Differentiate sin, cos and tan', level: 1, make(r) {
  const a = r.nz(-6, 6), p = r.int(2, 6), b = r.nz(-6, 6), q = r.int(2, 6), c = r.nz(-4, 4), k = r.int(2, 5);
  ok(x => a * Math.sin(p * x) + b * Math.cos(q * x) + c * Math.tan(k * x), x => a * p * Math.cos(p * x) - b * q * Math.sin(q * x) + c * k / Math.cos(k * x) ** 2, [0.05, 0.1], 'trig');
  const ans = sum([[a * p, `\\cos${p}x`], [-b * q, `\\sin${q}x`], [c * k, `\\sec^2${k}x`]]);
  return { q: `Differentiate $y=${sum([[a, `\\sin${p}x`], [b, `\\cos${q}x`], [c, `\\tan${k}x`]])}$.`, a: `$${ans}$`,
    steps: [m(`${sum([[a, `\\sin${p}x`]])}\\ \\to\\ ${sum([[a * p, `\\cos${p}x`]])}`, `Multiply by ${p}.`), m(`${sum([[b, `\\cos${q}x`]])}\\ \\to\\ ${sum([[-b * q, `\\sin${q}x`]])}`, `Multiply by ${q} and change the sign.`), m(`${sum([[c, `\\tan${k}x`]])}\\ \\to\\ ${sum([[c * k, `\\sec^2${k}x`]])}`, 'This rule is in the booklet.')] };
} },
{ id: 'trig-zero', section: 'trig', name: 'Solve a trig derivative equal to zero', level: 3, make(r) {
  const [T, n, d] = r.pick([['1', 1, 4], ['\\sqrt{3}', 1, 3], ['\\dfrac{1}{\\sqrt{3}}', 1, 6]]), sg = r.pick([1, -1]), c = r.int(2, 5), v = Math.tan(n * Math.PI / d);
  // f = c(sg*tan*sin x + cos x)*scale, written with whole surds
  const [P, Q, ps, qs] = d === 4 ? [1, 1, '', ''] : d === 3 ? [Math.sqrt(3), 1, '\\sqrt{3}', ''] : [1, Math.sqrt(3), '', '\\sqrt{3}'];
  const C = c === 1 ? '' : c, f = x => c * (sg * P * Math.sin(x) + Q * Math.cos(x)), df = x => c * (sg * P * Math.cos(x) - Q * Math.sin(x)); ok(f, df, [0.3, 1], 'f');
  const N1 = sg > 0 ? n : d - n, N2 = N1 + d; [N1, N2].forEach(z => must(Math.abs(df(z * Math.PI / d)) < 1e-9, 'root')); must(near(v, P / Q), 'tan');
  const pi = z => `\\dfrac{${z === 1 ? '' : z}\\pi}{${d}}`, sc = `${C}${qs}\\cos x`, ss = `${C}${ps}\\sin x`;
  return { q: `$${F}(x)=${sc}${sg > 0 ? '+' : '-'}${ss}$ for $0\\le x\\le2\\pi$. Find the exact solutions of $${F}'(x)=0$.`, a: `$x=${pi(N1)}$ and $x=${pi(N2)}$`,
    steps: [m(`${F}'(x)=-${C}${qs}\\sin x${sg > 0 ? '+' : '-'}${C}${ps}\\cos x=0`, '$\\cos x$ differentiates to $-\\sin x$, and $\\sin x$ to $\\cos x$.'), m(`\\tan x=${sg > 0 ? '' : '-'}${T}`, 'Divide by $\\cos x$ and rearrange. $\\cos x=0$ would force $\\sin x=0$ too, so it is safe to divide.'), m(`x=${pi(N1)},\\ ${pi(N2)}`, 'Solutions of a $\\tan$ equation are $\\pi$ apart. List all of them from 0 to $2\\pi$.')] };
} },
{ id: 'chain-power', section: 'chain', name: 'Chain rule on a bracket', level: 1, make(r) {
  const a = r.nz(-6, 7), b = r.nz(-9, 9), n = r.int(3, 9), A = a === 1 ? 2 : a; ok(x => (A * x + b) ** n, x => n * A * (A * x + b) ** (n - 1), [(1 - b) / A], 'pow');
  const u = lin(A, b);
  return { q: `Differentiate $y=(${u})^${n}$.`, a: `$${n * A}(${u})^${n - 1}$`,
    steps: [m(`u=${u},\\quad y=u^${n}`, 'Name the inside.'), m(`\\dfrac{\\mathrm{d}u}{\\mathrm{d}x}=${A},\\quad\\dfrac{\\mathrm{d}y}{\\mathrm{d}u}=${n}u^${n - 1}`, 'Differentiate each one.'), m(`${Y}=${n}(${u})^${n - 1}\\times${br(A)}=${n * A}(${u})^${n - 1}`, 'Multiply them. The inside goes back unchanged.')] };
} },
{ id: 'chain-func', section: 'chain', name: 'Chain rule with exponential, trig and roots', level: 2, make(r) {
  const b = r.nz(-7, 7), c = r.int(1, 9), u = sum([[1, 'x^2'], [b, 'x'], [c, '']]), du = lin(2, b), U = x => x * x + b * x + c, w = r.int(0, 3);
  const [q, g, f, df] = [[`${E}^{${u}}`, `(${du})${E}^{${u}}`, Math.exp, Math.exp], [`\\sin(${u})`, `(${du})\\cos(${u})`, Math.sin, Math.cos], [`\\tan(${u})`, `(${du})\\sec^2(${u})`, Math.tan, z => 1 / Math.cos(z) ** 2], [`(${u})^{\\frac12}`, `\\dfrac{${du}}{2\\sqrt{${u}}}`, Math.sqrt, z => 0.5 / Math.sqrt(z)]][w];
  const x0 = b > 0 ? 0.01 : -0.01; if (w !== 2 || Math.abs(Math.cos(U(x0))) > 0.1) must(near(slope(x => f(U(x)), x0, 1e-6), df(U(x0)) * (2 * x0 + b), 1e-4), 'chain-func');
  const o = [`${E}^u`, '\\cos u', '\\sec^2u', '\\tfrac12u^{-\\frac12}'][w];
  return { q: `Differentiate $y=${q}$.`, a: `$${g}$`,
    steps: [m(`u=${u},\\quad\\dfrac{\\mathrm{d}u}{\\mathrm{d}x}=${du}`, 'The inside and its derivative.'), m(`\\dfrac{\\mathrm{d}y}{\\mathrm{d}u}=${o}`, 'The derivative of the outside.'), m(`${Y}=${g}`, 'Multiply. Put the derivative of the inside in a bracket, and keep the inside as it was.')] };
} },
{ id: 'turn-over', section: 'inverse', name: 'Gradient when x is in terms of y', level: 2, make(r) {
  const a = r.int(1, 4), b = r.int(1, 9), c = r.nz(-9, 9), y = r.nz(-3, 3), g = 3 * a * y * y + b, X = a * y ** 3 + b * y + c; must(near(slope(z => a * z ** 3 + b * z + c, y), g, 1e-5), 'turn');
  const e = sum([[a, 'y^3'], [b, 'y'], [c, '']]);
  return { q: `A curve has equation $x=${e}$. Find the gradient of the curve at $(${X},\\ ${y})$.`, a: `$${fr(1, g)}$`,
    steps: [m(`\\dfrac{\\mathrm{d}x}{\\mathrm{d}y}=${sum([[3 * a, 'y^2'], [b, '']])}`, 'Differentiate with respect to $y$.'), m(`y=${y}:\\quad\\dfrac{\\mathrm{d}x}{\\mathrm{d}y}=${g}`, 'Use the $y$-coordinate.'), m(`${Y}=${fr(1, g)}`, 'Turn it over.')] };
} },
{ id: 'ln-func', section: 'inverse', name: 'Differentiate ln of a function', level: 2, make(r) {
  const k = r.int(2, 6), a = r.int(2, 5), b = r.nz(-9, 9), c = r.int(1, 9), quad = r.pick([true, false]);
  const u = quad ? sum([[a, 'x^2'], [c, '']]) : lin(a, b), top = quad ? `${2 * a * k}x` : `${a * k}`, x0 = quad ? 1 : (3 - b) / a;
  must(near(slope(x => k * Math.log(quad ? a * x * x + c : a * x + b), x0), (quad ? 2 * a * k * x0 : a * k) / (quad ? a * x0 * x0 + c : 3), 1e-5), 'ln');
  return { q: `Differentiate $y=${k}\\ln(${u})$.`, a: `$\\dfrac{${top}}{${u}}$`,
    steps: [m(`\\dfrac{\\mathrm{d}}{\\mathrm{d}x}(${u})=${quad ? 2 * a + 'x' : a}`, 'The derivative of the inside goes on top.'), m(`${Y}=${k}\\times\\dfrac{${quad ? 2 * a + 'x' : a}}{${u}}=\\dfrac{${top}}{${u}}`, 'Derivative of the inside, divided by the inside.')] };
} },
{ id: 'ln-laws', section: 'inverse', name: 'Use log laws before differentiating', level: 2, make(r) {
  const n = r.int(2, 6), k = r.int(2, 5), a = r.int(2, 6), b = r.int(1, 9), u = lin(a, b); ok(x => Math.log(x ** n / (a * x + b) ** k), x => n / x - k * a / (a * x + b), [1, 2], 'laws');
  return { q: `Differentiate $y=\\ln\\left(\\dfrac{x^${n}}{(${u})^${k}}\\right)$, where $x>0$.`, a: `$\\dfrac{${n}}{x}-\\dfrac{${a * k}}{${u}}$`,
    steps: [m(`y=${n}\\ln x-${k}\\ln(${u})`, 'The log of a quotient is a difference. Powers come to the front.'), m(`${Y}=\\dfrac{${n}}{x}-\\dfrac{${a * k}}{${u}}`, `The second inside has derivative ${a}, and $${k}\\times${a}=${a * k}$.`)] };
} },
{ id: 'prod-exp', section: 'product', name: 'Product rule with an exponential', level: 2, make(r) {
  const n = r.int(2, 5), k = r.nz(-5, 5), g = gcd(n, k); ok(x => x ** n * Math.exp(k * x), x => x ** (n - 1) * Math.exp(k * x) * (n + k * x), [0.5, 1], 'pe');
  const p = n === 2 ? 'x' : `x^${n - 1}`, fac = `${g > 1 ? g : ''}${p}${ex(k)}(${sum([[n / g, ''], [k / g, 'x']])})`;
  return { q: `Differentiate $y=x^${n}${ex(k)}$ and factorise your answer.`, a: `$${fac}$`,
    steps: [m(`u=x^${n},\\ v=${ex(k)},\\quad\\dfrac{\\mathrm{d}u}{\\mathrm{d}x}=${n}${p},\\ \\dfrac{\\mathrm{d}v}{\\mathrm{d}x}=${sum([[k, ex(k)]])}`, 'Both derivatives first.'), m(`${Y}=${n}${p}${ex(k)}${k < 0 ? '-' : '+'}${Math.abs(k) === 1 ? '' : Math.abs(k)}x^${n}${ex(k)}`, 'Differentiate one and keep the other, then swap.'), m(`=${fac}`, 'Take out everything that is in both terms.')] };
} },
{ id: 'prod-ln', section: 'product', name: 'Product rule with ln x', level: 2, make(r) {
  const n = r.int(2, 5), b = r.nz(-8, 8); ok(x => (x ** n + b * x) * Math.log(x), x => (n * x ** (n - 1) + b) * Math.log(x) + x ** (n - 1) + b, [1, 2], 'pl');
  const p = n === 2 ? 'x' : `x^${n - 1}`, d = `${n}${p}${b < 0 ? '-' : '+'}${Math.abs(b)}`, u = sum([[1, `x^${n}`], [b, 'x']]);
  return { q: `Differentiate $y=(${u})\\ln x$.`, a: `$(${d})\\ln x+${sum([[1, p], [b, '']])}$`,
    steps: [m(`${Y}=(${d})\\ln x+(${u})\\times\\dfrac{1}{x}`, '$\\ln x$ differentiates to $\\dfrac{1}{x}$.'), m(`=(${d})\\ln x+${sum([[1, p], [b, '']])}`, 'Divide each term of the second bracket by $x$.')] };
} },
{ id: 'prod-root', section: 'product', name: 'Combine a root into one fraction', level: 3, make(r) {
  const a = 2 * r.int(1, 5), b = r.int(1, 9), c = r.int(2, 6), h = a / 2, u = lin(a, b), N = 3 * h, C = b + h * c; ok(x => (x + c) * Math.sqrt(a * x + b), x => (N * x + C) / Math.sqrt(a * x + b), [1, 2], 'pr');
  const R = `\\sqrt{${u}}`, T = h === 1 ? `x+${c}` : `${h}(x+${c})`;
  return { q: `Given that $y=(x+${c})${R}$, show that $${Y}=\\dfrac{${lin(N, C)}}{${R}}$.`, a: `$\\dfrac{${lin(N, C)}}{${R}}$, as required`,
    steps: [m(`\\dfrac{\\mathrm{d}}{\\mathrm{d}x}(${u})^{\\frac12}=\\tfrac12(${u})^{-\\frac12}\\times${a}=\\dfrac{${h}}{${R}}`, 'Chain rule for the root.'), m(`${Y}=${R}+\\dfrac{${T}}{${R}}`, `Product rule. $x+${c}$ differentiates to 1.`), m(`=\\dfrac{${u}}{${R}}+\\dfrac{${T}}{${R}}`, 'Give the first term the same bottom. A root times itself loses the root.'), m(`=\\dfrac{${u}+${lin(h, h * c)}}{${R}}=\\dfrac{${lin(N, C)}}{${R}}`, 'Add the tops and collect.')] };
} },
{ id: 'quot-alg', section: 'quotient', name: 'Quotient rule with algebra', level: 1, make(r) {
  const a = r.int(1, 6), b = r.nz(-9, 9), c = r.int(2, 6); let d = r.nz(-9, 9); if (a * d === b * c) d += d === 9 || d === -1 ? -1 : 1; if (a * d === b * c || !d) d = b * c > 0 ? -7 : 7;
  const k = a * d - b * c; must(k !== 0, 'k'); ok(x => (a * x + b) / (c * x + d), x => k / (c * x + d) ** 2, [(1 - d) / c], 'qa');
  const u = lin(a, b), v = lin(c, d);
  return { q: `Differentiate $y=\\dfrac{${u}}{${v}}$ and simplify your answer.`, a: `$${k < 0 ? '-' : ''}\\dfrac{${Math.abs(k)}}{(${v})^2}$`,
    steps: [m(`${Y}=\\dfrac{${a === 1 ? '' : a}(${v})-${c}(${u})}{(${v})^2}`, 'Quotient rule: $v$ times the derivative of $u$ comes first.'), m(`=\\dfrac{${sum([[a * c, 'x'], [a * d, ''], [-a * c, 'x'], [-b * c, '']])}}{(${v})^2}`, 'The minus sign applies to the whole second bracket.'), m(`=${k < 0 ? '-' : ''}\\dfrac{${Math.abs(k)}}{(${v})^2}`, 'The $x$ terms cancel.')] };
} },
{ id: 'quot-exp', section: 'quotient', name: 'Quotient rule with an exponential', level: 2, make(r) {
  const k = r.int(2, 6), c = r.int(1, 4), d = r.nz(-9, 9), v = lin(c, d); ok(x => Math.exp(k * x) / (c * x + d), x => Math.exp(k * x) * (k * c * x + k * d - c) / (c * x + d) ** 2, [(d > 0 ? 0.1 : 0) + (d < 0 ? -0.1 : 0)], 'qe');
  return { q: `Differentiate $y=\\dfrac{${ex(k)}}{${v}}$ and simplify your answer.`, a: `$\\dfrac{${ex(k)}(${lin(k * c, k * d - c)})}{(${v})^2}$`,
    steps: [m(`${Y}=\\dfrac{${k}${ex(k)}(${v})-${c === 1 ? '' : c}${ex(k)}}{(${v})^2}`, `The top differentiates to $${k}${ex(k)}$ and the bottom to ${c}.`), m(`=\\dfrac{${ex(k)}(${lin(k * c, k * d - c)})}{(${v})^2}`, `Take $${ex(k)}$ out of both terms on top.`)] };
} },
{ id: 'st-exp', section: 'stationary', name: 'Stationary point of a product', level: 2, make(r) {
  const k = r.int(2, 6), c = r.int(2, 9), df = x => (1 - k * x) * Math.exp(c - k * x); ok(x => x * Math.exp(c - k * x), df, [0.5], 'se'); must(near(df(1 / k), 0), 'root');
  const e = `${E}^{${c}-${k}x}`, yv = c === 1 ? `\\dfrac{1}{${k}}` : `\\dfrac{1}{${k}}${E}^{${c - 1 === 1 ? '' : c - 1}}`.replace('^{}', '');
  return { q: `Find the exact coordinates of the stationary point of $y=x${e}$.`, a: `$\\left(\\dfrac{1}{${k}},\\ ${yv}\\right)$`,
    steps: [m(`${Y}=${e}-${k}x${e}`, 'Product rule. The exponential differentiates to itself times $-' + k + '$.'), m(`${e}(1-${k}x)=0`, 'Factorise and set equal to 0.'), t(`$${e}>0$ for all $x$, so $1-${k}x=0$ and $x=\\dfrac{1}{${k}}$.`, 'Say why the exponential gives no solution.'), m(`y=\\dfrac{1}{${k}}${E}^{${c}-1}${c === 2 || c === 1 ? '=' + yv : '=' + yv}`, 'Put $x$ back into the curve.')] };
} },
{ id: 'st-ln', section: 'stationary', name: 'Stationary point with ln', level: 2, make(r) {
  const k = r.int(2, 6), a = k * r.int(1, 9), q = a / k, df = x => k - a / x; ok(x => k * x - a * Math.log(x), df, [1, 2], 'sl'); must(near(df(q), 0), 'root');
  const y = q === 1 ? `${a}` : `${a}-${a}\\ln${q}`;
  return { q: `Find the exact coordinates of the stationary point of $y=${k}x-${a}\\ln x$ and determine its nature.`, a: `Minimum at $\\left(${q},\\ ${y}\\right)$`,
    steps: [m(`${Y}=${k}-\\dfrac{${a}}{x}=0`, '$\\ln x$ differentiates to $\\dfrac{1}{x}$.'), m(`x=\\dfrac{${a}}{${k}}=${q},\\quad y=${y}`, q === 1 ? '$\\ln1=0$.' : `Leave $\\ln${q}$ as it is, because the question says exact.`), m(`${Y2}=\\dfrac{${a}}{x^2}>0`, 'A positive number over a square.'), t('So the stationary point is a minimum.', 'Sign, then conclusion.')] };
} },
{ id: 'st-tan', section: 'stationary', name: 'Show that a turning point fits a tan equation', level: 3, make(r) {
  const a = r.int(2, 9), k = r.int(2, 6); ok(x => a * x * Math.cos(k * x), x => a * Math.cos(k * x) - a * k * x * Math.sin(k * x), [0.3], 'stt');
  return { q: `Show that the $x$-coordinates of the stationary points of $y=${a}x\\cos${k}x$ satisfy $${k}x\\tan${k}x=1$.`, a: `$${k}x\\tan${k}x=1$, as required`,
    steps: [m(`${Y}=${a}\\cos${k}x-${a * k}x\\sin${k}x=0`, 'Product rule, then set equal to 0.'), m(`\\cos${k}x-${k}x\\sin${k}x=0`, `Divide by ${a}.`), t(`If $\\cos${k}x$ were 0, then $${k}x\\sin${k}x$ would have to be 0 too. But then $\\sin${k}x=\\pm1$ and $x\\ne0$, so $\\cos${k}x\\ne0$.`, 'Give the reason before you divide.'), m(`\\dfrac{\\cos${k}x}{\\cos${k}x}-\\dfrac{${k}x\\sin${k}x}{\\cos${k}x}=0`, 'Show every term being divided.'), m(`1-${k}x\\tan${k}x=0\\ \\Rightarrow\\ ${k}x\\tan${k}x=1`, 'This is the printed equation.')] };
} },
{ id: 'normal-root', section: 'lines', name: 'Tangent to a root curve', level: 2, make(r) {
  const s = r.int(2, 6), a = 2 * r.int(1, 4), x0 = r.int(1, 5), b = s * s - a * x0, u = b ? lin(a, b) : `${a}x`; must(near(slope(x => Math.sqrt(a * x + b), x0), a / 2 / s, 1e-5), 'nr');
  return { q: `Find the equation of the tangent to $y=\\sqrt{${u}}$ at the point where $x=${x0}$. Give your answer in the form $ax+by+c=0$, where $a$, $b$ and $c$ are integers.`, a: `$${lineABC(a / 2, s, x0, s)}$`,
    steps: [m(`${Y}=\\tfrac12(${u})^{-\\frac12}\\times${a}`, 'Chain rule.'), m(`x=${x0}:\\quad y=${s},\\quad${Y}=\\dfrac{${a / 2}}{${s}}`, `$${u}=${s * s}$, so its root is ${s}.`), m(`y-${s}=${fr(a / 2, s)}(x-${x0})`, 'Line through the point.'), m(lineABC(a / 2, s, x0, s), 'Clear the fraction and collect the terms.')] };
} },
{ id: 'second-eq', section: 'second', name: 'Second derivatives in an equation', level: 3, make(r) {
  const a = r.nz(-5, 5), b = a + r.pick([1, 2, 3, -1, -2]), B = b === 0 ? a + 4 : b, p = r.int(2, 6), P = -(a + B), Q = a * B;
  const y = x => p * Math.exp(a * x) + Math.exp(B * x), d1 = x => p * a * Math.exp(a * x) + B * Math.exp(B * x), d2 = x => p * a * a * Math.exp(a * x) + B * B * Math.exp(B * x);
  must(near(slope(y, 0.2), d1(0.2), 1e-4) && Math.abs(d2(0.3) + P * d1(0.3) + Q * y(0.3)) < 1e-6 * (1 + d2(0.3)), 'se');
  const eq = sum([[1, Y2], [P, Y], [Q, 'y']]);
  return { q: `Given that $y=${sum([[p, ex(a)], [1, ex(B)]])}$, show that $${eq}=0$.`, a: `Shown: $${eq}=0$`,
    steps: [m(`${Y}=${sum([[p * a, ex(a)], [B, ex(B)]])}`, 'Differentiate once.'), m(`${Y2}=${sum([[p * a * a, ex(a)], [B * B, ex(B)]])}`, 'Differentiate again.'), m(`${ex(a)}:\\quad${sum([[p * a * a, ''], [P * p * a, ''], [Q * p, '']]).replace(/^0$/, '0')}=0`, `Collect the $${ex(a)}$ terms after substituting.`), m(`${ex(B)}:\\quad${sum([[B * B, ''], [P * B, ''], [Q, '']])}=0`, `Collect the $${ex(B)}$ terms. Both total 0, so the left side is 0.`)] };
} },
{ id: 'rates-ball', section: 'rates', name: 'Connect two rates of change', level: 2, make(r) {
  const c = r.int(2, 40), R = r.int(2, 9), circ = r.pick([true, false]), d = circ ? 2 * R : 4 * R * R, v = c / (d * Math.PI); must(near(slope(x => circ ? Math.PI * x * x : 4 / 3 * Math.PI * x ** 3, R), d * Math.PI, 1e-5), 'rb');
  const L = circ ? 'A' : 'V', s = v.toPrecision(3), un = circ ? 'cm²' : 'cm³';
  return { q: circ ? `A circle on a computer screen grows so that its area increases at ${c} cm² per second. Find the rate at which its radius is increasing when the radius is ${R} cm.` : `A sphere grows so that its volume increases at ${c} cm³ per second. Find the rate at which its radius is increasing when the radius is ${R} cm. (A sphere has volume $\\frac43\\pi r^3$.)`, a: `$${s}$ cm per second (3 s.f.)`,
    steps: [m(`\\dfrac{\\mathrm{d}${L}}{\\mathrm{d}r}=${circ ? '2\\pi r' : '4\\pi r^2'}=${d}\\pi`, `Differentiate the formula that links $${L}$ and $r$.`), m(`\\dfrac{\\mathrm{d}${L}}{\\mathrm{d}t}=\\dfrac{\\mathrm{d}${L}}{\\mathrm{d}r}\\times\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}\\ \\Rightarrow\\ ${c}=${d}\\pi\\times\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}`, `The given rate, in ${un} per second, is $\\dfrac{\\mathrm{d}${L}}{\\mathrm{d}t}$.`), m(`\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}=\\dfrac{${c}}{${d}\\pi}=${s}`, 'Divide.')] };
} },
{ id: 'rates-time', section: 'rates', name: 'Divide two rates of time', level: 3, make(r) {
  const a = r.int(5, 20), b = r.int(2, 6), k = r.pick([2, 3, 4]), c = r.int(1, 9), T = r.int(1, 5), P = x => a + b * Math.sin(k * x), Q = x => c + x ** 2;
  const v = b * k * Math.cos(k * T) / (2 * T); must(near(slope(P, T) / slope(Q, T), v, 1e-4), 'rt'); const s = v.toPrecision(3);
  return { q: `At time $t$, $P=${a}+${b === 1 ? '' : b}\\sin${k}t$ and $Q=${c}+t^2$, where the angle is in radians. Find $\\dfrac{\\mathrm{d}P}{\\mathrm{d}Q}$ when $t=${T}$.`, a: `$${s}$ (3 s.f.)`,
    steps: [m(`\\dfrac{\\mathrm{d}P}{\\mathrm{d}t}=${b * k}\\cos${k}t,\\quad\\dfrac{\\mathrm{d}Q}{\\mathrm{d}t}=2t`, 'Differentiate each with respect to $t$.'), m(`\\dfrac{\\mathrm{d}P}{\\mathrm{d}Q}=\\dfrac{${b * k}\\cos${k}t}{2t}`, 'Divide, with the rate for $P$ on top.'), m(`t=${T}:\\quad\\dfrac{${b * k}\\cos${k * T}}{${2 * T}}=${s}`, 'Radian mode.')] };
} },
];
