// Fresh-number practice for "Integration". Every answer is computed, then tested numerically inside make().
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

module.exports = [
{ id: 'two-answers', section: 'reverse', name: 'Decide whether two integrals agree', level: 1, make(r) {
  const a = r.int(1, 6), k = r.pick([1, 2, 3]), same = r.pick([true, false]), b = same ? 2 * a : 2 * a + r.pick([1, -1]);
  const F = x => k * (x + a) ** 2, G = x => k * x * x + k * b * x; must(near(slope(F, 1.3), slope(G, 1.3)) === same, 'agree');
  return { q: `Two students integrate the same function. One gets $${sum([[k, `(x+${a})^2`]])}+c$. The other gets $${sum([[k, 'x^2'], [k * b, 'x']])}+c$. Can both be right?`,
    a: same ? `Yes. They differ only by the constant ${k * a * a}, which can be part of $c$.` : `No. They differ by more than a constant: the $x$ terms are $${2 * k * a}x$ and $${k * b === 1 ? '' : k * b}x$.`,
    steps: [m(`${sum([[k, `(x+${a})^2`]])}=${sum([[k, 'x^2'], [2 * k * a, 'x'], [k * a * a, '']])}`, 'Expand, so both answers are in the same form.'), t(same ? `Only the constant ${k * a * a} is different.` : 'The $x$ terms are different, so the derivatives are different too.', same ? '$c$ can be any constant, so a different constant does not matter.' : 'Two integrals of one function can differ only by a constant.')] };
} },
{ id: 'powers', section: 'powers', name: 'Integrate a sum of powers', level: 1, make(r) {
  const n = r.int(2, 4), p = r.nz(-3, 3), q = r.pick([2, 4, 6, 8]) * r.pick([1, -1]), c = r.nz(-9, 9), k = r.pick([2, 3]);
  const A = p * (n + 1), f = x => A * x ** n + q * x ** -k + c, F = x => p * x ** (n + 1) - q / (k - 1) * x ** (1 - k) + c * x; must(near(slope(F, 1.4), f(1.4)), 'derivative');
  return { q: `Find $\\displaystyle\\int\\left(${sum([[A, `x^${n}`]])}${q < 0 ? '-' : '+'}\\dfrac{${Math.abs(q)}}{x^${k}}${pm(c)}\\right)${d('x')}$.`,
    a: `$${sum([[p, `x^${n + 1}`], [[-q, k - 1], k === 2 ? 'x^{-1}' : 'x^{-2}'], [c, 'x']])}+c$`,
    steps: [m(`${sum([[A, `x^${n}`], [q, `x^{-${k}}`], [c, '']])}`, 'Write the fraction as a negative power.'), m(`${fr(A, n + 1)}x^${n + 1},\\qquad${fr(q, 1 - k)}x^{${1 - k}},\\qquad${c}x`.replace(/(^|\\qquad)(-?)1x/g, '$1 $2x'), `Add 1 to each power and divide by it: $${n}\\to${n + 1}$ and $-${k}\\to${1 - k}$. A constant gains an $x$.`), t('Write $+c$.', 'Any constant could have been there.')] };
} },
{ id: 'roots', section: 'powers', name: 'Integrate roots', level: 2, make(r) {
  const a = 3 * r.int(1, 5), b = r.int(1, 6), s = r.pick([1, -1]);
  const f = x => a * Math.sqrt(x) + s * b / Math.sqrt(x), F = x => 2 * a / 3 * x ** 1.5 + s * 2 * b * Math.sqrt(x); must(near(slope(F, 2), f(2)), 'derivative');
  return { q: `Find $\\displaystyle\\int\\left(${a}\\sqrt x${s < 0 ? '-' : '+'}\\dfrac{${b}}{\\sqrt x}\\right)${d('x')}$.`, a: `$${2 * a / 3}x^{\\frac32}${s < 0 ? '-' : '+'}${2 * b}x^{\\frac12}+c$`,
    steps: [m(`${a}x^{\\frac12}${s < 0 ? '-' : '+'}${b === 1 ? '' : b}x^{-\\frac12}`, 'Write each root as a power. A root on the bottom has power $-\\frac12$.'), m(`${a}\\div\\tfrac32=${2 * a / 3}\\qquad${b}\\div\\tfrac12=${2 * b}`, 'The new powers are $\\frac32$ and $\\frac12$. Divide by them.'), m(`${2 * a / 3}x^{\\frac32}${s < 0 ? '-' : '+'}${2 * b}x^{\\frac12}+c`, 'Put the pieces together and add $c$.')] };
} },
{ id: 'expand', section: 'powers', name: 'Expand and divide before integrating', level: 2, make(r) {
  const a = r.nz(-6, 6), A = 2 * a, B = a * a, f = x => (x ** 3 + a) ** 2 / x ** 2, F = x => x ** 5 / 5 + a * x * x - B / x; must(near(slope(F, 1.3), f(1.3)), 'derivative');
  return { q: `Find $\\displaystyle\\int\\dfrac{(x^3${pm(a)})^2}{x^2}${d('x')}$.`, a: `$\\dfrac{x^5}5${sum([[1, ''], [a, 'x^2']]).slice(1)}-\\dfrac{${B}}x+c$`,
    steps: [m(`\\dfrac{x^6${sum([[1, ''], [A, 'x^3'], [B, '']]).slice(1)}}{x^2}`, 'Expand the bracket. Do not integrate inside a power.'), m(`=${sum([[1, 'x^4'], [A, 'x'], [B, 'x^{-2}']])}`, 'Divide every term by $x^2$.'), m(`\\dfrac{x^5}5${sum([[1, ''], [a, 'x^2'], [-B, 'x^{-1}']]).slice(1)}+c`, 'Integrate term by term. The power $-2$ becomes $-1$, so that term changes sign.')] };
} },
{ id: 'curve', section: 'findc', name: 'Find a curve from its gradient and a point', level: 1, make(r) {
  const a = r.nz(-3, 3), b = r.nz(-4, 4), p = r.nz(-3, 3), c = r.nz(-9, 9), y = a * p ** 3 + b * p * p + c; must(near(slope(x => a * x ** 3 + b * x * x + c, 1.7), 3 * a * 1.7 ** 2 + 2 * b * 1.7), 'derivative');
  return { q: `A curve has $${Y}=${sum([[3 * a, 'x^2'], [2 * b, 'x']])}$ and passes through $(${p},${y})$. Find its equation.`, a: `$y=${sum([[a, 'x^3'], [b, 'x^2'], [c, '']])}$`,
    steps: [m(`y=${sum([[a, 'x^3'], [b, 'x^2']])}+c`, 'Integrate the gradient.'), m(`${y}=${br(a * p ** 3)}+${br(b * p * p)}+c`, `Put in $x=${p}$, $y=${y}$.`), m(`c=${c}`, 'Solve for $c$.'), m(`y=${sum([[a, 'x^3'], [b, 'x^2'], [c, '']])}`, 'Write the full equation, with “$y=$”.')] };
} },
{ id: 'twice', section: 'findc', name: 'Integrate twice with two conditions', level: 3, make(r) {
  const a = r.nz(-2, 2), b = r.nz(-3, 3), p = r.pick([1, 2, -1]), q = r.nz(-6, 6), k = -(3 * a * p * p + 2 * b * p), c = q - (a * p ** 3 + b * p * p + k * p); const F = x => a * x ** 3 + b * x * x + k * x + c;
  must(near(slope(F, p), 0, 1e-5) && near(F(p), q), 'conditions');
  return { q: `A curve has $\\dfrac{\\mathrm{d}^2y}{\\mathrm{d}x^2}=${sum([[6 * a, 'x'], [2 * b, '']])}$ and a stationary point at $(${p},${q})$. Find its equation.`, a: `$y=${sum([[a, 'x^3'], [b, 'x^2'], [k, 'x'], [c, '']])}$`,
    steps: [m(`${Y}=${sum([[3 * a, 'x^2'], [2 * b, 'x']])}+k`, 'Integrate once, with a constant $k$.'), m(`0=${3 * a * p * p + 2 * b * p}+k\\ \\Rightarrow\\ k=${k}`, `The gradient is 0 at $x=${p}$.`), m(`y=${sum([[a, 'x^3'], [b, 'x^2'], [k, 'x']])}+c`, 'Integrate again, with a new constant.'), m(`${q}=${a * p ** 3 + b * p * p + k * p}+c\\ \\Rightarrow\\ c=${c}`, `The curve passes through $(${p},${q})$.`)] };
} },
{ id: 'bounds', section: 'sum', name: 'Lower and upper bounds from rectangles', level: 2, make(r) {
  const a = r.int(1, 4), b = r.int(1, 9), w = r.pick([0.5, 1]), up = r.pick([true, false]), top = b + 16 * w * w * a + r.int(1, 5);
  const f = x => up ? a * x * x + b : top - a * x * x, h = [0, 1, 2, 3, 4].map(i => f(i * w)), L = +(w * h.slice(0, 4).reduce((p, q) => p + q)).toFixed(6), R = +(w * h.slice(1).reduce((p, q) => p + q)).toFixed(6), lo = Math.min(L, R), hi = Math.max(L, R), ex = quad(f, 0, 4 * w); must(lo < ex && ex < hi, 'bounds');
  return { q: `Use four strips of equal width to find a lower and an upper bound for the area under $y=${up ? sum([[a, 'x^2'], [b, '']]) : `${top}-${a === 1 ? '' : a}x^2`}$ from $x=0$ to $x=${4 * w}$.`, a: `$${lo}<\\text{area}<${hi}$`,
    steps: [m(`\\text{width}=${w}`, `Divide ${4 * w} by 4.`), m(`y=${h.join(',\\ ')}`, 'Work out the height at each of the five edges.'), m(`\\text{Left heights: }${w}(${h.slice(0, 4).join('+')})=${L}`, `Use the left edge of each strip. The curve ${up ? 'rises, so these are too low' : 'falls, so these are too high'}.`), m(`\\text{Right heights: }${w}(${h.slice(1).join('+')})=${R}`, 'Use the right edge of each strip.')] };
} },
{ id: 'limit-sum', section: 'sum', name: 'Evaluate the limit of a sum', level: 2, make(r) {
  const a = r.int(0, 3), b = a + r.int(1, 3), p = r.int(1, 4), q = r.int(1, 9), v = p * (b ** 3 - a ** 3) + q * (b - a); must(near(quad(x => 3 * p * x * x + q, a, b), v), 'integral');
  return { q: `Evaluate $\\displaystyle\\lim_{\\delta x\\to0}\\sum_{x=${a}}^{${b}}(${3 * p}x^2+${q})\\,\\delta x$.`, a: `$${v}$`,
    steps: [m(`=\\int_{${a}}^{${b}}(${3 * p}x^2+${q})${d('x')}`, 'The limit of a sum of strips is a definite integral.'), m(`=\\Big[${sum([[p, 'x^3'], [q, 'x']])}\\Big]_{${a}}^{${b}}`, 'Integrate.'), m(`=${p * b ** 3 + q * b}-${p * a ** 3 + q * a}=${v}`, 'Top limit minus bottom limit.')] };
} },
{ id: 'definite', section: 'definite', name: 'Evaluate a definite integral exactly', level: 1, make(r) {
  const b = r.pick([4, 9]), p = r.int(1, 4), q = r.int(1, 9), s = Math.sqrt(b), top = 2 * p * s ** 3, v = [top * b - q - (2 * p - q) * b, b]; // 3p sqrt x + q/x^2
  must(near(quad(x => 3 * p * Math.sqrt(x) + q / x / x, 1, b), v[0] / v[1]), 'integral');
  return { q: `Find the exact value of $\\displaystyle\\int_1^{${b}}\\left(${3 * p}\\sqrt x+\\dfrac{${q}}{x^2}\\right)${d('x')}$.`, a: `$${fr(...v)}$`,
    steps: [m(`\\int_1^{${b}}\\left(${3 * p}x^{\\frac12}+${q === 1 ? '' : q}x^{-2}\\right)${d('x')}`, 'Write both terms as powers.'), m(`=\\left[${2 * p}x^{\\frac32}-\\dfrac{${q}}x\\right]_1^{${b}}`, `$${3 * p}\\div\\frac32=${2 * p}$. The power $-2$ becomes $-1$.`), m(`=\\left(${top}-${fr(q, b)}\\right)-\\left(${2 * p}-${q}\\right)`, `$${b}^{\\frac32}=${s}^3=${s ** 3}$. Show both brackets.`), m(`=${fr(...v)}`, 'Subtract the whole second bracket.')] };
} },
{ id: 'letter-limit', section: 'area', name: 'Find an unknown limit from an area', level: 2, make(r) {
  const p = r.int(1, 4), a = p + r.int(1, 6), k = p * a * r.int(1, 3), A = k / p - k / a; must(near(quad(x => k / x / x, p, a), A) && Number.isInteger(A), 'area');
  return { q: `The region under $y=\\dfrac{${k}}{x^2}$ from $x=${p}$ to $x=a$, where $a>${p}$, has area ${A}. Find $a$.`, a: `$a=${a}$`,
    steps: [m(`\\int_{${p}}^a${k}x^{-2}${d('x')}=\\left[-\\dfrac{${k}}x\\right]_{${p}}^a`, 'The curve is above the axis, so the area is the integral.'), m(`=${k / p}-\\dfrac{${k}}a`, `At the bottom limit the bracket is $-${k / p}$, and subtracting it gives $+${k / p}$.`), m(`${k / p}-\\dfrac{${k}}a=${A}\\ \\Rightarrow\\ \\dfrac{${k}}a=${k / a}`, 'Set it equal to the area.'), m(`a=${a}`, `Divide ${k} by ${k / a}.`)] };
} },
{ id: 'total-area', section: 'area', name: 'Total area when the curve crosses the axis', level: 3, make(r) {
  const p = r.int(1, 4), q = p + r.int(1, 3), F = x => 2 * x ** 3 - 3 * (p + q) * x * x + 6 * p * q * x, f = x => 6 * (x - p) * (x - q), A = F(p), B = F(q) - F(p); must(B < 0 && near(quad(x => Math.abs(f(x)), 0, p) + quad(x => Math.abs(f(x)), p, q), A - B), 'area');
  return { q: `Find the total area enclosed between $y=${sum([[6, 'x^2'], [-6 * (p + q), 'x'], [6 * p * q, '']])}$, the $x$-axis and the $y$-axis, from $x=0$ to $x=${q}$.`, a: `$${A - B}$`,
    steps: [m(`6(x-${p})(x-${q})=0\\ \\Rightarrow\\ x=${p},\\ ${q}`.replace(/x-0/g, 'x'), `The curve crosses the axis at $x=${p}$, so split there.`), m(`\\mathrm{F}(x)=${sum([[2, 'x^3'], [-3 * (p + q), 'x^2'], [6 * p * q, 'x']])}`, 'Integrate once.'), m(`\\int_0^{${p}}y${d('x')}=${A}`, 'Above the axis.'), m(`\\int_{${p}}^{${q}}y${d('x')}=${F(q)}-${br(A)}=${B}`.replace('--', '+'), 'Negative, because this region is below the axis.'), m(`\\text{Area}=${A}+${-B}=${A - B}`, 'Use the size of each part.')] };
} },
{ id: 'line-curve', section: 'between', name: 'Area enclosed by a line and a curve', level: 2, make(r) {
  const p = r.int(-3, 1), w = r.int(1, 5), q = p + w, g = r.nz(-3, 3), k = r.int(-5, 5), b = p + q + g, c = k - p * q; // line gx+k ; curve -x^2+bx+c
  must(near(quad(x => -x * x + b * x + c - g * x - k, p, q), w ** 3 / 6), 'area');
  return { q: `Find the area enclosed by $y=${sum([[-1, 'x^2'], [b, 'x'], [c, '']])}$ and $y=${sum([[g, 'x'], [k, '']])}$.`, a: `$${fr(w ** 3, 6)}$`,
    steps: [m(`${sum([[-1, 'x^2'], [b, 'x'], [c, '']])}=${sum([[g, 'x'], [k, '']])}`, 'The graphs meet where the heights are equal.'), m(`${sum([[1, 'x^2'], [-(p + q), 'x'], [p * q, '']])}=0\\ \\Rightarrow\\ x=${p},\\ ${q}`, 'Collect on one side and factorise. These are the limits.'), m(`\\int_{${p}}^{${q}}\\left(${sum([[-1, 'x^2'], [p + q, 'x'], [-p * q, '']])}\\right)${d('x')}`, 'Top minus bottom. The curve is on top because its $x^2$ term is negative.'), m(`=\\left[${sum([[[-1, 3], 'x^3'], [[p + q, 2], 'x^2'], [-p * q, 'x']])}\\right]_{${p}}^{${q}}=${fr(w ** 3, 6)}`, 'Integrate, then top limit minus bottom limit.')] };
} },
{ id: 'tangent-area', section: 'between', name: 'Area between a curve, a tangent and the y-axis', level: 3, make(r) {
  const a = r.int(1, 4), k = r.pick([1, 2, 3, 6]), c = r.int(1, 9), g = -2 * k * a, y1 = c - k * a * a, i = y1 - g * a; must(near(quad(x => g * x + i - c + k * x * x, 0, a), k * a ** 3 / 3), 'area');
  return { q: `The tangent to $y=${c}-${k === 1 ? '' : k}x^2$ at $x=${a}$, the curve and the $y$-axis enclose a region. Find its area.`, a: `$${fr(k * a ** 3, 3)}$`,
    steps: [m(`${Y}=${-2 * k}x=${g}\\text{ at }x=${a},\\qquad y=${y1}`, 'Find the gradient and the point.'), m(`y=${sum([[g, 'x'], [i, '']])}`, `Line of gradient ${g} through $(${a},${y1})$.`), m(`\\int_0^{${a}}\\left((${sum([[g, 'x'], [i, '']])})-(${c}-${k === 1 ? '' : k}x^2)\\right)${d('x')}`, 'This curve bends downwards, so its tangent is above it. The region runs from the $y$-axis to the point of contact.'), m(`=\\left[${sum([[[k, 3], 'x^3'], [-k * a, 'x^2'], [k * a * a, 'x']])}\\right]_0^{${a}}=${fr(k * a ** 3, 3)}`, 'Collect terms, integrate and put in the limits.')] };
} },
{ id: 'normal-area', section: 'regions', name: 'Area bounded by a curve, its normal and the x-axis', level: 3, make(r) {
  const a = r.int(1, 3), k = a === 3 ? 1 : a === 2 ? r.int(1, 2) : r.int(1, 6), y1 = k * a * a, g = 2 * k * a, base = y1 * g, v = [2 * k * a ** 3 + 3 * base * y1, 6]; // area = k a^3/3 + base*y1/2
  must(near(quad(x => k * x * x, 0, a) + quad(x => y1 - (x - a) / g, a, a + base), v[0] / v[1]), 'area');
  return { q: `The normal to $y=${sum([[k, 'x^2']])}$ at $P(${a},${y1})$ meets the $x$-axis at $Q$. Find the area enclosed by the curve, $PQ$ and the $x$-axis.`, a: `$${fr(...v)}$`,
    steps: [m(`${Y}=${2 * k}x=${g}\\ \\Rightarrow\\ \\text{normal gradient}=-\\dfrac1{${g}}`, 'Turn the gradient over and change the sign.'), m(`-${y1}=-\\dfrac1{${g}}(x-${a})\\ \\Rightarrow\\ x=${a + base}`, `Put $y=0$ in the normal. So $Q$ is $(${a + base},0)$.`), m(`\\int_0^{${a}}${sum([[k, 'x^2']])}${d('x')}=${fr(k * a ** 3, 3)}`, 'Area under the curve up to $P$.'), m(`\\tfrac12\\times${base}\\times${y1}=${fr(base * y1, 2)}`, `The triangle has base $${a + base}-${a}=${base}$ and height ${y1}.`), m(`${fr(k * a ** 3, 3)}+${fr(base * y1, 2)}=${fr(...v)}`, 'Add the two pieces.')] };
} },
{ id: 'sideways', section: 'regions', name: 'Area between a curve and the y-axis', level: 3, make(r) {
  const a = r.int(0, 3), b = r.int(1, 3), p = r.int(0, 2), q = p + r.int(1, 3), F = y => y ** 3 / 3 + a * y * y + a * a * y, lo = p, hi = q; must(near(quad(y => (y + a) ** 2, lo, hi) * b, b * (F(hi) - F(lo))), 'area');
  const n = b * (hi ** 3 - lo ** 3 + 3 * a * (hi * hi - lo * lo) + 3 * a * a * (hi - lo));
  return { q: `Find the area between the curve $y=${b === 1 ? '\\sqrt x' : `\\sqrt{\\dfrac x${b}}`}${a ? `-${a}` : ''}$, the $y$-axis and the lines $y=${lo}$ and $y=${hi}$.`, a: `$${fr(n, 3)}$`,
    steps: [m(`x=${b === 1 ? '' : b}${a ? `(y+${a})^2` : 'y^2'}`, 'The strips go across, so make $x$ the subject.'), m(`\\int_{${lo}}^{${hi}}${b === 1 ? '' : b}${a ? `\\left(${sum([[1, 'y^2'], [2 * a, 'y'], [a * a, '']])}\\right)` : 'y^2'}${d('y')}`, 'Length $x$, thickness $\\mathrm{d}y$. The limits are $y$-values.'), m(`=${b === 1 ? '' : b}\\left[${sum([[[1, 3], 'y^3'], [a, 'y^2'], [a * a, 'y']])}\\right]_{${lo}}^{${hi}}=${fr(n, 3)}`, 'Integrate and subtract.')] };
} },
{ id: 'param-area', section: 'param', name: 'Area under a curve given by a parameter', level: 3, make(r) {
  const k = r.int(1, 4), a = r.int(0, 2), b = a + r.int(1, 2), c = r.int(1, 5), F = u => 2 * k * u ** 3 / 3 + k * c * u * u; // x=kt^2, y=t+c
  const n = 2 * k * (b ** 3 - a ** 3) + 3 * k * c * (b * b - a * a); must(near(quad(x => Math.sqrt(x / k) + c, k * a * a + (a ? 0 : 1e-9), k * b * b, 40000), F(b) - F(a), 1e-4) && near(n / 3, F(b) - F(a)), 'area');
  return { q: `A curve has $x=${sum([[k, 't^2']])}$, $y=t+${c}$ for $t\\ge0$. Find the area under it from $x=${k * a * a}$ to $x=${k * b * b}$.`, a: `$${fr(n, 3)}$`,
    steps: [m(`${D('x', 't')}=${2 * k}t`, 'You need this to replace $\\mathrm{d}x$.'), m(`x=${k * a * a}:\\ t=${a}\\qquad x=${k * b * b}:\\ t=${b}`, 'Change both limits. Negative values are rejected because $t\\ge0$.'), m(`\\int_{${a}}^{${b}}(t+${c})\\times${2 * k}t${d('t')}=\\int_{${a}}^{${b}}\\left(${2 * k}t^2+${2 * k * c}t\\right)${d('t')}`, 'Replace $y$ and $\\mathrm{d}x$, then expand.'), m(`=\\left[${sum([[[2 * k, 3], 't^3'], [k * c, 't^2']])}\\right]_{${a}}^{${b}}=${fr(n, 3)}`, 'Integrate and put in the limits.')] };
} }
];
