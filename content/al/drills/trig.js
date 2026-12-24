// Fresh-number practice for “Triangles, trig graphs and equations”. Every answer is computed and tested inside make().
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const near = (a, b, tol = 1e-7) => Math.abs(a - b) <= tol * (1 + Math.abs(a) + Math.abs(b));
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const red = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return [n / g, d / g]; };
// Short symbols are turned into LaTeX here, so the drills below stay readable.
const SUB = [['°', '^\\circ '], ['θ', '\\theta '], ['α', '\\alpha '], ['π', '\\pi '], ['×', '\\times '], ['÷', '\\div '], ['≤', '\\le '], ['≥', '\\ge '], ['≠', '\\ne '], ['≈', '\\approx '], ['≡', '\\equiv '], ['√', '\\sqrt '], ['⇒', '\\ \\Rightarrow\\ '], ['…', '\\ldots '], ['±', '\\pm '], ['²', '^2'], ['³', '^3'], ['⁴', '^4'], ['½', '\\tfrac12 '], ['∠', '\\angle '], ['→', '\\to '], [' or ', '\\ \\text{ or }\\ ']];
const mx = s => SUB.reduce((q, [a, b]) => q.split(a).join(b), s).replace(/(\\ |\s)+$/, '').trim();
const tx = s => s.split('$').map((p, i) => (i % 2 ? mx(p) : p)).join('$');
const m = (w, why) => ({ w: mx(w), kind: 'math', why: tx(why) });
const t = (w, why) => ({ w: tx(w), kind: 'text', why: tx(why) });
const out = (q, a, ...steps) => ({ q: tx(q), a: tx(a), steps });
const fr = (n, d = 1) => { [n, d] = red(n, d); return d === 1 ? `${n}` : `${n < 0 ? '-' : ''}\\dfrac{${Math.abs(n)}}{${d}}`; };
// sum([[3,'x²'],[-1,'x'],[4,'']]) gives 3x²-x+4
const sum = ts => { let s = ''; for (const [c, v] of ts) { if (!c) continue; const a = Math.abs(c); s += (c < 0 ? '-' : s ? '+' : '') + (a === 1 && v ? '' : a) + v; } return s || '0'; };
const D = Math.PI / 180, sin = d => Math.sin(d * D), cos = d => Math.cos(d * D), tan = d => Math.tan(d * D);
const asin = v => Math.asin(v) / D, acos = v => Math.acos(v) / D, atan = v => Math.atan(v) / D;
const d1 = v => (Math.abs(v) < 0.05 ? 0 : v).toFixed(1), s3 = v => (Math.abs(v) >= 100 ? String(+v.toPrecision(3)) : v.toPrecision(3));
const all = (f, v, lo, hi, step = 0.5) => { const o = []; for (let a = lo; a <= hi + 1e-9; a += step) if (near(f(a), v, 1e-9)) o.push(a); return o; };
const list = (a, u = '°') => a.map(v => v + u).join(',\\ ');
const EX = { sin: { 0: '0', 30: '\\dfrac12', 45: '\\dfrac{√2}{2}', 60: '\\dfrac{√3}{2}', 90: '1' }, cos: { 0: '1', 30: '\\dfrac{√3}{2}', 45: '\\dfrac{√2}{2}', 60: '\\dfrac12', 90: '0' }, tan: { 0: '0', 30: '\\dfrac{√3}{3}', 45: '1', 60: '√3' } };
const FN = { sin, cos, tan };

