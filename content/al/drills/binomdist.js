// ---- number helpers ----
const choose = (n, k) => { let c = 1; for (let i = 1; i <= k; i++) c = c * (n - k + i) / i; return Math.round(c); };
const pmf = (k, n, p) => {
  if (k < 0 || k > n) return 0;
  let L = 0;
  for (let i = 1; i <= k; i++) L += Math.log((n - k + i) / i);
  return Math.exp(L + k * Math.log(p) + (n - k) * Math.log(1 - p));
};
const cdf = (k, n, p) => { let s = 0; for (let i = 0; i <= k; i++) s += pmf(i, n, p); return s; };
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const frac = (a, b) => { const g = gcd(a, b); a /= g; b /= g; return b === 1 ? String(a) : `\\frac{${a}}{${b}}`; };
const s3 = x => { must(x > 0.00001 && x < 1, 'probability out of range'); return x.toPrecision(3); };
const d5 = x => x.toFixed(5);
const num = x => String(+x.toFixed(6));
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
const near = (a, b) => Math.abs(a - b) < 1e-9;
const again = (r, tryOne) => { for (let i = 0; i < 800; i++) { const o = tryOne(); if (o) return o; } throw Error('no numbers found'); };
const kTimes = c => c === 1 ? 'k' : `${c}k`;
const dist = (n, p) => `X\\sim\\mathrm{B}(${n},\\ ${num(p)})`;
// probabilities in tenths on the values 1 to 4, used by the drills on several values
const TABLES = [[4, 3, 2, 1], [1, 2, 3, 4], [5, 2, 2, 1], [3, 3, 2, 2], [2, 4, 3, 1], [5, 3, 1, 1], [1, 5, 2, 2], [2, 2, 5, 1], [3, 1, 4, 2]];
const tableText = w => `$X$ takes the values 1, 2, 3 and 4 with probabilities $${w.map(v => num(v / 10)).join(',\\ ')}$ in that order.`;
// every ordered list of m values from 1 to 4
const lists = m => m === 0 ? [[]] : lists(m - 1).flatMap(l => [1, 2, 3, 4].map(v => [...l, v]));
const weight = (w, l) => l.reduce((a, v) => a * w[v - 1], 1);
const total = l => l.reduce((a, b) => a + b, 0);
const show = l => `(${l.join(',')})`;
const prodTex = (w, l) => l.map(v => num(w[v - 1] / 10)).join('\\times');

