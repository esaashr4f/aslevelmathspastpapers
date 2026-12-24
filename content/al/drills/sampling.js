// Fresh-number practice for "Sampling".
const M = (w, why) => ({ w, kind: 'math', why });
const T = (w, why) => ({ w, kind: 'text', why });
const must = (ok, msg) => { if (!ok) throw Error(msg || 'check failed'); };
const gcd = (a, b) => b ? gcd(b, a % b) : a;
const frac = (a, b) => { const g = gcd(a, b); return b / g === 1 ? String(a / g) : `\\frac{${a / g}}{${b / g}}`; };
const num = x => String(+x.toFixed(6));
const again = (r, f) => { for (let i = 0; i < 800; i++) { const o = f(); if (o) return o; } throw Error('no numbers found'); };
const pad = (n, d) => String(n).padStart(d, '0');
const list = a => a.length < 2 ? String(a[0]) : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];

const PLACES = [
  { pop: 'students at a college', yes: 'cycle in' },
  { pop: 'members of a sports club', yes: 'also use the gym' },
  { pop: 'households in a village', yes: 'have a water butt', that: 1 },
  { pop: 'trees in a wood', yes: 'show signs of disease', that: 1 },
  { pop: 'staff at a hospital', yes: 'work at weekends' }
];

const STRATA = [
  ['full-time staff', 'part-time staff', 'volunteers'], ['adult members', 'junior members', 'senior members'],
  ['Year 11 pupils', 'Year 12 pupils', 'Year 13 pupils'], ['day visitors', 'weekly visitors', 'season-ticket holders']
];

// [description, method, reason]
const METHODS = [
  r => { const k = r.int(6, 25), s = r.int(1, k); return [`A manager has a list of ${k * r.int(20, 40)} orders. She picks a random number from 1 to ${k}, which is ${s}, and then checks orders ${s}, ${s + k}, ${s + 2 * k} and so on.`, 'systematic', `She takes every ${k}th order after a random start.`]; },
  r => { const a = r.int(20, 60), b = r.int(20, 60); return [`An interviewer stands in a high street and questions passers-by until she has ${a} men and ${b} women.`, 'quota', 'A number is fixed for each group, and it is filled with whoever is available.']; },
  r => { const n = r.int(30, 90); return [`Dan asks the first ${n} people he meets in the canteen.`, 'opportunity', 'He asks whoever is easiest to reach.']; },
  r => { const n = r.int(4, 9), t = r.int(80, 200); return [`A council numbers all ${t} streets in a town, chooses ${n} of them with random numbers, and questions every household in those ${n} streets.`, 'cluster', 'Whole groups are chosen at random, and the other groups are not used at all.']; },
  r => { const n = r.int(30, 80), t = r.int(5, 20) * 100; return [`A school numbers its ${t} pupils from 1 to ${t}, and uses a computer to choose ${n} different numbers at random.`, 'simple random', `Every possible set of ${n} pupils is equally likely.`]; },
  r => { const p = r.int(3, 8) * 5; return [`A company splits its staff into five offices, and chooses $${p}\\%$ of the staff in each office at random.`, 'stratified', 'There is a random sample from every group, in proportion to its size.']; }
];

const AGES = [[5, 7], [8, 9], [10, 14], [16, 17], [18, 19], [20, 24], [25, 29], [65, 74]];
const TOWNS = ['a town', 'a district', 'a city', 'a borough'];