module.exports = [
{ id: 'soh', section: 'right', name: 'Find a side and an angle in a right-angled triangle', level: 1, make(r) {
  const A = r.int(25, 65), h = r.int(6, 20), o = h * sin(A), a = h * cos(A), k = r.int(2, 5), x = atan(k / a);
  must(near(o * o + a * a, h * h), 'Pythagoras'); must(near(a * tan(x), k), 'angle');
  return out(`Triangle $PQR$ has a right angle at $Q$. Angle $P=${A}°$ and $PR=${h}$ cm. Find $PQ$ and $QR$. A point $S$ on the line $QR$ has $QS=${k}$ cm. Find angle $QPS$.`, `$PQ=${s3(a)}$ cm, $QR=${s3(o)}$ cm, angle $QPS=${d1(x)}°$`,
    m(`PQ=${h}\\cos${A}°=${a.toFixed(4)}…`, '$PR$ is the hypotenuse and $PQ$ is adjacent to $P$.'), m(`QR=${h}\\sin${A}°=${o.toFixed(4)}…`, '$QR$ is opposite $P$.'), m(`\\tan QPS=\\dfrac{QS}{PQ}=\\dfrac{${k}}{${a.toFixed(4)}…}`, 'Triangle $PQS$ also has its right angle at $Q$.'), m(`QPS=${d1(x)}°`, 'Use $\\tan^{-1}$ on the full value, and round only at the end.'));
} },
{ id: 'partner', section: 'circle', name: 'Find another angle with the same sine, cosine or tangent', level: 1, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), a = r.int(5, 85), b = f === 'sin' ? 180 - a : f === 'cos' ? 360 - a : 180 + a;
  must(near(FN[f](a), FN[f](b)), 'partner');
  const why = { sin: 'Reflecting in the $y$-axis keeps the height the same, and sine is the height.', cos: 'Reflecting in the $x$-axis keeps the $x$-coordinate the same, and cosine is the $x$-coordinate.', tan: 'Half a turn changes both signs, so $\\frac{\\sin}{\\cos}$ stays the same.' }[f];
  return out(`Find the other angle $θ$ between $0°$ and $360°$ with $\\${f}θ=\\${f}${a}°$.`, `$θ=${b}°$`, m(`θ=${f === 'sin' ? `180°-${a}°` : f === 'cos' ? `360°-${a}°` : `180°+${a}°`}=${b}°`, why));
} },
{ id: 'exact', section: 'exact', name: 'Write an exact value for an angle past 90°', level: 1, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), a = r.pick([30, 45, 60]), q = r.int(2, 4), A = q === 2 ? 180 - a : q === 3 ? 180 + a : 360 - a, s = Math.sign(FN[f](A));
  must(near(Math.abs(FN[f](A)), FN[f](a)), 'acute angle'); const v = (s < 0 ? '-' : '') + EX[f][a];
  return out(`Write down the exact value of $\\${f}${A}°$.`, `$${v}$`, m(q === 2 ? `180°-${A}°=${a}°` : q === 3 ? `${A}°-180°=${a}°` : `360°-${A}°=${a}°`, 'The acute angle between the point and the $x$-axis.'), m(`\\${f}${a}°=${EX[f][a]}`, 'From the half square or the half equilateral triangle.'), m(`\\${f}${A}°=${v}`, `For an angle between $${(q - 1) * 90}°$ and $${q * 90}°$, ${{ sin: 'sine', cos: 'cosine', tan: 'tangent' }[f]} is ${s < 0 ? 'negative' : 'positive'}.`));
} },
{ id: 'position', section: 'exact', name: 'Find exact coordinates from a length and a direction', level: 2, make(r) {
  const L = 2 * r.int(2, 9), a = r.pick([30, 60]), q = r.int(2, 4), A = q === 2 ? 180 - a : q === 3 ? 180 + a : 360 - a, h = L / 2;
  const f = (v, root) => `${v < 0 ? '-' : ''}${h}${root ? '√3' : ''}`, x = f(cos(A), a === 30), y = f(sin(A), a === 60);
  must(near(Math.abs(L * cos(A)), a === 30 ? h * Math.sqrt(3) : h) && near(Math.abs(L * sin(A)), a === 60 ? h * Math.sqrt(3) : h), 'parts');
  return out(`$OA=${L}$ and $OA$ makes an angle of $${A}°$ with the positive $x$-axis, measured anticlockwise. Find the exact coordinates of $A$.`, `$(${x},\\ ${y})$`,
    m(`A=(${L}\\cos${A}°,\\ ${L}\\sin${A}°)`, 'Cosine gives the part across and sine gives the part up.'), m(`\\cos${A}°=${cos(A) < 0 ? '-' : ''}${EX.cos[a]},\\qquad\\sin${A}°=${sin(A) < 0 ? '-' : ''}${EX.sin[a]}`, `The acute angle with the $x$-axis is $${a}°$. The signs come from the quarter of the circle.`), m(`A=(${x},\\ ${y})`, `Multiply each by ${L}.`));
} },
{ id: 'other-ratio', section: 'identities', name: 'Find the exact cosine and tangent from a sine', level: 2, make(r) {
  const [p, q, h] = r.pick([[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 15, 17], [15, 8, 17], [7, 24, 25], [24, 7, 25]]), o = r.pick([0, 1]), s = o ? -1 : 1;
  must(p * p + q * q === h * h, 'triple');
  return out(`$θ$ is ${o ? 'obtuse' : 'acute'} and $\\sinθ=\\dfrac{${p}}{${h}}$. Find the exact values of $\\cosθ$ and $\\tanθ$.`, `$\\cosθ=${fr(s * q, h)}$, $\\tanθ=${fr(s * p, q)}$`,
    m(`\\cos^2θ=1-\\dfrac{${p * p}}{${h * h}}=\\dfrac{${q * q}}{${h * h}}`, 'Use $\\sin^2θ+\\cos^2θ=1$.'), m(`\\cosθ=${fr(s * q, h)}`, o ? 'Cosine is negative between $90°$ and $180°$.' : 'Cosine is positive for an acute angle.'), m(`\\tanθ=\\dfrac{\\sinθ}{\\cosθ}=${fr(s * p, q)}`, `The ${h}s cancel.`));
} },
{ id: 'area', section: 'area', name: 'Find an exact area when the angle must be worked out', level: 2, make(r) {
  const a = 2 * r.int(2, 7), b = 2 * r.int(2, 7), C = r.pick([30, 45, 60, 120, 135, 150]), s = r.int(1, 6) * 10, e = s + 360 - C, f = C % 90 === 45 ? 45 : C === 30 || C === 150 ? 30 : 60;
  if (e > 359) return this.make(r);
  const n = a * b / 4, v = f === 30 ? `${n}` : `${n === 1 ? '' : n}√${f === 45 ? 2 : 3}`, num = n * (f === 30 ? 1 : Math.sqrt(f === 45 ? 2 : 3)); must(near(num, a * b * sin(C) / 2) && Number.isInteger(n), 'area');
  return out(`$OP=${a}$ and $OQ=${b}$. Measured anticlockwise from the positive $x$-axis, $OP$ is at $${s}°$ and $OQ$ is at $${e}°$. Find the exact area of triangle $OPQ$.`, `$${v}$`,
    m(`${e}°-${s}°=${e - s}°`, 'The turn from one side to the other. It is more than $180°$.'), m(`∠POQ=360°-${e - s}°=${C}°`, 'The angle inside the triangle is less than $180°$.'), m(`\\text{Area}=½×${a}×${b}×\\sin${C}°`, 'The angle is between the two sides.'), m(`=${a * b / 2}×${EX.sin[f]}=${v}`, C > 90 ? `$\\sin${C}°=\\sin${180 - C}°$. Keep the exact value.` : 'Keep the exact value.'));
} },
{ id: 'sine-side', section: 'sinerule', name: 'Find a side with the sine rule', level: 1, make(r) {
  const A = r.int(30, 75), B = r.int(30, 75), a = r.int(5, 18), b = a * sin(B) / sin(A); if (A === B) return this.make(r);
  must(A + B < 180 && near(b / sin(B), a / sin(A)), 'rule');
  return out(`In triangle $ABC$, $BC=${a}$ cm, angle $A=${A}°$ and angle $B=${B}°$. Find $AC$.`, `$${s3(b)}$ cm`, m(`\\dfrac{AC}{\\sin${B}°}=\\dfrac{${a}}{\\sin${A}°}`, '$AC$ faces $B$, and $BC$ faces $A$.'), m(`AC=\\dfrac{${a}\\sin${B}°}{\\sin${A}°}=${s3(b)}`, `Multiply both sides by $\\sin${B}°$.`));
} },
{ id: 'sine-angle', section: 'sinerule', name: 'Find every possible angle with the sine rule', level: 2, make(r) {
  const A = r.int(28, 60), c = r.int(6, 15), a = r.int(4, 18), k = c * sin(A) / a; if (k > 0.97 || a === c) return this.make(r);
  const C = asin(k), C2 = 180 - C, two = A + C2 < 180; must(two === a < c, 'two answers exactly when the facing side is shorter');
  return out(`In triangle $ABC$, $AB=${c}$ cm, $BC=${a}$ cm and angle $BAC=${A}°$. Find the possible size or sizes of angle $ACB$.`, two ? `$${d1(C)}°$ or $${d1(C2)}°$` : `$${d1(C)}°$ only`,
    m(`\\dfrac{\\sin C}{${c}}=\\dfrac{\\sin${A}°}{${a}}`, '$AB$ faces $C$, and $BC$ faces $A$.'), m(`\\sin C=${k.toFixed(4)}…⇒C=${d1(C)}°`, `Multiply by ${c}, then use $\\sin^{-1}$.`), m(`180°-${d1(C)}°=${d1(C2)}°`, 'This angle has the same sine, so test it.'), m(`${A}°+${d1(C2)}°=${d1(A + C2)}°`, two ? 'This is less than $180°$, so both answers are possible.' : 'This is not less than $180°$, so the obtuse angle does not fit.'));
} },
{ id: 'cos-side', section: 'cosrule', name: 'Find a side with the cosine rule', level: 1, make(r) {
  const b = r.int(5, 15), c = r.int(5, 15), A = r.pick([r.int(25, 85), r.int(95, 150)]), q = b * b + c * c - 2 * b * c * cos(A), a = Math.sqrt(q);
  must(a < b + c && a > Math.abs(b - c), 'triangle');
  return out(`In triangle $ABC$, $AB=${c}$ cm, $AC=${b}$ cm and angle $BAC=${A}°$. Find $BC$.`, `$${s3(a)}$ cm`, m(`BC^2=${b}^2+${c}^2-2×${b}×${c}×\\cos${A}°`, 'Two sides and the angle between them.'), m(`BC^2=${q.toFixed(3)}…`, A > 90 ? 'The cosine is negative, so the last term adds.' : 'Work out the last product before you subtract.'), m(`BC=${s3(a)}`, 'Take the square root.'));
} },
{ id: 'cos-angle', section: 'cosrule', name: 'Find the largest angle from three sides', level: 2, make(r) {
  const a = r.int(4, 11), b = r.int(a + 1, 13), c = r.int(b + 1, a + b - 1); if (c <= b || c >= a + b || a * a + b * b === c * c) return this.make(r);
  const n = a * a + b * b - c * c, k = n / (2 * a * b), C = acos(k); must(near(c * c, a * a + b * b - 2 * a * b * cos(C)), 'rule');
  return out(`A triangle has sides ${a} cm, ${b} cm and ${c} cm. Find its largest angle.`, `$${d1(C)}°$`, m(`\\cosθ=\\dfrac{${a}^2+${b}^2-${c}^2}{2×${a}×${b}}`, `The largest angle faces the longest side, ${c}, so that is the side with the minus sign.`), m(`\\cosθ=\\dfrac{${n}}{${2 * a * b}}`, n < 0 ? 'Negative, so the angle is obtuse.' : 'Positive, so the angle is acute.'), m(`θ=${d1(C)}°`, 'Each cosine belongs to one angle between $0°$ and $180°$, so this is the only answer.'));
} },
{ id: 'bearing', section: 'cosrule', name: 'Find a distance and a bearing', level: 3, make(r) {
  const p = r.int(5, 14), q = r.int(5, 14), b1 = 5 * r.int(4, 14), turn = 5 * r.int(8, 18), b2 = b1 + turn, B = 180 - turn, sq = p * p + q * q - 2 * p * q * cos(B), d = Math.sqrt(sq);
  const x = p * sin(b1) + q * sin(b2), y = p * cos(b1) + q * cos(b2); let br = Math.atan2(x, y) / D; const A = acos((p * p + sq - q * q) / (2 * p * d)); must(near(Math.hypot(x, y), d) && near(br, b1 + A, 1e-6), 'bearing');
  const ff = v => String(Math.round(v)).padStart(3, '0');
  return out(`A ship sails ${p} km from $A$ to $B$ on a bearing of $${ff(b1)}°$, then ${q} km from $B$ to $C$ on a bearing of $${ff(b2)}°$. Find the distance $AC$ and the bearing of $C$ from $A$.`, `$${s3(d)}$ km on a bearing of $${ff(br)}°$`,
    m(`∠ABC=(${b1}°+180°)-${b2}°=${B}°`, 'The bearing from $B$ back to $A$ is a half turn on. Subtract the bearing of $C$.'), m(`AC^2=${p}^2+${q}^2-2×${p}×${q}×\\cos${B}°⇒AC=${d.toFixed(3)}…`, 'Two sides and the angle between them.'), m(`\\cos BAC=\\dfrac{${p}^2+AC^2-${q}^2}{2×${p}×AC}⇒BAC=${d1(A)}°`, 'You now know three sides. The cosine rule gives one answer with no second case to test.'), m(`${b1}°+${d1(A)}°=${d1(br)}°`, 'The ship turned clockwise at $B$, so add. Give three figures.'));
} },
{ id: 'range', section: 'graphs', name: 'Find a greatest or least value and where it happens', level: 2, make(r) {
  const sq = r.pick([0, 1]), A = r.int(2, 9), B = r.nz(-6, 6), f = r.pick(['sin', 'cos']), top = r.pick([0, 1]); if (Math.abs(B) === 1) return this.make(r);
  const g = x => A + B * (sq ? FN[f](x) ** 2 : FN[f](x)); let best = null, at = null; for (let x = 1; x <= 360; x++) { const v = g(x); if (best === null || (top ? v > best + 1e-9 : v < best - 1e-9)) { best = v; at = x; } }
  best = Math.round(best); const need = (best - A) / B; must(near(g(at), best) && [0, 1, -1].includes(need + 0), 'extreme');
  const e = `\\${f}${sq ? '^2' : ''}θ`;
  return out(`Find the ${top ? 'greatest' : 'least'} value of $${sum([[A, '']])}${sum([[1, ''], [B, e]]).slice(1)}$, and the smallest positive $θ$ (in degrees) where it happens.`, `$${best}$, at $θ=${at}°$`,
    m(sq ? `0≤${e}≤1` : `-1≤${e}≤1`, sq ? 'A square cannot be negative.' : 'The point is on a circle of radius 1.'), m(`${e}=${need + 0}`, `The number in front is ${B > 0 ? 'positive' : 'negative'}, so the ${top ? 'greatest' : 'least'} value needs ${e.includes('^') ? 'the square' : 'this'} to be as ${(B > 0) === !!top ? 'big' : 'small'} as possible.`.replace('this', { sin: 'the sine', cos: 'the cosine' }[f])), m(`${A}${B < 0 ? '-' : '+'}${Math.abs(B)}×${need < 0 ? `(${need})` : need + 0}=${best}`, 'Put it into the expression.'), m(`θ=${at}°`, 'This is the first angle after 0 that gives it.'));
} },
{ id: 'read-wave', section: 'graphs', name: 'Find a and b from a wave', level: 2, make(r) {
  const a = r.int(2, 9), b = r.pick([1.5, 2, 3, 4, 5, 6, 9, 0.5]), f = r.pick(['sin', 'cos']), P = 360 / b, x = f === 'sin' ? P / 4 : P / 2, y = f === 'sin' ? a : -a;
  must(near(a * FN[f](b * x), y), 'point');
  return out(`The curve $y=a\\${f} bx$ has $a$ and $b$ positive. ${f === 'sin' ? `Its first maximum for $x>0$ is at $(${x}°,\\ ${y})$.` : `Its first minimum for $x>0$ is at $(${x}°,\\ ${y})$.`} Find $a$ and $b$.`, `$a=${a}$, $b=${b}$`,
    m(`a=${a}`, 'The height above the middle line. The largest value of a sine or cosine is 1.'), m(`\\text{period}=${f === 'sin' ? 4 : 2}×${x}°=${P}°`, f === 'sin' ? 'A sine wave reaches its top after a quarter of a period.' : 'A cosine wave starts at the top and reaches the bottom after half a period.'), m(`b=\\dfrac{360°}{${P}°}=${b}`, `$b$ is the number of waves in $360°$.`));
} },
{ id: 'basic', section: 'solve', name: 'Solve a basic trig equation', level: 1, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), p = r.int(2, 9), q = f === 'tan' ? r.nz(-15, 15) : r.nz(-p + 1, p - 1), k = q / p; if (gcd(p, q) > 1 && f !== 'tan') return this.make(r); if (Math.abs(k) === 1 || (f !== 'tan' && Math.abs(k) === 0.5)) return this.make(r);
  const a = f === 'sin' ? asin(k) : f === 'cos' ? acos(k) : atan(k); let S = (f === 'sin' ? [a, 180 - a, a + 360] : f === 'cos' ? [a, 360 - a] : [a, a + 180, a + 360]).filter(v => v >= 0 && v <= 360); S.sort((x, y) => x - y);
  must(S.length === 2 && S.every(v => near(FN[f](v), k)), 'roots');
  return out(`Solve $${p}\\${f} x=${q}$ for $0°≤x≤360°$.`, `$x=${d1(S[0])}°$ or $x=${d1(S[1])}°$`, m(`\\${f} x=${fr(q, p)}`, `Divide by ${p}.`), m(`\\${f}^{-1}\\left(${fr(q, p)}\\right)=${d1(a)}°`, a < 0 ? 'Outside the interval, but the answers come from it.' : 'The principal value.'), m(`x=${d1(S[0])}°,\\ ${d1(S[1])}°`, { sin: 'The other angle with the same sine is $180°$ minus the first. Add $360°$ to any negative one.', cos: 'The other angle with the same cosine is $360°$ minus the first.', tan: 'Tangent repeats every $180°$.' }[f]));
} },
{ id: 'to-tan', section: 'solve', name: 'Solve an equation with both sin and cos', level: 2, make(r) {
  const a = r.int(2, 9), b = r.nz(-9, 9); if (gcd(a, b) > 1) return this.make(r);
  const k = b / a, p = atan(k), S = [p - 180, p, p + 180].filter(v => v > -180 && v < 180); must(S.length === 2 && S.every(v => near(a * sin(v), b * cos(v))), 'roots');
  return out(`Solve $${a}\\sin x${b > 0 ? '-' : '+'}${sum([[Math.abs(b), '\\cos x']])}=0$ for $-180°<x<180°$.`, `$x=${d1(S[0])}°$ or $x=${d1(S[1])}°$`, m(`${a}\\sin x=${sum([[b, '\\cos x']])}`, 'One function on each side.'), m(`\\tan x=${fr(b, a)}`, `Divide by ${a}\\cos x. If $\\cos x$ were 0 then $\\sin x$ would be 0 too, and they are never both 0.`.replace(`${a}\\cos x`, `$${a}\\cos x$`)), m(`x=${d1(p)}°`, 'The principal value.'), m(`x=${d1(p)}°${p > 0 ? '-' : '+'}180°=${d1(p > 0 ? p - 180 : p + 180)}°`, 'Tangent repeats every $180°$. Choose the one inside the interval.'));
} },
{ id: 'multiple', section: 'multiples', name: 'Solve an exact equation in 2x, 3x or 4x', level: 2, make(r) {
  const f = r.pick(['sin', 'cos', 'tan']), n = r.int(2, 4), a = r.pick([30, 45, 60]), s = r.pick([1, -1]), top = 180 * n, v = s * FN[f](a);
  const T = all(FN[f], v, 0, top); must(T.length >= 2 && T.every(x => near(FN[f](x), v)), 'roots'); const X = T.map(x => +(x / n).toFixed(4));
  return out(`Solve $\\${f}${n}x=${s < 0 ? '-' : ''}${EX[f][a]}$ for $0°≤x≤180°$.`, `$x=${list(X)}$`, m(`0°≤${n}x≤${top}°`, `Multiply the interval by ${n}.`), m(`\\${f}${a}°=${EX[f][a]}`, `So the angles are all $${a}°$ from the $x$-axis. ${s < 0 ? 'Here the value is negative.' : 'Here the value is positive.'}`), m(`${n}x=${list(T)}`, `Every value up to $${top}°$, going round ${f === 'tan' ? '$180°$' : '$360°$'} at a time.`), m(`x=${list(X)}`, `Divide each one by ${n}.`));
} },
{ id: 'shifted', section: 'multiples', name: 'Solve a cosine equation with a shifted angle', level: 3, make(r) {
  const c = 5 * r.int(4, 16), n = 2, p = r.int(3, 9), q = r.int(1, p - 1), k = q / p, a = acos(k); if (gcd(p, q) > 1 || Math.abs(a - c) < 1) return this.make(r);
  const lo = -c, hi = 720 - c, T = []; for (let j = -2; j <= 3; j++) for (const v of [a + 360 * j, -a + 360 * j]) if (v > lo && v < hi) T.push(v); T.sort((x, y) => x - y); const X = T.map(v => (v + c) / n);
  must(X.length === 4 && X.every(x => x > 0 && x < 360 && near(p * cos(2 * x - c), q)), 'roots');
  return out(`Solve $${p}\\cos(2x-${c}°)=${q}$ for $0°<x<360°$.`, `$x=${list(X.map(d1))}$`, m(`-${c}°<2x-${c}°<${hi}°`, 'Double the interval, then subtract.'), m(`\\cos(2x-${c}°)=${fr(q, p)}⇒\\cos^{-1}\\left(${fr(q, p)}\\right)=${a.toFixed(2)}°`, 'The principal value.'), m(`2x-${c}°=${list(T.map(v => v.toFixed(2)))}`, a < c ? `Here $-${a.toFixed(2)}°$ is inside the interval, so it counts. Then add $360°$ to each.` : `Here $-${a.toFixed(2)}°$ is below the interval, so start from the positive ones and add $360°$.`), m(`x=${list(X.map(d1))}`, `Add $${c}°$ first, then halve.`));
} },
{ id: 'model', section: 'models', name: 'Use a wave model for times', level: 3, make(r) {
  const A = r.int(6, 15), B = r.int(2, 5), pk = r.int(3, 9), k = 30, L = A + r.pick([-1, 1]) * r.int(1, B - 1), u = (L - A) / B, a = acos(u), w = a / k, S = [pk - w, pk + w, pk + 12 - w, pk + 12 + w];
  const T = S; if (T.some(v => v <= 0 || v >= 24)) return this.make(r); const f = v => A + B * cos(k * (v - pk)); must(T.every(v => near(f(v), L)) && f(pk) > L, 'model');
  const cl = v => { let q = Math.round(v * 60); return `${String(Math.floor(q / 60)).padStart(2, '0')}${String(q % 60).padStart(2, '0')}`; };
  return out(`The depth of water, $d$ metres, $t$ hours after midnight is $d=${A}+${B}\\cos(30t-${30 * pk})°$ for $0≤t≤24$. State the greatest depth, and find when the depth is more than ${L} metres, to the nearest minute.`, `Greatest depth ${A + B} m. More than ${L} m from ${cl(T[0])} to ${cl(T[1])} and from ${cl(T[2])} to ${cl(T[3])}.`,
    m(`${A}+${B}=${A + B}\\text{ m}`, 'The largest value of the cosine is 1.'), m(`\\cos(30t-${30 * pk})°=${fr(L - A, B)}`, `Put $d=${L}$ and rearrange.`), m(`30t-${30 * pk}=±${a.toFixed(2)},\\ 360±${a.toFixed(2)}`, `$30t-${30 * pk}$ goes from $-${30 * pk}$ to $${720 - 30 * pk}$. One cycle is 12 hours, so there are two in the day.`), m(`t=${T.map(v => v.toFixed(3)).join(',\\ ')}`, `Add ${30 * pk}, then divide by 30.`), t(`From ${cl(T[0])} to ${cl(T[1])} and from ${cl(T[2])} to ${cl(T[3])}.`, `Multiply the decimal part of each by 60. The depth is greatest at $t=${pk}$ and $t=${pk + 12}$, so it is more than ${L} m between each pair.`));
} },
{ id: 'quadratic', section: 'quadratics', name: 'Solve a quadratic using sin² + cos² = 1', level: 3, make(r) {
  const [f, g] = r.pick([['cos', 'sin'], ['sin', 'cos']]), a = r.int(3, 6), e = r.pick([1, -1]), b = r.int(2, 4); // (a f - e)(f + b) = a f^2 + (ab - e) f - eb
  const mid = a * b - e, c = -e * b; // a(1-g^2)+mid f + c = 0  =>  a g^2 = mid f + a + c
  const k = e / a, p = f === 'cos' ? acos(k) : asin(k), S = (f === 'cos' ? [p, 360 - p] : [p, 180 - p, p + 360]).filter(v => v >= 0 && v <= 360).sort((x, y) => x - y);
  if (a + c === 0) return this.make(r); must(S.length === 2 && S.every(v => near(a * FN[g](v) ** 2, mid * FN[f](v) + a + c, 1e-6)), 'roots');
  return out(`Solve $${a}\\${g}^2x=${sum([[mid, `\\${f} x`], [a + c, '']])}$ for $0°≤x≤360°$, showing detailed reasoning.`, `$x=${d1(S[0])}°$ or $x=${d1(S[1])}°$`, m(`${a}(1-\\${f}^2x)=${sum([[mid, `\\${f} x`], [a + c, '']])}`, `Only the square can be swapped, so write everything in $\\${f} x$.`), m(`${sum([[a, `\\${f}^2x`], [mid, `\\${f} x`], [c, '']])}=0`, 'Expand and collect on one side.'), m(`(${a}\\${f} x${e > 0 ? '-' : '+'}1)(\\${f} x+${b})=0`, 'Show the factorising.'), t(`$\\${f} x=-${b}$ has no solutions, because it is less than $-1$.`, 'Give a reason for the value you reject.'), m(`\\${f} x=${fr(e, a)}⇒x=${d1(S[0])}°,\\ ${d1(S[1])}°`, f === 'cos' ? 'The two answers add to $360°$.' : `The other angle is $180°$ minus the principal value${p < 0 ? ', and the negative one needs $360°$ added' : ''}.`));
} },
{ id: 'factor', section: 'quadratics', name: 'Solve by factorising, without losing answers', level: 2, make(r) {
  const [f, g] = r.pick([['sin', 'cos'], ['cos', 'sin']]), a = r.int(2, 9), b = r.nz(-a + 1, a - 1); if (gcd(a, b) > 1) return this.make(r); const k = b / a, p = g === 'cos' ? acos(k) : asin(k);
  const Z = f === 'sin' ? [0, 180, 360] : [90, 270], S = (g === 'cos' ? [p, 360 - p] : [p, 180 - p, p + 360]).filter(v => v >= 0 && v <= 360), X = [...Z, ...S].sort((x, y) => x - y); must(S.length === 2 && X.every(v => near(a * sin(v) * cos(v), b * FN[f](v), 1e-6)), 'roots');
  const sh = v => (Number.isInteger(+v.toFixed(6)) ? String(Math.round(v)) : d1(v));
  return out(`Solve $${a}\\sin x\\cos x=${sum([[b, `\\${f} x`]])}$ for $0°≤x≤360°$.`, `$x=${list(X.map(sh))}$`, m(`\\${f} x(${a}\\${g} x${b > 0 ? '-' : '+'}${Math.abs(b)})=0`, `Take everything to one side and factorise. Dividing by $\\${f} x$ would lose answers.`), m(`\\${f} x=0 or \\${g} x=${fr(b, a)}`, 'One of the factors must be 0.'), m(`\\${f} x=0:\\ x=${list(Z)}`, 'Read these from the graph, and check the ends of the interval.'), m(`\\${g} x=${fr(b, a)}:\\ x=${list(S.sort((x, y) => x - y).map(sh))}`, 'Find both answers in the interval.'));
} },
];
