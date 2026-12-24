// ---- number helpers ----
const phi = z => {
  if (Math.abs(z) > 8) return z > 0 ? 1 : 0;
  let term = z, sum = z;
  for (let i = 1; i < 300; i++) { term *= z * z / (2 * i + 1); sum += term; }
  return 0.5 + sum * Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
};
const inv = p => { let a = -8, b = 8; for (let i = 0; i < 80; i++) { const m = (a + b) / 2; if (phi(m) < p) a = m; else b = m; } return (a + b) / 2; };
const pmf = (k, n, p) => { let L = 0; for (let i = 1; i <= k; i++) L += Math.log((n - k + i) / i); return Math.exp(L + k * Math.log(p) + (n - k) * Math.log(1 - p)); };
const cdf = (k, n, p) => { let s = 0; for (let i = 0; i <= k; i++) s += pmf(i, n, p); return s; };
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const frac = (a, b) => { const g = gcd(a, b); a /= g; b /= g; return b === 1 ? String(a) : `\\frac{${a}}{${b}}`; };
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
// 3 significant figures without exponent form
const s3 = x => { must(Number.isFinite(x) && Math.abs(x) > 0.00001, 'value out of range'); const a = Math.abs(x); return a >= 1000 ? String(Math.round(x)) : x.toPrecision(3); };
const d5 = x => x.toFixed(5);
const num = x => String(+x.toFixed(6));
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const near = (a, b, e = 1e-7) => Math.abs(a - b) < e;
const again = (r, tryOne) => { for (let i = 0; i < 800; i++) { const o = tryOne(); if (o) return o; } throw Error('no numbers found'); };
const N = (m, v) => `\\mathrm{N}(${num(m)},\\ ${num(v)})`;
const minus = v => v < 0 ? `+${num(-v)}` : `-${num(v)}`;
const BIG = '10^{99}';

