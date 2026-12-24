// Fresh-number practice for "Differential equations". Every solution is put back into its equation numerically inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, e = 1e-6) => Math.abs(a - b) < e * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[[-1,2],'y'],[4,'']]) -> 3x^2-(1/2)y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const E = '\\mathrm{e}', d = v => `\\,\\mathrm{d}${v}`, Y = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}', D = (a, b) => `\\dfrac{\\mathrm{d}${a}}{\\mathrm{d}${b}}`;
const br = v => (v < 0 ? `(${v})` : `${v}`), pm = v => (v < 0 ? `-${-v}` : `+${v}`);
const quad = (f, a, b, n = 2000) => { let s = f(a) + f(b); const h = (b - a) / n; for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; };
const slope = (F, x, h = 1e-5) => (F(x + h) - F(x - h)) / (2 * h);
const k1 = n => (n === 1 ? '' : n === -1 ? '-' : n);
const T = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}t}';
// checks that F solves dy/dx = rhs(x, y) and passes through (x0, y0)
const solves = (F, rhs, x0, y0, ...xs) => { must(near(F(x0), y0), 'start'); xs.forEach(x => must(near(slope(F, x), rhs(x, F(x)), 1e-4), 'equation')); };
const ex = (k, v = 't') => `${E}^{${k1(k)}${v}}`;

