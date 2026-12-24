// Fresh-number practice for "Exponentials and logs". Every answer is computed and tested inside make().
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
const E = '\\mathrm{e}';
const cut = (v, n) => { const s = Math.abs(v).toFixed(n + 4); return (v < 0 ? '-' : '') + s.slice(0, s.length - 4) + '\\ldots'; };

module.exports = [
{ id: 'read-graph', section: 'graph', name: 'Read the intercept and asymptote of an exponential graph', level: 1, make(r) {
  const A = r.int(2, 7), b = r.pick([2, 3, 5, 0.5, 0.2, 0.8]), c = r.nz(-9, 9), f = x => A * b ** x + c;
  must(near(f(0), A + c) && near(f(b > 1 ? -60 : 160), c, 1e-6), 'limit');
  const e = `${A}\\times${b}^x${c < 0 ? '-' : '+'}${Math.abs(c)}`;
  return { q: `State where $y=${e}$ crosses the $y$-axis, give the equation of its asymptote, and say whether it rises or falls as $x$ increases.`, a: `$(0,${A + c})$, asymptote $y=${c}$, ${b > 1 ? 'rises' : 'falls'}`,
    steps: [m(`x=0:\\ y=${A}\\times1${c < 0 ? '-' : '+'}${Math.abs(c)}=${A + c}`, `$${b}^0=1$.`), t(`As $x$ becomes a large ${b > 1 ? 'negative' : 'positive'} number, $${b}^x$ gets closer to 0. So $y$ gets closer to $${c}$.`, 'The asymptote is the height the curve approaches.'), t(`The base is ${b > 1 ? 'more' : 'less'} than 1, so the curve ${b > 1 ? 'rises' : 'falls'}.`, `Each step to the right multiplies the exponential part by ${b}.`)] };
} },
{ id: 'grad', section: 'e', name: 'Find a gradient on an exponential curve', level: 1, make(r) {
  const A = r.int(2, 9), k = r.pick([-5, -4, -3, -2, 2, 3, 4, 5]), h = r.int(2, 20);
  const x = Math.log(h / A) / k, d = (A * Math.exp(k * (x + 1e-6)) - A * Math.exp(k * (x - 1e-6))) / 2e-6; must(near(d, k * h, 1e-5), 'gradient');
  return { q: `A curve has equation $y=${A}${E}^{${k}x}$. Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$, the gradient at $x=0$, and the gradient at the point where $y=${h}$.`, a: `$${A * k}${E}^{${k}x}$, then $${A * k}$ and $${k * h}$`,
    steps: [m(`\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=${A}\\times${br(k)}${E}^{${k}x}=${A * k}${E}^{${k}x}`, `Multiply by $${k}$, the number in front of $x$ in the power.`), m(`x=0:\\ ${A * k}${E}^0=${A * k}`, `$${E}^0=1$.`), m(`y=${h}:\\ ${k}\\times${h}=${k * h}`, `The gradient is $${k}$ times the height, so you do not need $x$.`)] };
} },
{ id: 'eval-log', section: 'log', name: 'Work out a logarithm without a calculator', level: 1, make(r) {
  const b = r.pick([2, 3, 4, 5, 10]), n = r.int(2, b === 2 ? 6 : 3), k = r.pick(['pos', 'neg', 'root']); let inside, ans, why;
  if (k === 'pos') { inside = `${b ** n}`; ans = `${n}`; why = `$${b}^{${n}}=${b ** n}$.`; must(near(Math.log(b ** n) / Math.log(b), n), 'log'); }
  else if (k === 'neg') { inside = `\\dfrac{1}{${b ** n}}`; ans = `-${n}`; why = `$${b}^{${n}}=${b ** n}$, and a negative power means one over.`; must(near(Math.log(1 / b ** n) / Math.log(b), -n), 'log'); }
  else { inside = `${b}\\sqrt{${b}}`; ans = '\\dfrac32'; why = `$${b}\\sqrt{${b}}=${b}^1\\times${b}^{1/2}$, and powers add.`; must(near(Math.log(b * Math.sqrt(b)) / Math.log(b), 1.5), 'log'); }
  return { q: `Find the value of $\\log_{${b}}\\left(${inside}\\right)$.`, a: `$${ans}$`, steps: [t(`Ask: what power of ${b} gives $${inside}$?`, 'That is the definition of a logarithm.'), m(`${b}^{${ans}}=${inside}\\ \\Rightarrow\\ \\log_{${b}}\\left(${inside}\\right)=${ans}`, why)] };
} },
{ id: 'log-def', section: 'log', name: 'Solve an equation with one log', level: 1, make(r) {
  const b = r.pick([2, 3, 5]), n = r.int(2, b === 2 ? 5 : 3), a = r.int(2, 6), c = r.nz(-9, 9), N = b ** n - c; must(near(Math.log(a * N / a + c) / Math.log(b), n), 'root');
  return { q: `Solve $\\log_{${b}}(${sum([[a, 'x'], [c, '']])})=${n}$.`, a: `$x=${fr(N, a)}$`, steps: [m(`${sum([[a, 'x'], [c, '']])}=${b}^{${n}}=${b ** n}`, 'Use the definition to remove the log.'), m(`${a}x=${N}`, `${c > 0 ? 'Subtract' : 'Add'} ${Math.abs(c)}.`), m(`x=${fr(N, a)}`, `Divide by ${a}. The inside of the log is ${b ** n}, which is positive, so this is allowed.`)] };
} },
{ id: 'ln-graph', section: 'ln', name: 'Asymptote and axis crossings of a log graph', level: 2, make(r) {
  const a = r.int(2, 5), b = r.int(2, 9); must(near(Math.log(a * ((1 - b) / a) + b), 0), 'root');
  return { q: `For $y=\\ln(${a}x+${b})$, find the equation of the asymptote and the exact points where the curve meets the axes.`, a: `$x=${fr(-b, a)}$. It meets the axes at $\\left(${fr(1 - b, a)},0\\right)$ and $(0,\\ln${b})$.`,
    steps: [m(`${a}x+${b}=0\\ \\Rightarrow\\ x=${fr(-b, a)}`, 'The asymptote is where the inside of the log becomes 0.'), m(`y=0:\\ ${a}x+${b}=1\\ \\Rightarrow\\ x=${fr(1 - b, a)}`, '$\\ln1=0$, so the inside is 1 on the $x$-axis.'), m(`x=0:\\ y=\\ln${b}`, 'Put $x=0$ for the $y$-axis and leave it exact.')] };
} },
{ id: 'single-log', section: 'laws', name: 'Write as a single logarithm', level: 2, make(r) {
  const b = r.pick([2, 3, 5, 10]), p = r.int(2, 4), q = r.int(2, 4), k = r.int(1, 2), s = r.pick([1, -1]), K = b ** k;
  const lg = v => Math.log(v) / Math.log(b), x = 1.7, y = 2.3; must(near(p * lg(x) - q * lg(y) + s * k, lg(s > 0 ? K * x ** p / y ** q : x ** p / (K * y ** q))), 'laws');
  const L = `\\log_{${b}}`, ans = s > 0 ? `\\dfrac{${K}x^{${p}}}{y^{${q}}}` : `\\dfrac{x^{${p}}}{${K}y^{${q}}}`;
  return { q: `Write $${p}${L}x-${q}${L}y${s > 0 ? '+' : '-'}${k}$ as a single logarithm.`, a: `$${L}\\left(${ans}\\right)$`, steps: [m(`${L}x^{${p}}-${L}y^{${q}}${s > 0 ? '+' : '-'}${k}`, 'Power law first, to clear the numbers in front.'), m(`${k}=${L}${K}`, `Because $${b}^{${k}}=${K}$. Now every term is a log.`), m(`${L}\\left(${ans}\\right)`, 'Added terms go on top and subtracted terms go underneath.')] };
} },
{ id: 'multiple-ln', section: 'laws', name: 'Simplify logs to a multiple of one log', level: 2, make(r) {
  const b = r.pick([2, 3, 5]), p = r.int(2, 4), q = r.int(2, 4), a = r.int(2, 4), c = r.int(1, 3), tot = a * p - c * q; 
  if (tot === 0 || tot === 1) return this.make(r);
  must(near(a * Math.log(b ** p) - c * Math.log(b ** q), tot * Math.log(b)), 'multiple');
  return { q: `Write $${sum([[a, `\\ln${b ** p}`], [-c, `\\ln${b ** q}`]])}$ in the form $k\\ln${b}$.`, a: `$${sum([[tot, `\\ln${b}`]])}$`, steps: [m(`\\ln${b ** p}=\\ln${b}^{${p}}=${p}\\ln${b},\\qquad\\ln${b ** q}=${q}\\ln${b}`, `Both insides are powers of ${b}. Use the power law.`), m(`${a}\\times${p}\\ln${b}-${c === 1 ? '' : c + '\\times'}${q}\\ln${b}=${sum([[tot, `\\ln${b}`]])}`, `$\\ln${b}$ is a number, so collect like terms.`)] };
} },
{ id: 'log-quadratic', section: 'logeq', name: 'Solve a log equation and reject a root', level: 3, make(r) {
  const b = r.pick([2, 3]), n = r.int(2, 4), K = b ** n, P = []; for (let u = 1; u < K; u++) if (K % u === 0 && K / u > u) P.push([K / u, u]);
  const [p, q] = r.pick(P), d = p - q, s = r.int(0, 6), c1 = -s, c2 = d - s, root = p + s - d, bad = -q + s - d; // x+c2=p, x+c1=q
  must(root + c1 === q && root + c2 === p && (bad + c1) * (bad + c2) === K && bad + c1 < 0, 'roots');
  const L = `\\log_{${b}}`, f = c => (c ? `(${sum([[1, 'x'], [c, '']])})` : 'x'), B = -(c1 + c2), C = c1 * c2 - K, u = v => (v === 0 ? 'x' : `(${sum([[1, 'x'], [-v, '']])})`);
  return { q: `Solve $${L}${f(c1)}+${L}${f(c2)}=${n}$.`, a: `$x=${root}$`, steps: [m(`${L}\\left(${f(c1)}${f(c2)}\\right)=${n}`, 'Adding logs multiplies the insides.'), m(`${f(c1)}${f(c2)}=${b}^{${n}}=${K}`, 'Use the definition to remove the log.'), m(`${sum([[1, 'x^2'], [-B, 'x'], [C, '']])}=0`, 'Expand and collect on one side.'), m(`${u(root)}${u(bad)}=0\\ \\Rightarrow\\ x=${root}\\ \\text{ or }\\ x=${bad}`, 'Factorise.'), t(`$x=${bad}$ gives $${L}(${bad + c1})$, the log of a negative number, which does not exist. So $x=${root}$ only.`, 'Test both roots in the original equation.')] };
} },
{ id: 'remove-ln', section: 'logeq', name: 'Remove logs to make y the subject', level: 2, make(r) {
  const p = r.int(2, 4), A = r.int(2, 9), a = r.nz(-6, 6), q = r.pick([true, false]), x = 9.5;
  if (q) { const k = r.pick([-3, -2, 2, 3]); must(near(Math.log(A * Math.exp(k * x) - 0), k * x + Math.log(A)), 'exp');
    const s = sum([[1, 'y'], [-a, '']]); return { q: `Given that $\\ln(${s})=${k}x+\\ln${A}$, express $y$ in terms of $x$ without logs.`, a: `$y=${A}${E}^{${k}x}${a < 0 ? '-' : '+'}${Math.abs(a)}$`, steps: [m(`${s}=${E}^{${k}x+\\ln${A}}`, `Undo $\\ln$: raise $${E}$ to the whole of each side.`), m(`${s}=${E}^{${k}x}\\times${E}^{\\ln${A}}=${A}${E}^{${k}x}`, `Adding powers is multiplying, and $${E}^{\\ln${A}}=${A}$.`), m(`y=${A}${E}^{${k}x}${a < 0 ? '-' : '+'}${Math.abs(a)}`, `${a > 0 ? 'Add' : 'Subtract'} ${Math.abs(a)}.`)] }; }
  must(near(Math.log(A * (x - a) ** p), p * Math.log(x - a) + Math.log(A)), 'power'); const s = `(${sum([[1, 'x'], [-a, '']])})`;
  return { q: `Given that $\\ln y=${p}\\ln${s}+\\ln${A}$, express $y$ in terms of $x$ without logs.`, a: `$y=${A}${s}^{${p}}$`, steps: [m(`\\ln y=\\ln${s}^{${p}}+\\ln${A}`, 'Power law.'), m(`\\ln y=\\ln\\left(${A}${s}^{${p}}\\right)`, 'Product law.'), m(`y=${A}${s}^{${p}}`, 'Equal logs have equal insides.')] };
} },
{ id: 'isolate', section: 'expeq', name: 'Isolate an exponential and solve', level: 1, make(r) {
  const A = r.int(2, 6), k = r.int(2, 5), c = r.int(1, 9), R0 = r.pick([3, 5, 7, 11, 13]), x = Math.log(R0) / k; must(near(A * Math.exp(k * x) + c, A * R0 + c), 'root');
  return { q: `Solve $${A}${E}^{${k}x}+${c}=${A * R0 + c}$, giving an exact answer.`, a: `$x=\\dfrac{1}{${k}}\\ln${R0}$`, steps: [m(`${A}${E}^{${k}x}=${A * R0}`, `Subtract ${c}. Do not take logs yet.`), m(`${E}^{${k}x}=${R0}`, `Divide by ${A}. The exponential is alone.`), m(`${k}x=\\ln${R0}`, `$\\ln$ undoes $${E}$.`), m(`x=\\dfrac{1}{${k}}\\ln${R0}`, `Divide by ${k}. About ${sf(x)}.`)] };
} },
{ id: 'two-bases', section: 'expeq', name: 'Solve with different bases on each side', level: 2, make(r) {
  let a, b, p, q, c, D, x; do { [a, b] = r.pick([[2, 3], [3, 5], [5, 2], [7, 2], [3, 7], [2, 5], [5, 3], [7, 3]]); p = r.int(1, 3); q = r.int(1, 3); c = r.nz(-4, 4); D = q * Math.log(b) - p * Math.log(a); x = c * Math.log(a) / D; } while (Math.abs(D) < 0.3 || !safe(x));
  must(near(a ** (p * x + c), b ** (q * x), 1e-6), 'root'); const P = sum([[p, 'x'], [c, '']]), Q = sum([[q, 'x']]), la = `\\ln${a}`, lb = `\\ln${b}`;
  return { q: `Solve $${a}^{${P}}=${b}^{${Q}}$, giving your answer to 3 significant figures.`, a: `$x=${sf(x)}$`, steps: [m(`(${P})${la}=${q === 1 ? 'x' : Q}${lb}`, 'Take $\\ln$ of both sides and bring the powers down. Keep the bracket.'), m(`${sum([[p, 'x' + la], [c, la]])}=${sum([[q, 'x' + lb]])}`, 'Expand.'), m(`${sum([[c, la]])}=x\\left(${sum([[q, lb], [-p, la]])}\\right)`, 'Collect the $x$ terms and take out $x$.'), m(`x=\\dfrac{${sum([[c, la]])}}{${sum([[q, lb], [-p, la]])}}=${sf(x)}`, 'Divide, and round only now.')] };
} },
{ id: 'inequality', section: 'expeq', name: 'Find the first whole number that works', level: 2, make(r) {
  let b, k, v, n; do { b = r.pick([0.7, 0.75, 0.8, 0.85, 0.9, 0.95]); k = r.pick([0.1, 0.05, 0.02, 0.01, 0.2]); v = Math.log(k) / Math.log(b); n = Math.ceil(v); } while (Math.abs(v - Math.round(v)) < 0.02);
  must(b ** n < k && b ** (n - 1) > k, 'first');
  return { q: `Find the smallest whole number $n$ for which $${b}^n<${k}$.`, a: `$n=${n}$`, steps: [m(`n\\ln${b}<\\ln${k}`, 'Take $\\ln$ of both sides. It keeps the order.'), m(`n>\\dfrac{\\ln${k}}{\\ln${b}}=${cut(v, 2)}`, `$\\ln${b}$ is negative, so dividing by it turns the sign round.`), m(`n=${n}`, 'The first whole number above that value.')] };
} },
{ id: 'hidden-quad', section: 'hidden', name: 'Solve a hidden quadratic', level: 2, make(r) {
  const e = r.pick([true, false]);
  if (e) { const p = r.int(2, 9), q = r.int(1, 9); if (p === q) return this.make(r); const f = u => u * u - (p - q) * u - p * q; must(f(p) === 0 && f(-q) === 0, 'roots');
    return { q: `Solve $${sum([[1, `${E}^{2x}`], [q - p, `${E}^x`], [-p * q, '']])}=0$, giving a reason for any root you reject.`, a: `$x=\\ln${p}$`, steps: [m(`${sum([[1, `(${E}^x)^2`], [q - p, `${E}^x`], [-p * q, '']])}=0`, `$${E}^{2x}=(${E}^x)^2$.`), m(`(${E}^x-${p})(${E}^x+${q})=0`, 'Factorise as a quadratic.'), m(`${E}^x=${p}\\ \\Rightarrow\\ x=\\ln${p}`, `$\\ln$ undoes $${E}$.`), t(`$${E}^x=-${q}$ has no solutions, because $${E}^x>0$ for every real $x$.`, 'Give this reason in words.')] }; }
  const b = r.pick([2, 3]), i = r.int(0, 2), j = r.int(i + 1, i + 2), P = b ** i, Q = b ** j, k = 1; must((b ** (2 * i + k)) - b * (P + Q) * P + b * P * Q === 0 && b ** (2 * j + k) - b * (P + Q) * Q + b * P * Q === 0, 'roots');
  return { q: `Solve $${b}^{2x+1}-${b * (P + Q)}\\times${b}^x+${b * P * Q}=0$.`, a: `$x=${i}$ or $x=${j}$`, steps: [m(`${b}(${b}^x)^2-${b * (P + Q)}(${b}^x)+${b * P * Q}=0`, `$${b}^{2x+1}=${b}\\times(${b}^x)^2$.`), m(`u^2-${P + Q}u+${P * Q}=0,\\quad u=${b}^x`, `Divide by ${b}.`), m(`(u-${P})(u-${Q})=0`, 'Factorise.'), m(`${b}^x=${P}\\ \\text{ or }\\ ${b}^x=${Q}`, 'Go back to $x$.'), m(`x=${i}\\ \\text{ or }\\ x=${j}`, `Write each as a power of ${b}. ${i === 0 ? `$${b}^0=1$.` : ''}`.trim())] };
} },
{ id: 'model-fit', section: 'model', name: 'Find k and use the model', level: 2, make(r) {
  let A, B, t1, C, k, T; do { A = r.int(6, 30) * 10; t1 = r.int(2, 8); B = Math.round(A * r.pick([0.4, 0.5, 0.6, 0.7, 0.8])); C = r.int(1, 4) * 5; k = Math.log(B / A) / t1; T = Math.log(C / A) / k; } while (C >= B || !safe(T) || !safe(k)); must(near(A * Math.exp(k * t1), B) && near(A * Math.exp(k * T), C), 'model');
  return { q: `The amount of a drug in the blood is modelled by $D=A${E}^{kt}$ mg after $t$ hours. It is ${A} mg at $t=0$ and ${B} mg at $t=${t1}$. Find $k$, and the time when ${C} mg is left, each to 3 significant figures.`, a: `$k=${sf(k)}$ and $t=${sf(T)}$ hours`,
    steps: [m(`A=${A}`, `$${E}^0=1$, so $A$ is the starting amount.`), m(`${E}^{${t1}k}=${fr(B, A)}\\ \\Rightarrow\\ k=\\dfrac{1}{${t1}}\\ln${fr(B, A)}=${sf(k)}`, `Put in $t=${t1}$, divide by ${A} and take $\\ln$.`), m(`${E}^{kt}=${fr(C, A)}\\ \\Rightarrow\\ t=\\dfrac{\\ln${fr(C, A)}}{k}`, `Now put $D=${C}$.`), m(`t=${sf(T)}\\text{ hours}`, 'Use the exact $k$, not the rounded one.')] };
} },
{ id: 'growth-year', section: 'model', name: 'Find the year a growing total is passed', level: 2, make(r) {
  let S, p, X, v, y; do { S = r.int(3, 9) * 100; p = r.int(4, 15); X = Math.round(S * (1.5 + r.int(0, 15) / 10) / 100) * 100; v = Math.log(X / S) / Math.log(1 + p / 100); y = r.int(2010, 2024); } while (Math.abs(v - Math.round(v)) < 0.05); const n = Math.ceil(v), b = clean(1 + p / 100); must(S * (1 + p / 100) ** n > X && S * (1 + p / 100) ** (n - 1) < X, 'year');
  return { q: `A charity had ${S} supporters on 1 January ${y}. The number is modelled as growing by ${p}% each year and is counted every 1 January. In which year does the count first pass ${X}?`, a: `${y + n}`, steps: [m(`${S}\\times${b}^t>${X}`, `Growing by ${p}% means multiplying by ${b}.`), m(`${b}^t>${fr(X, S)}`, `Divide by ${S}.`), m(`t>\\dfrac{\\ln${fr(X, S)}}{\\ln${b}}=${cut(v, 2)}`, `$\\ln${b}$ is positive, so the sign stays.`), t(`$t=${n}$, so the year is ${y + n}.`, `Round up to the next count, then add ${n} years to ${y}.`)] };
} },
{ id: 'rate', section: 'rates', name: 'Find a rate of decay with units', level: 2, make(r) {
  let A, c, T, R; do { A = r.int(5, 40) * 10; c = r.int(2, 30) / 100; T = r.int(2, 15); R = A * c * Math.exp(-c * T); } while (!safe(R) || R < 0.5 || near(A * c, 1)); const h = 1e-5, M = x => A * Math.exp(-c * x); must(near((M(T - h) - M(T + h)) / (2 * h), R, 1e-5), 'rate');
  return { q: `The mass of a substance after $t$ minutes is $M=${A}${E}^{-${c}t}$ grams. Find the rate at which the mass is decreasing when $t=${T}$.`, a: `$${sf(R)}$ grams per minute`, steps: [m(`\\dfrac{\\mathrm{d}M}{\\mathrm{d}t}=${A}\\times(-${c})${E}^{-${c}t}=-${clean(A * c)}${E}^{-${c}t}`, `Multiply by $-${c}$, the number in front of $t$.`), m(`-${clean(A * c)}${E}^{-${clean(c * T)}}=-${sf(R)}`, `Put $t=${T}$ into the rate.`), t(`It is decreasing at $${sf(R)}$ grams per minute.`, 'A positive number with the word "decreasing", and the units.')] };
} },
{ id: 'equal-rates', section: 'rates', name: 'Find when two decay rates are equal', level: 3, make(r) {
  let A, B, a, b, T; do { A = r.int(5, 12) * 100; B = r.int(2, 9) * 100; a = r.int(5, 12) / 100; b = r.int(1, 4) / 100; T = Math.log(A * a / (B * b)) / (a - b); } while (T < 1 || !safe(T)); must(near(A * a * Math.exp(-a * T), B * b * Math.exp(-b * T)), 'equal');
  const u = clean(A * a), v = clean(B * b), d = clean(a - b);
  return { q: `Two masses are $P=${A}${E}^{-${a}t}$ and $Q=${B}${E}^{-${b}t}$ grams after $t$ days. Find when they are decreasing at the same rate.`, a: `$t=${sf(T)}$ days`, steps: [m(`\\dfrac{\\mathrm{d}P}{\\mathrm{d}t}=-${u}${E}^{-${a}t},\\qquad\\dfrac{\\mathrm{d}Q}{\\mathrm{d}t}=-${v}${E}^{-${b}t}`, 'A rate means the derivative.'), m(`${u}${E}^{-${a}t}=${v}${E}^{-${b}t}`, 'Set the rates equal. The minus signs cancel.'), m(`\\dfrac{${u}}{${v}}=${E}^{${d}t}`, `Divide the exponentials by subtracting powers: $-${b}-(-${a})=${d}$.`), m(`t=\\dfrac{1}{${d}}\\ln\\dfrac{${u}}{${v}}=${sf(T)}`, `Take $\\ln$ and divide by ${d}.`)] };
} },
{ id: 'level-off', section: 'limits', name: 'Start, limit and time for a model that levels off', level: 2, make(r) {
  let L, S, c, V, T; do { L = r.int(15, 25); S = r.pick([r.int(1, 8), r.int(50, 95)]); c = r.int(2, 12) / 100; V = S < L ? r.int(S + 2, L - 2) : r.int(L + 3, S - 10); T = Math.log((V - L) / (S - L)) / -c; } while (!safe(T)); const g = Math.abs(S - L), up = S < L, sg = up ? '-' : '+'; must(near(L + (S - L) * Math.exp(-c * T), V), 'time');
  return { q: `A drink has temperature $T=${L}${sg}${g}${E}^{-${c}t}$ °C after $t$ minutes. Find its starting temperature, the temperature it approaches, and the time when it is ${V} °C.`, a: `${S} °C, then ${L} °C, and $t=${sf(T)}$ minutes`, steps: [m(`t=0:\\ T=${L}${sg}${g}=${S}`, `$${E}^0=1$.`), t(`As $t$ increases, $${E}^{-${c}t}$ approaches 0, so $T$ ${up ? 'rises' : 'falls'} towards ${L}.`, 'The power becomes a large negative number.'), m(`${g}${E}^{-${c}t}=${Math.abs(V - L)}\\ \\Rightarrow\\ ${E}^{-${c}t}=${fr(Math.abs(V - L), g)}`, 'Isolate the exponential first.'), m(`t=\\dfrac{\\ln${fr(Math.abs(V - L), g)}}{-${c}}=${sf(T)}`, `Take $\\ln$, then divide by $-${c}$.`)] };
} },
{ id: 'line-exp', section: 'linear', name: 'Find k and b from a straight-line graph', level: 2, make(r) {
  let g, c, x1, x2; do { g = r.nz(-20, 30) / 100; c = r.int(60, 250) / 100; x1 = r.int(1, 3); x2 = r.int(5, 9); } while (!safe(10 ** g) || !safe(10 ** c) || c + g * x2 < 0.1); const y1 = clean(c + g * x1), y2 = clean(c + g * x2), b = 10 ** g, k = 10 ** c; must(near(Math.log10(k * b ** x2), +y2) && near(Math.log10(k * b ** x1), +y1), 'line');
  return { q: `The graph of $\\log_{10}y$ against $x$ is a straight line through $(${x1},${y1})$ and $(${x2},${y2})$. Find $k$ and $b$ so that $y=kb^x$.`, a: `$k=${sf(k)}$ and $b=${sf(b)}$`, steps: [m(`\\log_{10}y=x\\log_{10}b+\\log_{10}k`, 'Take logs of $y=kb^x$. The gradient is $\\log_{10}b$ and the intercept is $\\log_{10}k$.'), m(`\\log_{10}b=\\dfrac{${y2}-${y1}}{${x2}-${x1}}=${clean(g)}\\ \\Rightarrow\\ b=10^{${clean(g)}}=${sf(b)}`, 'Find the gradient, then undo the log.'), m(`\\log_{10}k=${y1}-${br(+clean(g))}\\times${x1}=${clean(c)}\\ \\Rightarrow\\ k=10^{${clean(c)}}=${sf(k)}`, 'Use one point to find the intercept, then undo the log.')] };
} },
{ id: 'line-power', section: 'power', name: 'Find a and n from a log-log graph', level: 2, make(r) {
  let n, c, x1, x2; do { n = r.pick([-2, -1.5, -0.5, 0.5, 1.5, 2, 2.5, 3]); c = r.int(20, 180) / 100; x1 = r.pick([0.2, 0.4]); x2 = r.pick([0.8, 1, 1.2]); } while (!safe(10 ** c) || c + n * x2 < 0.05); const y1 = clean(c + n * x1), y2 = clean(c + n * x2), a = 10 ** c; must(near(Math.log10(a * (10 ** x2) ** n), +y2), 'line');
  return { q: `The graph of $\\log_{10}y$ against $\\log_{10}x$ is a straight line through $(${x1},${y1})$ and $(${x2},${y2})$. Find $a$ and $n$ so that $y=ax^n$.`, a: `$a=${sf(a)}$ and $n=${n}$`, steps: [m('\\log_{10}y=n\\log_{10}x+\\log_{10}a', 'Take logs of $y=ax^n$. The gradient is $n$ itself.'), m(`n=\\dfrac{${y2}-${y1}}{${x2}-${x1}}=${n}`, 'Gradient from the two points.'), m(`\\log_{10}a=${y1}-${br(n)}\\times${x1}=${clean(c)}`, 'Use one point to find the intercept.'), m(`a=10^{${clean(c)}}=${sf(a)}`, 'Undo the log.')] };
} },
];
