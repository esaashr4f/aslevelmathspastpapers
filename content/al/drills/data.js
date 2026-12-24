// Fresh-number practice for "Data and the large data set".
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
const num = x => String(+x.toFixed(6));
// 3 s.f. with its zeros (5.00), or the exact value if it is short
const sf = (x, n = 3) => { const v = +(x * (1 + 1e-12)).toPrecision(n); return Math.abs(v - x) < 1e-9 || Math.abs(x) >= 100 ? String(v) : (x * (1 + 1e-12)).toPrecision(n); };
const sum = (a, f = v => v) => a.reduce((s, v, i) => s + f(v, i), 0);
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const again = (f, n = 2000) => { for (let i = 0; i < n; i++) { const o = f(); if (o) return o; } throw Error('no numbers found'); };
const med = a => a.length % 2 ? a[(a.length - 1) / 2] : (a[a.length / 2 - 1] + a[a.length / 2]) / 2;
const quart = a => { const h = Math.floor(a.length / 2); return [med(a.slice(0, h)), med(a), med(a.slice(-h))]; };
const sorted = (r, n, lo, hi) => Array.from({ length: n }, () => r.int(lo, hi)).sort((a, b) => a - b);
const big = n => String(n).replace(/\B(?=(\d{3})+$)/g, '\\,');

const LISTS = [['The masses, in grams, of some eggs', 'g', 45, 75], ['The times, in minutes, that some runners took', 'minutes', 21, 48], ['The heights, in cm, of some seedlings', 'cm', 4, 32], ['The numbers of books borrowed on some days', 'books', 12, 60]];
const GROUPS = [['journey times', 'minutes', 'people'], ['parcel masses', 'kg', 'parcels'], ['call lengths', 'minutes', 'calls'], ['leaf lengths', 'cm', 'leaves']];
const TOWNS = ['Ashford Vale', 'Brinley', 'Corsham Hill', 'Dunmere', 'Eastcombe', 'Farleigh'];