module.exports = [
{ id: 'verify', section: 'meaning', name: 'Check whether a function is a solution', level: 1, make(r) {
  const k = r.pick([2, 3, 4, -1, -2, -3]), b = r.nz(-6, 6), A = r.int(2, 6), good = r.pick([true, false]), q = good ? -k * b : k * b;
  const F = x => A * Math.exp(k * x) + b; must(near(slope(F, 0.4), k * F(0.4) + q, 1e-5) === good, 'verdict');
  return { q: `Is $y=${A}${ex(k, 'x')}${pm(b)}$ a solution of $${Y}=${sum([[k, 'y'], [q, '']])}$?`, a: good ? 'Yes. The two sides are equal for every $x$.' : 'No. The two sides are different.',
    steps: [m(`${Y}=${k * A}${ex(k, 'x')}`, 'Left side: differentiate.'), m(`${k1(k)}\\left(${A}${ex(k, 'x')}${pm(b)}\\right)${pm(q)}=${sum([[k * A, ex(k, 'x')], [k * b + q, '']])}`, 'Right side: put in the formula for $y$ and expand.'), t(good ? 'The sides match, so it is a solution.' : `The right side has an extra $${k * b + q}$, so it is not a solution.`, 'It must be true for every $x$.')] };
} },
{ id: 'direct', section: 'direct', name: 'Integrate a rate directly', level: 1, make(r) {
  const a = r.pick([2, 3, 4]), n = r.pick([2, 3]), s = r.int(1, 6), k = a * (n - 1) * s, y0 = r.int(1, 20), c = y0 + s; solves(x => c - s / (a * x + 1) ** (n - 1), x => k / (a * x + 1) ** n, 0, y0, 0.5, 2);
  const B = n === 2 ? `${a}t+1` : `(${a}t+1)^2`;
  return { q: `Solve $${T}=\\dfrac{${k}}{(${a}t+1)^${n}}$, given that $y=${y0}$ when $t=0$.`, a: `$y=${c}-\\dfrac{${s}}{${B}}$`,
    steps: [t('There is no $y$ on the right, so integrate with respect to $t$.', 'You need to separate only when $y$ is there too.'), m(`y=-\\dfrac{${s}}{${B}}+c`, `Divide ${k} by the new power, $-${n - 1}$, and by the gradient, ${a}.`), m(`${y0}=-${s}+c\\ \\Rightarrow\\ c=${c}`, 'Put in $t=0$. The bracket is 1.'), m(`y=${c}-\\dfrac{${s}}{${B}}`, 'Write the full answer.')] };
} },
{ id: 'sep-reciprocal', section: 'separate', name: 'Separate, then turn a fraction over', level: 2, make(r) {
  const k = r.int(1, 6), p = r.int(1, 6), P = red(2, k * p), q = r.pick([1, 2]); // dy/dx = -k x^{q-1} y^2, y(0)=p : 1/y = k x^q/q + 1/p
  const X = q === 1 ? 'x' : 'x^2', K = q * k, F = x => p / (1 + k * p * x ** q); solves(F, (x, y) => -K * x ** (q - 1) * y * y, 0, p, 0.5, 1.5);
  const den = sum([[1, ''], [k * p, X]]);
  return { q: `Solve $${Y}=-${k1(K)}${q === 2 ? 'x' : ''}y^2$, given that $y=${p}$ when $x=0$. Give $y$ in terms of $x$.`, a: `$y=\\dfrac{${p}}{${den}}$`,
    steps: [m(`\\int y^{-2}${d('y')}=\\int -${q === 2 ? k1(K) + 'x' : K}${d('x')}`, 'Divide both sides by $y^2$.'), m(`-\\dfrac1y=-${k1(k)}${X}+c`, 'Integrate both sides.'), m(`c=-${fr(1, p)}\\ \\Rightarrow\\ \\dfrac1y=${k1(k)}${X}+${fr(1, p)}`, `Use $x=0$, $y=${p}$, then multiply by $-1$.`), ...(p > 1 ? [m(`\\dfrac1y=\\dfrac{${sum([[k * p, X], [1, '']])}}{${p}}`, 'Make one fraction before you turn it over.')] : []), m(`y=\\dfrac{${p}}{${den}}`, 'Turn both sides over.')] };
} },
{ id: 'sep-root', section: 'separate', name: 'Separate a square root', level: 2, make(r) {
  const s = r.int(1, 7), k = r.int(1, 5), F = x => (k * x * x + s) ** 2; solves(F, (x, y) => 4 * k * x * Math.sqrt(y), 0, s * s, 0.5, 1.5);
  return { q: `Solve $${Y}=${4 * k}x\\sqrt y$, given that $y=${s * s}$ when $x=0$. Give $y$ in terms of $x$.`, a: `$y=(${sum([[k, 'x^2'], [s, '']])})^2$`,
    steps: [m(`\\int y^{-\\frac12}${d('y')}=\\int ${4 * k}x${d('x')}`, 'Divide both sides by $\\sqrt y$.'), m(`2\\sqrt y=${2 * k}x^2+c`, 'Integrate. Dividing by $\\frac12$ gives the 2.'), m(`c=2\\times${s}=${2 * s}`, `Put in $x=0$, $y=${s * s}$.`), m(`\\sqrt y=${sum([[k, 'x^2'], [s, '']])}`, 'Divide every term by 2, including $c$.'), m(`y=(${sum([[k, 'x^2'], [s, '']])})^2`, 'Square the whole of each side.')] };
} },
{ id: 'sep-sign', section: 'separate', name: 'Choose the sign of a square root', level: 2, make(r) {
  const a = r.nz(-4, 4), s = r.pick([1, -1]), p = r.int(5, 9), g = r.int(1, 4), F = x => s * Math.sqrt(g * x * x + 2 * a * x + p * p); solves(F, (x, y) => (g * x + a) / y, 0, s * p, 0.4, 0.9);
  const R = sum([[g, 'x^2'], [2 * a, 'x'], [p * p, '']]);
  return { q: `Solve $y${Y}=${sum([[g, 'x'], [a, '']])}$, given that $y=${s * p}$ when $x=0$. Give $y$ in terms of $x$.`, a: `$y=${s < 0 ? '-' : ''}\\sqrt{${R}}$`,
    steps: [m(`\\tfrac12y^2=${sum([[[g, 2], 'x^2'], [a, 'x']])}+c`, 'The variables are already separate, so integrate each side.'), m(`c=${fr(p * p, 2)}`, `Put in $x=0$, $y=${s * p}$.`), m(`y^2=${R}`, 'Multiply every term by 2.'), m(`y=${s < 0 ? '-' : ''}\\sqrt{${R}}`, `$y$ is ${s < 0 ? 'negative' : 'positive'} at the start, so take the ${s < 0 ? 'negative' : 'positive'} root.`)] };
} },
{ id: 'exponential', section: 'logs', name: 'Rate proportional to amount', level: 1, make(r) {
  const k = r.pick([2, 3, 4, 5, -1, -2, -3, -4]), A = r.int(2, 20); solves(x => A * Math.exp(k * x), (x, y) => k * y, 0, A, 0.3, 0.6);
  return { q: `Solve $${T}=${k1(k)}y$, given that $y=${A}$ when $t=0$.`, a: `$y=${A}${ex(k)}$`,
    steps: [m(`\\int\\dfrac{1}{y}${d('y')}=\\int ${k}${d('t')}`, 'Divide both sides by $y$.'), m(`\\ln y=${k1(k)}t+c`, '$y$ starts positive and stays positive.'), m(`c=\\ln ${A}`, 'Put in $t=0$.'), m(`y=${E}^{${k1(k)}t+\\ln ${A}}=${A}${ex(k)}`, 'A sum in the power becomes a product.')] };
} },
{ id: 'log-both', section: 'logs', name: 'A log on each side', level: 2, make(r) {
  const n = r.pick([2, 3]), a = r.int(1, 4), A = r.int(1, 5), y0 = A * a ** n; solves(x => A * (x + a) ** n, (x, y) => n * y / (x + a), 0, y0, 0.5, 1.5);
  return { q: `Solve $${Y}=\\dfrac{${n}y}{x+${a}}$ for $x>-${a}$, given that $y=${y0}$ when $x=0$.`, a: `$y=${k1(A)}(x+${a})^${n}$`,
    steps: [m(`\\int\\dfrac{1}{y}${d('y')}=\\int\\dfrac{${n}}{x+${a}}${d('x')}`, 'Separate the variables.'), m(`\\ln y=${n}\\ln(x+${a})+\\ln A`, 'Both sides give logs, so write the constant as a log too.'), m(`y=A(x+${a})^${n}`, 'Move the number up as a power, then combine the logs.'), m(`${y0}=${a ** n === 1 ? '' : a ** n}A\\ \\Rightarrow\\ A=${A}`, 'Put in the known values.')] };
} },
{ id: 'towards', section: 'logs', name: 'Approach a fixed value', level: 3, make(r) {
  const k = r.int(2, 5), L = r.int(2, 9), g = r.pick([1, -1]) * r.int(1, 8), y0 = L + g; solves(t => L + g * Math.exp(-k * t), (t, y) => k * L - k * y, 0, y0, 0.2, 0.7);
  const B = g > 0 ? `y-${L}` : `${L}-y`, G = Math.abs(g);
  return { q: `Solve $${T}=${k * L}-${k}y$, given that $y=${y0}$ when $t=0$.`, a: `$y=${L}${g > 0 ? '+' : '-'}${k1(G)}${ex(-k)}$`,
    steps: [m(`${T}=-${k}(y-${L})`, 'Factorise, so that $y$ has a 1 in front.'), m(`\\int\\dfrac{1}{y-${L}}${d('y')}=\\int-${k}${d('t')}\\ \\Rightarrow\\ \\ln|y-${L}|=-${k}t+c`, 'Separate and integrate.'), t(`$y$ starts ${g > 0 ? 'above' : 'below'} ${L} and never reaches it, so $|y-${L}|=${B}$.`, `At $y=${L}$ the rate is 0, so $y$ cannot cross it.`), m(`${B}=${k1(G)}${ex(-k)}`, `At $t=0$ the left side is ${G}.`), m(`y=${L}${g > 0 ? '+' : '-'}${k1(G)}${ex(-k)}`, 'Make $y$ the subject last.')] };
} },
{ id: 'partial', section: 'harder', name: 'Separate with partial fractions', level: 3, make(r) {
  const p = r.int(1, 4), q = r.int(0, 4), s = p + q, x0 = p + r.int(1, 2), A = r.int(1, 3) * (x0 + q), y0 = A * (x0 - p) / (x0 + q); solves(x => A * (x - p) / (x + q), (x, y) => s * y / ((x - p) * (x + q)), x0, y0, x0 + 0.5, x0 + 2);
  const Q = q ? `(x+${q})` : 'x', q1 = q ? `x+${q}` : 'x';
  return { q: `Solve $${q ? '' : 'x'}(x-${p})${q ? Q : ''}${Y}=${k1(s)}y$ for $x>${p}$, given that $y=${y0}$ when $x=${x0}$.`, a: `$y=\\dfrac{${A}(x-${p})}{${q1}}$`,
    steps: [m(`\\int\\dfrac{1}{y}${d('y')}=\\int\\dfrac{${s}}{(x-${p})${Q}}${d('x')}`, 'Separate the variables.'), m(`\\dfrac{${s}}{(x-${p})${Q}}=\\dfrac{1}{x-${p}}-\\dfrac{1}{${q1}}`, 'The bottom is a product, so use partial fractions.'), m(`\\ln y=\\ln(x-${p})-\\ln ${q ? Q : 'x'}+\\ln A`, 'Integrate. Everything here is positive.'), m(`y=\\dfrac{A(x-${p})}{${q1}}`, 'Combine the logs.'), m(`${y0}=\\dfrac{${x0 - p === 1 ? '' : x0 - p}A}{${x0 + q}}\\ \\Rightarrow\\ A=${A}`, 'Put in the known values.')] };
} },
{ id: 'logistic', section: 'harder', name: 'Growth with a limit', level: 3, make(r) {
  const P0 = r.int(1, 4), n = r.int(2, 5), M = P0 * (n + 1), k = r.pick([1, 2, 3, 4]), C = k * M; solves(t => M / (1 + n * Math.exp(-t / k)), (t, P) => P * (M - P) / C, 0, P0, 0.5, 3);
  const e = k === 1 ? 't' : `\\frac t{${k}}`;
  return { q: `Solve $${D('P', 't')}=\\dfrac{P(${M}-P)}{${C}}$, given that $P=${P0}$ when $t=0$. Give your answer in the form $P=\\dfrac{a}{1+b${E}^{-${e}}}$.`, a: `$P=\\dfrac{${M}}{1+${n}${E}^{-${e}}}$`,
    steps: [m(`\\dfrac{${C}}{P(${M}-P)}=${k === 1 ? '\\dfrac{1}{P}' : `\\dfrac{${k}}{P}`}+\\dfrac{${k}}{${M}-P}`, 'Separate, then use partial fractions on the $P$ side.'), m(`${k1(k)}\\ln P-${k1(k)}\\ln(${M}-P)=t+c`, `The gradient of $${M}-P$ is $-1$, which gives the minus sign.`), m(`\\ln\\dfrac{P}{${M}-P}=${e}+\\ln\\dfrac{1}{${n}}`, `${k > 1 ? `Divide by ${k}. ` : ''}At $t=0$ the left side is $\\ln\\frac{${P0}}{${M - P0}}$.`), m(`${n}P=(${M}-P)${E}^{${e}}`, 'Undo the log and clear the fractions.'), m(`P=\\dfrac{${M}${E}^{${e}}}{${n}+${E}^{${e}}}=\\dfrac{${M}}{1+${n}${E}^{-${e}}}`, `Collect the $P$ terms. Then divide top and bottom by $${E}^{${e}}$.`)] };
} },
{ id: 'words', section: 'build', name: 'Turn words into an equation', level: 1, make(r) {
  const [v, name] = r.pick([['N', 'number of cells'], ['M', 'mass in grams'], ['h', 'depth in cm'], ['P', 'population in thousands']]), up = r.pick([true, false]), [ty, words, f, g, val] = r.pick([[1, `$${v}$`, x => x, `${v}`, r.pick([4, 5, 10, 20])], [2, `the square of $${v}$`, x => x * x, `${v}^2`, r.pick([2, 5, 10])], [3, `the square root of $${v}$`, Math.sqrt, `\\sqrt{${v}}`, r.pick([4, 9, 16, 25])], [4, `$${v}$`, x => 1 / x, '', r.pick([2, 4, 5, 10])]]);
  const k = r.pick([2, 3, 4, 5, 6]), rate = +(k * f(val)).toFixed(6); must(near(k * f(val), rate), 'rate'); const s = up ? '' : '-', rhs = K => ty === 4 ? `${s}\\dfrac{${K}}{${v}}` : `${s}${K}${g}`;
  return { q: `The ${name} is $${v}$ at time $t$. It ${up ? 'increases' : 'decreases'} at a rate ${ty === 4 ? 'inversely ' : ''}proportional to ${words}. When $${v}=${val}$ the rate of ${up ? 'increase' : 'decrease'} is ${rate}. Write down a differential equation for $${v}$.`, a: `$${D(v, 't')}=${rhs(k)}$`,
    steps: [m(`${D(v, 't')}=${rhs('k')}`, up ? 'An increase is a positive rate.' : 'A decrease is a negative rate, so with $k>0$ you need a minus sign.'), m(ty === 4 ? `${s}${rate}=${s}\\dfrac{k}{${val}}` : `${s}${rate}=${s}k\\times${+f(val).toFixed(6)}`, `Put in $${v}=${val}$ and the rate.`), m(`k=${k}`, 'Solve for $k$.')] };
} },
{ id: 'cone', section: 'linked', name: 'Connect two rates in a cone', level: 2, make(r) {
  const n = r.pick([2, 3]), h = r.int(2, 9), q = r.int(2, 30), R = red(q * n * n, h * h), val = q / (Math.PI * h * h / n / n); must(near(R[0] / R[1] / Math.PI, val), 'rate');
  const den = R[1] === 1 ? '\\pi' : `${R[1]}\\pi`;
  return { q: `Water is poured into a cone that stands on its point, at ${q} cm³ per second. The radius of the water is always $\\frac1{${n}}$ of its depth $h$ cm. Find the rate at which the depth is rising when $h=${h}$. Leave $\\pi$ in your answer.`, a: `$\\dfrac{${R[0]}}{${den}}\\approx${val.toPrecision(3)}$ cm per second`,
    steps: [m(`V=\\tfrac13\\pi\\left(\\tfrac h{${n}}\\right)^2h=\\dfrac{\\pi h^3}{${3 * n * n}}`, 'Replace $r$ so that $V$ depends on $h$ only.'), m(`${D('V', 'h')}=\\dfrac{\\pi h^2}{${n * n}}=\\dfrac{${h * h}\\pi}{${n * n}}`, `Differentiate, then put in $h=${h}$.`), m(`${q}=\\dfrac{${h * h}\\pi}{${n * n}}\\times${D('h', 't')}`, 'Chain rule: $\\frac{\\mathrm{d}V}{\\mathrm{d}t}=\\frac{\\mathrm{d}V}{\\mathrm{d}h}\\times\\frac{\\mathrm{d}h}{\\mathrm{d}t}$.'), m(`${D('h', 't')}=\\dfrac{${R[0]}}{${den}}\\approx${val.toPrecision(3)}`, 'Divide.')] };
} },
{ id: 'compare-rates', section: 'linked', name: 'One quantity with respect to another', level: 2, make(r) {
  const a = r.int(4, 9), b = r.int(2, 3), c = r.pick([10, 20, 30, 50]), t0 = r.int(1, 4), p = r.pick([0.2, 0.3, 0.5]), cp = Math.round(c * p), dA = a + b * Math.cos(b * t0), dB = cp * Math.exp(p * t0), v = dA / dB; must(near(slope(x => a * x + Math.sin(b * x), t0), dA) && near(slope(x => c * Math.exp(p * x), t0), dB), 'rates');
  return { q: `$A=${a}t+\\sin ${b}t$ and $B=${c}${E}^{${p}t}$. Find $${D('A', 'B')}$ when $t=${t0}$, to 3 significant figures.`, a: `$${v.toPrecision(3)}$`,
    steps: [m(`${D('A', 't')}=${a}+${b}\\cos ${b}t,\\qquad ${D('B', 't')}=${cp}${E}^{${p}t}`, 'Differentiate each with respect to $t$.'), m(`${D('A', 'B')}=\\dfrac{${a}+${b}\\cos ${b}t}{${cp}${E}^{${p}t}}`, 'Divide the first rate by the second.'), m(`\\dfrac{${dA.toFixed(4)}}{${dB.toFixed(4)}}=${v.toPrecision(3)}`, `Put in $t=${t0}$, in radians.`)] };
} },
{ id: 'cooling', section: 'model', name: 'Cooling with two readings', level: 3, make(r) {
  const R = r.pick([15, 18, 20, 25]), n = r.pick([2, 3, 4]), g2 = r.int(5, 20), g = g2 * n, T1 = r.pick([5, 10, 15, 20]), p = r.pick([2, 3]), end = red(g, n ** p); must(near(R + g * Math.exp(-Math.log(n) / T1 * T1), R + g2), 'reading'); if (end[1] !== 1 || end[0] === 0) return this.make(r);
  const F = t => R + g * Math.exp(-Math.log(n) / T1 * t); must(near(F(p * T1), R + end[0]), 'time');
  return { q: `A drink at ${R + g} °C cools in a room at ${R} °C. It loses heat so that $${D('\\theta', 't')}=-k(\\theta-${R})$, with $t$ in minutes. After ${T1} minutes it is at ${R + g2} °C. Find $k$ exactly, and the time when it reaches ${R + end[0]} °C.`, a: `$k=\\dfrac{\\ln ${n}}{${T1}}$, and ${p * T1} minutes`,
    steps: [m(`\\ln(\\theta-${R})=-kt+c`, `Separate and integrate. $\\theta>${R}$, so no modulus is needed.`), m(`c=\\ln ${g}`, 'Use the reading at $t=0$.'), m(`\\ln ${g2}=-${T1}k+\\ln ${g}\\ \\Rightarrow\\ k=\\dfrac{\\ln ${n}}{${T1}}`, `Use the reading at $t=${T1}$. $\\frac{${g}}{${g2}}=${n}$.`), m(`\\ln ${end[0]}=-kt+\\ln ${g}\\ \\Rightarrow\\ kt=\\ln ${n ** p}`, `Put in $\\theta=${R + end[0]}$.`), m(`t=\\dfrac{\\ln ${n ** p}}{k}=${p}\\times${T1}=${p * T1}`, `$\\ln ${n ** p}=${p}\\ln ${n}$.`)] };
} },
{ id: 'inverse', section: 'model', name: 'Two readings for an inverse proportion', level: 2, make(r) {
  const a = r.int(2, 9) * 10, k0 = r.int(1, 9), T1 = r.pick([1, 2, 4, 5]), b = a + 10 * r.int(1, 4), K = (b * b - a * a) / T1; must(near((K * T1 + a * a) ** 0.5, b) && Number.isInteger(K), 'reading'); solves(t => Math.sqrt(K * t + a * a), (t, N) => K / 2 / N, 0, a, 1, 2);
  return { q: `$${D('N', 't')}=\\dfrac kN$. $N=${a}$ when $t=0$ and $N=${b}$ when $t=${T1}$. Find $N$ in terms of $t$.`, a: `$N=\\sqrt{${K}t+${a * a}}$`,
    steps: [m(`\\int N${d('N')}=\\int k${d('t')}\\ \\Rightarrow\\ \\tfrac12N^2=kt+c`, 'Multiply by $N$ to separate, then integrate.'), m(`c=${a * a / 2}`, 'The first reading has $t=0$, so it gives $c$.'), m(`${b * b / 2}=${k1(T1)}k+${a * a / 2}\\ \\Rightarrow\\ k=${K / 2}`, 'The second reading gives $k$.'), m(`N=\\sqrt{${K}t+${a * a}}`, 'Multiply every term by 2, then take the positive root.')] };
} },
{ id: 'long-term', section: 'interpret', name: 'Find the long-term value', level: 2, make(r) {
  const k = r.pick([0.1, 0.2, 0.4, 0.5]), L = r.int(2, 12) * 5, below = r.pick([true, false]), y0 = below ? r.int(0, L - 2) : L + r.int(3, 30), c = +(k * L).toFixed(6), g = y0 - L; solves(t => L + g * Math.exp(-k * t), (t, y) => c - k * y, 0, y0, 1, 4);
  return { q: `A quantity $y$ satisfies $${T}=${c}-${k}y$, and $y=${y0}$ when $t=0$. Without solving it, describe what happens to $y$ over time.`, a: `$y$ ${below ? 'increases' : 'decreases'} from ${y0} and approaches ${L}.`,
    steps: [m(`${c}-${k}y=0\\ \\Rightarrow\\ y=${L}`, 'When it settles, its rate of change is 0.'), m(`t=0:\\ ${T}=${c}-${k}\\times${y0}=${+(c - k * y0).toFixed(6)}`, `The rate is ${below ? 'positive, so $y$ increases' : 'negative, so $y$ decreases'} at first.`), t(`So $y$ ${below ? 'increases' : 'decreases'} towards ${L}, more and more slowly.`, 'Give the direction and the value.')] };
} },
{ id: 'when', section: 'interpret', name: 'Solve a model for the time', level: 2, make(r) {
  const n = r.int(2, 9), M = 100 * r.int(2, 9), k = r.pick([0.1, 0.2, 0.25, 0.5]), f = r.pick([2, 3, 4]), top = f - 1, A = M / (n + 1), N = M / f * 1; if (n <= top || n % top || !Number.isInteger(M / f)) return this.make(r);
  const v = Math.log(n / top) / k; must(near(M / (1 + n * Math.exp(-k * v)), N), 'time');
  return { q: `A population is modelled by $N=\\dfrac{${M}}{1+${n}${E}^{-${k}t}}$, with $t$ in years. When does the model reach ${N}? Give 3 significant figures.`, a: `$t=${v.toPrecision(3)}$ years`,
    steps: [m(`1+${n}${E}^{-${k}t}=\\dfrac{${M}}{${N}}=${f}`, `Put $N=${N}$ and swap it with the bottom.`), m(`${E}^{-${k}t}=${fr(top, n)}`, `Subtract 1, then divide by ${n}.`), m(`-${k}t=\\ln ${fr(top, n)}`, 'Take logs of both sides.'), m(`t=\\dfrac{\\ln ${n / top}}{${k}}=${v.toPrecision(3)}`, 'Changing the sign turns the fraction over inside the log.')] };
} }
];
