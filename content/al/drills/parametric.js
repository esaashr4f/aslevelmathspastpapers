// Fresh-number practice for "Parametric and implicit curves". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const shift = (v, h) => (h ? `(${sum([[1, v], [-h, '']])})` : v);
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const Y = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}', YT = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}t}', XT = '\\dfrac{\\mathrm{d}x}{\\mathrm{d}t}';
const E = '\\mathrm{e}';
const DT = '\\,\\mathrm{d}t';
const lineABC = (N, D, x0, y0) => { let a = N, b = -D, c = D * y0 - N * x0; const g = gcd(gcd(a, b), c); a /= g; b /= g; c /= g; if (a < 0) { a = -a; b = -b; c = -c; } must(near(a * x0 + b * y0 + c, 0), 'line'); return sum([[a, 'x'], [b, 'y'], [c, '']]) + '=0'; };
const pt = (x, y) => `\\left(${x},\\ ${y}\\right)`;
const br = v => (v < 0 ? `(${v})` : `${v}`);

module.exports = [
{ id: 'axes', section: 'points', name: 'Find where a parametric curve meets the axes', level: 1, make(r) {
  const a = r.int(2, 6); let b; do b = r.nz(-7, 7); while (Math.abs(b) === a);
  const X = v => v * v - a * a, Yy = v => v + b;
  must(X(a) === 0 && X(-a) === 0 && Yy(-b) === 0, 'axes');
  return { q: `A curve has $x=t^2-${a * a}$, $y=${sum([[1, 't'], [b, '']])}$. Find the points where it meets each axis.`,
    a: `$y$-axis at $(0,${Yy(a)})$ and $(0,${Yy(-a)})$. $x$-axis at $(${X(-b)},0)$.`,
    steps: [m(`x=0:\\quad t^2-${a * a}=0\\ \\Rightarrow\\ t=\\pm${a}`, 'Every point on the $y$-axis has $x=0$. Both square roots count.'), m(`t=${a}:\\ y=${Yy(a)}\\qquad t=-${a}:\\ y=${Yy(-a)}`, 'Put each $t$ into $y$.'), m(`y=0:\\quad ${sum([[1, 't'], [b, '']])}=0\\ \\Rightarrow\\ t=${-b}`, 'Every point on the $x$-axis has $y=0$.'), m(`x=${br(-b)}^2-${a * a}=${X(-b)}`, 'Put this $t$ into $x$.')] };
} },
{ id: 'exp-axis', section: 'points', name: 'Find where a path in powers of e meets the y-axis', level: 2, make(r) {
  const p = r.int(1, 6); let q; do q = r.int(2, 9); while (q === p || (p === 1 && q === 3)); const c = r.nz(-6, 6), lo = Math.min(p, q), hi = Math.max(p, q);
  must(near(lo * lo - (p + q) * lo + p * q, 0) && near(hi * hi - (p + q) * hi + p * q, 0), 'roots');
  const ln = v => (v === 1 ? '0' : `\\ln${v}`);
  return { q: `A particle has $x=${E}^{2t}-${p + q}${E}^t+${p * q}$, $y=${E}^t${c < 0 ? '-' : '+'}${Math.abs(c)}$ at time $t$. Find the exact values of $t$ when it is on the $y$-axis, and the points.`,
    a: `$t=${ln(lo)}$ at $(0,${lo + c})$ and $t=${ln(hi)}$ at $(0,${hi + c})$`,
    steps: [m(`(${E}^t)^2-${p + q}${E}^t+${p * q}=0`, `On the $y$-axis $x=0$. Write $${E}^{2t}$ as $(${E}^t)^2$.`), m(`(${E}^t-${lo})(${E}^t-${hi})=0`, `The two numbers multiply to ${p * q} and add to ${p + q}.`), m(`${E}^t=${lo}\\ \\text{ or }\\ ${E}^t=${hi}`, 'One bracket must be 0.'), m(`t=${ln(lo)}\\ \\text{ or }\\ t=${ln(hi)}`, lo === 1 ? 'Take $\\ln$ of both sides. $\\ln1=0$.' : 'Take $\\ln$ of both sides.'), m(`y=${lo + c}\\ \\text{ or }\\ y=${hi + c}`, `Put each value of $${E}^t$ straight into $y$.`)] };
} },
{ id: 'trig-line', section: 'points', name: 'Find θ where a trig curve meets a horizontal line', level: 2, make(r) {
  const b = r.pick([2, 4, 6, 8, 10]), s = r.pick([1, -1]), a = r.int(2, 7), k = r.pick(['half', 'root']);
  const base = k === 'half' ? 30 : 60, val = k === 'half' ? `${s * b / 2}` : `${s < 0 ? '-' : ''}${b / 2 === 1 ? '' : b / 2}\\sqrt3`, num = s * b * (k === 'half' ? 0.5 : Math.sqrt(3) / 2), sv = `${s < 0 ? '-' : ''}${k === 'half' ? '\\dfrac12' : '\\dfrac{\\sqrt3}{2}'}`;
  const A = s > 0 ? [base, 180 - base] : [180 + base, 360 - base];
  for (const v of A) must(near(b * Math.sin(v * Math.PI / 180), num), 'trig');
  return { q: `A curve has $x=${a}\\cos\\theta$, $y=${b}\\sin2\\theta$ for $0^\\circ\\le\\theta\\le180^\\circ$. Find the values of $\\theta$ where it meets the line $y=${val}$.`,
    a: `$\\theta=${A[0] / 2}^\\circ$ and $\\theta=${A[1] / 2}^\\circ$`,
    steps: [m(`${b}\\sin2\\theta=${val}\\ \\Rightarrow\\ \\sin2\\theta=${sv}`, `On this line $y=${val}$. Divide by ${b}.`), m('0^\\circ\\le2\\theta\\le360^\\circ', 'The angle is $2\\theta$, so double the interval first.'), m(`2\\theta=${A[0]}^\\circ\\ \\text{ or }\\ 2\\theta=${A[1]}^\\circ`, `The acute angle is $${base}^\\circ$. Sine is ${s > 0 ? 'positive from $0^\\circ$ to $180^\\circ$' : 'negative from $180^\\circ$ to $360^\\circ$'}.`), m(`\\theta=${A[0] / 2}^\\circ\\ \\text{ or }\\ \\theta=${A[1] / 2}^\\circ`, 'Halve each angle at the end.')] };
} },
{ id: 'elim-linear', section: 'eliminate', name: 'Eliminate t by substitution', level: 1, make(r) {
  const a = r.int(2, 5), b = r.nz(-6, 6), c = r.nz(-4, 4), d = r.nz(-6, 6), up = sum([[1, 'x'], [-b, '']]);
  for (const v of [-2, 1, 3]) { const x = a * v + b; must(near(c * (x - b) ** 2 / (a * a) + d, c * v * v + d), 'cartesian'); }
  const [n, q] = red(c, a * a), lead = q === 1 ? sum([[n, `(${up})^2`]]) : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n) === 1 ? '' : Math.abs(n)}(${up})^2}{${q}}`, end = `${d < 0 ? '-' : '+'}${Math.abs(d)}`;
  return { q: `Find a cartesian equation for $x=${sum([[a, 't'], [b, '']])}$, $y=${sum([[c, 't^2'], [d, '']])}$.`, a: `$y=${lead}${end}$`,
    steps: [m(`t=\\dfrac{${up}}{${a}}`, `The $x$ equation has a single $t$. ${b > 0 ? 'Subtract' : 'Add'} ${Math.abs(b)}, then divide by ${a}.`), m(`y=${sum([[c, `\\left(\\dfrac{${up}}{${a}}\\right)^2`]])}${end}`, 'Replace $t$, keeping the bracket.'), m(`y=${lead}${end}`, `Square the top and the bottom: $${a}^2=${a * a}$. Cancel any common factor.`)] };
} },
{ id: 'elim-trig', section: 'eliminate', name: 'Eliminate θ from sine and cosine', level: 2, make(r) {
  const h = r.nz(-6, 6), k = r.nz(-6, 6), p = r.int(2, 7), circle = r.pick([true, false]); let q = p; if (!circle) do q = r.int(2, 7); while (q === p);
  const sw = r.pick([true, false]), fx = sw ? '\\sin' : '\\cos', fy = sw ? '\\cos' : '\\sin';
  for (const v of [0.3, 2, 4]) { const X = p * (sw ? Math.sin(v) : Math.cos(v)), Z = q * (sw ? Math.cos(v) : Math.sin(v)); must(near(X * X / p / p + Z * Z / q / q, 1), 'identity'); }
  const X = shift('x', h), Z = shift('y', k), el = `\\dfrac{${X}^2}{${p * p}}+\\dfrac{${Z}^2}{${q * q}}=1`, ans = circle ? `${X}^2+${Z}^2=${p * p}` : el;
  const st = [m(`${fx}\\theta=\\dfrac{${sum([[1, 'x'], [-h, '']])}}{${p}},\\qquad${fy}\\theta=\\dfrac{${sum([[1, 'y'], [-k, '']])}}{${q}}`, 'Get each trig function on its own before you square.'), m(el, 'Substitute into $\\sin^2\\theta+\\cos^2\\theta=1$.')];
  if (circle) st.push(m(ans, `The denominators are equal, so multiply by ${p * p}. It is a circle with centre $(${h},${k})$ and radius ${p}.`));
  return { q: `Find a cartesian equation for $x=${h}+${p}${fx}\\theta$, $y=${k}+${q}${fy}\\theta$.`, a: `$${ans}$`, steps: st };
} },
{ id: 'elim-identity', section: 'eliminate', name: 'Eliminate θ with another identity', level: 3, make(r) {
  const a = r.int(2, 6), b = r.int(2, 6), v = 0.7;
  if (r.pick([true, false])) {
    must(near((b / Math.cos(v)) ** 2 / b / b - (a * Math.tan(v)) ** 2 / a / a, 1), 'sec tan');
    return { q: `Find a cartesian equation for $x=${a}\\tan\\theta$, $y=${b}\\sec\\theta$.`, a: `$\\dfrac{y^2}{${b * b}}-\\dfrac{x^2}{${a * a}}=1$`, steps: [m(`\\tan\\theta=\\dfrac{x}{${a}},\\qquad\\sec\\theta=\\dfrac{y}{${b}}`, 'Get each trig function on its own.'), m('\\sec^2\\theta=1+\\tan^2\\theta', 'This identity links the two functions you have.'), m(`\\dfrac{y^2}{${b * b}}=1+\\dfrac{x^2}{${a * a}}`, 'Substitute and square the top and bottom of each fraction.'), m(`\\dfrac{y^2}{${b * b}}-\\dfrac{x^2}{${a * a}}=1`, 'Subtract the $x$ term.')] };
  }
  const c = sum([[[2 * b, a * a], 'x^2'], [-b, '']]); must(near(b * Math.cos(2 * v), 2 * b * Math.cos(v) ** 2 - b), 'double');
  return { q: `Find a cartesian equation for $x=${a}\\cos\\theta$, $y=${b}\\cos2\\theta$, and state the values $x$ can take.`, a: `$y=${c}$ for $-${a}\\le x\\le${a}$`, steps: [m(`y=${b}\\left(2\\cos^2\\theta-1\\right)`, 'Choose the form of $\\cos2\\theta$ that contains only $\\cos\\theta$.'), m(`\\cos\\theta=\\dfrac{x}{${a}}`, 'From the $x$ equation.'), m(`y=${b}\\left(\\dfrac{2x^2}{${a * a}}-1\\right)=${c}`, 'Substitute, then expand and simplify the fraction.'), m(`-${a}\\le x\\le${a}`, 'Cosine lies between $-1$ and $1$.')] };
} },
{ id: 'elim-combine', section: 'eliminate', name: 'Eliminate t by adding and subtracting', level: 3, make(r) {
  const a = r.int(1, 5); let b; do b = r.int(1, 7); while (a === 1 && b < 4); const ex = r.pick([true, false]);
  const p = ex ? sum([[a, `${E}^t`]]) : sum([[a, 't']]), q = ex ? sum([[b, `${E}^{-t}`]]) : `\\dfrac{${b}}{t}`, p2 = ex ? sum([[2 * a, `${E}^t`]]) : `${2 * a}t`, q2 = ex ? `${2 * b}${E}^{-t}` : `\\dfrac{${2 * b}}{t}`;
  for (const v of [1, 2, 5]) { const u = a * v, w = b / v; must(near((u + w) ** 2 - (u - w) ** 2, 4 * a * b), 'product'); }
  return { q: `Find a cartesian equation, without fractions, for $x=${p}+${q}$, $y=${p}-${q}$.`, a: `$x^2-y^2=${4 * a * b}$${ex ? ', with $x>0$' : ''}`, steps: [m(`x+y=${p2}`, 'Add the equations. The second pieces cancel.'), m(`x-y=${q2}`, 'Subtract. The first pieces cancel.'), m(`(x+y)(x-y)=${p2}\\times${q2}=${4 * a * b}`, ex ? `Multiply. $${E}^t\\times${E}^{-t}=1$, so the parameter goes.` : 'Multiply. $t\\times\\frac1t=1$, so the parameter goes.'), m(`x^2-y^2=${4 * a * b}`, 'The left side is the difference of two squares.')] };
} },
{ id: 'to-parametric', section: 'reverse', name: 'Write a circle or ellipse in parametric form', level: 1, make(r) {
  const h = r.nz(-7, 7), k = r.nz(-7, 7), p = r.int(2, 6), q = r.pick([p, r.int(2, 6)]), X = shift('x', h), Z = shift('y', k);
  const eq = p === q ? `${X}^2+${Z}^2=${p * p}` : `\\dfrac{${X}^2}{${p * p}}+\\dfrac{${Z}^2}{${q * q}}=1`;
  const x = h + p * Math.cos(1), y = k + q * Math.sin(1); must(near((x - h) ** 2 / p / p + (y - k) ** 2 / q / q, 1), 'fits');
  const st = p === q ? [m(`\\dfrac{${X}^2}{${p * p}}+\\dfrac{${Z}^2}{${p * p}}=1`, `Divide by ${p * p}, so the right side is 1.`)] : [];
  st.push(m(`\\dfrac{${sum([[1, 'x'], [-h, '']])}}{${p}}=\\cos\\theta,\\qquad\\dfrac{${sum([[1, 'y'], [-k, '']])}}{${q}}=\\sin\\theta`, 'Then the equation reads $\\cos^2\\theta+\\sin^2\\theta=1$, which is always true.'), m(`x=${h}+${p}\\cos\\theta,\\qquad y=${k}+${q}\\sin\\theta`, 'Rearrange each one.'));
  return { q: `Find parametric equations, using $\\theta$, for $${eq}$.`, a: `$x=${h}+${p}\\cos\\theta$, $y=${k}+${q}\\sin\\theta$. Other correct choices exist.`, steps: st };
} },
{ id: 'param-dydx', section: 'paramgradient', name: 'Find dy/dx in terms of t and simplify', level: 2, make(r) {
  let a, b, c, d; do { a = r.int(1, 5); b = r.nz(-6, 6); c = r.int(1, 5); d = r.nz(-6, 6); } while (gcd(gcd(a, b), gcd(c, d)) > 1 || a * d === b * c || (a === 1 && c === 1));
  const rec = (n, k) => `${k < 0 ? '-' : '+'}\\dfrac{${Math.abs(k)}}{t}`, X = sum([[a, 't']]) + rec(a, b), Z = sum([[c, 't']]) + rec(c, d);
  const top = sum([[c, 't^2'], [-d, '']]), bot = sum([[a, 't^2'], [-b, '']]); const h = 1e-5, fx = v => a * v + b / v, fy = v => c * v + d / v, v = 7;
  must(Math.abs((fy(v + h) - fy(v - h)) / (fx(v + h) - fx(v - h)) - (c * v * v - d) / (a * v * v - b)) < 1e-6, 'gradient');
  return { q: `A curve has $x=${X}$, $y=${Z}$. Find $${Y}$ in terms of $t$ in its simplest form.`, a: `$\\dfrac{${top}}{${bot}}$`,
    steps: [m(`${XT}=${sum([[a, ''], [-b, 't^{-2}']])}`, `Write $\\frac1t$ as $t^{-1}$, which differentiates to $-t^{-2}$.`), m(`${YT}=${sum([[c, ''], [-d, 't^{-2}']])}`, 'The same rule for $y$. Watch the sign.'), m(`${Y}=\\dfrac{${sum([[c, ''], [-d, 't^{-2}']])}}{${sum([[a, ''], [-b, 't^{-2}']])}}`, 'The $y$ rate goes on top.'), m(`=\\dfrac{${top}}{${bot}}`, 'Multiply the whole top and the whole bottom by $t^2$. No factor is common to both, so stop here.')] };
} },
{ id: 'implicit-term', section: 'implicit', name: 'Differentiate one term with respect to x', level: 1, make(r) {
  const k = r.int(0, 3), a = r.int(2, 7), n = r.int(2, 5), p = r.int(2, 4); let q, ans, st, g, gx, gy;
  if (k === 0) { q = `${a}y^${n}`; ans = `${a * n}y${n > 2 ? `^${n - 1}` : ''}\\,${Y}`; st = [m(`${a * n}y${n > 2 ? `^${n - 1}` : ''}\\times${Y}`, `Differentiate with respect to $y$: $${a}\\times${n}=${a * n}$. Then the chain rule multiplies by $${Y}$.`)]; g = (x, y) => a * y ** n; gx = () => 0; gy = (x, y) => a * n * y ** (n - 1); }
  else if (k === 1) { const A = `${a * p}x${p > 2 ? `^${p - 1}` : ''}y^${n}`, B = `${a * n}x^${p}y${n > 2 ? `^${n - 1}` : ''}\\,${Y}`; q = `${a}x^${p}y^${n}`; ans = `${A}+${B}`; st = [m(A, 'Product rule, first part: differentiate the $x$ part and keep the $y$ part.'), m(B, `Second part: keep the $x$ part. $y^${n}$ gives a $${Y}$ by the chain rule.`), m(ans, 'Add the two parts.')]; g = (x, y) => a * x ** p * y ** n; gx = (x, y) => a * p * x ** (p - 1) * y ** n; gy = (x, y) => a * n * x ** p * y ** (n - 1); }
  else if (k === 2) { q = `${a}${E}^{${p}y}`; ans = `${a * p}${E}^{${p}y}\\,${Y}`; st = [m(ans, `$${E}^{${p}y}$ gives $${p}${E}^{${p}y}$ with respect to $y$. Then multiply by $${Y}$.`)]; g = (x, y) => a * Math.exp(p * y); gx = () => 0; gy = (x, y) => a * p * Math.exp(p * y); }
  else { const e = n > 2 ? `^${n - 1}` : ''; q = `(${a}x+${p}y)^${n}`; ans = `${n}(${a}x+${p}y)${e}\\left(${a}+${p}\\,${Y}\\right)`; st = [m(`${n}(${a}x+${p}y)${e}`, `Chain rule: bring down the power ${n} and reduce it by 1.`), m(`${a}+${p}\\,${Y}`, 'Now differentiate the inside of the bracket. $y$ gives a $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$.'), m(ans, 'Multiply the two together.')]; g = (x, y) => (a * x + p * y) ** n; gx = (x, y) => n * a * (a * x + p * y) ** (n - 1); gy = (x, y) => n * p * (a * x + p * y) ** (n - 1); }
  const h = 1e-5; must(Math.abs((g(1.1 + h, 0.8) - g(1.1 - h, 0.8)) / 2 / h - gx(1.1, 0.8)) < 1e-3 * (1 + Math.abs(gx(1.1, 0.8))) && Math.abs((g(1.1, 0.8 + h) - g(1.1, 0.8 - h)) / 2 / h - gy(1.1, 0.8)) < 1e-3 * (1 + Math.abs(gy(1.1, 0.8))), 'partials');
  return { q: `Differentiate $${q}$ with respect to $x$, where $y$ depends on $x$.`, a: `$${ans}$`, steps: st };
} },
{ id: 'implicit-dydx', section: 'implicit', name: 'Find dy/dx from an implicit equation', level: 2, make(r) {
  let a, b, c; do { a = r.nz(-6, 6); b = r.nz(-5, 5); c = r.nz(-4, 4); } while (gcd(gcd(2 * a, b), 3 * c) > 1); const d = r.int(1, 20);
  const top = sum([[-2 * a, 'x'], [-b, 'y^2']]), bot = sum([[2 * b, 'xy'], [3 * c, 'y^2']]);
  const G = (x, y) => a * x * x + b * x * y * y + c * y ** 3, h = 1e-5, x = 1.3, y = 0.9, gx = (G(x + h, y) - G(x - h, y)) / 2 / h, gy = (G(x, y + h) - G(x, y - h)) / 2 / h;
  must(Math.abs(-gx * (2 * b * x * y + 3 * c * y * y) - gy * (-2 * a * x - b * y * y)) < 1e-5, 'implicit');
  return { q: `Find $${Y}$ in terms of $x$ and $y$ for the curve $${sum([[a, 'x^2'], [b, 'xy^2'], [c, 'y^3']])}=${d}$.`, a: `$${Y}=\\dfrac{${top}}{${bot}}$, or the same with every sign changed`,
    steps: [m(`${sum([[b, `\\left(y^2+2xy\\,${Y}\\right)`]])}`, `Do the product first. $xy^2$ gives $y^2+x\\times2y\\,${Y}$.`), m(`${sum([[2 * a, 'x'], [b, 'y^2'], [2 * b, `xy\\,${Y}`], [3 * c, `y^2\\,${Y}`]])}=0`, `Differentiate every term. The constant ${d} gives 0.`), m(`\\left(${bot}\\right)${Y}=${top}`, `Keep the $${Y}$ terms on the left, take out the factor and move the rest across.`), m(`${Y}=\\dfrac{${top}}{${bot}}`, 'Divide by the bracket.')] };
} },
{ id: 'param-tangent', section: 'tangents', name: 'Find a tangent to a parametric curve at a given point', level: 2, make(r) {
  let a, b, p; do { a = r.nz(-5, 5); b = r.nz(-6, 6); p = r.nz(-3, 3); } while (2 * p + a === 0 || 3 * p * p + b === 0 || (() => { const o = -a - p; return o ** 3 + b * o === p ** 3 + b * p; })());
  const o = -a - p, x0 = p * p + a * p, y0 = p ** 3 + b * p, oy = o ** 3 + b * o, [N, D] = red(3 * p * p + b, 2 * p + a); must(o * o + a * o === x0 && oy !== y0, 'other root');
  return { q: `A curve has $x=${sum([[1, 't^2'], [a, 't']])}$, $y=${sum([[1, 't^3'], [b, 't']])}$. Find the tangent at $(${x0},${y0})$, in the form $ax+by+c=0$ with integers $a$, $b$, $c$.`, a: `$${lineABC(N, D, x0, y0)}$`,
    steps: [m(`${sum([[1, 't^2'], [a, 't'], [-x0, '']])}=0\\ \\Rightarrow\\ t=${p}\\ \\text{ or }\\ t=${o}`, `Use the $x$-coordinate, ${x0}, to find the possible values of $t$.`), m(`t=${p}:\\ y=${y0}\\qquad t=${o}:\\ y=${oy}`, `Only $t=${p}$ gives the $y$-coordinate of the point.`), m(`${Y}=\\dfrac{${sum([[3, 't^2'], [b, '']])}}{${sum([[2, 't'], [a, '']])}}`, 'The $y$ rate over the $x$ rate.'), m(`t=${p}:\\quad${Y}=\\dfrac{${3 * p * p + b}}{${2 * p + a}}${2 * p + a === D && 3 * p * p + b === N && D !== 1 ? '' : '=' + fr(N, D)}`, 'A line needs one number for its gradient, so put $t$ in now.'), m(`y${y0 ? (y0 > 0 ? '-' : '+') + Math.abs(y0) : ''}=${N === D ? '' : N === -D ? '-' : fr(N, D)}(x${x0 ? (x0 > 0 ? '-' : '+') + Math.abs(x0) : ''})`, `The line through $(${x0},${y0})$.`), m(lineABC(N, D, x0, y0), 'Clear any fraction and collect everything on one side.')] };
} },
{ id: 'implicit-normal', section: 'tangents', name: 'Find a normal to an implicit curve', level: 2, make(r) {
  let a, b, c, p, q; do { a = r.int(1, 4); b = r.nz(-4, 4); c = r.nz(-4, 4); p = r.nz(-3, 3); q = r.nz(-3, 3); } while (2 * a * p + b * q === 0 || b * p + 2 * c * q === 0 || a * p * p + b * p * q + c * q * q === 0);
  const A = 2 * a * p + b * q, B = b * p + 2 * c * q, d = a * p * p + b * p * q + c * q * q, [n, e] = red(-A, B), [N, D] = red(B, A); must(near(n / e * N / D, -1), 'perpendicular');
  return { q: `Find the normal to $${sum([[a, 'x^2'], [b, 'xy'], [c, 'y^2']])}=${d}$ at $(${p},${q})$, in the form $ax+by+c=0$ with integers $a$, $b$, $c$.`, a: `$${lineABC(N, D, p, q)}$`,
    steps: [m(`${sum([[2 * a, 'x'], [b, 'y'], [b, `x\\,${Y}`], [2 * c, `y\\,${Y}`]])}=0`, `Differentiate every term. $xy$ gives $y+x\\,${Y}$.`), m(`${sum([[A, ''], [B, Y]])}=0`, `Put in $x=${p}$, $y=${q}$ at once.`), m(`${Y}=${fr(n, e)}`, 'The gradient of the tangent.'), m(`m_{\\text{normal}}=${fr(N, D)}`, 'Turn it over and change the sign.'), m(`y${q > 0 ? '-' : '+'}${Math.abs(q)}=${N === D ? '' : N === -D ? '-' : fr(N, D)}(x${p > 0 ? '-' : '+'}${Math.abs(p)})`, 'The line through the point.'), m(lineABC(N, D, p, q), 'Clear any fraction and collect everything on one side.')] };
} },
{ id: 'tangent-through', section: 'tangents', name: 'Find the tangents that pass through a point off the curve', level: 3, make(r) {
  const a = r.int(1, 4); let p, q; do { p = r.nz(-4, 5); q = r.nz(-4, 5); } while (p === q || p + q === 0); if (p > q) [p, q] = [q, p]; const X = a * p * q, Z = a * (p + q);
  // curve x = a t^2, y = 2a t : tangent py = x + a p^2
  const ln = v => `y=${sum([[[1, v], 'x'], [a * v, '']])}`; for (const v of [p, q]) must(near(v * Z, X + a * v * v), 'line'); 
  const cx = sum([[a, 't^2']]), pl = sum([[1, 'x'], [a, 'p^2']]);
  return { q: `A curve has $x=${cx}$, $y=${2 * a}t$. Show that the tangent at $t=p$ is $py=${pl}$, where $p\\ne0$. Hence find the tangents that pass through $(${X},${Z})$.`, a: `$${ln(p)}$ and $${ln(q)}$`,
    steps: [m(`${Y}=\\dfrac{${2 * a}}{${2 * a}t}=\\dfrac1t`, `$y$ rate over $x$ rate. At $t=p$ this is $\\frac1p$.`), m(`y-${2 * a}p=\\dfrac1p\\left(x-${sum([[a, 'p^2']])}\\right)`, `The point is $(${sum([[a, 'p^2']])},${2 * a}p)$. Use only $p$ from here on.`), m(`py=${pl}`, `Multiply by $p$, then add $${2 * a}p^2$ to both sides.`), m(`${sum([[Z, 'p']])}=${sum([[X, ''], [a, 'p^2']])}`, `Put $x=${X}$ and $y=${Z}$ into the line, because the tangent passes through the point.`), m(`${sum([[1, 'p^2'], [-(p + q), 'p'], [p * q, '']])}=0`, a === 1 ? 'Collect on one side.' : `Collect on one side and divide by ${a}.`), m(`p=${p}\\ \\text{ or }\\ p=${q}`, `The roots add to ${p + q} and multiply to ${p * q}.`), m(`${ln(p)}\\ \\text{ and }\\ ${ln(q)}`, 'Put each $p$ into the tangent and divide by $p$.')] };
} },
{ id: 'flat-upright', section: 'special', name: 'Find horizontal and vertical tangents', level: 3, make(r) {
  if (r.pick([true, false])) {
    let a, b; do { a = r.nz(-4, 4); b = r.int(1, 4); } while (Math.abs(a) === b); const X = v => v * v + 2 * a * v, Z = v => v ** 3 - 3 * b * b * v; must([b, -b].every(v => near((Z(v + 1e-4) - Z(v - 1e-4)) / 2e-4, 0) && v + a !== 0) && near(X(-a + 1e-3), X(-a - 1e-3)), 'rates');
    return { q: `A curve has $x=${sum([[1, 't^2'], [2 * a, 't']])}$, $y=t^3-${3 * b * b}t$. Find the points where its tangent is parallel to (a) the $x$-axis and (b) the $y$-axis.`, a: `(a) $(${X(b)},${Z(b)})$ and $(${X(-b)},${Z(-b)})$ (b) $(${X(-a)},${Z(-a)})$`,
      steps: [m(`${YT}=3t^2-${3 * b * b}=0\\ \\Rightarrow\\ t=\\pm${b}`, 'Parallel to the $x$-axis is horizontal, so $y$ is not changing.'), m(`${pt(X(b), Z(b))},\\quad${pt(X(-b), Z(-b))}`, 'Put each $t$ into both equations.'), m(`${XT}=${sum([[2, 't'], [2 * a, '']])}=0\\ \\Rightarrow\\ t=${-a}`, 'Parallel to the $y$-axis is vertical, so $x$ is not changing.'), m(pt(X(-a), Z(-a)), `Put $t=${-a}$ into both. At this value $${YT}$ is not 0, so the tangent really is vertical.`)] };
  }
  const n = r.int(1, 8), s = r.pick([1, -1]), K = 3 * n * n, f = (x, y) => x * x + s * x * y + y * y; for (const [x, y] of [[n, -2 * s * n], [-2 * s * n, n]]) must(f(x, y) === K, 'on curve');
  const S = s > 0 ? '+' : '-';
  return { q: `Find the points on $x^2${S}xy+y^2=${K}$ where the tangent is (a) horizontal and (b) vertical.`, a: `(a) $(${n},${-2 * s * n})$ and $(${-n},${2 * s * n})$ (b) $(${-2 * s * n},${n})$ and $(${2 * s * n},${-n})$`,
    steps: [m(`2x${S}y${S}x\\,${Y}+2y\\,${Y}=0`, 'Differentiate every term, with the product rule on $xy$.'), m(`${Y}=\\dfrac{${s > 0 ? '-(2x+y)' : 'y-2x'}}{${s > 0 ? 'x+2y' : '2y-x'}}`, `Collect the $${Y}$ terms, factorise and divide.`), m(`\\text{Horizontal: }\\ y=${-2 * s}x`, 'The top is 0.'), m(`x^2-2x^2+4x^2=3x^2=${K}\\ \\Rightarrow\\ x=\\pm${n}`, `The point is on the curve, so substitute. Then use $y=${-2 * s}x$.`), m(`\\text{Vertical: }\\ x=${-2 * s}y`, 'The bottom is 0.'), m(`3y^2=${K}\\ \\Rightarrow\\ y=\\pm${n}`, `Substitute as before. Then use $x=${-2 * s}y$.`)] };
} },
{ id: 'given-gradient', section: 'given', name: 'Find points on a circle with a given gradient', level: 3, make(r) {
  const h = r.nz(-5, 5), k = r.nz(-5, 5), g = r.pick([-4, -3, -2, 2, 3, 4]), s = r.int(1, 4), c = s * s * (g * g + 1) - h * h - k * k;
  const P = [[h + g * s, k - s], [h - g * s, k + s]]; for (const [x, y] of P) must(x * x + y * y - 2 * h * x - 2 * k * y === c && near(-(x - h) / (y - k), g), 'circle');
  const e = h + g * k, xy = sum([[-g, 'y'], [e, '']]), Q = k * k - s * s;
  return { q: `Find the points on $${sum([[1, 'x^2'], [1, 'y^2'], [-2 * h, 'x'], [-2 * k, 'y']])}=${c}$ where the tangent has gradient ${g}.`, a: `$(${P[0]})$ and $(${P[1]})$`,
    steps: [m(`2x+2y\\,${Y}${sum([[1, '#'], [-2 * h, ''], [-2 * k, Y]]).slice(1)}=0`, 'Differentiate every term. The constant gives 0.'), m(`${sum([[2, 'x'], [2 * g, 'y'], [-2 * h - 2 * k * g, '']])}=0`, `Put $${Y}=${g}$.`), m(`x=${xy}`, 'Divide by 2 and rearrange.'), m(`${sum([[1, 'y^2'], [-2 * k, 'y'], [Q, '']])}=0`, `Substitute for $x$ in the circle, expand, collect and divide by ${g * g + 1}.`), m(`y=${k - s}\\ \\text{ or }\\ y=${k + s}`, 'Solve the quadratic.'), m(`(${P[0]}),\\quad(${P[1]})`, `Find each $x$ from $x=${xy}$, not from the circle.`)] };
} },
{ id: 'meets-again', section: 'again', name: 'Find where a tangent meets the curve again', level: 3, make(r) {
  let c, p; do { c = r.int(-6, 6); p = r.nz(-3, 3); } while (c === p * p || c === -3 * p * p || c === 3 * p * p);
  const [N, D] = red(3 * p * p + c, 2 * p), K = (p ** 3 + c * p) * D - N * p * p; // Dy = Nx + K
  const [qn, qd] = red(c - p * p, 2 * p), q = qn / qd; must(near(D * (q ** 3 + c * q), N * q * q + K) && !near(q, p), 'second point');
  for (const v of [2, 5]) must(near(D * (v ** 3 + c * v) - N * v * v - K, D * (v - p) ** 2 * (v - q)), 'factorised');
  const xq = [qn * qn, qd * qd], yq = [qn ** 3 + c * qn * qd * qd, qd ** 3], f = sum([[1, 't'], [-p, '']]), last = sum([[D, 't'], [-D * q, '']]); must(Number.isInteger(D * q), 'integer factor');
  return { q: `A curve has $x=t^2$, $y=${sum([[1, 't^3'], [c, 't']])}$. The tangent at $t=${p}$ is $${sum([[D, 'y']])}=${sum([[N, 'x'], [K, '']])}$. Find the exact coordinates of the point where it meets the curve again.`, a: `$${pt(fr(...xq), fr(...yq))}$`,
    steps: [m(`${D === 1 ? sum([[1, 't^3'], [c, 't']]) : `${D}\\left(${sum([[1, 't^3'], [c, 't']])}\\right)`}=${sum([[N, 't^2'], [K, '']])}`, 'The point is on the curve and on the line, so substitute.'), m(`${sum([[D, 't^3'], [-N, 't^2'], [D * c, 't'], [-K, '']])}=0`, 'Collect on one side.'), m(`(${f})^2(${last})=0`, `The line is a tangent at $t=${p}$, so $(${f})$ is a factor twice. The $t^3$ and constant terms fix the last bracket.`), m(`t=${fr(qn, qd)}`, 'The other root gives the new point.'), m(`x=${fr(...xq)},\\qquad y=${fr(...yq)}`, 'Put this $t$ into the original equations.')] };
} },
{ id: 'path', section: 'modelling', name: 'Find the path and greatest height of a ball', level: 2, make(r) {
  const a = r.int(2, 9), b = r.pick([10, 20, 30]), h = r.int(1, 9), T = b / 10, H = h + b * T - 5 * T * T; must(near(b - 10 * T, 0) && H > h + b * (T - 0.1) - 5 * (T - 0.1) ** 2, 'top');
  const path = sum([[h, ''], [[b, a], 'x'], [[-5, a * a], 'x^2']]);
  must(near(h + b / a * 3 - 5 / a / a * 9, h + b * (3 / a) - 5 * (3 / a) ** 2), 'path');
  return { q: `A ball has position $x=${a}t$, $y=${h}+${b}t-5t^2$ in metres, $t$ seconds after it is thrown. $y$ is its height. Find the equation of its path and its greatest height.`, a: `$y=${path}$, and ${H} m`,
    steps: [m(`t=\\dfrac{x}{${a}}`, 'Make $t$ the subject of the simpler equation.'), m(`y=${h}+${b}\\left(\\dfrac{x}{${a}}\\right)-5\\left(\\dfrac{x}{${a}}\\right)^2`, 'Replace every $t$.'), m(`y=${path}`, `Tidy each fraction. $${a}^2=${a * a}$.`), m(`${YT}=${b}-10t=0\\ \\Rightarrow\\ t=${T}`, 'At the greatest height, $y$ is not changing for an instant.'), m(`y=${h}+${b * T}-${5 * T * T}=${H}`, 'Put this time into the height.')] };
} },
{ id: 'rates', section: 'modelling', name: 'Connect two rates of change', level: 3, make(r) {
  let [p, q, z] = r.pick([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [7, 24, 25], [9, 12, 15]]); if (r.pick([true, false])) [p, q] = [q, p]; const v = r.int(2, 9), [n, d] = red(p * v, q); must(p * p + q * q === z * z && near(2 * p * v - 2 * q * n / d, 0), 'rate');
  return { q: `A straight rod ${z} m long has one end on a horizontal floor and the other on a vertical wall. The lower end slides away from the wall at $${v}\\ \\mathrm{cm\\,s^{-1}}$. Find how fast the upper end is moving when the lower end is ${p} m from the wall.`, a: `The upper end moves down at $${fr(n, d)}\\ \\mathrm{cm\\,s^{-1}}$`,
    steps: [t('Let the lower end be $x$ m from the wall and the upper end be $y$ m above the floor.', 'Name both changing lengths.'), m(`x^2+y^2=${z * z}`, 'Pythagoras. The length of the rod does not change.'), m(`2x\\,${XT}+2y\\,${YT}=0`, 'Differentiate with respect to $t$, using the chain rule on both.'), m(`x=${p}:\\quad y=\\sqrt{${z * z}-${p * p}}=${q}`, 'Put in numbers only after differentiating.'), m(`2(${p})(${v})+2(${q})\\,${YT}=0`, 'You can keep the rates in cm per second. The metres in $x$ and $y$ appear in both terms, so they cancel.'), m(`${YT}=${fr(-n, d)}`, 'Negative means the height is decreasing.')] };
} },
{ id: 'param-area', section: 'area', name: 'Find an area under a parametric curve', level: 3, make(r) {
  if (r.pick([true, false])) {
    const p = r.int(1, 3), q = p + r.int(1, 3), k = r.int(2, 6) , a = r.pick([2, 4, 6]), A = a * k * (q * q - p * p) / 2, x1 = [k, q], x2 = [k, p];
    let s = 0; const n = 2000, X1 = k / q, w = (k / p - X1) / n; for (let i = 0; i < n; i++) { const x = X1 + (i + 0.5) * w; s += a * (k / x) ** 3 * w; } must(Math.abs(s - A) < 1e-3 * A, 'area');
    return { q: `A curve has $x=\\dfrac{${k}}{t}$, $y=${a}t^3$ for $t>0$. Find the area between the curve and the $x$-axis from $x=${fr(...x1)}$ to $x=${fr(...x2)}$.`, a: `$${A}$`,
      steps: [m(`${XT}=-\\dfrac{${k}}{t^2}`, `$${k}t^{-1}$ differentiates to $-${k}t^{-2}$.`), m(`x=${fr(...x1)}\\Rightarrow t=${q},\\qquad x=${fr(...x2)}\\Rightarrow t=${p}`, 'Change each limit. The left end has the larger $t$, because $x$ falls as $t$ rises.'), m(`\\int_{${q}}^{${p}}${a}t^3\\left(-\\dfrac{${k}}{t^2}\\right)${DT}`, `Replace $\\mathrm{d}x$. Keep the left end at the bottom.`), m(`=\\int_{${p}}^{${q}}${a * k}t${DT}`, 'Swapping the limits cancels the minus sign.'), m(`=\\Big[${a * k / 2}t^2\\Big]_{${p}}^{${q}}=${A}`, 'Integrate, then top limit minus bottom limit.')] };
  }
  const a = 3 * r.int(1, 3), b = r.int(1, 6), p = r.int(0, 2), q = p + r.int(1, 2), F = v => 2 * a / 3 * v ** 3 + b * v * v, A = F(q) - F(p);
  let s = 0; const n = 4000, w = (q * q - p * p) / n; for (let i = 0; i < n; i++) s += (a * Math.sqrt(p * p + (i + 0.5) * w) + b) * w; must(Math.abs(s - A) < 1e-3 * A, 'area');
  return { q: `A curve has $x=t^2$, $y=${a}t+${b}$ for $t\\ge0$. Find the area between the curve and the $x$-axis from $x=${p * p}$ to $x=${q * q}$.`, a: `$${A}$`,
    steps: [m(`${XT}=2t`, 'You need this to replace $\\mathrm{d}x$.'), m(`x=${p * p}\\Rightarrow t=${p},\\qquad x=${q * q}\\Rightarrow t=${q}`, 'Change each limit, using $t\\ge0$ to choose the root.'), m(`\\int_{${p}}^{${q}}(${a}t+${b})(2t)${DT}`, `$\\int y\\,\\mathrm{d}x$ becomes $\\int y\\,${XT}${DT}$.`), m(`=\\int_{${p}}^{${q}}\\left(${2 * a}t^2+${2 * b}t\\right)${DT}`, 'Expand the bracket.'), m(`=\\Big[${sum([[2 * a / 3, 't^3'], [b, 't^2']])}\\Big]_{${p}}^{${q}}=${A}`, 'Integrate, then top limit minus bottom limit.')] };
} },
];
