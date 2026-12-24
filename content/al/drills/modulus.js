// Fresh-number practice for "The modulus function". Every answer is computed and tested inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[-1,'y'],[4,'']]) -> 3x^2-y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const lin = (a, b, v = 'x') => sum([[a, v], [b, '']]);
const quad = (a, b, c, v = 'x') => sum([[a, v + '^2'], [b, v], [c, '']]);
const br = v => (v < 0 ? `(${v})` : `${v}`);
const pm = v => (v < 0 ? `-${-v}` : `+${v}`);
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const until = (f, ok) => { for (let i = 0; i < 5000; i++) { const v = f(); if (ok(v)) return v; } throw Error('no numbers found'); };
const signed = (n, d = 1) => (n < 0 ? '' : '+') + fr(n, d);
const abs = Math.abs;

module.exports = [
{ id: 'values', section: 'meaning', name: 'Find the possible values of a modulus', level: 1, make(r) {
  const [k, a, b] = until(() => [r.int(2, 6), r.int(2, 5), r.nz(-9, 9)], ([k, a, b]) => a * k + b && a * k - b);
  const p = a * k + b, q = -a * k + b, A = [...new Set([abs(p), abs(q)])]; must(A.length === 2, 'two values');
  return { q: `Given that $|x|=${k}$, find the possible values of $|${lin(a, b)}|$.`, a: `${A[0]} or ${A[1]}`,
    steps: [m(`x=${k}\\ \\text{ or }\\ x=-${k}`, `Both numbers are ${k} away from 0.`), m(`|${a}(${k})${pm(b)}|=|${p}|=${abs(p)}`, 'Work inside the bars first.'), m(`|${a}(-${k})${pm(b)}|=|${q}|=${abs(q)}`, 'Then make the answer positive.')] };
} },
{ id: 'integer', section: 'meaning', name: 'Greatest and least modulus for an integer', level: 2, make(r) {
  const [k, a, b] = until(() => [r.int(4, 9), r.int(2, 5), r.nz(-9, 9)], ([k, a, b]) => b % a !== 0 && abs(b) < a * k);
  const all = []; for (let n = -k; n <= k; n++) all.push(abs(a * n + b)); const M = Math.max(...all), mn = Math.min(...all), z = -b / a, lo = Math.floor(z), hi = lo + 1;
  must(M === a * k + abs(b) && mn === Math.min(abs(a * lo + b), abs(a * hi + b)), 'extremes');
  return { q: `$n$ is an integer and $|n|\\le${k}$. Find the greatest and least values of $|${lin(a, b, 'n')}|$.`, a: `Greatest ${M}, least ${mn}`,
    steps: [m(`-${k}\\le n\\le${k}`, 'Negative values are allowed too.'), m(`n=${k}:\\ |${a * k + b}|=${abs(a * k + b)}\\qquad n=-${k}:\\ |${-a * k + b}|=${abs(-a * k + b)}`, 'The greatest is at one of the two ends, so test both.'), m(`${lin(a, b, 'n')}=0\\ \\Rightarrow\\ n=${fr(-b, a)}`, 'This is not an integer, so 0 is not possible.'), m(`n=${lo}:\\ |${a * lo + b}|=${abs(a * lo + b)}\\qquad n=${hi}:\\ |${a * hi + b}|=${abs(a * hi + b)}`, 'Test the integers on each side.')] };
} },
{ id: 'v-axes', section: 'graph', name: 'Find the key points and arms of a V', level: 1, make(r) {
  const a = r.int(1, 5), b = r.nz(-9, 9), v = -b / a; must(near(a * v + b, 0), 'vertex');
  return { q: `State where $y=|${lin(a, b)}|$ meets each axis. Write each arm as an equation without the bars.`, a: `$\\left(${fr(-b, a)},\\ 0\\right)$ and $(0,\\ ${abs(b)})$. $y=${lin(a, b)}$ for $x\\ge${fr(-b, a)}$, and $y=${lin(-a, -b)}$ for $x<${fr(-b, a)}$.`,
    steps: [m(`${lin(a, b)}=0\\ \\Rightarrow\\ x=${fr(-b, a)}`, 'The vertex is where the inside is 0.'), m(`x=0:\\ y=|${b}|=${abs(b)}`, 'The height is positive.'), m(`x\\ge${fr(-b, a)}:\\ y=${lin(a, b)}`, 'The inside is not negative, so the bars change nothing.'), m(`x<${fr(-b, a)}:\\ y=-(${lin(a, b)})=${lin(-a, -b)}`, 'The inside is negative, so change every sign.')] };
} },
{ id: 'v-constants', section: 'move', name: 'Find a, b and c from the graph', level: 2, make(r) {
  const a = r.int(2, 6), h = r.int(1, 5), c = r.nz(-6, 6), b = a * h, y0 = b + c; must(abs(a * h - b) + c === c && abs(-b) + c === y0, 'fits');
  return { q: `The graph of $y=|ax-b|+c$, where $a$ and $b$ are positive, has its vertex at $(${h},${c})$ and passes through $(0,${y0})$. Find $a$, $b$ and $c$.`, a: `$a=${a}$, $b=${b}$, $c=${c}$`,
    steps: [m(`c=${c}`, 'The modulus is 0 at the vertex, so the height there is $c$.'), m(`|-b|${pm(c)}=${y0}\\ \\Rightarrow\\ b=${b}`, 'Put in $x=0$. Since $b$ is positive, $|-b|=b$.'), m(`${h === 1 ? '' : h}a-${b}=0\\ \\Rightarrow\\ a=${a}`, 'The inside is 0 at the vertex.')] };
} },
{ id: 'v-transform', section: 'move', name: 'Describe two transformations of a V', level: 3, make(r) {
  const [p, a, q] = until(() => [r.int(1, 6), r.int(2, 5), r.int(2, 12)], ([p, a, q]) => q > p), d = q - p;
  must(near((p + d) / a, q / a), 'vertex');
  return { q: `Give two transformations, in order, that change $y=|x-${p}|$ into $y=|${a}x-${q}|$.`, a: `Translation of ${d} in the positive $x$-direction, then a stretch in the $x$-direction, scale factor $\\frac{1}{${a}}$.`,
    steps: [m(`|(x-${d})-${p}|=|x-${q}|`, `Get the $-${q}$ first. Replacing $x$ by $x-${d}$ moves the graph ${d} to the right.`), m(`|x-${q}|\\to|${a}x-${q}|`, `Replacing $x$ by $${a}x$ divides every $x$-coordinate by ${a}.`), m(`\\text{vertex: }${p}\\to${q}\\to${fr(q, a)}`, `Check with the vertex. The inside $${a}x-${q}$ is 0 there.`)] };
} },
{ id: 'equals', section: 'number', name: 'Solve a modulus equal to a number', level: 1, make(r) {
  const a = r.int(2, 6), b = r.nz(-9, 9), k = until(() => r.int(1, 15), v => v !== abs(b)), x1 = (k - b) / a, x2 = (-k - b) / a; must(near(abs(a * x1 + b), k) && near(abs(a * x2 + b), k), 'roots');
  return { q: `Solve $|${lin(a, b)}|=${k}$.`, a: `$x=${fr(k - b, a)}$ or $x=${fr(-k - b, a)}$`,
    steps: [m(`${lin(a, b)}=${k}\\ \\text{ or }\\ ${lin(a, b)}=-${k}`, `The inside is ${k} away from 0, on either side.`), m(`${a}x=${k - b}\\ \\Rightarrow\\ x=${fr(k - b, a)}`, 'First case.'), m(`${a}x=${-k - b}\\ \\Rightarrow\\ x=${fr(-k - b, a)}`, 'Second case.')] };
} },
{ id: 'both-sides', section: 'both', name: 'Solve an equation with a modulus on each side', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.int(2, 5), r.nz(-7, 7), r.int(1, 4), r.nz(-7, 7)], ([a, b, c, d]) => a > c && a * d !== b * c && b !== d && b !== -d);
  const A = a * a - c * c, B = 2 * (a * b - c * d), K = b * b - d * d, n1 = d - b, d1 = a - c, n2 = -d - b, d2 = a + c;
  for (const x of [n1 / d1, n2 / d2]) must(near(abs(a * x + b), abs(c * x + d)) && abs(A * x * x + B * x + K) < 1e-7, 'roots');
  return { q: `Solve $|${lin(a, b)}|=|${lin(c, d)}|$.`, a: `$x=${fr(n1, d1)}$ or $x=${fr(n2, d2)}$`,
    steps: [m(`(${lin(a, b)})^2=(${lin(c, d)})^2`, 'Both sides are distances, so you can square them.'), m(`${quad(a * a, 2 * a * b, b * b)}=${quad(c * c, 2 * c * d, d * d)}`, 'Each square has three terms.'), m(`${quad(A, B, K)}=0`, 'Take everything to one side.'), m(`x=${fr(n1, d1)}\\ \\text{ or }\\ x=${fr(n2, d2)}`, 'Solve the quadratic.'), m(`${lin(a, b)}=${lin(c, d)}\\quad\\text{or}\\quad ${lin(a, b)}=${lin(-c, -d)}`, 'As a check, these two linear equations give the same answers.')] };
} },
{ id: 'false-root', section: 'false', name: 'Solve a modulus equal to a line', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.int(1, 3), r.nz(-8, 8), r.int(2, 5), r.nz(-8, 8)], ([a, b, c, d]) => { if (c <= a || a * d === b * c) return false; const x1 = (b - d) / (c - a), x2 = (-b - d) / (c + a); return x1 !== x2 && (c * x1 + d > 0) !== (c * x2 + d > 0) && c * x1 + d && c * x2 + d; });
  const R = [[b - d, c - a], [-b - d, c + a]], ok = R.findIndex(([n, e]) => c * n / e + d > 0), G = R[ok], B = R[1 - ok], x = G[0] / G[1], val = ([n, e]) => fr(c * n + d * e, e);
  must(near(abs(a * x + b), c * x + d) && !near(abs(a * B[0] / B[1] + b), c * B[0] / B[1] + d), 'one root');
  return { q: `Solve $|${lin(a, b)}|=${lin(c, d)}$.`, a: `$x=${fr(...G)}$ only`,
    steps: [m(`${lin(a, b)}=${lin(c, d)}\\ \\Rightarrow\\ x=${fr(...R[0])}`, 'First case.'), m(`${lin(-a, -b)}=${lin(c, d)}\\ \\Rightarrow\\ x=${fr(...R[1])}`, 'Second case. Every sign inside changes.'), m(`x=${fr(...G)}:\\quad ${lin(c, d)}=${val(G)}`, 'This is positive, so the answer stands.'), m(`x=${fr(...B)}:\\quad ${lin(c, d)}=${val(B)}`, 'This is negative. A modulus cannot be negative, so reject this value.')] };
} },
{ id: 'between', section: 'less', name: 'Solve |ax + b| < k', level: 1, make(r) {
  const a = r.int(2, 5), b = r.nz(-9, 9), k = until(() => r.int(1, 12), v => v !== abs(b)), inc = r.pick([true, false]), s = inc ? '\\le' : '<', lo = (-k - b) / a, hi = (k - b) / a, mid = (lo + hi) / 2;
  must(abs(a * mid + b) < k && abs(a * (hi + 1) + b) > k && abs(a * (lo - 1) + b) > k, 'interval');
  return { q: `Solve $|${lin(a, b)}|${s}${k}$.`, a: `$${fr(-k - b, a)}${s} x${s}${fr(k - b, a)}$`,
    steps: [m(`-${k}${s}${lin(a, b)}${s}${k}`, 'Close to 0 means between.'), m(`${-k - b}${s}${a}x${s}${k - b}`, `${b > 0 ? 'Subtract' : 'Add'} ${abs(b)} ${b > 0 ? 'from' : 'to'} all three parts.`), m(`${fr(-k - b, a)}${s} x${s}${fr(k - b, a)}`, `Divide all three parts by ${a}.`)] };
} },
{ id: 'outside', section: 'less', name: 'Solve |b − ax| > k', level: 2, make(r) {
  const a = r.int(2, 5), b = r.int(1, 9), k = until(() => r.int(1, 12), v => v !== b), lo = (b - k) / a, hi = (b + k) / a; must(abs(b - a * (hi + 1)) > k && abs(b - a * (lo - 1)) > k && abs(b - a * (lo + hi) / 2) < k, 'outside');
  return { q: `Solve $|${b}-${a}x|>${k}$. Give your answer in set notation.`, a: `$\\left\\{x:x<${fr(b - k, a)}\\right\\}\\cup\\left\\{x:x>${fr(b + k, a)}\\right\\}$`,
    steps: [m(`|${b}-${a}x|=|${a}x-${b}|`, 'Turn it round so that you never divide by a negative.'), m(`${a}x-${b}<-${k}\\ \\text{ or }\\ ${a}x-${b}>${k}`, 'Further from 0 means outside, in two pieces.'), m(`x<${fr(b - k, a)}\\ \\text{ or }\\ x>${fr(b + k, a)}`, `Add ${b}, then divide by ${a}.`), m(`\\left\\{x:x<${fr(b - k, a)}\\right\\}\\cup\\left\\{x:x>${fr(b + k, a)}\\right\\}`, 'The sign $\\cup$ means “in one or the other”.')] };
} },
{ id: 'hence-root', section: 'less', name: 'Use an inequality again with √n', level: 3, make(r) {
  const lo = r.int(1, 5), hi = lo + r.int(1, 2), b = lo + hi, k = hi - lo, N = []; for (let n = 1; n < 60; n++) if (abs(2 * Math.sqrt(n) - b) < k - 1e-9) N.push(n);
  must(N[0] === lo * lo + 1 && N.at(-1) === hi * hi - 1 && N.length === hi * hi - lo * lo - 1, 'integers');
  return { q: `Solve $|2x-${b}|<${k}$. Hence find how many integers $n$ satisfy $\\left|2\\sqrt n-${b}\\right|<${k}$.`, a: `$${lo}<x<${hi}$, and there are ${N.length} integers, from ${N[0]} to ${N.at(-1)}.`,
    steps: [m(`-${k}<2x-${b}<${k}\\ \\Rightarrow\\ ${lo}<x<${hi}`, `Add ${b}, then divide by 2.`), m(`${lo}<\\sqrt n<${hi}`, '$\\sqrt n$ is where $x$ was.'), m(`${lo * lo}<n<${hi * hi}`, 'Square all three parts. They are all positive.'), m(`n=${N[0]}\\ \\text{ to }\\ ${N.at(-1)},\\ \\text{ so }${hi * hi}-${lo * lo}-1=${N.length}`, 'The end values are not included.')] };
} },
{ id: 'two-mods', section: 'two-sides', name: 'Solve |…| ≤ |…|', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.int(1, 2), r.nz(-6, 6), r.int(2, 4), r.nz(-6, 6)], ([a, b, c, d]) => c > a && a * d !== b * c && b !== d && b !== -d);
  const A = c * c - a * a, B = 2 * (c * d - a * b), K = d * d - b * b, R = [[b - d, c - a], [-b - d, c + a]].sort((p, q) => p[0] / p[1] - q[0] / q[1]), v = R.map(p => p[0] / p[1]), le = r.pick([true, false]);
  const T = x => abs(a * x + b) <= abs(c * x + d); must(v[0] < v[1] && T(v[0] - 1) && T(v[1] + 1) && !T((v[0] + v[1]) / 2), 'pieces');
  const s = le ? '\\le' : '>', ans = le ? `x\\le${fr(...R[0])}\\ \\text{ or }\\ x\\ge${fr(...R[1])}` : `${fr(...R[0])}<x<${fr(...R[1])}`;
  return { q: `Solve $|${lin(a, b)}|${s}|${lin(c, d)}|$.`, a: `$${ans}$`,
    steps: [m(`(${lin(a, b)})^2${s}(${lin(c, d)})^2`, 'Both sides are distances, so squaring keeps the order.'), m(`${quad(a * a, 2 * a * b, b * b)}${s}${quad(c * c, 2 * c * d, d * d)}`, 'Expand to three terms each.'), m(`${quad(A, B, K)}${le ? '\\ge' : '<'}0`, 'Collect on the side where $x^2$ is positive.'), m(`x=${fr(...R[0])},\\qquad x=${fr(...R[1])}`, 'These are the critical values, where the quadratic is 0.'), m(ans, le ? 'The U-shape is on or above the axis outside its roots. Use “or”.' : 'The U-shape is below the axis between its roots.')] };
} },
{ id: 'mod-line', section: 'line-side', name: 'Solve a modulus against a line', level: 3, make(r) {
  const [a, p, q] = until(() => [r.int(2, 4), r.int(-5, 5), r.int(-4, 9)], ([a, p, q]) => { const B = ((a - 1) * q + (a + 1) * p) / 2, C = (a - 1) * q - B; return p < q && Number.isInteger(B) && B && C && B / a > p && B / a < q && p + C > 0; });
  // |ax-b| = x+c at q (right arm) and p (left arm): aq-b=q+c, b-ap=p+c
  const b = ((a - 1) * q + (a + 1) * p) / 2, c = (a - 1) * q - b; const gt = r.pick([true, false]);
  const f = x => abs(a * x - b) > x + c; must(near(abs(a * q - b), q + c) && near(abs(a * p - b), p + c) && f(p - 1) && f(q + 1) && !f((p + q) / 2), 'pieces');
  const V = lin(a, -b), Ln = lin(1, c), ans = gt ? `\\{x:x<${p}\\}\\cup\\{x:x>${q}\\}` : `\\{x:${p}<x<${q}\\}`;
  return { q: `Solve $|${V}|${gt ? '>' : '<'}${Ln}$. Give your answer in set notation.`, a: `$${ans}$`,
    steps: [t(`Sketch $y=|${V}|$ and $y=${Ln}$.`, `You want where the V is ${gt ? 'above' : 'below'} the line. Squaring is not safe, because the right side can be negative.`), m(`${V}=${Ln}\\ \\Rightarrow\\ x=${q}`, 'Right arm.'), m(`${lin(-a, b)}=${Ln}\\ \\Rightarrow\\ x=${p}`, 'Left arm, with both signs changed.'), m(ans, gt ? 'The V is above the line on the outside of the two crossings.' : 'The V is below the line between the two crossings.')] };
} },
{ id: 'two-crossings', section: 'letters', name: 'Find when a line crosses a V twice', level: 3, make(r) {
  const m0 = r.int(2, 5), h = r.int(1, 4), k = r.int(1, m0 * h - 1), b = m0 * h, n = a => { let c = 0; const x1 = (b + k) / (m0 - a), x2 = (b - k) / (m0 + a); if (a !== m0 && x1 >= h - 1e-9) c++; if (a !== -m0 && x2 < h - 1e-9) c++; return c; };
  const e = -k / h; must(n((e + m0) / 2) === 2 && n(e - 0.1) < 2 && n(m0 + 0.1) < 2 && n(e) === 1 && n(m0) === 1, 'count');
  return { q: `The line $y=ax+${k}$ meets $y=|${m0}x-${b}|$ at two distinct points. Find the possible values of $a$.`, a: `$${fr(-k, h)}<a<${m0}$`,
    steps: [t(`The line always goes through $(0,${k})$. The V has its vertex at $(${h},0)$ and meets the $y$-axis at $(0,${b})$, which is higher.`, 'Sketch the V and imagine turning the line.'), m(`a<${m0}`, `If $a=${m0}$ the line is parallel to the right arm and never meets it.`), m(`0=${h === 1 ? '' : h}a+${k}\\ \\Rightarrow\\ a=${fr(-k, h)}`, 'This line passes through the vertex and meets the V once.'), m(`${fr(-k, h)}<a<${m0}`, 'Leave out both end values, because each gives only one crossing.')] };
} },
{ id: 'x-mod', section: 'products', name: 'Solve x|x − p| = −k', level: 3, make(r) {
  const p = r.int(1, 8), s = r.int(1, 6), k = s * (s + p), o = p + s; must(-s * abs(-s - p) === -k && o * abs(o - p) !== -k && s * s + p * s - k === 0, 'root');
  return { q: `Solve $x|x-${p}|=-${k}$.`, a: `$x=-${s}$`,
    steps: [t('The modulus is not negative and the product is negative, so $x<0$.', 'Find the sign of $x$ before you remove the bars.'), m(`|x-${p}|=${p}-x`, `When $x<0$, $x-${p}$ is negative, so change its signs.`), m(`x(${p}-x)=-${k}\\ \\Rightarrow\\ ${quad(1, -p, -k)}=0`, 'Expand and rearrange.'), m(`(${lin(1, -o)})(${lin(1, s)})=0\\ \\Rightarrow\\ x=${o}\\ \\text{ or }\\ x=-${s}`, 'Factorise.'), m(`x=-${s}`, `Reject ${o}, because we need $x<0$.`)] };
} },
{ id: 'arm-inverse', section: 'remove', name: 'Find the inverse of one arm', level: 2, make(r) {
  const a = r.int(2, 6), h = r.int(1, 6), b = a * h, right = r.pick([true, false]), x0 = right ? h + 2 : h - 2, y0 = abs(a * x0 - b), inv = y => (right ? (y + b) / a : (b - y) / a); must(near(inv(y0), x0), 'inverse');
  const e = right ? lin(a, -b) : `${b}-${a}x`, top = v => (right ? `${v}+${b}` : `${b}-${v}`), G = '\\mathrm{g}';
  return { q: `$${G}(x)=|${a}x-${b}|$ for $x${right ? '\\ge' : '\\le'}${h}$. Find $${G}^{-1}(x)$ and its domain.`, a: `$${G}^{-1}(x)=\\dfrac{${top('x')}}{${a}}$ for $x\\ge0$`,
    steps: [m(`x${right ? '\\ge' : '\\le'}${h}\\ \\Rightarrow\\ ${a}x-${b}${right ? '\\ge' : '\\le'}0`, 'The domain gives the sign of the inside.'), m(`${G}(x)=${e}`, right ? 'The bars change nothing here.' : 'The inside is not positive, so change every sign.'), m(`y=${e}\\ \\Rightarrow\\ x=\\dfrac{${top('y')}}{${a}}`, 'Make $x$ the subject.'), m(`${G}^{-1}(x)=\\dfrac{${top('x')}}{${a}},\\quad x\\ge0`, `The outputs of $${G}$ start at 0. Test: $${G}(${x0})=${y0}$ and $${G}^{-1}(${y0})=${x0}$.`)] };
} },
];
