// Fresh-number practice for "Lines and circles". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const br = v => (v < 0 ? `(${v})` : `${v}`);
const fac = (v, p) => (p ? `(${sum([[1, v], [-p, '']])})` : v);
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const pt = (a, b) => `(${a},${b})`;
const sq = (v, a) => (a ? `(${sum([[1, v], [-a, '']])})^2` : `${v}^2`);
const circ = (a, b, k) => `${sq('x', a)}+${sq('y', b)}=${k}`;
const surd = n => { let s = 1, k = n; for (let i = 2; i * i <= k; i++) while (k % (i * i) === 0) { k /= i * i; s *= i; } return k === 1 ? `${s}` : `${s === 1 ? '' : s}\\sqrt{${k}}`; };
// ax+by=c with no common factor and a positive first coefficient
const line = (a, b, c) => { const g = gcd(gcd(a, b), c) * (a < 0 || (a === 0 && b < 0) ? -1 : 1); a /= g; b /= g; c /= g; return { a, b, c: c || 0, s: `${sum([[a, 'x'], [b, 'y']])}=${c || 0}` }; };
const sign = v => (v < 0 ? '-' : '+');
const HYP = [[3, 4], [6, 8], [5, 12], [8, 15], [1, 2], [2, 3], [1, 3], [2, 4], [1, 4], [3, 5], [2, 5], [3, 6]];
const step = r => { let [u, v] = r.pick(HYP); if (r.pick([true, false])) [u, v] = [v, u]; return [u * r.pick([1, -1]), v * r.pick([1, -1])]; };