module.exports = [
  {
    id: 'sampling-coins', section: 'random', name: 'Show that a choice is not random', level: 2,
    make(r) {
      const a = r.pick([2, 3, 4, 5]), b = r.pick([3, 4, 5, 6].filter(x => x >= a)), top = a + b, tot = a * b;
      const ways = s => { let w = []; for (let i = 1; i <= a; i++) for (let j = 1; j <= b; j++) if (i + j === s) w.push([i, j]); return w; };
      const s1 = r.pick([2, top]), s2 = s1 === 2 ? 3 : top - 1;
      const w1 = ways(s1), w2 = ways(s2);
      must(w1.length === 1 && w2.length === 2);
      let c = 0; for (let s = 2; s <= top; s++) c += ways(s).length; must(c === tot);
      return {
        q: `One fair spinner is numbered 1 to ${a} and another is numbered 1 to ${b}. The two scores are added to choose one of ${top - 1} people, who are numbered 2 to ${top}. Show that this is not a random choice.`,
        a: `$\\mathrm{P}(${s1})=\\frac{1}{${tot}}$ and $\\mathrm{P}(${s2})=\\frac{2}{${tot}}$. These are not equal, so the choice is not random.`,
        steps: [
          M(`${a}\\times${b}=${tot}\\text{ equally likely results}`, 'Each score on the first spinner can go with each score on the second.'),
          M(`\\mathrm{P}(\\text{total }${s1})=\\frac{1}{${tot}}`, `Only (${w1[0].join(', ')}) gives this total.`),
          M(`\\mathrm{P}(\\text{total }${s2})=\\frac{2}{${tot}}`, `(${w2[0].join(', ')}) and (${w2[1].join(', ')}) both give this total.`),
          T('The probabilities are not equal, so the people are not equally likely to be chosen. The method is not random.', 'Finish with the conclusion. The two values are the evidence for it.')
        ]
      };
    }
  },
  {
    id: 'sampling-repeat', section: 'random', name: 'Use a method that repeats until someone is chosen', level: 1,
    make(r) {
      const [thing, tot] = r.pick([['a fair six-sided dice is thrown twice', 36], ['a fair four-sided dice is thrown twice', 16], ['a fair coin is tossed five times', 32], ['a fair coin is tossed four times', 16], ['a fair eight-sided dice is thrown twice', 64]]);
      const n = r.int(5, tot - 4);
      const left = tot - n; must(left > 0);
      return {
        q: `To choose one of ${n} people, ${thing}, and each person is given a different ordered result. State how many results belong to nobody, what should happen if one of them appears, and the probability that a given person is chosen.`,
        a: `${left} results are not used. If one appears, start again, until a listed result appears. The probability is $\\frac{1}{${n}}$.`,
        steps: [
          M(`${tot}-${n}=${left}`, `There are ${tot} equally likely ordered results, and ${n} of them are given to people.`),
          T('If a result that belongs to nobody appears, repeat until one of the listed results appears.', 'A method must say what to do for every result.'),
          M(`\\mathrm{P}(\\text{a given person})=\\frac{1}{${n}}`, `The ${n} listed results are equally likely, and somebody is always chosen in the end.`)
        ]
      };
    }
  },
  {
    id: 'sampling-digits', section: 'numbers', name: 'Choose a sample with random numbers', level: 1,
    make(r) {
      const N = r.int(12, 60) * 10 + r.int(1, 9), want = 4, seq = [], got = [], notes = [];
      const good = () => again(r, () => { const v = r.int(1, N); return got.includes(v) ? null : v; });
      const plan = r.pick([['g', 'b', 'g', 'r', 'g', 'b', 'g'], ['b', 'g', 'g', 'b', 'r', 'g', 'g'], ['g', 'g', 'b', 'g', 'r', 'g', 'b'], ['b', 'g', 'b', 'g', 'g', 'r', 'g']]);
      for (const k of plan) {
        const v = k === 'g' ? good() : k === 'b' ? r.int(N + 1, 999) : r.pick(got);
        seq.push(pad(v, 3));
        if (got.length === want) continue;
        if (k === 'g') { got.push(v); notes.push(`${pad(v, 3)}: choose member ${v}`); }
        else notes.push(k === 'b' ? `${pad(v, 3)}: ignore, more than ${N}` : `${pad(v, 3)}: ignore, already chosen`);
      }
      must(got.length === want && new Set(got).size === want && got.every(v => v >= 1 && v <= N));
      return {
        q: `A population has ${N} members, numbered 001 to ${N}. Use these random numbers, in order, to choose a sample of ${want}: ${seq.join(', ')}.`,
        a: `Members ${list(got)}`,
        steps: notes.map((w, i) => T(w + '.', i === 0 ? `Compare each number with ${N}, the size of the list.` : /already/.test(w) ? 'Each member can be in the sample only once.' : /more/.test(w) ? 'No member has this number.' : 'It is on the list, and it is new.'))
      };
    }
  },
  {
    id: 'sampling-scale', section: 'vary', name: 'Estimate a number in the population', level: 1,
    make(r) {
      const c = r.pick(PLACES), n = r.pick([20, 25, 40, 50, 80]), k = r.int(6, 40), N = n * k, x = r.int(Math.ceil(n * 0.15), Math.floor(n * 0.8));
      const est = x * k; must(Math.abs(est - x / n * N) < 1e-9);
      return {
        q: `There are ${N} ${c.pop}. In a random sample of ${n} of them, ${x} ${c.yes}. Estimate how many of the ${N} ${c.yes}.`,
        a: `About ${est}`,
        steps: [
          M(`\\frac{${x}}{${n}}=${num(x / n)}`, 'The proportion in the sample.'),
          M(`${num(x / n)}\\times${N}=${est}`, 'Assume that the proportion is about the same in the whole population.'),
          T(`About ${est} of the ${N}.`, 'Write “about”, because another random sample would give a slightly different figure.')
        ]
      };
    }
  },
  {
    id: 'sampling-combine', section: 'vary', name: 'Combine two random samples', level: 2,
    make(r) {
      const c = r.pick(PLACES), n1 = r.int(2, 6) * 10, n2 = n1 + r.int(1, 5) * 10;
      const [x1, x2] = again(r, () => { const a = r.int(Math.ceil(n1 * 0.2), Math.floor(n1 * 0.8)), b = r.int(Math.ceil(n2 * 0.2), Math.floor(n2 * 0.8)); return Math.abs(a / n1 - b / n2) > 0.05 ? [a, b] : null; });
      const p = 100 * (x1 + x2) / (n1 + n2), lo = Math.min(x1 / n1, x2 / n2) * 100, hi = Math.max(x1 / n1, x2 / n2) * 100; must(lo < p && p < hi);
      const shown = +(p * (1 + 1e-12)).toFixed(1), eq = Math.abs(p - +p.toFixed(1)) < 1e-9 ? '=' : '\\approx';
      return {
        q: `Two separate random samples are taken from the ${c.pop}. In the first, ${x1} out of ${n1} ${c.yes}. In the second, ${x2} out of ${n2} ${c.yes}. Use both samples to estimate the percentage ${c.that ? 'that' : 'who'} ${c.yes}.`,
        a: `$${eq === '=' ? '' : '\\approx'}${num(shown)}\\%$`,
        steps: [
          M(`\\frac{${x1}+${x2}}{${n1}+${n2}}=\\frac{${x1 + x2}}{${n1 + n2}}`, 'Treat them as one larger sample. Add the numbers, and add the sample sizes.'),
          M(`\\frac{${x1 + x2}}{${n1 + n2}}\\times100${eq}${num(shown)}\\%`, 'Do not average the two percentages, because the samples are different sizes.')
        ]
      };
    }
  },
  {
    id: 'sampling-interval', section: 'methods', name: 'Find the gap for a systematic sample', level: 1,
    make(r) {
      const n = r.pick([20, 25, 30, 40, 50, 60]), k = r.int(6, 24), N = n * k, s = r.int(2, k);
      must(s + 2 * k <= N && s + (n - 1) * k <= N);
      return {
        q: `A systematic sample of ${n} is to be taken from a list of ${N}. The random starting place is ${s}. Find the gap, and the first three places chosen.`,
        a: `The gap is ${k}. The places are ${s}, ${s + k} and ${s + 2 * k}.`,
        steps: [
          M(`${N}\\div${n}=${k}`, 'Share the list equally between the sample. This is the gap.'),
          M(`${s},\\quad ${s}+${k}=${s + k},\\quad ${s + k}+${k}=${s + 2 * k}`, `Start at ${s}, and add the gap each time.`)
        ]
      };
    }
  },
  {
    id: 'sampling-strata', section: 'methods', name: 'Share out a stratified sample', level: 2,
    make(r) {
      const names = r.pick(STRATA), d = r.pick([5, 8, 10, 12, 15, 20]);
      const k = again(r, () => { const a = [r.int(6, 40), r.int(6, 40), r.int(4, 25)]; return new Set(a).size === 3 ? a : null; });
      const g = k.map(x => x * d), N = g[0] + g[1] + g[2], n = k[0] + k[1] + k[2]; must(N === n * d);
      return {
        q: `A population has ${g[0]} ${names[0]}, ${g[1]} ${names[1]} and ${g[2]} ${names[2]}. A stratified sample of ${n} is taken. How many of each should be in it?`,
        a: `${k[0]} ${names[0]}, ${k[1]} ${names[1]} and ${k[2]} ${names[2]}`,
        steps: [
          M(`${g[0]}+${g[1]}+${g[2]}=${N}`, 'The size of the population.'),
          M(`\\frac{${n}}{${N}}=\\frac{1}{${d}}`, 'The fraction that is sampled. It is the same for every group.'),
          M(`${g[0]}\\div${d}=${k[0]},\\quad ${g[1]}\\div${d}=${k[1]},\\quad ${g[2]}\\div${d}=${k[2]}`, `Take $\\frac{1}{${d}}$ of each group.`),
          M(`${k[0]}+${k[1]}+${k[2]}=${n}`, 'Check that the total is the sample size.')
        ]
      };
    }
  },
  {
    id: 'sampling-name', section: 'methods', name: 'Name the sampling method', level: 1,
    make(r) {
      const [story, name, why] = r.pick(METHODS)(r);
      return { q: `${story} What is this method of sampling called?`, a: `${name[0].toUpperCase()}${name.slice(1)} sampling`, steps: [T(why, 'Look at how the people or things are chosen, and whether chance decides.'), T(`This is ${name} sampling.`, 'The description fits the definition of this method.')] };
    }
  },
  {
    id: 'sampling-miss', section: 'critique', name: 'Give a disadvantage in context', level: 2,
    make(r) {
      const [who, groups, one] = r.pick([['staff', 'departments', 'department'], ['pupils', 'year groups', 'year group'], ['members', 'age groups', 'age group'], ['patients', 'wards', 'ward'], ['players', 'teams', 'team']]);
      const g = r.int(5, 9), n = r.int(g + 1, 2 * g), N = r.int(3, 12) * 50;
      return {
        q: `There are ${N} ${who} in ${g} ${groups}. A simple random sample of ${n} is chosen to give opinions on behalf of all the ${groups}. State one disadvantage of this method, in context.`,
        a: `By chance, some ${groups} may have too many ${who} in the sample, and others may have none.`,
        steps: [
          T(`The groups that matter here are the ${groups}.`, 'Find the groups in the question. The answer must mention them.'),
          T(`Each of the ${N} ${who} is equally likely to be chosen, so nothing makes sure that every ${one} is included.`, 'This is what the method does not do.'),
          T(`By chance, some ${groups} may have too many ${who} in the sample, and others may have none.`, 'This says what could happen, in context. “Not representative” alone earns nothing.')
        ]
      };
    }
  },
  {
    id: 'sampling-cohort', section: 'time', name: 'Match an age group in two censuses', level: 1,
    make(r) {
      const [a, b] = r.pick(AGES), back = r.pick([true, false]), [p, q] = back ? [a + 10, b + 10] : [a, b], [u, v] = back ? [a, b] : [a + 10, b + 10];
      const y1 = back ? 2011 : 2001, y2 = back ? 2001 : 2011, t = r.pick(TOWNS); must(Math.abs(u - p) === 10 && v - u === q - p);
      return {
        q: `Data for ${t} give the number of residents in each age group in 2001 and 2011. Which age group in ${y2} should be compared with ages ${p} to ${q} in ${y1}, to follow the same people? Explain why.`,
        a: `Ages ${u} to ${v}, because people aged ${a} to ${b} in 2001 were aged ${a + 10} to ${b + 10} in 2011.`,
        steps: [
          M(`${p}${back ? '-' : '+'}10=${u},\\qquad ${q}${back ? '-' : '+'}10=${v}`, back ? 'Going back ten years makes everyone ten years younger.' : 'Ten years later, everyone is ten years older.'),
          T(`People aged ${a} to ${b} in 2001 were aged ${a + 10} to ${b + 10} in 2011, so these are the same group of people.`, 'Write the ages in your explanation. Deaths and people moving can still change the number.')
        ]
      };
    }
  },
  {
    id: 'sampling-moved', section: 'time', name: 'Say what a change in an age group shows', level: 3,
    make(r) {
      const [a, b] = r.pick([[5, 7], [8, 9], [10, 14], [0, 4]]), x = r.int(1200, 9800);
      const up = r.pick([true, false]), y = Math.round(x * (up ? r.int(108, 190) : r.int(70, 94)) / 100), d = Math.abs(y - x); must((y > x) === up && d > 50);
      const verdict = up ? `At least ${d} people of this age must have moved into the district.` : `At least ${d} of the original group must have left the district or died, and at this age most of them will have left.`;
      return {
        q: `In a district there were ${x} residents aged ${a} to ${b} in 2001, and ${y} residents aged ${a + 10} to ${b + 10} in 2011. What can you deduce?`,
        a: verdict,
        steps: [
          T(`People aged ${a} to ${b} in 2001 were aged ${a + 10} to ${b + 10} in 2011, so this is the same group of people.`, 'Add ten years.'),
          M(up ? `${y}-${x}=${d}` : `${x}-${y}=${d}`, up ? 'The group has grown.' : 'The group has shrunk.'),
          T(verdict, up ? 'Nobody can join this group by being born. “At least” is needed, because some may have left and been replaced.' : '“At least” is needed, because some new people may have moved in as well.')
        ]
      };
    }
  },
  {
    id: 'sampling-rest', section: 'conclusions', name: 'Find what the missing groups share', level: 2,
    make(r) {
      const a = r.int(120, 240) / 10, b = r.int(55, 150) / 10, rest = +(100 - a - b).toFixed(1); must(Math.abs(a + b + rest - 100) < 1e-9);
      return {
        q: `In a town, $${num(a)}\\%$ of residents are aged 0 to 17 and $${num(b)}\\%$ are aged 18 to 24. The other groups are 25 to 64, and 65 and over. What do these figures tell you about the percentage aged 65 and over?`,
        a: `Only that it is less than $${num(rest)}\\%$. The two older groups share $${num(rest)}\\%$ between them.`,
        steps: [
          M(`100-${num(a)}-${num(b)}=${num(rest)}`, 'All the groups together make 100%.'),
          T(`The ages 25 to 64 and 65 and over share $${num(rest)}\\%$ between them.`, 'Name every group that is left, not only the one you want.'),
          T(`So the percentage aged 65 and over is less than $${num(rest)}\\%$, but the data do not say how much less.`, 'Most of the remainder could be aged 25 to 64.')
        ]
      };
    }
  }
];
