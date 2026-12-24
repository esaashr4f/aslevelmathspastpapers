// Fresh-number practice for "Proof". Every answer is computed and tested inside make().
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
const isP = v => { if (v < 2) return false; for (let i = 2; i * i <= v; i++) if (v % i === 0) return false; return true; };
const smallest = v => { for (let i = 2; i * i <= v; i++) if (v % i === 0) return i; return v; };
const PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97];

module.exports = [
{ id: 'closed-fraction', section: 'words', name: 'Show that a number is rational', level: 1, make(r) {
  const a = r.nz(-9, 9), b = r.int(2, 9), c = r.nz(-9, 9), d = r.int(2, 9), [n, q] = red(a * d + c * b, b * d); must(near(a / b + c / d, n / q), 'sum');
  if (n === 0 || gcd(a, b) > 1 || gcd(c, d) > 1) return this.make(r);
  return { q: `Show that $${fr(a, b)}+\\left(${fr(c, d)}\\right)$ is rational.`, a: `It equals $${fr(n, q)}$, an integer over a non-zero integer.`,
    steps: [m(`\\dfrac{${br(a)}\\times${d}+${br(c)}\\times${b}}{${b}\\times${d}}=${fr(n, q)}`, 'Write both over a common bottom and add.'), t(`The top and bottom are integers and the bottom is not 0, so the number is rational.`, 'This is exactly the definition of rational.')] };
} },
{ id: 'product-difference', section: 'structure', name: 'Prove that a difference of products is a multiple', level: 1, make(r) {
  const a = r.int(1, 9), b = r.int(1, 9), c = r.int(1, 9), d = r.int(1, 9), S = a + b + c + d, C = a * b - c * d, k = C ? gcd(S, C) : 0; if (k < 3 || a === b || c === d) return this.make(r);
  for (const v of [1, 4]) must((v + a) * (v + b) - (v - c) * (v - d) === k * (S / k * v + C / k), 'expand');
  const inner = sum([[S / k, 'n'], [C / k, '']]), e1 = sum([[1, 'n^2'], [a + b, 'n'], [a * b, '']]), e2 = sum([[1, 'n^2'], [-(c + d), 'n'], [c * d, '']]);
  return { q: `Prove that $(n+${a})(n+${b})-(n-${c})(n-${d})$ is a multiple of ${k} for every integer $n$.`, a: `It equals $${k}(${inner})$, and $${inner}$ is an integer, so it is a multiple of ${k}.`,
    steps: [m(`(${e1})-(${e2})`, 'Expand both products. Keep the second one in brackets.'), m(`=${sum([[S, 'n'], [C, '']])}=${k}(${inner})`, `Subtracting changes every sign in the second bracket. Collect, then take out ${k}.`), t(`$${inner}$ is an integer, so the expression is a multiple of ${k}.`, 'End with the reason.')] };
} },
{ id: 'arrow', section: 'connectives', name: 'Choose the correct symbol', level: 2, make(r) {
  const k = r.int(2, 9), ty = r.int(0, 5), R_ = '\\Rightarrow', L_ = '\\Leftarrow', B_ = '\\Leftrightarrow'; let P, Q, s, w1, w2;
  if (ty === 0) { P = `(x+1)^2=${k * k}`; Q = `x=${k - 1}`; s = L_; w1 = `Left to right fails: $x=${-k - 1}$ also gives $(${-k})^2=${k * k}$.`; w2 = `Right to left works: $(${k - 1}+1)^2=${k}^2=${k * k}$.`; must((-k - 1 + 1) ** 2 === k * k && k - 1 !== -k - 1, '0'); }
  else if (ty === 1) { P = `x=${-k}`; Q = `x^2=${k * k}`; s = R_; w1 = `Left to right works: $(${-k})^2=${k * k}$.`; w2 = `Right to left fails: $x=${k}$ has the same square.`; must((-k) ** 2 === k * k, '1'); }
  else if (ty === 2) { P = `x^3=${k ** 3}`; Q = `x=${k}`; s = B_; w1 = `Left to right works: only $${k}$ has the cube ${k ** 3}.`; w2 = `Right to left works: $${k}^3=${k ** 3}$.`; must(Math.round(Math.cbrt(k ** 3)) === k, '2'); }
  else if (ty === 3) { P = `x>${k}`; Q = `x^2>${k * k}`; s = R_; w1 = `Left to right works: a number above ${k} has a square above ${k * k}.`; w2 = `Right to left fails: $x=${-k - 1}$ has square ${(k + 1) ** 2}, but it is not above ${k}.`; must((k + 1) ** 2 > k * k, '3'); }
  else if (ty === 4) { P = `(x-${k})(x+1)=0`; Q = `x=${k}`; s = L_; w1 = 'Left to right fails: $x=-1$ also makes the product 0.'; w2 = `Right to left works: $x=${k}$ makes the first bracket 0.`; }
  else { P = `x\\text{ is a multiple of }${2 * k}`; Q = `x\\text{ is a multiple of }${k}`; s = R_; w1 = `Left to right works: $${2 * k}n=${k}\\times2n$.`; w2 = `Right to left fails: $${k}$ is a multiple of ${k} but not of ${2 * k}.`; must(k % (2 * k) !== 0, '5'); }
  return { q: `$x$ is a real number. Which symbol, $${R_}$, $${L_}$ or $${B_}$, goes between $${P}$ and $${Q}$?`, a: `$${s}$`, steps: [t(w1, 'Suppose that the left statement is true, and ask whether the right one must be.'), t(w2, 'Now start from the right statement.'), m(`${P}\\ ${s}\\ ${Q}`, 'Keep the arrows that worked.')] };
} },
{ id: 'identity', section: 'identities', name: 'Prove an algebraic identity', level: 2, make(r) {
  const a = r.int(2, 7), b = r.int(1, 7); const s = a * a + b * b; if (a === b) return this.make(r);
  for (const [x, y] of [[2, 3], [-1, 4]]) must((a * x + b * y) ** 2 + (b * x - a * y) ** 2 === s * (x * x + y * y), 'identity');
  const A = `(${sum([[a, 'x'], [b, 'y']])})^2`, Bq = `(${sum([[b, 'x'], [-a, 'y']])})^2`;
  return { q: `Prove that $${A}+${Bq}\\equiv${s}(x^2+y^2)$.`, a: `The left side simplifies to $${s}x^2+${s}y^2=${s}(x^2+y^2)$.`,
    steps: [m(`${A}=${sum([[a * a, 'x^2'], [2 * a * b, 'xy'], [b * b, 'y^2']])}`, 'Start with the left side only. Expand the first square.'), m(`${Bq}=${sum([[b * b, 'x^2'], [-2 * a * b, 'xy'], [a * a, 'y^2']])}`, 'Expand the second square.'), m(`\\text{sum}=${s}x^2+${s}y^2=${s}(x^2+y^2)`, 'The $xy$ terms cancel. This is the right side, so the identity is proved.')] };
} },
{ id: 'consecutive', section: 'whole-numbers', name: 'Prove a fact about consecutive multiples', level: 2, make(r) {
  const k = r.int(3, 9), c = r.int(3, 6), T = c * (c - 1) / 2, g = c * k, over = T * k; const F0 = gcd(g, over), i1 = g / F0, i2 = over / F0; if (F0 <= k || (k === 4 && c === 4)) return this.make(r);
  for (const n of [1, 5]) { let s = 0; for (let i = 0; i < c; i++) s += k * (n + i); must(s === g * n + over && s % F0 === 0, 'sum'); }
  const terms = [...Array(c).keys()].map(i => sum([[k, 'n'], [k * i, '']])), nm = ['', '', '', 'three', 'four', 'five', 'six'][c];
  return { q: `Prove that the sum of any ${nm} consecutive multiples of ${k} is a multiple of ${F0}.`, a: `The sum is $${g}n+${over}=${F0}(${sum([[i1, 'n'], [i2, '']])})$.`,
    steps: [m(terms.join(',\\ '), `Write them with $n$ an integer. Multiples of ${k} go up in ${k}s.`), m(`\\text{sum}=${g}n+${over}`, 'Add the $n$ terms, then the numbers.'), m(`=${F0}(${sum([[i1, 'n'], [i2, '']])})`, `Take out ${F0}.`), t(`$${sum([[i1, 'n'], [i2, '']])}$ is an integer, so the sum is a multiple of ${F0}.`, 'Say why the bracket finishes the proof.')] };
} },
{ id: 'any-two', section: 'whole-numbers', name: 'Prove a fact about any two numbers of one type', level: 3, make(r) {
  const k = r.int(3, 8), p = r.int(1, k - 1), q = r.int(1, k - 1), R0 = p * q % k, extra = (p * q - R0) / k; if (!R0) return this.make(r);
  for (const [a, b] of [[2, 5], [1, 7]]) must(((k * a + p) * (k * b + q)) % k === R0, 'product');
  const inner = sum([[k, 'mn'], [q, 'm'], [p, 'n'], [extra, '']]);
  return { q: `One integer is ${p} more than a multiple of ${k}. Another is ${q} more than a multiple of ${k}. Prove that their product is never a multiple of ${k}.`, a: `The product is $${k}(${inner})+${R0}$, which leaves remainder ${R0}.`,
    steps: [m(`(${k}m+${p})(${k}n+${q})`, '$m$ and $n$ are integers. The two numbers are not connected, so use two letters.'), m(`=${sum([[k * k, 'mn'], [k * q, 'm'], [k * p, 'n'], [p * q, '']])}`, 'Expand all four products.'), m(`=${k}(${inner})+${R0}`, `Split off as many ${k}s as possible.`), t(`The bracket is an integer, so the product is always ${R0} more than a multiple of ${k}. So it is never a multiple of ${k}.`, 'Explain what the number left over means.')] };
} },
{ id: 'parity', section: 'cases', name: 'Prove odd or even by cases', level: 2, make(r) {
  const a = 2 * r.int(0, 4) + 1, b = r.int(1, 12), odd = b % 2 === 1, h = v => Math.floor(v / 2), word = odd ? 'odd' : 'even', tail = odd ? '+1' : '';
  for (let v = -6; v < 7; v++) must(Math.abs(v * v + a * v + b) % 2 === (odd ? 1 : 0), 'parity');
  const c1 = sum([[2, 'k^2'], [a, 'k'], [h(b), '']]), s2 = 1 + a + b, c2 = sum([[2, 'k^2'], [2 + a, 'k'], [h(s2), '']]), E = sum([[1, 'n^2'], [a, 'n'], [b, '']]);
  must(2 * (2 * 9 + (2 + a) * 3 + h(s2)) + (odd ? 1 : 0) === 49 + 7 * a + b, 'case 2');
  return { q: `Prove that $${E}$ is ${word} for every integer $n$.`, a: `$n=2k$ gives $2(${c1})${tail}$, and $n=2k+1$ gives $2(${c2})${tail}$. Both are ${word}.`,
    steps: [t('Every integer is $2k$ (even) or $2k+1$ (odd), where $k$ is an integer.', 'These two cases cover everything.'), m(`n=2k:\\quad ${sum([[4, 'k^2'], [2 * a, 'k'], [b, '']])}=2(${c1})${tail}`, 'Substitute, then take out a 2.'), m(`n=2k+1:\\quad ${sum([[4, 'k^2'], [4 + 2 * a, 'k'], [s2, '']])}=2(${c2})${tail}`, `$(2k+1)^2=4k^2+4k+1$. The numbers add to ${s2}.`), t(`Each bracket is an integer, so both results are ${word}. The statement is true for every integer.`, odd ? 'One more than an even number is odd.' : 'Two times an integer is even.')] };
} },
{ id: 'mod3', section: 'cases', name: 'Use remainders to prove “never a multiple of 3”', level: 3, make(r) {
  const c = r.pick([1, 4, 7, 10, 13]), a = 3 * r.int(0, 3), R0 = [0, 1, 2].map(i => (i * i + a * i + c) % 3); must(R0.every(v => v > 0), 'never 0'); for (let v = -9; v < 9; v++) must((v * v + a * v + c) % 3 !== 0, 'check');
  const E = sum([[1, 'n^2'], [a, 'n'], [c, '']]); const line = i => { const N = i * i + a * i + c, rr = N % 3; return m(`n=3k${i ? '+' + i : ''}:\\quad ${sum([[9, 'k^2'], [6 * i + 3 * a, 'k'], [N, '']])}=3(${sum([[3, 'k^2'], [2 * i + a, 'k'], [(N - rr) / 3, '']])})+${rr}`, `Remainder ${rr}.`); };
  return { q: `Prove that $${E}$ is never a multiple of 3, where $n$ is an integer.`, a: `The remainders on division by 3 are ${R0.join(', ')} in the three cases, never 0.`,
    steps: [t('Every integer is $3k$, $3k+1$ or $3k+2$, where $k$ is an integer.', 'Split by the remainder on division by 3, because the claim is about 3.'), line(0), line(1), line(2), t('The remainder is never 0, so the expression is never a multiple of 3.', 'One sentence that covers all three cases.')] };
} },
{ id: 'find-counter', section: 'counterexample', name: 'Find a counter-example to a claim about primes', level: 1, make(r) {
  const a = r.pick([2, 4, 6, 8, 10, 12]), c = r.pick([1, 3, 5, 7, 9, 11]), f = v => a * v + c; let p = PR.find(v => !isP(f(v)) && f(v) > 1); must(p && isP(p) && !isP(f(p)), 'counter'); const s = smallest(f(p)); if (p === 2 && c === 1 && a === 4) must(f(2) === 9, 'nine');
  return { q: `Disprove the statement: if $p$ is prime, then $${a}p+${c}$ is prime.`, a: `For example, $p=${p}$ gives $${f(p)}=${s}\\times${f(p) / s}$, which is not prime.`,
    steps: [t(p === 2 ? 'Test the primes in order, starting with 2.' : `Test the primes $2,3,5,\\dots$ in order. The first one that fails is $p=${p}$.`, 'The value must be prime, or the “if” part is false.'), m(`${a}\\times${p}+${c}=${f(p)}=${s}\\times${f(p) / s}`, 'Factorise the result to show that it is not prime.'), t(`${p} is prime but ${f(p)} is not, so the statement is false.`, 'Say what the numbers show.')] };
} },
{ id: 'not-prime', section: 'factors', name: 'Prove that an expression is never prime', level: 2, make(r) {
  const b = r.pick([3, 4, 5, 6, 7]), c = r.int(1, 6); let n0 = 1; while (b ** n0 - c <= 1) n0++; must(b ** n0 - c > 1, 'above 1');
  const N = (b * b) ** n0 - c * c; must(N === (b ** n0 - c) * (b ** n0 + c) && !isP(N), 'factors');
  return { q: `Prove that $${b * b}^n-${c * c}$ is not prime for any integer $n\\ge${n0}$.`, a: `It equals $(${b}^n-${c})(${b}^n+${c})$, and both factors are greater than 1.`,
    steps: [m(`${b * b}^n-${c * c}=(${b}^n)^2${c === 1 ? '-1^2' : `-${c}^2`}`, `$${b * b}^n=(${b}^2)^n=(${b}^n)^2$.`), m(`=(${b}^n-${c})(${b}^n+${c})`, 'Difference of two squares.'), m(`n\\ge${n0}\\ \\Rightarrow\\ ${b}^n-${c}\\ge${b ** n0 - c}\\ \\text{ and }\\ ${b}^n+${c}\\ge${b ** n0 + c}`, 'Use the condition on $n$ to show that neither factor is 1.'), t('It is a product of two integers that are both greater than 1, so it is not prime.', 'Both facts are needed.')] };
} },
{ id: 'prime-squares', section: 'factors', name: 'Write a prime as a difference of two squares', level: 2, make(r) {
  const p = r.pick(PR.slice(3)), M = (p + 1) / 2, n = (p - 1) / 2; must(M * M - n * n === p, 'difference');
  return { q: `$m$ and $n$ are positive integers with $m^2-n^2=${p}$. ${p} is prime. Find $m$ and $n$.`, a: `$m=${M}$, $n=${n}$`,
    steps: [m(`(m-n)(m+n)=${p}`, 'Difference of two squares.'), m(`m-n=1,\\quad m+n=${p}`, `The only positive factors of ${p} are 1 and ${p}, and $m+n$ is the larger.`), m(`2m=${p + 1}\\ \\Rightarrow\\ m=${M},\\ n=${n}`, 'Add the two equations.')] };
} },
{ id: 'integer-values', section: 'factors', name: 'Find when a fraction is a positive integer', level: 3, make(r) {
  const A = r.pick([12, 18, 20, 24, 30, 36, 40, 42]), c = r.int(1, 5), val = n => (A / n - c) / 2, ds = []; for (let d = 1; d <= A; d++) if (A % d === 0) ds.push(d);
  const pq = c % 2 ? 'odd' : 'even', good = ds.filter(n => (A / n - c) % 2 === 0), ans = good.filter(n => val(n) > 0); if (!ans.length || good.length === ans.length) return this.make(r);
  for (let n = 1; n <= A; n++) must((Number.isInteger(val(n)) && val(n) > 0) === ans.includes(n), 'list');
  return { q: `For which positive integers $n$ is $\\dfrac12\\left(\\dfrac{${A}}{n}-${c}\\right)$ a positive integer?`, a: `$n=${ans.join(',\\ ')}$`,
    steps: [t(`$\\dfrac{${A}}{n}-${c}$ must be an even integer, so $\\dfrac{${A}}{n}$ must be an ${pq} integer.`, `Half of a number is whole only when the number is even. ${c} is ${pq}.`), m(`\\tfrac{${A}}{n}=${good.map(n => A / n).join(',\\ ')}\\ \\Rightarrow\\ n=${good.join(',\\ ')}`, `Take the ${pq} factors of ${A}.`), m(`\\text{values: }${good.map(val).join(',\\ ')}`, 'Substitute each one.'), m(`n=${ans.join(',\\ ')}`, 'Reject any value that is 0 or negative, because it is not positive.')] };
} },
{ id: 'inside', section: 'pictures', name: 'Trap π between two areas', level: 2, make(r) {
  const k = r.int(2, 9), I = r.pick([['A square', 2, '2', 4], ['A regular octagon', 2 * Math.SQRT2, '2\\sqrt2', 8], ['A regular 12-sided polygon', 3, '3', 12]]), O = r.pick([['square', 4, '4', 4], ['regular hexagon', 2 * Math.sqrt(3), '2\\sqrt3', 6]]);
  must(near(I[3] / 2 * Math.sin(2 * Math.PI / I[3]), I[1]) && near(O[3] * Math.tan(Math.PI / O[3]), O[1]) && I[1] < Math.PI && Math.PI < O[1], 'areas');
  const c = P => `${Number(P[2][0]) * k * k}${P[2].slice(1)}r^2`;
  return { q: `A circle has radius $${k}r$. ${I[0]} of area $${c(I)}$ fits inside it, with its corners on the circle. The circle fits inside a ${O[0]} of area $${c(O)}$, whose sides touch the circle. Prove that $${I[2]}<\\pi<${O[2]}$.`, a: `$${c(I)}<${k * k}\\pi r^2<${c(O)}$. Dividing by $${k * k}r^2$ gives the result.`,
    steps: [m(`\\text{area of circle}=\\pi(${k}r)^2=${k * k}\\pi r^2`, 'Square the number as well as the $r$.'), m(`${c(I)}<${k * k}\\pi r^2<${c(O)}`, 'A shape that fits inside another has a smaller area.'), m(`${I[2]}<\\pi<${O[2]}`, `Divide every part by $${k * k}r^2$. It is positive, so the signs keep their direction.`)] };
} },
{ id: 'no-greatest', section: 'contradiction', name: 'Prove that there is no greatest number of a type', level: 2, make(r) {
  let k, e; do { k = r.int(3, 12); e = r.int(0, k - 1); } while (k === 5 && e === 0); const ty = e ? `integer that is ${e} more than a multiple of ${k}` : `multiple of ${k}`, N = sum([[k, 'm'], [e, '']]); must((k * 4 + e + k) === k * 5 + e, 'next');
  return { q: `Prove by contradiction that there is no greatest ${ty}.`, a: `If $N=${N}$ were the greatest, $N+${k}=${k}(m+1)${e ? '+' + e : ''}$ would be a greater one.`,
    steps: [t(`Assume that there is a greatest ${ty}. Call it $N=${N}$, where $m$ is an integer.`, 'Assume the exact opposite, and write it in algebra.'), m(`N+${k}=${sum([[k, 'm'], [e, '']])}+${k}=${k}(m+1)${e ? '+' + e : ''}`, `Add ${k} to reach the next one.`), t(`$m+1$ is an integer, so $N+${k}$ is also ${e ? 'an' : 'a'} ${ty}, and $N+${k}>N$.`, 'It is the right type, and it is greater.'), t(`This contradicts the assumption that $N$ is the greatest. So there is no greatest ${ty}.`, 'Name the contradiction and conclude.')] };
} },
{ id: 'no-integers', section: 'contradiction', name: 'Prove that no integers fit an equation', level: 2, make(r) {
  const g = r.int(2, 9), p = r.int(1, 7); let q; do q = r.int(1, 7); while (gcd(p, q) > 1 || p === q); let c; do c = r.int(1, 40); while (c % g === 0); must((g * p * 3 - g * q * 5) % g === 0 && c % g !== 0, 'factor');
  return { q: `Prove that there are no integers $a$ and $b$ with $${g * p}a-${g * q}b=${c}$.`, a: `The left side is a multiple of ${g} and ${c} is not.`,
    steps: [t(`Assume that there are integers $a$ and $b$ with $${g * p}a-${g * q}b=${c}$.`, 'Assume the opposite.'), m(`${g}(${sum([[p, 'a'], [-q, 'b']])})=${c}`, `Take out the common factor ${g}.`), t(`$${sum([[p, 'a'], [-q, 'b']])}$ is an integer, so the left side is a multiple of ${g}. But ${c} is not a multiple of ${g}. This is a contradiction, so no such integers exist.`, 'Say why it is impossible, then conclude.')] };
} },
{ id: 'root-prime', section: 'irrational', name: 'Fill in the proof that √p is irrational', level: 3, make(r) {
  const p = r.pick([3, 5, 7, 11, 13, 17, 19, 23, 29, 31]); must(isP(p) && !Number.isInteger(Math.sqrt(p)), 'prime');
  return { q: `Prove that $\\sqrt{${p}}$ is irrational.`, a: `Assume $\\sqrt{${p}}=\\dfrac ab$ in lowest terms. Then $a$ and $b$ are both multiples of ${p}, a contradiction.`,
    steps: [t(`Assume that $\\sqrt{${p}}=\\dfrac ab$, where $a$ and $b$ are positive integers with no common factor other than 1.`, 'Both conditions are needed.'), m(`a^2=${p}b^2`, 'Square, then multiply by $b^2$.'), t(`$a^2$ is a multiple of ${p}. ${p} is prime, so $a$ is a multiple of ${p}. Write $a=${p}k$.`, 'A prime factor of $a\\times a$ must be a factor of $a$.'), m(`${p * p}k^2=${p}b^2\\ \\Rightarrow\\ b^2=${p}k^2`, `Square the whole of $${p}k$, then divide by ${p}.`), t(`So $b$ is a multiple of ${p} too. Then $a$ and $b$ share the factor ${p}, which contradicts the assumption. So $\\sqrt{${p}}$ is irrational.`, 'Common factor, contradiction, conclusion.')] };
} },
{ id: 'shift-irrational', section: 'irrational', name: 'Prove that a surd expression is irrational', level: 2, make(r) {
  const s = r.pick([2, 3, 5, 6, 7]), p = r.nz(-9, 9), q = r.int(2, 9); must(near((p + q * Math.sqrt(s) - p) / q, Math.sqrt(s)), 'rearrange');
  const ex = `${p}+${q}\\sqrt${s}`, top = sum([[1, 'a'], [-p, 'b']]);
  return { q: `Given that $\\sqrt${s}$ is irrational, prove that $${ex}$ is irrational.`, a: `If it were $\\dfrac ab$, then $\\sqrt${s}=\\dfrac{${top}}{${q}b}$ would be rational.`,
    steps: [t(`Assume that $${ex}=\\dfrac ab$, where $a$ and $b$ are integers and $b\\ne0$.`, 'Assume that it is rational.'), m(`${q}\\sqrt${s}=\\dfrac{${top}}{b}`, `${p > 0 ? 'Subtract' : 'Add'} ${Math.abs(p)}, over the bottom $b$.`), m(`\\sqrt${s}=\\dfrac{${top}}{${q}b}`, `Divide by ${q}.`), t(`This is an integer over a non-zero integer, so $\\sqrt${s}$ is rational. That contradicts the given fact, so $${ex}$ is irrational.`, 'Quote the fact that is contradicted.')] };
} },
{ id: 'euclid', section: 'primes', name: 'Use Euclid’s step on a short list of primes', level: 2, make(r) {
  const L = []; L.push(2); const c = r.int(3, 4); while (L.length < c) { const p = r.pick(PR.slice(1, 8)); if (!L.includes(p)) L.push(p); } L.sort((x, y) => x - y); const N = L.reduce((x, y) => x * y, 1) + 1, s = smallest(N); must(L.every(p => N % p === 1) && !L.includes(s) && isP(s), 'new prime');
  return { q: `Someone says that $${L.join(',\\ ')}$ are all the primes. Use Euclid’s method to find a prime that is missing.`, a: `$${L.join('\\times')}+1=${N}$, which ${s === N ? 'is itself prime' : `has the prime factor ${s}`}. So ${s} is missing.`,
    steps: [m(`N=${L.join('\\times')}+1=${N}`, 'Multiply the primes on the list and add 1.'), t(`Dividing $N$ by any prime on the list leaves remainder 1, so none of them is a factor.`, 'The product is a multiple of each, with 1 left over.'), s === N ? t(`${N} is prime, and it is not on the list.`, 'This time $N$ is prime. It does not have to be.') : m(`${N}=${s}\\times${N / s}`, `$N$ is not prime, but its prime factor ${s} is not on the list.`)] };
} },
{ id: 'root-check', section: 'errors', name: 'Solve by squaring and reject the false root', level: 3, make(r) {
  const p = r.int(2, 8); let q; do q = r.int(1, 6); while (q === p); const b = p - q, c = p * q; // x^2 - bx - c = 0, roots p and -q ; sqrt(bx+c)=x
  must(b * p + c === p * p && -b * q + c === q * q, 'roots');
  return { q: `Solve $\\sqrt{${b > 0 ? sum([[b, 'x'], [c, '']]) : sum([[c, ''], [b, 'x']])}}=x$. Say why one value you find is not a solution.`, a: `$x=${p}$. The value $${-q}$ is rejected, because a square root is not negative.`,
    steps: [m(`${sum([[1, 'x^2'], [-b, 'x'], [-c, '']])}=0`, 'Square both sides and bring everything to one side. This step is $\\Rightarrow$ only.'), m(`(x-${p})(x+${q})=0\\ \\Rightarrow\\ x=${p}\\text{ or }x=${-q}`, 'Factorise.'), m(`x=${p}:\\ \\sqrt{${p * p}}=${p}\\qquad x=${-q}:\\ \\sqrt{${q * q}}=${q}\\ne${-q}`, 'Test both in the original equation.')] };
} },
];
