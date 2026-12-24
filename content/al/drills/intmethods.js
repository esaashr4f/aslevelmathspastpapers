// Fresh-number practice for "Integration methods". Every answer is differentiated or integrated numerically inside make().
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, e = 1e-6) => Math.abs(a - b) < e * (1 + Math.abs(a) + Math.abs(b));
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x^2'],[[-1,2],'y'],[4,'']]) -> 3x^2-(1/2)y+4 ; a coefficient may be a pair [n,d]
const sum = ts => { let s = ''; for (const [c, v] of ts) { const [n, d] = Array.isArray(c) ? red(...c) : [c, 1]; if (!n) continue; const a = Math.abs(n); s += (n < 0 ? '-' : s ? '+' : '') + (d === 1 ? (a === 1 && v ? '' : a) : `\\dfrac{${a}}{${d}}`) + v; } return s || '0'; };
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const E = '\\mathrm{e}', d = v => `\\,\\mathrm{d}${v}`, Y = '\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}', D = (a, b) => `\\dfrac{\\mathrm{d}${a}}{\\mathrm{d}${b}}`;
const br = v => (v < 0 ? `(${v})` : `${v}`), pm = v => (v < 0 ? `-${-v}` : `+${v}`);
const quad = (f, a, b, n = 2000) => { let s = f(a) + f(b); const h = (b - a) / n; for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; };
const slope = (F, x, h = 1e-5) => (F(x + h) - F(x - h)) / (2 * h);
const k1 = n => (n === 1 ? '' : n === -1 ? '-' : n);           // coefficient in front of a letter
const ln = z => `\\ln\\left|${z}\\right|`;
const okF = (F, f, ...xs) => xs.forEach(x => must(near(slope(F, x), f(x), 1e-5), 'derivative'));
const I = (f, v = 'x') => `\\displaystyle\\int ${f}${d(v)}`;
const lin = (a, b) => sum([[a, 'x'], [b, '']]);

