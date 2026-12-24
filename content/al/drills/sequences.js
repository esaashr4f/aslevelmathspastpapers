// Fresh-number practice for "Sequences and series". Every answer is computed and tested inside make().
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
const money = x => '£' + x.toFixed(2);
const S = (a, R, n) => a * (1 - R ** n) / (1 - R);
const add = (a, k) => { let s = 0; for (let i = 0; i < k; i++) s += a(i); return s; };
const sg = b => (b < 0 ? `-${-b}` : `+${b}`);
const cut = x => `${Math.floor(x * 100 + 1e-9) / 100}\\ldots`;

module.exports = [
{ id: 'recur', section: 'rules', name: 'Terms from a recurrence relation', level: 1, make(r) {
  const p = r.int(2, 4), q = r.nz(-7, 7), a = r.int(1, 6), u = [a]; for (let i = 0; i < 3; i++) u.push(p * u[i] + q); if (u[1] === u[0]) return this.make(r); must(u[3] === p * (p * (p * a + q) + q) + q, 'terms');
  return { q: `A sequence has $u_1=${a}$ and $u_{n+1}=${p}u_n${sg(q)}$. Find $u_2$, $u_3$ and $u_4$.`, a: `$${u[1]},\\ ${u[2]},\\ ${u[3]}$`, steps: [1, 2, 3].map(i => m(`u_${i + 1}=${p}\\times${br(u[i - 1])}${sg(q)}=${u[i]}`, i === 1 ? 'Put the first term into the rule.' : `Now put $u_${i}=${u[i - 1]}$ in.`)) };
} },
{ id: 'periodic', section: 'behaviour', name: 'Periodic sequences', level: 2, make(r) {
  const k = r.int(3, 12), c = r.int(1, 9) * r.pick([-1, 1]); let a = r.int(-6, 9); if (2 * a === c || a === c) return this.make(r); const N = r.int(30, 120), b = c - a, u = N % 2 ? a : b; let w = a; for (let i = 1; i < N; i++) w = c - w; must(w === u, 'position');
  return { q: `A sequence has $u_1=${a}$ and $u_{n+1}=${c}-u_n$. Describe its behaviour and find $u_{${N}}$.`, a: `Periodic with period 2, and $u_{${N}}=${u}$`, steps: [m(`u_2=${c}-${br(a)}=${b}`, 'Put in the first term.'), m(`u_3=${c}-${br(b)}=${a}`, 'This is $u_1$ again, so the terms repeat.'), t(`The sequence is periodic with period 2. ${N} is ${N % 2 ? 'odd' : 'even'}, so $u_{${N}}=u_${N % 2 ? 1 : 2}=${u}$.`, 'Odd positions match $u_1$ and even positions match $u_2$.')] };
} },
{ id: 'block', section: 'sigma', name: 'Sum of a repeating sequence', level: 2, make(r) {
  const L = r.int(3, 4), B = Array.from({ length: L }, () => r.nz(-5, 8)), n = r.int(20, 90), s = B.reduce((x, y) => x + y, 0), q = Math.floor(n / L), rem = n % L; if (s === 0 || rem === 0 || new Set(B).size < L) return this.make(r); const e = B.slice(0, rem).reduce((x, y) => x + y, 0), ans = q * s + e; must(add(i => B[i % L], n) === ans, 'direct');
  return { q: `The block $${B.join(',\\ ')}$ repeats for ever. Find the sum of the first ${n} terms.`, a: `$${ans}$`, steps: [m(`${sum(B.map(v => [v, '']))}=${s}`, 'Add one block.'), m(`${n}=${q}\\times${L}+${rem}`, `There are ${q} whole blocks and ${rem} more term${rem > 1 ? 's' : ''}.`), m(`${q}\\times${br(s)}${sg(e)}=${ans}`.replace('+0=', '='), `The extra part adds $${e}$.`)] };
} },
{ id: 'sigma-ap', section: 'apsum', name: 'Sigma notation with an AP', level: 2, make(r) {
  const p = r.int(2, 6), q = r.nz(-5, 7), lo = r.int(3, 9), hi = lo + r.int(9, 25), a = p * lo + q, l = p * hi + q, n = hi - lo + 1, ans = n * (a + l) / 2; must(add(i => p * (lo + i) + q, n) === ans, 'direct');
  return { q: `Find $\\displaystyle\\sum_{r=${lo}}^{${hi}}(${p}r${sg(q)})$.`, a: `${ans}`, steps: [m(`a=${p}(${lo})${sg(q)}=${a},\\qquad l=${p}(${hi})${sg(q)}=${l}`, `The terms go up by ${p}, so this is an AP. Find its first and last terms.`), m(`n=${hi}-${lo}+1=${n}`, 'Count both ends.'), m(`\\tfrac{${n}}{2}(${a}+${l})=${ans}`, 'Use $S_n=\\frac12n(a+l)$.')] };
} },
{ id: 'ap-two', section: 'ap', name: 'An AP from two terms', level: 1, make(r) {
  const a = r.int(-20, 40), d = r.nz(-7, 9), i = r.int(3, 6), j = i + r.int(3, 8), N = r.int(20, 60), U = k => a + (k - 1) * d; must(U(j) - U(i) === (j - i) * d, 'steps');
  return { q: `In an AP, term ${i} is $${U(i)}$ and term ${j} is $${U(j)}$. Find $a$, $d$ and term ${N}.`, a: `$a=${a}$, $d=${d}$, and term ${N} is $${U(N)}$`, steps: [m(`d=\\dfrac{${U(j)}-${br(U(i))}}{${j - i}}=${d}`, `From term ${i} to term ${j} is ${j - i} steps.`), m(`a=${U(i)}-${i - 1}\\times${br(d)}=${a}`, `Term ${i} is ${i - 1} steps after the first.`), m(`u_{${N}}=${a}+${N - 1}\\times${br(d)}=${U(N)}`, `Term ${N} is ${N - 1} steps after the first.`)] };
} },
{ id: 'ap-sim', section: 'apsum', name: 'Find a and d from a term and a sum', level: 2, make(r) {
  const a = r.int(-10, 25), d = r.nz(-6, 8), i = r.int(11, 20), n = 2 * r.int(4, 10); if (i === n || (i === 15 && n === 10)) return this.make(r); const u = a + (i - 1) * d, s = n / 2 * (2 * a + (n - 1) * d), R = 2 * s / n, K = 2 * (i - 1) - (n - 1); if (K <= 1) return this.make(r); must(add(k => a + k * d, n) === s && 2 * u - R === K * d, 'check');
  return { q: `Term ${i} of an AP is $${u}$. The sum of the first ${n} terms is $${s}$. Find $a$ and $d$.`, a: `$a=${a}$ and $d=${d}$`, steps: [m(`a+${i - 1}d=${u}`, `Term ${i} is ${i - 1} steps from the first.`), m(`\\tfrac{${n}}{2}(2a+${n - 1}d)=${s}\\ \\Rightarrow\\ 2a+${n - 1}d=${R}`, `Divide by ${n / 2}.`), m(`2a+${2 * (i - 1)}d=${2 * u}`, 'Double the first equation.'), m(`${K}d=${2 * u - R}\\ \\Rightarrow\\ d=${d}`, 'Subtract.'), m(`a=${u}-${i - 1}\\times${br(d)}=${a}`, 'Substitute back.')] };
} },
{ id: 'ap-count', section: 'apsum', name: 'How many terms for an AP total', level: 3, make(r) {
  const a = r.int(5, 30), d = r.int(2, 9), T = 50 * r.int(12, 60), s = n => n / 2 * (2 * a + (n - 1) * d), b = 2 * a - d, x = (-b + Math.sqrt(b * b + 8 * d * T)) / (2 * d); if (x % 1 < 0.02 || x % 1 > 0.98 || b === 0) return this.make(r); const n = Math.ceil(x); must(s(n) > T && s(n - 1) < T, 'first');
  return { q: `An AP has first term ${a} and common difference ${d}. Find the least number of terms whose sum is more than ${T}.`, a: `${n} terms`, steps: [m(`\\tfrac12n\\{${2 * a}+${d}(n-1)\\}>${T}`, 'A total, so use $S_n$.'), m(`${d}n^2${sum([[1, ''], [b, 'n']]).slice(1)}-${2 * T}>0`, 'Multiply by 2, expand and collect.'), m(`n=${cut(x)}`, 'The positive root of the equation. The other root is negative, so reject it.'), t(`$n$ is a whole number above this, so $n=${n}$. Check: $S_{${n - 1}}=${s(n - 1)}$ and $S_{${n}}=${s(n)}$.`, 'Round up, because the total has to go past the value.')] };
} },
{ id: 'gp-two', section: 'gp', name: 'A GP from two terms', level: 2, make(r) {
  const [p, q] = r.pick([[2, 1], [3, 1], [1, 2], [2, 3], [3, 2], [-1, 2], [-2, 1], [-3, 2], [-2, 3], [3, 4]]), i = r.int(2, 3), k = 3, a = r.int(1, 5) * q ** (i + k - 1), U = n => a * p ** (n - 1) / q ** (n - 1); if (Math.abs(a) > 1500) return this.make(r); must(near(U(i + k) / U(i), (p / q) ** 3), 'ratio');
  return { q: `In a GP, term ${i} is $${U(i)}$ and term ${i + k} is $${U(i + k)}$. Find $r$ and $a$.`, a: `$r=${fr(p, q)}$ and $a=${a}$`, steps: [m(`ar${i === 2 ? '' : `^${i - 1}`}=${U(i)},\\qquad ar^${i + k - 1}=${U(i + k)}`, 'Powers are one less than positions.'), m(`r^3=\\dfrac{${U(i + k)}}{${U(i)}}=${fr(p ** 3, q ** 3)}`, 'Divide, so that $a$ cancels.'), m(`r=${fr(p, q)}`, 'Take the cube root. The cube root of a negative is negative.'), m(`a=${U(i)}\\div${p < 0 ? `\\left(${fr(p, q)}\\right)` : fr(p, q)}${i === 2 ? '' : `^${i - 1}`}=${a}`.replace(/(\\div)(\\dfrac\{\d+\}\{\d+\})(\^)/, '$1\\left($2\\right)$3'), 'Go back to the first term by dividing.')] };
} },
{ id: 'gp-sum', section: 'gpsum', name: 'Sum of a GP', level: 1, make(r) {
  const a = r.int(2, 40), R = r.pick([-0.8, -0.6, -0.5, -0.4, 0.6, 0.7, 0.9, 1.1, 1.2, 1.5, -1.5]), n = r.int(5, 14), s = S(a, R, n); must(near(s, add(i => a * R ** i, n), 1e-6), 'direct');
  return { q: `Find the sum of the first ${n} terms of the GP with first term ${a} and common ratio $${R}$. Give your answer to 3 significant figures.`, a: `$${sf(s, 3)}$`, steps: [m(`S_{${n}}=\\dfrac{${a}\\left(1-${R < 0 ? `(${R})` : R}^{${n}}\\right)}{1-${br(R)}}`, R < 0 ? 'Keep the negative ratio in brackets.' : 'Use the booklet formula.'), m(`=${sf(s, 3)}`, 'Work it out in one go on the calculator and round at the end.')] };
} },
{ id: 'gp-count', section: 'gpsum', name: 'How many terms for a GP total', level: 3, make(r) {
  const a = r.int(10, 90), pc = r.pick([4, 6, 8, 10, 12, 15, 20]), R = (100 + pc) / 100, T = 100 * r.int(15, 90), x = Math.log(1 + T * (R - 1) / a) / Math.log(R); if (x < 4 || x % 1 < 0.02 || x % 1 > 0.98) return this.make(r); const n = Math.ceil(x), k = 1 + T * (R - 1) / a; must(S(a, R, n) > T && S(a, R, n - 1) < T, 'first');
  return { q: `A shop sells ${a} toys in week 1. Each week it sells ${pc}% more than the week before. In which week does the total number sold first pass ${T}?`, a: `Week ${n}`, steps: [m(`\\dfrac{${a}(${R}^n-1)}{${R}-1}>${T}`, `A total, so use $S_n$ with $r=${R}$.`), m(`${R}^n>1+\\dfrac{${T}\\times${+(R - 1).toFixed(2)}}{${a}}=${cut(k)}`, 'Multiply up, divide, then add 1.'), m(`n>\\dfrac{\\ln(${cut(k)})}{\\ln${R}}=${cut(x)}`, `Take logs. $\\ln${R}$ is positive, so the sign stays.`), t(`$n$ is a whole number, so the total first passes ${T} in week ${n}.`, 'Round up and answer in context.')] };
} },
{ id: 'inf', section: 'infinity', name: 'Sum to infinity', level: 1, make(r) {
  const q = r.int(3, 9), p = r.nz(-q + 1, q - 1); if (gcd(p, q) > 1) return this.make(r); const a = r.int(1, 6) * q; if (a === 18 && q === 3) return this.make(r); const s = red(a * q, q - p); must(near(S(a, p / q, 400), s[0] / s[1], 1e-6), 'limit'); const u2 = a * p / q, u3 = red(a * p * p, q * q);
  return { q: `A GP begins $${a},\\ ${u2},\\ ${fr(...u3)},\\dots$ Explain why it has a sum to infinity, and find it.`, a: `$${fr(...s)}$, because $|r|<1$`, steps: [m(`r=\\dfrac{${u2}}{${a}}${gcd(a, u2) > 1 ? `=${fr(p, q)}` : ''}`, 'Divide a term by the one before it.'), t(`$|r|=${fr(Math.abs(p), q)}<1$, so the series converges.`, 'This is the explanation the question asks for.'), m(`S_\\infty=\\dfrac{${a}}{1-${p < 0 ? `\\left(${fr(p, q)}\\right)` : fr(p, q)}}=${fr(...s)}`, `The bottom is $${fr(q - p, q)}$.`)] };
} },
{ id: 'inf-gap', section: 'infinity', name: 'How close to the sum to infinity', level: 3, make(r) {
  const R = r.pick([0.4, 0.5, 0.6, 0.7, 0.8, 0.9]), a = r.int(2, 30) * 2, I = +(a / (1 - R)).toFixed(6), pc = r.pick([80, 90, 95, 98, 99, 99.9]), gap = +(1 - pc / 100).toFixed(4); if (Math.abs(I * 100 - Math.round(I * 100)) > 1e-6) return this.make(r); const x = Math.log(gap) / Math.log(R); if (x < 3 || x % 1 < 0.02 || x % 1 > 0.98) return this.make(r); const N = Math.ceil(x); must(S(a, R, N) > pc / 100 * I && S(a, R, N - 1) < pc / 100 * I, 'share');
  return { q: `A GP has first term ${a} and common ratio ${R}. Find the least number of terms whose sum is more than ${pc}% of the sum to infinity.`, a: `${N} terms`, steps: [m(`S_\\infty=\\dfrac{${a}}{1-${R}}=${I},\\qquad S_n=${I}(1-${R}^n)`, 'The sum to infinity exists because $|r|<1$.'), m(`${I}(1-${R}^n)>${+(pc / 100).toFixed(4)}\\times${I}`, `The sum must be more than ${pc}% of $S_\\infty$.`), m(`1-${R}^n>${+(pc / 100).toFixed(4)}\\ \\Rightarrow\\ ${R}^n<${gap}`, `Divide by ${I}, then rearrange.`), m(`n>\\dfrac{\\ln${gap}}{\\ln${R}}=${cut(x)}`, `$\\ln${R}$ is negative, so the sign turns round.`), m(`n=${N}`, '$n$ is a whole number, so round up.')] };
} },
{ id: 'inf-back', section: 'infinity', name: 'Find r from the sum to infinity', level: 2, make(r) {
  const q = r.int(3, 9), p = r.nz(-q + 1, q - 1); if (gcd(p, q) > 1) return this.make(r); const k = r.int(2, 9), I = k * q, a = k * (q - p); must(near(a / (1 - p / q), I), 'S');
  return { q: `A GP has first term ${a} and sum to infinity ${I}. Find its common ratio and its second term.`, a: `$r=${fr(p, q)}$, and the second term is $${fr(...red(a * p, q))}$`, steps: [m(`\\dfrac{${a}}{1-r}=${I}`, 'Use the formula.'), m(`1-r=\\dfrac{${a}}{${I}}${gcd(a, I) > 1 ? `=${fr(q - p, q)}` : ''}`, 'Swap $1-r$ and the sum.'), m(`r=${fr(p, q)}`, 'This satisfies $|r|<1$.'), m(`ar=${fr(...red(a * p, q))}`, 'Multiply the first term by $r$.')] };
} },
{ id: 'ap-gp', section: 'mixed', name: 'Terms of an AP that form a GP', level: 3, make(r) {
  // terms 1, m, n: (a+id)^2 = a(a+jd) => i^2 d = a(j-2i)
  const i = r.int(1, 4), j = r.int(2 * i + 1, 2 * i + 7), K = j - 2 * i, g = gcd(i * i, K), a = i * i / g * r.int(1, 4), d = a * K / (i * i); must(d % 1 === 0 && (a + i * d) ** 2 === a * (a + j * d), 'gp'); const R = red(a + i * d, a);
  return { q: `An AP has first term ${a} and common difference $d$, where $d\\ne0$. Terms 1, ${i + 1} and ${j + 1} of the AP are the first three terms of a GP. Find $d$ and the common ratio of the GP.`, a: `$d=${d}$ and $r=${fr(...R)}$`, steps: [m(`${a},\\quad ${a}+${i === 1 ? '' : i}d,\\quad ${a}+${j}d`, 'Write the terms. The number of steps is one less than the position.'), m(`(${a}+${i === 1 ? '' : i}d)^2=${a}(${a}+${j}d)`, 'Equal ratios, with both sides multiplied up.'), m(`${i === 1 ? '' : i * i}d^2${sum([[1, ''], [2 * a * i - a * j, 'd']]).slice(1)}=0`, `Expand and collect. The $${a * a}$ cancels.`), m(`d=${d}`, 'Factorise. $d\\ne0$, so the other factor is 0.'), m(`r=\\dfrac{${a + i * d}}{${a}}${gcd(a + i * d, a) > 1 ? `=${fr(...R)}` : ''}`, 'Second GP term over the first.')] };
} },
{ id: 'first-below', section: 'model', name: 'The first term past a value', level: 2, make(r) {
  const a = 10 * r.int(20, 90), pc = r.pick([3, 4, 6, 7, 8, 9, 11, 12]), R = (100 - pc) / 100, T = 10 * Math.round(a * r.int(35, 70) / 1000), x = 1 + Math.log(T / a) / Math.log(R), n = Math.ceil(x), U = k => a * R ** (k - 1); if (x % 1 < 0.05 || x % 1 > 0.95) return this.make(r); must(U(n) < T && U(n - 1) > T, 'first');
  return { q: `A pump moves ${a} litres in the first hour. Each hour it moves ${pc}% less than the hour before. Which is the first hour in which it moves less than ${T} litres?`, a: `Hour ${n}`, steps: [m(`${a}\\times${R}^{n-1}<${T}`, `One hour, so use $u_n$. ${100 - pc}% is kept, so $r=${R}$.`), m(`n-1>\\dfrac{\\ln(${T}\\div${a})}{\\ln${R}}=${cut(x - 1)}`, `Divide by ${a}, then take logs. $\\ln${R}$ is negative, so the sign turns round.`), m(`n>${cut(x)}\\ \\Rightarrow\\ n=${n}`, 'Add 1, then round up.'), t(`Check: hour ${n - 1} gives ${cut(U(n - 1)).replace('\\ldots', '…')} and hour ${n} gives ${cut(U(n)).replace('\\ldots', '…')} litres.`, 'The amounts keep falling, so this is the first.')] };
} },
{ id: 'saving', section: 'model', name: 'Regular savings', level: 3, make(r) {
  const P = 50 * r.int(1, 12), pc = r.int(2, 6), R = (100 + pc) / 100, n = r.int(5, 20), a = +(P * R).toFixed(2), s = a * (R ** n - 1) / (R - 1); let A = 0; for (let i = 0; i < n; i++) A = (A + P) * R; must(near(A, s, 1e-6), 'year by year');
  return { q: `£${P} is paid into an account at the start of each year. ${pc}% interest is added at the end of each year. Find the amount in the account at the end of year ${n}.`, a: money(s), steps: [t(`The last payment earns interest once, so it becomes £${P} × ${R}. The first earns it ${n} times.`, 'Follow each payment separately.'), m(`${P}(${R})+${P}(${R})^2+\\dots+${P}(${R})^{${n}}`, `A GP with first term ${a}, ratio ${R} and ${n} terms.`), m(`S_{${n}}=\\dfrac{${a}(${R}^{${n}}-1)}{${R}-1}=${s.toFixed(2)}`, 'Use the sum formula, and give the money to the nearest penny.')] };
} },
{ id: 'game', section: 'prob', name: 'Taking turns until someone wins', level: 2, make(r) {
  const p = r.int(1, 8), q = 10 - p, w = r.pick([true, false]), [A, D] = r.pick([['Cat', 'Dev'], ['Eve', 'Finn'], ['Gita', 'Hal']]), who = w ? A : D, f = w ? p / 10 : +(p * q / 100).toFixed(2), R = +(q * q / 100).toFixed(2), s = w ? red(10, 10 + q) : red(q, 10 + q); must(near(S(f, R, 400), s[0] / s[1], 1e-9), 'limit');
  return { q: `${A} and ${D} take turns to shoot at a target. ${A} goes first. Each shot hits with probability ${p / 10}, and the shots are independent. The first to hit wins. Find the probability that ${who} wins.`, a: `$${fr(...s)}$`, steps: [m(`1-${p / 10}=${q / 10}`, 'The probability that a shot misses.'), m(w ? `${p / 10}+${q / 10}^2\\times${p / 10}+${q / 10}^4\\times${p / 10}+\\dots` : `${q / 10}\\times${p / 10}+${q / 10}^3\\times${p / 10}+${q / 10}^5\\times${p / 10}+\\dots`, w ? `${A} wins on shot 1, or on shot 3 after two misses, and so on.` : `${D} wins on shot 2 after one miss, or on shot 4 after three misses, and so on.`), m(`S_\\infty=\\dfrac{${f}}{1-${R}}=${fr(...s)}`, `A GP with $a=${f}$ and $r=${q / 10}^2=${R}$.`)] };
} },
];
