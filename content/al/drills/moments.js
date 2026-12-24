// Fresh-number practice for "Moments". g = 9.8. Every answer is computed and tested inside make().
const must = (ok, m) => { if (!ok) throw Error('check failed: ' + m); };
const g = 9.8, rad = Math.PI / 180, S = d => Math.sin(d * rad), C = d => Math.cos(d * rad);
const near = (a, b) => Math.abs(a - b) < 1e-9 * (1 + Math.abs(a));
const N = x => String(+x.toFixed(4));                                   // exact short decimals, no trailing zeros
const S3 = x => { const p = Math.max(0, 2 - Math.floor(Math.log10(Math.abs(+x.toPrecision(3))))), s = x.toFixed(p); return +s >= 1000 ? String(Math.round(x / 10) * 10) : s; };
const S5 = x => x.toFixed(Math.max(0, 4 - Math.floor(Math.log10(Math.abs(x)))));
const eq = x => (near(+N(x), x) && near(+S3(x), x) ? `=${S3(x)}` : `=${S5(x)}\\ldots=${S3(x)}`);
const c1 = x => (x === 1 ? '' : N(x));
const gcd = (a, b) => (b ? gcd(b, a % b) : a);
const fr = (n, d) => { const h = gcd(n, d); n /= h; d /= h; return d === 1 ? `${n}` : `\\tfrac{${n}}{${d}}`; };
const m = (w, why) => ({ w, kind: 'math', why });
const t = (w, why) => ({ w, kind: 'text', why });
const again = (id, r) => module.exports.find(d => d.id === id).make(r);

