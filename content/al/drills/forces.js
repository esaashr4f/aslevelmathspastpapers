// Fresh-number practice for "Forces and Newton's laws". g = 9.8 unless a question says otherwise.
const G = 9.8, rad = d => d * Math.PI / 180, S = d => Math.sin(rad(d)), C = d => Math.cos(rad(d)), deg = x => x * 180 / Math.PI;
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const need = ok => { if (!ok) throw Error('drill check failed'); };
// ex: tidy exact decimal. f3: 3 significant figures, or the exact value when that is shorter. f4: a value on the way.
const ex = x => String(Number(x.toFixed(6)));
const f3 = x => { need(isFinite(x)); const p = Number(x.toPrecision(3)); return near(p, x) ? ex(x) : Math.abs(x) >= 1000 ? String(p) : x.toPrecision(3); };
const f4 = x => Math.abs(x - Number(x.toFixed(4))) < 1e-9 ? ex(x) : (Math.trunc(x * 1e4) / 1e4).toFixed(4) + '\\ldots';
const m = (w, why) => ({ w, kind: 'math', why }), t = (w, why) => ({ w, kind: 'text', why });
const co = (n, s) => (s && n === 1 ? '' : s && n === -1 ? '-' : ex(n)) + s;
// poly([[3,'t^2'],[-1,'t'],[4,'']]) gives 3t^2-t+4, leaving out zero terms
const poly = a => a.filter(([c]) => Math.abs(c) > 1e-9).map(([c, s], i) => (c < 0 ? '-' : i ? '+' : '') + co(Math.abs(c), s)).join('') || '0';
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const frac = (a, b) => { const g = gcd(a, b) * (b < 0 ? -1 : 1); a /= g; b /= g; return b === 1 ? String(a) : `${a < 0 ? '-' : ''}\\tfrac{${Math.abs(a)}}{${b}}`; };
// start again with new numbers when these would not make a sensible question
const redo = (id, r) => module.exports.find(d => d.id === id).make(r);
// vec(3,-2) gives 3\mathbf i-2\mathbf j, leaving out zero parts
const vec = (x, y) => poly([[x, '\\mathbf i'], [y, '\\mathbf j']]);
const br = (x, y) => `(${vec(x, y)})`;
module.exports = [
{ id: 'forces-weight', section: 'weight', name: 'Mass and weight', level: 1,
  make(r) {
    const k = r.int(0, 1), n = r.int(2, 60) / 2; need(near(n * G / G, n));
    return k ? { q: `A block has weight ${ex(n)} N. Find its mass.`, a: `$${f3(n / G)}$ kg`, steps: [m(`${ex(n)}=m\\times9.8`, 'Weight is already a force. Use $W=mg$.'), m(`m=\\frac{${ex(n)}}{9.8}=${f3(n / G)}\\text{ kg}`, 'Divide by $g$.')] }
      : { q: `A block has mass ${ex(n)} kg. Find its weight.`, a: `$${ex(n * G)}$ N`, steps: [m(`W=mg=${ex(n)}\\times9.8`, 'Weight is the force of gravity on it.'), m(`W=${ex(n * G)}\\text{ N}`, 'It acts vertically downwards.')] };
  } },
{ id: 'forces-lifted', section: 'first', name: 'Reaction when a rope helps', level: 1,
  make(r) {
    const M = r.int(2, 30), T = r.int(2, Math.floor(M * G) - 1), up = r.int(0, 2) > 0, R = up ? M * G - T : M * G + T; need(R > 0);
    return { q: up ? `A box of mass ${M} kg rests on level ground. A vertical rope pulls it upwards with tension ${T} N, but it stays on the ground. Find the normal reaction, and the tension that would just lift it.` : `A box of mass ${M} kg rests on level ground. Someone pushes vertically down on it with a force of ${T} N. Find the normal reaction.`,
      a: up ? `$${ex(R)}$ N, and $${ex(M * G)}$ N` : `$${ex(R)}$ N`,
      steps: [m(up ? `R+${T}=${M}\\times9.8` : `R=${M}\\times9.8+${T}`, 'The box is at rest, so the forces up equal the forces down.'),
        m(`R=${ex(R)}\\text{ N}`, up ? 'The rope carries part of the weight.' : 'The ground must support the weight and the push.'),
        ...(up ? [m(`R=0\\;\\Rightarrow\\;T=${M}\\times9.8=${ex(M * G)}\\text{ N}`, 'Contact is lost when the reaction is zero.')] : [])] };
  } },
{ id: 'forces-second-law', section: 'second', name: 'Use F = ma along a level road', level: 1,
  make(r) {
    const M = r.int(8, 20) * 100, a = r.int(2, 25) / 10, res = r.int(2, 12) * 50, D = res + M * a, u = r.int(3, 15), T = r.int(3, 8); need(near((D - res) / M, a));
    return { q: `A car of mass ${M} kg moves on a level road with driving force ${ex(D)} N and total resistance ${res} N. It passes a sign at ${u} m s⁻¹. Find its acceleration, and its speed ${T} s later.`,
      a: `$${ex(a)}$ m s⁻² and $${ex(u + a * T)}$ m s⁻¹`,
      steps: [m(`${ex(D)}-${res}=${M}a`, 'Resultant force equals mass times acceleration.'),
        m(`a=\\frac{${ex(D - res)}}{${M}}=${ex(a)}\\text{ m s}^{-2}`, 'Divide by the mass.'),
        m(`v=${u}+${ex(a)}\\times${T}=${ex(u + a * T)}\\text{ m s}^{-1}`, 'The forces are constant, so $v=u+at$ holds.')] };
  } },
{ id: 'forces-stopping', section: 'second', name: 'Find a force from the motion', level: 2,
  make(r) {
    const M = r.int(2, 40) / 10, u = r.int(2, 12), s = r.int(2, 30), a = u * u / (2 * s); if (a > 7) return redo('forces-stopping', r); need(near(u * u - 2 * a * s, 0));
    return { q: `A block of mass ${ex(M)} kg slides along a level surface. Its speed falls from ${u} m s⁻¹ to 0 in ${s} m. Find the friction, assuming that it is constant.`, a: `$${f3(M * a)}$ N`,
      steps: [m(`0=${u}^2+2a(${s})\\;\\Rightarrow\\;a=-${f4(a)}`, 'Use $v^2=u^2+2as$. Negative means slowing down.'),
        m(`-F=${ex(M)}\\times(-${f4(a)})`, 'Friction is the only horizontal force, and it acts backwards.'),
        m(`F=${f3(M * a)}\\text{ N}`, 'The signs cancel.')] };
  } },
{ id: 'forces-lift', section: 'vertical', name: 'A person in a lift', level: 2,
  make(r) {
    const M = r.int(40, 95), a = r.int(2, 25) / 10, k = r.int(0, 3), up = k === 0 || k === 3, R = M * (G + (up ? a : -a)); need(R > 0);
    const W = [`moving upwards and speeding up at ${ex(a)} m s⁻²`, `moving downwards and speeding up at ${ex(a)} m s⁻²`, `moving upwards and slowing down at ${ex(a)} m s⁻²`, `moving downwards and slowing down at ${ex(a)} m s⁻²`][k];
    return { q: `A person of mass ${M} kg stands in a lift that is ${W}. Find the force of the floor on the person.`, a: `$${f3(R)}$ N upwards`,
      steps: [t(`The acceleration is ${up ? 'upwards' : 'downwards'}.`, k < 2 ? 'It is speeding up, so the acceleration is in the direction of motion.' : 'It is slowing down, so the acceleration is against the motion.'),
        m(up ? `R-${M}g=${M}(${ex(a)})` : `${M}g-R=${M}(${ex(a)})`, `Take ${up ? 'up' : 'down'} as positive. Only the weight and the reaction act on the person.`),
        m(`R=${ex(M * G)}${up ? '+' : '-'}${ex(M * a)}=${f3(R)}\\text{ N}`, `It is ${up ? 'more' : 'less'} than the weight.`)] };
  } },
{ id: 'forces-falling', section: 'vertical', name: 'Moving up or down with air resistance', level: 2,
  make(r) {
    const M = r.int(2, 30) / 10, D = r.int(1, Math.floor(M * G * 8)) / 10, up = r.int(0, 1), a = up ? G + D / M : G - D / M; need(a > 0);
    return { q: `A stone of mass ${ex(M)} kg moves vertically ${up ? 'upwards' : 'downwards'}. The air resistance is ${ex(D)} N. Find the size and direction of its acceleration.`, a: `$${f3(a)}$ m s⁻² downwards`,
      steps: [t(`The weight acts down, and the air resistance acts ${up ? 'down' : 'up'}.`, 'Air resistance is against the motion.'),
        m(`${ex(M)}g${up ? '+' : '-'}${ex(D)}=${ex(M)}a`, 'Take down as positive.'),
        m(`a=\\frac{${ex(M * G)}${up ? '+' : '-'}${ex(D)}}{${ex(M)}}=${f3(a)}\\text{ m s}^{-2}`, up ? 'More than $g$, so it slows down quickly.' : 'Less than $g$, because the resistance holds it back.')] };
  } },
{ id: 'forces-contact', section: 'third', name: 'The force between two blocks', level: 2,
  make(r) {
    const A = r.int(2, 9), B = r.int(2, 9), a = r.int(2, 10) / 2, P = (A + B) * a; need(near(P - B * a, A * a));
    return { q: `Blocks $A$ (${A} kg) and $B$ (${B} kg) touch each other on a smooth level surface. A horizontal force of ${ex(P)} N pushes $A$ towards $B$. Find the acceleration and the force between the blocks.`, a: `$${ex(a)}$ m s⁻² and $${ex(B * a)}$ N`,
      steps: [m(`${ex(P)}=${A + B}a\\;\\Rightarrow\\;a=${ex(a)}\\text{ m s}^{-2}`, 'Both blocks as one object. The force between them is internal.'),
        m(`N=${B}\\times${ex(a)}=${ex(B * a)}\\text{ N}`, '$B$ alone. The only horizontal force on it is the push from $A$.')] };
  } },
{ id: 'forces-stacked-lift', section: 'third', name: 'A parcel on a crate in a lift', level: 2,
  make(r) {
    const p = r.int(1, 9), c = r.int(2, 20), a = r.int(2, 20) / 10, up = r.int(0, 1), g = up ? G + a : G - a, N = p * g, R = (p + c) * g; need(near(R - c * G - N, (up ? 1 : -1) * c * a));
    const L = (M, n) => up ? `${n}-${M}g=${M}(${ex(a)})` : `${M}g-${n}=${M}(${ex(a)})`;
    return { q: `A ${p} kg parcel lies on a ${c} kg crate on the floor of a lift. The lift accelerates ${up ? 'upwards' : 'downwards'} at ${ex(a)} m s⁻². Find the force of the crate on the parcel, and the force of the floor on the crate.`, a: `$${f3(N)}$ N and $${f3(R)}$ N, both upwards`,
      steps: [m(`${L(p, 'N')}\\;\\Rightarrow\\;N=${f3(N)}\\text{ N}`, 'The parcel alone. It touches only the crate.'),
        m(`${L(p + c, 'R')}\\;\\Rightarrow\\;R=${f3(R)}\\text{ N}`, `Both together, with mass ${p + c} kg. The force between them is internal.`)] };
  } },
{ id: 'forces-towbar', section: 'joined', name: 'Car and trailer', level: 2,
  make(r) {
    const M = r.int(8, 16) * 100, n = r.int(3, 8) * 100, a = r.pick([0.4, 0.5, 0.8, 1, 1.2, 1.5]), brake = r.int(0, 2) === 0, p = r.int(3, 8) * 50, q = r.int(1, 5) * 50, s = brake ? -2 * a : a, X = (M + n) * s + p + q, T = n * s + q;
    if (brake && (X >= 0 || T >= 0)) return redo('forces-towbar', r); need(near(X - p - T, M * s));
    return { q: `A car of mass ${M} kg tows a trailer of mass ${n} kg along a level road. The resistances are ${p} N on the car and ${q} N on the trailer. The ${brake ? `car brakes, with a braking force of ${ex(-X)} N on the car` : `driving force is ${ex(X)} N`}. Find the acceleration and the force in the towbar. Say if it is a tension or a thrust.`,
      a: `$${ex(s)}$ m s⁻², and a ${T >= 0 ? 'tension' : 'thrust'} of ${ex(Math.abs(T))} N`,
      steps: [m(`${ex(X)}-${p}-${q}=${M + n}a`, 'Car and trailer together, forwards positive. The towbar force is internal.'),
        m(`a=${ex(s)}\\text{ m s}^{-2}`, brake ? 'Negative, so it is slowing down.' : 'Divide by the total mass.'),
        m(`T-${q}=${n}(${ex(s)})`, 'The trailer alone, with $T$ as a tension.'),
        m(`T=${ex(T)}`, T < 0 ? 'Negative, so the bar pushes the trailer back. It is a thrust.' : 'Positive, so the bar pulls the trailer. It is a tension.')] };
  } },
{ id: 'forces-hanging-pair', section: 'joined', name: 'Two objects joined and falling', level: 3,
  make(r) {
    // upper mass A, lower mass B, joined by a string, falling with acceleration a
    const A = r.int(2, 12) / 10, B = r.int(4, 20) / 10, a = r.int(60, 94) / 10, d = r.int(1, Math.max(1, Math.floor(B * (G - a) * 10) - 1)) / 10, T = B * G - d - B * a, R = A * G + T - A * a; if (T < 0.05) return redo('forces-hanging-pair', r);
    need(near((A + B) * G - d - R, (A + B) * a) && R > 0);
    return { q: `Particle $B$ (${ex(B)} kg) hangs below particle $A$ (${ex(A)} kg) on a light inextensible string. They fall together with acceleration ${ex(a)} m s⁻². The air resistance on $B$ is ${ex(d)} N. Find the tension in the string and the air resistance on $A$.`, a: `$${ex(T)}$ N and $${ex(R)}$ N`,
      steps: [m(`${ex(B)}g-${ex(d)}-T=${ex(B)}(${ex(a)})`, '$B$ alone, down positive. The string pulls $B$ up.'),
        m(`T=${ex(B * G)}-${ex(d)}-${ex(B * a)}=${ex(T)}\\text{ N}`, 'Rearrange.'),
        m(`${ex(A)}g+${ex(T)}-D=${ex(A)}(${ex(a)})`, '$A$ alone. The string pulls $A$ down, and $D$ is the resistance on it.'),
        m(`D=${ex(A * G)}+${ex(T)}-${ex(A * a)}=${ex(R)}\\text{ N}`, 'Rearrange.')] };
  } },
{ id: 'forces-pulley', section: 'pulleys', name: 'Two particles over a pulley', level: 2,
  make(r) {
    const b = r.int(1, 9), M = b + r.int(1, 7), a = (M - b) * G / (M + b), T = b * (G + a); need(near(T, M * (G - a)));
    return { q: `Particles of mass ${M} kg and ${b} kg hang from the ends of a light inextensible string over a smooth fixed pulley. They are released from rest. Find the acceleration, the tension and the force of the string on the pulley.`, a: `$${f3(a)}$ m s⁻², $${f3(T)}$ N and $${f3(2 * T)}$ N downwards`,
      steps: [m(`${M}g-T=${M}a,\\qquad T-${co(b, 'g')}=${co(b, 'a')}`, 'One equation each, along its own motion. The heavier particle goes down.'),
        m(`${co(M - b, 'g')}=${M + b}a\\;\\Rightarrow\\;a=${f4(a)}`, 'Add them. The tension cancels.'),
        m(`T=${ex(b * G)}+${b === 1 ? '' : `${b}\\times`} ${f4(a)}=${f3(T)}\\text{ N}`, 'Put $a$ into the second equation.'),
        m(`2T=${f3(2 * T)}\\text{ N}`, 'The string pulls down on both sides of the pulley. Use the unrounded tension.')] };
  } },
{ id: 'forces-table', section: 'pulleys', name: 'A block on a table and a hanging particle', level: 2,
  make(r) {
    const A = r.int(1, 8), B = r.int(1, 6), F = r.int(0, Math.min(20, Math.floor(B * G) - 2, Math.floor(0.7 * A * G))), a = (B * G - F) / (A + B), T = B * (G - a); need(near(T - F, A * a) && a > 0);
    return { q: `A block of mass ${A} kg lies on a ${F ? 'rough' : 'smooth'} level table. A light inextensible string joins it, over a smooth pulley at the edge, to a hanging particle of mass ${B} kg.${F ? ` The friction on the block is ${F} N.` : ''} Find the acceleration and the tension when they move.`, a: `$${f3(a)}$ m s⁻² and $${f3(T)}$ N`,
      steps: [m(`T${F ? `-${F}` : ''}=${co(A, 'a')},\\qquad ${co(B, 'g')}-T=${co(B, 'a')}`, 'The block horizontally, and the particle vertically with down positive.'),
        m(`${ex(B * G)}${F ? `-${F}` : ''}=${A + B}a\\;\\Rightarrow\\;a=${f4(a)}`, 'Add them. The tension cancels.'),
        m(`T=${F ? `${F}+` : ''}${A === 1 ? '' : `${A}\\times`} ${f4(a)}=${f3(T)}\\text{ N}`, 'Put $a$ into the first equation.')] };
  } },
{ id: 'forces-slack', section: 'stages', name: 'After the heavier particle lands', level: 3,
  make(r) {
    const b = r.int(1, 8), M = b + r.int(1, 6), h = r.int(2, 20) / 10, a = (M - b) * G / (M + b), v2 = 2 * a * h, up = v2 / (2 * G); need(near(up, h * (M - b) / (M + b)));
    return { q: `Particles of mass ${M} kg and ${b} kg hang from the ends of a light inextensible string over a smooth fixed pulley. The heavier one is released from rest ${ex(h)} m above the floor and does not bounce. The lighter one does not reach the pulley. Find how far the lighter one rises altogether.`, a: `$${f3(h + up)}$ m`,
      steps: [m(`${M}g-T=${M}a,\\quad T-${co(b, 'g')}=${co(b, 'a')}\\;\\Rightarrow\\;a=${f4(a)}`, 'While the string is tight.'),
        m(`v^2=2(${f4(a)})(${ex(h)})=${f4(v2)}`, 'Speed when the heavier one lands.'),
        m(`0=${f4(v2)}-19.6s\\;\\Rightarrow\\;s=${f4(up)}`, 'The string is slack, so the lighter one moves under gravity alone.'),
        m(`${ex(h)}+${f4(up)}=${f3(h + up)}\\text{ m}`, 'Add the two stages.')] };
  } },
{ id: 'forces-vector', section: 'vectors', name: 'Add vector forces and find the acceleration', level: 1,
  make(r) {
    const M = r.pick([2, 3, 4, 5, 0.5]), a = [r.nz(-5, 5), r.nz(-5, 5)], P = [r.nz(-9, 9), r.nz(-9, 9)], Q = [M * a[0] - P[0], M * a[1] - P[1]]; if (!Q[0] && !Q[1]) return redo('forces-vector', r); need(near(P[0] + Q[0], M * a[0]));
    return { q: `Forces $${br(...P)}$ N and $${br(...Q)}$ N are the only forces on a particle of mass ${M} kg. Find its acceleration and the magnitude of the acceleration.`, a: `$${br(...a)}$ m s⁻², of magnitude $${f3(Math.hypot(...a))}$ m s⁻²`,
      steps: [m(`${br(...P)}+${br(...Q)}=${vec(M * a[0], M * a[1])}`, 'The resultant is the sum of the forces.'),
        m(`${vec(M * a[0], M * a[1])}=${M}\\mathbf a\\;\\Rightarrow\\;\\mathbf a=${vec(...a)}`, 'Divide both parts by the mass.'),
        m(`|\\mathbf a|=\\sqrt{${a[0] * a[0]}+${a[1] * a[1]}}=${f3(Math.hypot(...a))}\\text{ m s}^{-2}`, 'Pythagoras.')] };
  } },
{ id: 'forces-vector-weight', section: 'vectors', name: 'Vector forces with gravity', level: 2,
  make(r) {
    const M = r.pick([2, 3, 4, 5, 10]), P = [r.nz(-12, 12), r.int(5, 60)], a = [P[0] / M, P[1] / M - G]; if (Math.abs(a[1]) < 0.05 || M === 3 && P[0] % 3) return redo('forces-vector-weight', r); if (M === 3 && P[1] % 3) return redo('forces-vector-weight', r); need(near(M * a[1] + M * G, P[1]));
    return { q: `A particle of mass ${M} kg moves in a vertical plane, with $\\mathbf j$ upwards. Gravity acts on it, and so does a force $${br(...P)}$ N. Find its acceleration.`, a: `$${br(...a)}$ m s⁻²`,
      steps: [m(`\\text{weight}=-${M}(9.8)\\mathbf j=-${ex(M * G)}\\mathbf j`, 'Weight is a force, so multiply $g$ by the mass.'),
        m(`${br(...P)}-${ex(M * G)}\\mathbf j=${M}\\mathbf a`, 'Resultant force equals mass times acceleration.'),
        m(`\\mathbf a=\\frac{1}{${M}}${br(P[0], P[1] - M * G)}=${vec(...a)}`, 'Divide both parts by the mass.')] };
  } },
{ id: 'forces-from-velocity', section: 'vectors', name: 'Find a force from a velocity', level: 3,
  make(r) {
    const M = r.pick([0.2, 0.4, 0.5, 2, 3]), p = r.int(1, 4), q = r.nz(-5, 5), c = r.nz(-6, 6), d = r.nz(-9, 9), T = r.int(1, 4), a = [2 * p * T + q, c]; if (!a[0]) return redo('forces-from-velocity', r); const F = [M * a[0], M * a[1]], h = 1e-4, f = t => p * t * t + q * t; need(Math.abs((f(T + h) - f(T - h)) / (2 * h) - a[0]) < 1e-5);
    return { q: `A particle of mass ${M} kg has velocity $\\mathbf v=(${poly([[p, 't^2'], [q, 't']])})\\mathbf i+(${poly([[c, 't'], [d, '']])})\\mathbf j$ m s⁻¹. Find the magnitude of the resultant force on it when $t=${T}$.`, a: `$${f3(Math.hypot(...F))}$ N`,
      steps: [m(`\\mathbf a=(${poly([[2 * p, 't'], [q, '']])})\\mathbf i${c < 0 ? '-' : '+'}${co(Math.abs(c), '\\mathbf j')}`, 'Differentiate each part.'),
        m(`t=${T}:\\ \\mathbf F=${M}${br(...a)}=${vec(...F)}`, 'Use $\\mathbf F=m\\mathbf a$. Multiply both parts by the mass.'),
        m(`|\\mathbf F|=${f3(Math.hypot(...F))}\\text{ N}`, 'Pythagoras.')] };
  } },
{ id: 'forces-equilibrium', section: 'balance', name: 'Find the force that balances', level: 1,
  make(r) {
    const P = [r.nz(-9, 9), r.nz(-9, 9)], Q = [r.nz(-9, 9), r.nz(-9, 9)], R = [P[0] + Q[0], P[1] + Q[1]]; if (!R[0] || !R[1]) return redo('forces-equilibrium', r); need(P[0] + Q[0] - R[0] === 0);
    return { q: `Forces $${br(...P)}$ N, $${br(...Q)}$ N and $\\mathbf F$ keep a particle in equilibrium. Find $\\mathbf F$ and its magnitude.`, a: `$${br(-R[0], -R[1])}$ N, of magnitude $${f3(Math.hypot(...R))}$ N`,
      steps: [m(`${br(...P)}+${br(...Q)}=${vec(...R)}`, 'The resultant of the known forces.'),
        m(`\\mathbf F=${vec(-R[0], -R[1])}`, 'The three add to zero, so $\\mathbf F$ is equal and opposite to this.'),
        m(`|\\mathbf F|=\\sqrt{${R[0] ** 2}+${R[1] ** 2}}=${f3(Math.hypot(...R))}\\text{ N}`, 'Pythagoras.')] };
  } },
{ id: 'forces-two-strings', section: 'balance', name: 'A block held by two hanging particles', level: 2,
  make(r) {
    const p = r.int(1, 9), q = r.int(1, 9); if (p === q) return redo('forces-two-strings', r); const F = Math.abs(p - q) * G, right = q > p; need(near(Math.min(p, q) * G + F, Math.max(p, q) * G));
    return { q: `A block is at rest on a rough level table. A light string from its left side passes over a smooth pulley to a hanging ${p} kg particle. A light string from its right side passes over another to a hanging ${q} kg particle. Find the friction on the block.`, a: `$${ex(F)}$ N to the ${right ? 'left' : 'right'}`,
      steps: [m(`T_1=${co(p, 'g')}=${ex(p * G)},\\qquad T_2=${co(q, 'g')}=${ex(q * G)}`, 'Each particle is at rest, so its tension equals its weight.'),
        m(`F+${ex(Math.min(p, q) * G)}=${ex(Math.max(p, q) * G)}`, `The ${right ? 'right' : 'left'} string pulls harder, so friction acts to the ${right ? 'left' : 'right'}.`),
        m(`F=${ex(F)}\\text{ N}`, 'Subtract.')] };
  } },
];