module.exports = [
{ id: 'standard', section: 'standard', name: 'Standard integrals', level: 1, make(r) {
  const k = r.pick([2, 3, 4, 5, -2, -3]), a = r.int(1, 9), b = r.nz(-9, 9), type = r.pick(['e', 'sin', 'cos']);
  const f = x => a * (type === 'e' ? Math.exp(k * x) : Math[type](Math.abs(k) * x)) + b / x, K = type === 'e' ? k : Math.abs(k);
  const c = type === 'sin' ? [-a, K] : [a, K], F = x => c[0] / c[1] * (type === 'e' ? Math.exp(k * x) : type === 'sin' ? Math.cos(K * x) : Math.sin(K * x)) + b * Math.log(Math.abs(x)); okF(F, f, 0.8, -0.7);
  const g = type === 'e' ? `${E}^{${k}x}` : `\\${type} ${K}x`, G = type === 'e' ? g : type === 'sin' ? `\\cos ${K}x` : `\\sin ${K}x`;
  return { q: `Find $${I(`\\left(${sum([[a, g]])}${b < 0 ? '-' : '+'}\\dfrac{${Math.abs(b)}}x\\right)`)}$.`, a: `$${sum([[c, G], [b, '\\ln|x|']])}+c$`,
    steps: [m(`${sum([[a, g]])}\\ \\to\\ ${sum([[c, G]])}`, type === 'sin' ? `Sine integrates to minus cosine. Divide by ${K}.` : type === 'cos' ? `Cosine integrates to sine. Divide by ${K}.` : `The exponential stays as it is. Divide by $${K}$.`), m(`\\dfrac{${b}}x\\ \\to\\ ${sum([[b, '\\ln|x|']])}`, 'The power rule does not work for $\\frac1{x}$. It gives a log.'), t('Add $c$.', 'There are no limits.')] };
} },
{ id: 'exp-limits', section: 'standard', name: 'Exact limits with an exponential', level: 2, make(r) {
  const k = r.pick([1, 2, 3, -1, -2]), p = r.int(2, k === 3 ? 3 : 5), a = Math.abs(k) * r.int(1, 4), A = a / k, P = k > 0 ? [p ** k, 1] : [1, p ** -k], v = [A * (P[0] - P[1]), P[1]];
  must(near(quad(x => a * Math.exp(k * x), 0, Math.log(p)), v[0] / v[1]), 'integral');
  return { q: `Find the exact value of $\\displaystyle\\int_0^{\\ln ${p}}${k1(a)}${E}^{${k1(k)}x}${d('x')}$.`, a: `$${fr(...v)}$`,
    steps: [m(`\\left[${k1(A)}${E}^{${k1(k)}x}\\right]_0^{\\ln ${p}}`, k === 1 ? 'This exponential is its own integral.' : `Divide by $${k}$.`), m(`${E}^{${k1(k)}\\ln ${p}}=${k === 1 ? p : `${p}^{${k}}=${fr(...P)}`}`, k === 1 ? '$\\mathrm{e}$ and $\\ln$ undo each other.' : 'A number in front of a log goes up as a power.'), m(`=${A === 1 ? '' : A === -1 ? '-' : `${A}\\times`}${fr(...P)}-${br(A)}=${fr(...v)}`, `$${E}^0=1$, so the bottom limit gives $${A}$.`)] };
} },
{ id: 'linear-power', section: 'linear', name: 'A linear bracket to a power', level: 1, make(r) {
  const a = r.pick([2, 3, 4, 5, -1, -2]), b = r.int(1, 9), n = r.pick([3, 4, 5, -2, -3, -4]), k = r.int(1, 6), C = [k, a * (n + 1)], f = x => k * (a * x + b) ** n, F = x => C[0] / C[1] * (a * x + b) ** (n + 1); okF(F, f, 0.1, 0.23);
  const br1 = `(${a < 0 ? `${b}-${k1(-a)}x` : lin(a, b)})`, q = n > 0 ? `${k1(k)}${br1}^${n}` : `\\dfrac{${k}}{${br1}^${-n}}`;
  return { q: `Find $${I(q)}$.`, a: n + 1 === -1 ? `$${red(...C)[0] < 0 ? '-' : ''}\\dfrac{${Math.abs(red(...C)[0])}}{${red(...C)[1] === 1 ? br1.slice(1, -1) : red(...C)[1] + br1}}+c$` : `$${sum([[C, `${br1}^{${n + 1}}`]])}+c$`,
    steps: [m(`${k1(k)}${br1}^{${n}}`, n > 0 ? 'A power of a straight-line bracket.' : 'Write the bottom as a negative power. It is not a log, because the power is not 1.'), m(`\\dfrac{${k1(k)}${br1}^{${n + 1}}}{${n + 1}\\times${br(a)}}`, `Add 1 to the power. Divide by the new power, $${n + 1}$, and by the gradient, $${a}$.`), m(`${sum([[C, `${br1}^{${n + 1}}`]])}+c`, 'Tidy up and add $c$.')] };
} },
{ id: 'linear-log', section: 'linear', name: 'A linear bottom, with limits', level: 2, make(r) {
  const a = r.pick([2, 3, 4]), b = r.pick([1, 5, 7]), p = r.int(0, 2), q = p + r.int(1, 4), k = r.int(1, 7), lo = a * p + b, hi = a * q + b; const R = red(hi, lo), C = red(k, a); must(near(quad(x => k / (a * x + b), p, q), C[0] / C[1] * Math.log(R[0] / R[1])), 'integral');
  const rat = R[1] === 1 ? R[0] : fr(...R);
  return { q: `Find the exact value of $\\displaystyle\\int_{${p}}^{${q}}\\dfrac{${k}}{${lin(a, b)}}${d('x')}$ as a single logarithm.`, a: `$${sum([[C, `\\ln ${rat}`]])}$`,
    steps: [m(`\\left[${sum([[C, ln(lin(a, b))]])}\\right]_{${p}}^{${q}}`, `The bottom is to the power 1, so this is a log. Divide by ${a}.`), m(`${sum([[C, `\\ln ${hi}`], [[-C[0], C[1]], `\\ln ${lo}`]])}`, 'Put in both limits.'), m(`${sum([[C, `\\ln ${rat}`]])}`, '$\\ln a-\\ln b=\\ln\\frac ab$.')] };
} },
{ id: 'reverse-power', section: 'patterns', name: 'Reverse the chain rule: powers', level: 2, make(r) {
  const p = r.pick([2, 3]), b = r.nz(-6, 6), n = r.int(3, 7), k = r.int(1, 6), C = [k, p * (n + 1)], g = x => x ** p + b, f = x => k * x ** (p - 1) * g(x) ** n, F = x => C[0] / C[1] * g(x) ** (n + 1); okF(F, f, 1.2, 0.6);
  const x = p === 2 ? 'x' : 'x^2', G = `(x^${p}${pm(b)})`;
  return { q: `Find $${I(`${k1(k)}${x}${G}^${n}`)}$.`, a: `$${sum([[C, `${G}^{${n + 1}}`]])}+c$`,
    steps: [t(`The inside is $x^${p}${pm(b)}$. Its derivative is $${p}${x}$.`, `$${x}$ is there outside the bracket, so only a number is missing.`), m(`\\dfrac{\\mathrm{d}}{\\mathrm{d}x}${G}^{${n + 1}}=${p * (n + 1)}${x}${G}^{${n}}`, 'Guess one power higher and differentiate it.'), m(`${sum([[C, `${G}^{${n + 1}}`]])}+c`, `You want ${k}, not ${p * (n + 1)}. So multiply by $\\frac{${k}}{${p * (n + 1)}}$.`)] };
} },
{ id: 'reverse-log', section: 'patterns', name: 'Top is the derivative of the bottom', level: 2, make(r) {
  const b = r.nz(-5, 5), c = r.int(1, 9) + b * b, k = r.pick([1, 2, 3, 4, 5]), C = [k, 2], f = x => k * (x + b) / (x * x + 2 * b * x + c), F = x => k / 2 * Math.log(x * x + 2 * b * x + c); okF(F, f, 1.1, -0.4);
  const B = sum([[1, 'x^2'], [2 * b, 'x'], [c, '']]);
  return { q: `Find $${I(`\\dfrac{${lin(k, k * b)}}{${B}}`)}$.`, a: `$${sum([[C, ln(B)]])}+c$`,
    steps: [m(`\\dfrac{\\mathrm{d}}{\\mathrm{d}x}(${B})=${lin(2, 2 * b)}`, 'For a fraction, differentiate the bottom first.'), m(k === 2 ? lin(2, 2 * b) : `${lin(k, k * b)}=${fr(k, 2)}(${lin(2, 2 * b)})`, k === 2 ? 'The top is exactly that derivative.' : 'The top is a number times that derivative.'), m(`${sum([[C, ln(B)]])}+c`, k === 2 ? 'So the integral is the log of the bottom.' : 'So the integral is that number times the log of the bottom.')] };
} },
{ id: 'square-trig', section: 'identities', name: 'Squares of sine and cosine', level: 2, make(r) {
  const s = r.pick([1, -1]), k = r.int(1, 5), a = r.pick([2, 4, 6, 8, 10]), C = [s * a, 4 * k], f = x => a * (s > 0 ? Math.cos(k * x) : Math.sin(k * x)) ** 2, F = x => a / 2 * x + C[0] / C[1] * Math.sin(2 * k * x); okF(F, f, 0.4, 1.7);
  const g = s > 0 ? '\\cos' : '\\sin', K = k1(k);
  return { q: `Find $${I(`${a}${g}^2${K ? ' ' + K : ' '}x`)}$.`, a: `$${sum([[a / 2, 'x'], [C, `\\sin ${2 * k}x`]])}+c$`,
    steps: [m(`${g}^2 ${K}x=\\tfrac12(1${s > 0 ? '+' : '-'}\\cos ${2 * k}x)`, `From the double angle formula. The angle doubles to $${2 * k}x$.`), m(`${a}${g}^2 ${K}x=${a / 2}${s > 0 ? '+' : '-'}${k1(a / 2)}\\cos ${2 * k}x`, `Multiply by ${a}.`), m(`${sum([[a / 2, 'x'], [C, `\\sin ${2 * k}x`]])}+c`, `Divide the cosine term by ${2 * k}.`)] };
} },
{ id: 'tan-square', section: 'identities', name: 'A squared tangent with limits', level: 2, make(r) {
  const a = r.int(1, 9), [u, T, w] = r.pick([[4, 1, '\\dfrac{\\pi}4'], [3, Math.sqrt(3), '\\dfrac{\\pi}3']]), k = r.pick([1, 2, 3]), up = Math.PI / u / k, C = red(a, k), P = red(a, u * k); must(near(quad(x => a * Math.tan(k * x) ** 2, 0, up), a * T / k - a * up), 'integral');
  const top = T === 1 ? fr(...C) : sum([[C, '\\sqrt3']]), pi = sum([[[-P[0], P[1]], '\\pi']]);
  return { q: `Find the exact value of $\\displaystyle\\int_0^{\\frac{\\pi}{${u * k}}}${k1(a)}\\tan^2 ${k1(k)}x${d('x')}$.`, a: `$${top}${pi}$`,
    steps: [m(`${k1(a)}\\tan^2 ${k1(k)}x=${k1(a)}\\sec^2 ${k1(k)}x-${a}`, 'Use $\\tan^2A=\\sec^2A-1$, because $\\sec^2$ is a standard integral.'), m(`\\left[${sum([[C, `\\tan ${k1(k)}x`], [-a, 'x']])}\\right]_0^{\\frac{\\pi}{${u * k}}}`, k > 1 ? `Divide the $\\tan$ term by ${k}.` : 'Integrate each term.'), m(`${top}${pi}`, `$\\tan\\frac{\\pi}{${u}}=${T === 1 ? 1 : '\\sqrt3'}$, and both terms are 0 at 0.`)] };
} },
{ id: 'take-apart', section: 'split', name: 'Take a fraction apart', level: 2, make(r) {
  const a = r.pick([1, 2, 3]), p = r.nz(-4, 4), b = a === 1 ? r.nz(-6, 6) : r.pick([1, -1, 5, -5]), q = r.nz(-7, 7), A = p * a, B = p * b + q, C = red(q, a), f = x => (A * x + B) / (a * x + b), F = x => p * x + q / a * Math.log(Math.abs(a * x + b)); okF(F, f, 9.1, 7.3);
  return { q: `Find $${I(`\\dfrac{${lin(A, B)}}{${lin(a, b)}}`)}$.`, a: `$${sum([[p, 'x'], [C, ln(lin(a, b))]])}+c$`,
    steps: [m(`${lin(A, B)}=${p === 1 ? '' : p === -1 ? '-' : p}(${lin(a, b)})${pm(q)}`, 'The top and bottom have the same degree. Copy the bottom on the top, then correct the number.'), m(`${p}${q < 0 ? '-' : '+'}\\dfrac{${Math.abs(q)}}{${lin(a, b)}}`, 'Divide each part by the bottom.'), m(`${sum([[p, 'x'], [C, ln(lin(a, b))]])}+c`, `The second part has a linear bottom${a > 1 ? `, so divide by ${a}` : ''}.`)] };
} },
{ id: 'sub-root', section: 'substitution', name: 'Substitute to remove a root', level: 2, make(r) {
  const b = r.nz(-6, 6), k = r.pick([1, 2, 3, 6, 15]), f = x => k * x * Math.sqrt(x + b), F = x => 2 * k / 5 * (x + b) ** 2.5 - 2 * k * b / 3 * (x + b) ** 1.5; okF(F, f, 7.2, 9.5);
  const B = `(x${pm(b)})`, ans = u => sum([[[2 * k, 5], u(5)], [[-2 * k * b, 3], u(3)]]);
  return { q: `Use $u^2=x${pm(b)}$ to find $${I(`${k1(k)}x\\sqrt{x${pm(b)}}`)}$.`, a: `$${ans(n => `${B}^{\\frac${n}2}`)}+c$`,
    steps: [m(`x=u^2${pm(-b)},\\qquad\\mathrm{d}x=2u\\,\\mathrm{d}u`, 'Make $x$ the subject and differentiate.'), m(`\\int ${k1(k)}(u^2${pm(-b)})\\times u\\times2u${d('u')}=\\int\\left(${sum([[2 * k, 'u^4'], [-2 * k * b, 'u^2']])}\\right)${d('u')}`, 'Replace everything, then expand.'), m(`${ans(n => `u^${n}`)}+c`, 'Integrate the powers of $u$.'), m(`${ans(n => `${B}^{\\frac${n}2}`)}+c`, `Change back, with $u=${B}^{\\frac12}$.`)] };
} },
{ id: 'sub-bracket', section: 'own', name: 'Choose u for a bracket', level: 2, make(r) {
  const a = r.pick([2, 3]), b = r.pick([1, -1, 5, -5, 7]), n = r.pick([4, 5]), p = r.int(1, 4), q = r.nz(-6, 6), P = p * a, Q = q + p * b; // top = p(ax+b)+q
  const c1 = [-p, a * (n - 2)], c2 = [-q, a * (n - 1)], F = x => c1[0] / c1[1] * (a * x + b) ** (2 - n) + c2[0] / c2[1] * (a * x + b) ** (1 - n), f = x => (P * x + Q) / (a * x + b) ** n; okF(F, f, 4.1, 5.3);
  const B = `(${lin(a, b)})`, S = u => sum([[c1, `${u}^{${2 - n}}`], [c2, `${u}^{${1 - n}}`]]);
  return { q: `Use a suitable substitution to find $${I(`\\dfrac{${lin(P, Q)}}{${B}^${n}}`)}$.`, a: `$${S(B)}+c$`,
    steps: [m(`u=${lin(a, b)}\\ \\Rightarrow\\ \\mathrm{d}x=\\tfrac1{${a}}\\,\\mathrm{d}u`, 'The bracket on the bottom is what is in the way, so call it $u$.'), m(`${lin(P, Q)}=${sum([[p, 'u'], [q, '']])}`, `Use $${a}x=u${pm(-b)}$ on the top.`), m(`\\tfrac1{${a}}\\int\\left(${sum([[p, `u^{${1 - n}}`], [q, `u^{${-n}}`]])}\\right)${d('u')}`, `Divide each term by $u^${n}$.`), m(`${S('u')}+c`, `Add 1 to each power and divide. Remember the $\\frac1{${a}}$.`), m(`${S(B)}+c`, 'Change back to $x$.')] };
} },
{ id: 'sub-limits', section: 'sublimits', name: 'Substitution with new limits', level: 3, make(r) {
  const a = r.int(1, 4), q = r.int(1, 4), k = r.int(1, 3), v = 2 * k * q, R = red(a + q, a); if (a === 2 && q === 2 && k === 1) return this.make(r); // int_0^{q^2} k/(a+sqrt x)
  const val = v - 2 * k * a * Math.log(R[0] / R[1]); must(near(quad(u => 2 * k * u / (a + u), 0, q), val) && near(quad(x => k / (a + Math.sqrt(x)), 0, q * q, 200000), val, 1e-4), 'integral');
  const rat = R[1] === 1 ? R[0] : fr(...R);
  return { q: `Use $x=u^2$, with $u\\ge0$, to find the exact value of $\\displaystyle\\int_0^{${q * q}}\\dfrac{${k}}{${a}+\\sqrt x}${d('x')}$.`, a: `$${v}-${2 * k * a}\\ln ${rat}$`,
    steps: [m(`\\mathrm{d}x=2u\\,\\mathrm{d}u,\\qquad x=0:\\ u=0,\\qquad x=${q * q}:\\ u=${q}`, 'Change the $\\mathrm{d}x$ and both limits.'), m(`\\int_0^{${q}}\\dfrac{${2 * k}u}{u+${a}}${d('u')}=\\int_0^{${q}}\\left(${2 * k}-\\dfrac{${2 * k * a}}{u+${a}}\\right)${d('u')}`, `The new fraction is top-heavy: $${2 * k}u=${2 * k}(u+${a})-${2 * k * a}$.`), m(`\\Big[${2 * k}u-${2 * k * a}\\ln|u+${a}|\\Big]_0^{${q}}`, 'Integrate.'), m(`${v}-${2 * k * a}\\ln ${a + q}+${2 * k * a}\\ln ${a}=${v}-${2 * k * a}\\ln ${rat}`, 'Put in the limits and combine the logs.')] };
} },
{ id: 'sub-sine', section: 'sublimits', name: 'A sine substitution', level: 3, make(r) {
  const a = r.pick([2, 4, 6, 8, 10, 12]), k = r.int(1, 3), [n, sq] = r.pick([[6, 3], [3, 3], [2, 0], [4, 2]]), th = Math.PI / n; const ex = k * a * a * (th / 2 + Math.sin(2 * th) / 4); must(near(k * quad(u => (a * Math.cos(u)) ** 2, 0, th), ex), 'integral');
  const P = red(k * a * a, 2 * n), S = n === 2 ? null : n === 4 ? [k * a * a, 4] : [k * a * a, 8], up = { 6: fr(a, 2), 3: `${k1(a / 2)}\\sqrt3`, 2: a, 4: `${k1(a / 2)}\\sqrt2` }[n];
  const val = sum([[P, '\\pi'], ...(S ? [[S, n === 4 ? '' : '\\sqrt3']] : [])]);
  must(near(P[0] / P[1] * Math.PI + (S ? S[0] / S[1] * (n === 4 ? 1 : Math.sqrt(3)) : 0), ex), 'exact');
  return { q: `Use $x=${a}\\sin\\theta$ to find the exact value of $\\displaystyle\\int_0^{${up}}${k1(k)}\\sqrt{${a * a}-x^2}${d('x')}$.`, a: `$${val}$`,
    steps: [m(`\\mathrm{d}x=${a}\\cos\\theta\\,\\mathrm{d}\\theta,\\qquad x=${up}:\\ \\theta=\\dfrac{\\pi}{${n}}`, 'Change the $\\mathrm{d}x$ and the limits, in radians.'), m(`\\sqrt{${a * a}-${a * a}\\sin^2\\theta}=${a}\\cos\\theta`, 'Use $1-\\sin^2\\theta=\\cos^2\\theta$ before you take the root.'), m(`\\int_0^{\\frac{\\pi}{${n}}}${k * a * a}\\cos^2\\theta${d('\\theta')}=\\int_0^{\\frac{\\pi}{${n}}}${k * a * a / 2}(1+\\cos2\\theta)${d('\\theta')}`, 'Multiply the pieces, then use the double angle.'), m(`\\left[${k * a * a / 2}\\theta+${fr(k * a * a, 4)}\\sin2\\theta\\right]_0^{\\frac{\\pi}{${n}}}=${val}`, 'Integrate and put in the limits.')] };
} },
{ id: 'parts-exp', section: 'parts', name: 'By parts: x times an exponential or trig function', level: 2, make(r) {
  const k = r.pick([2, 3, 4, 5]), a = r.int(1, 6), ty = r.pick(['e+', 'e-', 'sin', 'cos']), s = ty === 'e-' ? -1 : 1, K = s * k;
  let g, V, W, c1, c2, f, F;
  if (ty[0] === 'e') { g = V = W = `${E}^{${K}x}`; c1 = [a, K]; c2 = [-a, K * K]; f = x => a * x * Math.exp(K * x); F = x => Math.exp(K * x) * (a * x / K - a / K / K); }
  else if (ty === 'sin') { g = `\\sin ${k}x`; V = `\\cos ${k}x`; W = g; c1 = [-a, k]; c2 = [a, k * k]; f = x => a * x * Math.sin(k * x); F = x => -a * x * Math.cos(k * x) / k + a * Math.sin(k * x) / k / k; }
  else { g = `\\cos ${k}x`; V = `\\sin ${k}x`; W = g; c1 = [a, k]; c2 = [a, k * k]; f = x => a * x * Math.cos(k * x); F = x => a * x * Math.sin(k * x) / k + a * Math.cos(k * x) / k / k; }
  okF(F, f, 0.7, 1.3); const v = [c1[0] / a, c1[1]], ans = `${sum([[c1, 'x' + V], [c2, W]])}+c`;
  return { q: `Find $${I(`${k1(a)}x${g}`)}$.`, a: `$${ans}$`,
    steps: [m(`u=${k1(a)}x,\\quad ${D('u', 'x')}=${a},\\qquad ${D('v', 'x')}=${g},\\quad v=${sum([[v, V]])}`, '$x$ gets simpler when you differentiate it, so it is $u$.'), m(`${sum([[c1, 'x' + V]])}-\\int\\left(${sum([[c1, V]])}\\right)${d('x')}`, 'Put the pieces into $uv-\\int v\\,\\frac{\\mathrm{d}u}{\\mathrm{d}x}\\,\\mathrm{d}x$.'), m(ans, 'Integrate again. Keep the bracket until the signs are sorted.')] };
} },
{ id: 'parts-limits', section: 'parts', name: 'By parts with limits', level: 3, make(r) {
  const k = r.pick([1, 2, 3, -1, -2, -3]), b = r.int(1, 3), a = r.int(1, 4), top = [a * (b * k - 1), k * k], bot = [a, k * k], ex = a * (Math.exp(k * b) * (b * k - 1) + 1) / (k * k); must(near(quad(x => a * x * Math.exp(k * x), 0, b), ex), 'integral');
  const e = `${E}^{${k1(k)}x}`, eb = k * b === 1 ? E : `${E}^{${k * b}}`, val = top[0] ? sum([[bot, ''], [top, eb]]) : fr(...bot);
  return { q: `Find the exact value of $\\displaystyle\\int_0^{${b}}${k1(a)}x${e}${d('x')}$.`, a: `$${val}$`,
    steps: [m(`u=${k1(a)}x,\\quad ${D('v', 'x')}=${e},\\quad v=${sum([[[1, k], e]])}`, 'Differentiate the $x$ part, integrate the exponential.'), m(`\\left[${sum([[[a, k], 'x' + e], [[-a, k * k], e]])}\\right]_0^{${b}}`, 'Use the formula, then integrate again. The limits apply to everything.'), m(`\\left(${sum([[[a * b, k], eb], [[-a, k * k], eb]])}\\right)-\\left(${fr(-a, k * k)}\\right)`, `At 0 the first term is 0. The second is not, because $${E}^0=1$.`), m(val, 'Subtract the bracket.')] };
} },
{ id: 'parts-log', section: 'logs', name: 'A power times ln x', level: 2, make(r) {
  const n = r.int(0, 5), k = r.int(1, 6), c1 = [k, n + 1], c2 = [-k, (n + 1) ** 2], F = x => k / (n + 1) * x ** (n + 1) * Math.log(x) - k / (n + 1) ** 2 * x ** (n + 1); okF(F, x => k * x ** n * Math.log(x), 1.4, 2.2);
  const X = n ? `x^${n + 1}` : 'x', f = n === 0 ? k1(k) : n === 1 ? `${k1(k)}x` : `${k1(k)}x^${n}`, ans = `${sum([[c1, X + '\\ln x'], [c2, X]])}+c`;
  return { q: `Find $${I(`${f}\\ln x`)}$.`, a: `$${ans}$`,
    steps: [m(`u=\\ln x,\\quad ${D('u', 'x')}=\\dfrac1{x},\\qquad ${D('v', 'x')}=${f || 1},\\quad v=${sum([[c1, X]])}`, n ? 'The $\\ln$ is always $u$, because you cannot integrate it on sight.' : 'Treat it as $\\ln x$ times a number.'), m(`${sum([[c1, X + '\\ln x']])}-\\int ${sum([[c1, n ? (n === 1 ? 'x' : `x^${n}`) : '']])}${d('x')}`, `$${X}\\times\\frac1{x}$ loses one power of $x$.`), m(ans, 'Integrate the power.')] };
} },
{ id: 'parts-twice', section: 'twice', name: 'By parts twice', level: 3, make(r) {
  const k = r.pick([1, 2, 3, -1, -2, -3]), a = r.int(1, 5), c = [[a, k], [-2 * a, k * k], [2 * a, k ** 3]], F = x => Math.exp(k * x) * (a * x * x / k - 2 * a * x / k / k + 2 * a / k ** 3); okF(F, x => a * x * x * Math.exp(k * x), 0.6, 1.1);
  const e = `${E}^{${k1(k)}x}`, ans = `${sum([[c[0], 'x^2' + e], [c[1], 'x' + e], [c[2], e]])}+c`;
  return { q: `Find $${I(`${k1(a)}x^2${e}`)}$.`, a: `$${ans}$`,
    steps: [m(`${sum([[c[0], 'x^2' + e]])}-\\int\\left(${sum([[[2 * a, k], 'x' + e]])}\\right)${d('x')}`, `First use, with $u=${k1(a)}x^2$ and $v=${sum([[[1, k], e]])}$.`), m(`\\int\\left(${sum([[[2 * a, k], 'x' + e]])}\\right)${d('x')}=${sum([[[2 * a, k * k], 'x' + e], [[-2 * a, k ** 3], e]])}`, 'Second use. The power of $x$ has gone down to 1.'), m(ans, 'Subtract the whole second result, and add $c$.')] };
} },
{ id: 'partial', section: 'partial', name: 'Partial fractions, then integrate', level: 3, make(r) {
  const p = r.int(-1, 2), q = r.int(1, 5), A = r.int(1, 4), B = r.nz(-3, 3), lo = p + 1, hi = lo + r.int(1, 3), f = x => A / (x - p) + B / (x + q); // bottoms (x-p)(x+q)
  const num = (hi - p) ** A * (B > 0 ? (hi + q) ** B : (lo + q) ** -B), den = (lo - p) ** A * (B > 0 ? (lo + q) ** B : (hi + q) ** -B), R = red(num, den), L1 = lin(1, -p), L2 = lin(1, q); must(near(quad(f, lo, hi), Math.log(R[0] / R[1])), 'integral');
  const top = lin(A + B, A * q - B * p), bot = p ? `(${L1})(${L2})` : `x(${L2})`; if (p === -q || R[0] === R[1] || R[0] > 9999 || R[1] > 9999) return this.make(r);
  return { q: `Find the exact value of $\\displaystyle\\int_{${lo}}^{${hi}}\\dfrac{${top}}{${bot}}${d('x')}$ as a single logarithm.`, a: `$\\ln ${R[1] === 1 ? R[0] : fr(...R)}$`,
    steps: [m(`${top}=A(${L2})+B${p ? `(${L1})` : 'x'}`, 'Split into two fractions and multiply by the whole bottom.'), m(`A=${A},\\qquad B=${B}`, `Use $x=${p}$, then $x=${-q}$, so that one bracket is 0 each time.`), m(`\\Big[${sum([[A, `\\ln|${L1}|`], [B, `\\ln|${L2}|`]])}\\Big]_{${lo}}^{${hi}}`, 'Each bottom is linear, so each gives a log.'), m(`(${sum([[A, `\\ln ${hi - p}`], [B, `\\ln ${hi + q}`]])})-(${sum([[A, `\\ln ${lo - p}`], [B, `\\ln ${lo + q}`]])})`, 'Put in the limits. $\\ln1=0$.'), m(`\\ln ${R[1] === 1 ? R[0] : fr(...R)}`, 'Move the numbers up as powers, then combine.')] };
} },
{ id: 'which', section: 'choose', name: 'Which method?', level: 2, make(r) {
  const a = r.int(2, 7), n = r.int(3, 6), a2 = a * a, L = Math.log;
  const T = [
    [`x${E}^{${a}x}`, `Parts, with $u=x$`, 'Two different kinds of function. $x$ is not the derivative of the power.', `\\dfrac1{${a}}x${E}^{${a}x}-\\dfrac1{${a2}}${E}^{${a}x}`, x => x * Math.exp(a * x), x => Math.exp(a * x) * (x / a - 1 / a2)],
    [`x${E}^{${a}x^2}`, 'Reverse the chain rule', `The derivative of $${a}x^2$ is $${2 * a}x$, and an $x$ is there.`, `\\dfrac1{${2 * a}}${E}^{${a}x^2}`, x => x * Math.exp(a * x * x), x => Math.exp(a * x * x) / 2 / a],
    [`\\dfrac{x}{x^2+${a}}`, 'Reverse the chain rule, to a log', 'The derivative of the bottom is $2x$, which is twice the top.', `\\dfrac12\\ln(x^2+${a})`, x => x / (x * x + a), x => L(x * x + a) / 2],
    [`\\dfrac{x}{x+${a}}`, 'Take the fraction apart', 'The top and bottom have the same degree, so it is top-heavy.', `x-${a}\\ln|x+${a}|`, x => x / (x + a), x => x - a * L(x + a)],
    [`\\dfrac{${2 * a}}{x^2-${a2}}`, 'Partial fractions', `The bottom factorises to $(x-${a})(x+${a})$.`, `\\ln\\left|\\dfrac{x-${a}}{x+${a}}\\right|`, x => 2 * a / (x * x - a2), x => L(Math.abs((x - a) / (x + a)))],
    [`\\sin^2 ${a}x`, 'Use a double angle identity', `There is no $\\cos ${a}x$ beside it, so the chain rule cannot be reversed.`, `\\dfrac12x-\\dfrac1{${4 * a}}\\sin ${2 * a}x`, x => Math.sin(a * x) ** 2, x => x / 2 - Math.sin(2 * a * x) / 4 / a],
    [`\\sin^${n}x\\cos x`, 'Reverse the chain rule', '$\\cos x$ is the derivative of $\\sin x$.', `\\dfrac1{${n + 1}}\\sin^${n + 1}x`, x => Math.sin(x) ** n * Math.cos(x), x => Math.sin(x) ** (n + 1) / (n + 1)],
    [`x^${n}\\ln x`, 'Parts, with $u=\\ln x$', 'A $\\ln$ times a power. The $\\ln$ is always $u$.', `\\dfrac1{${n + 1}}x^${n + 1}\\ln x-\\dfrac1{${(n + 1) ** 2}}x^${n + 1}`, x => x ** n * L(x), x => x ** (n + 1) * (L(x) / (n + 1) - 1 / (n + 1) ** 2)],
    [`\\dfrac1{(x+${a})^${n}}`, 'A linear bracket to a power', `Write it as $(x+${a})^{-${n}}$. It is a log only when the power is 1.`, `-\\dfrac1{${n - 1}(x+${a})^{${n - 1}}}`, x => (x + a) ** -n, x => -1 / (n - 1) / (x + a) ** (n - 1)],
    [`x\\sqrt{x+${a}}`, `Substitute $u^2=x+${a}$`, 'The inside is linear but there is an extra $x$, and the root is in the way.', `\\dfrac25(x+${a})^{\\frac52}-${fr(2 * a, 3)}(x+${a})^{\\frac32}`, x => x * Math.sqrt(x + a), x => .4 * (x + a) ** 2.5 - 2 * a / 3 * (x + a) ** 1.5]
  ];
  const [q, how, why, ans, f, F] = r.pick(T); okF(F, f, 0.7, 1.2);
  return { q: `Name the method, then find $${I(q)}$.`, a: `${how}. $${ans}+c$`, steps: [t(how + '.', why), m(`${ans}+c`, 'Carry it out. Differentiate this to check that you get the question back.')] };
} }
];
