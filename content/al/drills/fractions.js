// Fresh-number practice for "Algebraic and partial fractions". Every answer is computed and tested inside make().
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
const abs = Math.abs;
// "+ c/(ax+b)" with its sign, or without a leading plus
const over = (n, bot, first) => { const [p, q] = red(n, 1); return (p < 0 ? '-' : first ? '' : '+') + `\\dfrac{${Math.abs(p)}}{${bot}}`; };
const part = (n, d, bot, first) => { const [p, q] = red(n, d); return (p < 0 ? '-' : first ? '' : '+') + `\\dfrac{${Math.abs(p)}}{${q === 1 ? bot : `${q}(${bot})`}}`; };
const poly = c => { let s = ''; c.forEach((k, i) => { const p = c.length - 1 - i; if (!k) return; const v = p === 0 ? '' : p === 1 ? 'x' : `x^${p}`; const a = Math.abs(k); s += (k < 0 ? '-' : s ? '+' : '') + (a === 1 && v ? '' : a) + v; }); return s || '0'; };
const mul = (a, b) => { const o = Array(a.length + b.length - 1).fill(0); a.forEach((x, i) => b.forEach((y, j) => { o[i + j] += x * y; })); return o; };
const ev = (c, x) => c.reduce((s, k) => s * x + k, 0);
const B = (a, b) => `(${lin(a, b)})`;
const distinct = a => new Set(a).size === a.length;