module.exports = [
  {
    id: 'nd-rule', section: 'spread', name: 'Estimate a probability from the 2/3 and 95% facts', level: 1,
    make(r) {
      const m = r.int(20, 90), s = r.int(2, 12), [k, side] = r.pick([[1, 1], [1, -1], [2, 1], [2, -1]]), more = r.pick([true, false]), a = m + side * k * s;
      const tail = k === 1 ? '\\frac16' : '0.025', isTail = more === (side > 0), exact = phi((a - m) / s) * (more ? -1 : 1) + (more ? 1 : 0);
      const ans = isTail ? tail : k === 1 ? '\\frac56' : '0.975';
      must(Math.abs(exact - (isTail ? (k === 1 ? 1 / 6 : 0.025) : (k === 1 ? 5 / 6 : 0.975))) < 0.01);
      const steps = [
        M(`\\sigma=\\sqrt{${s * s}}=${s}`, 'The second number is the variance.'),
        M(`${a}=${m}${side > 0 ? '+' : '-'}${k === 1 ? '' : '2\\times'}${s}`, `This is ${k === 1 ? 'one standard deviation' : 'two standard deviations'} ${side > 0 ? 'above' : 'below'} the mean.`),
        M(`\\text{tail beyond }${a}\\approx${tail}`, k === 1 ? 'About 2/3 is within one standard deviation, so 1/3 is shared between two tails.' : 'About 95% is within two standard deviations, so 5% is shared between two tails.')
      ];
      if (!isTail) steps.push(M(`1-${tail}=${ans}`, 'The question asks for everything except that tail.'));
      return { q: `$X\\sim${N(m, s * s)}$. Without a calculator, estimate $\\mathrm{P}(X${more ? '>' : '<'}${a})$.`, a: `$${ans}$`, steps };
    }
  },
  {
    id: 'nd-inflection', section: 'spread', name: 'Find the mean and standard deviation from a curve', level: 1,
    make(r) {
      const m = r.int(10, 80), s = r.int(2, 18) / 2, a = m - s, b = m + s;
      must(near((a + b) / 2, m));
      return {
        q: `A normal curve has points of inflection at $x=${num(a)}$ and $x=${num(b)}$. Find its mean and standard deviation, with a reason.`,
        a: `Mean ${m}, standard deviation ${num(s)}, because the points of inflection are one standard deviation from the mean.`,
        steps: [
          M(`\\mu=\\frac{${num(a)}+${num(b)}}{2}=${m}`, 'The curve is symmetrical, so the mean is halfway between the points.'),
          T(`The points of inflection are one standard deviation from the mean, so $\\sigma=${num(b)}-${m}=${num(s)}$.`, 'Write the fact as well as the number.')
        ]
      };
    }
  },
  {
    id: 'nd-tail', section: 'probability', name: 'Find a normal probability on one side', level: 1,
    make(r) {
      const o = again(r, () => { const m = r.int(20, 200), v = r.int(4, 150), a = m + r.nz(-20, 20), z = (a - m) / Math.sqrt(v), more = r.pick([true, false]); return Math.abs(z) < 2.3 && Math.abs(z) > 0.15 ? { m, v, a, z, more } : null; });
      const { m, v, a, z, more } = o, P = more ? phi(-z) : phi(z), half = more === (a > m);
      must(half === (P < 0.5));
      const root = Number.isInteger(Math.sqrt(v)) ? `=${Math.sqrt(v)}` : `=${Math.sqrt(v).toFixed(4)}\\dots`;
      return {
        q: `$X\\sim${N(m, v)}$. Find $\\mathrm{P}(X${more ? '>' : '<'}${a})$.`,
        a: `$${s3(P)}$`,
        steps: [
          M(`\\sigma=\\sqrt{${v}}${root}`, 'The bracket gives the variance. The calculator needs the standard deviation.'),
          M(`\\text{Lower }${more ? a : `-${BIG}`},\\quad\\text{Upper }${more ? BIG : a}`, 'Use a very large number where there is no end.'),
          M(`\\mathrm{P}(X${more ? '>' : '<'}${a})=${s3(P)}`, `Normal CD. ${a} is ${a > m ? 'above' : 'below'} the mean, so the answer should be ${half ? 'less' : 'more'} than 0.5.`)
        ]
      };
    }
  },
  {
    id: 'nd-several', section: 'probability', name: 'Find a probability for several items', level: 2,
    make(r) {
      const o = again(r, () => { const m = r.int(30, 150), s = r.int(3, 15), a = m - r.int(1, 12), b = m + r.int(1, 12), n = r.int(2, 4), p = phi((b - m) / s) - phi((a - m) / s); return p > 0.35 && p < 0.93 ? { m, s, a, b, n, p } : null; });
      const { m, s, a, b, n, p } = o, w = { 2: 'both', 3: 'all three', 4: 'all four' }[n];
      must(p ** n < p);
      return {
        q: `The masses of some pears, in grams, have the distribution $${N(m, s * s)}$. Find the probability that ${n} pears chosen at random ${w} have masses between ${a} and ${b} grams.`,
        a: `$${s3(p ** n)}$`,
        steps: [
          M(`\\mathrm{P}(${a}<X<${b})=${d5(p)}\\dots`, `Normal CD for one pear, with standard deviation ${s}. Keep all the figures.`),
          M(`(${d5(p)}\\dots)^${n}=${s3(p ** n)}`, `The masses are independent, and ${w} must be in the range, so multiply.`)
        ]
      };
    }
  },
  {
    id: 'nd-given', section: 'probability', name: 'Find a normal probability with a condition', level: 3,
    make(r) {
      const m = r.int(30, 150), s = r.int(4, 15), a = m + r.int(-s, s), b = a + r.int(2, s), top = phi(-(b - m) / s), bot = phi(-(a - m) / s);
      must(top < bot && top > 0);
      return {
        q: `$X\\sim${N(m, s * s)}$. Find $\\mathrm{P}(X>${b}\\mid X>${a})$.`,
        a: `$${s3(top / bot)}$`,
        steps: [
          M(`\\frac{\\mathrm{P}(X>${b})}{\\mathrm{P}(X>${a})}`, `The condition goes underneath. If X is more than ${b} it is already more than ${a}, so the top is only the first statement.`),
          M(`=\\frac{${d5(top)}}{${d5(bot)}}`, `Normal CD twice, with standard deviation ${s}.`),
          M(`=${s3(top / bot)}`, 'Divide, then round.')
        ]
      };
    }
  },
  {
    id: 'nd-inverse', section: 'inverse', name: 'Find a value from a tail', level: 1,
    make(r) {
      const m = r.int(30, 200), s = r.int(3, 20), t = r.pick([1, 2, 4, 5, 8, 10, 12, 15, 20, 25, 30, 35, 40]) / 100, more = r.pick([true, true, false]), A = more ? 1 - t : t, x = m + s * inv(A);
      must(near(phi((x - m) / s), A) && (x > m) === more);
      const steps = [];
      if (more) steps.push(M(`\\mathrm{P}(X<a)=1-${num(t)}=${num(A)}`, 'The calculator needs the area to the left.'));
      else steps.push(M(`\\mathrm{P}(X<a)=${num(A)}`, 'This is already an area on the left.'));
      steps.push(M(`a=${s3(x)}`, `Inverse Normal with area ${num(A)}, mean ${m} and standard deviation ${s}. It is ${more ? 'above' : 'below'} the mean, as it should be.`));
      return { q: `$X\\sim${N(m, s * s)}$ and $\\mathrm{P}(X${more ? '>' : '<'}a)=${num(t)}$. Find $a$.`, a: `$a=${s3(x)}$`, steps };
    }
  },
  {
    id: 'nd-middle', section: 'inverse', name: 'Find a symmetrical interval', level: 2,
    make(r) {
      const m = r.int(30, 200), s = r.int(3, 20), c = r.int(4, 19) * 5 / 100, A = c + (1 - c) / 2, b = s * inv(A);
      must(near(phi(b / s) - phi(-b / s), c));
      return {
        q: `$X\\sim${N(m, s * s)}$. Find $b$ such that $\\mathrm{P}(${m}-b<X<${m}+b)=${num(c)}$.`,
        a: `$b=${s3(b)}$`,
        steps: [
          M(`\\text{each tail}=\\frac{1-${num(c)}}{2}=${num((1 - c) / 2)}`, 'The interval is symmetrical about the mean, so the tails are equal.'),
          M(`\\mathrm{P}(X<${m}+b)=${num(c)}+${num((1 - c) / 2)}=${num(A)}`, 'Everything to the left of the upper end.'),
          M(`${m}+b=${(m + b).toFixed(4)}\\dots`, `Inverse Normal with area ${num(A)}.`),
          M(`b=${s3(b)}`, 'Subtract the mean.')
        ]
      };
    }
  },
  {
    id: 'nd-interval', section: 'inverse', name: 'Find the other end of an interval', level: 3,
    make(r) {
      const o = again(r, () => { const m = r.int(30, 200), s = r.int(4, 20), a = m - r.int(1, 2 * s), c = r.int(4, 17) * 5 / 100, L = phi((a - m) / s); return L + c < 0.97 && L > 0.02 ? { m, s, a, c, L } : null; });
      const { m, s, a, c, L } = o, k = m + s * inv(L + c);
      must(near(phi((k - m) / s) - L, c) && k > a);
      return {
        q: `$X\\sim${N(m, s * s)}$ and $\\mathrm{P}(${a}<X<k)=${num(c)}$. Find $k$.`,
        a: `$k=${s3(k)}$`,
        steps: [
          M(`\\mathrm{P}(X<${a})=${d5(L)}\\dots`, `Normal CD with standard deviation ${s}. This is the area left of the interval.`),
          M(`\\mathrm{P}(X<k)=${d5(L)}\\dots+${num(c)}=${d5(L + c)}\\dots`, 'Add it, to get everything on the left of k.'),
          M(`k=${s3(k)}`, 'Inverse Normal with this area.')
        ]
      };
    }
  },
  {
    id: 'nd-letters', section: 'standard', name: 'Standardise when the parameters are letters', level: 2,
    make(r) {
      const d = r.int(2, 8), o = again(r, () => { const t = r.nz(-9, 9), z = t * d / 10; return Math.abs(z) <= 2.8 ? { t, z } : null; }), c = 1 + o.t / 10, { z } = o, more = r.pick([true, false]), P = phi(more ? -z : z);
      must(near((c - 1) * d, z));
      return {
        q: `$W\\sim\\mathrm{N}\\left(\\mu,\\frac{\\mu^2}{${d * d}}\\right)$, where $\\mu>0$. Find $\\mathrm{P}(W${more ? '>' : '<'}${num(c)}\\mu)$.`,
        a: `$${s3(P)}$`,
        steps: [
          M(`\\sigma=\\sqrt{\\frac{\\mu^2}{${d * d}}}=\\frac{\\mu}{${d}}`, 'Take the square root of the variance.'),
          M(`z=\\frac{${num(c)}\\mu-\\mu}{\\mu/${d}}=${num(c - 1)}\\times${d}=${num(z)}`, 'Value minus mean, divided by standard deviation. The letter cancels.'),
          M(`\\mathrm{P}(Z${more ? '>' : '<'}${num(z)})=${s3(P)}`, 'Normal CD with mean 0 and standard deviation 1.')
        ]
      };
    }
  },
  {
    id: 'nd-equal', section: 'standard', name: 'Link equal tails in two distributions', level: 3,
    make(r) {
      const m1 = r.int(5, 60), m2 = r.int(5, 60), s1 = r.int(2, 7), o = again(r, () => { const s2 = r.int(2, 7); return s2 !== s1 ? { s2 } : null; }), { s2 } = o;
      const g = gcd(s1, s2), p = s1 / g, q = s2 / g, K = m1 * q + p * m2, k = frac(p, q), con = frac(K, q);
      for (const c of [m2 + s2, m2 - 2 * s2]) must(near((K / q - p / q * c - m1) / s1, -(c - m2) / s2));
      return {
        q: `$U\\sim${N(m1, s1 * s1)}$ and $V\\sim${N(m2, s2 * s2)}$, with $\\mathrm{P}(U<b)=\\mathrm{P}(V>c)$. Express $b$ in terms of $c$.`,
        a: `$b=${con}-${k}c$`,
        steps: [
          M(`\\frac{b-${m1}}{${s1}}=-\\frac{c-${m2}}{${s2}}`, 'A left tail equals a right tail, so the two points are the same number of standard deviations from their means, on opposite sides.'),
          M(`b-${m1}=-${k}(c-${m2})`, `Multiply both sides by ${s1}.`),
          M(`b=${m1}-${k}c+${frac(p * m2, q)}=${con}-${k}c`, `Expand the bracket and add ${m1}.`)
        ]
      };
    }
  },
  {
    id: 'nd-sigma', section: 'one-unknown', name: 'Find a missing standard deviation', level: 2,
    make(r) {
      const m = r.int(20, 120), d = r.int(3, 25), mid = r.pick([true, false]), c = r.int(4, 18) * 5 / 100, t = r.pick([55, 60, 65, 70, 75, 80, 85, 90, 95, 98]) / 100, A = mid ? c + (1 - c) / 2 : t, z = inv(A), s = d / z;
      must(near(phi(d / s), A));
      const steps = [];
      if (mid) steps.push(M(`\\mathrm{P}(Y<${m + d})=${num(c)}+\\frac{1-${num(c)}}{2}=${num(A)}`, `Both ends are ${d} from the mean, so the tails are equal. Add the lower tail.`));
      steps.push(
        M(`\\mathrm{P}(Z<z)=${num(A)}\\quad\\Rightarrow\\quad z=${z.toFixed(4)}`, 'Inverse Normal with mean 0 and standard deviation 1.'),
        M(`\\frac{${m + d}-${m}}{\\sigma}=${z.toFixed(4)}`, 'Standardise the value.'),
        M(`\\sigma=\\frac{${d}}{${z.toFixed(4)}}=${s3(s)}`, 'Multiply by the standard deviation, then divide.'));
      return { q: `$Y\\sim\\mathrm{N}(${m},\\sigma^2)$ and $${mid ? `\\mathrm{P}(${m - d}<Y<${m + d})=${num(c)}` : `\\mathrm{P}(Y<${m + d})=${num(t)}`}$. Find $\\sigma$.`, a: `$\\sigma=${s3(s)}$`, steps };
    }
  },
  {
    id: 'nd-mu', section: 'one-unknown', name: 'Find a missing mean', level: 2,
    make(r) {
      const s = r.int(2, 15), x = r.int(50, 300), t = r.pick([1, 2, 3, 5, 8, 10, 15, 20, 25, 30]) / 100, more = r.pick([true, false]), A = more ? 1 - t : t, z = inv(A), m = x - z * s;
      must(near(phi((x - m) / s), A) && (more ? m < x : m > x));
      return {
        q: `$X\\sim\\mathrm{N}(\\mu,\\ ${s * s})$ and $\\mathrm{P}(X${more ? '>' : '<'}${x})=${num(t)}$. Find $\\mu$.`,
        a: `$\\mu=${s3(m)}$`,
        steps: [
          M(`\\mathrm{P}(Z<z)=${num(A)}\\quad\\Rightarrow\\quad z=${z.toFixed(4)}`, more ? 'Take the right-hand tail from 1 to get the area on the left.' : 'The area is less than 0.5, so z is negative.'),
          M(`\\frac{${x}-\\mu}{${s}}=${z.toFixed(4)}`, `Standardise, with standard deviation ${s}.`),
          M(`\\mu=${x}${minus(+(z * s).toFixed(3))}=${s3(m)}`, `Multiply by ${s} and rearrange. The mean is ${more ? 'below' : 'above'} ${x}, as it should be.`)
        ]
      };
    }
  },
  {
    id: 'nd-both', section: 'two-unknowns', name: 'Find both the mean and the standard deviation', level: 3,
    make(r) {
      const a = r.int(20, 90), b = a + r.int(4, 40), pl = r.pick([5, 10, 15, 20, 25, 30, 35]) / 100, pu = r.pick([5, 10, 15, 20, 25, 30, 35]) / 100, z1 = inv(pl), z2 = inv(1 - pu), s = (b - a) / (z2 - z1), m = b - z2 * s;
      must(near(phi((a - m) / s), pl) && near(1 - phi((b - m) / s), pu));
      return {
        q: `$X\\sim\\mathrm{N}(\\mu,\\sigma^2)$, with $\\mathrm{P}(X<${a})=${num(pl)}$ and $\\mathrm{P}(X>${b})=${num(pu)}$. Find $\\mu$ and $\\sigma$, to 2 decimal places.`,
        a: `$\\mu=${m.toFixed(2)}$, $\\sigma=${s.toFixed(2)}$`,
        steps: [
          M(`\\frac{${a}-\\mu}{\\sigma}=${d5(z1)}`, `Inverse Normal with area ${num(pl)}. It is negative, because ${a} is below the mean.`),
          M(`\\frac{${b}-\\mu}{\\sigma}=${d5(z2)}`, `The area on the left is 1 minus ${num(pu)}, which is ${num(1 - pu)}.`),
          M(`${b}-${a}=(${d5(z2)}+${d5(-z1)})\\sigma`, 'Multiply both equations by the standard deviation, then subtract the first from the second. The mean cancels.'),
          M(`\\sigma=\\frac{${b - a}}{${d5(z2 - z1)}}=${s.toFixed(2)}`, 'Divide. Keep the full value for the next line.'),
          M(`\\mu=${b}-${d5(z2)}\\sigma=${m.toFixed(2)}`, 'Put the unrounded standard deviation into the second equation.')
        ]
      };
    }
  },
  {
    id: 'nd-mean', section: 'mean', name: 'Find a probability about a mean or a total', level: 2,
    make(r) {
      const o = again(r, () => {
        const m = r.int(20, 120), s = r.int(3, 16), n = r.int(5, 60), tot = r.pick([true, false]), more = r.pick([true, false]), d = r.nz(-30, 30) / 10, x = m + d, z = d * Math.sqrt(n) / s;
        return Math.abs(z) > 0.3 && Math.abs(z) < 2.4 && (!tot || Number.isInteger(+(x * n).toFixed(6))) ? { m, s, n, tot, more, x, z } : null;
      });
      const { m, s, n, tot, more, x, z } = o, P = phi(more ? -z : z), sg = more ? '>' : '<', sd = s / Math.sqrt(n);
      must(near((x - m) / sd, z));
      const steps = [];
      if (tot) steps.push(M(`\\text{mean}${sg}\\frac{${num(x * n)}}{${n}}=${num(x)}`, `Divide the total by ${n}.`));
      steps.push(
        M(`\\bar X\\sim\\mathrm{N}\\left(${m},\\frac{${s * s}}{${n}}\\right)`, 'The mean stays the same. The variance is divided by the sample size.'),
        M(`\\text{standard deviation}=\\frac{${s}}{\\sqrt{${n}}}=${sd.toFixed(4)}`, 'Take the square root for the calculator.'),
        M(`\\mathrm{P}(\\bar X${sg}${num(x)})=${s3(P)}`, 'Normal CD.'));
      return { q: `$X\\sim${N(m, s * s)}$. ${n} values of $X$ are chosen at random. Find the probability that their ${tot ? `total is ${more ? 'more' : 'less'} than ${num(x * n)}` : `mean is ${more ? 'more' : 'less'} than ${num(x)}`}.`, a: `$${s3(P)}$`, steps };
    }
  },
  {
    id: 'nd-model', section: 'binomial', name: 'Estimate a boundary for a binomial', level: 2,
    make(r) {
      const n = r.int(4, 40) * 50, p = r.int(3, 14) * 5 / 100, [t, zs] = r.pick([[0.025, 1.96], [0.05, 1.645], [0.01, 2.326], [0.1, 1.282]]), up = r.pick([true, false]), mean = n * p, v = mean * (1 - p), y = mean + (up ? 1 : -1) * -inv(t) * Math.sqrt(v);
      must(mean > 5 && n - mean > 5 && Math.abs(-inv(t) - zs) < 0.001);
      return {
        q: `$X\\sim\\mathrm{B}(${n},\\ ${num(p)})$. $Y$ is the normal distribution with the same mean and variance. Find $y$ such that $\\mathrm{P}(Y${up ? '>' : '<'}y)=${num(t)}$.`,
        a: `$y=${y.toFixed(1)}$ (1 d.p.)`,
        steps: [
          M(`\\text{mean}=${n}\\times${num(p)}=${num(mean)}`, 'The mean of a binomial is np.'),
          M(`\\text{variance}=${num(mean)}\\times${num(1 - p)}=${num(v)}`, 'Multiply the mean by the probability of failure.'),
          M(`y=${num(mean)}${up ? '+' : '-'}${zs}\\sqrt{${num(v)}}`, `A tail of ${num(t)} starts ${zs} standard deviations ${up ? 'above' : 'below'} the mean. Or use Inverse Normal with area ${num(up ? 1 - t : t)}.`),
          M(`y=${y.toFixed(1)}`, 'The normal variable is continuous, so do not round to a whole number.')
        ]
      };
    }
  },
  {
    id: 'nd-exact', section: 'binomial', name: 'Estimate with the normal, then prove with the binomial', level: 3,
    make(r) {
      const o = again(r, () => {
        const n = r.int(4, 24) * 50, p = r.int(4, 13) * 5 / 100, t = r.pick([0.025, 0.05, 0.01]), mean = n * p, v = mean * (1 - p), est = mean + inv(t) * Math.sqrt(v);
        let k = Math.floor(est) - 6; while (cdf(k, n, p) < t) k++;
        const a = cdf(k - 1, n, p), b = cdf(k, n, p);
        return a < t - 0.0002 && b > t + 0.0002 ? { n, p, t, mean, v, est, k, a, b } : null;
      });
      const { n, p, t, mean, v, est, k, a, b } = o;
      must(a < t && b > t && Math.abs(est - k) < 3);
      return {
        q: `$X\\sim\\mathrm{B}(${n},\\ ${num(p)})$. Find the largest integer $k$ for which $\\mathrm{P}(X<k)<${num(t)}$.`,
        a: `$k=${k}$`,
        steps: [
          M(`X\\text{ is approximately }\\mathrm{N}(${num(mean)},\\ ${num(v)})`, 'Mean np and variance np(1 − p).'),
          M(`${num(mean)}-${(-inv(t)).toFixed(3)}\\sqrt{${num(v)}}=${est.toFixed(1)}`, `The value with an area of ${num(t)} on its left. This shows where to look.`),
          M(`\\mathrm{P}(X<${k})=\\mathrm{P}(X\\le ${k - 1})=${a.toFixed(4)}<${num(t)}`, 'Now use the binomial itself. This one is allowed.'),
          M(`\\mathrm{P}(X<${k + 1})=\\mathrm{P}(X\\le ${k})=${b.toFixed(4)}>${num(t)}`, `This one is too big, so ${k} is the largest.`)
        ]
      };
    }
  },
  {
    id: 'nd-trials', section: 'unknown-n', name: 'Estimate n from a quadratic in its square root', level: 3,
    make(r) {
      const o = again(r, () => {
        const p = r.int(2, 8) / 10, n0 = r.int(100, 600), t = r.pick([5, 10, 15, 20, 80, 85, 90, 95]) / 100, z = inv(t), x = Math.round(n0 * p + z * Math.sqrt(n0 * p * (1 - p)));
        const b = z * Math.sqrt(p * (1 - p)), s = (-b + Math.sqrt(b * b + 4 * p * x)) / (2 * p);
        return s > 8 ? { p, t, z, x, b, s } : null;
      });
      const { p, t, z, x, b, s } = o, n = s * s, other = (-b - Math.sqrt(b * b + 4 * p * x)) / (2 * p);
      must(near((x - p * n) / Math.sqrt(n * p * (1 - p)), z, 1e-6) && other < 0);
      return {
        q: `$X\\sim\\mathrm{B}(n,\\ ${num(p)})$ and $\\mathrm{P}(X\\le ${x})\\approx${num(t)}$. Use a normal distribution to estimate $n$.`,
        a: `$n\\approx${Math.round(n)}$`,
        steps: [
          M(`\\text{mean}=${num(p)}n,\\quad\\text{variance}=${num(p * (1 - p))}n`, 'Use np and np(1 − p), with n left as a letter.'),
          M(`\\frac{${x}-${num(p)}n}{\\sqrt{${num(p * (1 - p))}n}}=${z.toFixed(4)}`, `Inverse Normal with area ${num(t)} gives the number on the right.`),
          M(`${num(p)}s^2${b < 0 ? '-' : '+'}${Math.abs(b).toFixed(4)}s-${x}=0`, 'Let s be the square root of n, so that n is s squared. Multiply up and collect everything on one side.'),
          M(`s=${s.toFixed(3)}\\quad\\text{or}\\quad s=${other.toFixed(3)}`, 'Solve the quadratic. A square root cannot be negative, so reject the second.'),
          M(`n=s^2\\approx${Math.round(n)}`, 'Square the unrounded value. To find n exactly, try binomial values near this.')
        ]
      };
    }
  },
  {
    id: 'nd-predict', section: 'judge', name: 'Predict a frequency from a normal model', level: 1,
    make(r) {
      const o = again(r, () => { const m = r.int(30, 120), s = r.int(4, 15), a = m + r.int(-2 * s, s), b = a + r.int(3, 2 * s), n = r.int(4, 40) * 20, p = phi((b - m) / s) - phi((a - m) / s); return n * p > 5 && p < 0.9 ? { m, s, a, b, n, p } : null; });
      const { m, s, a, b, n, p } = o, act = Math.round(n * p) + r.nz(-2, 2);
      must(act > 0);
      return {
        q: `The heights of ${n} plants, in cm, are modelled by $${N(m, s * s)}$. ${act} of the plants are between ${a} cm and ${b} cm. How many does the model predict, and does this support the model?`,
        a: `$${(n * p).toFixed(1)}$, which is close to ${act}, so it supports the model.`,
        steps: [
          M(`\\mathrm{P}(${a}<X<${b})=${d5(p)}`, `Normal CD with standard deviation ${s}.`),
          M(`${n}\\times${d5(p)}=${(n * p).toFixed(1)}`, 'Multiply the probability by the number of plants.'),
          T(`The model predicts about ${Math.round(n * p)} and there were ${act}. These are close, so the model could be suitable.`, 'Give both numbers, then the conclusion.')
        ]
      };
    }
  }
];
