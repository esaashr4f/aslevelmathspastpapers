// Fresh-number practice for "Functions". Every answer is computed and tested inside make().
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
const F = '\\mathrm{f}', GG = '\\mathrm{g}', E = '\\mathrm{e}';
const sq = (h, v = 'x') => (h ? `(${lin(1, -h, v)})^2` : `${v}^2`);

module.exports = [
{ id: 'bracket', section: 'what', name: 'Put an expression into a function', level: 1, make(r) {
  const [a, b, h] = until(() => [r.int(1, 3), r.nz(-6, 6), r.nz(-4, 4)], ([a, b, h]) => a * h * h + b * h !== 0 && 2 * a * h + b !== 0);
  const f = x => a * x * x + b * x, B = 2 * a * h + b, K = f(h);
  for (const v of [-2, 1, 3]) must(f(v + h) === a * v * v + B * v + K, 'expand');
  return { q: `$${F}(x)=${quad(a, b, 0)}$. Find $${F}(${lin(1, h, 'p')})$ in its simplest form.`, a: `$${quad(a, B, K, 'p')}$`,
    steps: [m(`${F}(${lin(1, h, 'p')})=${a === 1 ? '' : a}(${lin(1, h, 'p')})^2${pm(b).replace(/^([+-])1$/, '$1')}(${lin(1, h, 'p')})`, 'Replace every $x$ with the whole bracket.'), m(`=${a === 1 ? '' : a + '('}${quad(1, 2 * h, h * h, 'p')}${a === 1 ? '' : ')'}${sum([[1, '#'], [b, 'p'], [b * h, '']]).slice(1)}`, 'Expand each bracket. The square has three terms.'), m(`=${quad(a, B, K, 'p')}`, 'Collect like terms.')] };
} },
{ id: 'many-one', section: 'types', name: 'Show that a quadratic is many-one', level: 1, make(r) {
  const h = r.nz(-5, 5), k = r.nz(-9, 9), d = r.int(1, 4), f = x => (x - h) ** 2 + k, c = h * h + k;
  must(f(h - d) === f(h + d), 'pair');
  return { q: `$${F}(x)=${quad(1, -2 * h, c)}$ for $x\\in\\mathbb{R}$. One input is $${h - d}$. Find another input with the same output, and say what this shows.`, a: `$${F}(${h - d})=${F}(${h + d})=${f(h + d)}$, so $${F}$ is many-one.`,
    steps: [m(`${F}(x)=${sq(h)}${pm(k)}`, `Complete the square. The graph is symmetrical about $x=${h}$.`), m(`${h}${pm(d)}=${h + d}`, `$${h - d}$ is ${d} below $${h}$, so go ${d} above it.`), m(`${F}(${h - d})=${f(h - d)},\\qquad ${F}(${h + d})=${f(h + d)}`, 'Check that the outputs match.'), t(`Two inputs give the same output, so $${F}$ is many-one.`, 'Name the function in your sentence.')] };
} },
{ id: 'range-quad', section: 'range', name: 'Find the range of a quadratic', level: 1, make(r) {
  const a = r.pick([1, 2, 3, -1, -2, -3]), h = r.nz(-4, 4), k = r.nz(-9, 9), b = -2 * a * h, c = a * h * h + k, f = x => a * x * x + b * x + c, s = a > 0 ? '\\ge' : '\\le';
  must(f(h) === k && [-3, -1, 2, 6].every(x => (a > 0 ? f(x) >= k : f(x) <= k)), 'range');
  return { q: `Find the range of $${F}(x)=${quad(a, b, c)}$ for $x\\in\\mathbb{R}$.`, a: `$${F}(x)${s}${k}$`,
    steps: [m(`${F}(x)=${a === 1 ? '' : a === -1 ? '-' : a}\\left[${quad(1, -2 * h, 0)}\\right]${c ? pm(c) : ''}`, `Take $${a}$ out of the $x$ terms.`), m(`=${a === 1 ? '' : a === -1 ? '-' : a}\\left[${sq(h)}-${h * h}\\right]${c ? pm(c) : ''}=${a === 1 ? '' : a === -1 ? '-' : a}${sq(h)}${pm(k)}`, 'Halve the $x$ coefficient, then subtract its square.'), m(`${F}(x)${s}${k}`, `The square is at least 0 and the number in front is ${a > 0 ? 'positive, so this is a minimum' : 'negative, so this is a maximum'}.`)] };
} },
{ id: 'range-part', section: 'range', name: 'Find the range on part of the number line', level: 2, make(r) {
  const h = r.int(-3, 4), k = r.nz(-8, 8), u = r.int(1, 3), w = until(() => r.int(1, 5), v => v !== u), L = h - u, H = h + w, f = x => (x - h) ** 2 + k, top = Math.max(f(L), f(H));
  for (let i = 0; i <= 50; i++) { const y = f(L + (H - L) * i / 50); must(y >= k - 1e-9 && y <= top + 1e-9, 'range'); }
  return { q: `Find the range of $${F}(x)=${quad(1, -2 * h, h * h + k)}$ for $${L}\\le x\\le${H}$.`, a: `$${k}\\le ${F}(x)\\le${top}$`,
    steps: [m(`${F}(x)=${sq(h)}${pm(k)}`, 'Complete the square to find the turning point.'), m(`\\text{lowest point }(${h},\\ ${k})`, `$${h}$ is inside the domain, so $${k}$ is reached.`), m(`${F}(${L})=${f(L)},\\qquad ${F}(${H})=${f(H)}`, 'Work out both ends.'), m(`${k}\\le ${F}(x)\\le${top}`, 'The highest value is the greater of the two ends. The lowest is the turning point, not an end.')] };
} },
{ id: 'range-constant', section: 'range', name: 'Find a constant from the range', level: 2, make(r) {
  const a = r.int(1, 3), h = r.nz(-4, 4), c = r.nz(-9, 12), M = c + a * h * h, b = 2 * a * h, A = a === 1 ? '' : a;
  must(near(c + b * h - a * h * h, M), 'max');
  return { q: `$${F}(x)=c${sum([[1, '#'], [b, 'x'], [-a, 'x^2']]).slice(1)}$ for $x\\in\\mathbb{R}$ has range $${F}(x)\\le${M}$. Find $c$.`, a: `$c=${c}$`,
    steps: [m(`${F}(x)=c-${A}\\left[${quad(1, -2 * h, 0)}\\right]`, `Take out $-${a}$. Each sign in the bracket changes.`), m(`=c+${a * h * h}-${A}${sq(h)}`, `Complete the square: $-${a}\\times(-${h * h})=+${a * h * h}$.`), m(`c+${a * h * h}=${M}`, `The greatest output is $c+${a * h * h}$, when $x=${h}$.`), m(`c=${c}`, 'This is a single value, not an inequality.')] };
} },
{ id: 'comp-number', section: 'composite', name: 'Work out fg and gf at a number', level: 1, make(r) {
  const [b, p, q, n] = until(() => [r.nz(-5, 5), r.pick([2, 3, -2, -3]), r.nz(-6, 6), r.nz(-4, 4)], ([b, p, q, n]) => p * n + q !== 0);
  const f = x => x * x + b * x, g = x => p * x + q, u = g(n), v = f(n);
  must(f(u) === (p * n + q) ** 2 + b * (p * n + q), 'fg');
  return { q: `$${F}(x)=${quad(1, b, 0)}$ and $${GG}(x)=${lin(p, q)}$. Find $${F}${GG}(${n})$ and $${GG}${F}(${n})$.`, a: `$${F}${GG}(${n})=${f(u)}$ and $${GG}${F}(${n})=${g(v)}$`,
    steps: [m(`${GG}(${n})=${u}`, `In $${F}${GG}$, the function next to the number is $${GG}$.`), m(`${F}(${u})=${br(u)}^2${b < 0 ? '-' : '+'}${Math.abs(b)}(${u})=${f(u)}`, `Put the result into $${F}$.`), m(`${F}(${n})=${v}`, `In $${GG}${F}$, $${F}$ goes first.`), m(`${GG}(${v})=${g(v)}`, `Put the result into $${GG}$.`)] };
} },
{ id: 'comp-formula', section: 'composite', name: 'Find fg(x) as a formula', level: 2, make(r) {
  const [a, b, p, q] = until(() => [r.int(1, 3), r.nz(-5, 5), r.int(2, 4), r.nz(-4, 4)], ([a, b, p, q]) => 2 * a * p * q + b * p !== 0);
  const A = a * p * p, B = 2 * a * p * q + b * p, K = a * q * q + b * q, f = x => a * x * x + b * x;
  for (const v of [-1, 2, 5]) must(f(p * v + q) === A * v * v + B * v + K, 'fg');
  const g = lin(p, q), o = a === 1 ? '' : a;
  return { q: `$${F}(x)=${quad(a, b, 0)}$ and $${GG}(x)=${g}$. Find $${F}${GG}(x)$, expanded and simplified.`, a: `$${F}${GG}(x)=${quad(A, B, K)}$`,
    steps: [m(`${F}(${g})=${o}(${g})^2${b < 0 ? '-' : '+'}${Math.abs(b) === 1 ? '' : Math.abs(b)}(${g})`, `$${GG}$ goes in first. Replace each $x$ in $${F}$ by $(${g})$.`), m(`=${o ? o + '(' : ''}${quad(p * p, 2 * p * q, q * q)}${o ? ')' : ''}${sum([[1, '#'], [b * p, 'x'], [b * q, '']]).slice(1)}`, 'Expand the square and the other bracket.'), m(`=${quad(A, B, K)}`, 'Collect like terms.')] };
} },
{ id: 'comp-unknown', section: 'composite', name: 'Find c from a value of ff', level: 3, make(r) {
  const [b, p, r1, r2, s] = until(() => { const b = r.nz(-5, 4), p = r.pick([1, 2, 3, -1]), s = p * p + b * p, r1 = r.nz(-9, 9); return [b, p, r1, -(2 * s + b + 1) - r1, s]; }, ([b, p, r1, r2, s]) => r1 !== r2 && r2 && s && Math.abs(r2) < 10 && r1 + r2 && 2 * s + b);
  const S = -(r1 + r2), K = s * s + b * s, V = K - r1 * r2, lo = Math.min(r1, r2), hi = Math.max(r1, r2);
  for (const c of [r1, r2]) { const f = x => x * x + b * x + c; must(f(f(p)) === V, 'ff'); }
  return { q: `$${F}(x)=${quad(1, b, 0)}+c$. Given that $${F}${F}(${p})=${V}$, find the possible values of $c$.`, a: `$c=${lo}$ or $c=${hi}$`,
    steps: [m(`${F}(${p})=${lin(1, s, 'c')}`, `Put in $${p}$ and keep the $c$.`), m(`${F}(${lin(1, s, 'c')})=(${lin(1, s, 'c')})^2${b < 0 ? '-' : '+'}${Math.abs(b) === 1 ? '' : Math.abs(b)}(${lin(1, s, 'c')})+c`, `Put all of that back into $${F}$. The rule still ends in $+c$.`), m(`${quad(1, S, K, 'c')}=${V}`, 'Expand and collect.'), m(`${quad(1, S, K - V, 'c')}=0`, 'Make one side 0.'), m(`c=${lo}\\ \\text{ or }\\ c=${hi}`, 'Factorise and solve. Nothing rules either out.')] };
} },
{ id: 'comp-letter', section: 'composite', name: 'Range of a composite with a letter in it', level: 3, make(r) {
  const [n, p, q] = until(() => [r.pick([2, 4, 6, 8]), r.int(2, 4), r.pick([-3, -2, -1, 1, 2, 3])], ([n, p, q]) => 2 * q + n && q + n);
  const h = n / 2, A = p * p, B = p * (2 * q + n), K = q * q + n * q, g = sum([[p, 'x'], [q, 'a']]);
  for (const [x, a] of [[1, 2], [-2, 3]]) must(near((p * x + q * a) ** 2 + n * a * (p * x + q * a), A * x * x + B * a * x + K * a * a), 'expand');
  must(near(h * h - n * h, -h * h), 'min');
  return { q: `$${F}(x)=x^2+${n}ax$ and $${GG}(x)=${g}$ for $x\\in\\mathbb{R}$, where $a$ is a positive constant. Find $${F}${GG}(x)$ and state its range.`, a: `$${F}${GG}(x)=${sum([[A, 'x^2'], [B, 'ax'], [K, 'a^2']])}$, range $${F}${GG}(x)\\ge-${h === 1 ? '' : h * h}a^2$`,
    steps: [m(`${F}${GG}(x)=(${g})^2+${n}a(${g})`, `Put $${GG}(x)$ into $${F}$.`), m(`=${sum([[A, 'x^2'], [2 * p * q, 'ax'], [q * q, 'a^2'], [n * p, 'ax'], [n * q, 'a^2']])}`, 'Expand both brackets.'), m(`=${sum([[A, 'x^2'], [B, 'ax'], [K, 'a^2']])}`, 'Collect like terms.'), m(`(${g})^2+${n}a(${g})=\\left(${sum([[p, 'x'], [q + h, 'a']])}\\right)^2-${h === 1 ? '' : h * h}a^2`, `Complete the square on the first line, treating $(${g})$ as one thing. Half of $${n}a$ is $${h === 1 ? '' : h}a$.`), m(`${F}${GG}(x)\\ge-${h === 1 ? '' : h * h}a^2`, 'The square is at least 0, so this is the minimum. Use the name of the function, not $x$.')] };
} },
{ id: 'inv-steps', section: 'inverse', name: 'Find an inverse by undoing steps', level: 1, make(r) {
  const a = r.int(2, 6), b = r.nz(-9, 9), cube = r.pick([true, false]), n = r.int(1, 3), v = cube ? n ** 3 : n, out = a * v + b;
  must(near(cube ? Math.cbrt((out - b) / a) : (out - b) / a, n), 'inverse');
  const u = `\\dfrac{${lin(1, -b, 'y')}}{${a}}`, U = `\\dfrac{${lin(1, -b)}}{${a}}`, w = z => (cube ? `\\sqrt[3]{${z}}` : z);
  return { q: `$${F}(x)=${sum([[a, cube ? 'x^3' : 'x'], [b, '']])}$. Find $${F}^{-1}(x)$.`, a: `$${F}^{-1}(x)=${w(U)}$`,
    steps: [m(`y=${sum([[a, cube ? 'x^3' : 'x'], [b, '']])}`, 'Name the output.'), m(`${lin(1, -b, 'y')}=${a}x${cube ? '^3' : ''}`, `Undo the ${b > 0 ? 'addition' : 'subtraction'} first.`), m(`x=${w(u)}`, `Divide by ${a}${cube ? ', then take the cube root' : ''}.`), m(`${F}^{-1}(x)=${w(U)}`, `Change the letter. Test it: $${F}(${n})=${out}$, and $${F}^{-1}(${out})=${n}$.`)] };
} },
{ id: 'inv-fraction', section: 'inverse', name: 'Find an inverse when x appears twice', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.int(1, 5), r.nz(-7, 7), r.pick([1, 1, 2, 3]), r.nz(-5, 5)], ([a, b, c, d]) => a * d - b * c !== 0 && gcd(c, d) === 1 && gcd(a, c) === 1 && gcd(a, b) === 1);
  const f = x => (a * x + b) / (c * x + d), g = x => (b - d * x) / (c * x - a), T = lin(a, b), Bt = lin(c, d);
  let k = 0; for (const v of [7, 11, 13]) { if (Math.abs(c * v + d) > 0 && Math.abs(c * f(v) - a) > 1e-9) { must(near(g(f(v)), v), 'inverse'); k++; } } must(k > 0, 'tested');
  const s = d > 0 ? 1 : -1, num = v => (d > 0 ? sum([[b, ''], [-d, v]]) : sum([[-d, v], [b, '']]));
  return { q: `$${F}(x)=\\dfrac{${T}}{${Bt}}$ for $x\\ne${fr(-d, c)}$. Find $${F}^{-1}(x)$ and the value of $x$ left out of its domain.`, a: `$${F}^{-1}(x)=\\dfrac{${num('x')}}{${lin(c, -a)}}$, $x\\ne${fr(a, c)}$`,
    steps: [m(`y(${Bt})=${T}`, 'Multiply both sides by the whole bottom.'), m(`${sum([[c, 'xy'], [d, 'y']])}=${T}`, 'Expand.'), m(`${sum([[c, 'xy'], [-a, 'x']])}=${num('y')}`, 'Collect every $x$ term on the left.'), m(`x(${lin(c, -a, 'y')})=${num('y')}`, 'Take out $x$, so that it appears once.'), m(`${F}^{-1}(x)=\\dfrac{${num('x')}}{${lin(c, -a)}}`, 'Divide by the bracket and change the letter.'), m(`x\\ne${fr(a, c)}`, 'The bottom cannot be 0.')] };
} },
{ id: 'inv-quadratic', section: 'exists', name: 'Find the inverse of half a quadratic', level: 3, make(r) {
  const [h, k] = until(() => [r.nz(-6, 6), r.nz(-9, 9)], ([h, k]) => h !== 4 || k !== 2), right = r.pick([true, false]), d = r.int(1, 4), x0 = right ? h + d : h - d, f = x => (x - h) ** 2 + k, g = y => h + (right ? 1 : -1) * Math.sqrt(y - k);
  must(near(g(f(x0)), x0), 'inverse');
  const s = right ? '+' : '-', c = right ? '\\ge' : '\\le', wd = right ? 'least' : 'greatest';
  return { q: `$${F}(x)=${quad(1, -2 * h, h * h + k)}$ for $x${c} k$ has an inverse. State the ${wd} possible value of $k$. For this value, find $${F}^{-1}(x)$ and its domain.`, a: `$k=${h}$, and $${F}^{-1}(x)=${h}${s}\\sqrt{${lin(1, -k)}}$ for $x\\ge${k}$`,
    steps: [m(`${F}(x)=${sq(h)}${pm(k)}`, 'Complete the square.'), m(`k=${h}`, `The turning point is at $x=${h}$. On one side of it the function is one-one.`), m(`(${lin(1, -h)})^2=${lin(1, -k, 'y')}\\ \\Rightarrow\\ ${lin(1, -h)}=\\pm\\sqrt{${lin(1, -k, 'y')}}`, 'Rearrange, then take the square root.'), m(`${lin(1, -h)}=${right ? '' : '-'}\\sqrt{${lin(1, -k, 'y')}}`, `$x${c}${h}$, so $${lin(1, -h)}${c}0$. Choose the ${right ? '$+$' : '$-$'} sign.`), m(`${F}^{-1}(x)=${h}${s}\\sqrt{${lin(1, -k)}},\\quad x\\ge${k}`, `The domain is the range of $${F}$. Test: $${F}(${x0})=${f(x0)}$ and $${F}^{-1}(${f(x0)})=${x0}$.`)] };
} },
{ id: 'meet-inverse', section: 'reflect', name: 'Find where a function meets its inverse', level: 2, make(r) {
  const [p, q] = until(() => [r.int(-3, 4), r.int(2, 9)], ([p, q]) => p < q && p && (p + q + 1) % 2 === 0 && (p + q - 1) / 2 > p && (p + q - 1) / 2 <= q);
  const b = 1 - p - q, c = p * q, h = -b / 2, f = x => x * x + b * x + c; must(f(q) === q && f(p) === p && p < h && q >= h, 'meet');
  return { q: `$${F}(x)=${quad(1, b, c)}$ for $x\\ge${h}$. Find the $x$-coordinate of the point where the graphs of $${F}$ and $${F}^{-1}$ meet.`, a: `$x=${q}$`,
    steps: [t(`$${F}$ is increasing for $x\\ge${h}$, so the graphs meet only on the line $y=x$.`, `The turning point is at $x=${h}$. The graph of $${F}^{-1}$ is the reflection in $y=x$.`), m(`${quad(1, b, c)}=x`, `Solve $${F}(x)=x$. You do not need $${F}^{-1}$.`), m(`${quad(1, b - 1, c)}=0\\ \\Rightarrow\\ (${lin(1, -p)})(${lin(1, -q)})=0`, 'Subtract $x$ and factorise.'), m(`x=${q}`, `$x=${p}$ is not in the domain $x\\ge${h}$, so reject it.`)] };
} },
{ id: 'fg-inverse', section: 'together', name: 'Solve an equation with a composite and an inverse', level: 2, make(r) {
  const [b, p, q, n] = until(() => [r.nz(-4, 4), r.int(2, 5), r.nz(-7, 7), r.nz(-4, 4)], ([b, p, q, n]) => p * n + q && Math.abs(p * n + q) < 9 && (p * n + q) ** 2 + b * (p * n + q));
  const u = p * n + q, v = u * u + b * u, a = p * v + q; must(near((a - q) / p, v), 'g inverse');
  return { q: `$${F}(x)=${quad(1, b, 0)}$ and $${GG}(x)=${lin(p, q)}$. Find $a$, given that $${F}${GG}(${n})=${GG}^{-1}(a)$.`, a: `$a=${a}$`,
    steps: [m(`${GG}(${n})=${u}`, `$${GG}$ goes first.`), m(`${F}(${u})=${v}`, `Put the result into $${F}$.`), m(`${GG}^{-1}(a)=${v}\\ \\Rightarrow\\ a=${GG}(${v})`, `Use $${GG}$ on both sides to undo $${GG}^{-1}$.`), m(`a=${p}(${v})${pm(q)}=${a}`, `Put $${v}$ into $${GG}$.`)] };
} },
{ id: 'inverse-disc', section: 'together', name: 'Use an inverse, a composite and the discriminant', level: 3, make(r) {
  const [d, n, c, w] = until(() => [r.int(2, 4), r.pick([2, 4]), r.int(1, 5), r.int(1, 20)], ([d, n, c, w]) => d * c > w);
  const K = d * c - w; // d x^2 + dn k x + (K + k) = 0 ; disc = d^2 n^2 k^2 - 4d(k+K)
  const A = d * d * n * n, B = 4 * d, C = 4 * d * K, g0 = gcd(gcd(A, B), C), a = A / g0, b = B / g0, c0 = C / g0;
  for (const k of [2, -3]) must(near((d * n * k) ** 2 - 4 * d * (K + k), g0 * (a * k * k - b * k - c0)), 'disc');
  return { q: `$${F}(x)=\\dfrac{x-k}{${d}}$ and $${GG}(x)=x^2+${n}kx+${c}$. The equation $${F}^{-1}${GG}(x)=${w}$ has two distinct real roots. Show that $${quad(a, -b, -c0, 'k')}>0$.`, a: `As printed`,
    steps: [m(`y=\\dfrac{x-k}{${d}}\\ \\Rightarrow\\ ${F}^{-1}(x)=${d}x+k`, `Multiply by ${d}, add $k$, then change the letter.`), m(`${d}(x^2+${n}kx+${c})+k=${w}`, `$${GG}$ goes in first, all of it inside the bracket.`), m(`${d}x^2+${d * n}kx+(k${pm(K)})=0`, 'Make one side 0. Group the terms with no $x$.'), m(`(${d * n}k)^2-4(${d})(k${pm(K)})>0`, 'Two distinct real roots means $b^2-4ac>0$. Write $>0$ now.'), m(`${sum([[A, 'k^2'], [-B, 'k'], [-C, '']])}>0`, 'Square both parts of $b$, and expand.'), m(`${quad(a, -b, -c0, 'k')}>0`, g0 === 1 ? 'This is the printed form.' : `Divide by ${g0}, which is positive.`)] };
} },
{ id: 'two-facts', section: 'build', name: 'Find a straight-line model from two facts', level: 1, make(r) {
  const a = r.nz(-6, 9), b = r.int(80, 120), t1 = r.int(1, 4), t2 = t1 + r.int(2, 5), t3 = t2 + r.int(1, 3), f = x => a * x + b;
  must((f(t2) - f(t1)) / (t2 - t1) === a && f(t3) > 0, 'line');
  const c = v => (v === 1 ? 'a' : `${v}a`);
  return { q: `The mass of a block after $t$ days is modelled by $m=at+b$ grams. $m=${f(t1)}$ when $t=${t1}$, and $m=${f(t2)}$ when $t=${t2}$. Find $a$ and $b$, and predict the mass when $t=${t3}$.`, a: `$a=${a}$, $b=${b}$, and ${f(t3)} grams`,
    steps: [m(`${c(t1)}+b=${f(t1)},\\qquad ${c(t2)}+b=${f(t2)}`, 'Put in each pair of values.'), m(`${c(t2 - t1)}=${f(t2) - f(t1)}\\ \\Rightarrow\\ a=${a}`, 'Subtract the first equation from the second.'), m(`b=${f(t1)}-${t1}\\times${br(a)}=${b}`, 'Use the first equation.'), m(`m=${a === 1 || a === -1 ? (a < 0 ? '-' : '') : a + '\\times'}${t3}+${b}=${f(t3)}\\text{ grams}`, `Substitute $t=${t3}$ and give the unit.`)] };
} },
{ id: 'remove-height', section: 'build', name: 'Write an area in terms of one length', level: 3, make(r) {
  const n = r.int(1, 4), lid = r.pick([true, false]), k = r.int(1, 12) * 10 * n, V = k, ends = (lid ? 2 : 1) * n, per = 2 * (1 + n), num = per * V / n;
  must(Number.isInteger(num), 'whole'); const x = 5, h = V / (n * x * x); must(near(ends * x * x + per * x * h, ends * x * x + num / x), 'area');
  const nx = n === 1 ? 'x' : `${n}x`, n2 = n === 1 ? 'x^2' : `${n}x^2`;
  return { q: `A box ${lid ? 'with a lid' : 'with no lid'} has a base measuring $x$ cm by $${nx}$ cm. Its volume is ${V} cm³. Find its outside surface area $A$ in terms of $x$ only.`, a: `$A=${sum([[ends, 'x^2']])}+\\dfrac{${num}}{x}$`,
    steps: [t('Let the height be $h$ cm.', 'The height is not wanted, but you need a letter for it so that you can remove it.'), m(`${n2}h=${V}\\ \\Rightarrow\\ h=\\dfrac{${V}}{${n2}}`, 'Volume is base area times height.'), m(`A=${sum([[ends, 'x^2']])}+${per}xh`, `${lid ? 'A base and a lid' : 'One base, no lid'}. The four sides go once round the base, a distance of $${per}x$, at height $h$.`), m(`A=${sum([[ends, 'x^2']])}+${per}x\\times\\dfrac{${V}}{${n2}}`, 'Substitute for $h$.'), m(`A=${sum([[ends, 'x^2']])}+\\dfrac{${num}}{x}`, `The numbers give ${num}, and $\\dfrac{x}{x^2}=\\dfrac{1}{x}$.`)] };
} },
{ id: 'long-term', section: 'read', name: 'Find the start and the long-term value', level: 1, make(r) {
  const a = r.int(2, 30) * 10, b = r.int(2, 40) * 10, k = r.pick(['0.1', '0.2', '0.3', '0.5', '2']), up = r.pick([true, false]), f = x => (up ? a + b * (1 - Math.exp(-k * x)) : a + b * Math.exp(-k * x)), s = up ? a : a + b, l = up ? a + b : a;
  must(near(f(0), s) && near(f(400), l), 'values');
  return { q: `A population is modelled by $P=${up ? `${a}+${b}\\left(1-${E}^{-${k}t}\\right)` : `${a}+${b}${E}^{-${k}t}`}$. Find its value at the start, and describe what happens in the long term.`, a: `It starts at ${s} and ${up ? 'increases' : 'decreases'}, tending to ${l}.`,
    steps: [m(`t=0:\\quad P=${up ? `${a}+${b}(1-1)` : `${a}+${b}`}=${s}`, `$${E}^0=1$.`), m(`t\\text{ very large}:\\quad ${E}^{-${k}t}\\to0`, 'The power is a large negative number.'), m(`P\\to${up ? `${a}+${b}` : a}=${l}`.replace(`${a}=${a}`, `${a}`), up ? `The bracket tends to 1. Remember to add ${a}.` : `Only the second part vanishes. The ${a} stays.`), t(`$P$ ${up ? 'increases' : 'decreases'} and tends to ${l}.`, 'Give the direction and the number.')] };
} },
{ id: 'cosine-model', section: 'read', name: 'Read a cosine model', level: 2, make(r) {
  const b = r.int(1, 5) * 2, a = b + r.int(3, 20), w = r.pick([10, 15, 30, 45]), s = r.pick([1, -1]), half = r.pick([1, -1]), f = x => a + s * b * Math.cos(w * x * Math.PI / 180);
  const V = a + s * half * b / 2, A1 = half > 0 ? 60 : 120, A2 = 360 - A1; must(near(f(A1 / w), V) && near(f(A2 / w), V), 'solve');
  const P = v => `${red(v, w)[1] === 1 ? v / w : fr(v, w)}`;
  return { q: `The height of a wheel’s edge is modelled by $h=${a}${s < 0 ? '-' : '+'}${b}\\cos(${w}t)^\\circ$ metres, where $t$ is in seconds. Find the least and greatest heights, the time for one cycle, and the first two times when $h=${V}$.`, a: `${a - b} m and ${a + b} m. One cycle takes ${360 / w} seconds. $t=${P(A1)}$ and $t=${P(A2)}$`,
    steps: [m(`-1\\le\\cos(${w}t)^\\circ\\le1\\ \\Rightarrow\\ ${a - b}\\le h\\le${a + b}`, `${b} is the size of the swing either side of ${a}.`), m(`${w}t=360\\ \\Rightarrow\\ t=${360 / w}`, 'Cosine repeats every $360^\\circ$.'), m(`\\cos(${w}t)^\\circ=${half * 0.5}`, `Put $h=${V}$, subtract ${a} and divide by $${s * b}$.`), m(`${w}t=${A1}\\ \\text{ or }\\ ${w}t=360-${A1}=${A2}`, 'The calculator gives the first angle. The symmetry of the graph gives the second.'), m(`t=${P(A1)}\\ \\text{ or }\\ t=${P(A2)}`, `Divide by ${w}.`)] };
} },
{ id: 'damping', section: 'improve', name: 'Change a formula so that the swings shrink', level: 2, make(r) {
  const a = r.int(5, 40) * 10, b = r.int(1, 4) * 10, w = r.pick([20, 30, 45, 60]), k = r.pick([0.1, 0.2, 0.5]), T = r.int(5, 12), v = b * Math.exp(-k * T), R = v.toPrecision(3);
  must(v < b && v > 0, 'shrinks'); const S = R;
  return { q: `The number of fish in a lake is modelled by $N=${a}+${b}\\cos(${w}t)^\\circ$. Write a new formula in which the swings die away, using the factor $${E}^{-${k}t}$. How far from ${a} can $N$ be when $t=${T}$?`, a: `$N=${a}+${b}${E}^{-${k}t}\\cos(${w}t)^\\circ$. No more than ${S} from ${a} (3 s.f.)`,
    steps: [t(`The ${b} sets the size of the swings. The ${a} is the middle value.`, 'Cosine lies between $-1$ and 1.'), m(`N=${a}+${b}${E}^{-${k}t}\\cos(${w}t)^\\circ`, `Multiply only the ${b} by the factor, so $N$ settles at ${a}.`), m(`${b}${E}^{-${k}\\times${T}}=${S}\\ (3\\text{ s.f.})`, 'This is the largest the swing could be at that time.')] };
} },
];