module.exports = [
  {
    id: 'data-quartiles', section: 'averages', name: 'Median and interquartile range of a list', level: 1,
    make(r) {
      const [what, u, lo, hi] = r.pick(LISTS), n = r.pick([9, 10, 11, 12, 13, 15]), a = sorted(r, n, lo, hi), [q1, m, q3] = quart(a), h = Math.floor(n / 2);
      must(a.length === n && q1 <= m && m <= q3);
      return {
        q: `${what} are, in order, ${a.join(', ')}. Find the median and the interquartile range.`,
        a: `Median ${num(m)} ${u}, interquartile range ${num(q3 - q1)} ${u}`,
        steps: [
          M(`\\tfrac{${n}+1}{2}=${num((n + 1) / 2)}\\ \\Rightarrow\\ \\text{median}=${num(m)}`, n % 2 ? 'With an odd number of values, this is the position of the middle one.' : 'There are two middle values. The median is halfway between them.'),
          M(`Q_1=${num(q1)},\\qquad Q_3=${num(q3)}`, `These are the medians of the lowest ${h} values and the highest ${h} values.`),
          M(`\\text{IQR}=${num(q3)}-${num(q1)}=${num(q3 - q1)}`, 'Upper quartile minus lower quartile.')
        ]
      };
    }
  },
  {
    id: 'data-list-sd', section: 'spread', name: 'Standard deviation of a short list', level: 1,
    make(r) {
      const [a, m] = again(() => { const v = Array.from({ length: 5 }, () => r.int(1, 20)), t = sum(v); return t % 5 === 0 && new Set(v).size > 2 ? [v, t / 5] : null; });
      const sq = sum(a, v => v * v), va = sq / 5 - m * m; must(near(va, sum(a, v => (v - m) ** 2) / 5) && va > 0);
      return {
        q: `Without using the statistics menu, find the mean and the standard deviation of ${a.join(', ')}.`,
        a: `Mean ${m}, standard deviation ${sf(Math.sqrt(va))}`,
        steps: [
          M(`\\bar x=\\frac{${sum(a)}}{5}=${m}`, 'Total divided by how many.'),
          M(`\\sum x^2=${a.map(v => v + '^2').join('+')}=${sq}`, 'Square each value first, then add.'),
          M(`\\sigma=\\sqrt{\\frac{${sq}}{5}-${m}^2}=\\sqrt{${num(va)}}=${sf(Math.sqrt(va))}`, 'Mean of the squares minus the square of the mean, then the square root.')
        ]
      };
    }
  },
  {
    id: 'data-totals', section: 'spread', name: 'Standard deviation from totals', level: 1,
    make(r) {
      const n = r.pick([10, 20, 25, 40, 50]), mean = r.int(80, 400) / 10, sx = Math.round(n * mean), m = sx / n, sxx = Math.round(n * (m * m + (r.int(15, 60) / 10) ** 2)), v = sxx / n - m * m; must(v > 0);
      return {
        q: `For ${n} values of $x$, $\\sum x=${sx}$ and $\\sum x^2=${sxx}$. Find the mean and the standard deviation.`,
        a: `Mean ${sf(m)}, standard deviation ${sf(Math.sqrt(v))}`,
        steps: [
          M(`\\bar x=\\frac{${sx}}{${n}}=${num(m)}`, 'Total divided by the number of values.'),
          M(`\\sigma=\\sqrt{\\frac{${sxx}}{${n}}-${num(m)}^2}=\\sqrt{${num(v)}}`, 'Mean of the squares minus the square of the mean.'),
          M(`\\sigma=${sf(Math.sqrt(v))}\\ \\text{(3 s.f.)}`, 'Round only at the end.')
        ]
      };
    }
  },
  {
    id: 'data-combine', section: 'spread', name: 'Combine two groups', level: 3,
    make(r) {
      const n = r.int(2, 9) * 5, k = r.int(2, 9) * 5, a = r.int(20, 60), b = a + r.nz(-10, 10), s = r.int(2, 9), t = r.int(2, 9), N = n + k;
      const S = n * a + k * b, Q = n * (s * s + a * a) + k * (t * t + b * b), m = S / N, v = Q / N - m * m; must(v > 0 && m > Math.min(a, b) && m < Math.max(a, b));
      return {
        q: `A group of ${n} students has mean mark ${a} and standard deviation ${s}. Another ${k} students have mean ${b} and standard deviation ${t}. Find the mean and standard deviation for all ${N} students.`,
        a: `Mean ${sf(m)}, standard deviation ${sf(Math.sqrt(v))}`,
        steps: [
          M(`\\sum x=${n}\\times${a}+${k}\\times${b}=${S},\\quad \\bar x=\\frac{${S}}{${N}}=${sf(m, 6)}`, 'Totals can be added. Means cannot.'),
          M(`\\sum x^2=${n}(${s}^2+${a}^2)+${k}(${t}^2+${b}^2)=${Q}`, 'Rearranged formula: $\\sum x^2=n(\\sigma^2+\\bar x^2)$ for each group.'),
          M(`\\sigma=\\sqrt{\\frac{${Q}}{${N}}-\\bar x^2}=\\sqrt{${sf(v, 6)}}=${sf(Math.sqrt(v))}`, 'Use the exact mean. Rounding it first can change the answer a lot.')
        ]
      };
    }
  },
  {
    id: 'data-change', section: 'spread', name: 'Change every value', level: 2,
    make(r) {
      const m = r.int(20, 80), s = r.int(2, 12), k = r.pick([2, 3, 4, 5, 10]), c = r.int(2, 20);
      return {
        q: `A set of values has mean ${m} and standard deviation ${s}. Every value is multiplied by ${k}, and then ${c} is added. Find the new mean and the new standard deviation.`,
        a: `Mean ${k * m + c}, standard deviation ${k * s}`,
        steps: [
          M(`${k}\\times${m}+${c}=${k * m + c}`, 'The mean changes in the same way as each value.'),
          M(`${k}\\times${s}=${k * s}`, `Distances from the mean become ${k} times as long. Adding ${c} moves everything together, so it changes no distance.`)
        ]
      };
    }
  },
  {
    id: 'data-grouped', section: 'grouped', name: 'Mean and standard deviation of grouped data', level: 2,
    make(r) {
      const [what, u, th] = r.pick(GROUPS), w = [r.pick([5, 10]), r.pick([5, 10]), r.pick([5, 10]), r.pick([10, 20])], b = [0]; w.forEach(x => b.push(b[b.length - 1] + x));
      const f = [r.int(4, 15), r.int(12, 30), r.int(12, 30), r.int(3, 14)], x = w.map((_, i) => (b[i] + b[i + 1]) / 2), n = sum(f), S = sum(f, (v, i) => v * x[i]), Q = sum(f, (v, i) => v * x[i] ** 2), m = S / n, v = Q / n - m * m; must(v > 0);
      return {
        q: `The table of ${what}, $x$ ${u}, has these classes. ${f.map((v, i) => `$${b[i]}\\le x<${b[i + 1]}$: ${v} ${th}`).join('; ')}. Estimate the mean and the standard deviation.`,
        a: `Mean ${sf(m)} ${u}, standard deviation ${sf(Math.sqrt(v))} ${u}`,
        steps: [
          M(`\\text{midpoints: }${x.map(num).join(',\\ ')}`, 'The exact values are unknown, so the midpoint stands for each value in a class.'),
          M(`\\bar x=\\frac{\\sum fx}{\\sum f}=\\frac{${num(S)}}{${n}}=${sf(m)}`, 'Enter midpoints and frequencies in 1-Variable statistics.'),
          M(`\\sigma=\\sqrt{\\frac{${num(Q)}}{${n}}-\\bar x^2}=${sf(Math.sqrt(v))}`, 'Read $\\sigma x$ on the calculator, not $sx$.')
        ]
      };
    }
  },
  {
    id: 'data-midpoint', section: 'grouped', name: 'Midpoint and width of a class', level: 1,
    make(r) {
      const a = r.int(1, 8) * 5, w = r.pick([4, 5, 9]), b = a + w, k = r.int(0, 2);
      const [ctx, mid, wid, why] = [
        [`Ages at last birthday are grouped, and one class is "${a} to ${b}".`, (a + b + 1) / 2, w + 1, `Somebody aged ${b} may be almost ${b + 1}, so the class runs from ${a} up to ${b + 1}.`],
        [`Lengths are measured to the nearest cm, and one class is "${a}–${b}".`, (a + b) / 2, w + 1, `The lengths run from ${a - 0.5} up to ${b + 0.5} cm.`],
        [`Test marks are whole numbers, and one class is "${a}–${b}".`, (a + b) / 2, w + 1, `The marks are ${a}, ${a + 1} and so on up to ${b}, which is ${w + 1} different marks.`]][k];
      must(wid > 0);
      return { q: `${ctx} Give the midpoint of the class, and its width for a histogram.`.replace(/"([^"]*)"/, '“$1”'), a: `Midpoint ${num(mid)}, width ${wid}`,
        steps: [T(why, 'First decide what the class can really hold.'), M(`\\text{midpoint}=${num(mid)},\\qquad\\text{width}=${wid}`, 'Halfway between the ends, and the distance between the ends.')] };
    }
  },
  {
    id: 'data-density', section: 'histograms', name: 'Frequency from part of a histogram', level: 2,
    make(r) {
      const [what, u, th] = r.pick(GROUPS), a = r.int(1, 6) * 10, w1 = r.pick([10, 20]), w2 = r.pick([20, 30, 40]), d1 = r.int(8, 30) / 10, d2 = r.int(2, 15) / 10, p = r.int(1, w1 / 2 - 1), q = r.int(2, w2 / 2), lo = a + w1 - p, hi = a + w1 + q;
      const ans = p * d1 + q * d2; must(lo > a && hi < a + w1 + w2);
      return {
        q: `Part of a histogram of ${what} (${u}) has a bar of height ${num(d1)} from ${a} to ${a + w1}, and a bar of height ${num(d2)} from ${a + w1} to ${a + w1 + w2}. The vertical axis is frequency density. Estimate how many ${th} are between ${lo} and ${hi} ${u}.`,
        a: `About ${Math.round(ans)} (${num(ans)})`,
        steps: [
          M(`(${a + w1}-${lo})\\times${num(d1)}=${num(p * d1)}`, 'Area of the piece of the first bar.'),
          M(`(${hi}-${a + w1})\\times${num(d2)}=${num(q * d2)}`, 'Area of the piece of the second bar.'),
          M(`${num(p * d1)}+${num(q * d2)}=${num(ans)}`, 'Area is frequency. This assumes that values are spread evenly inside each class.')
        ]
      };
    }
  },
  {
    id: 'data-area-prob', section: 'histograms', name: 'Probability from a histogram with no scale', level: 2,
    make(r) {
      const w = [r.int(1, 4), r.int(1, 4), r.int(1, 4), r.int(1, 4)], h = w.map(() => r.int(2, 14)), A = w.map((x, i) => x * h[i]), tot = sum(A), i = r.int(0, 3), p = A[i] / tot; must(p > 0 && p < 1);
      const ord = ['first', 'second', 'third', 'fourth'][i];
      return {
        q: `A histogram has no scale on its vertical axis. Its four bars, measured in squares, are ${w.map((x, j) => `$${x}\\times${h[j]}$`).join(', ')} (width × height). An item is chosen at random. Find the probability that it is in the ${ord} class.`,
        a: `$\\frac{${A[i]}}{${tot}}=${sf(p)}$`,
        steps: [
          M(`\\text{areas: }${A.join(',\\ ')}\\qquad\\text{total }${tot}`, 'Area is proportional to frequency, in any units.'),
          M(`\\mathrm{P}=\\frac{${A[i]}}{${tot}}=${sf(p)}`, 'Divide the area of the class by the total area. Never use heights when widths differ.')
        ]
      };
    }
  },
  {
    id: 'data-interpolate', section: 'cumfreq', name: 'Median or percentile from cumulative frequencies', level: 2,
    make(r) {
      const o = again(() => { const f = [r.int(4, 14), r.int(10, 25), r.int(10, 25), r.int(5, 15)], n = sum(f), b = [0, 10, 20, 30, 50], P = r.pick([25, 50, 75, 80, 90]), t = n * P / 100; if (n % 20) return null; let c = 0; for (let i = 0; i < 4; i++) { if (t > c && t <= c + f[i]) return { f, n, b, P, t, c, i }; c += f[i]; } return null; });
      const { f, n, b, P, t, c, i } = o, W = b[i + 1] - b[i], x = b[i] + (t - c) / f[i] * W; let k = 0; const cum = f.map(v => k += v); must(cum[3] === n && x > b[i] && x <= b[i + 1]);
      const nm = P === 50 ? 'median' : P === 25 ? 'lower quartile' : P === 75 ? 'upper quartile' : `${P}th percentile`;
      return {
        q: `A cumulative frequency graph is made of straight lines through $(0,0)$, ${cum.map((v, j) => `$(${b[j + 1]},${v})$`).join(', ')}. Estimate the ${nm}.`,
        a: `About ${sf(x)}`,
        steps: [
          M(`${num(P / 100)}\\times${n}=${num(t)}`, `Find ${P}% of the total. This is the height to go across from.`),
          T(`${num(t)} is between ${c} and ${c + f[i]}, so the value is between ${b[i]} and ${b[i + 1]}.`, 'Find which line you meet.'),
          M(`${b[i]}+\\frac{${num(t)}-${c}}{${f[i]}}\\times${W}=${sf(x)}`, `Go that fraction of the way across the class, which is ${W} wide.`)
        ]
      };
    }
  },
  {
    id: 'data-same-top', section: 'cumfreq', name: 'Match the number at the top end', level: 2,
    make(r) {
      const A = r.int(6, 12) * 20, miss = r.int(3, 18), B = A - miss, top = r.int(5, 30), cut = r.int(60, 80);
      const ra = A - top, rb = B - top; must(ra > 0 && rb > 0 && A - ra === B - rb);
      return {
        q: `${A} students took test 1 and ${B} took test 2. On the cumulative frequency graph for test 1, the reading at mark ${cut} is ${ra}. Students above mark ${cut} get a distinction. The same number of distinctions must be given for test 2. At what cumulative frequency should you read the boundary on the graph for test 2?`,
        a: `${rb}`,
        steps: [
          M(`${A}-${ra}=${top}`, 'Everybody above the boundary is counted from the total down.'),
          M(`${B}-${top}=${rb}`, 'Leave the same number above the boundary on test 2. Then go across from this height and read down.')
        ]
      };
    }
  },
  {
    id: 'data-iqr-rule', section: 'outliers', name: 'Outliers with the quartile rule', level: 1,
    make(r) {
      const q1 = r.int(20, 60), iqr = r.int(4, 15) * 2, q3 = q1 + iqr, L = q1 - 1.5 * iqr, U = q3 + 1.5 * iqr, hi = Math.round(U) + r.nz(-6, 6), lo = Math.round(L) + r.nz(-6, 6), oh = hi > U, ol = lo < L; must(hi !== U && lo !== L);
      return {
        q: `A set of temperatures, in °F, has $Q_1=${q1}$ and $Q_3=${q3}$. The lowest is $${lo}$ and the highest is $${hi}$. Use the quartiles to decide whether each of these two values is an outlier.`,
        a: `Lowest: ${ol ? 'an outlier' : 'not an outlier'}. Highest: ${oh ? 'an outlier' : 'not an outlier'}. (Limits $${num(L)}$ and $${num(U)}$)`,
        steps: [
          M(`1.5\\times\\text{IQR}=1.5\\times${iqr}=${num(1.5 * iqr)}`, 'The IQR is upper quartile minus lower quartile.'),
          M(`${q1}-${num(1.5 * iqr)}=${num(L)},\\qquad ${q3}+${num(1.5 * iqr)}=${num(U)}`, 'Go down from $Q_1$ and up from $Q_3$.'),
          M(`${lo}${ol ? '<' : '>'}${num(L)},\\qquad ${hi}${oh ? '>' : '<'}${num(U)}`, 'Compare both ends with the limits, then state the conclusion for each.')
        ]
      };
    }
  },
  {
    id: 'data-two-rules', section: 'outliers', name: 'Discuss an outlier with both rules', level: 3,
    make(r) {
      const o = again(() => { const m = r.int(30, 70), s = r.int(30, 90) / 10, q1 = m - r.int(20, 80) / 10, q3 = m + r.int(20, 80) / 10, v = r.int(m + 4, m + 30), A = m + 2 * s, B = q3 + 1.5 * (q3 - q1); return Math.abs(v - A) > 0.15 && Math.abs(v - B) > 0.15 && Math.abs(A - B) > 0.5 ? { m, s, q1, q3, v, A, B } : null; });
      const { m, s, q1, q3, v, A, B } = o, a = v > A, b = v > B, say = z => z ? 'is' : 'is not';
      return {
        q: `Some data have mean ${m}, standard deviation ${num(s)}, lower quartile ${num(q1)} and upper quartile ${num(q3)}. Discuss whether a value of ${v} is an outlier.`,
        a: a === b ? `${v} ${say(a)} an outlier by either rule.` : `The rules disagree, so it depends on the definition. ${v} ${say(a)} an outlier by the standard deviation rule, and ${say(b)} by the quartile rule.`,
        steps: [
          M(`${m}+2\\times${num(s)}=${num(A)}`, `${v} is ${a ? 'above' : 'below'} this limit, so it ${say(a)} an outlier by the standard deviation rule.`),
          M(`${num(q3)}+1.5\\times(${num(q3)}-${num(q1)})=${num(B)}`, `${v} is ${b ? 'above' : 'below'} this limit, so it ${say(b)} an outlier by the quartile rule.`),
          T(a === b ? 'Both rules give the same decision.' : 'The two rules give different decisions, so it depends on the definition used.', 'Finish with a conclusion that uses both results.')
        ]
      };
    }
  },
  {
    id: 'data-regression', section: 'scatter', name: 'Use a regression line sensibly', level: 1,
    make(r) {
      const lo = r.int(1, 3), hi = lo + r.int(6, 9), k = r.int(11, 39) / 10, c = r.int(30, 60), inside = r.pick([true, false]), x = inside ? r.int(lo + 1, hi - 1) : hi + r.int(4, 12), y = c + k * x; must(inside === (x > lo && x < hi));
      return {
        q: `For some students, the regression line of test mark $m$ on hours of revision $h$ is $m=${c}+${num(k)}h$. The data had values of $h$ from ${lo} to ${hi}. Interpret ${num(k)}. Estimate the mark for ${x} hours, and say whether the estimate is reliable.`,
        a: `About ${num(k)} more marks for each extra hour, on average. ${num(y)} marks. ${inside ? 'Fairly reliable, because' : 'Not reliable, because'} ${x} hours is ${inside ? 'inside' : 'outside'} the range of the data.`,
        steps: [
          T(`For each extra hour of revision, the mark is about ${num(k)} higher on average.`, 'The gradient is the change in $m$ when $h$ goes up by 1.'),
          M(`m=${c}+${num(k)}\\times${x}=${num(y)}`, 'Put the number of hours into the equation.'),
          T(`${x} is ${inside ? 'between' : 'not between'} ${lo} and ${hi}, so this is ${inside ? 'interpolation. It is fairly reliable.' : 'extrapolation. The pattern may not continue, so it is not reliable.'}`, 'Compare the value with the range of the data.')
        ]
      };
    }
  },
  {
    id: 'data-sum-line', section: 'shares', name: 'Use the line x + y = k', level: 2,
    make(r) {
      const k = r.int(12, 18) * 5, x1 = r.int(5, 20), x2 = r.int(35, 55), e = r.pick([1, 2]), y1 = k + e - x1, y2 = k - e - x2, X = r.int(2, 12), Y = r.int(3, 20); must((x1 + y1 + x2 + y2) / 2 === k && y2 > 0 && X + Y < k - 20);
      return {
        q: `For many towns, $x\\%$ of households shop mainly by car and $y\\%$ mainly on foot. Most points are near a line $x+y=k$, and two typical points are $(${x1},${y1})$ and $(${x2},${y2})$. Town A is at $(${X},${Y})$. Estimate $k$. Hence estimate the percentage of households in a typical town that shop mainly in some other way. Find this percentage for town A.`,
        a: `$k\\approx${k}$; about ${100 - k}% in a typical town; ${100 - X - Y}% in town A`,
        steps: [
          M(`${x1}+${y1}=${k + e},\\quad ${x2}+${y2}=${k - e},\\quad k\\approx${k}`, 'Add the coordinates of each typical point.'),
          M(`100-${k}=${100 - k}`, 'All the households make 100%, so the rest is 100 minus your value of $k$.'),
          M(`100-(${X}+${Y})=${100 - X - Y}`, 'Use the total of both axes for town A.')
        ]
      };
    }
  },
  {
    id: 'data-share', section: 'shares', name: 'Compare numbers and proportions', level: 1,
    make(r) {
      const [A, B] = again(() => { const a = [r.int(120, 400) * 1000, r.int(5, 18)], b = [r.int(20, 90) * 1000, r.int(20, 40)], x = [a[0], Math.round(a[0] * a[1] / 100) + r.int(1, 90)], y = [b[0], Math.round(b[0] * b[1] / 100) + r.int(1, 90)]; return x[1] > y[1] && x[1] / x[0] < y[1] / y[0] ? [x, y] : null; });
      const p = 100 * A[1] / A[0], q = 100 * B[1] / B[0]; must(p < q);
      const s = r.int(0, 1), P = s ? [B, A] : [A, B];
      return {
        q: `In area J, ${big(P[0][1]).replace(/\\,/g, ' ')} of ${big(P[0][0]).replace(/\\,/g, ' ')} workers go to work by bus. In area K it is ${big(P[1][1]).replace(/\\,/g, ' ')} of ${big(P[1][0]).replace(/\\,/g, ' ')}. In which area is a worker more likely to go by bus?`,
        a: `Area ${s ? 'J' : 'K'}: ${sf(q)}% against ${sf(p)}%`,
        steps: [
          M(`\\text{J: }\\frac{${big(P[0][1])}}{${big(P[0][0])}}=${sf(s ? q : p)}\\%`, 'Divide by the number of workers in the same area.'),
          M(`\\text{K: }\\frac{${big(P[1][1])}}{${big(P[1][0])}}=${sf(s ? p : q)}\\%`, 'Do the same for the other area.'),
          T(`Area ${s ? 'J' : 'K'}, because a higher proportion of its workers go by bus.`, `Area ${s ? 'K' : 'J'} has more bus users, but only because it has far more workers.`)
        ]
      };
    }
  },
  {
    id: 'data-growth', section: 'tables', name: 'Largest increase or largest percentage increase', level: 2,
    make(r) {
      const o = again(() => { const a = [r.int(40, 90) * 100, 0], b = [r.int(6, 15) * 100, 0]; a[1] = a[0] + r.int(8, 25) * 50; b[1] = b[0] + r.int(4, 16) * 50; const p = (a[1] - a[0]) / a[0], q = (b[1] - b[0]) / b[0]; return a[1] - a[0] > b[1] - b[0] && q > p * 1.2 ? [a, b, 100 * p, 100 * q] : null; });
      const [a, b, p, q] = o, [m, n] = r.pick([[0, 1], [2, 3], [4, 5], [1, 4]]).map(i => TOWNS[i]);
      return {
        q: `The number of children aged 0 to 4 rose from ${a[0]} to ${a[1]} in ${m}, and from ${b[0]} to ${b[1]} in ${n}. Find each percentage increase. Which town needs more extra nursery places?`,
        a: `${m} ${sf(p)}%, ${n} ${sf(q)}%. ${m} needs more extra places, because its increase in number is larger (${a[1] - a[0]}).`,
        steps: [
          M(`\\frac{${a[1]}-${a[0]}}{${a[0]}}\\times100=${sf(p)}\\%`, `${m}: the change divided by the starting value.`),
          M(`\\frac{${b[1]}-${b[0]}}{${b[0]}}\\times100=${sf(q)}\\%`, `${n}: the same calculation.`),
          T(`${m} needs more extra places: ${a[1] - a[0]} against ${b[1] - b[0]}.`, 'Each child needs a place, so compare numbers and not percentages.')
        ]
      };
    }
  },
  {
    id: 'data-ratio-ranges', section: 'tables', name: 'Find a ratio from percentage ranges', level: 3,
    make(r) {
      const gcd = (a, b) => b ? gcd(b, a % b) : a, p = r.int(1, 4) * 10, q = p + r.int(2, 4) * 10, k = r.pick([2, 3, 4, 5]);
      const D = k * q, C = p, h = gcd(D, C); must(near(p * D, k * q * C));
      return {
        q: `Between two years the number of car journeys, $D$, rose by ${p - 5}% to ${p + 5}%, and the number of bicycle journeys, $C$, rose by ${q - 5}% to ${q + 5}%. The increase in $D$ was about ${k} times the increase in $C$. Estimate the ratio $D:C$ in the first year.`,
        a: `About ${D / h} : ${C / h}`,
        steps: [
          M(`\\text{increases: }${num(p / 100)}D\\text{ and }${num(q / 100)}C`, 'Use the middle of each range. Write the increases, not the new totals.'),
          M(`${num(p / 100)}D=${k}\\times${num(q / 100)}C=${num(k * q / 100)}C`, 'The increase in $D$ is the larger one.'),
          M(`\\frac DC=\\frac{${num(k * q / 100)}}{${num(p / 100)}}=\\frac{${D / h}}{${C / h}}`.replace(/\\frac\{(\d+)\}\{1\}$/, '$1'), 'Divide both sides by $C$ and by the number in front of $D$.')
        ]
      };
    }
  },
  {
    id: 'data-cohort', section: 'lds', name: 'Follow an age group between censuses', level: 2,
    make(r) {
      const [from, to] = r.pick([['5 to 7', ['15', '16 to 17']], ['0 to 4', ['10 to 14', null]], ['10 to 14', ['20 to 24', null]], ['8 to 9', ['18 to 19', null]], ['5 to 9', ['15', '16 to 17', '18 to 19']]]);
      const N = r.int(30, 90) * 100 + r.int(1, 99), bands = to.filter(Boolean), up = r.pick([true, false]), tot = Math.round(N * (up ? 1 + r.int(10, 90) / 100 : 1 - r.int(5, 30) / 100));
      const parts = bands.length === 1 ? [tot] : bands.length === 2 ? [Math.round(tot / 3), tot - Math.round(tot / 3)] : [Math.round(tot / 5), Math.round(2 * tot / 5), tot - Math.round(tot / 5) - Math.round(2 * tot / 5)]; must(sum(parts) === tot && tot !== N);
      const same = Math.round(N * 0.9) + 7;
      return {
        q: `In one area, ${N} people were aged ${from} in 2001. In 2011 the numbers there were: aged ${from}, ${same}; ${bands.map((b, i) => `aged ${b}, ${parts[i]}`).join('; ')}. By how much did the number in the original group change, and what does this suggest?`,
        a: `It ${up ? 'rose' : 'fell'} by ${Math.abs(tot - N)}, so more of these people ${up ? 'arrived than left' : 'left (or died) than arrived'}.`,
        steps: [
          T(`People aged ${from} in 2001 were ${bands.join(' and ')} in 2011.`, `Add 10 to the ages. The figure ${same} is about different people.`),
          bands.length > 1 ? M(`${parts.join('+')}=${tot}`, 'The group is spread over more than one band, so add them.') : M(`\\text{2011 number}=${tot}`, 'One band matches exactly.'),
          M(up ? `${tot}-${N}=${tot - N}` : `${N}-${tot}=${N - tot}`, `The number ${up ? 'rose, so people of this age must have moved in' : 'fell, so some must have left or died'}. This is the net change, so the movement in each direction could be much larger.`)
        ]
      };
    }
  },
  {
    id: 'data-place-outlier', section: 'places', name: 'Use quartiles to check a choice of area', level: 2,
    make(r) {
      const q1 = r.int(130, 160) / 10, q3 = q1 + r.int(15, 35) / 10, U = q3 + 1.5 * (q3 - q1), out = r.pick([true, false]), v = out ? +(U + r.int(5, 50) / 10).toFixed(1) : +(q3 + (U - q3) * r.int(2, 8) / 10).toFixed(1); must(v > q3 && (v > U) === out);
      return {
        q: `Sam thinks that town W is popular with retired people. In W, ${v}% are aged 65 or over. For all the towns in the region, the quartiles of this percentage are ${num(q1)}% and ${num(q3)}%. Use an outlier test to comment.`,
        a: `The limit is ${num(U)}%. ${out ? 'W is above it, so it is a high outlier. This supports Sam.' : 'W is below it, so it is not an outlier. It is above the upper quartile, but so are about a quarter of the towns.'}`,
        steps: [
          M(`${num(q3)}+1.5\\times(${num(q3)}-${num(q1)})=${num(U)}`, 'The upper limit starts from $Q_3$.'),
          T(`${v} is ${out ? 'above' : 'below'} ${num(U)}, so W ${out ? 'is' : 'is not'} an outlier.`, 'Compare with the limit, not with the quartile.'),
          T(out ? 'W has an unusually high percentage of older people, which supports Sam.' : 'The percentage is fairly high, but it is not unusual enough to be strong support for Sam.', 'Finish by commenting on the claim.')
        ]
      };
    }
  }
];
