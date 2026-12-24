// ---- number helpers ----
const pmf = (k, n, p) => {
  let L = 0;
  for (let i = 1; i <= k; i++) L += Math.log((n - k + i) / i);
  return Math.exp(L + k * Math.log(p) + (n - k) * Math.log(1 - p));
};
const cdf = (k, n, p) => { let s = 0; for (let i = 0; i <= k; i++) s += pmf(i, n, p); return s; };
const upper = (k, n, p) => 1 - cdf(k - 1, n, p);
// standard normal cumulative: series, accurate to about 1e-14 for |z| < 7
const phi = z => {
  let term = z, sum = z;
  for (let i = 1; i < 200; i++) { term *= z * z / (2 * i + 1); sum += term; }
  return 0.5 + sum * Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
};
const s3 = x => String(+x) === '0' ? '0' : x.toPrecision(3);
const d4 = x => x.toFixed(4);
const num = x => String(+x.toFixed(6));
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
const again = (r, tryOne) => { for (let i = 0; i < 500; i++) { const o = tryOne(); if (o) return o; } throw Error('no numbers found'); };
// a comparison is safe if it survives rounding to 3 s.f.
const safe = (P, level) => P > 0.001 && P < 0.2 && Math.abs(P - level) > 0.0008;
const Z = { 0.1: 1.282, 0.05: 1.645, 0.025: 1.960, 0.02: 2.054, 0.01: 2.326, 0.005: 2.576 };
const pc = a => num(a * 100) + '\\%';
const signTex = { '<': '<', '>': '>', '!=': '\\ne' };
const say = (reject, level, claim) => `There is ${reject ? 'sufficient' : 'insufficient'} evidence, at the $${pc(level)}$ level, that ${claim}.`;
const decide = reject => reject ? 'Reject $H_0$.' : 'Do not reject $H_0$.';

const PROP = [
  { who: 'the proportion of the club\'s members who train every week', count: 'members who train every week', from: 'members of a sports club' },
  { who: 'the proportion of the town\'s households that compost food waste', count: 'households that compost food waste', from: 'households in a town' },
  { who: 'the proportion of the library\'s loans that are returned late', count: 'loans returned late', from: 'loans from a library' },
  { who: 'the proportion of the farm\'s eggs that are brown', count: 'brown eggs', from: 'eggs from a farm' },
  { who: 'the proportion of the college\'s students who cycle in', count: 'students who cycle in', from: 'students at a college' }
];
const MEAN = [
  { q: 'the mass of an apple, in grams,', def: 'the mean mass, in grams, of all apples from this orchard', claim: 'the mean mass of the apples', m: [120, 180], s: [8, 20] },
  { q: 'the time to assemble a chair, in minutes,', def: 'the mean time, in minutes, to assemble all chairs of this type', claim: 'the mean assembly time', m: [30, 60], s: [3, 9] },
  { q: 'the length of a call, in seconds,', def: 'the mean length, in seconds, of all calls to this helpline', claim: 'the mean length of the calls', m: [200, 320], s: [20, 50] },
  { q: 'the height of a sunflower, in cm,', def: 'the mean height, in cm, of all sunflowers in this field', claim: 'the mean height of the sunflowers', m: [150, 210], s: [10, 25] }
];
const dirWord = { '<': 'is less than', '>': 'is greater than', '!=': 'has changed from' };
const RT = {
  10: [0.5494, 0.6319, 0.7155, 0.7646], 11: [0.5214, 0.6021, 0.6851, 0.7348], 12: [0.4973, 0.5760, 0.6581, 0.7079],
  13: [0.4762, 0.5529, 0.6339, 0.6835], 14: [0.4575, 0.5324, 0.6120, 0.6614], 15: [0.4409, 0.5140, 0.5923, 0.6411],
  16: [0.4259, 0.4973, 0.5742, 0.6226], 17: [0.4124, 0.4821, 0.5577, 0.6055], 18: [0.4000, 0.4683, 0.5425, 0.5897],
  19: [0.3887, 0.4555, 0.5285, 0.5751], 20: [0.3783, 0.4438, 0.5155, 0.5614]
};
const TAIL1 = [0.05, 0.025, 0.01, 0.005];
const PAIRS = [['arm span', 'height'], ['rainfall', 'crop yield'], ['engine size', 'fuel cost'], ['age', 'reaction time'], ['hours of practice', 'test score']];
const rowText = n => `The row for $n=${n}$ reads $${RT[n].map(d4).join(',\\ ')}$. The 1-tail headings are $5\\%,\\ 2.5\\%,\\ 1\\%,\\ 0.5\\%$ and the 2-tail headings are $10\\%,\\ 5\\%,\\ 2\\%,\\ 1\\%$.`;

