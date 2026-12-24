// Fresh-number practice for "Graphs and transformations". Every answer is computed and tested inside make().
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
const vec = (a, b) => `\\begin{pmatrix}${a}\\\\${b}\\end{pmatrix}`;
const F = '\\mathrm{f}';
const sfr = (n, d) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\frac{${Math.abs(n)}}{${d}}`; };

module.exports = [
{ id: 'on-both', section: 'meaning', name: 'Check that a point is on two graphs', level: 1, make(r) {
  const p = r.nz(-4, 4), q = r.nz(-9, 9), a = r.nz(-5, 5), b = q - p * p - a * p, c = p * q;
  must(p * p + a * p + b === q && c / p === q, 'on both');
  const quad = sum([[1, 'x^2'], [a, 'x'], [b, '']]);
  return { q: `Show that $(${p},${q})$ is a point where $y=${quad}$ and $xy=${c}$ meet.`, a: `Both equations are true at $(${p},${q})$, so it is on both graphs.`,
    steps: [m(`${br(p)}^2${a < 0 ? '-' : '+'}${Math.abs(a)}\\times${br(p)}${b ? (b < 0 ? '-' : '+') + Math.abs(b) : ''}=${q}`, `Put $x=${p}$ into the first equation. The result is the $y$-coordinate.`), m(`${br(p)}\\times${br(q)}=${c}`, 'Put both coordinates into the second equation.'), t('The point fits both equations, so both graphs pass through it.', 'Say what you have shown.')] };
} },
{ id: 'read-poly', section: 'polynomials', name: 'Read a sketch from a factorised polynomial', level: 1, make(r) {
  let p, q; do { p = r.nz(-4, 4); q = r.nz(-4, 4); } while (p === q); const s = r.pick([1, -1]), rep = r.pick([true, false]); let u; do u = r.nz(-5, 5); while (u === p || u === q);
  const f = v => s * (v - p) * (v - q) * (rep ? v - q : v - u), y0 = f(0), sg = s < 0 ? '-' : '';
  must(f(p) === 0 && f(q) === 0 && Math.sign(f(100)) === s && (!rep || Math.sign(f(q + 1e-3)) === Math.sign(f(q - 1e-3))), 'shape');
  const eq = `${sg}${fac('x', p)}${rep ? fac('x', q) + '^2' : fac('x', q) + fac('x', u)}`;
  return { q: `Describe a sketch of $y=${eq}$: where it meets each axis, and what its two ends do.`,
    a: `${rep ? `Crosses the $x$-axis at $${p}$ and touches it at $${q}$` : `Crosses the $x$-axis at $${[p, q, u].sort((a, b) => a - b).join('$, $')}$`}. Meets the $y$-axis at $${y0}$. ${s > 0 ? 'Down on the left, up on the right' : 'Up on the left, down on the right'}.`,
    steps: [m(`x=${p},\\quad x=${q}${rep ? '\\ \\text{(repeated)}' : `,\\quad x=${u}`}`, `Set each factor equal to 0.${rep ? ' A squared factor means the curve touches.' : ''}`), m(`x=0:\\quad y=${y0}`, 'Put 0 in place of $x$ in every bracket and multiply.'), m(`\\text{highest power: }${sg}x^3`, `Multiply the $x$ from each factor. ${s > 0 ? 'It is large and positive on the right.' : 'The minus sign turns the usual cubic shape over.'}`)] };
} },
{ id: 'poly-factorise', section: 'polynomials', name: 'Factorise a cubic, then say how it meets the x-axis', level: 2, make(r) {
  const k = r.int(0, 1), p = r.nz(-6, 6), q = r.pick([2, 3, 5, 6, 7, 8, 9]); const c = k ? [1, -2 * p, p * p] : [1, 0, -q * q];
  const f = v => v ** 3 + c[1] * v * v + c[2] * v; must(k ? f(p) === 0 : f(q) === 0 && f(-q) === 0, 'roots');
  return { q: `Where does $y=${sum([[1, 'x^3'], [c[1], 'x^2'], [c[2], 'x']])}$ cross or touch the $x$-axis?`, a: k ? `Crosses at $0$ and touches at $${p}$` : `Crosses at $-${q}$, $0$ and $${q}$`,
    steps: [m(`x\\left(${sum([[1, 'x^2'], [c[1], 'x'], [c[2], '']])}\\right)=0`, 'Every term contains $x$, so take it out.'), m(k ? `x${fac('x', p)}^2=0` : `x(x-${q})(x+${q})=0`, k ? 'The quadratic is a perfect square.' : 'The bracket is a difference of two squares.'), t(k ? `The factor $x$ gives a crossing at 0. The squared factor gives a touch at $${p}$.` : 'Three different factors give three crossings.', 'Only a squared factor touches.')] };
} },
{ id: 'cubic-from-graph', section: 'from-graph', name: 'Find a cubic from its touch, crossing and y-intercept', level: 2, make(r) {
  let p, q; do { p = r.nz(-3, 3); q = r.nz(-4, 4); } while (p === q); const k = r.pick([-3, -2, 2, 3, 4]), y0 = k * p * p * -q;
  must(k * (0 - p) ** 2 * (0 - q) === y0, 'intercept');
  return { q: `A cubic curve touches the $x$-axis at $${p}$, crosses it at $${q}$ and crosses the $y$-axis at $${y0}$. Find its equation.`, a: `$y=${k}${fac('x', p)}^2${fac('x', q)}$`,
    steps: [m(`y=k${fac('x', p)}^2${fac('x', q)}`, 'A touch gives a squared factor and a crossing gives a single one. The height is still unknown, so include $k$.'), m(`${y0}=k\\times${br(-p)}^2\\times${br(-q)}=${sum([[-p * p * q, 'k']])}`, 'Put $x=0$ and use the $y$-intercept.'), m(`k=${k}`, `Divide by $${-p * p * q}$.`), m(`y=${k}${fac('x', p)}^2${fac('x', q)}`, 'Write the whole equation.')] };
} },
{ id: 'arch', section: 'from-graph', name: 'Fit a quadratic model to its roots and highest point', level: 2, make(r) {
  const h = r.int(2, 9), w = 2 * h, H = r.int(3, 30), [n, d] = red(H, h * h); must(near(n / d * h * (w - h), H), 'top');
  const ks = d === 1 ? (n === 1 ? '' : `${n}`) : `\\dfrac{${n}}{${d}}`;
  return { q: `A ball's height $y$ metres is a quadratic in its distance $x$ metres. It is on the ground at $x=0$ and $x=${w}$, and its highest point is $(${h},${H})$. Find the equation.`.replace("'", '’'), a: `$y=${ks}x(${w}-x)$`,
    steps: [m(`y=kx(${w}-x)`, `The roots are $0$ and $${w}$, so $x$ and $(${w}-x)$ are factors.`), m(`${H}=k\\times${h}\\times${w - h}=${h * h}k`, 'Use the highest point, because it has not been used yet.'), m(`k=${fr(H, h * h)}`, `Divide by ${h * h}.`)] };
} },
{ id: 'two-pieces', section: 'reciprocal', name: 'Check whether two pieces of a graph join', level: 2, make(r) {
  const c = r.int(2, 4), a = c * c * r.int(1, 4), sq = r.pick([true, false]), v = sq ? a / (c * c) : a / c, join = r.pick([true, false]), g = r.int(1, 3), b = v - g * c + (join ? 0 : r.nz(-3, 3));
  const w = g * c + b; must((w === v) === join, 'join');
  return { q: `A graph is $y=\\dfrac{${a}}{${sq ? 'x^2' : 'x'}}$ for $1\\le x\\le${c}$ and $y=${sum([[g, 'x'], [b, '']])}$ for $${c}<x\\le${c + 3}$. Find the height of each piece at $x=${c}$, and say whether they join.`, a: `Heights $${v}$ and $${w}$. They ${join ? 'join' : 'do not join. There is a jump'}.`,
    steps: [m(`\\dfrac{${a}}{${sq ? `${c}^2` : c}}=${v}`, 'Use the first formula at the end of its interval.'), m(`${g === 1 ? '' : g + '\\times'}${c}${b ? (b < 0 ? '-' : '+') + Math.abs(b) : ''}=${w}`, 'The second piece starts from this height.'), t(join ? 'The heights are equal, so the graph is joined there.' : 'The heights are different, so there is a jump.', 'Compare the two heights.')] };
} },
{ id: 'prop-one', section: 'proportion', name: 'Find a proportion formula and use it', level: 1, make(r) {
  const n = r.pick([1, 2, 3]), inv = r.pick([true, false]), k0 = r.int(2, 6), x1 = r.int(2, 3), x2 = x1 === 2 ? r.pick([1, 4]) : r.pick([1, 6]);
  const k = inv ? k0 * x1 ** n : k0, y1 = inv ? k0 : k0 * x1 ** n, [N, D] = inv ? red(k, x2 ** n) : [k * x2 ** n, 1], pw = n === 1 ? 'x' : `x^${n}`, nm = ['$x$', 'the square of $x$', 'the cube of $x$'][n - 1];
  must(near(N / D, inv ? y1 * (x1 / x2) ** n : y1 * (x2 / x1) ** n), 'scale');
  const eq = inv ? `\\dfrac{${k}}{${pw}}` : `${k}${pw}`;
  return { q: `$y$ is ${inv ? 'inversely' : 'directly'} proportional to ${nm}. When $x=${x1}$, $y=${y1}$. Find $y$ in terms of $x$, and find $y$ when $x=${x2}$.`, a: `$y=${eq}$, and $y=${fr(N, D)}$`,
    steps: [m(`y=${inv ? `\\dfrac{k}{${pw}}` : `k${pw}`}`, inv ? 'Inversely proportional means a constant divided by it.' : 'Directly proportional means a constant times it.'), m(`${y1}=${inv ? `\\dfrac{k}{${x1 ** n}}` : `${x1 ** n}k`}\\ \\Rightarrow\\ k=${k}`, 'Use the pair of values you know.'), m(`y=${eq}`, 'Write the full formula.'), m(`x=${x2}:\\quad y=${fr(N, D)}`, 'Substitute. Do the power before anything else.')] };
} },
{ id: 'prop-chain', section: 'proportion', name: 'Combine two proportions into one', level: 3, make(r) {
  const a = r.int(1, 4), b = r.int(2, 3), i1 = r.pick([true, false]), e = (i1 ? -1 : 1) * a * b, even = a * b % 2 === 0, w = r.int(2, 9); const xs = 2, K = i1 ? w * xs ** (a * b) : w, target = i1 ? K : w * xs ** (a * b);
  const P = (v, n) => (n === 1 ? v : `${v}^${n}`), first = i1 ? `\\dfrac{a}{${P('x', a)}}` : `a${P('x', a)}`, fin = c => (i1 ? `\\dfrac{${c}}{${P('x', a * b)}}` : `${c}${P('x', a * b)}`), sol = i1 ? 1 : 2; const given = i1 ? [2, w] : [1, w];
  const f = v => K * v ** e; must(near(f(given[0]), given[1]) && near(f(sol), target) && (!even || near(f(-sol), target)), 'chain');
  return { q: `$y$ is ${i1 ? 'inversely' : 'directly'} proportional to $${P('x', a)}$, and $z$ is directly proportional to $${P('y', b)}$. When $x=${given[0]}$, $z=${given[1]}$. Find $z$ in terms of $x$. Then find every real $x$ for which $z=${target}$.`, a: `$z=${fin(K)}$, and $x=${even ? '\\pm' : ''}${sol}$`,
    steps: [m(`y=${first},\\qquad z=b${P('y', b)}`, 'Two relationships, so two different letters for the constants.'), m(`z=b\\left(${first}\\right)^${b}=${fin('k')}\\quad\\text{where }k=ba^${b}`, 'Substitute for $y$. A power of a power means multiply the powers.'), m(`k=${K}`, `Use $x=${given[0]}$, $z=${given[1]}$.`), m(`${P('x', a * b)}=${sol ** (a * b)}\\ \\Rightarrow\\ x=${even ? '\\pm' : ''}${sol}`, even ? 'An even power gives two real values.' : 'An odd power gives one real value.')] };
} },
{ id: 'meet', section: 'solutions', name: 'Find where a line meets a curve', level: 1, make(r) {
  let p, q; do { p = r.int(-5, 4); q = r.int(-4, 6); } while (p >= q); const g = r.nz(-3, 3), c = r.nz(-6, 6), B = g - (p + q), C = c + p * q;
  for (const v of [p, q]) must(v * v + B * v + C === g * v + c, 'meet');
  return { q: `Find the points where $y=${sum([[g, 'x'], [c, '']])}$ meets $y=${sum([[1, 'x^2'], [B, 'x'], [C, '']])}$.`, a: `$(${p},${g * p + c})$ and $(${q},${g * q + c})$`,
    steps: [m(`${sum([[1, 'x^2'], [B, 'x'], [C, '']])}=${sum([[g, 'x'], [c, '']])}`, 'Both have the same $y$ where they meet.'), m(`${sum([[1, 'x^2'], [-(p + q), 'x'], [p * q, '']])}=0`, 'Bring everything to one side.'), m(p === 0 || q === 0 ? `x${fac('x', p === 0 ? q : p)}=0` : p === -q ? `${fac('x', p)}${fac('x', q)}=0` : `${fac('x', p)}${fac('x', q)}=0`, 'Factorise.'), m(`x=${p}\\ \\text{ or }\\ x=${q}`, 'Set each factor equal to 0. Then find each $y$ from the line, which is the easier equation.')] };
} },
{ id: 'add-line', section: 'solutions', name: 'Choose the line to add to a drawn graph', level: 2, make(r) {
  let b, c, B, C; do { b = r.nz(-5, 5); c = r.nz(-6, 6); B = r.nz(-6, 6); C = r.nz(-6, 6); } while (b === B || B * B - 4 * C <= 0); const g = b - B, d = c - C;
  for (const v of [1.5, -2]) must(near((v * v + b * v + c) - (g * v + d), v * v + B * v + C), 'line');
  const Q1 = sum([[1, 'x^2'], [b, 'x'], [c, '']]), Q2 = sum([[1, 'x^2'], [B, 'x'], [C, '']]), ln = sum([[g, 'x'], [d, '']]);
  return { q: `The graph of $y=${Q1}$ is drawn. Which straight line should you add to solve $${Q2}=0$?`, a: `$y=${ln}$`,
    steps: [m(`(${Q1})-(${Q2})=${ln}`, 'Find what must be added to the new equation to make the drawn curve.'), m(`${Q1}=${ln}`, 'Add this to both sides of the equation you want to solve.'), t(`Draw $y=${ln}$. The $x$-coordinates of the meeting points are the solutions.`, 'At a meeting point both sides are equal.')] };
} },
{ id: 'two-points', section: 'counting', name: 'Find when a line meets a curve twice', level: 2, make(r) {
  const b = 2 * r.nz(-4, 4), g = 2 * r.nz(-3, 3), B = b - g; if (B === 0) return this.make(r); const c = r.nz(-6, 6), lim = c - B * B / 4;
  must(near(B * B - 4 * (c - lim), 0) && B * B - 4 * (c - (lim + 1)) > 0, 'disc');
  return { q: `The line $y=${sum([[g, 'x']])}+k$ meets the curve $y=${sum([[1, 'x^2'], [b, 'x'], [c, '']])}$ at two distinct points. Find the possible values of $k$.`, a: `$k>${lim}$`,
    steps: [m(`${sum([[1, 'x^2'], [B, 'x'], [c, '']])}-k=0`, 'Set the two equal and make one side 0.'), m(`${br(B)}^2-4(${c}-k)>0`, `Two distinct points means the discriminant is greater than 0. Here the number term is $${c}-k$.`), m(`${B * B - 4 * c}+4k>0`.replace(/^0\+/, ''), 'Expand. Minus 4 times minus $k$ is plus $4k$.'), m(`k>${lim}`, 'Take the number across and divide by 4. You divide by a positive number, so the sign stays.')] };
} },
{ id: 'tangent-again', section: 'counting', name: 'Find where a tangent meets a cubic again', level: 3, make(r) {
  let p, q; do { p = r.nz(-3, 3); q = r.int(-4, 4); } while (p === q || q === 0); const g = r.nz(-3, 3), c = r.nz(-5, 5);
  const A = -(2 * p + q), B = p * p + 2 * p * q + g, C = -p * p * q + c, f = v => v ** 3 + A * v * v + B * v + C, l = v => g * v + c;
  must(f(p) === l(p) && f(q) === l(q) && Math.abs((f(p + 1e-4) - f(p - 1e-4)) / 2e-4 - g) < 1e-5, 'tangent');
  return { q: `The line $y=${sum([[g, 'x'], [c, '']])}$ touches the curve $y=${sum([[1, 'x^3'], [A, 'x^2'], [B, 'x'], [C, '']])}$ at $x=${p}$. Find the point where it meets the curve again.`, a: `$(${q},${l(q)})$`,
    steps: [m(`${sum([[1, 'x^3'], [A, 'x^2'], [B - g, 'x'], [C - c, '']])}=0`, 'Set them equal and bring everything to one side.'), m(`${fac('x', p)}^2(x+c)=0`, `The line touches at $${p}$, so that root is repeated.`), m(p * p === 1 ? `c=${C - c}` : `${p * p}c=${C - c}\\ \\Rightarrow\\ c=${-q}`, 'Compare the terms with no $x$.'), m(`x=${q},\\quad y=${l(q)}`, 'The last factor gives the other root. Use the line for $y$.')] };
} },
{ id: 'translate-eq', section: 'translations', name: 'Find the equation after a translation', level: 2, make(r) {
  const a = r.nz(-4, 4), b = r.nz(-6, 6), p = r.nz(-5, 5), q = r.nz(-6, 6), P2 = p - 2 * a, Q2 = a * a - p * a + q + b;
  for (const v of [0, 3]) must(near((v - a) ** 2 + p * (v - a) + q + b, v * v + P2 * v + Q2), 'translate');
  return { q: `The curve $y=${sum([[1, 'x^2'], [p, 'x'], [q, '']])}$ is translated by $${vec(a, b)}$. Find its new equation, multiplied out.`, a: `$y=${sum([[1, 'x^2'], [P2, 'x'], [Q2, '']])}$`,
    steps: [m(`y=${fac('x', a)}^2${sum([[p, fac('x', a)]]).replace(/^(?!-)/, '+')}${q < 0 ? '-' : '+'}${Math.abs(q)}${b < 0 ? '-' : '+'}${Math.abs(b)}`, `Replace every $x$ by $${sum([[1, 'x'], [-a, '']])}$. Then ${b > 0 ? 'add' : 'subtract'} ${Math.abs(b)}.`), m(`${fac('x', a)}^2=${sum([[1, 'x^2'], [-2 * a, 'x'], [a * a, '']])}`, 'Expand the square, including the middle term.'), m(`y=${sum([[1, 'x^2'], [P2, 'x'], [Q2, '']])}`, 'Expand the other bracket and collect like terms.')] };
} },
{ id: 'translate-describe', section: 'translations', name: 'Describe the translation of a quadratic', level: 2, make(r) {
  const a = r.nz(-6, 6), b = r.nz(-9, 9), c = a * a + b; must((a - a) ** 2 + b === a * a - 2 * a * a + c, 'vertex');
  return { q: `Give full details of the transformation that maps $y=x^2$ onto $y=${sum([[1, 'x^2'], [-2 * a, 'x'], [c, '']])}$.`, a: `Translation by the vector $${vec(a, b)}$`,
    steps: [m(`y=${fac('x', a)}^2${b < 0 ? '-' : '+'}${Math.abs(b)}`, `Complete the square. Half of $${-2 * a}$ is $${-a}$, and $${br(-a)}^2=${a * a}$.`), t(`Translation by the vector $${vec(a, b)}$.`, `$x$ was replaced by $${sum([[1, 'x'], [-a, '']])}$, so the $x$-movement is $${a}$. The $y$-movement is the number added outside.`)] };
} },
{ id: 'stretch-eq', section: 'stretches', name: 'Find the equation after a stretch', level: 2, make(r) {
  const k = r.int(2, 4), a = r.int(1, 3), b = r.nz(-5, 5), c = r.nz(-7, 7), xd = r.pick([true, false]), sf = xd ? r.pick(['small', 'big']) : 'y';
  const f = v => a * v * v + b * v + c; let co, fac2, w;
  if (sf === 'small') { co = [a * k * k, b * k, c]; fac2 = `\\frac1${k}`; w = [m(`y=${a === 1 ? '' : a}(${k}x)^2${sum([[b, `(${k}x)`]]).replace(/^(?!-)/, '+')}${c < 0 ? '-' : '+'}${Math.abs(c)}`, `Scale factor $\\frac1${k}$ parallel to the $x$-axis means $x$ becomes $${k}x$.`)]; must(near(f(2 * k), co[0] * 4 + co[1] * 2 + co[2]), 's'); }
  else if (sf === 'big') { co = [[a, k * k], [b, k], c]; fac2 = `${k}`; w = [m(`y=${a === 1 ? '' : a}\\left(\\dfrac x${k}\\right)^2${sum([[b, `\\left(\\dfrac x${k}\\right)`]]).replace(/^(?!-)/, '+')}${c < 0 ? '-' : '+'}${Math.abs(c)}`, `Scale factor ${k} parallel to the $x$-axis means $x$ becomes $\\frac x${k}$.`)]; must(near(f(2), a / k / k * 4 * k * k + b / k * 2 * k + c), 'b'); }
  else { co = [a * k, b * k, c * k]; fac2 = `${k}`; w = [m(`y=${k}\\left(${sum([[a, 'x^2'], [b, 'x'], [c, '']])}\\right)`, `Every height is multiplied by ${k}, so multiply the whole right-hand side.`)]; must(near(k * f(3), co[0] * 9 + co[1] * 3 + co[2]), 'y'); }
  const ans = sum([[co[0], 'x^2'], [co[1], 'x'], [co[2], '']]);
  return { q: `The curve $y=${sum([[a, 'x^2'], [b, 'x'], [c, '']])}$ is stretched by scale factor $${fac2}$ parallel to the $${xd ? 'x' : 'y'}$-axis. Find its new equation.`, a: `$y=${ans}$`, steps: [...w, m(`y=${ans}`, xd ? 'Square the number as well as the $x$. The number with no $x$ does not change.' : 'All three terms are multiplied.')] };
} },
{ id: 'index-stretch', section: 'describe', name: 'Describe an exponential curve as a translation and as a stretch', level: 2, make(r) {
  const b = r.pick([2, 3, 5]), c = r.pick([-3, -2, 2, 3]), v = b ** Math.abs(c), s = c > 0 ? `${v}` : `\\dfrac{1}{${v}}`; must(near(b ** (1.3 + c), b ** c * b ** 1.3), 'index');
  return { q: `The curve $y=${b}^{x${c < 0 ? '' : '+'}${c}}$ is the image of $y=${b}^x$. Give full details of a translation that does this, and of a stretch that does this.`, a: `Translation by $${vec(-c, 0)}$, or stretch, scale factor $${s}$, parallel to the $y$-axis`,
    steps: [t(`Translation by the vector $${vec(-c, 0)}$.`, `$x$ is replaced by $x${c < 0 ? '' : '+'}${c}$. A change inside works backwards.`), m(`${b}^{x${c < 0 ? '' : '+'}${c}}=${b}^{${c}}\\times${b}^x=${s}\\times${b}^x`, 'Adding powers means multiplying, so split the power.'), t(`Stretch, scale factor $${s}$, parallel to the $y$-axis.`, 'The number multiplies the whole function, so it changes the heights.')] };
} },
{ id: 'order', section: 'combining', name: 'Find the translation for each order of two x-changes', level: 3, make(r) {
  const k = r.int(2, 5), c = r.nz(-12, 12), [n, d] = red(c, k), x0 = 7; must(near(k * ((x0 + c) / k) - c, x0) && near(k * (x0 / k + n / d) - c, x0), 'order');
  const inside = sum([[k, 'x'], [-c, '']]), half = d === 1 ? sum([[1, 'x'], [-n, '']]) : `x${n > 0 ? '-' : '+'}\\tfrac{${Math.abs(n)}}{${d}}`;
  return { q: `$y=${F}(x)$ is mapped onto $y=${F}(${inside})$ by a translation and a stretch. Give full details of the stretch. Then give the translation (i) if it is done first, and (ii) if it is done second.`, a: `Stretch, scale factor $\\frac1${k}$, parallel to the $x$-axis. (i) $${vec(c, 0)}$ (ii) $${vec(sfr(c, k), 0)}$`,
    steps: [m(`${F}(x)\\to${F}(${sum([[1, 'x'], [-c, '']])})\\to${F}(${inside})`, `Translation first. Replace $x$ by $${sum([[1, 'x'], [-c, '']])}$, then replace $x$ by $${k}x$.`), m(`${inside}=${k}\\left(${half}\\right)`, 'Stretch first. Take out the factor to see what the translation must be.'), m(`${F}(x)\\to${F}(${k}x)\\to${F}\\left(${k}\\left(${half}\\right)\\right)`, 'Now $x$ is replaced after the stretch, so the movement is smaller.')] };
} },
{ id: 'build', section: 'combining', name: 'Build the equation after a sequence of transformations', level: 2, make(r) {
  const a = r.nz(-6, 6), k = r.int(2, 6), b = r.nz(-7, 7), up = r.pick([true, false]), den = sum([[1, 'x'], [-a, '']]), num = up ? b * k : b;
  const g = v => (up ? k * (1 / (v - a) + b) : k / (v - a) + b); must(near(g(a + 2), k / 2 + num), 'build');
  const e2 = up ? `y=\\dfrac{1}{${den}}${b < 0 ? '-' : '+'}${Math.abs(b)}` : `y=\\dfrac{${k}}{${den}}`, ans = `y=\\dfrac{${k}}{${den}}${num < 0 ? '-' : '+'}${Math.abs(num)}`, Tr = `translated by $${vec(0, b)}$`, St = `stretched by scale factor ${k} parallel to the $y$-axis`;
  return { q: `The curve $y=\\dfrac{1}{x}$ is translated by $${vec(a, 0)}$, then ${up ? Tr : St}, then ${up ? St : Tr}. Find the final equation.`, a: `$${ans}$`,
    steps: [m(`y=\\dfrac{1}{${den}}`, `Replace $x$ by $${den}$.`), m(e2, up ? 'The translation comes next, so add to the right-hand side.' : 'Multiply the whole right-hand side.'), m(ans, up ? `Multiply everything so far by ${k}, including the number.` : 'The translation is last, so the number is not multiplied.')] };
} },
{ id: 'image-point', section: 'images', name: 'Find the image of a point', level: 2, make(r) {
  const b = r.int(2, 4), x1 = r.int(-3, 4), c = r.nz(-7, 7), p = b * x1 + c, q = r.nz(-6, 6), a = r.pick([-3, -2, 2, 3, 4]), d = r.nz(-8, 8), y1 = a * q + d; must(b * x1 + c === p, 'inside');
  return { q: `The point $(${p},${q})$ is on $y=${F}(x)$. Find the matching point on $y=${a}${F}(${sum([[b, 'x'], [c, '']])})${d < 0 ? '-' : '+'}${Math.abs(d)}$.`, a: `$(${x1},${y1})$`,
    steps: [m(`${sum([[b, 'x'], [c, '']])}=${p}`, `You know only $${F}(${p})$, so the bracket must be $${p}$.`), m(`x=${x1}`, 'Solve the equation.'), m(`y=${a}\\times${br(q)}${d < 0 ? '-' : '+'}${Math.abs(d)}=${y1}`, 'Then do what is outside to the height: multiply first, then add or subtract.')] };
} },
{ id: 'moved-reciprocal', section: 'images', name: 'Find asymptotes and crossings of a moved reciprocal curve', level: 3, make(r) {
  let a, b, k; do { a = r.nz(-5, 5); b = r.nz(-4, 4); k = r.nz(-8, 8); } while (k === a * b || Math.abs(k) === 0); const y0 = red(b * a - k, a), x0 = red(a * b - k, b);
  must(near(k / (0 - a) + b, y0[0] / y0[1]) && near(k / (x0[0] / x0[1] - a) + b, 0), 'cross');
  const den = sum([[1, 'x'], [-a, '']]);
  return { q: `Give the asymptotes of $y=${sum([[1, `\\dfrac{${k}}{${den}}`]])}${b < 0 ? '-' : '+'}${Math.abs(b)}$, and the points where the curve crosses the axes.`, a: `Asymptotes $x=${a}$ and $y=${b}$. Crossings $\\left(0,${fr(...y0)}\\right)$ and $\\left(${fr(...x0)},0\\right)$`,
    steps: [m(`x=${a},\\quad y=${b}`, `The curve is $y=\\frac{${k}}{x}$ translated by $${vec(a, b)}$, and its asymptotes move with it.`), m(`x=0:\\quad y=${fr(-k, a)}${b < 0 ? '-' : '+'}${Math.abs(b)}=${fr(...y0)}`, 'Put $x=0$ into the new equation.'), m(`y=0:\\quad \\dfrac{${k}}{${den}}=${-b}\\ \\Rightarrow\\ ${den}=${fr(-k, b)}`, 'Move the number across, then swap the bottom with the right-hand side.'), m(`x=${fr(...x0)}`, `${a > 0 ? 'Add' : 'Subtract'} ${Math.abs(a)}.`)] };
} },
];
