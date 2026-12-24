// Fresh-number practice for "Vectors". Every answer is computed and tested inside make().
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const near = (a, b) => Math.abs(a - b) < 1e-9 * (1 + Math.abs(a));
const fr = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); n /= g; d /= g; return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\tfrac{${Math.abs(n)}}{${d}}`; };
// sum of [n, d, symbol] terms: 2/3 a - 1/6 b
const lin = ts => { let s = ''; for (const [n, d, v] of ts) { if (!n) continue; const c = fr(Math.abs(n), Math.abs(d)), neg = n * d < 0; s += (neg ? '-' : s ? '+' : '') + (c === '1' && v ? '' : c) + v; } return s || '0'; };
const I = '\\mathbf{i}', J = '\\mathbf{j}', K = '\\mathbf{k}', A = '\\mathbf{a}', B = '\\mathbf{b}';
const ij = v => { const s = lin([I, J, K].slice(0, v.length).map((u, i) => [v[i], 1, u])); return s === '0' ? '\\mathbf{0}' : s; };
const col = v => `\\begin{pmatrix}${v.join('\\\\')}\\end{pmatrix}`;
const ar = s => `\\overrightarrow{${s}}`;
const br = v => (v < 0 ? `(${v})` : `${v}`);
const add = (u, v, k = 1) => u.map((x, i) => x + k * v[i]);
const n2 = v => v.reduce((p, q) => p + q * q, 0);
const root = n => { let o = 1; for (let i = 2; i * i <= n; i++) while (n % (i * i) === 0) { n /= i * i; o *= i; } return n === 1 ? `${o}` : `${o === 1 ? '' : o}\\sqrt{${n}}`; };
const sq = v => v.map(x => `${br(x)}^2`).join('+');
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const vec = (r, n, k = 6) => { let v; do v = Array.from({ length: n }, () => r.int(-k, k)); while (v.filter(x => x).length < 2); return v; };
const S3 = x => { const p = Math.max(0, 2 - Math.floor(Math.log10(Math.abs(+x.toPrecision(3))))); return x.toFixed(p); };
const pm = (x, c) => (c === 0 ? x : `${x}${c > 0 ? '+' : '-'}${Math.abs(c)}`);
const TRI = [[1, 2, 2], [2, 3, 6], [1, 4, 8], [2, 6, 9], [4, 4, 7], [6, 6, 7]];

module.exports = [
{ id: 'vec-equal', section: 'what', name: 'Find unknowns from equal vectors', level: 1, make(r) {
  const p = r.nz(-8, 8), q = r.nz(-8, 8), a = r.nz(-5, 5), c = r.nz(-5, 5), k = r.int(2, 4); must(p + a - a === p && k * q + c - c === k * q, 'equal');
  return { q: `$(${pm('p', a)})${I}+(${pm(k + 'q', c)})${J}$ is equal to $${ij([p + a, 0]) === '\\mathbf{0}' ? '0' + I : ij([p + a, 0])}${k * q + c < 0 ? '-' : '+'}${Math.abs(k * q + c) === 1 ? '' : Math.abs(k * q + c)}${J}$. Find $p$ and $q$.`, a: `$p=${p},\\ q=${q}$`,
    steps: [m(`${pm('p', a)}=${p + a}\\ \\Rightarrow\\ p=${p}`, `The $${I}$ components are equal.`), m(`${pm(k + 'q', c)}=${k * q + c}\\ \\Rightarrow\\ q=${q}`, `The $${J}$ components are equal.`)] };
} },
{ id: 'vec-combine', section: 'add', name: 'Work out a combination of vectors', level: 1, make(r) {
  const n = r.int(2, 3), a = vec(r, n), b = vec(r, n), p = r.int(2, 4), q = r.int(2, 5), z = add(a.map(x => p * x), b, -q); must(z.every((x, i) => x + q * b[i] === p * a[i]), 'combine');
  return { q: `$${A}=${col(a)}$ and $${B}=${col(b)}$. Find $${p}${A}-${q}${B}$.`, a: `$${col(z)}$`,
    steps: [m(`${p}${A}=${col(a.map(x => p * x))},\\qquad ${q}${B}=${col(b.map(x => q * x))}`, 'Multiply every component.'), m(`${col(a.map((x, i) => `${p * x}-${br(q * b[i])}`))}=${col(z)}`, 'Subtract row by row.')] };
} },
{ id: 'vec-size', section: 'size', name: 'Find an exact magnitude', level: 1, make(r) {
  const v = vec(r, 3, 8); if (r.int(0, 1)) v[r.int(0, 2)] = 0; if (v.filter(x => x).length < 2) return module.exports.find(d => d.id === 'vec-size').make(r); const N = n2(v); must(near(Math.hypot(...v) ** 2, N), 'size'); const s = root(N);
  return { q: `Find the exact magnitude of $${ij(v)}$.`, a: `$${s}$`, steps: [m(`\\sqrt{${sq(v)}}`, 'Pythagoras in three dimensions. A missing letter has component 0.'), m(`=\\sqrt{${N}}${s === `\\sqrt{${N}}` ? '' : '=' + s}`, s.includes('sqrt') ? 'Take out any square factor.' : 'This is a square number.')] };
} },
{ id: 'vec-unit', section: 'size', name: 'Find a vector of a given length in a given direction', level: 2, make(r) {
  const b = r.pick(TRI).map(x => x * r.pick([-1, 1])), L = Math.sqrt(n2(b)), k = r.int(2, 6), z = b.map(x => k * x); must(Number.isInteger(L) && near(Math.sqrt(n2(z)), k * L), 'unit');
  return { q: `Find the vector of magnitude $${k * L}$ in the direction of $${ij(b)}$.`, a: `$${ij(z)}$`, steps: [m(`\\sqrt{${sq(b)}}=${L}`, 'Find its length now.'), m(`\\tfrac1{${L}}(${ij(b)})`, 'Divide by it. This has length 1.'), m(`${k * L}\\times\\tfrac1{${L}}(${ij(b)})=${ij(z)}`, 'Multiply by the length you want.')] };
} },
{ id: 'vec-comp', section: 'direction', name: 'Turn a length and direction into components', level: 2, make(r) {
  const R = 2 * r.int(1, 9), al = r.pick([30, 60]), Q = r.int(1, 4), th = [al, 180 - al, 180 + al, 360 - al][Q - 1], sx = Q === 1 || Q === 4 ? 1 : -1, sy = Q < 3 ? 1 : -1, h = R / 2, c = al === 60 ? '\\frac12' : '\\frac{\\sqrt3}2', s = al === 60 ? '\\frac{\\sqrt3}2' : '\\frac12', big = `${h === 1 ? '' : h}\\sqrt3\\,`, one = h === 1 ? '' : h;
  const x = al === 60 ? h : h * Math.sqrt(3), y = al === 60 ? h * Math.sqrt(3) : h; must(near(R * Math.cos(th * Math.PI / 180), sx * x) && near(R * Math.sin(th * Math.PI / 180), sy * y), 'comp');
  const ans = `${sx < 0 ? '-' : ''}${al === 60 ? one : big}${I}${sy < 0 ? '-' : '+'}${al === 60 ? big : one}${J}`;
  return { q: `A vector has magnitude $${R}$ and direction $${th}^\\circ$. Write it exactly in terms of $${I}$ and $${J}$.`, a: `$${ans}$`,
    steps: [m(`x=${R}\\cos${th}^\\circ,\\qquad y=${R}\\sin${th}^\\circ`, 'The direction is measured anticlockwise from the positive $x$-direction.'), m(`\\cos${th}^\\circ=${sx < 0 ? '-' : ''}${c},\\qquad \\sin${th}^\\circ=${sy < 0 ? '-' : ''}${s}`, `The vector is in quadrant ${Q}, at $${al}^\\circ$ to the $x$-axis.`), m(ans, 'Multiply, and write it with the unit vectors.')] };
} },
{ id: 'vec-dir', section: 'direction', name: 'Find the direction of a vector', level: 1, make(r) {
  const x = r.nz(-9, 9), y = r.nz(-9, 9), al = Math.atan2(Math.abs(y), Math.abs(x)) * 180 / Math.PI, Q = x > 0 ? (y > 0 ? 1 : 4) : (y > 0 ? 2 : 3), d = [al, 180 - al, 180 + al, 360 - al][Q - 1]; must(near(Math.cos(d * Math.PI / 180) * Math.hypot(x, y), x) && near(Math.sin(d * Math.PI / 180) * Math.hypot(x, y), y), 'dir');
  const g = al.toFixed(1), w = [`${g}^\\circ`, `180^\\circ-${g}^\\circ=${d.toFixed(1)}^\\circ`, `180^\\circ+${g}^\\circ=${d.toFixed(1)}^\\circ`, `360^\\circ-${g}^\\circ=${d.toFixed(1)}^\\circ`][Q - 1];
  return { q: `Find the direction of $${ij([x, y])}$, to 1 decimal place.`, a: `$${d.toFixed(1)}^\\circ$`, steps: [t(`It points ${x > 0 ? 'right' : 'left'} and ${y > 0 ? 'up' : 'down'}, so it is in quadrant ${Q}.`, 'Always sketch first.'), m(`\\tan\\alpha=\\frac{${Math.abs(y)}}{${Math.abs(x)}}\\ \\Rightarrow\\ \\alpha=${g}^\\circ`, 'The acute angle with the $x$-axis, from positive lengths.'), m(w, 'Measure anticlockwise from the positive $x$-direction.')] };
} },
{ id: 'vec-dist', section: 'position', name: 'Find the distance between two points in three dimensions', level: 1, make(r) {
  const a = vec(r, 3), d = vec(r, 3), b = add(a, d), N = n2(d), s = root(N); must(near(Math.hypot(...add(b, a, -1)) ** 2, N), 'dist');
  return { q: `$A$ has position vector $${ij(a)}$ and $B$ has position vector $${ij(b)}$. Find the exact distance $AB$.`, a: `$${s}$`, steps: [m(`${ar('AB')}=${col(b)}-${col(a)}=${col(d)}`, 'End minus start.'), m(`AB=\\sqrt{${sq(d)}}=\\sqrt{${N}}${s === `\\sqrt{${N}}` ? '' : '=' + s}`, 'Then the magnitude.')] };
} },
{ id: 'vec-unknown', section: 'position', name: 'Find an unknown component from a distance', level: 2, make(r) {
  const [p, h, L] = r.pick([[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 6, 10], [6, 8, 10], [15, 8, 17], [8, 15, 17]]), a = [r.nz(-6, 6), r.nz(-6, 6)], x = a[0] + p, c1 = a[1] + h, c2 = a[1] - h; must(p * p + (c1 - a[1]) ** 2 === L * L && p * p + (c2 - a[1]) ** 2 === L * L, 'unknown');
  const bx = x === 0 ? '' : ij([x, 0]) + '+'; 
  return { q: `$A$ has position vector $${ij(a)}$ and $B$ has position vector $${bx}c${J}$. The distance $AB$ is ${L}. Find the possible values of $c$.`, a: `$c=${c1}$ or $c=${c2}$`,
    steps: [m(`${ar('AB')}=${p}${I}+(${pm('c', -a[1])})${J}`, 'End minus start.'), m(`${p}^2+(${pm('c', -a[1])})^2=${L}^2`, 'Square the length, so there is no root.'), m(`(${pm('c', -a[1])})^2=${h * h}`, `$${L * L}-${p * p}=${h * h}$.`), m(`${pm('c', -a[1])}=\\pm${h}`, 'Two square roots.'), m(`c=${c1}\\ \\text{ or }\\ c=${c2}`, 'Give both.')] };
} },
{ id: 'vec-ratio', section: 'points', name: 'Find the point dividing a line in a ratio', level: 2, make(r) {
  let p, q; do { p = r.int(1, 4); q = r.int(1, 4); } while (gcd(p, q) !== 1); const a = vec(r, 3), u = vec(r, 3, 3), d = u.map(x => x * (p + q)), b = add(a, d), z = add(a, u, p); must(z.every((x, i) => q * (x - a[i]) === p * (b[i] - x)), 'ratio');
  return { q: `$A$ is $(${a.join(', ')})$ and $B$ is $(${b.join(', ')})$. $P$ is on $AB$ with $AP:PB=${p}:${q}$. Find the position vector of $P$.`, a: `$${col(z)}$`,
    steps: [m(`${ar('AB')}=${col(d)}`, 'End minus start.'), m(`${ar('AP')}=${fr(p, p + q)}${ar('AB')}=${col(u.map(x => p * x))}`, `$${p}+${q}=${p + q}$ equal parts, and $AP$ is ${p} of them.`), m(`${ar('OP')}=${col(a)}+${col(u.map(x => p * x))}=${col(z)}`, 'Go to $A$, then along to $P$.')] };
} },
{ id: 'vec-mid', section: 'points', name: 'Use a midpoint to reach another point', level: 2, make(r) {
  const a = vec(r, 2), h = vec(r, 2, 4), b = vec(r, 2), M = add(a, h), c = add(M, h), k = r.int(2, 4), bm = add(M, b, -1), d = add(M, bm, k); if ([a, c].some(q => q[0] === b[0] && q[1] === b[1]) || !bm[0] && !bm[1] || !c[0] && !c[1]) return module.exports.find(z => z.id === 'vec-mid').make(r); must(add(a, c).every((x, i) => x === 2 * M[i]), 'mid');
  return { q: `$A$, $B$ and $C$ have position vectors $${ij(a)}$, $${ij(b)}$ and $${ij(c)}$. $M$ is the midpoint of $AC$, and $${ar('MD')}=${k}${ar('BM')}$. Find the position vector of $D$.`, a: `$${ij(d)}$`,
    steps: [m(`${ar('OM')}=\\tfrac12\\left[(${ij(a)})+(${ij(c)})\\right]=${ij(M)}`, 'The midpoint is the average of the ends.'), m(`${ar('BM')}=${ij(bm)}`, 'End minus start.'), m(`${ar('OD')}=${ar('OM')}+${k}${ar('BM')}`, 'Go from $O$ to $M$, then on to $D$.'), m(`=${ij(d)}`, 'Add the components.')] };
} },
{ id: 'vec-parallel', section: 'parallel', name: 'Find unknowns when vectors are parallel', level: 2, make(r) {
  const v = [r.nz(-5, 5), r.nz(-5, 5), r.nz(-5, 5)], k = r.pick([-4, -3, -2, 2, 3, 4]), w = v.map(x => k * x); must(w[1] / v[1] === k, 'parallel');
  return { q: `$${col(['p', w[1], w[2]])}$ is parallel to $${col([v[0], v[1], 'q'])}$. Find $p$ and $q$.`, a: `$p=${w[0]},\\ q=${v[2]}$`,
    steps: [m(`${w[1]}=${v[1]}k\\ \\Rightarrow\\ k=${k}`.replace('=1k', '=k').replace('=-1k', '=-k'), 'The middle row has no unknowns, so it gives the multiple.'), m(`p=${k}\\times${br(v[0])}=${w[0]}`, 'Use the same multiple in the first row.'), m(`${w[2]}=${k}q\\ \\Rightarrow\\ q=${v[2]}`, 'And in the third row.')] };
} },
{ id: 'vec-collinear', section: 'parallel', name: 'Decide whether three points are in a line', level: 2, make(r) {
  const a = vec(r, 3), u = [r.nz(-3, 3), r.nz(-3, 3), r.nz(-3, 3)], k = r.int(2, 4), yes = r.int(0, 1), v = u.map(x => k * x); if (!yes) v[2] += r.pick([-1, 1]); const b = add(a, u), c = add(b, v), par = v[0] * u[1] === v[1] * u[0] && v[0] * u[2] === v[2] * u[0]; must(par === !!yes, 'line');
  return { q: `Determine whether $A(${a.join(', ')})$, $B(${b.join(', ')})$ and $C(${c.join(', ')})$ are collinear.`, a: yes ? `Yes: $${ar('BC')}=${k}${ar('AB')}$, and they share $B$.` : `No: $${ar('BC')}$ is not a multiple of $${ar('AB')}$.`,
    steps: [m(`${ar('AB')}=${col(u)},\\qquad ${ar('BC')}=${col(v)}`, 'Two vectors that share the point $B$.'), yes ? m(`${ar('BC')}=${k}${ar('AB')}`, 'The same multiple works in every row.') : t(`The first two rows give a multiple of ${k}, but $${k}\\times${br(u[2])}=${k * u[2]}$, not $${v[2]}$.`, 'All three rows need the same multiple.'), t(yes ? '$AB$ and $BC$ are parallel and share the point $B$, so $A$, $B$ and $C$ are collinear.' : 'So $AB$ and $BC$ are not parallel, and the points are not collinear.', 'State the conclusion.')] };
} },
{ id: 'vec-route', section: 'letters', name: 'Write a vector in terms of a and b', level: 2, make(r) {
  let p, q; do { p = r.int(1, 4); q = r.int(1, 4); } while (gcd(p, q) !== 1); const s = p + q, n = r.int(2, 4); // C on AB, M on OB with OM = OB/n ; MC = (1-p/s)a + (p/s - 1/n)b
  const x = p * n - s, y = s * n; must(near(p / s - 1 / n, x / y), 'route'); const res = lin([[q, s, A], [x, y, B]]);
  return { q: `$${ar('OA')}=${A}$ and $${ar('OB')}=${B}$. $C$ is on $AB$ with $AC:CB=${p}:${q}$, and $M$ is on $OB$ with $${ar('OM')}=${fr(1, n)}${B}$. Find $${ar('MC')}$ in terms of $${A}$ and $${B}$.`, a: `$${res}$`,
    steps: [m(`${ar('AC')}=${fr(p, s)}(${B}-${A})`, `$AC$ is ${p} of the ${s} parts of $AB$.`), m(`${ar('MC')}=${ar('MO')}+${ar('OA')}+${ar('AC')}=-${fr(1, n)}${B}+${A}+${fr(p, s)}(${B}-${A})`, 'Walk along vectors you know. $M$ to $O$ goes against $\\mathbf{b}$.'), m(`=${res}`, `Collect: $1-${fr(p, s)}=${fr(q, s)}$ and $-${fr(1, n)}+${fr(p, s)}=${fr(x, y)}$.`)] };
} },
{ id: 'vec-meet', section: 'letters', name: 'Find the ratio where two lines cross', level: 3, make(r) {
  let u, v; do { u = r.int(1, 4); v = r.int(1, 3); } while (gcd(u, v) !== 1); const f = u / (u + v); // OP = f a ; Q midpoint. lam/2 = mu f = 1-mu
  const mn = u + v, md = 2 * u + v, ln = 2 * u, L = ln / md, M = mn / md; must(near(L / 2, M * f) && near(L / 2, 1 - M), 'meet'); const g = gcd(ln, md - ln), pf = fr(u, u + v);
  return { q: `$${ar('OA')}=${A}$ and $${ar('OB')}=${B}$. $P$ is on $OA$ with $OP:PA=${u}:${v}$, and $Q$ is the midpoint of $AB$. $OQ$ and $BP$ meet at $X$. Find the ratio $OX:XQ$.`, a: `$${ln / g}:${(md - ln) / g}$`,
    steps: [m(`${ar('OX')}=\\tfrac{\\lambda}2(${A}+${B})`, '$X$ is on $OQ$, and $Q$ is the midpoint of $AB$.'), m(`${ar('OX')}=${B}+\\mu\\left(${pf}${A}-${B}\\right)`, '$X$ is also on $BP$.'), m(`\\tfrac{\\lambda}2=${pf}\\mu,\\qquad \\tfrac{\\lambda}2=1-\\mu`, 'Compare coefficients of $\\mathbf{a}$ and $\\mathbf{b}$.'), m(`${pf}\\mu=1-\\mu\\ \\Rightarrow\\ \\mu=${fr(mn, md)}`, 'Both are equal to $\\frac\\lambda2$.'), m(`\\lambda=2(1-\\mu)=${fr(ln, md)}`, 'This is the fraction $OX$ of $OQ$.'), m(`OX:XQ=${fr(ln, md)}:${fr(md - ln, md)}=${ln / g}:${(md - ln) / g}`, 'The rest of $OQ$ is $XQ$.')] };
} },
{ id: 'vec-fourth', section: 'shapes', name: 'Find the fourth corner of a parallelogram', level: 2, make(r) {
  const a = vec(r, 3, 5), u = vec(r, 3, 4), v = vec(r, 3, 4), b = add(a, u), c = add(b, v), d = add(a, v); if (u[0] * v[1] === u[1] * v[0] && u[1] * v[2] === u[2] * v[1] && u[0] * v[2] === u[2] * v[0]) return module.exports.find(z => z.id === 'vec-fourth').make(r); must(add(a, c).every((x, i) => x === b[i] + d[i]), 'diagonals');
  return { q: `$A(${a.join(', ')})$, $B(${b.join(', ')})$ and $C(${c.join(', ')})$ are three corners of the parallelogram $ABCD$. Find the position vector of $D$.`, a: `$${col(d)}$`,
    steps: [m(`${ar('AD')}=${ar('BC')}`, 'Go round in order: $AD$ is opposite $BC$.'), m(`${ar('BC')}=${col(v)}`, 'End minus start.'), m(`${ar('OD')}=${ar('OA')}+${ar('BC')}=${col(a)}+${col(v)}=${col(d)}`, 'Go to $A$, then along the side.')] };
} },
{ id: 'vec-right', section: 'rightangle', name: 'Use a right angle in three dimensions', level: 3, make(r) {
  const b = [r.int(-3, 3), r.int(-3, 3), r.int(-3, 3)], u = [r.pick([-2, -1, 1, 2]), r.nz(-3, 3), r.nz(-3, 3)], y = r.nz(-4, 4), z = r.nz(-4, 4), x = -(u[1] * y + u[2] * z) / u[0]; if (!Number.isInteger(x) || Math.abs(x) > 9) return module.exports.find(d => d.id === 'vec-right').make(r);
  const a = add(b, u), v = [x, y, z], c = add(b, v), w = add(c, a, -1), BA = n2(u), k1 = y * y + z * z, k2 = w[1] ** 2 + w[2] ** 2; must(BA + n2(v) === n2(w), 'right');
  const f = q => pm('c', -q); // BA + (c-b0)^2 + k1 = (c-a0)^2 + k2
  const lc = 2 * (a[0] - b[0]), rc = a[0] ** 2 + k2 - BA - b[0] ** 2 - k1; must(lc * c[0] === rc, 'linear');
  const S = q => (q === 0 ? 'c^2' : `(${f(q)})^2`);
  return { q: `$A$ is $(${a.join(', ')})$, $B$ is $(${b.join(', ')})$ and $C$ is $(c, ${c[1]}, ${c[2]})$. Angle $ABC$ is $90^\\circ$. Find $c$.`, a: `$c=${c[0]}$`,
    steps: [m(`BA^2=${sq(u)}=${BA}`, 'Squared lengths need no roots.'), m(`BC^2=${S(b[0])}+${sq([y, z])}=${S(b[0])}+${k1}`, 'Include every component.'), m(`AC^2=${S(a[0])}+${sq([w[1], w[2]])}=${S(a[0])}+${k2}`, '$AC$ is opposite the right angle, so it is the hypotenuse.'), m(`${BA}+${S(b[0])}+${k1}=${S(a[0])}+${k2}`, '$BA^2+BC^2=AC^2$.'), m(`${lc === 1 ? '' : lc === -1 ? '-' : lc}c=${rc}`, 'Expand and collect. The $c^2$ terms cancel.'), m(`c=${c[0]}`, 'Divide.')] };
} },
{ id: 'vec-circle', section: 'rightangle', name: 'Find a point on a circle with a given diameter', level: 3, make(r) {
  const [h, k] = r.pick([[1, 3], [3, 1], [2, 4], [4, 2], [1, 2], [2, 1], [3, 4], [4, 3], [2, 3]]), c = [r.nz(-4, 4), r.nz(-4, 4)], d = r.pick([[h, -k], [k, h], [-k, h], [k, -h]]), a = add(c, d, -1), b = add(c, d), x = c[0] - h, R = h * h + k * k, t1 = c[1] + k, t2 = c[1] - k; must(n2(add([x, t1], c, -1)) === R && n2(add(b, a, -1)) === 4 * R, 'circle'); if (!x || (!a[0] && !a[1]) || (!b[0] && !b[1])) return module.exports.find(z => z.id === 'vec-circle').make(r);
  return { q: `$A$ and $B$ have position vectors $${ij(a)}$ and $${ij(b)}$. $AB$ is a diameter of a circle, and $P$ with position vector $${ij([x, 0])}+t${J}$ is on the circle. Find the possible values of $t$.`, a: `$t=${t1}$ or $t=${t2}$`,
    steps: [m(`\\tfrac12(${A}+${B})=${ij(c)}`, 'The centre is the midpoint of the diameter.'), m(`${ar('AB')}=${ij(add(b, a, -1))}\\ \\Rightarrow\\ r^2=\\tfrac14\\times${4 * R}=${R}`, 'Half the length means a quarter of the square.'), m(`${br(-h)}^2+(${pm('t', -c[1])})^2=${R}`, 'The distance of $P$ from the centre is $r$.'), m(`${pm('t', -c[1])}=\\pm${k}\\ \\Rightarrow\\ t=${t1}\\ \\text{ or }\\ t=${t2}`, `$${R}-${h * h}=${k * k}$, and it has two square roots.`)] };
} },
{ id: 'vec-force', section: 'forces', name: 'Find an acceleration from two vector forces', level: 2, make(r) {
  const p = vec(r, 2, 9), a = vec(r, 2, 4), M = r.int(2, 5), q = add(a.map(x => M * x), p, -1), N = n2(a); if (!q[0] && !q[1]) return module.exports.find(z => z.id === 'vec-force').make(r); must(add(p, q).every((x, i) => x === M * a[i]), 'force'); const s = root(N);
  return { q: `The only forces on a particle of mass ${M} kg are $(${ij(p)})$ N and $(${ij(q)})$ N. Find the exact magnitude of its acceleration.`, a: `$${s}$ m s$^{-2}$`,
    steps: [m(`\\mathbf{R}=${ij(add(p, q))}`, 'Add the forces.'), m(`\\mathbf{a}=\\tfrac1{${M}}\\mathbf{R}=${ij(a)}`, '$\\mathbf{F}=m\\mathbf{a}$, so divide by the mass.'), m(`|\\mathbf{a}|=\\sqrt{${sq(a)}}=\\sqrt{${N}}${s === `\\sqrt{${N}}` ? '' : '=' + s}`, 'Pythagoras.')] };
} },
{ id: 'vec-resultant', section: 'forces', name: 'Find the resultant of two forces at an angle', level: 3, make(r) {
  const P = r.int(8, 20), Q = r.int(3, 12), th = r.pick([35, 40, 50, 65, 70, 100, 110, 125, 130]), c = Math.PI / 180, X = P + Q * Math.cos(th * c), Y = Q * Math.sin(th * c), R = Math.hypot(X, Y), al = Math.atan2(Y, X) / c; if (X < 1 || P === Q) return module.exports.find(z => z.id === 'vec-resultant').make(r); must(near(R * R, P * P + Q * Q + 2 * P * Q * Math.cos(th * c)), 'cosine rule');
  return { q: `Forces of ${P} N and ${Q} N act at a point, with an angle of $${th}^\\circ$ between them. Find the magnitude of the resultant, and the angle it makes with the ${P} N force. Give 3 significant figures.`, a: `$${S3(R)}$ N, at $${S3(al)}^\\circ$ to the ${P} N force`,
    steps: [m(`X=${P}+${Q}\\cos${th}^\\circ=${X.toFixed(4)}`, `Take the $x$-direction along the ${P} N force.`), m(`Y=${Q}\\sin${th}^\\circ=${Y.toFixed(4)}`, 'Only the other force has a part across.'), m(`R=\\sqrt{X^2+Y^2}=${S3(R)}`, 'Pythagoras, with unrounded values.'), m(`\\tan\\alpha=\\dfrac{Y}{X}\\ \\Rightarrow\\ \\alpha=${S3(al)}^\\circ`, 'The angle from the $x$-direction.')] };
} },
{ id: 'vec-suvat', section: 'motion', name: 'Use constant acceleration with vectors', level: 2, make(r) {
  const u = vec(r, 2, 6), a = vec(r, 2, 4), s0 = vec(r, 2, 6), T0 = r.pick([2, 4]), v = add(u, a, T0), s = add(u.map(x => x * T0), a, T0 * T0 / 2), p = add(s0, s), N = n2(v); if (!N) return module.exports.find(z => z.id === 'vec-suvat').make(r); must(s.every((x, i) => near(x, (u[i] + v[i]) / 2 * T0)), 'suvat');
  const rt = root(N);
  return { q: `A particle starts at the point with position vector $(${ij(s0)})$ m, with velocity $(${ij(u)})$ m s$^{-1}$ and constant acceleration $(${ij(a)})$ m s$^{-2}$. When $t=${T0}$, find its exact speed and its position vector.`, a: `$${rt}$ m s$^{-1}$ and $(${ij(p)})$ m`,
    steps: [m(`\\mathbf{v}=(${ij(u)})+${T0}(${ij(a)})=${ij(v)}`, '$\\mathbf{v}=\\mathbf{u}+\\mathbf{a}t$.'), m(`|\\mathbf{v}|=\\sqrt{${N}}${rt === `\\sqrt{${N}}` ? '' : '=' + rt}`, 'Speed is the size of the velocity.'), m(`\\mathbf{s}=${T0}(${ij(u)})+${T0 * T0 / 2}(${ij(a)})=${ij(s)}`, '$\\mathbf{s}=\\mathbf{u}t+\\frac12\\mathbf{a}t^2$.'), m(`\\mathbf{r}=(${ij(s0)})+(${ij(s)})=${ij(p)}`, 'Add the starting position.')] };
} },
];
