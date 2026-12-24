// Fresh-number practice for "Probability". Every probability is worked out exactly and checked a second way.
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
const gcd = (a, b) => b ? gcd(b, a % b) : a;
const fr = (a, b) => { const g = gcd(a, b) || 1; return b / g === 1 ? String(a / g) : `\\frac{${a / g}}{${b / g}}`; };
const raw = (a, b) => `\\frac{${a}}{${b}}`;
const same = (a, b) => fr(a, b) === raw(a, b) ? '' : `=${fr(a, b)}`;
const num = x => String(+x.toFixed(8));
const sf = x => { const y = x * (1 + 1e-12), v = +y.toPrecision(3); return Math.abs(v - x) < 1e-9 ? num(x) : y.toPrecision(3); };
const near = (a, b) => Math.abs(a - b) < 1e-9;
const again = f => { for (let i = 0; i < 3000; i++) { const o = f(); if (o) return o; } throw Error('no numbers found'); };
const sum = a => a.reduce((s, v) => s + v, 0);
const PP = s => `\\mathrm{P}(${s})`;

// three probabilities in tenths that are all different and add to 1
const tenths = r => again(() => { const a = r.int(1, 6), b = r.int(1, 6), c = 10 - a - b; return c > 0 && c < 8 && a !== b && b !== c && a !== c ? [a / 10, b / 10, c / 10] : null; });
const tri = r => { const x = again(() => { const v = [r.int(1, 3), r.int(2, 6), r.int(4, 9)]; return v[0] < v[1] && v[1] < v[2] && v.join() !== '2,3,7' ? v : null; }); return [x, tenths(r)]; };
const table = (x, p) => `$X$ takes the values ${x[0]}, ${x[1]} and ${x[2]} with probabilities ${p.map(num).join(', ')}.`;
const CONTEXT = [['tennis', 'a badminton', 'play tennis', 'play badminton'], ['French', 'a German', 'study French', 'study German'], ['cats', 'a dog', 'own a cat', 'own a dog']];