module.exports = [
{ id: 'mom-total', section: 'turn', name: 'Find the total moment about a point', level: 1, make(r) {
  const L = r.int(4, 8), k = r.int(1, L - 1), P = r.int(2, 15), Q = r.int(2, 15), R = r.int(2, 15), a = P * k, b = Q * (L - k), z = b - a; must(near(P * k - Q * (L - k), -z), 'total');
  return { q: `A light rod $AB$ is horizontal and ${L} m long, and $AC=${k}$ m. Forces of ${P} N down at $A$, ${R} N up at $C$ and ${Q} N down at $B$ act on it. Find the total moment about $C$.`, a: z ? `$${Math.abs(z)}$ N m ${z > 0 ? 'clockwise' : 'anticlockwise'}` : '0',
    steps: [m(`${P}\\times${k}=${a}\\text{ anticlockwise}`, 'It pushes the left end down.'), t(`The ${R} N force passes through $C$, so it has no moment about $C$.`, 'Its distance is 0.'), m(`${Q}\\times${L - k}=${b}\\text{ clockwise}`, `$B$ is $${L}-${k}=${L - k}$ m from $C$.`), z ? m(`${Math.max(a, b)}-${Math.min(a, b)}=${Math.abs(z)}\\text{ ${z > 0 ? 'clockwise' : 'anticlockwise'}}`, 'Opposite turns cancel.') : m(`${a}-${b}=0`, 'The two turns cancel exactly.')] };
} },
{ id: 'mom-angle', section: 'angle', name: 'Find the moment of a force at an angle', level: 1, make(r) {
  const F = r.int(5, 40), l = r.int(4, 30) / 10, q = r.pick([20, 25, 35, 40, 50, 55, 65, 70]), M = F * l * S(q); must(M < F * l && near(M, F * C(90 - q) * l), 'angle');
  return { q: `A rod $AB$ is ${N(l)} m long. A force of ${F} N acts at $B$, at $${q}^\\circ$ to the rod. Find the size of its moment about $A$, to 3 significant figures.`, a: `$${S3(M)}$ N m`, steps: [m(`${F}\\sin${q}^\\circ`, 'The part at right angles to the rod.'), m(`${F}\\sin${q}^\\circ\\times${N(l)}${eq(M)}`, 'The part along the rod passes through $A$, so it has no moment.')] };
} },
{ id: 'mom-weight', section: 'angle', name: 'Find the moment of the weight of a sloping rod', level: 2, make(r) {
  const M = r.int(2, 12), l = r.int(2, 9), q = r.pick([25, 35, 40, 50, 55, 65]), v = r.int(0, 1), W = M * g * l / 2 * (v ? S(q) : C(q)); must(W < M * g * l / 2, 'weight');
  return { q: `A uniform rod $AB$ of mass ${M} kg and length ${l} m makes $${q}^\\circ$ with the ${v ? 'vertical' : 'horizontal'}. Find the size of the moment of its weight about $A$.`, a: `$${S3(W)}$ N m`,
    steps: [t(`The weight $${M}g$ acts ${N(l / 2)} m along the rod.`, 'Uniform means the midpoint.'), m(`\\text{horizontal distance}=${N(l / 2)}\\${v ? 'sin' : 'cos'}${q}^\\circ`, `The weight is vertical, so its distance is horizontal. That side is ${v ? 'opposite the angle with the vertical' : 'next to the angle with the horizontal'}.`), m(`${M}\\times9.8\\times${N(l / 2)}\\${v ? 'sin' : 'cos'}${q}^\\circ${eq(W)}`, 'Force times perpendicular distance.')] };
} },
{ id: 'mom-beam', section: 'balance', name: 'Find the reactions at two supports', level: 1, make(r) {
  const L = r.int(4, 10), c = r.int(Math.ceil(L / 2) + 1, L), M = r.int(5, 30), P = r.int(10, 70), x = r.int(1, c - 1), Rc = (M * L / 2 + P * x) * g / c, Ra = (M + P) * g - Rc; must(Ra > 0 && Rc > 0 && near(Ra * c, M * g * (c - L / 2) + P * g * (c - x)), 'about C');
  const end = c === L;
  return { q: `A uniform beam $AB$ of length ${L} m and mass ${M} kg rests horizontally on supports at $A$ and ${end ? '$B$' : `$C$, where $AC=${c}$ m`}. A load of ${P} kg is placed ${x} m from $A$. Find both reactions.`, a: `$${S3(Ra)}$ N at $A$, $${S3(Rc)}$ N at $${end ? 'B' : 'C'}$`,
    steps: [m(`\\text{About }A:\\quad ${c}R=${M}g\\times${N(L / 2)}+${P}g\\times${x}`, 'The reaction at $A$ has no moment about $A$.'), m(`R=\\dfrac{${N(M * L / 2 + P * x)}g}{${c}}${eq(Rc)}\\text{ N}`, `This is the reaction at $${end ? 'B' : 'C'}$.`), m(`R_A=${M + P}g-R${eq(Ra)}\\text{ N}`, 'Forces up equal forces down. Use the unrounded $R$.')] };
} },
{ id: 'mom-place', section: 'balance', name: 'Find where a load must go', level: 2, make(r) {
  const c = r.int(4, 9), M = r.int(2, 12) * 2, P = r.int(10, 60), k = r.int(2, 3), x = (c * (M + P) * k / (k + 1) - M * c / 2) / P; if (!(x > c / 2 && x < c)) return again('mom-place', r); const RB = (M * c / 2 + P * x) / c, RA = M + P - RB; must(near(RB, k * RA), 'ratio');
  return { q: `A uniform beam $AB$ of length ${c} m and mass ${M} kg rests horizontally on supports at $A$ and $B$. A load of ${P} kg is placed so that the reaction at $B$ is ${k === 2 ? 'twice' : 'three times'} the reaction at $A$. Find the distance of the load from $A$.`, a: `$${S3(x)}$ m`,
    steps: [m(`R+${k}R=${M + P}g\\ \\Rightarrow\\ ${k}R=${fr(k * (M + P), k + 1)}g`, 'Forces up equal forces down. This is the reaction at $B$.'), m(`\\text{About }A:\\quad ${fr(k * (M + P), k + 1)}g\\times${c}=${M}g\\times${N(c / 2)}+${P}g\\,x`, 'The weight of the beam acts at the middle.'), m(`${fr(k * (M + P) * c, k + 1)}=${N(M * c / 2)}+${P}x`, 'Divide by $g$.'), m(`x${eq(x)}\\text{ m}`, 'Solve.')] };
} },
{ id: 'mom-centre', section: 'nonuniform', name: 'Find the centre of mass of a non-uniform beam', level: 2, make(r) {
  const L = r.int(4, 9), a = r.int(1, 4) / 4, b = r.int(1, 4) / 4, k = r.int(2, 5), D = L - b, x = (k * a + D) / (k + 1); must(near(k * (x - a), D - x), 'centre');
  return { q: `A non-uniform beam $AB$ of length ${L} m hangs horizontally from vertical ropes at $C$ and $D$, where $AC=${N(a)}$ m and $DB=${N(b)}$ m. The tension at $C$ is ${k} times the tension at $D$. Find the distance of the centre of mass from $A$.`, a: `$${S3(x)}$ m`,
    steps: [m(`T_D=T,\\quad T_C=${k}T,\\quad W=${k + 1}T`, 'One letter for both tensions. Forces up equal the weight.'), m(`AD=${L}-${N(b)}=${N(D)}`, 'Measure every distance from $A$.'), m(`\\text{About }A:\\quad ${k}T\\times${N(a)}+T\\times${N(D)}=${k + 1}T\\,x`, 'The ropes turn it one way and the weight turns it the other way.'), m(`x=\\dfrac{${N(k * a + D)}}{${k + 1}}${eq(x)}\\text{ m}`, '$T$ cancels.')] };
} },
{ id: 'mom-tilt', section: 'tilt', name: 'Find the greatest load before a plank tilts', level: 2, make(r) {
  const h = r.int(2, 5), L = 2 * h, d = h + r.int(1, 3) / 2; if (d >= L) return again('mom-tilt', r); const M = r.int(6, 40), c = r.int(1, h - 1), P = M * (d - h) / (L - d); must(near(M * (d - h), P * (L - d)) && near((M + P) * (d - c), M * (h - c) + P * (L - c)), 'tilt');
  return { q: `A uniform plank $AB$ of length ${L} m and mass ${M} kg rests horizontally on supports at $C$ and $D$, ${c} m and ${N(d)} m from $A$. Find the greatest mass that can be placed at $B$ without tilting the plank.`, a: `$${S3(P)}$ kg`,
    steps: [m(`R_C=0`, 'About to tilt about $D$, so the plank is leaving $C$.'), m(`\\text{Weight to }D:\\ ${N(d)}-${h}=${N(d - h)},\\qquad B\\text{ to }D:\\ ${L}-${N(d)}=${N(L - d)}`, 'The weight acts at the midpoint.'), m(`${M}g\\times${N(d - h)}=mg\\times${N(L - d)}`, 'Moments about $D$, so its reaction has no moment.'), m(`m${eq(P)}`, 'Divide by $g$, then solve.')] };
} },
{ id: 'mom-walk', section: 'tilt', name: 'Find how far someone can walk past a support', level: 2, make(r) {
  const h = r.int(3, 6), L = 2 * h, d = h + r.int(1, 2), M = r.int(10, 40), P = r.int(40, 90), x = M * (d - h) / P; if (x >= L - d) return again('mom-walk', r); must(near(P * x, M * (d - h)), 'walk');
  return { q: `A uniform plank $AB$ of length ${L} m and mass ${M} kg rests on supports at $A$ and $D$, where $AD=${d}$ m. A person of mass ${P} kg walks past $D$ towards $B$. How far past $D$ can they go before the plank tilts?`, a: `$${S3(x)}$ m`,
    steps: [m(`R_A=0`, 'The plank is about to lift off $A$.'), m(`${M}g\\times${d - h}=${P}g\\times x`, `Moments about $D$. The weight acts $${d}-${h}=${d - h}$ m from $D$.`), m(`x=\\dfrac{${M * (d - h)}}{${P}}${eq(x)}\\text{ m}`, '$g$ cancels.')] };
} },
{ id: 'mom-hinge', section: 'hinge', name: 'Find a tension and the force at a hinge', level: 3, make(r) {
  const l = 2 * r.int(1, 3), M = r.int(2, 9), P = r.int(1, 9), q = r.pick([25, 30, 35, 40, 50, 55, 60]), T = (M / 2 + P) * g / S(q), X = T * C(q), Y = (M + P) * g - T * S(q), F = Math.hypot(X, Y); must(near(Y, M * g / 2), 'about B');
  return { q: `A uniform rod $AB$ of length ${l} m and mass ${M} kg is hinged to a vertical wall at $A$. It is held horizontal by a light wire from $B$ to a point on the wall above $A$, at $${q}^\\circ$ to the rod. A load of ${P} kg hangs from $B$. Find the tension and the magnitude of the force at the hinge.`, a: `$${S3(T)}$ N and $${S3(F)}$ N`,
    steps: [m(`\\text{About }A:\\quad T\\sin${q}^\\circ\\times${l}=${M}g\\times${N(l / 2)}+${P}g\\times${l}`, 'The unknown force at $A$ has no moment about $A$.'), m(`T=\\dfrac{${N(M / 2 + P)}g}{\\sin${q}^\\circ}${eq(T)}\\text{ N}`, `Divide by ${l}, then by the sine.`), m(`X=T\\cos${q}^\\circ=${S5(X)}`, 'Horizontally. Use the unrounded tension.'), m(`Y=${M + P}g-T\\sin${q}^\\circ=${S5(Y)}`, 'Vertically, with both weights.'), m(`\\sqrt{X^2+Y^2}${eq(F)}\\text{ N}`, 'The two parts are at right angles.')] };
} },
{ id: 'mom-string', section: 'hinge', name: 'Find the least friction for a rod held by a string', level: 3, make(r) {
  const l = 2 * r.int(2, 4), k = r.int(l / 2 + 1, l), M = r.int(3, 12), q = r.pick([35, 40, 50, 55, 65]), T = M * g * l / 2 * C(q) / k, F = T * S(q), R = M * g - T * C(q), mu = F / R; must(R > 0 && near(R * S(q) + F * C(q), M * g * S(q)), 'along the rod');
  return { q: `A uniform rod $AB$ of length ${l} m and mass ${M} kg has $A$ on rough horizontal ground, and makes $${q}^\\circ$ with the ground. It is held by a light string at right angles to the rod, attached ${k} m from $A$. Find the tension and the least possible coefficient of friction.`, a: `$${S3(T)}$ N and $\\mu=${S3(mu)}$`,
    steps: [m(`\\text{About }A:\\quad ${k}T=${M}g\\times${l / 2}\\cos${q}^\\circ`, 'The string is at right angles to the rod, so its distance is the length along the rod.'), m(`T${eq(T)}\\text{ N}`, 'Divide.'), m(`F=T\\sin${q}^\\circ=${S5(F)}`, `The string makes $${q}^\\circ$ with the vertical.`), m(`R=${M}g-T\\cos${q}^\\circ=${S5(R)}`, 'The string holds up part of the weight.'), m(`\\mu=\\dfrac FR${eq(mu)}`, 'The least value is when the rod is about to slip.')] };
} },
{ id: 'mom-ladder', section: 'ladder', name: 'Find the forces on a ladder', level: 2, make(r) {
  const l = 2 * r.int(2, 5), M = r.int(8, 30), q = r.pick([50, 55, 60, 65, 70]), Q = M * g * C(q) / (2 * S(q)), mu = Q / (M * g); must(near(mu, 1 / (2 * Math.tan(q * rad))), 'ladder');
  return { q: `A uniform ladder of length ${l} m and mass ${M} kg rests at $${q}^\\circ$ to rough horizontal ground, against a smooth vertical wall. Find the force from the wall, and the least possible coefficient of friction at the ground.`, a: `$${S3(Q)}$ N and $\\mu=${S3(mu)}$`,
    steps: [m(`\\text{About the foot:}\\quad S\\times${l}\\sin${q}^\\circ=${M}g\\times${l / 2}\\cos${q}^\\circ`, '$S$ is horizontal, so it uses the height. The weight uses the horizontal distance.'), m(`S${eq(Q)}\\text{ N}`, 'Divide.'), m(`F=S,\\qquad R=${M}g`, 'Balance horizontally and vertically.'), m(`\\mu=\\dfrac{S}{${M}g}${eq(mu)}`, 'Limiting friction gives the least value.')] };
} },
{ id: 'mom-climb', section: 'ladder', name: 'Find how far up a ladder someone can climb', level: 3, make(r) {
  const l = 2 * r.int(2, 4), M = r.int(5, 12) * 2, P = r.int(50, 90), q = r.pick([55, 60, 65, 70]), mu = r.int(20, 50) / 100, k = mu * (M + P), x = (k * l * Math.tan(q * rad) - M * l / 2) / P; if (!(x > 0.5 && x < l - 0.3)) return again('mom-climb', r); must(near(k * l * S(q), (M * l / 2 + P * x) * C(q)), 'climb');
  return { q: `A uniform ladder of length ${l} m and mass ${M} kg rests at $${q}^\\circ$ to horizontal ground, against a smooth vertical wall. The coefficient of friction at the ground is $${N(mu)}$. How far up the ladder can a person of mass ${P} kg climb before it slips?`, a: `$${S3(x)}$ m`,
    steps: [m(`R=${M}g+${P}g=${M + P}g`, 'The smooth wall gives no vertical force.'), m(`S=F=${N(mu)}\\times${M + P}g=${N(k)}g`, 'About to slip, so friction is $\\mu R$. It balances the wall force.'), m(`${N(k)}g\\times${l}\\sin${q}^\\circ=${M}g\\times${l / 2}\\cos${q}^\\circ+${P}g\\times x\\cos${q}^\\circ`, 'Moments about the foot.'), m(`${N(k * l)}\\tan${q}^\\circ=${M * l / 2}+${P}x`, `Divide every term by $g\\cos${q}^\\circ$.`), m(`x${eq(x)}\\text{ m}`, 'Solve.')] };
} },
{ id: 'mom-rough', section: 'ladder', name: 'Find the angle of a ladder that is rough at both ends', level: 3, make(r) {
  const a = r.int(2, 5), b = r.int(2, 6), D = a * b + 1, T0 = (D - 2) / (2 * b), th = Math.atan(T0) / rad; if (D <= 2) return again('mom-rough', r); const R = a * b / D, Q = b / D, G = 1 / D; must(near(R + G, 1) && near(Q, R / a) && near(G, Q / b) && near(1, 2 * Q * T0 + 2 * G), 'rough');
  return { q: `A uniform ladder is in limiting equilibrium against a rough vertical wall, with its foot on rough horizontal ground. The coefficient of friction is $\\frac1{${a}}$ at the ground and $\\frac1{${b}}$ at the wall. Find the angle the ladder makes with the ground.`, a: `$${S3(th)}^\\circ$`,
    steps: [m(`F=${fr(1, a)}R=S,\\qquad G=${fr(1, b)}S=${fr(1, a * b)}R`, '$F$ and $G$ are the friction at the ground and at the wall. Horizontally, $F=S$.'), m(`R+${fr(1, a * b)}R=W\\ \\Rightarrow\\ R=${fr(a * b, D)}W,\\ S=${fr(b, D)}W,\\ G=${fr(1, D)}W`, 'Balance vertically. $G$ acts up the wall.'), m(`Wa\\cos\\theta=S\\times2a\\sin\\theta+G\\times2a\\cos\\theta`, 'Moments about the foot, with length $2a$.'), m(`1=${fr(2 * b, D)}\\tan\\theta+${fr(2, D)}`, 'Divide by $Wa\\cos\\theta$.'), m(`\\tan\\theta=${fr(D - 2, 2 * b)}\\ \\Rightarrow\\ \\theta=${S3(th)}^\\circ`, 'Solve.')] };
} },
{ id: 'mom-peg', section: 'contacts', name: 'Find the force from a smooth edge under a rod', level: 3, make(r) {
  const [p, b, h] = r.pick([[3, 4, 5], [4, 3, 5], [5, 12, 13], [7, 24, 25], [8, 15, 17]]), l = 2 * r.int(3, 6), k = r.int(l / 2 + 1, l), W = h * r.int(2, 12), Q = W * (l / 2) * b / h / k, R = W - Q * b / h, F = Q * p / h, K = Math.hypot(R, F), ht = k * p / h; must(R > 0 && near(R * p / h + F * b / h, W * p / h), 'along the rod');
  if (!near(+N(ht), ht)) return again('mom-peg', r);
  return { q: `A uniform rod $AB$ of length ${l} m and weight ${W} N has $A$ on rough horizontal ground. It rests on the smooth top edge of a wall ${N(ht)} m high, at angle $\\theta$ to the ground, where $\\sin\\theta=\\frac{${p}}{${h}}$. Find the force from the wall and the contact force at $A$.`, a: `$${S3(Q)}$ N and $${S3(K)}$ N`,
    steps: [m(`${N(ht)}\\div\\tfrac{${p}}{${h}}=${k}\\text{ m}`, 'The distance along the rod from $A$ to the edge. It is the hypotenuse.'), m(`\\text{About }A:\\quad N\\times${k}=${W}\\times${l / 2}\\times\\tfrac{${b}}{${h}}`, 'The edge pushes at right angles to the rod. The weight uses a horizontal distance.'), m(`N${eq(Q)}\\text{ N}`, 'Divide.'), m(`R=${W}-\\tfrac{${b}}{${h}}N=${S5(R)},\\qquad F=\\tfrac{${p}}{${h}}N=${S5(F)}`, 'Balance vertically and horizontally.'), m(`\\sqrt{R^2+F^2}${eq(K)}\\text{ N}`, 'The contact force is both parts together.')] };
} },
{ id: 'mom-lamina', section: 'lamina', name: 'Hold a tilted rectangle in place', level: 3, make(r) {
  const a = r.int(3, 10), b = r.int(2, 8), W = r.int(10, 80), q = r.pick([10, 15, 20, 25, 30]), P = (W * C(q) * a / 2 - W * S(q) * b / 2) / a; if (P * a < 0.15 * W * a) return again('mom-lamina', r); const d = Math.hypot(a, b) / 2 * Math.cos(q * rad + Math.atan2(b, a)); must(near(P * a, W * d), 'lamina');
  return { q: `A uniform rectangular lamina $ABCD$ has $AB=${a}$ m, $BC=${b}$ m and weight ${W} N. Corner $A$ is on rough horizontal ground, and $AB$ makes $${q}^\\circ$ with the ground, with the lamina above $AB$. A force $P$ at $B$, at right angles to $AB$, holds it. Find $P$.`, a: `$${S3(P)}$ N`,
    steps: [m(`${W}\\cos${q}^\\circ\\times${N(a / 2)}=${S5(W * C(q) * a / 2)}`, 'The part of the weight at right angles to $AB$ turns it clockwise about $A$.'), m(`${W}\\sin${q}^\\circ\\times${N(b / 2)}=${S5(W * S(q) * b / 2)}`, 'The part along $AB$ acts half the width above it, and turns it the other way.'), m(`${a}P=${S5(W * C(q) * a / 2)}-${S5(W * S(q) * b / 2)}`, 'Moments about $A$ balance.'), m(`P${eq(P)}\\text{ N}`, 'Divide, using unrounded values.')] };
} },
];