module.exports = [
{ id: 'cancel', section: 'cancel', name: 'Simplify by factorising', level: 1, make(r) {
  const [p, q, s] = until(() => [r.nz(-7, 7), r.nz(-7, 7), r.nz(-7, 7)], a => distinct(a) && a[0] + a[1] && a[0] + a[2]);
  const T = mul([1, p], [1, q]), D = mul([1, p], [1, s]); must(near(ev(T, 11) / ev(D, 11), (11 + q) / (11 + s)), 'value');
  return { q: `Simplify $\\dfrac{${poly(T)}}{${poly(D)}}$.`, a: `$\\dfrac{${lin(1, q)}}{${lin(1, s)}}$`,
    steps: [m(`${poly(T)}=${B(1, p)}${B(1, q)}`, 'Factorise the top.'), m(`${poly(D)}=${B(1, p)}${B(1, s)}`, 'Factorise the bottom.'), m(`\\dfrac{${B(1, p)}${B(1, q)}}{${B(1, p)}${B(1, s)}}=\\dfrac{${lin(1, q)}}{${lin(1, s)}}`, `Cancel $${B(1, p)}$, a factor of the whole top and the whole bottom. Then stop, because $x$ is only a term.`)] };
} },
{ id: 'cubic-over', section: 'cubic', name: 'Simplify a cubic over a quadratic', level: 2, make(r) {
  const [p, q, a, b] = until(() => [r.nz(-4, 4), r.nz(-4, 4), r.int(2, 4), r.nz(-5, 5)], ([p, q, a, b]) => p !== q && p + q && gcd(a, abs(b)) === 1);
  const D = mul([1, p], [1, q]), N = mul(D, [a, b]); must(ev(N, -p) === 0 && ev(N, -q) === 0 && near(ev(N, 9) / ev(D, 9), 9 * a + b), 'factors');
  return { q: `Simplify $\\dfrac{${poly(N)}}{${poly(D)}}$.`, a: `$${lin(a, b)}$`,
    steps: [m(`${poly(D)}=${B(1, p)}${B(1, q)}`, 'Factorise the bottom. These are the factors that may cancel.'), m(`x=${-p}\\ \\text{ and }\\ x=${-q}\\ \\text{ both make the top }0`, `So $${B(1, p)}$ and $${B(1, q)}$ are factors of the top. Show the substitutions.`), m(`${poly(N)}=${B(1, p)}${B(1, q)}${B(a, b)}`, `The first terms must multiply to $${a}x^3$ and the last to $${N[3]}$.`), m(`${lin(a, b)}`, 'Cancel the two matching factors.')] };
} },
{ id: 'divide', section: 'divide', name: 'Find a quotient and remainder', level: 2, make(r) {
  const [a, b, c, p, R] = until(() => [r.int(1, 4), r.nz(-5, 5), r.nz(-6, 6), r.nz(-4, 4), r.nz(-9, 9)], () => true), N = mul([a, b, c], [1, p]); N[3] += R;
  must(ev(N, -p) === R && near(ev(N, 5), (5 + p) * ev([a, b, c], 5) + R), 'identity');
  const l1 = [N[1] - a * p, N[2], N[3]], l2 = [N[2] - b * p, N[3]]; must(l1[0] === b && l2[0] === c, 'steps');
  return { q: `Find the quotient and remainder when $${poly(N)}$ is divided by $${lin(1, p)}$.`, a: `Quotient $${poly([a, b, c])}$, remainder $${R}$`,
    steps: [m(`${a === 1 ? '' : a}x^2${B(1, p)}=${poly([a, a * p, 0, 0])}`, `This matches the cubic term. Take it away to leave $${poly(l1)}$.`), m(`${lin(b, 0)}${B(1, p)}=${poly([b, b * p, 0])}`, `Take this away to leave $${poly(l2)}$.`), m(`${c}${B(1, p)}=${lin(c, c * p)}`, `Take this away to leave $${R}$, which has no $x$, so stop.`), m(`x=${-p}:\\quad ${poly(N)}=${R}`, 'As a check, this value of $x$ gives the remainder directly.')] };
} },
{ id: 'remainder', section: 'divide', name: 'Find a remainder without dividing', level: 1, make(r) {
  const p = r.nz(-3, 3), c = until(() => [r.int(1, 4), r.int(-5, 5), r.int(-6, 6), r.nz(-9, 9)], c => ev(c, p) !== 0), v = ev(c, p); let k = [], s = 0; for (const x of c) { s = s * p + x; k.push(s); } must(k[3] === v, 'synthetic');
  return { q: `Find the remainder when $${poly(c)}$ is divided by $${lin(1, -p)}$.`, a: `$${v}$`,
    steps: [m(`${lin(1, -p)}=0\\ \\Rightarrow\\ x=${p}`, 'At this value the bracket is 0, so only the remainder is left.'), m(`${c.map((x, i) => (i ? (x * p ** (3 - i) < 0 ? '' : '+') : '') + x * p ** (3 - i)).join('')}=${v}`, `Substitute $x=${p}$, one term at a time.`)] };
} },
{ id: 'combine', section: 'combine', name: 'Subtract two algebraic fractions', level: 1, make(r) {
  const [a, b, p, q] = until(() => [r.int(2, 7), r.int(2, 7), r.nz(-6, 6), r.nz(-6, 6)], ([a, b, p, q]) => p !== q && a !== b && a * q - b * p), T = [a - b, a * q - b * p]; must(near(a / (8 + p) - b / (8 + q), ev(T, 8) / ((8 + p) * (8 + q))), 'value');
  return { q: `Write $\\dfrac{${a}}{${lin(1, p)}}-\\dfrac{${b}}{${lin(1, q)}}$ as a single fraction.`, a: `$\\dfrac{${lin(...T)}}{${B(1, p)}${B(1, q)}}$`,
    steps: [m(`\\dfrac{${a}${B(1, q)}-${b}${B(1, p)}}{${B(1, p)}${B(1, q)}}`, 'Multiply each top by the other bottom.'), m(`${lin(a, a * q)}${lin(-b, -b * p)}=${lin(...T)}`, 'Expand the top. The minus acts on both terms of the second bracket.'), m(`\\dfrac{${lin(...T)}}{${B(1, p)}${B(1, q)}}`, 'Leave the bottom in factors.')] };
} },
{ id: 'nested', section: 'combine', name: 'Clear fractions inside a fraction', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.int(1, 6), r.nz(-7, 7), r.int(2, 6), r.nz(-7, 7)], ([a, b, c, d]) => gcd(gcd(a, abs(b)), gcd(c, abs(d))) === 1 && a * d * d + b * c * c !== 0);
  const N = [a, 0, b], D = [c, d, 0], X = 13; must(near((a + b / X ** 2) / (c + d / X), ev(N, X) / ev(D, X)), 'value'); const f = (k, z) => (k < 0 ? '-' : '+') + `\\frac{${abs(k)}}{${z}}`;
  must(!near(ev(N, -d / c), 0), 'nothing cancels');
  return { q: `Simplify $\\dfrac{${a}${f(b, 'x^2')}}{${c}${f(d, 'x')}}$.`, a: `$\\dfrac{${poly(N)}}{${poly(D)}}$`,
    steps: [t('Multiply the whole top and the whole bottom by $x^2$.', 'This clears both small fractions, and keeps the value the same.'), m(`x^2\\left(${a}${f(b, 'x^2')}\\right)=${poly(N)}`, 'Multiply every term on the top.'), m(`x^2\\left(${c}${f(d, 'x')}\\right)=${poly(D)}`, 'Multiply every term on the bottom.')] };
} },
{ id: 'solve-linear', section: 'solve', name: 'Solve an equation with two fractions', level: 2, make(r) {
  const [a, b, c, d] = until(() => [r.nz(-6, 6), r.nz(-6, 6), r.nz(-6, 6), r.nz(-6, 6)], ([a, b, c, d]) => distinct([a, b, c, d]) && a + d !== b + c && b * c !== a * d);
  const k = a + d - b - c, n = b * c - a * d, x = n / k; must(near((x + a) / (x + b), (x + c) / (x + d)) && !near(x, -b) && !near(x, -d), 'root');
  return { q: `Solve $\\dfrac{${lin(1, a)}}{${lin(1, b)}}-\\dfrac{${lin(1, c)}}{${lin(1, d)}}=0$.`, a: `$x=${fr(n, k)}$`,
    steps: [m(`\\dfrac{${lin(1, a)}}{${lin(1, b)}}=\\dfrac{${lin(1, c)}}{${lin(1, d)}}`, 'Put one fraction on each side.'), m(`${B(1, a)}${B(1, d)}=${B(1, c)}${B(1, b)}`, 'Multiply both sides by both bottoms.'), m(`${poly(mul([1, a], [1, d]))}=${poly(mul([1, c], [1, b]))}`, 'Expand.'), m(`${lin(k, 0)}=${n}\\ \\Rightarrow\\ x=${fr(n, k)}`, 'The $x^2$ terms cancel. Neither bottom is 0 here.')] };
} },
{ id: 'solve-quadratic', section: 'solve', name: 'Solve a fraction equation with three terms', level: 3, make(r) {
  // a/x + b/(x+p) = 1 -> x^2 + (p-a-b)x - ap = 0
  const [a, b, p] = until(() => [r.nz(-9, 12), r.nz(-9, 12), r.nz(-6, 6)], ([a, b, p]) => { const B1 = p - a - b, d = B1 * B1 + 4 * a * p, s = Math.sqrt(d); return d > 0 && Number.isInteger(s) && B1; });
  const B1 = p - a - b, s = Math.sqrt(B1 * B1 + 4 * a * p), u = (-B1 + s) / 2, v = (-B1 - s) / 2; must([u, v].every(x => near(a / x + b / (x + p), 1)), 'roots');
  return { q: `Solve $\\dfrac{${a}}{x}${over(b, lin(1, p))}=1$.`.replace(/\\dfrac\{-(\d+)\}/, '-\\dfrac{$1}'), a: `$x=${u}$ or $x=${v}$`,
    steps: [m(`${a}${B(1, p)}${lin(b, 0)[0] === '-' ? '' : '+'}${lin(b, 0)}=x${B(1, p)}`, `Multiply all three terms by $x${B(1, p)}$, including the 1.`), m(`${lin(a + b, a * p)}=${poly([1, p, 0])}`, 'Expand and collect.'), m(`${poly([1, B1, -a * p])}=0`, 'Make one side 0.'), m(`${B(1, -u)}${B(1, -v)}=0\\ \\Rightarrow\\ x=${u}\\ \\text{ or }\\ x=${v}`, 'Factorise. Neither value makes a bottom 0.')] };
} },
{ id: 'top-heavy', section: 'split', name: 'Split a top-heavy fraction', level: 2, make(r) {
  const [a, b, k, R] = until(() => [r.pick([1, 1, 2, 3, -1, -2]), r.nz(-7, 7), r.int(2, 6), r.nz(-12, 12)], ([a, b]) => gcd(abs(a), abs(b)) === 1 && (a > 0 || b > 0)), K = a < 0 ? -k : k, n = K * a, c = K * b + R, bot = a < 0 ? `${b}${lin(a, 0)}` : lin(a, b); must(near(ev([n, c], 20) / ev([a, b], 20), K + R / ev([a, b], 20)), 'value');
  return { q: `Write $\\dfrac{${lin(n, c)}}{${bot}}$ in the form $p+\\dfrac{q}{${bot}}$.`, a: `$${K}${over(R, bot)}$`,
    steps: [m(`${K}(${bot})=${lin(n, K * b)}`, `This has the right $x$ term.`), m(`${lin(n, c)}=${K}(${bot})${pm(R)}`, `You have $${K * b}$ and want $${c}$, so ${R > 0 ? 'add' : 'subtract'} ${abs(R)}.`), m(`${K}${over(R, bot)}`, `Divide each part by $${bot}$.`)] };
} },
{ id: 'subject', section: 'forms', name: 'Make a repeated letter the subject', level: 2, make(r) {
  const [a, b, c] = until(() => [r.int(1, 5), r.int(1, 9), r.int(2, 7)], ([a, b, c]) => gcd(gcd(a, b), c) === 1), k = 3, y = b * k / (a + c * k); must(near(a * y / (b - c * y), k), 'subject');
  return { q: `$\\dfrac{${lin(a, 0, 'y')}}{${b}-${c}y}=k$. Write $y$ in terms of $k$.`, a: `$y=\\dfrac{${b === 1 ? '' : b}k}{${a}+${c}k}$`,
    steps: [m(`${lin(a, 0, 'y')}=k(${b}-${c}y)`, 'Multiply both sides by the whole bottom.'), m(`${lin(a, 0, 'y')}+${c}ky=${b === 1 ? '' : b}k`, 'Expand, then put every $y$ term on one side.'), m(`y(${a}+${c}k)=${b === 1 ? '' : b}k`, 'Take out $y$.'), m(`y=\\dfrac{${b === 1 ? '' : b}k}{${a}+${c}k}`, 'Divide by the bracket.')] };
} },
{ id: 'half-root', section: 'forms', name: 'Match a printed form with a root', level: 3, make(r) {
  const [a, b, k, n] = until(() => [r.int(5, 12), r.int(2, 5), r.int(2, 7), r.int(2, 3)], ([a, b, k, n]) => gcd(b * k, n * n) !== b * k && gcd(a, b) === 1); // y/(a-bx^2)=k -> n^2x^2 = n^2(ak-y)/(bk)
  const N = n * n, g = gcd(N, b * k), P = N / g, Q = b * k / g, x = 0.7, y = k * (a - b * x * x); must(Q > 1 && near(Math.sqrt((P * a * k - P * y) / Q) / n, x), 'form');
  const tgt = `\\dfrac{1}{${n}}\\sqrt{\\dfrac{${P * a * k}-${P === 1 ? '' : P}y}{${Q}}}`;
  return { q: `$\\dfrac{y}{${a}-${b}x^2}=${k}$ and $x>0$. Write $x$ in the form $\\dfrac{1}{${n}}\\sqrt{\\dfrac{p-qy}{r}}$, where $p$, $q$ and $r$ are integers.`, a: `$x=${tgt}$`,
    steps: [m(`y=${a * k}-${b * k}x^2`, `Multiply by the whole bottom, and expand.`), m(`${b * k}x^2=${a * k}-y`, 'Get the $x^2$ term alone.'), m(`${N}x^2=\\dfrac{${P * a * k}-${P === 1 ? '' : P}y}{${Q}}`, `The target has $${n}x$ equal to a root, so you need $${N}x^2$. Multiply both sides by $${fr(N, b * k)}$.`), m(`x=${tgt}`, `Take the positive root, because $x>0$. Then divide by ${n}.`)] };
} },
{ id: 'pf-two', section: 'two', name: 'Partial fractions with two brackets', level: 1, make(r) {
  const [A, C, p, a, q] = until(() => [r.nz(-6, 6), r.nz(-6, 6), r.nz(-5, 5), r.int(1, 3), r.nz(-5, 5)], ([A, C, p, a, q]) => gcd(a, abs(q)) === 1 && q !== a * p && A * a + C && A * q + C * p);
  const n = A * a + C, c = A * q + C * p; must(c !== 0 && near((n * 9 + c) / ((9 + p) * (9 * a + q)), A / (9 + p) + C / (9 * a + q)), 'value'); const u = -p, v = -q / a;
  return { q: `Express $\\dfrac{${lin(n, c)}}{${B(1, p)}${B(a, q)}}$ in partial fractions.`, a: `$${over(A, lin(1, p), true)}${over(C, lin(a, q))}$`,
    steps: [m(`${lin(n, c)}\\equiv A${B(a, q)}+B${B(1, p)}`, `The form is $\\dfrac{A}{${lin(1, p)}}+\\dfrac{B}{${lin(a, q)}}$. Multiply by the whole bottom.`), m(`x=${u}:\\ ${n * u + c}=${a * u + q === 1 ? '' : a * u + q === -1 ? '-' : a * u + q}A\\ \\Rightarrow\\ A=${A}`, 'This makes the $B$ bracket 0.'), m(`x=${fr(-q, a)}:\\ ${fr(-n * q + c * a, a)}=${fr(-q + p * a, a).replace(/^(-?)1$/, '$1')}B\\ \\Rightarrow\\ B=${C}`, 'This makes the $A$ bracket 0.'), m(`${over(A, lin(1, p), true)}${over(C, lin(a, q))}`, 'Write out the fractions.')] };
} },
{ id: 'pf-letter', section: 'two', name: 'Partial fractions for k/(n(a − n))', level: 2, make(r) {
  const [a, k] = [r.int(3, 20), r.int(1, 12) * 5], g = gcd(a, k), P = k / g, Q = a / g; must(near(k / (2 * (a - 2)), P / Q / 2 + P / Q / (a - 2)), 'value'); const f = b => `\\dfrac{${P}}{${Q === 1 ? b : b === 'n' ? `${Q}n` : `${Q}(${b})`}}`;
  return { q: `Express $\\dfrac{${k}}{n(${a}-n)}$ in partial fractions.`, a: `$${f('n')}+${f(`${a}-n`)}$`,
    steps: [m(`${k}\\equiv A(${a}-n)+Bn`, `The form is $\\dfrac An+\\dfrac{B}{${a}-n}$. Keep $${a}-n$ as it is.`), m(`n=0:\\ ${k}=${a}A\\ \\Rightarrow\\ A=${fr(k, a)}`, 'The $B$ term is 0.'), m(`n=${a}:\\ ${k}=${a}B\\ \\Rightarrow\\ B=${fr(k, a)}`, 'The $A$ term is 0.'), m(`${f('n')}+${f(`${a}-n`)}`, 'Write out the fractions.')] };
} },
{ id: 'pf-three', section: 'three', name: 'Partial fractions with three factors', level: 2, make(r) {
  const [p, q, A, C] = until(() => [r.nz(-4, 4), r.nz(-4, 4), r.nz(-5, 5), r.nz(-5, 5)], ([p, q, A, C]) => p !== q && A + C && A * (p + q) + C * q - (A + C) * p), D = -A - C, n = A * (p + q) + C * q + D * p, c = A * p * q; // A/x + C/(x+p) + D/(x+q)
  must(near((n * 7 + c) / (7 * (7 + p) * (7 + q)), A / 7 + C / (7 + p) + D / (7 + q)), 'value'); const ans = `${over(A, 'x', true)}${over(C, lin(1, p))}${over(D, lin(1, q))}`, co = (v, L) => (v === 1 ? '' : v === -1 ? '-' : v) + L;
  return { q: `Express $\\dfrac{${lin(n, c)}}{x${B(1, p)}${B(1, q)}}$ in partial fractions.`, a: `$${ans}$`,
    steps: [m(`${lin(n, c)}\\equiv A${B(1, p)}${B(1, q)}+Bx${B(1, q)}+Cx${B(1, p)}`, `The form is $\\dfrac Ax+\\dfrac{B}{${lin(1, p)}}+\\dfrac{C}{${lin(1, q)}}$. Multiply by the whole bottom.`), m(`x=0:\\ ${c}=${co(p * q, 'A')}\\ \\Rightarrow\\ A=${A}`, 'The other two terms contain $x$.'), m(`x=${-p}:\\ ${-n * p + c}=${co(-p * (q - p), 'B')}\\ \\Rightarrow\\ B=${C}`, `This makes $${B(1, p)}$ equal to 0.`), m(`x=${-q}:\\ ${-n * q + c}=${co(-q * (p - q), 'C')}\\ \\Rightarrow\\ C=${D}`, `This makes $${B(1, q)}$ equal to 0.`), m(ans, 'Write out the fractions. The three constants add up to 0, as they should here.')] };
} },
{ id: 'pf-repeated', section: 'repeated', name: 'Partial fractions with a repeated bracket', level: 3, make(r) {
  const [A, p, a, q, C] = until(() => [r.nz(-4, 4), r.nz(-4, 4), r.pick([1, 1, 2, 3]), r.nz(-4, 4), r.nz(-6, 6)], ([A, p, a, q, C]) => gcd(a, abs(q)) === 1 && q !== a * p && !(a === 2 && abs(q) === 1 && p === 2) && A * a * q - A * a * a * p + C && A * q * q - A * a * p * q + C * p), Bc = -A * a;
  const n = 2 * A * a * q + Bc * (q + a * p) + C, c = A * q * q + Bc * p * q + C * p; must(n !== 0 && c !== 0 && near((n * 6 + c) / ((6 + p) * (6 * a + q) ** 2), A / (6 + p) + Bc / (6 * a + q) + C / (6 * a + q) ** 2), 'value');
  const S = `${B(a, q)}^2`, ans = `${over(A, lin(1, p), true)}${over(Bc, lin(a, q))}${over(C, S)}`, w = (q - a * p) ** 2, co = (v, L) => (v === 1 ? '' : v === -1 ? '-' : v) + L;
  return { q: `Express $\\dfrac{${lin(n, c)}}{${B(1, p)}${S}}$ in partial fractions.`, a: `$${ans}$`,
    steps: [m(`\\dfrac{A}{${lin(1, p)}}+\\dfrac{B}{${lin(a, q)}}+\\dfrac{C}{${S}}`, 'The repeated bracket needs two fractions.'), m(`${lin(n, c)}\\equiv A${S}+B${B(1, p)}${B(a, q)}+C${B(1, p)}`, 'Multiply by the whole bottom.'), m(`x=${fr(-q, a)}:\\ ${fr(-n * q + c * a, a)}=${fr(p * a - q, a).replace(/^(-?)1$/, '$1')}C\\ \\Rightarrow\\ C=${C}`, 'This leaves only $C$.'), m(`x=${-p}:\\ ${-n * p + c}=${co(w, 'A')}\\ \\Rightarrow\\ A=${A}`, 'This leaves only $A$.'), m(`x^2:\\ 0=${co(a * a, 'A')}+${co(a, 'B')}\\ \\Rightarrow\\ B=${Bc}`, 'Match the $x^2$ terms. The left side has none.'), m(ans, 'Write out all three fractions.')] };
} },
{ id: 'square-alone', section: 'repeated', name: 'Split a linear top over a square', level: 2, make(r) {
  const [a, b, k, R] = until(() => [r.int(1, 4), r.nz(-5, 5), r.int(2, 6), r.nz(-9, 9)], ([a, b, k, R]) => gcd(a, abs(b)) === 1 && k * b + R), n = k * a, c = k * b + R; must(near((9 * n + c) / (9 * a + b) ** 2, k / (9 * a + b) + R / (9 * a + b) ** 2), 'value'); const S = `${B(a, b)}^2`;
  return { q: `Write $\\dfrac{${lin(n, c)}}{${S}}$ as the sum of two simpler fractions.`, a: `$${over(k, lin(a, b), true)}${over(R, S)}$`,
    steps: [m(`${lin(n, c)}=${k}${B(a, b)}${pm(R)}`, `$${k}${B(a, b)}=${lin(n, k * b)}$ has the right $x$ term. Then correct the number.`), m(`\\dfrac{${k}${B(a, b)}}{${S}}${over(R, S)}`, 'Split over the same bottom.'), m(`${over(k, lin(a, b), true)}${over(R, S)}`, 'One bracket cancels in the first fraction.')] };
} },
{ id: 'series-form', section: 'use', name: 'Write in the form k(1 + ax)ⁿ', level: 2, make(r) {
  const [c, b, a, n] = until(() => [r.int(1, 12), r.int(2, 5), r.nz(-5, 5), r.int(1, 2)], () => true), d = b ** n; must(near(c / (b + a * 0.1) ** n, c / d * (1 + a * 0.1 / b) ** -n), 'value');
  const [p, q] = red(a, b), term = `${p < 0 ? '-' : '+'}${q === 1 ? (abs(p) === 1 ? '' : abs(p)) + 'x' : `\\frac{${abs(p) === 1 ? '' : abs(p)}x}{${q}}`}`, bot = `${b}${lin(a, 0)[0] === '-' ? '' : '+'}${lin(a, 0)}`, k = fr(c, d), K = k === '1' ? '' : k;
  return { q: `Write $\\dfrac{${c}}{${n === 1 ? bot : `(${bot})^2`}}$ in the form $k(1+ax)^{-${n}}$.`, a: `$${K}\\left(1${term}\\right)^{-${n}}$`,
    steps: [m(`${c === 1 ? '' : c}(${bot})^{-${n}}`, 'Dividing by a bracket is the same as multiplying by its negative power.'), m(`${c === 1 ? '' : c + '\\times'}${b}^{-${n}}\\left(1${term}\\right)^{-${n}}`, `Take ${b} out of the bracket. The power acts on it too.`), m(`${K}\\left(1${term}\\right)^{-${n}}`, `$${c}\\times${fr(1, d)}=${k}$.`)] };
} },
];