module.exports = [
  {
    id: 'prob-grid', section: 'basics', name: 'Count results in a grid', level: 1,
    make(r) {
      const a = r.int(3, 6), b = r.int(4, 8), k = r.pick(['sum', 'product', 'difference']), f = (i, j) => k === 'sum' ? i + j : k === 'product' ? i * j : Math.abs(i - j);
      const o = again(() => { const t = k === 'sum' ? r.int(4, a + b - 2) : k === 'product' ? r.int(4, a * b - 5) : r.int(1, 3); let n = 0; const rows = []; for (let i = 1; i <= a; i++) { let c = 0; for (let j = 1; j <= b; j++) if (f(i, j) >= t) c++; n += c; rows.push(c); } return n > 1 && n < a * b - 1 ? { t, n, rows } : null; });
      return {
        q: `Two fair spinners are numbered 1 to ${a} and 1 to ${b}. Find the probability that the ${k === 'difference' ? 'difference between' : k + ' of'} the scores is at least ${o.t}.`,
        a: `$${fr(o.n, a * b)}$`,
        steps: [
          M(`${a}\\times${b}=${a * b}\\text{ equally likely results}`, 'Draw a grid with one spinner down the side and the other along the top.'),
          M(`${o.rows.join('+')}=${o.n}\\text{ results fit}`, `Count cells in each row, for 1 to ${a} on the first spinner. “At least” includes ${o.t}.`),
          M(`${raw(o.n, a * b)}${same(o.n, a * b)}`, 'Results that fit over all the results.')
        ]
      };
    }
  },
  {
    id: 'prob-union', section: 'andor', name: 'Addition rule and independence', level: 1,
    make(r) {
      const [a, b, c, ind] = again(() => { const a = r.int(2, 7) / 10, b = r.int(2, 7) / 10, ind = r.pick([true, false]), c = ind ? a * b : r.int(5, 35) / 100, u = a + b - c; return c < Math.min(a, b) && u < 1 && (ind || !near(c, a * b)) ? [a, b, +c.toFixed(4), ind] : null; });
      const u = a + b - c;
      return {
        q: `$${PP('A')}=${num(a)}$, $${PP('B')}=${num(b)}$ and $${PP('A\\cup B')}=${num(u)}$. Find $${PP('A\\cap B')}$, and determine whether $A$ and $B$ are independent.`,
        a: `$${PP('A\\cap B')}=${num(c)}$. They are ${ind ? '' : 'not '}independent.`,
        steps: [
          M(`${PP('A\\cap B')}=${num(a)}+${num(b)}-${num(u)}=${num(c)}`, 'Rearranged addition rule.'),
          M(`${PP('A')}\\times${PP('B')}=${num(a)}\\times${num(b)}=${num(a * b)}`, 'For independent events, this would equal the probability of both.'),
          T(ind ? 'The two values are equal, so the events are independent.' : `${num(a * b)} is not equal to ${num(c)}, so the events are not independent.`, 'Compare the two numbers and say what the comparison shows.')
        ]
      };
    }
  },
  {
    id: 'prob-two-values', section: 'orders', name: 'Two values: equal, or a given total', level: 2,
    make(r) {
      const [x, p] = tri(r), i = r.int(0, 1), j = r.int(i + 1, 2), t = x[i] + x[j]; let tot = 0; const pairs = [];
      for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) if (x[a] + x[b] === t) { tot += p[a] * p[b]; pairs.push([a, b]); }
      const eq = sum(p.map(v => v * v)); must(pairs.length >= 2 && tot < 1 && eq < 1);
      return {
        q: `${table(x, p)} Two independent values are chosen. Find the probability that (a) they are equal, (b) their total is ${t}.`,
        a: `(a) ${num(eq)}, (b) ${num(tot)}`,
        steps: [
          M(`${p.map(v => num(v) + '^2').join('+')}=${num(eq)}`, 'Both take the same value. There is one order for each.'),
          T(`Total ${t}: ${pairs.map(([a, b]) => `(${x[a]}, ${x[b]})`).join(', ')}`, 'List every ordered pair.'),
          M(`${pairs.map(([a, b]) => `${num(p[a])}\\times${num(p[b])}`).join('+')}=${num(tot)}`, 'Multiply for each pair, then add.')
        ]
      };
    }
  },
  {
    id: 'prob-three-values', section: 'orders', name: 'Three values with a given total', level: 3,
    make(r) {
      const o = again(() => { const [x, p] = tri(r), t = r.int(3 * x[0] + 1, 3 * x[2] - 1), s = []; for (let a = 0; a < 3; a++) for (let b = a; b < 3; b++) for (let c = b; c < 3; c++) if (x[a] + x[b] + x[c] === t) s.push([a, b, c]); return s.length >= 1 && s.length <= 3 ? { x, p, t, s } : null; });
      const { x, p, t, s } = o, ord = z => new Set(z).size === 3 ? 6 : new Set(z).size === 2 ? 3 : 1, val = z => ord(z) * p[z[0]] * p[z[1]] * p[z[2]], tot = sum(s.map(val));
      let chk = 0; for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) for (let c = 0; c < 3; c++) if (x[a] + x[b] + x[c] === t) chk += p[a] * p[b] * p[c]; must(near(chk, tot));
      return {
        q: `${table(x, p)} Three independent values are chosen. Find the probability that their total is ${t}.`,
        a: num(tot),
        steps: [
          T(`Sets that add to ${t}: ${s.map(z => z.map(i => x[i]).join(', ')).join('; ')}`, 'Work up from the smallest value, so that no set is missed.'),
          ...s.map(z => M(`${ord(z) === 1 ? '' : ord(z) + '\\times'}${z.map(i => num(p[i])).join('\\times')}=${num(val(z))}`, `${z.map(i => x[i]).join(', ')} can come in ${ord(z)} order${ord(z) > 1 ? 's' : ''}.`)),
          M(s.length > 1 ? `${s.map(z => num(val(z))).join('+')}=${num(tot)}` : `${PP('\\text{total }' + t)}=${num(tot)}`, s.length > 1 ? 'Add the sets, because no two of them can happen together.' : 'This is the only set, so nothing needs to be added.')
        ]
      };
    }
  },
  {
    id: 'prob-remainders', section: 'orders', name: 'Sum of two numbers is a multiple', level: 3,
    make(r) {
      const m = r.pick([3, 5, 6, 7]), k = r.int(4, 20), N = m * k, s = r.int(0, m - 1), pairs = []; for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) if ((a + b) % m === s) pairs.push([a, b]); must(pairs.length === m);
      return {
        q: `Two whole numbers from 1 to ${N} are chosen at random, and they may be the same. Determine the probability that their sum ${s ? `leaves remainder ${s} when divided by ${m}` : `is a multiple of ${m}`}.`,
        a: `$\\frac{1}{${m}}$`,
        steps: [
          T(`${N} is a multiple of ${m}, so each remainder from 0 to ${m - 1} has ${k} numbers. Each remainder has probability $\\frac{1}{${m}}$.`, `Only the remainder after dividing by ${m} matters.`),
          T(`Remainders that work: ${pairs.map(z => `(${z.join(', ')})`).join(', ')}`, `They must add to ${s}${s === m - 1 ? '' : ` or ${s + m}`}. The order matters.`),
          M(`${m}\\times\\frac{1}{${m}}\\times\\frac{1}{${m}}=\\frac{1}{${m}}`, `There are ${m} pairs, and each has the same probability.`)
        ]
      };
    }
  },
  {
    id: 'prob-bag', section: 'trees', name: 'Two choices without replacement', level: 1,
    make(r) {
      const a = r.int(3, 9), b = r.int(3, 9), n = a + b, d = n * (n - 1), one = 2 * a * b, none = a * (a - 1), al = d - none; must(near(one / d + none / d + b * (b - 1) / d, 1));
      return {
        q: `A bag holds ${a} red and ${b} green counters. Two are taken at random without replacement. Find the probability of (a) one of each colour, (b) at least one green.`,
        a: `(a) $${fr(one, d)}$, (b) $${fr(al, d)}$`,
        steps: [
          M(`${raw(a, n)}\\times${raw(b, n - 1)}+${raw(b, n)}\\times${raw(a, n - 1)}=${fr(one, d)}`, `Red then green, or green then red. Only ${n - 1} counters are left for the second.`),
          M(`1-${raw(a, n)}\\times${raw(a - 1, n - 1)}=${fr(al, d)}`, 'At least one green is the opposite of both red.')
        ]
      };
    }
  },
  {
    id: 'prob-last-sets', section: 'trees', name: 'A match that stops early', level: 2,
    make(r) {
      const p = r.pick([0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), q = +(1 - p).toFixed(1), n = r.int(2, 3), lost = 4 - n, win = 1 - q ** n, first = p; must(near(win, n === 2 ? p + q * p : p + q * p + q * q * p));
      return {
        q: `Mia and Noah play sets until one of them has won four. Mia has won 3 sets and Noah has won ${lost}. Mia wins each set with probability ${p}, independently. Determine the probability that (a) Mia wins the match, (b) she needed more than one more set, given that she won the match.`,
        a: `(a) ${num(win)}, (b) ${sf((win - first) / win)}`,
        steps: [
          T(`Mia wins with ${n === 2 ? 'M or NM' : 'M, NM or NNM'}. Noah wins only with ${'N'.repeat(n)}.`, `Mia needs one more set and Noah needs ${n}. The match stops at once when either happens.`),
          M(`1-${q}^${n}=${num(win)}`, 'Noah has only one path, so subtract it. Adding the paths for Mia gives the same.'),
          M(`${num(win)}-${p}=${num(win - first)}`, 'She won, but not at the first set.'),
          M(`\\frac{${num(win - first)}}{${num(win)}}=${sf((win - first) / win)}`, 'Both over given. The given fact is that Mia won.')
        ]
      };
    }
  },
  {
    id: 'prob-until', section: 'trees', name: 'Stop at the first success', level: 2,
    make(r) {
      const p = [r.int(2, 5), r.int(3, 7), r.int(4, 8)].map(v => v / 10), q = p.map(v => +(1 - v).toFixed(1)), second = q[0] * p[1], win = 1 - q[0] * q[1] * q[2]; must(near(win, p[0] + second + q[0] * q[1] * p[2]));
      return {
        q: `A student may take a test at most three times and stops after passing. The probabilities of passing are ${p[0]} on the first attempt, ${p[1]} on the second if it is needed, and ${p[2]} on the third if it is needed. Find the probability that the student (a) passes on the second attempt, (b) passes in the end.`,
        a: `(a) ${num(second)}, (b) ${num(win)}`,
        steps: [
          M(`${q[0]}\\times${p[1]}=${num(second)}`, 'Fail, then pass.'),
          M(`1-${q[0]}\\times${q[1]}\\times${q[2]}=${num(win)}`, 'The only way not to pass is to fail all three.')
        ]
      };
    }
  },
  {
    id: 'prob-rounds', section: 'trees', name: 'Rounds that may go on forever', level: 3,
    make(r) {
      const [a, b] = again(() => { const a = r.int(1, 6), b = r.int(1, 6); return a + b < 9 && a !== b ? [a, b] : null; }), g = 10 - a - b, P = a / (a + b); let s = 0; for (let i = 0; i < 400; i++) s += (g / 10) ** i * a / 10; must(near(s, P));
      return {
        q: `In each round, team A wins the game with probability ${a / 10} and team B wins it with probability ${b / 10}. Otherwise another round is played in the same way. Find the probability that team A wins in the end.`,
        a: `$${fr(a, a + b)}$`,
        steps: [
          M(`1-${a / 10}-${b / 10}=${g / 10}`, 'The probability that nobody wins a round, so another is needed.'),
          M(`${a / 10}+${g / 10}\\times${a / 10}+${g / 10}^2\\times${a / 10}+\\cdots`, 'A wins in round 1, or round 2, or round 3 and so on.'),
          M(`\\frac{${a / 10}}{1-${g / 10}}=${fr(a, a + b)}`, 'Sum to infinity of a geometric series.')
        ]
      };
    }
  },
  {
    id: 'prob-venn-two', section: 'venn', name: 'Venn diagram with an unknown', level: 2,
    make(r) {
      const x = r.int(2, 9), k = r.int(2, 4), b = r.int(2, 12), n = r.int(3, 20), N = x + k * x + b + n, c = r.pick(CONTEXT), A = k * x + b, w = ['', '', 'Twice', 'Three times', 'Four times'][k];
      return {
        q: `Of ${N} people, ${b} ${c[2]} and also ${c[3]}, and ${n} do neither. ${w} as many only ${c[2]} as only ${c[3]}. A person is chosen at random. Find the probability that they ${c[2]}.`,
        a: `$${fr(A, N)}$`,
        steps: [
          T(`Regions: overlap ${b}, outside ${n}, and $x$ and $${k}x$ for the two “only” regions.`, 'Call the smaller unknown region $x$.'),
          M(`${k}x+${b}+x+${n}=${N}\\ \\Rightarrow\\ x=${x}`, 'The four regions make the whole group.'),
          M(`\\frac{${k}\\times${x}+${b}}{${N}}=${raw(A, N)}${same(A, N)}`, 'The whole circle includes the overlap.')
        ]
      };
    }
  },
  {
    id: 'prob-venn-three', section: 'venn', name: 'Venn diagram with three groups', level: 3,
    make(r) {
      const x = r.int(2, 7), ab = r.int(1, 8), bc = r.int(1, 8), ac = r.int(1, 8), a = r.int(2, 12), b = r.int(2, 12), c = r.int(2, 12), n = r.int(0, 8), N = x + ab + bc + ac + a + b + c + n;
      const A = a + ab + ac + x, B = b + ab + bc + x, C = c + ac + bc + x, AB = ab + x, BC = bc + x, AC = ac + x, k = A + B + C - AB - BC - AC; must(k + x + n === N);
      return {
        q: `Of ${N} pupils, ${A} play football, ${B} play netball and ${C} play cricket. ${AB} play football and netball, ${BC} play netball and cricket, and ${AC} play football and cricket. ${n ? `${n} play none of them.` : 'Every pupil plays at least one.'} How many play all three?`,
        a: `${x} pupils play all three.`,
        steps: [
          T(`Let $x$ play all three. The pair regions are $${AB}-x$, $${BC}-x$ and $${AC}-x$.`, 'Each pair total includes the people in the middle.'),
          T(`The “only” regions are $x${sg(A - AB - AC)}$, $x${sg(B - AB - BC)}$ and $x${sg(C - AC - BC)}$.`, 'From each circle, take away its two pair regions and the middle.'),
          M(`x+${k + n}=${N}\\ \\Rightarrow\\ x=${x}`, `All eight regions add to ${N}${n ? `, including the ${n} outside` : ''}.`)
        ]
      };
    }
  },
  {
    id: 'prob-table', section: 'given', name: 'Conditional probability from a table', level: 1,
    make(r) {
      const a = r.int(8, 40), b = r.int(8, 40), c = r.int(8, 40), d = r.int(8, 40), N = a + b + c + d, row = r.pick([true, false]), den = row ? a + b : a + c;
      return {
        q: `A survey asked adults and children whether they can swim. Adults: ${a} can, ${b} cannot. Children: ${c} can, ${d} cannot. One person is chosen at random. Find the probability that ${row ? 'the person can swim, given that the person is an adult' : 'the person is an adult, given that the person can swim'}.`,
        a: `$${fr(a, den)}$`,
        steps: [
          M(row ? `${a}+${b}=${den}` : `${a}+${c}=${den}`, `The known fact is “${row ? 'an adult' : 'can swim'}”. Only these people count, not all ${N}.`),
          M(`${raw(a, den)}${same(a, den)}`, `${a} of them are adults who can swim.`)
        ]
      };
    }
  },
  {
    id: 'prob-test', section: 'treegiven', name: 'Work back from a test result', level: 2,
    make(r) {
      const p = r.int(2, 45) / 100, s = r.int(80, 98) / 100, f = r.int(2, 15) / 100, neg = r.pick([true, false]), a = neg ? p * (1 - s) : p * s, b = neg ? (1 - p) * (1 - f) : (1 - p) * f, ans = a / (a + b), S = num(neg ? 1 - s : s), G = num(neg ? 1 - f : f), res = neg ? 'negative' : 'positive'; must(ans > 0 && ans < 1);
      return {
        q: `${num(100 * p)}% of the parts made by a machine are faulty. A test is positive for ${num(100 * s)}% of faulty parts and for ${num(100 * f)}% of good parts. A part tests ${res}. Determine the probability that it is faulty.`,
        a: `${sf(ans)}`,
        steps: [
          M(`${PP(`\\text{faulty and ${res}}`)}=${num(p)}\\times${S}=${num(a)}`, 'The path you want.'),
          M(`${PP(`\\text{good and ${res}}`)}=${num(1 - p)}\\times${G}=${num(b)}`, `The other way for a part to test ${res}.`),
          M(`\\frac{${num(a)}}{${num(a)}+${num(b)}}=${sf(ans)}`, `Both over given. The bottom is the total probability of testing ${res}.`)
        ]
      };
    }
  },
  {
    id: 'prob-unknown-p', section: 'treegiven', name: 'Estimate an unknown proportion', level: 3,
    make(r) {
      const s = r.int(80, 98) / 100, f = r.int(2, 15) / 100, p0 = r.int(10, 60) / 100, t = +(s * p0 + f * (1 - p0)).toFixed(2), p = (t - f) / (s - f); must(p > 0 && p < 1 && near(s * p + f * (1 - p), t));
      return {
        q: `A test is positive for ${num(100 * s)}% of animals with a disease and for ${num(100 * f)}% of animals without it. In a large sample from a region, ${num(100 * t)}% test positive. Determine an estimate for the proportion of animals in the region that have the disease.`,
        a: `About ${Math.round(100 * p)}% (${sf(p)})`,
        steps: [
          M(`${num(s)}p+${num(f)}(1-p)=${num(t)}`, 'Let $p$ be the proportion with the disease. The two positive paths add to the total.'),
          M(`${num(s - f)}p=${num(t - f)}\\ \\Rightarrow\\ p=${sf(p)}`, 'Expand and collect the terms in $p$.'),
          T(`About ${Math.round(100 * p)}% of the animals in the region have the disease.`, 'Say “about”, because the total came from a sample.')
        ]
      };
    }
  },
  {
    id: 'prob-given-total', section: 'cases', name: 'Condition on a total', level: 3,
    make(r) {
      const o = again(() => { const [x, p] = tri(r), t = r.int(2 * x[0] + 1, 2 * x[2] - 1), L = []; for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) if (x[a] + x[b] >= t) L.push([a, b]); const e = L.filter(z => z[0] === z[1]); return L.length > 2 && L.length < 8 && e.length ? { x, p, t, L, e } : null; });
      const { x, p, t, L, e } = o, f = z => p[z[0]] * p[z[1]], bot = sum(L.map(f)), top = sum(e.map(f)), A = Math.round(100 * top), B = Math.round(100 * bot); must(near(A / 100, top) && near(B / 100, bot) && top < bot);
      return {
        q: `${table(x, p)} Two independent values are chosen. Given that their total is at least ${t}, find the probability that they are equal.`,
        a: `$${fr(A, B)}$`,
        steps: [
          T(`Total at least ${t}: ${L.map(([a, b]) => `(${x[a]}, ${x[b]})`).join(', ')}`, 'First list everything that fits the given fact, with both orders.'),
          M(`${L.map(z => num(f(z))).join('+')}=${num(bot)}`, 'Multiply for each pair and add. This is the bottom.'),
          M(`${e.length > 1 ? e.map(z => num(f(z))).join('+') + '=' : ''}${num(top)}`, `On that list, the equal ${e.length > 1 ? 'pairs are' : 'pair is'} ${e.map(z => `(${x[z[0]]}, ${x[z[1]]})`).join(' and ')}.`),
          M(`\\frac{${num(top)}}{${num(bot)}}=${fr(A, B)}`, 'Both over given.')
        ]
      };
    }
  },
  {
    id: 'prob-cards', section: 'cases', name: 'Numbers made from cards', level: 3,
    make(r) {
      const o = again(() => { const s = new Set(); while (s.size < 6) s.add(r.int(1, 9)); const d = [...s].sort((a, b) => a - b), i = r.int(1, 4), j = again(() => { const k = r.int(0, 5); return k !== i ? k : null; }); const x = d.filter(v => v > d[i]).length, y = d.filter(v => v > d[j] && v !== d[i]).length; return x && y ? { d, a: d[i], b: d[j], x, y } : null; });
      const { d, a, b, x, y } = o, lim = 10 * a + b; let n = 0, m = 0; for (const p of d) for (const q of d) if (p !== q) { if (10 * p + q > lim) n++; if (p >= a) m++; } must(n === 5 * x + y && m === 5 * (x + 1));
      return {
        q: `Cards numbered ${d.join(', ')} are shuffled and two are placed side by side to make a two-digit number. (a) Find the probability that it is greater than ${lim}. (b) Given that its first digit is at least ${a}, find the probability that it is greater than ${lim}.`,
        a: `(a) $${fr(n, 30)}$, (b) $${fr(n, m)}$`,
        steps: [
          M(`\\text{first digit more than }${a}:\\ ${raw(x, 6)}`, 'Then the second digit does not matter.'),
          M(`\\text{first digit }${a}\\text{, second more than }${b}:\\ \\frac16\\times${raw(y, 5)}=${raw(y, 30)}`, `The card ${a} has been used, so 5 cards are left.`),
          M(`${raw(5 * x, 30)}+${raw(y, 30)}=${raw(n, 30)}${same(n, 30)}`, 'The two cases cannot both happen, so add.'),
          M(`${raw(n, 30)}\\div${raw(x + 1, 6)}=${fr(n, m)}`, `Every number over ${lim} starts with at least ${a}. So “both” is the answer to (a).`)
        ]
      };
    }
  },
  {
    id: 'prob-two-people', section: 'two', name: 'Two people, with a condition', level: 3,
    make(r) {
      const a = r.int(4, 14), b = r.int(3, 12), k = r.int(2, 8), n = r.int(3, 12), N = a + b + k + n, A = a + k, bot = A * (N - A), top = a * b + k * n; must(top < bot && top === bot - a * n - k * b);
      return {
        q: `Of ${N} students, ${a} play only the piano, ${b} play only the guitar, ${k} play both and ${n} play neither. Two different students are chosen at random. Given that exactly one of them plays the piano, determine the probability that exactly one of them plays the guitar.`,
        a: `$${fr(top, bot)}$`,
        steps: [
          M(`${PP('\\text{exactly one piano}')}=2\\times${raw(A, N)}\\times${raw(N - A, N - 1)}=${raw(2 * bot, N * (N - 1))}`, `${A} play the piano and ${N - A} do not. Double for the two orders.`),
          T('Exactly one piano and exactly one guitar: “piano only” with “guitar only”, or “both” with “neither”.', 'Check every pair of regions.'),
          M(`2\\times\\left(${raw(a, N)}\\times${raw(b, N - 1)}+${raw(k, N)}\\times${raw(n, N - 1)}\\right)=${raw(2 * top, N * (N - 1))}`, 'Double again, because each pair can come in two orders.'),
          M(`${raw(2 * top, N * (N - 1))}\\div${raw(2 * bot, N * (N - 1))}=${raw(top, bot)}${same(top, bot)}`, 'Both over given.')
        ]
      };
    }
  },
  {
    id: 'prob-model', section: 'model', name: 'The effect of a better assumption', level: 2,
    make(r) {
      const p = r.int(3, 8) / 10, up = r.pick([true, false]), d = r.pick([0.1, 0.15]), q = +(p + (up ? d : -d)).toFixed(2); must(q > 0 && q < 1 && (p * q > p * p) === up);
      const [who, why] = up ? ['a success makes a player more confident', 'more'] : ['a player gets tired after a success', 'less'];
      return {
        q: `A model says that a player succeeds with probability ${p} on each attempt, independently. (a) Find the probability of two successes in a row. (b) In fact ${who}, and the probability of success after a success is ${q}. Find the new probability, and say how the model was wrong.`,
        a: `(a) ${num(p * p)}, (b) ${num(p * q)}. The model's answer was too ${up ? 'low' : 'high'}.`.replace("'", '’'),
        steps: [
          M(`${p}\\times${p}=${num(p * p)}`, 'Independent, so multiply the same probability twice.'),
          M(`${p}\\times${q}=${num(p * q)}`, 'The second branch now depends on the first.'),
          T(`A second success is ${why} likely than the model says, so the model’s answer was too ${up ? 'low' : 'high'}.`, 'Follow the change along the path.')
        ]
      };
    }
  }
];
function sg(n) { return n ? (n > 0 ? '+' : '-') + Math.abs(n) : ''; }