module.exports = [
  {
    id: 'bd-constant', section: 'distribution', name: 'Find the constant in a distribution', level: 1,
    make(r) {
      const n = r.int(3, 5), xs = Array.from({ length: n }, (_, i) => i + 1), type = r.pick(['plus', 'minus', 'square', 'over']);
      const b = r.int(1, 6), top = n + r.int(1, 4);
      if (type === 'over') {
        const L = { 3: 6, 4: 12, 5: 60 }[n], c = r.int(1, 4), parts = xs.map(x => L / x), S = total(parts);
        const kn = L, kd = S * c;
        must(near(xs.reduce((a, x) => a + c * kn / kd / x, 0), 1));
        const cd = c === 1 ? 'k' : `${c}k`;
        return {
          q: `$\\mathrm{P}(X=x)=\\dfrac{${cd}}{x}$ for $x=${xs.join(',')}$. Find $k$.`,
          a: `$k=${frac(kn, kd)}$`,
          steps: [
            M(xs.map(x => x === 1 ? cd : `\\frac{${cd}}{${x}}`).join('+') + '=1', 'Put in each value of x. The probabilities add to 1.'),
            M(`\\frac{${parts.join('+')}}{${L}}\\times ${cd}=1`, `Write every fraction over ${L}.`),
            M(`\\frac{${S * c}k}{${L}}=1`, 'Add the numbers on top.'),
            M(`k=${frac(kn, kd)}`, 'Multiply by the bottom, then divide by the number with k.')
          ]
        };
      }
      const f = { plus: x => x + b, minus: x => top - x, square: x => x * x + b }[type], tex = { plus: `k(x+${b})`, minus: `k(${top}-x)`, square: `k(x^2+${b})` }[type];
      const v = xs.map(f), S = total(v);
      must(near(v.reduce((a, c) => a + c / S, 0), 1) && v.every(c => c > 0));
      const x = r.pick(xs);
      return {
        q: `$\\mathrm{P}(X=x)=${tex}$ for $x=${xs.join(',')}$. Find $k$ and $\\mathrm{P}(X=${x})$.`,
        a: `$k=\\frac1{${S}}$, $\\mathrm{P}(X=${x})=${frac(f(x), S)}$`,
        steps: [
          M(`${v.map(kTimes).join('+')}=1`, 'Put in each value of x. The probabilities add to 1.'),
          M(`${S}k=1`, 'Collect the terms.'),
          M(`k=\\frac1{${S}}`, `Divide both sides by ${S}.`),
          M(`\\mathrm{P}(X=${x})=${f(x) === 1 ? '' : `${f(x)}\\times\\frac1{${S}}=`}${frac(f(x), S)}`, `Put x = ${x} into the formula, with this k.`)
        ]
      };
    }
  },
  {
    id: 'bd-quadratic', section: 'distribution', name: 'Find an unknown probability from a quadratic', level: 2,
    make(r) {
      // a p^2 + b p + c/d = 1 with root p = 1/m
      const o = again(r, () => {
        const m = r.int(2, 6), a = r.int(1, 4), b = r.int(1, 3), rest = m * m - a - b * m;
        if (rest <= 0) return null;
        return { m, a, b, rest };
      });
      const { m, a, b, rest } = o, d = m * m;
      // multiplied by m^2: a m^2 p^2 + b m^2 p - (m^2 - rest) = 0 = (m p - 1)(a m p + (a + b m))
      const A = a * d, B = b * d, C = d - rest, g = gcd(gcd(A, B), C), other = -(a + b * m) / (a * m);
      const sq = a === 1 ? 'p^2' : `${a}p^2`, li = b === 1 ? 'p' : `${b}p`, co = v => v === 1 ? '' : v;
      must(near(a / d + b / m + rest / d, 1) && near(a * other * other + b * other + rest / d, 1) && other < 0);
      return {
        q: `$X$ takes the values 0, 1 and 2 with probabilities $${sq}$, $${li}$ and $${frac(rest, d)}$. Find $p$.`,
        a: `$p=\\frac1{${m}}$`,
        steps: [
          M(`${sq}+${li}+${frac(rest, d)}=1`, 'The probabilities add to 1.'),
          M(`${co(A / g)}p^2+${co(B / g)}p-${C / g}=0`, 'Clear the fraction, then make one side 0.'),
          M(`p=\\frac1{${m}}\\quad\\text{or}\\quad p=-${frac(a + b * m, a * m)}`, 'Factorise, or use the quadratic formula.'),
          T(`$p$ is a probability, so it cannot be negative. So $p=\\frac1{${m}}$.`, 'Give the reason for rejecting the other root.')
        ]
      };
    }
  },
  {
    id: 'bd-rule', section: 'rule', name: 'Use a rule that links each probability to the last', level: 2,
    make(r) {
      const n = r.int(3, 5), up = r.pick([true, false]), m = r.int(2, 4), pw = Array.from({ length: n }, (_, i) => m ** i), S = total(pw);
      const v = up ? pw : [...pw].reverse(), x = r.int(2, n), word = { 2: up ? 'twice' : 'half', 3: up ? 'three times' : 'one third of', 4: up ? 'four times' : 'one quarter of' }[m];
      must(v.every((c, i) => !i || near(c / v[i - 1], up ? m : 1 / m)));
      const D = m ** (n - 1), term = i => i === 0 ? 'a' : up ? `${pw[i]}a` : `\\frac{a}{${pw[i]}}`;
      const steps = [
        M(Array.from({ length: n }, (_, i) => term(i)).join('+') + '=1', `Call the first probability a. Each one is ${word} the one before, and they add to 1.`)
      ];
      if (up) steps.push(M(`${S}a=1`, 'Collect the terms.')); else steps.push(M(`\\frac{${v.join('+')}}{${D}}\\,a=1`, `Write every fraction over ${D}.`));
      steps.push(M(`a=${frac(v[0], S)}`, up ? `Divide both sides by ${S}.` : `The top adds to ${S}. Multiply by ${D} and divide by ${S}.`));
      steps.push(M(`\\mathrm{P}(X=${x})=${frac(v[x - 1], S)}`, `Apply the rule ${x - 1 === 1 ? 'once' : `${x - 1} times`} to get from the first probability to this one.`));
      return { q: `$X$ takes the values $${Array.from({ length: n }, (_, i) => i + 1).join(',')}$. Each probability is ${word} the one before. Find $\\mathrm{P}(X=1)$ and $\\mathrm{P}(X=${x})$.`, a: `$\\mathrm{P}(X=1)=${frac(v[0], S)}$, $\\mathrm{P}(X=${x})=${frac(v[x - 1], S)}$`, steps };
    }
  },
  {
    id: 'bd-endless', section: 'rule', name: 'Find the first probability in an endless distribution', level: 2,
    make(r) {
      const o = again(r, () => { const b = r.int(2, 9), a = r.int(1, b - 1); return gcd(a, b) === 1 ? { a, b } : null; }), { a, b } = o, k = r.int(2, 3);
      const first = (b - a) / b, num2 = (b - a) * a ** (k - 1), den2 = b ** k;
      must(near(first / (1 - a / b), 1) && near(first * (a / b) ** (k - 1), num2 / den2));
      return {
        q: `$Y$ can be any positive integer. Each probability is $${frac(a, b)}$ of the one before. Find $\\mathrm{P}(Y=1)$ and $\\mathrm{P}(Y=${k})$.`,
        a: `$\\mathrm{P}(Y=1)=${frac(b - a, b)}$, $\\mathrm{P}(Y=${k})=${frac(num2, den2)}$`,
        steps: [
          M(`\\frac{p}{1-${frac(a, b)}}=1`, 'The probabilities are a geometric series with first term p. The sum to infinity must be 1.'),
          M(`p=1-${frac(a, b)}=${frac(b - a, b)}`, 'Multiply both sides by the bottom.'),
          M(`\\mathrm{P}(Y=${k})=${frac(b - a, b)}\\times${k === 2 ? frac(a, b) : `\\left(${frac(a, b)}\\right)^{${k - 1}}`}=${frac(num2, den2)}`, `Multiply by the ratio ${k === 2 ? 'once' : 'twice'}.`)
        ]
      };
    }
  },
  {
    id: 'bd-given', section: 'values', name: 'Find a conditional probability from a formula', level: 3,
    make(r) {
      const m = r.int(2, 4), t = r.int(4, 7), n = m * t + r.int(0, m - 1), c = r.int(1, 5), j = r.int(2, t - 2), lim = m * j + r.int(0, m - 1);
      const D = n * (n + 1) / 2 + c * n, top = m * j * (j + 1) / 2 + c * j, bot = m * t * (t + 1) / 2 + c * t;
      let A = 0, B = 0, all = 0; for (let x = 1; x <= n; x++) { all += x + c; if (x % m === 0) { B += x + c; if (x <= lim) A += x + c; } }
      must(all === D && A === top && B === bot);
      const w = m === 2 ? 'even' : `a multiple of ${m}`, list = Array.from({ length: j }, (_, i) => m * (i + 1));
      return {
        q: `$\\mathrm{P}(X=x)=\\dfrac{x+${c}}{${D}}$ for $x=1,2,\\dots,${n}$. Find $\\mathrm{P}(X\\le ${lim}\\mid X\\text{ is ${w}})$.`,
        a: `$${frac(top, bot)}=${s3(top / bot)}$`,
        steps: [
          T(`Both conditions together: $X=${list.join(',\\ ')}$.`, 'The top of the fraction is the probability that both are true.'),
          M(`\\text{top}=\\frac{${list.map(x => x + c).join('+')}}{${D}}=\\frac{${top}}{${D}}`, 'Put each of these values into the formula and add.'),
          M(`\\text{bottom}=\\frac{(${m}+${2 * m}+\\dots+${m * t})+${t}\\times${c}}{${D}}`, `The condition alone. There are ${t} values, and each adds an extra ${c}.`),
          M(`=\\frac{\\frac{${t}}{2}(${m}+${m * t})+${t * c}}{${D}}=\\frac{${bot}}{${D}}`, 'Add the arithmetic series: half the number of terms, times first plus last.'),
          M(`\\frac{${top}}{${D}}\\div\\frac{${bot}}{${D}}=${frac(top, bot)}`, `Divide. The ${D}s cancel.`)
        ]
      };
    }
  },
  {
    id: 'bd-pair', section: 'pairs', name: 'Find a probability about two independent values', level: 2,
    make(r) {
      const w = r.pick(TABLES), kind = r.pick(['sum', 'equal', 'bigger', 'double']), s = r.int(3, 7), all = lists(2);
      const test = { sum: l => total(l) === s, equal: l => l[0] === l[1], bigger: l => l[0] > l[1], double: l => l[1] === 2 * l[0] }[kind];
      const hit = all.filter(test), P = hit.reduce((a, l) => a + weight(w, l), 0) / 100;
      must(P > 0 && P < 1);
      const say = { sum: `their total is ${s}`, equal: 'they are equal', bigger: 'the first is greater than the second', double: 'the second is exactly twice the first' }[kind];
      const why = { sum: 'Go through the first value in order. Include both orders of each pair.', equal: 'Each of these can happen in only one way.', bigger: 'Greater than does not include equal.', double: 'Here the order is fixed by the question.' }[kind];
      const steps = [T(`The pairs are $${hit.map(show).join(',\\ ')}$.`, why)];
      if (kind === 'bigger') {
        const eq = w.reduce((a, v) => a + v * v, 0) / 100; must(near((1 - eq) / 2, P));
        steps.push(M(hit.map(l => prodTex(w, l)).join('+'), 'Independent values, so multiply within each pair. Then add.'), M(`=${num(P)}`, `Check by symmetry: the probability that they are equal is ${num(eq)}, and half of the rest is ${num(P)}.`));
      } else steps.push(M(hit.map(l => prodTex(w, l)).join('+'), 'Independent values, so multiply within each pair. Then add.'), M(`=${num(P)}`, 'Work out the total.'));
      return { q: `${tableText(w)} Two independent values of $X$ are taken. Find the probability that ${say}.`, a: `$${num(P)}$`, steps };
    }
  },
  {
    id: 'bd-pair-given', section: 'pairs', name: 'Find a probability given the total of two values', level: 3,
    make(r) {
      const o = again(r, () => {
        const w = r.pick(TABLES), s = r.int(4, 6), v = r.int(1, 4), B = lists(2).filter(l => total(l) === s), A = B.filter(l => l.includes(v));
        return A.length && A.length < B.length ? { w, s, v, A, B } : null;
      });
      const { w, s, v, A, B } = o, a = A.reduce((t, l) => t + weight(w, l), 0), b = B.reduce((t, l) => t + weight(w, l), 0);
      must(a < b);
      return {
        q: `${tableText(w)} Two independent values of $X$ have a total of ${s}. Find the probability that at least one of them is ${v}.`,
        a: `$${frac(a, b)}=${s3(a / b)}$`,
        steps: [
          M(`\\mathrm{P}(\\text{total }${s})=${B.map(l => prodTex(w, l)).join('+')}=${num(b / 100)}`, `The condition goes underneath. The pairs are ${B.map(show).join(', ')}.`),
          M(`${A.map(l => prodTex(w, l)).join('+')}=${num(a / 100)}`, `The top: total ${s} and at least one ${v}. ${A.length === 1 ? 'The only pair is' : 'The pairs are'} ${A.map(show).join(', ')}.`),
          M(`\\frac{${num(a / 100)}}{${num(b / 100)}}=${frac(a, b)}`, 'Divide top by bottom.')
        ]
      };
    }
  },
  {
    id: 'bd-several', section: 'several', name: 'Find a probability about the total of several values', level: 3,
    make(r) {
      const w = r.pick(TABLES), m = r.int(3, 5), s = m + 2, all = lists(m).filter(l => total(l) === s), P = all.reduce((a, l) => a + weight(w, l), 0) / 10 ** m;
      const [a, b, c] = w.map(v => v / 10), t1 = m * a ** (m - 1) * c, nC2 = m * (m - 1) / 2, t2 = nC2 * a ** (m - 2) * b * b;
      must(near(t1 + t2, P) && all.length === m + nC2);
      const pw = (v, k) => k === 1 ? num(v) : `${num(v)}^${k}`;
      const set1 = [...Array(m - 1).fill(1), 3].join(','), set2 = [...Array(m - 2).fill(1), 2, 2].join(',');
      return {
        q: `${tableText(w)} Find the probability that ${m} independent values of $X$ have a total of ${s}.`,
        a: `$${s3(P)}$`,
        steps: [
          T(`The sets are $${set1}$ and $${set2}$.`, `${m} values of at least 1 make ${m}, so there are 2 extra to share out: both to one value, or one each to two values.`),
          M(`${m}\\times${pw(a, m - 1)}\\times${num(c)}=${num(t1)}`, `The 3 can be in any of ${m} places.`),
          M(`${nC2}\\times${pw(a, m - 2)}\\times${pw(b, 2)}=${num(t2)}`, `Choose which 2 of the ${m} places hold the 2s: ${nC2} ways.`),
          M(`${num(t1)}+${num(t2)}=${s3(P)}`, 'The two sets cannot both happen, so add. Round at the end.')
        ]
      };
    }
  },
  {
    id: 'bd-formula', section: 'formula', name: 'Use the binomial formula', level: 1,
    make(r) {
      const o = again(r, () => { const n = r.int(4, 9), k = r.int(1, n - 1), p = r.int(1, 9) / 10, P = pmf(k, n, p); return P > 0.01 ? { n, k, p, P } : null; });
      const { n, k, p, P } = o, C = choose(n, k);
      must(near(P, C * p ** k * (1 - p) ** (n - k)));
      const pw = (v, e) => e === 1 ? `(${num(v)})` : `(${num(v)})^{${e}}`;
      return {
        q: `$${dist(n, p)}$. Use the formula to find $\\mathrm{P}(X=${k})$.`,
        a: `$${s3(P)}$`,
        steps: [
          M(`\\binom{${n}}{${k}}${pw(p, k)}${pw(1 - p, n - k)}`, `${k} success${k === 1 ? '' : 'es'} and ${n - k} failure${n - k === 1 ? '' : 's'}. The powers add to ${n}.`),
          M(`=${C}\\times${num(p)}${k === 1 ? '' : `^{${k}}`}\\times${num(1 - p)}${n - k === 1 ? '' : `^{${n - k}}`}`, `There are ${C} orders.`),
          M(`=${s3(P)}`, 'To 3 significant figures. Check it with Binomial PD.')
        ]
      };
    }
  },
  {
    id: 'bd-model', section: 'formula', name: 'State a binomial model from a description', level: 1,
    make(r) {
      const o = again(r, () => { const a = r.int(2, 12) * 50, b = r.int(2, 12) * 50, n = r.int(8, 30); return a !== b ? { a, b, n } : null; }), { a, b, n } = o;
      const [A, B, place] = r.pick([['red counters', 'blue counters', 'A bag holds'], ['French words', 'Spanish words', 'A quiz app stores'], ['jazz tracks', 'folk tracks', 'A playlist holds']]);
      const g = gcd(a, a + b), u = a / g, d = (a + b) / g;
      must(near(u / d, a / (a + b)));
      return {
        q: `${place} ${a} ${A} and ${b} ${B}. One is picked at random and put back, and this is done ${n} times. $X$ is the number of ${A} picked. State the distribution of $X$, and write an expression for $\\mathrm{P}(X=x)$.`,
        a: `$X\\sim\\mathrm{B}\\left(${n},\\frac{${u}}{${d}}\\right)$, $\\mathrm{P}(X=x)=\\binom{${n}}{x}\\left(\\frac{${u}}{${d}}\\right)^x\\left(\\frac{${d - u}}{${d}}\\right)^{${n}-x}$`,
        steps: [
          M(`p=\\frac{${a}}{${a}+${b}}=\\frac{${u}}{${d}}`, 'The number that count as a success, divided by the total number. Keep it exact.'),
          M(`X\\sim\\mathrm{B}\\left(${n},\\frac{${u}}{${d}}\\right)`, `There are ${n} picks, so ${n} trials.`),
          M(`\\mathrm{P}(X=x)=\\binom{${n}}{x}\\left(\\frac{${u}}{${d}}\\right)^x\\left(\\frac{${d - u}}{${d}}\\right)^{${n}-x}`, `The probability of failure is 1 minus the probability of success. This holds for whole numbers x from 0 to ${n}.`)
        ]
      };
    }
  },
  {
    id: 'bd-tail', section: 'calculator', name: 'Turn words into “or fewer”, then find the probability', level: 1,
    make(r) {
      const o = again(r, () => {
        const n = r.int(10, 40), p = r.int(2, 16) * 5 / 100, x = Math.round(n * p) + r.int(-3, 3), w = r.pick(['less than', 'at least', 'more than', 'at most']);
        if (x < 2 || x > n - 2) return null;
        const P = { 'less than': cdf(x - 1, n, p), 'at least': 1 - cdf(x - 1, n, p), 'more than': 1 - cdf(x, n, p), 'at most': cdf(x, n, p) }[w];
        return P > 0.002 && P < 0.995 ? { n, p, x, w, P } : null;
      });
      const { n, p, x, w, P } = o, up = w === 'at least' || w === 'more than', k = w === 'less than' || w === 'at least' ? x - 1 : x;
      const sg = { 'less than': '<', 'at least': '\\ge', 'more than': '>', 'at most': '\\le' }[w];
      let direct = 0; for (let i = 0; i <= n; i++) if ({ 'less than': i < x, 'at least': i >= x, 'more than': i > x, 'at most': i <= x }[w]) direct += pmf(i, n, p);
      must(near(direct, P));
      const steps = [T(`The values wanted are ${{ 'less than': `0 to ${x - 1}`, 'at least': `${x} to ${n}`, 'more than': `${x + 1} to ${n}`, 'at most': `0 to ${x}` }[w]}.`, `Decide whether ${x} itself is included.`)];
      if (up) steps.push(M(`\\mathrm{P}(X${sg} ${x})=1-\\mathrm{P}(X\\le ${k})`, `Take away everything up to ${k}.`), M(`=1-${d5(1 - P)}=${s3(P)}`, `Binomial CD with x = ${k}, then subtract from 1.`));
      else if (w === 'less than') steps.push(M(`\\mathrm{P}(X<${x})=\\mathrm{P}(X\\le ${k})=${s3(P)}`, `Binomial CD with x = ${k}.`));
      else steps.push(M(`\\mathrm{P}(X\\le ${x})=${s3(P)}`, `Binomial CD gives this directly, with x = ${x}.`));
      return { q: `$${dist(n, p)}$. Find the probability that $X$ is ${w} ${x}.`, a: `$${s3(P)}$`, steps };
    }
  },
  {
    id: 'bd-range', section: 'calculator', name: 'Find the probability of a range', level: 2,
    make(r) {
      const o = again(r, () => {
        const n = r.int(12, 50), p = r.int(2, 16) * 5 / 100, lo = Math.round(n * p) - r.int(0, 4), hi = lo + r.int(2, 6), strict = r.pick([true, false, false]);
        const a = strict ? lo + 1 : lo, b = strict ? hi - 1 : hi;
        if (a < 2 || b > n - 1 || a > b) return null;
        return { n, p, lo, hi, strict, a, b, P: cdf(b, n, p) - cdf(a - 1, n, p) };
      });
      const { n, p, lo, hi, strict, a, b, P } = o, sg = strict ? '<' : '\\le';
      let direct = 0; for (let i = a; i <= b; i++) direct += pmf(i, n, p);
      must(near(direct, P));
      return {
        q: `$${dist(n, p)}$. Find $\\mathrm{P}(${lo}${sg} X${sg} ${hi})$.`,
        a: `$${s3(P)}$`,
        steps: [
          T(a === b ? `The only value wanted is ${a}.` : `The values wanted are ${a} to ${b}.`, strict ? 'The signs are strict, so leave out both ends.' : 'Both ends are included.'),
          M(`\\mathrm{P}(X\\le ${b})-\\mathrm{P}(X\\le ${a - 1})`, `Take everything up to ${b}, then remove everything up to ${a - 1}.`),
          M(`=${d5(cdf(b, n, p))}-${d5(cdf(a - 1, n, p))}=${s3(P)}`, 'Binomial CD twice. Round only at the end.')
        ]
      };
    }
  },
  {
    id: 'bd-two-stage', section: 'layers', name: 'Use one binomial probability inside another', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(6, 20), p = r.int(2, 15) / 100, c = r.int(1, 3), m = r.int(6, 15), k = r.int(1, 3), q = 1 - cdf(c - 1, n, p);
        const P = 1 - cdf(k - 1, m, q);
        return q > 0.08 && q < 0.6 && P > 0.05 && P < 0.95 ? { n, p, c, m, k, q, P } : null;
      });
      const { n, p, c, m, k, q, P } = o;
      must(q > 0 && q < 1);
      return {
        q: `Pens are packed in boxes of ${n}. Each pen is faulty with probability ${num(p)}, independently. A box is sent back if it has at least ${c} faulty pen${c === 1 ? '' : 's'}. Find the probability that at least ${k} of ${m} boxes ${k === 1 ? 'is' : 'are'} sent back.`,
        a: `$${s3(P)}$`,
        steps: [
          M(`${dist(n, p)},\\quad\\mathrm{P}(X\\ge ${c})=1-\\mathrm{P}(X\\le ${c - 1})=${d5(q)}\\dots`, 'First count faulty pens in one box. This is the probability that one box is sent back.'),
          M(`Y\\sim\\mathrm{B}(${m},\\ ${d5(q)}\\dots)`, 'Now count boxes. A trial is a box, and the probability is the one you have found.'),
          M(`\\mathrm{P}(Y\\ge ${k})=1-\\mathrm{P}(Y\\le ${k - 1})=${s3(P)}`, 'Use the unrounded probability in the calculator.')
        ]
      };
    }
  },
  {
    id: 'bd-stop', section: 'layers', name: 'Find when a given success happens', level: 3,
    make(r) {
      const k = r.int(2, 4), n = k + r.int(2, 6), p = r.int(2, 7) / 10, Y = pmf(k - 1, n - 1, p), P = Y * p;
      must(near(P, choose(n - 1, k - 1) * p ** k * (1 - p) ** (n - k)));
      const ord = { 2: 'second', 3: 'third', 4: 'fourth' }[k];
      return {
        q: `Each throw at a target hits with probability ${num(p)}, independently. Find the probability that the ${ord} hit comes on throw ${n}.`,
        a: `$${s3(P)}$`,
        steps: [
          T(`Throw ${n} is a hit, and there ${k - 1 === 1 ? 'is exactly 1 hit' : `are exactly ${k - 1} hits`} in the first ${n - 1} throws.`, 'The last throw is fixed, so treat it separately.'),
          M(`\\binom{${n - 1}}{${k - 1}}(${num(p)})${k - 1 === 1 ? '' : `^{${k - 1}}`}(${num(1 - p)})${n - k === 1 ? '' : `^{${n - k}}`}=${d5(Y)}\\dots`, `This uses ${n - 1} trials, not ${n}.`),
          M(`${d5(Y)}\\dots\\times${num(p)}=${s3(P)}`, 'Multiply by the probability that the last throw hits.')
        ]
      };
    }
  },
  {
    id: 'bd-least-n', section: 'search', name: 'Find the least number of trials', level: 2,
    make(r) {
      const o = again(r, () => {
        const p = r.int(2, 40) / 100, L = r.pick([0.9, 0.95, 0.98, 0.99]), e = Math.log(1 - L) / Math.log(1 - p), n = Math.ceil(e);
        return n > 3 && Math.abs(e - Math.round(e)) > 0.06 ? { p, L, e, n } : null;
      });
      const { p, L, e, n } = o, q = num(1 - p), t = num(1 - L);
      must(1 - (1 - p) ** n > L && 1 - (1 - p) ** (n - 1) <= L);
      return {
        q: `$X\\sim\\mathrm{B}(n,\\ ${num(p)})$. Find the least $n$ for which $\\mathrm{P}(X\\ge1)>${num(L)}$.`,
        a: `$n=${n}$`,
        steps: [
          M(`1-${q}^n>${num(L)}`, 'At least one success is the opposite of none. None means that all n trials fail.'),
          M(`${q}^n<${t}`, 'Rearrange. Multiplying by a negative number reverses the inequality.'),
          M(`n>\\frac{\\ln${t}}{\\ln${q}}=${e.toFixed(2)}\\dots`, 'Take logs. The log of a number below 1 is negative, so dividing by it reverses the inequality.'),
          T(`The least $n$ is ${n}.`, 'Go up to the next whole number.')
        ]
      };
    }
  },
  {
    id: 'bd-boundary', section: 'search', name: 'Find the largest value with a small probability below it', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(8, 24) * 5, p = r.int(4, 16) * 5 / 100, L = r.pick([0.1, 0.05, 0.02, 0.01, 0.2]);
        let k = 0; while (cdf(k, n, p) < L) k++;
        const a = cdf(k - 1, n, p), b = cdf(k, n, p);
        return k > 2 && Math.abs(a - L) > 0.0006 && Math.abs(b - L) > 0.0006 && a > 0.001 ? { n, p, L, k, a, b } : null;
      });
      const { n, p, L, k, a, b } = o;
      must(a < L && b > L);
      return {
        q: `$${dist(n, p)}$. Find the largest integer $k$ for which $\\mathrm{P}(X<k)<${num(L)}$.`,
        a: `$k=${k}$`,
        steps: [
          M(`\\mathrm{P}(X<k)=\\mathrm{P}(X\\le k-1)`, `Rewrite it for the calculator. The average is ${num(n * p)}, so look below that.`),
          M(`\\mathrm{P}(X<${k})=\\mathrm{P}(X\\le ${k - 1})=${a.toFixed(4)}<${num(L)}`, `${k} is allowed.`),
          M(`\\mathrm{P}(X<${k + 1})=\\mathrm{P}(X\\le ${k})=${b.toFixed(4)}>${num(L)}`, `${k + 1} is too big, so ${k} is the largest.`)
        ]
      };
    }
  },
  {
    id: 'bd-expansion', section: 'expansion', name: 'Match an expansion to a binomial distribution', level: 2,
    make(r) {
      const o = again(r, () => { const d = r.int(3, 10), u = r.int(1, d - 1), n = r.int(5, 12), k = r.int(2, n - 2); return gcd(u, d) === 1 && 2 * u !== d && pmf(k, n, u / d) > 0.005 ? { d, u, n, k } : null; });
      const { d, u, n, k } = o, C = choose(n, k), P = pmf(k, n, u / d);
      must(near(P, C * (u / d) ** k * ((d - u) / d) ** (n - k)));
      return {
        q: `The terms of $(a+b)^n$ are the probabilities for $X\\sim\\mathrm{B}\\left(${n},\\frac{${u}}{${d}}\\right)$, and the term with $b^r$ is $\\mathrm{P}(X=r)$. State $a$, $b$ and $n$, and find the term with $b^{${k}}$.`,
        a: `$a=\\frac{${d - u}}{${d}}$, $b=\\frac{${u}}{${d}}$, $n=${n}$. The term is $${s3(P)}$.`,
        steps: [
          M(`b=\\frac{${u}}{${d}},\\quad a=1-\\frac{${u}}{${d}}=\\frac{${d - u}}{${d}},\\quad n=${n}`, 'The power of b counts successes, so b is the probability of success. Then a + b = 1.'),
          M(`\\binom{${n}}{${k}}\\left(\\frac{${d - u}}{${d}}\\right)^{${n - k}}\\left(\\frac{${u}}{${d}}\\right)^{${k}}=${s3(P)}`, `The powers add to ${n}. This is the probability of ${k} successes.`)
        ]
      };
    }
  },
  {
    id: 'bd-peak', section: 'peak', name: 'Find the most likely value, with reasons', level: 3,
    make(r) {
      const o = again(r, () => {
        const d = r.int(3, 10), u = r.int(1, d - 1), n = r.int(15, 60), T1 = (n + 1) * u;
        return gcd(u, d) === 1 && 2 * u !== d && T1 % d !== 0 && T1 / d > 3 && T1 / d < n - 2 ? { d, u, n } : null;
      });
      // next/this = u(n - r) / (v(r + 1)) >= 1  <=>  un - v >= (u + v) r
      const { d, u, n } = o, v = d - u, bound = (u * n - v) / d, R = Math.floor(bound), mode = R + 1, c = k => k === 1 ? '' : k;
      let best = 0; for (let i = 1; i <= n; i++) if (pmf(i, n, u / d) > pmf(best, n, u / d)) best = i;
      must(best === mode && bound > 0);
      const br = `(${n}-r)`;
      return {
        q: `$X\\sim\\mathrm{B}\\left(${n},\\frac{${u}}{${d}}\\right)$. Find the values of $r$ for which $\\mathrm{P}(X=r+1)\\ge\\mathrm{P}(X=r)$. Hence find the most likely value of $X$.`,
        a: `$r=0,1,\\dots,${R}$. The most likely value is ${mode}.`,
        steps: [
          M(`\\frac{\\mathrm{P}(X=r+1)}{\\mathrm{P}(X=r)}=\\frac{${n}-r}{r+1}\\times\\frac{${u}}{${v}}`, 'Write both with the formula and cancel. The last fraction is the probability of success divided by the probability of failure.'),
          M(`${u === 1 ? `${n}-r` : `${u}${br}`}\\ge ${v === 1 ? 'r+1' : `${v}(r+1)`}`, 'The ratio must be at least 1. Multiply up. Everything is positive, so the sign stays.'),
          M(`${u * n - v}\\ge ${d}r\\quad\\Rightarrow\\quad r\\le ${num(+bound.toFixed(3))}`, 'Expand, collect the terms in r, then divide.'),
          T(`$r$ is a whole number, so $r=0,1,\\dots,${R}$.`, 'Give every value.'),
          T(`The probabilities rise as far as $X=${mode}$ and then fall, so ${mode} is the most likely value.`, `The last rise is from ${R} to ${mode}.`)
        ]
      };
    }
  },
  {
    id: 'bd-equal', section: 'peak', name: 'Find two neighbouring values that are equally likely', level: 3,
    make(r) {
      const o = again(r, () => { const d = r.int(3, 8), u = r.int(1, d - 1), t = r.int(2, 8); return gcd(u, d) === 1 && u * t >= 3 ? { d, u, n: d * t - 1, R: u * t - 1 } : null; });
      const { d, u, n, R } = o, v = d - u;
      must(near(pmf(R, n, u / d), pmf(R + 1, n, u / d)) && v * (R + 1) === u * (n - R));
      const L = v === 1 ? 'r+1' : `${v}(r+1)`, Rt = u === 1 ? `${n}-r` : `${u}(${n}-r)`;
      return {
        q: `$X\\sim\\mathrm{B}\\left(${n},\\frac{${u}}{${d}}\\right)$ and $\\mathrm{P}(X=r)=\\mathrm{P}(X=r+1)$. Use algebra to find $r$.`,
        a: `$r=${R}$`,
        steps: [
          M(`\\frac{${n}!}{r!(${n}-r)!}\\left(\\frac{${u}}{${d}}\\right)^r\\left(\\frac{${v}}{${d}}\\right)^{${n}-r}=\\frac{${n}!}{(r+1)!(${n - 1}-r)!}\\left(\\frac{${u}}{${d}}\\right)^{r+1}\\left(\\frac{${v}}{${d}}\\right)^{${n - 1}-r}`, `Use the formula twice. In the second one, ${n} minus (r + 1) is ${n - 1} minus r.`),
          M(`\\frac{1}{${n}-r}\\times\\frac{${v}}{${d}}=\\frac{1}{r+1}\\times\\frac{${u}}{${d}}`, `Cancel everything that is on both sides. One factor is left over from each factorial and from each power.`),
          M(`${L}=${Rt}`, `Multiply both sides by ${d}, by (r + 1) and by (${n} minus r).`),
          M(`${d}r=${u * n - v}\\quad\\Rightarrow\\quad r=${R}`, 'Expand, collect the terms in r and divide.')
        ]
      };
    }
  }
];