module.exports = [
{ id: 'missing-coordinate', section: 'gradient', name: 'Find a missing coordinate from a gradient', level: 1, make(r) {
  const x1 = r.nz(-6, 6), y1 = r.nz(-8, 8), M = r.pick([-5, -4, -3, -2, 2, 3, 4, 5]), d = r.nz(-5, 5), k = x1 + d, y2 = y1 + M * d; must((y2 - y1) / (k - x1) === M, 'gradient');
  return { q: `The line through $${pt(x1, y1)}$ and $${pt('k', y2)}$ has gradient $${M}$. Find $k$.`, a: `$k=${k}$`,
    steps: [m(`\\dfrac{${y2}-${br(y1)}}{k-${br(x1)}}=${M}`, 'Change in $y$ over change in $x$, both in the same order.'), m(`${y2 - y1}=${M}(${sum([[1, 'k'], [-x1, '']])})`, 'Work out the top, then multiply both sides by the bottom.'), m(`${sum([[1, 'k'], [-x1, '']])}=${d}\\ \\Rightarrow\\ k=${k}`, `Divide by $${M}$, then get $k$ alone.`)] };
} },
{ id: 'two-points', section: 'equation', name: 'Find the line through two points', level: 1, make(r) {
  let u, v; do { u = r.int(2, 8); v = r.nz(-9, 9); } while (gcd(u, v) === u); const x1 = r.nz(-6, 6), y1 = r.nz(-6, 6), x2 = x1 + u, y2 = y1 + v, L = line(v, -u, v * x1 - u * y1); must(L.a * x1 + L.b * y1 === L.c && L.a * x2 + L.b * y2 === L.c, 'on line');
  return { q: `Find the equation of the line through $${pt(x1, y1)}$ and $${pt(x2, y2)}$, in the form $ax+by=c$ with integers.`, a: `$${L.s}$`,
    steps: [m(`m=\\dfrac{${y2}-${br(y1)}}{${x2}-${br(x1)}}=${fr(v, u)}`, 'Find the gradient first, and cancel it.'), m(`${sum([[1, 'y'], [-y1, '']])}=${fr(v, u)}(${sum([[1, 'x'], [-x1, '']])})`, 'Use $y-y_1=m(x-x_1)$ with the first point.'), m(L.s, `Multiply by ${red(v, u)[1]}, expand and collect.`), m(`${L.a === 1 ? '' : L.a === -1 ? '-' : L.a + '\\times'}${br(x2)}${sign(L.b)}${Math.abs(L.b) === 1 ? '' : Math.abs(L.b) + '\\times'}${br(y2)}=${L.c}`, 'Check with the second point.')] };
} },
{ id: 'mid-and-length', section: 'segments', name: 'Find a midpoint and an exact length', level: 1, make(r) {
  const x1 = r.nz(-7, 7), y1 = r.nz(-7, 7), [u, v] = step(r), x2 = x1 + u, y2 = y1 + v, d2 = u * u + v * v; must(near(Math.hypot(x2 - x1, y2 - y1) ** 2, d2), 'length');
  return { q: `$A$ is $${pt(x1, y1)}$ and $B$ is $${pt(x2, y2)}$. Find the midpoint of $AB$ and the exact length $AB$.`, a: `Midpoint $\\left(${fr(x1 + x2, 2)},\\ ${fr(y1 + y2, 2)}\\right)$, length $${surd(d2)}$`,
    steps: [m(`\\left(\\dfrac{${x1}+${br(x2)}}2,\\ \\dfrac{${y1}+${br(y2)}}2\\right)=\\left(${fr(x1 + x2, 2)},\\ ${fr(y1 + y2, 2)}\\right)`, 'Average the coordinates.'), m(`AB^2=${br(u)}^2+${br(v)}^2=${d2}`, 'Subtract the coordinates, then use Pythagoras.'), m(`AB=\\sqrt{${d2}}${surd(d2) === `\\sqrt{${d2}}` ? '' : '=' + surd(d2)}`, 'Take the square root, and simplify it if there is a square factor.')] };
} },
{ id: 'perpendicular-line', section: 'perpendicular', name: 'Find a perpendicular line', level: 2, make(r) {
  let a, b; do { a = r.int(1, 7); b = r.nz(-7, 7); } while (gcd(a, b) > 1 || Math.abs(b) === 1 && a === 1); const c = r.nz(-9, 9), x1 = r.nz(-6, 6), y1 = r.nz(-6, 6), L = line(b, -a, b * x1 - a * y1); must(a * L.a + b * L.b === 0 && L.a * x1 + L.b * y1 === L.c, 'perp');
  return { q: `Find the line through $${pt(x1, y1)}$ that is perpendicular to $${sum([[a, 'x'], [b, 'y']])}=${c}$. Give it in the form $ax+by=c$ with integers.`, a: `$${L.s}$`,
    steps: [m(`y=${sum([[[-a, b], 'x'], [[c, b], '']])}`, `Get $y$ alone. The gradient is $${fr(-a, b)}$.`), m(`m=${fr(b, a)}`, 'Turn it upside down and change the sign.'), m(`${sum([[1, 'y'], [-y1, '']])}=${fr(b, a) === '1' ? '' : fr(b, a) === '-1' ? '-' : fr(b, a)}(${sum([[1, 'x'], [-x1, '']])})`, 'Use the point you were given.'), m(L.s, 'Clear any fraction and collect.')] };
} },
{ id: 'bisector', section: 'perpendicular', name: 'Find a perpendicular bisector', level: 2, make(r) {
  const p = r.nz(-4, 4), q = r.nz(-4, 4), mx = r.int(-5, 5), my = r.int(-5, 5), x1 = mx - p, y1 = my - q, x2 = mx + p, y2 = my + q, L = line(p, q, p * mx + q * my); const X = mx - q, Y = my + p; must(L.a * X + L.b * Y === L.c && near(Math.hypot(X - x1, Y - y1), Math.hypot(X - x2, Y - y2)), 'equidistant');
  const g = fr(-p, q);
  return { q: `Find the perpendicular bisector of the segment from $${pt(x1, y1)}$ to $${pt(x2, y2)}$, in the form $ax+by=c$ with integers.`, a: `$${L.s}$`,
    steps: [m(`\\text{midpoint}=${pt(mx, my)}`, 'Average the coordinates. The bisector goes through this point.'), m(`\\text{gradient of segment}=\\dfrac{${2 * q}}{${2 * p}}=${fr(q, p)}`, 'Change in $y$ over change in $x$.'), m(`m=${g}`, 'The two gradients multiply to $-1$.'), m(`${sum([[1, 'y'], [-my, '']])}=${g === '1' ? '' : g === '-1' ? '-' : g}${mx ? `(${sum([[1, 'x'], [-mx, '']])})` : 'x'}\\ \\Rightarrow\\ ${L.s}`, 'Use the midpoint, then tidy up.')] };
} },
{ id: 'lines-meet', section: 'meeting', name: 'Find where two lines meet', level: 1, make(r) {
  const X = r.nz(-6, 6), Y = r.nz(-6, 6), b = r.nz(-4, 4); let a, c, d; do { a = r.int(2, 5); c = r.int(2, 6); d = r.nz(-5, 5); } while (c * b + d === 0 || c * b + d === 1);
  const e1 = X - b * Y, e2 = c * X + d * Y, k = c * b + d; must(c * (e1 + b * Y) + d * Y === e2, 'solve');
  return { q: `Find where $${sum([[1, 'x'], [-b, 'y']])}=${e1}$ and $${sum([[c, 'x'], [d, 'y']])}=${e2}$ meet.`, a: `$${pt(X, Y)}$`,
    steps: [m(`x=${sum([[b, 'y'], [e1, '']])}`, 'Get $x$ alone in the first equation.'), m(`${c}(${sum([[b, 'y'], [e1, '']])})${sum([[1, ''], [d, 'y']]).slice(1)}=${e2}`, 'Put this in place of $x$ in the second.'), m(`${sum([[k, 'y'], [c * e1, '']])}=${e2}\\ \\Rightarrow\\ y=${Y}`, 'Expand, collect and solve.'), m(`x=${X}`, 'Put $y$ back into the first line.')] };
} },
{ id: 'right-triangle', section: 'meeting', name: 'Prove a right angle and find an area', level: 2, make(r) {
  let u, v; do { u = r.nz(-5, 5); v = r.nz(-5, 5); } while (gcd(u, v) > 1); const s = r.int(1, 3), t0 = r.pick([-2, -1, 1, 2]), bx = r.nz(-4, 4), by = r.nz(-4, 4), A = [bx + s * u, by + s * v], C = [bx - t0 * v, by + t0 * u], n = u * u + v * v, area = Math.abs(s * t0) * n;
  must((A[0] - bx) * (C[0] - bx) + (A[1] - by) * (C[1] - by) === 0, 'right angle'); const cross = Math.abs((A[0] - bx) * (C[1] - by) - (A[1] - by) * (C[0] - bx)); must(cross === area, 'area');
  return { q: `$A${pt(...A)}$, $B${pt(bx, by)}$ and $C${pt(...C)}$. Show that angle $ABC$ is $90^\\circ$ and find the area of triangle $ABC$.`, a: `The gradients multiply to $-1$. The area is $${fr(area, 2)}$.`,
    steps: [m(`m_{AB}=${fr(v, u)},\\qquad m_{BC}=${fr(-u, v)}`, 'Use the two lines that meet at $B$.'), m(`${fr(v, u)}\\times\\left(${fr(-u, v)}\\right)=-1`, 'So $AB$ and $BC$ are perpendicular.'), m(`AB=${surd(s * s * n)},\\qquad BC=${surd(t0 * t0 * n)}`, 'These are the base and the height.'), m(`\\text{Area}=\\dfrac12\\times${surd(s * s * n)}\\times${surd(t0 * t0 * n)}=${fr(area, 2)}`, 'Half the base times the height.')] };
} },
{ id: 'model', section: 'models', name: 'Build a linear model from two facts', level: 1, make(r) {
  const up = r.pick([true, false]), g = r.int(2, 12) * (up ? 1 : -1), t1 = r.int(1, 4), t2 = t1 + r.int(2, 5), c = up ? r.int(5, 60) : -g * t2 + r.int(5, 60), h1 = g * t1 + c, h2 = g * t2 + c, t3 = t2 + 1, h3 = g * t3 + c; must((h2 - h1) / (t2 - t1) === g && h2 > 0, 'rate');
  const hs = n => `${n} ${n === 1 ? 'hour' : 'hours'}`;
  return { q: `The depth of water in a tank, $D$ cm after $t$ hours, is modelled by $D=mt+c$. The depth is ${h1} cm after ${hs(t1)} and ${h2} cm after ${hs(t2)}. Find $m$ and $c$, and say what each means.`, a: `$m=${g}$ and $c=${c}$. The depth ${up ? 'rises' : 'falls'} by ${Math.abs(g)} cm each hour, and it was ${c} cm at the start.`,
    steps: [m(`m=\\dfrac{${h2}-${h1}}{${t2}-${t1}}=${g}`, 'The gradient between the two facts.'), m(`${h1}=${g}\\times${t1}+c\\ \\Rightarrow\\ c=${c}`, 'Put one fact into the model.'), t(`The depth ${up ? 'rises' : 'falls'} by ${Math.abs(g)} cm each hour. It was ${c} cm when $t=0$.`, 'Give the units and the direction.')] };
} },
{ id: 'average-rate', section: 'models', name: 'Find an average rate of change', level: 1, make(r) {
  const a = r.int(2, 5), b = r.nz(-6, 6), c = r.int(20, 60), t1 = r.int(1, 3), t2 = t1 + r.int(2, 5), f = v => a * v * v + b * v + c, R = (f(t2) - f(t1)) / (t2 - t1); must(R === a * (t1 + t2) + b, 'rate');
  return { q: `$N=${sum([[a, 't^2'], [b, 't'], [c, '']])}$, where $t$ is in days. Find the average rate of change of $N$ from $t=${t1}$ to $t=${t2}$.`, a: `$${R}$ per day`,
    steps: [m(`t=${t1}:\\ N=${f(t1)},\\qquad t=${t2}:\\ N=${f(t2)}`, 'Find both values of $N$.'), m(`\\dfrac{${f(t2)}-${f(t1)}}{${t2}-${t1}}=${R}`, 'Change in $N$ over change in $t$.')] };
} },
{ id: 'tariffs', section: 'models', name: 'Compare two charges with a free allowance', level: 2, make(r) {
  const h = r.int(5, 12), f = r.int(2, 4), a = r.int(3, 9), b = a + r.int(1, 4), A0 = r.int(5, 20), B0 = A0 + a * h - b * (h - f); if (B0 <= 0) return module.exports.find(d => d.id === 'tariffs').make(r); must(A0 + a * h === B0 + b * (h - f) && h > f, 'equal');
  return { q: `Firm A charges £${A0} plus £${a} a day. Firm B charges £${B0}, which includes the first ${f} days, then £${b} for each extra day. For a hire of $n$ days, where $n>${f}$, when are the costs equal?`, a: `$n=${h}$ days, when both cost £${A0 + a * h}`,
    steps: [m(`A=${A0}+${a}n`, 'Fixed charge plus rate times days.'), m(`B=${B0}+${b}(n-${f})=${sum([[b, 'n'], [B0 - b * f, '']])}`, `Only $n-${f}$ days are charged at the daily rate.`), m(`${A0}+${a}n=${sum([[b, 'n'], [B0 - b * f, '']])}\\ \\Rightarrow\\ n=${h}`, `Put the costs equal. The answer is above ${f}, so it is allowed.`)] };
} },
{ id: 'centre-point', section: 'circle', name: 'Find a circle from its centre and a point', level: 1, make(r) {
  const a = r.nz(-6, 6), b = r.nz(-6, 6), [u, v] = step(r), k = u * u + v * v; must((a + u - a) ** 2 + (b + v - b) ** 2 === k, 'on circle');
  return { q: `A circle has centre $${pt(a, b)}$ and passes through $${pt(a + u, b + v)}$. Find its equation and its exact radius.`, a: `$${circ(a, b, k)}$, radius $${surd(k)}$`,
    steps: [m(`r^2=(${a + u}-${br(a)})^2+(${b + v}-${br(b)})^2=${k}`, 'The radius is the distance from the centre to the point.'), m(circ(a, b, k), 'The signs in the brackets are opposite to the signs in the centre.'), m(`r=${surd(k)}`, 'Take the positive square root.')] };
} },
{ id: 'complete-circle', section: 'complete', name: 'Find a centre and radius by completing the square', level: 2, make(r) {
  const s = r.pick([1, 1, 2]), a2 = r.nz(-10, 10), b2 = 2 * r.nz(-5, 5), odd = a2 % 2 !== 0, a = odd ? [a2, 2] : [a2 / 2, 1], b = b2 / 2; let R; do R = r.int(2, 30); while (false); // r^2 = R + (1/4 if the x-centre is a half)
  const N = 4 * R + (odd ? 1 : 0), [Rn, Rd] = red(N, 4), c = (a2 * a2 - N) / 4 + b * b; must(Number.isInteger(c), 'integer'); must(near(a2 * a2 / 4 + b * b - c, N / 4), 'radius');
  const e = sum([[s, 'x^2'], [s, 'y^2'], [-a2 * s, 'x'], [-b2 * s, 'y'], [c * s, '']]), xs = `\\left(${sum([[1, 'x'], [[-a2, 2], '']])}\\right)^2`, rad = Rd === 1 ? surd(Rn) : `\\dfrac{${surd(N)}}2`;
  return { q: `Find the centre and radius of $${e}=0$.`, a: `Centre $\\left(${fr(a2, 2)},\\ ${b}\\right)$, radius $${rad}$`,
    steps: [...(s === 1 ? [] : [m(`${sum([[1, 'x^2'], [1, 'y^2'], [-a2, 'x'], [-b2, 'y'], [c, '']])}=0`, 'Divide every term by 2.')]), m(`${xs}-${fr(a2 * a2, 4)}+${sq('y', b)}-${b * b}${c ? sign(c) + Math.abs(c) : ''}=0`, 'Halve each middle number, then subtract its square.'), m(`${xs}+${sq('y', b)}=${fr(N, 4)}`, 'Collect the numbers on the right.'), m(`\\text{centre }\\left(${fr(a2, 2)},\\ ${b}\\right),\\quad r=${rad}`, 'Change the signs for the centre. Take the square root for the radius.')] };
} },
{ id: 'circle-condition', section: 'complete', name: 'Find when an equation is a circle', level: 2, make(r) {
  const a = r.nz(-7, 7), b = r.nz(-7, 7), R = r.int(2, 6), S = a * a + b * b, lo = S - R * R; must(S - (lo + 1) === R * R - 1 && S - lo === R * R, 'range');
  return { q: `$${sum([[1, 'x^2'], [1, 'y^2'], [-2 * a, 'x'], [-2 * b, 'y']])}+k=0$ is a circle with radius greater than ${R}. Find the possible values of $k$. What would the condition be for any circle at all?`, a: `$k<${lo}$. For any circle, $k<${S}$.`,
    steps: [m(`${sq('x', a)}-${a * a}+${sq('y', b)}-${b * b}+k=0`, 'Complete both squares.'), m(`${sq('x', a)}+${sq('y', b)}=${S}-k`, `So $r^2=${S}-k$.`), m(`${S}-k>${R * R}\\ \\Rightarrow\\ k<${lo}`, `$r>${R}$ means $r^2>${R * R}$.`), m(`${S}-k>0\\ \\Rightarrow\\ k<${S}`, 'Any circle needs $r^2>0$.')] };
} },
{ id: 'diameter', section: 'build', name: 'Find a circle from the ends of a diameter', level: 2, make(r) {
  const x1 = r.nz(-6, 6), y1 = r.nz(-6, 6), [u, v] = step(r), x2 = x1 + u, y2 = y1 + v, D2 = u * u + v * v, c = x1 * x2 + y1 * y2, e = (X, Y) => X * X + Y * Y - (x1 + x2) * X - (y1 + y2) * Y + c; must(e(x1, y1) === 0 && e(x2, y2) === 0, 'both ends'); must(near(((x1 + x2) ** 2 + (y1 + y2) ** 2) / 4 - c, D2 / 4), 'radius');
  const b = (w, n) => (n ? `\\left(${sum([[1, w], [[-n, 2], '']])}\\right)^2` : `${w}^2`);
  return { q: `$${pt(x1, y1)}$ and $${pt(x2, y2)}$ are the ends of a diameter of a circle. Find its equation, with the brackets expanded and integer coefficients.`, a: `$${sum([[1, 'x^2'], [1, 'y^2'], [-(x1 + x2), 'x'], [-(y1 + y2), 'y'], [c, '']])}=0$`,
    steps: [m(`\\text{centre}=\\left(${fr(x1 + x2, 2)},\\ ${fr(y1 + y2, 2)}\\right)`, 'The centre is the midpoint of a diameter.'), m(`d^2=${br(u)}^2+${br(v)}^2=${D2}\\ \\Rightarrow\\ r^2=\\dfrac{${D2}}4${D2 % 2 ? '' : '=' + fr(D2, 4)}`, 'Half the length means a quarter of the square.'), m(`${b('x', x1 + x2)}+${b('y', y1 + y2)}=${fr(D2, 4)}`, 'Write the equation.'), m(`${sum([[1, 'x^2'], [1, 'y^2'], [-(x1 + x2), 'x'], [-(y1 + y2), 'y'], [c, '']])}=0`, 'Expand and collect the numbers.')] };
} },
{ id: 'three-points', section: 'build', name: 'Find the circle through three points', level: 3, make(r) {
  const a = r.nz(-4, 4), b = r.nz(-4, 4), [u, v] = r.pick([[3, 4], [4, 3], [1, 2], [2, 1], [1, 3], [3, 1], [2, 3], [3, 2]]), k = u * u + v * v, A = [a + u, b + v], B = [a - u, b + v], C = [a + v, b - u]; // AB horizontal
  const mx = A[0] + C[0], my = A[1] + C[1], dx = C[0] - A[0], dy = C[1] - A[1]; must([A, B, C].every(P => (P[0] - a) ** 2 + (P[1] - b) ** 2 === k), 'on circle'); must(dx * (2 * a - mx) + dy * (2 * b - my) === 0 && dy !== 0, 'bisector');
  const flat = dx === 0, L = line(2 * dx, 2 * dy, dx * mx + dy * my); must(L.a * a + L.b * b === L.c, 'centre on bisector');
  return { q: `Find the equation of the circle through $A${pt(...A)}$, $B${pt(...B)}$ and $C${pt(...C)}$.`, a: `$${circ(a, b, k)}$`,
    steps: [m(`AB:\\ x=${a}`, '$AB$ is horizontal, so its perpendicular bisector is the vertical line through its midpoint.'), flat ? m(`AC:\\ y=${b}`, '$AC$ is vertical, so its perpendicular bisector is horizontal.') : m(`AC:\\ \\text{midpoint }\\left(${fr(mx, 2)},\\ ${fr(my, 2)}\\right),\\ \\text{gradient }${fr(dy, dx)}\\ \\Rightarrow\\ ${L.s}`, `Use the perpendicular gradient $${fr(-dx, dy)}$ through the midpoint.`), m(`\\text{centre }${pt(a, b)}`, 'The centre is on both bisectors.'), m(`r^2=${br(u)}^2+${br(v)}^2=${k}`, 'The squared distance from the centre to $A$.'), m(circ(a, b, k), 'Write the equation.')] };
} },
{ id: 'line-meets-circle', section: 'lines-circles', name: 'Find where a line meets a circle', level: 2, make(r) {
  let a, b, g, p, q; do { a = r.int(-3, 3); b = r.int(-3, 3); g = r.pick([-2, -1, 1, 2]); p = r.int(-5, 5); q = r.int(-5, 5); } while (p >= q || (1 + g * g) * (p + q) % 2 !== 0 || !Number.isInteger(((1 + g * g) * (p + q) - 2 * a + 2 * g * b) / (2 * g)));
  // the line y=gx+c with roots p, q: (1+g^2)(p+q) = 2a - 2g(c-b)
  const c = b + (2 * a - (1 + g * g) * (p + q)) / (2 * g), k = (p - a) ** 2 + (g * p + c - b) ** 2, A = 1 + g * g, f = X => (X - a) ** 2 + (g * X + c - b) ** 2 - k; must(Number.isInteger(c) && f(p) === 0 && f(q) === 0 && k > 0, 'both on circle');
  const ln = sum([[g, 'x'], [c, '']]), d2 = (q - p) ** 2 * A;
  return { q: `The line $y=${ln}$ meets the circle $${circ(a, b, k)}$ at $A$ and $B$. Find $A$, $B$ and the exact length $AB$.`, a: `$${pt(p, g * p + c)}$ and $${pt(q, g * q + c)}$, with $AB=${surd(d2)}$`,
    steps: [m(`${sq('x', a)}+${c - b ? `(${sum([[g, 'x'], [c - b, '']])})^2` : `(${sum([[g, 'x']])})^2`}=${k}`, `Put $${ln}$ in place of $y$.`), m(`${sum([[A, 'x^2'], [-A * (p + q), 'x'], [A * p * q, '']])}=0`, 'Expand and collect on one side.'), m(`${fac('x', p)}${fac('x', q)}=0\\ \\Rightarrow\\ x=${p}\\text{ or }x=${q}`, `Divide by ${A}, then factorise.`), m(`${pt(p, g * p + c)},\\quad ${pt(q, g * q + c)}`, 'Use the line to find each $y$.'), m(`AB=\\sqrt{${br(q - p)}^2+${br(g * (q - p))}^2}=${surd(d2)}`, 'Distance between the two points.')] };
} },
{ id: 'touch-or-miss', section: 'lines-circles', name: 'Find when a line touches or misses a circle', level: 3, make(r) {
  const g = r.pick([-3, -2, -1, 1, 2, 3]), A = 1 + g * g, s = r.int(1, 4), R2 = A * s * s, K = A * s; must((2 * g * K) ** 2 - 4 * A * (K * K - R2) === 0, 'touch'); const o = K + 1; must((2 * g * o) ** 2 - 4 * A * (o * o - R2) < 0, 'miss');
  return { q: `The line $y=${sum([[g, 'x']])}+k$ and the circle $x^2+y^2=${R2}$. Find the values of $k$ for which the line is a tangent, and those for which it does not meet the circle.`, a: `Tangent: $k=\\pm${K}$. No meeting: $k<${-K}$ or $k>${K}$.`,
    steps: [m(`x^2+(${sum([[g, 'x']])}+k)^2=${R2}`, 'Substitute the line into the circle.'), m(`${A}x^2${sum([[1, ''], [2 * g, 'kx']]).slice(1)}+(k^2-${R2})=0`, 'Expand and collect by powers of $x$.'), m(`(${sum([[2 * g, 'k']])})^2-${4 * A}(k^2-${R2})=${4 * A * R2}-4k^2`, 'This is $b^2-4ac$.'), m(`${4 * A * R2}-4k^2=0\\ \\Rightarrow\\ k=\\pm${K}`, 'One repeated root means a tangent.'), m(`${4 * A * R2}-4k^2<0\\ \\Rightarrow\\ k<${-K}\\text{ or }k>${K}`, 'No real roots means that the line misses the circle.')] };
} },
{ id: 'chord', section: 'chords', name: 'Find a chord from its midpoint', level: 2, make(r) {
  const a = r.nz(-5, 5), b = r.nz(-5, 5), [u, v] = r.pick([[1, 2], [2, 1], [1, 3], [3, 1], [2, 3], [-1, 2], [2, -1], [-3, 1], [1, -3], [-2, 3]]), D2 = u * u + v * v, h = r.int(1, 3), R2 = D2 + h * h * D2, M = [a + u, b + v], L = line(u, v, u * M[0] + v * M[1]);
  const P = [M[0] - h * v, M[1] + h * u]; must((P[0] - a) ** 2 + (P[1] - b) ** 2 === R2 && L.a * P[0] + L.b * P[1] === L.c, 'end on circle and line'); const g = fr(-u, v);
  return { q: `$M${pt(...M)}$ is the midpoint of a chord $AB$ of the circle $${circ(a, b, R2)}$. Find the equation of the line $AB$, and the exact length $AB$.`, a: `$${L.s}$ and $AB=${surd(4 * h * h * D2)}$`,
    steps: [m(`C${pt(a, b)},\\quad m_{CM}=${fr(v, u)}\\ \\Rightarrow\\ m_{AB}=${g}`, 'The line from the centre to the midpoint of a chord is perpendicular to the chord.'), m(`${sum([[1, 'y'], [-M[1], '']])}=${g === '1' ? '' : g === '-1' ? '-' : g}${M[0] ? `(${sum([[1, 'x'], [-M[0], '']])})` : 'x'}\\ \\Rightarrow\\ ${L.s}`, 'Use the point $M$, then tidy up.'), m(`CM^2=${br(u)}^2+${br(v)}^2=${D2}`, 'Squared distance from the centre to the chord.'), m(`AM^2=${R2}-${D2}=${R2 - D2}`, 'Pythagoras: $AM^2=r^2-CM^2$.'), m(`AB=2\\sqrt{${R2 - D2}}${surd(R2 - D2) === `\\sqrt{${R2 - D2}}` ? '' : '=' + surd(4 * h * h * D2)}`, '$AB$ is twice $AM$.')] };
} },
{ id: 'tangent-at', section: 'tangents', name: 'Find a tangent, and the length of a tangent', level: 2, make(r) {
  const a = r.nz(-5, 5), b = r.nz(-5, 5), [u, v] = step(r), k = u * u + v * v, T = [a + u, b + v], L = line(u, v, u * T[0] + v * T[1]), s = r.pick([1, 2]) , [gu, gv] = red(u, v), P = [T[0] - s * gv, T[1] + s * gu], l2 = s * s * (gu * gu + gv * gv), pc2 = (P[0] - a) ** 2 + (P[1] - b) ** 2; must(L.a * P[0] + L.b * P[1] === L.c && pc2 - k === l2, 'tangent and length'); const g = fr(-u, v);
  return { q: `The circle $${circ(a, b, k)}$ has a tangent at $T${pt(...T)}$. Find its equation. The point $P${pt(...P)}$ is on this tangent. Use the centre and the radius to find $PT$.`, a: `$${L.s}$ and $PT=${surd(l2)}$`,
    steps: [m(`C${pt(a, b)},\\quad m_{CT}=${fr(v, u)}\\ \\Rightarrow\\ m=${g}`, 'The tangent is perpendicular to the radius.'), m(`${sum([[1, 'y'], [-T[1], '']])}=${g === '1' ? '' : g === '-1' ? '-' : g}${T[0] ? `(${sum([[1, 'x'], [-T[0], '']])})` : 'x'}\\ \\Rightarrow\\ ${L.s}`, 'Use the point $T$, then tidy up.'), m(`PC^2=${br(P[0] - a)}^2+${br(P[1] - b)}^2=${pc2}`, 'Squared distance from $P$ to the centre.'), m(`PT^2=${pc2}-${k}=${l2}\\ \\Rightarrow\\ PT=${surd(l2)}`, 'The right angle is at $T$, so $PC$ is the longest side.')] };
} },
{ id: 'two-circles', section: 'two-circles', name: 'Decide how two circles meet', level: 2, make(r) {
  const [u0, v0, d] = r.pick([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15]]), u = u0 * r.pick([1, -1]), v = v0 * r.pick([1, -1]), a = r.nz(-4, 4), b = r.nz(-4, 4), ty = r.int(0, 4); let r1, r2;
  if (ty === 0) { r1 = r.int(1, d - 2); r2 = r.int(1, d - 1 - r1); } else if (ty === 1) { r1 = r.int(1, d - 1); r2 = d - r1; } else if (ty === 2) { r2 = r.int(2, d - 1); r1 = d + r.int(1 - r2 + (r2 > 1 ? 0 : 1), r2 - 1); } else if (ty === 3) { r2 = r.int(1, 6); r1 = d + r2; } else { r2 = r.int(1, 5); r1 = d + r2 + r.int(1, 4); }
  const S = r1 + r2, D = Math.abs(r1 - r2), w = ['They do not meet. Each is outside the other', 'They touch at one point, outside each other', 'They cross at two points', 'They touch at one point, one inside the other', 'They do not meet. One is inside the other'][ty];
  must([d > S, d === S, d < S && d > D, d === D, d < D][ty], 'case'); must(r1 > 0 && r2 > 0, 'radii');
  return { q: `How do the circles $${circ(a, b, r1 * r1)}$ and $${circ(a + u, b + v, r2 * r2)}$ meet?`, a: `${w}.`,
    steps: [m(`d=\\sqrt{${br(u)}^2+${br(v)}^2}=${d}`, 'The distance between the centres.'), m(`r_1+r_2=${S},\\qquad\\text{difference of radii}=${D}`, 'Take square roots to get the radii.'), t(`${['$' + d + '>' + S + '$', '$d$ equals the sum of the radii', '$' + D + '<' + d + '<' + S + '$', '$d$ equals the difference of the radii', '$' + d + '<' + D + '$'][ty]}. ${w}.`, 'Compare the three lengths.')] };
} },
];