module.exports = [
  {
    id: 'hyp-write', section: 'hypotheses', name: 'Write the hypotheses', level: 1,
    make(r) {
      const isMean = r.pick([true, false]);
      const d = r.pick(['<', '>', '!=']);
      const words = { '<': ['has decreased', 'is now lower'], '>': ['has increased', 'is now higher'], '!=': ['has changed', 'is now different'] }[d];
      const w = r.pick(words);
      if (isMean) {
        const c = r.pick(MEAN), m = r.int(c.m[0], c.m[1]), xb = m + (d === '<' ? -1 : 1) * r.int(1, 4), n = r.int(20, 60);
        return {
          q: `In the past, ${c.q} had mean $${m}$. A random sample of ${n} now has mean $${xb}$. A test is carried out to see whether the mean ${w}. State the hypotheses.`,
          a: `$H_0:\\mu=${m}$, $H_1:\\mu${signTex[d]} ${m}$, where $\\mu$ is ${c.def}.`,
          steps: [
            M(`H_0:\\ \\mu=${m}`, 'Use the letter for a population mean, an equals sign and the old value.'),
            M(`H_1:\\ \\mu${signTex[d]} ${m}`, `The words "${w}" fix the sign.`),
            T(`where $\\mu$ is ${c.def}.`, `Define the letter for the whole population. The sample mean ${xb} does not go in the hypotheses.`)
          ]
        };
      }
      const c = r.pick(PROP), p = r.int(3, 17) * 5, n = r.int(3, 9) * 10;
      const x = Math.round(n * p / 100) + (d === '<' ? -2 : 2);
      return {
        q: `In the past, ${c.who} was $${p}\\%$. In a random sample of ${n} taken now, the number of ${c.count} is ${x}. A test is carried out to see whether the proportion ${w}. State the hypotheses.`,
        a: `$H_0:p=${num(p / 100)}$, $H_1:p${signTex[d]} ${num(p / 100)}$, where $p$ is ${c.who}.`,
        steps: [
          M(`H_0:\\ p=${num(p / 100)}`, 'Use the old value, written as a decimal.'),
          M(`H_1:\\ p${signTex[d]} ${num(p / 100)}`, `The words "${w}" fix the sign.`),
          T(`where $p$ is ${c.who}.`, 'Define the letter for the whole population, not for the sample.')
        ]
      };
    }
  },
  {
    id: 'hyp-conclude', section: 'conclude', name: 'Compare, decide and conclude', level: 1,
    make(r) {
      const c = r.pick(MEAN), d = r.pick(['<', '>', '!=']), level = r.pick([0.05, 0.02, 0.01, 0.1]), m = r.int(c.m[0], c.m[1]);
      const cut = d === '!=' ? level / 2 : level;
      const P = again(r, () => { const v = r.int(20, 900) / 10000; return safe(v, cut) ? v : null; });
      const reject = P < cut, claim = `${c.claim} ${dirWord[d]} ${m}`;
      must(reject === (P * (d === '!=' ? 2 : 1) < level));
      return {
        q: `A test of $H_0:\\mu=${m}$ against $H_1:\\mu${signTex[d]} ${m}$ is carried out at the $${pc(level)}$ level, where $\\mu$ is ${c.def}. The probability in the tail beyond the sample mean is $${num(P)}$. Complete the test.`,
        a: `$${num(P)}${reject ? '<' : '>'}${num(cut)}$. ${decide(reject)} ${say(reject, level, claim)}`,
        steps: [
          M(`${num(P)}${reject ? '<' : '>'}${num(cut)}`, d === '!=' ? 'The test is two-tailed, so compare one tail with half the level.' : 'The test is one-tailed, so compare with the whole level.'),
          T(decide(reject), reject ? 'The result would be rare enough if the null hypothesis were true.' : 'The result is not rare enough to count against the null hypothesis.'),
          T(say(reject, level, claim), 'This is the alternative hypothesis in words, with "evidence" so that it is not certain.')
        ]
      };
    }
  },
  {
    id: 'hyp-tail', section: 'binomial', name: 'Find the p-value for a count', level: 1,
    make(r) {
      const o = again(r, () => {
        const n = r.int(4, 14) * 5, p = r.int(2, 16) * 5 / 100, up = r.pick([true, false]);
        const x = Math.round(n * p + (up ? 1 : -1) * r.int(15, 23) / 10 * Math.sqrt(n * p * (1 - p)));
        if (x < 1 || x > n - 1) return null;
        const P = up ? upper(x, n, p) : cdf(x, n, p);
        return P > 0.002 && P < 0.15 ? { n, p, up, x, P } : null;
      });
      const { n, p, up, x, P } = o;
      must(up ? x > n * p : x < n * p);
      const steps = [M(`X\\sim\\mathrm{B}(${n},\\ ${num(p)})`, 'Assume the null hypothesis is true, so use its value of p.')];
      if (up) steps.push(M(`\\mathrm{P}(X\\ge ${x})=1-\\mathrm{P}(X\\le ${x - 1})`, `The alternative says "greater", so use the upper tail. ${x} must stay in it, so take away ${x - 1} or fewer.`), M(`=1-${d4(1 - P)}=${s3(P)}`, 'Binomial cumulative on the calculator, then subtract.'));
      else steps.push(M(`\\mathrm{P}(X\\le ${x})=${s3(P)}`, `The alternative says "less", so use the lower tail: ${x} or fewer. Binomial cumulative gives it directly.`));
      return { q: `$H_0:p=${num(p)}$ is tested against $H_1:p${up ? '>' : '<'} ${num(p)}$ with a sample of ${n}. The number of successes is ${x}. Find the $p$-value.`, a: `$\\mathrm{P}(X${up ? '\\ge' : '\\le'} ${x})=${s3(P)}$`, steps };
    }
  },
  {
    id: 'hyp-binomial', section: 'binomial', name: 'Carry out a one-tailed test of a proportion', level: 2,
    make(r) {
      const c = r.pick(PROP);
      const o = again(r, () => {
        const n = r.int(5, 16) * 5, p = r.int(2, 16) * 5 / 100, up = r.pick([true, false]), level = r.pick([0.05, 0.05, 0.1, 0.02, 0.025, 0.01]);
        const x = Math.round(n * p + (up ? 1 : -1) * r.int(13, 25) / 10 * Math.sqrt(n * p * (1 - p)));
        if (x < 1 || x > n - 1) return null;
        const P = up ? upper(x, n, p) : cdf(x, n, p);
        return safe(P, level) ? { n, p, up, x, P, level } : null;
      });
      const { n, p, up, x, P, level } = o, reject = P < level, sg = up ? '>' : '<';
      const claim = `${c.who} is ${up ? 'greater' : 'less'} than ${num(p)}`;
      return {
        q: `It is claimed that ${c.who} is $${pc(p)}$. Someone believes that the true proportion is ${up ? 'higher' : 'lower'}. In a random sample of ${n}, the number of ${c.count} is ${x}. Test at the $${pc(level)}$ level.`,
        a: `$\\mathrm{P}(X${up ? '\\ge' : '\\le'} ${x})=${s3(P)}${reject ? '<' : '>'}${num(level)}$. ${decide(reject)} ${say(reject, level, claim)}`,
        steps: [
          T(`$H_0:p=${num(p)}$, $H_1:p${sg} ${num(p)}$, where $p$ is ${c.who}.`, `"${up ? 'Higher' : 'Lower'}" gives one direction, so the test is one-tailed. Define p for the population.`),
          M(`\\text{Under }H_0:\\ X\\sim\\mathrm{B}(${n},\\ ${num(p)})`, 'Use the claimed value, not the sample proportion.'),
          M(up ? `\\mathrm{P}(X\\ge ${x})=1-\\mathrm{P}(X\\le ${x - 1})=${s3(P)}` : `\\mathrm{P}(X\\le ${x})=${s3(P)}`, 'Find the whole tail, not the probability of one value.'),
          M(`${s3(P)}${reject ? '<' : '>'}${num(level)}`, 'Write the comparison down. It earns a mark.'),
          T(`${decide(reject)} ${say(reject, level, claim)}`, 'Give the decision first. Then write the conclusion in context, without certainty.')
        ]
      };
    }
  },
  {
    id: 'hyp-binomial-2', section: 'two-tailed', name: 'Carry out a two-tailed test of a proportion', level: 2,
    make(r) {
      const c = r.pick(PROP);
      const o = again(r, () => {
        const n = r.int(5, 16) * 5, p = r.int(4, 16) * 5 / 100, up = r.pick([true, false]), level = r.pick([0.05, 0.1, 0.02]);
        const x = Math.round(n * p + (up ? 1 : -1) * r.int(16, 27) / 10 * Math.sqrt(n * p * (1 - p)));
        if (x < 1 || x > n - 1) return null;
        const P = up ? upper(x, n, p) : cdf(x, n, p);
        return safe(P, level / 2) && safe(P, level) ? { n, p, up, x, P, level } : null;
      });
      const { n, p, up, x, P, level } = o, reject = P < level / 2, claim = `${c.who} has changed`;
      must((2 * P < level) === reject);
      return {
        q: `In the past, ${c.who} was $${pc(p)}$. In a random sample of ${n} this year, the number of ${c.count} is ${x}. Test at the $${pc(level)}$ level whether the proportion has changed.`,
        a: `$\\mathrm{P}(X${up ? '\\ge' : '\\le'} ${x})=${s3(P)}${reject ? '<' : '>'}${num(level / 2)}$. ${decide(reject)} ${say(reject, level, claim)}`,
        steps: [
          T(`$H_0:p=${num(p)}$, $H_1:p\\ne ${num(p)}$, where $p$ is ${c.who} this year.`, '"Changed" gives no direction, so the test is two-tailed.'),
          M(`\\text{Under }H_0:\\ X\\sim\\mathrm{B}(${n},\\ ${num(p)}),\\quad\\text{mean }${num(n * p)}`, `${x} is ${up ? 'above' : 'below'} the mean, so use the ${up ? 'upper' : 'lower'} tail.`),
          M(up ? `\\mathrm{P}(X\\ge ${x})=1-\\mathrm{P}(X\\le ${x - 1})=${s3(P)}` : `\\mathrm{P}(X\\le ${x})=${s3(P)}`, 'One tail is enough.'),
          M(`${s3(P)}${reject ? '<' : '>'}${num(level / 2)}`, `Each tail gets half the level, and half of ${num(level)} is ${num(level / 2)}.`),
          T(`${decide(reject)} ${say(reject, level, claim)}`, 'Use the word "changed" from the question.')
        ]
      };
    }
  },
  {
    id: 'hyp-region', section: 'region', name: 'Find a one-tailed critical region for a count', level: 2,
    make(r) {
      const o = again(r, () => {
        const n = r.int(4, 20) * 5, p = r.int(2, 16) * 5 / 100, up = r.pick([true, false]), level = r.pick([0.05, 0.1, 0.02, 0.01, 0.04]);
        let c;
        if (up) { c = Math.ceil(n * p); while (c <= n && upper(c, n, p) > level) c++; if (c > n - 1) return null; }
        else { c = Math.floor(n * p); while (c >= 0 && cdf(c, n, p) > level) c--; if (c < 1) return null; }
        const inn = up ? upper(c, n, p) : cdf(c, n, p), out = up ? upper(c - 1, n, p) : cdf(c + 1, n, p);
        return safe(inn, level) && Math.abs(out - level) > 0.0008 ? { n, p, up, level, c, inn, out } : null;
      });
      const { n, p, up, level, c, inn, out } = o, nb = up ? c - 1 : c + 1;
      must(inn <= level && out > level);
      const st = k => up ? `\\mathrm{P}(X\\ge ${k})=1-\\mathrm{P}(X\\le ${k - 1})` : `\\mathrm{P}(X\\le ${k})`;
      return {
        q: `$X\\sim\\mathrm{B}(${n},p)$. Find the critical region for a test of $H_0:p=${num(p)}$ against $H_1:p${up ? '>' : '<'} ${num(p)}$ at the $${pc(level)}$ level.`,
        a: `$X${up ? '\\ge' : '\\le'} ${c}$`,
        steps: [
          M(`\\text{Under }H_0:\\ X\\sim\\mathrm{B}(${n},\\ ${num(p)})`, `The mean is ${num(n * p)}. ${up ? 'Large' : 'Small'} values support the alternative, so look ${up ? 'above' : 'below'} the mean.`),
          M(`${st(nb)}=${d4(out)}>${num(level)}`, `Too big, so ${nb} is not in the region.`),
          M(`${st(c)}=${d4(inn)}<${num(level)}`, `Small enough, so ${c} is in the region.`),
          T(`The critical region is $X${up ? '\\ge' : '\\le'} ${c}$.`, 'The two probabilities on either side of the level prove where the edge is.')
        ]
      };
    }
  },
  {
    id: 'hyp-region-2', section: 'region', name: 'Find a two-tailed critical region and its actual probability', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(4, 14) * 5, p = r.int(5, 15) * 5 / 100, level = r.pick([0.05, 0.1]), h = level / 2;
        let a = -1; while (cdf(a + 1, n, p) <= h) a++;
        let b = n + 1; while (upper(b - 1, n, p) <= h) b--;
        if (a < 1 || b > n - 1) return null;
        const v = [cdf(a, n, p), cdf(a + 1, n, p), upper(b, n, p), upper(b - 1, n, p)];
        return v.every(q => Math.abs(q - h) > 0.0008) ? { n, p, level, h, a, b, v } : null;
      });
      const { n, p, level, h, a, b, v } = o, tot = v[0] + v[2];
      must(tot <= level && a < n * p && b > n * p);
      return {
        q: `$X\\sim\\mathrm{B}(${n},p)$ is used to test $H_0:p=${num(p)}$ against $H_1:p\\ne ${num(p)}$ at the $${pc(level)}$ level. Find the critical region, and the probability of rejecting $H_0$ if it is true.`,
        a: `$X\\le ${a}$ or $X\\ge ${b}$, with probability $${s3(tot)}$`,
        steps: [
          M(`${num(level)}\\div2=${num(h)}`, 'Two-tailed, so at most this much in each tail.'),
          M(`\\mathrm{P}(X\\le ${a})=${d4(v[0])}<${num(h)},\\quad\\mathrm{P}(X\\le ${a + 1})=${d4(v[1])}>${num(h)}`, `${a} is in the region and ${a + 1} is not.`),
          M(`\\mathrm{P}(X\\ge ${b})=${d4(v[2])}<${num(h)},\\quad\\mathrm{P}(X\\ge ${b - 1})=${d4(v[3])}>${num(h)}`, `${b} is in the region and ${b - 1} is not.`),
          T(`The critical region is $X\\le ${a}$ or $X\\ge ${b}$.`, 'Give both parts.'),
          M(`\\mathrm{P}(\\text{reject }H_0)=\\mathrm{P}(X\\le ${a})+\\mathrm{P}(X\\ge ${b})=${s3(tot)}`, 'The null hypothesis is rejected in either part, so add. Use unrounded values.')
        ]
      };
    }
  },
  {
    id: 'hyp-large', section: 'region', name: 'Estimate with a normal, then decide with the binomial', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(4, 20) * 50, p = r.int(4, 12) * 5 / 100, level = r.pick([0.05, 0.025, 0.01]);
        const m = n * p, v = m * (1 - p), e = m + Z[level] * Math.sqrt(v);
        let c = Math.floor(m); while (upper(c, n, p) > level) c++;
        const a = upper(c, n, p), b = upper(c - 1, n, p);
        return Math.abs(a - level) > 0.0003 && Math.abs(b - level) > 0.0003 && Math.abs(c - e) < 3 ? { n, p, level, m, v, e, c, a, b } : null;
      });
      const { n, p, level, m, v, e, c, a, b } = o;
      must(a < level && b > level);
      return {
        q: `$X\\sim\\mathrm{B}(${n},p)$ is used to test $H_0:p=${num(p)}$ against $H_1:p> ${num(p)}$ at the $${pc(level)}$ level. Use a normal distribution to estimate the edge of the critical region. Then find the smallest value of $X$ for which $H_0$ is rejected.`,
        a: `The estimate is $${e.toFixed(1)}$. The smallest value is $${c}$.`,
        steps: [
          M(`np=${num(m)},\\qquad np(1-p)=${num(v)}`, 'Mean and variance of the binomial.'),
          M(`X\\approx\\mathrm{N}(${num(m)},\\ ${num(v)})`, 'A normal with the same mean and variance is close when n is large.'),
          M(`${num(m)}+${Z[level].toFixed(3)}\\times\\sqrt{${num(v)}}=${e.toFixed(1)}`, `The booklet gives ${Z[level].toFixed(3)} beside ${num(1 - level)}. This is an estimate only.`),
          M(`\\mathrm{P}(X\\ge ${c - 1})=1-\\mathrm{P}(X\\le ${c - 2})=${d4(b)}>${num(level)}`, `Test values near the estimate with the binomial. ${c - 1} is not in the region.`),
          M(`\\mathrm{P}(X\\ge ${c})=1-\\mathrm{P}(X\\le ${c - 1})=${d4(a)}<${num(level)}`, `${c} is in the region, so it is the smallest value.`)
        ]
      };
    }
  },
  {
    id: 'hyp-find-n', section: 'region', name: 'Find the number of trials from a probability', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(35, 160), p = r.int(2, 14) * 5 / 100, x = Math.round(n * p - r.int(5, 18) / 10 * Math.sqrt(n * p * (1 - p)));
        if (x < 3) return null;
        const P = [n - 1, n, n + 1].map(k => d4(cdf(x, k, p)));
        return P[0] !== P[1] && P[1] !== P[2] && +P[2] > 0.005 ? { n, p, x, P } : null;
      });
      const { n, p, x, P } = o, g = Math.round(x / p);
      must(g < n + 1 && +P[0] > +P[1] && +P[1] > +P[2]);
      return {
        q: `$X\\sim\\mathrm{B}(n,\\ ${num(p)})$ and $\\mathrm{P}(X\\le ${x})=${P[1]}$ to 4 decimal places. Find $n$.`,
        a: `$n=${n}$`,
        steps: [
          M(`\\text{If the mean were }${x}:\\quad n=\\frac{${x}}{${num(p)}}${Math.abs(x / p - g) < 1e-9 ? '=' : '\\\\approx '}${g}`, `The probability is under a half, so ${x} is below the mean, which makes n larger than this. Start here and go up.`),
          M(`n=${n - 1}:\\quad\\mathrm{P}(X\\le ${x})=${P[0]}`, 'Too big. More trials make a low count less likely, so increase n.'),
          M(`n=${n}:\\quad\\mathrm{P}(X\\le ${x})=${P[1]}`, 'This matches.'),
          M(`n=${n + 1}:\\quad\\mathrm{P}(X\\le ${x})=${P[2]}`, 'Too small. The probability keeps falling as n rises, so there is only one answer.')
        ]
      };
    }
  },
  {
    id: 'hyp-wrong', section: 'wrong', name: 'Find the probability of wrongly rejecting', level: 2,
    make(r) {
      const sides = r.pick([[6, 'a fair six-sided dice', 'a 4'], [4, 'a fair four-sided dice', 'a 1'], [5, 'a fair five-part spinner', 'green'], [8, 'a fair eight-sided dice', 'an 8']]);
      const [k, thing, res] = sides, p = 1 / k, tp = `\\tfrac1${k}`;
      const o = again(r, () => {
        const n = r.int(6, 24) * 5, up = r.pick([true, false]), level = r.pick([0.05, 0.1, 0.02]);
        let c;
        if (up) { c = Math.ceil(n * p); while (upper(c, n, p) > level) c++; } else { c = Math.floor(n * p); while (c >= 0 && cdf(c, n, p) > level) c--; if (c < 1) return null; }
        const inn = up ? upper(c, n, p) : cdf(c, n, p), out = up ? upper(c - 1, n, p) : cdf(c + 1, n, p);
        return safe(inn, level) && Math.abs(out - level) > 0.0008 ? { n, up, level, c, inn, out } : null;
      });
      const { n, up, level, c, inn, out } = o, nb = up ? c - 1 : c + 1, sg = up ? '\\ge' : '\\le';
      must(inn <= level && out > level);
      return {
        q: `A test at the $${pc(level)}$ level looks for evidence that a certain object is biased ${up ? 'in favour of' : 'against'} landing on ${res}. It is thrown or spun ${n} times. In fact it is ${thing}. Find the probability that the test finds evidence of bias.`,
        a: `$${s3(inn)}$`,
        steps: [
          M(`X\\sim\\mathrm{B}\\left(${n},\\ ${tp}\\right)`, 'It is fair, so this is the true distribution. It is also the one the test assumes.'),
          M(`\\mathrm{P}(X${sg} ${nb})=${d4(out)}>${num(level)}`, `${nb} is not in the critical region.`),
          M(`\\mathrm{P}(X${sg} ${c})=${d4(inn)}<${num(level)}`, `${c} is, so the region is this value and everything ${up ? 'above' : 'below'} it.`),
          M(`\\mathrm{P}(\\text{evidence of bias})=\\mathrm{P}(X${sg} ${c})=${s3(inn)}`, `Evidence is found exactly when the count is in the region. It is less than ${num(level)} because a count takes whole-number values.`)
        ]
      };
    }
  },
  {
    id: 'hyp-xbar', section: 'sample-mean', name: 'Find a probability for a sample mean', level: 1,
    make(r) {
      const o = again(r, () => {
        const m = r.int(20, 90), s = r.int(3, 12), n = r.int(8, 60), up = r.pick([true, false]);
        const a = +(m + (up ? 1 : -1) * r.int(3, 40) / 10).toFixed(1), z = (a - m) / (s / Math.sqrt(n));
        return Math.abs(z) > 0.5 && Math.abs(z) < 2.8 ? { m, s, n, up, a, z } : null;
      });
      const { m, s, n, up, a, z } = o, P = phi(-Math.abs(z));
      must(P > 0.001 && P < 0.5);
      return {
        q: `$X\\sim\\mathrm{N}(${m},\\ ${s}^2)$. A random sample of ${n} values of $X$ has mean $\\bar X$. State the distribution of $\\bar X$ and find $\\mathrm{P}(\\bar X${up ? '>' : '<'} ${num(a)})$.`,
        a: `$\\bar X\\sim\\mathrm{N}\\left(${m},\\ \\dfrac{${s * s}}{${n}}\\right)$ and the probability is $${s3(P)}$`,
        steps: [
          M(`\\bar X\\sim\\mathrm{N}\\left(${m},\\ \\frac{${s}^2}{${n}}\\right)`, 'Same mean, with the variance divided by the sample size.'),
          M(`\\text{standard deviation}=\\frac{${s}}{\\sqrt{${n}}}=${s3(s / Math.sqrt(n))}`, 'The calculator needs the standard deviation, so take the square root of the variance.'),
          M(`\\mathrm{P}(\\bar X${up ? '>' : '<'} ${num(a)})=${s3(P)}`, 'Normal cumulative, with the unrounded standard deviation.')
        ]
      };
    }
  },
  {
    id: 'hyp-total', section: 'sample-mean', name: 'Find a probability for a total', level: 2,
    make(r) {
      const it = r.pick([['box', 'boxes', 'mass', 'kg'], ['tile', 'tiles', 'width', 'cm'], ['task', 'tasks', 'time', 'minutes'], ['bottle', 'bottles', 'volume', 'litres']]);
      const o = again(r, () => {
        const m = r.int(8, 40), v = r.int(2, Math.floor(m / 2)), n = r.int(5, 30), up = r.pick([true, false]);
        const tot = n * m + (up ? 1 : -1) * r.int(4, 40), z = (tot - n * m) / Math.sqrt(n * v);
        return Math.abs(z) > 0.5 && Math.abs(z) < 2.8 && tot % n !== 0 ? { m, v, n, up, tot, z } : null;
      });
      const { m, v, n, up, tot, z } = o, P = phi(-Math.abs(z)), q = tot / n;
      const z2 = (q - m) / Math.sqrt(v / n);
      must(Math.abs(z - z2) < 1e-9);
      return {
        q: `The ${it[2]} of a ${it[0]}, in ${it[3]}, has distribution $\\mathrm{N}(${m},\\ ${v})$. Find the probability that ${n} randomly chosen ${it[1]} have a total ${it[2]} ${up ? 'greater' : 'less'} than ${tot} ${it[3]}.`,
        a: `$${s3(P)}$`,
        steps: [
          M(`\\text{total}${up ? '>' : '<'}${tot}\\iff\\bar X${up ? '>' : '<'}\\frac{${tot}}{${n}}`, 'The mean is the total divided by how many there are.'),
          M(`\\bar X\\sim\\mathrm{N}\\left(${m},\\ \\frac{${v}}{${n}}\\right)`, `${v} is already the variance, so do not square it. Divide it by ${n}.`),
          M(`\\text{standard deviation}=\\sqrt{\\frac{${v}}{${n}}}=${s3(Math.sqrt(v / n))}`, 'Square root for the calculator.'),
          M(`\\mathrm{P}\\left(\\bar X${up ? '>' : '<'}\\frac{${tot}}{${n}}\\right)=${s3(P)}`, 'Normal cumulative. Type the fraction in, so that nothing is rounded early.')
        ]
      };
    }
  },
  {
    id: 'hyp-mean', section: 'mean-test', name: 'Carry out a test of a mean', level: 2,
    make(r) {
      const c = r.pick(MEAN), two = r.pick([true, false, false]);
      const o = again(r, () => {
        const m = r.int(c.m[0], c.m[1]), s = r.int(c.s[0], c.s[1]), n = r.int(15, 90), up = r.pick([true, false]), level = r.pick([0.05, 0.05, 0.1, 0.02, 0.01]);
        const tot = Math.round(n * (m + (up ? 1 : -1) * r.int(10, 27) / 10 * s / Math.sqrt(n)));
        const xb = tot / n; if (Math.abs(xb * 10 - Math.round(xb * 10)) > 1e-9) return null;
        const z = (xb - m) / (s / Math.sqrt(n)), P = phi(-Math.abs(z)), cut = two ? level / 2 : level;
        return safe(P, cut) && Math.abs(z) > 0.8 && (z > 0) === up ? { m, s, n, up, level, xb, tot, z, P, cut } : null;
      });
      const { m, s, n, up, level, xb, tot, z, P, cut } = o, reject = P < cut, d = two ? '!=' : up ? '>' : '<';
      must(Math.abs(Z[cut] - Math.abs(z)) < 0.005 || (Math.abs(z) > Z[cut]) === reject);
      const claim = `${c.claim} ${two ? 'has changed' : up ? 'has increased' : 'has decreased'}`, useTot = r.pick([true, false]);
      return {
        q: `In the past, ${c.q} was normally distributed with mean ${m} and standard deviation ${s}. A random sample of ${n} taken this year has ${useTot ? `total $${tot}$` : `mean $${num(xb)}$`}. Assuming the standard deviation is still ${s}, test at the $${pc(level)}$ level whether the mean has ${two ? 'changed' : up ? 'increased' : 'decreased'}.`,
        a: `$\\mathrm{P}(\\bar X${up ? '\\ge' : '\\le'} ${num(xb)})=${s3(P)}${reject ? '<' : '>'}${num(cut)}$. ${decide(reject)} ${say(reject, level, claim)}`,
        steps: [
          T(`$H_0:\\mu=${m}$, $H_1:\\mu${signTex[d]} ${m}$, where $\\mu$ is ${c.def} this year.`, two ? '"Changed" gives no direction, so the test is two-tailed.' : 'The question gives one direction, so the test is one-tailed.'),
          ...(useTot ? [M(`\\bar x=\\frac{${tot}}{${n}}=${num(xb)}`, 'Turn the total into a mean.')] : []),
          M(`\\text{Under }H_0:\\ \\bar X\\sim\\mathrm{N}\\left(${m},\\ \\frac{${s}^2}{${n}}\\right)`, 'The centre is the value in the null hypothesis, not the sample mean.'),
          M(`\\mathrm{P}(\\bar X${up ? '\\ge' : '\\le'} ${num(xb)})=${s3(P)}`, `The sample mean is ${up ? 'above' : 'below'} ${m}, so use the ${up ? 'upper' : 'lower'} tail. The standard deviation to type is ${s} divided by the square root of ${n}.`),
          M(`${s3(P)}${reject ? '<' : '>'}${num(cut)}`, two ? 'Compare one tail with half the level.' : 'Compare with the whole level.'),
          T(`${decide(reject)} ${say(reject, level, claim)}`, 'Decision, then a sentence in context that is not certain.')
        ]
      };
    }
  },
  {
    id: 'hyp-mean-region', section: 'mean-region', name: 'Find the sample means that reject, or do not reject', level: 2,
    make(r) {
      const two = r.pick([true, false]), m = r.int(30, 95), s = r.int(3, 15), n = r.int(12, 80), up = r.pick([true, false]);
      const level = two ? r.pick([0.05, 0.1, 0.02, 0.01]) : r.pick([0.05, 0.1, 0.025, 0.01]);
      const sd = s / Math.sqrt(n), z = Z[two ? level / 2 : level], lo = m - z * sd, hi = m + z * sd;
      must(lo > 0 && Math.abs(phi(z) - (1 - (two ? level / 2 : level))) < 2e-4);
      const head = M(`\\text{Under }H_0:\\ \\bar X\\sim\\mathrm{N}\\left(${m},\\ \\frac{${s}^2}{${n}}\\right)`, 'Divide the variance by the sample size.');
      if (two) return {
        q: `$X$ is normally distributed with standard deviation ${s}. $H_0:\\mu=${m}$ is tested against $H_1:\\mu\\ne ${m}$ at the $${pc(level)}$ level, with a random sample of ${n}. Find the range of sample means for which $H_0$ is **not** rejected.`,
        a: `$${s3(lo)}<\\bar X<${s3(hi)}$`,
        steps: [
          head,
          M(`\\mathrm{P}(\\bar X<a)=${num(level / 2)}\\ \\Rightarrow\\ a=${m}-${z.toFixed(3)}\\times\\frac{${s}}{\\sqrt{${n}}}=${s3(lo)}`, 'Two-tailed, so half the level is below the lower edge. Inverse normal gives the same.'),
          M(`\\mathrm{P}(\\bar X>b)=${num(level / 2)}\\ \\Rightarrow\\ b=${m}+${z.toFixed(3)}\\times\\frac{${s}}{\\sqrt{${n}}}=${s3(hi)}`, 'The upper edge is the same distance from the mean.'),
          M(`${s3(lo)}<\\bar X<${s3(hi)}`, 'Not rejected means between the edges. Write the bar on X.')
        ]
      };
      const e = up ? hi : lo;
      return {
        q: `$X$ is normally distributed with standard deviation ${s}. $H_0:\\mu=${m}$ is tested against $H_1:\\mu${up ? '>' : '<'} ${m}$ at the $${pc(level)}$ level, with a random sample of ${n}. Find the critical region for the sample mean.`,
        a: `$\\bar X${up ? '>' : '<'} ${s3(e)}$`,
        steps: [
          head,
          M(`\\mathrm{P}(\\bar X${up ? '>' : '<'} a)=${num(level)}`, `One-tailed, so the whole level is in the ${up ? 'upper' : 'lower'} tail.`),
          M(`a=${m}${up ? '+' : '-'}${z.toFixed(3)}\\times\\frac{${s}}{\\sqrt{${n}}}=${s3(e)}`, `The booklet gives ${z.toFixed(3)} beside ${num(1 - level)}. Inverse normal gives the same.`),
          M(`\\bar X${up ? '>' : '<'} ${s3(e)}`, 'A region is an inequality, and it is about the sample mean.')
        ]
      };
    }
  },
  {
    id: 'hyp-min-n', section: 'mean-region', name: 'Find the smallest sample that would reject', level: 3,
    make(r) {
      const o = again(r, () => {
        const g = r.int(1, 6), s = g * r.int(2, 6), m = r.int(50, 150), up = r.pick([true, false]), level = r.pick([0.05, 0.025, 0.01]);
        const root = Z[level] * s / g, sq = root * root, n = Math.ceil(sq);
        return sq - Math.floor(sq) > 0.05 && sq - Math.floor(sq) < 0.95 && n > 10 && n < 300 ? { g, s, m, up, level, root, sq, n } : null;
      });
      const { g, s, m, up, level, root, sq, n } = o, xb = up ? m + g : m - g, k = s / g, z = Z[level].toFixed(3);
      must(phi(-Math.sqrt(n) / k) < level + 1e-5 && phi(-Math.sqrt(n - 1) / k) > level - 1e-5);
      const sg = up ? '>' : '<', mi = up ? '' : '-';
      return {
        q: `$X$ is normally distributed with standard deviation ${s}. $H_0:\\mu=${m}$ is tested against $H_1:\\mu${sg} ${m}$ at the $${pc(level)}$ level. A random sample of size $n$ has mean ${xb}. Find the smallest $n$ for which $H_0$ is rejected.`,
        a: `$n=${n}$`,
        steps: [
          M(`z=\\frac{${xb}-${m}}{${s}/\\sqrt n}=${mi}\\frac{\\sqrt n}{${k}}`, `The top is ${up ? '' : 'minus '}${g}. Dividing by a fraction is multiplying by it upside down, and ${s} divided by ${g} is ${k}.`),
          M(`${mi}\\frac{\\sqrt n}{${k}}${sg}${mi}${z}`, `Reject when z is beyond the critical value. The booklet gives ${z} beside ${num(1 - level)}.`),
          M(`\\sqrt n>${k}\\times ${z}=${num(k * Z[level])}`, up ? `Multiply both sides by ${k}.` : `Multiply both sides by minus ${k}. That turns the inequality round.`),
          M(`n>${sq.toFixed(1)}`, 'Square both sides. Both are positive.'),
          M(`n=${n}`, 'n is a whole number, so take the next one up.')
        ]
      };
    }
  },
  {
    id: 'hyp-r-test', section: 'r-test', name: 'Test for correlation from a table', level: 2,
    make(r) {
      const [u, v] = r.pick(PAIRS), n = r.int(10, 20), col = r.int(0, 3), kind = r.pick(['>', '<', '!=']);
      const crit = RT[n][col], level = kind === '!=' ? 2 * TAIL1[col] : TAIL1[col];
      const sz = again(r, () => { const x = +(crit + r.nz(-12, 12) / 100).toFixed(3); return x > 0.2 && x < 0.95 && RT[n].every(t => Math.abs(x - t) > 0.004) ? x : null; });
      const neg = kind === '<' || (kind === '!=' && r.pick([true, false])), val = (neg ? '-' : '') + sz.toFixed(3), reject = sz > crit;
      const what = `${kind === '>' ? 'positive ' : kind === '<' ? 'negative ' : ''}linear correlation`;
    
      return {
        q: `For a random sample of ${n} pairs, the correlation coefficient between ${u} and ${v} is $${val}$. Test at the $${pc(level)}$ level whether there is ${what}. ${rowText(n)}`,
        a: `$${sz.toFixed(3)}${reject ? '>' : '<'}${d4(crit)}$. ${decide(reject)} There is ${reject ? 'sufficient' : 'insufficient'} evidence, at the $${pc(level)}$ level, of ${what} between ${u} and ${v}.`,
        steps: [
          T(`$H_0:\\rho=0$, $H_1:\\rho${signTex[kind]} 0$, where $\\rho$ is the population correlation coefficient between ${u} and ${v}.`, kind === '!=' ? 'No direction is given, so the test is two-tailed.' : 'A direction is given, so the test is one-tailed.'),
          M(`n=${n},\\ ${kind === '!=' ? 2 : 1}\\text{-tail},\\ ${pc(level)}:\\quad\\text{critical value }${d4(crit)}`, 'Use the headings that match the alternative hypothesis. Do not halve the level again.'),
          M((neg ? `|${val}|=` : '') + `${sz.toFixed(3)}${reject ? '>' : '<'}${d4(crit)}`, neg ? 'The table lists sizes, so compare sizes.' : 'Compare the coefficient with the critical value.'),
          T(decide(reject), reject ? 'The coefficient is further from 0 than the critical value.' : 'The coefficient is nearer to 0 than the critical value.'),
          T(`There is ${reject ? 'sufficient' : 'insufficient'} evidence, at the $${pc(level)}$ level, of ${what} between ${u} and ${v}.`, 'Use the word "correlation" and name both variables.')
        ]
      };
    }
  },
  {
    id: 'hyp-r-meaning', section: 'r-test', name: 'Explain an entry in the table as a probability', level: 1,
    make(r) {
      const n = r.int(10, 20), col = r.int(0, 3), two = r.pick([true, false]), crit = RT[n][col], a = two ? 2 * TAIL1[col] : TAIL1[col];
      must(a > 0 && a <= 0.1);
      const st = two ? `\\mathrm{P}(|r|>${d4(crit)})=${num(a)}` : `\\mathrm{P}(r>${d4(crit)})=${num(a)}`;
      return {
        q: `In a table of critical values of the correlation coefficient, the entry for $n=${n}$ under ${two ? '2' : '1'}-tail $${pc(a)}$ is $${d4(crit)}$. Give a statement about a probability to explain what this value means.`,
        a: `If there is no correlation in the population, then for a random sample of ${n} pairs, $${st}$.`,
        steps: [
          T(`Suppose there is no correlation in the population, and a random sample of ${n} pairs is taken.`, 'Critical values are worked out assuming the null hypothesis is true.'),
          M(st, two ? 'The heading is the probability. Two tails means a large coefficient of either sign, so use the size.' : 'The heading is the probability. The entry is a value of the coefficient.')
        ]
      };
    }
  }
];
