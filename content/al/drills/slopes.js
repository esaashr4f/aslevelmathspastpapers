// Fresh-number practice for "Resolving forces, slopes and friction". g = 9.8 throughout.
const G = 9.8, rad = d => d * Math.PI / 180, S = d => Math.sin(rad(d)), C = d => Math.cos(rad(d));
const deg = x => x * 180 / Math.PI;
const near = (a, b) => Math.abs(a - b) < 1e-7 * (1 + Math.abs(a) + Math.abs(b));
const need = ok => { if (!ok) throw Error('drill check failed'); };
// 3 significant figures for an answer, 4 decimal places for a value on the way, and tidy exact decimals
const f3 = x => { need(isFinite(x) && x > 0); return x >= 1000 ? String(Math.round(x / 10) * 10) : x.toPrecision(3); };
const f4 = x => near(x, Number(x.toFixed(4))) ? ex(x) : (Math.trunc(x * 1e4) / 1e4).toFixed(4) + '\\ldots';
const ex = x => String(Number(x.toFixed(6)));
const co = (n, s) => (n === 1 ? '' : n === -1 ? '-' : String(n)) + s;
const m = (w, why) => ({ w, kind: 'math', why }), t = (w, why) => ({ w, kind: 'text', why });
const an = n => ([8, 11, 18].includes(n) ? 'An ' : 'A ') + n;
// [opposite, adjacent, hypotenuse]
const TRI = [[3, 4, 5], [5, 12, 13], [7, 24, 25], [8, 15, 17]];
const fr = (a, b) => `\\tfrac{${a}}{${b}}`;
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);

// start again with new numbers when these ones would not make a sensible question
const redo = (id, r) => module.exports.find(d => d.id === id).make(r);

module.exports = [
{ id: 'slopes-components', section: 'parts', name: 'Split a force into horizontal and vertical parts', level: 1,
  make(r) {
    const F = r.int(6, 90), a = r.pick([15, 20, 25, 35, 40, 50, 55, 65, 70]), v = r.pick([true, false]);
    const along = F * C(a), across = F * S(a); need(near(along * along + across * across, F * F));
    const A = v ? 'Vertical' : 'Horizontal', B = v ? 'Horizontal' : 'Vertical', h = v ? across : along, u = v ? along : across;
    return { q: `A force of ${F} N acts upwards and to the right, at $${a}^\\circ$ to the ${v ? 'vertical' : 'horizontal'}. Find its horizontal and vertical components.`,
      a: `$${f3(h)}$ N horizontally and $${f3(u)}$ N vertically`,
      steps: [m(`\\text{${A}: }${F}\\cos${a}^\\circ=${f3(along)}\\text{ N}`, `The angle is measured from the ${A.toLowerCase()}, so that part takes cos.`),
        m(`\\text{${B}: }${F}\\sin${a}^\\circ=${f3(across)}\\text{ N}`, 'This direction is at right angles to the other, so it takes sin.')] };
  } },

{ id: 'slopes-resultant', section: 'resultant', name: 'Find the resultant of two forces', level: 2,
  make(r) {
    const P = r.int(3, 20), Q = r.int(3, 20), a = r.pick([25, 35, 40, 50, 65, 70, 110, 125, 140]);
    const X = P + Q * C(a), Y = Q * S(a);
    if (X < 0.5) return redo('slopes-resultant', r);
    const R = Math.hypot(X, Y), th = deg(Math.atan(Y / X)); need(near(R * R, P * P + Q * Q - 2 * P * Q * C(180 - a)));
    return { q: `Forces of ${P} N and ${Q} N act at a point. The angle between them is $${a}^\\circ$. Find the magnitude of their resultant, and the angle it makes with the ${P} N force.`,
      a: `$${f3(R)}$ N at $${f3(th)}^\\circ$ to the ${P} N force`,
      steps: [m(`X=${P}+${Q}\\cos${a}^\\circ=${f4(X)}`, `Take one direction along the ${P} N force. ${a > 90 ? 'The cosine of an obtuse angle is negative, so this force partly pulls back.' : 'Both forces have a part that way.'}`),
        m(`Y=${Q}\\sin${a}^\\circ=${f4(Y)}`, `Only the ${Q} N force has a part at right angles to that.`),
        m(`R=\\sqrt{X^2+Y^2}=${f3(R)}\\text{ N}`, 'The two totals are at right angles, so use Pythagoras.'),
        m(`\\theta=\\tan^{-1}\\left(\\frac YX\\right)=${f3(th)}^\\circ`, 'Y is opposite the angle and X is next to it.')] };
  } },

{ id: 'slopes-bearing', section: 'resultant', name: 'Find a resultant as a bearing', level: 3,
  make(r) {
    const P = r.int(5, 20), Q = r.int(5, 20), a = r.int(3, 8) * 10, b = r.int(2, 8) * 10;
    const N = P * C(a) + Q * C(b), E = P * S(a) - Q * S(b); if (Math.abs(E) < 0.3) return redo('slopes-bearing', r);
    const R = Math.hypot(N, E), th = deg(Math.atan(Math.abs(E) / N)), br = E > 0 ? th : 360 - th; need(N > 0 && br > 0 && br < 360);
    if (Math.abs(br - Math.round(br)) > 0.49) return redo('slopes-bearing', r);
    const B = n => String(Math.round(n)).padStart(3, '0');
    return { q: `A force of ${P} N acts on a bearing of $${B(a)}^\\circ$ and a force of ${Q} N acts on a bearing of $${B(360 - b)}^\\circ$. Find the magnitude of the resultant, and its bearing to the nearest degree.`,
      a: `$${f3(R)}$ N on a bearing of $${B(br)}^\\circ$`,
      steps: [t(`The second force is $360^\\circ-${360 - b}^\\circ=${b}^\\circ$ west of north.`, 'Measure both angles from north.'),
        m(`\\text{North: }${P}\\cos${a}^\\circ+${Q}\\cos${b}^\\circ=${f4(N)}`, 'North is next to both angles, so use cos.'),
        m(`\\text{East: }${P}\\sin${a}^\\circ-${Q}\\sin${b}^\\circ=${f4(E)}`, 'The second force points partly west, so its part is negative.'),
        m(`R=${f3(R)}\\text{ N}`, 'Use Pythagoras on the unrounded totals.'),
        m(`\\tan\\theta=\\frac{${f4(Math.abs(E))}}{${f4(N)}}\\;\\Rightarrow\\;\\theta=${th.toFixed(1)}^\\circ`, `This is the angle ${E > 0 ? 'east' : 'west'} of north.`),
        t(`The bearing is $${B(br)}^\\circ$.`, E > 0 ? 'East of north is already clockwise from north. Write three figures.' : 'West of north, so subtract from $360^\\circ$.')] };
  } },

{ id: 'slopes-parallel', section: 'resultant', name: 'Use the direction of a resultant', level: 2,
  make(r) {
    const u = r.int(1, 5), v = r.nz(-5, 5), k = r.int(2, 5), x = r.nz(-6, 6), p = k * u - x, y = r.nz(-6, 6), q = k * v - y;
    if (gcd(u, v) !== 1 || !p || !q) return redo('slopes-parallel', r);
    need((x + p) * v === (y + q) * u);
    const vec = (a, b) => `${co(a, '\\mathbf i')}${b < 0 ? '-' : '+'}${co(Math.abs(b), '\\mathbf j')}`;
    const br = y < 0 ? `(q-${-y})` : `(q+${y})`;
    return { q: `Forces $(${vec(x, y)})$ N and $(${co(p, '\\mathbf i')}+q\\mathbf j)$ N have a resultant parallel to $${vec(u, v)}$. Find $q$.`, a: `$q=${q}$`,
      steps: [m(`${x + p}\\mathbf i+${br}\\mathbf j=k(${vec(u, v)})`, 'Add the forces. Parallel means a multiple, so use an unknown $k$.'),
        m(`${x + p}=${co(u, 'k')}\\;\\Rightarrow\\;k=${k}`, 'Compare the $\\mathbf i$ parts.'),
        m(`${br.slice(1, -1)}=${v < 0 ? `(${v})` : v}\\times${k}=${v * k}`, 'Compare the $\\mathbf j$ parts.'),
        m(`q=${q}`, y < 0 ? `Add ${-y} to both sides.` : `Subtract ${y} from both sides.`)] };
  } },

{ id: 'slopes-two-strings', section: 'balance', name: 'Find the tensions in two strings', level: 2,
  make(r) {
    const M = r.int(2, 12), a = r.int(4, 13) * 5, b = r.int(4, 13) * 5; if (a === b) return redo('slopes-two-strings', r);
    const W = M * G, T1 = W * C(b) / S(a + b), T2 = W * C(a) / S(a + b);
    need(near(T1 * C(a), T2 * C(b)) && near(T1 * S(a) + T2 * S(b), W));
    const k = C(b) * S(a) / C(a) + S(b);
    return { q: `${an(M)} kg mass hangs at rest from two strings, at $${a}^\\circ$ and $${b}^\\circ$ to the horizontal on opposite sides. Find the tension in each string.`,
      a: `$${f3(T1)}$ N in the $${a}^\\circ$ string and $${f3(T2)}$ N in the $${b}^\\circ$ string`,
      steps: [m(`T_1\\cos${a}^\\circ=T_2\\cos${b}^\\circ`, 'Horizontally, left balances right.'),
        m(`T_1\\sin${a}^\\circ+T_2\\sin${b}^\\circ=${M}g=${ex(W)}`, 'Vertically, up balances down.'),
        m(`T_2\\left(\\frac{\\cos${b}^\\circ\\sin${a}^\\circ}{\\cos${a}^\\circ}+\\sin${b}^\\circ\\right)=${ex(W)}`, 'Make $T_1$ the subject of the first equation and substitute.'),
        m(`T_2=\\frac{${ex(W)}}{${f4(k)}}=${f3(T2)}\\text{ N}`, 'Work out the bracket and divide.'),
        m(`T_1=\\frac{T_2\\cos${b}^\\circ}{\\cos${a}^\\circ}=${f3(T1)}\\text{ N}`, 'Use the unrounded $T_2$.')] };
  } },

{ id: 'slopes-reaction', section: 'newton', name: 'Find the acceleration and reaction for a sloping force', level: 1,
  make(r) {
    const M = r.int(4, 20), P = r.int(15, 60), a = r.pick([15, 20, 25, 35, 40, 50]), up = r.pick([true, false]);
    const acc = P * C(a) / M, R = M * G + (up ? -1 : 1) * P * S(a); if (R < 5) return redo('slopes-reaction', r); need(near(R + (up ? 1 : -1) * P * S(a), M * G));
    return { q: `${an(M)} kg box on smooth level ground is ${up ? 'pulled' : 'pushed'} by a force of ${P} N at $${a}^\\circ$ ${up ? 'above' : 'below'} the horizontal. Find its acceleration and the normal reaction.`,
      a: `$${f3(acc)}$ m s⁻² and $${f3(R)}$ N`,
      steps: [m(`${P}\\cos${a}^\\circ=${M}a\\;\\Rightarrow\\;a=${f3(acc)}\\text{ m s}^{-2}`, 'Use $F=ma$ along the ground. Only the horizontal part of the force counts.'),
        m(up ? `R+${P}\\sin${a}^\\circ=${M}g` : `R=${M}g+${P}\\sin${a}^\\circ`, up ? 'Vertically the forces balance. The pull helps to hold the box up.' : 'Vertically the forces balance. The push presses the box down.'),
        m(`R=${f3(R)}\\text{ N}`, 'Work it out on the calculator.')] };
  } },

{ id: 'slopes-smooth', section: 'slope', name: 'Slide down a smooth slope with an exact ratio', level: 1,
  make(r) {
    const [o, a, h] = r.pick(TRI), M = r.int(2, 15), fl = r.pick([true, false]), O = fl ? a : o, A = fl ? o : a;
    const acc = G * O / h, R = M * G * A / h; need(near(Math.hypot(acc * M, R), M * G));
    return { q: `A particle of mass ${M} kg slides down a smooth slope at angle $\\theta$ to the horizontal, where $\\tan\\theta=${fr(O, A)}$. Find its acceleration and the normal reaction.`,
      a: `$${f3(acc)}$ m s⁻² and $${f3(R)}$ N`,
      steps: [m(`\\sin\\theta=${fr(O, h)},\\quad\\cos\\theta=${fr(A, h)}`, `The triangle has sides ${o}, ${a} and ${h}.`),
        m(`${M}g\\sin\\theta=${M}a\\;\\Rightarrow\\;a=g\\sin\\theta=${f3(acc)}\\text{ m s}^{-2}`, 'The part of the weight down the slope is the only force along it.'),
        m(`R=${M}g\\cos\\theta=${f3(R)}\\text{ N}`, 'At right angles to the slope the forces balance.')] };
  } },

{ id: 'slopes-does-it-move', section: 'friction', name: 'Decide whether a block moves', level: 1,
  make(r) {
    const M = r.int(2, 12), mu = r.int(2, 7) / 10, L = mu * M * G, P = Math.round(L * r.pick([0.4, 0.6, 0.8, 1.2, 1.5, 1.8]));
    if (P < 1 || Math.abs(P - L) < 0.5) return redo('slopes-does-it-move', r);
    const mv = P > L, acc = (P - L) / M; need(mv === acc > 0);
    return { q: `${an(M)} kg block is at rest on rough level ground with $\\mu=${mu}$. A horizontal force of ${P} N is applied. Find the friction and the acceleration.`,
      a: mv ? `Friction $${f3(L)}$ N and acceleration $${f3(acc)}$ m s⁻²` : `Friction ${P} N and acceleration 0`,
      steps: [m(`R=${M}g=${ex(M * G)}`, 'Only the weight and the reaction are vertical.'),
        m(`\\mu R=${mu}\\times${ex(M * G)}=${ex(L)}`, 'This is the greatest friction there can be.')].concat(mv
        ? [m(`${P}>${ex(L)}`, 'The push beats the limit, so the block slides and friction equals $\\mu R$.'), m(`${P}-${ex(L)}=${M}a\\;\\Rightarrow\\;a=${f3(acc)}\\text{ m s}^{-2}`, 'Use $F=ma$.')]
        : [m(`${P}<${ex(L)}`, 'The push is below the limit, so the block stays at rest.'), t(`The friction is ${P} N.`, 'At rest, friction balances the push exactly.')]) };
  } },

{ id: 'slopes-contact', section: 'friction', name: 'Find the magnitude of a contact force', level: 2,
  make(r) {
    const M = r.int(2, 10), mu = r.int(3, 9) / 10, a = r.pick([20, 25, 30, 35, 40]), sl = M * G * S(a), R = M * G * C(a);
    const rest = S(a) / C(a) <= mu, F = rest ? sl : mu * R, K = Math.hypot(F, R); need(F <= mu * R + 1e-9 && (!rest || near(K, M * G)));
    if (Math.abs(S(a) / C(a) - mu) < 0.02) return redo('slopes-contact', r);
    return { q: `${an(M)} kg block is placed on a rough slope at $${a}^\\circ$ to the horizontal, with $\\mu=${mu}$. Find the magnitude of the contact force of the slope on the block.`,
      a: `$${f3(K)}$ N`,
      steps: [m(`R=${M}g\\cos${a}^\\circ=${f4(R)}`, 'Balance at right angles to the slope.'),
        m(`\\mu R=${f4(mu * R)},\\quad ${M}g\\sin${a}^\\circ=${f4(sl)}`, 'Compare the greatest friction with the pull down the slope.'),
        rest ? t(`The block stays at rest, so $F=${f4(sl)}$.`, 'Friction only needs to balance the pull down the slope.') : t(`The block slides, so $F=\\mu R=${f4(F)}$.`, 'The pull down the slope is more than the limit.'),
        m(`\\sqrt{F^2+R^2}=${f3(K)}\\text{ N}`, rest ? 'The parts are at right angles. The answer equals the weight, because the contact force is the only other force.' : 'The two parts are at right angles, so use Pythagoras.')] };
  } },

{ id: 'slopes-range', section: 'still', name: 'Find the least and greatest force up a slope', level: 2,
  make(r) {
    const M = r.int(2, 12), a = r.pick([25, 30, 35, 40, 45, 50]), mu = r.int(1, 4) / 10;
    const W = M * G * S(a), L = mu * M * G * C(a); if (W - L < 1) return redo('slopes-range', r); need(near((W + L + W - L) / 2, W));
    return { q: `${an(M)} kg block is on a rough slope at $${a}^\\circ$ to the horizontal, with $\\mu=${mu}$. A force $P$ acts on it up the slope. Find the least and greatest values of $P$ for which it stays at rest.`,
      a: `Least $${f3(W - L)}$ N, greatest $${f3(W + L)}$ N`,
      steps: [m(`R=${M}g\\cos${a}^\\circ=${f4(M * G * C(a))}`, '$P$ is along the slope, so it does not affect $R$.'),
        m(`\\mu R=${f4(L)}`, 'This is the friction in both limiting cases.'),
        m(`${M}g\\sin${a}^\\circ=${f4(W)}`, 'The part of the weight down the slope.'),
        m(`\\text{Least: }${f4(W)}-${f4(L)}=${f3(W - L)}\\text{ N}`, 'About to slide down, so friction acts up the slope.'),
        m(`\\text{Greatest: }${f4(W)}+${f4(L)}=${f3(W + L)}\\text{ N}`, 'About to slide up, so friction acts down the slope.')] };
  } },

{ id: 'slopes-horizontal', section: 'still', name: 'Find a limiting horizontal force on a slope', level: 3,
  make(r) {
    const [o, a, h] = r.pick([[3, 4, 5], [5, 12, 13], [8, 15, 17]]), M = r.int(2, 12), mu = r.int(1, 6) / 10, s = o / h, c = a / h, up = r.pick([true, false]);
    if (!up && s - mu * c < 0.05) return redo('slopes-horizontal', r);
    const g = up ? 1 : -1, H = M * G * (s + g * mu * c) / (c - g * mu * s), R = M * G * c + H * s, F = mu * R; need(H > 0 && near(H * c, M * G * s + g * F));
    return { q: `${an(M)} kg block is on a rough slope at angle $\\theta$ to the horizontal, where $\\tan\\theta=${fr(o, a)}$ and $\\mu=${mu}$. A horizontal force $H$ pushes it towards the slope. Find $H$ when the block is on the point of sliding ${up ? 'up' : 'down'} the slope.`,
      a: `$${f3(H)}$ N`,
      steps: [m(`R=${M}g\\cos\\theta+H\\sin\\theta`, `Balance at right angles to the slope. Here $\\sin\\theta=${fr(o, h)}$ and $\\cos\\theta=${fr(a, h)}$.`),
        m(up ? `H\\cos\\theta=${M}g\\sin\\theta+F` : `H\\cos\\theta+F=${M}g\\sin\\theta`, `About to slide ${up ? 'up, so friction acts down' : 'down, so friction acts up'} the slope.`),
        m(`H\\cos\\theta=${M}g\\sin\\theta${up ? '+' : '-'}${mu}(${M}g\\cos\\theta+H\\sin\\theta)`, 'Limiting, so put $F=\\mu R$. Keep the bracket.'),
        m(`H(\\cos\\theta${up ? '-' : '+'}${mu}\\sin\\theta)=${M}g(\\sin\\theta${up ? '+' : '-'}${mu}\\cos\\theta)`, 'Collect the $H$ terms on one side and factorise.'),
        m(`H=${f3(H)}\\text{ N}`, 'Divide by the bracket, using the exact ratios.')] };
  } },

{ id: 'slopes-condition', section: 'still', name: 'Derive a condition on an angle', level: 3,
  make(r) {
    const W = r.int(3, 9) * 10, P = r.int(2, 8) * 5, den = r.pick([2, 4, 5]), up = r.pick([true, false]); if (P >= W || P * den <= W || (W % den) || (P % den)) return redo('slopes-condition', r);
    const p = P / den, w = W / den, k = gcd(gcd(P, p), w), A = P / k, B = p / k, D = w / k;
    const f = x => P * Math.cos(x) - (1 / den) * (W + (up ? -1 : 1) * P * Math.sin(x)); need(near(f(0.7) / k, A * Math.cos(0.7) + (up ? 1 : -1) * B * Math.sin(0.7) - D));
    return { q: `A block of weight ${W} N is on rough level ground with $\\mu=${fr(1, den)}$. A ${P} N force ${up ? 'pulls it at an angle $\\theta$ above' : 'pushes it at an angle $\\theta$ below'} the horizontal, and the block stays at rest. Find a condition on $\\theta$ in the form $a\\cos\\theta${up ? '+' : '-'}b\\sin\\theta\\le c$, with whole numbers that have no common factor.`,
      a: `$${co(A, '\\cos\\theta')}${up ? '+' : '-'}${co(B, '\\sin\\theta')}\\le${D}$`,
      steps: [m(`F=${P}\\cos\\theta`, 'At rest, so friction balances the horizontal part exactly.'),
        m(`R=${W}${up ? '-' : '+'}${P}\\sin\\theta`, `Vertically the forces balance. The force ${up ? 'lifts' : 'presses down'}. The weight is already in newtons.`),
        m(`${P}\\cos\\theta\\le${fr(1, den)}(${W}${up ? '-' : '+'}${P}\\sin\\theta)`, 'The inequality comes from $F\\le\\mu R$.'),
        m(`${P}\\cos\\theta${up ? '+' : '-'}${co(p, '\\sin\\theta')}\\le${w}`, 'Multiply out and move the sine term to the left.')].concat(k > 1 ? [m(`${co(A, '\\cos\\theta')}${up ? '+' : '-'}${co(B, '\\sin\\theta')}\\le${D}`, `Divide by ${k}, which is positive.`)] : []) };
  } },

{ id: 'slopes-project-up', section: 'sliding', name: 'Project a particle up a rough slope and back', level: 3,
  make(r) {
    const [o, a, h] = r.pick(TRI), u = r.int(3, 12), mu = r.int(1, 6) / 10, up = G * (o + mu * a) / h, s = u * u / 2 / up, back = o / a > mu, d = G * (o - mu * a) / h;
    if (Math.abs(o / a - mu) < 0.02) return redo('slopes-project-up', r);
    const v = back ? Math.sqrt(2 * d * s) : 0; need(!back || v < u);
    return { q: `A particle is projected at ${u} m s⁻¹ up a line of greatest slope of a rough plane at angle $\\theta$, where $\\tan\\theta=${fr(o, a)}$ and $\\mu=${mu}$. Find how far it travels up the plane. If it slides back, find its speed when it returns to the start.`,
      a: `$${f3(s)}$ m. ` + (back ? `It slides back and returns at $${f3(v)}$ m s⁻¹.` : 'It stays at rest there.'),
      steps: [m(`R=mg\\cos\\theta=${fr(a, h)}mg,\\quad\\text{friction}=${mu}\\times${fr(a, h)}mg`, 'It is sliding, so friction is $\\mu R$.'),
        m(`-${fr(o, h)}mg-${mu}\\times${fr(a, h)}mg=ma\\;\\Rightarrow\\;a=-${f4(up)}`, 'Up the plane is positive. The weight and friction both act down it.'),
        m(`0=${u}^2-2(${f4(up)})s\\;\\Rightarrow\\;s=${f3(s)}\\text{ m}`, 'Use $v^2=u^2+2as$ with $v=0$ at the top.')].concat(back
        ? [t(`$\\tan\\theta=${fr(o, a)}>${mu}$, so it slides back.`, 'The pull down the plane is more than the greatest friction.'),
          m(`${fr(o, h)}g-${mu}\\times${fr(a, h)}g=${f4(d)}`, 'The new acceleration, down the plane. Friction now acts up it.'),
          m(`v=\\sqrt{2(${f4(d)})(${f4(s)})}=${f3(v)}\\text{ m s}^{-1}`, 'From rest, over the same distance.')]
        : [t(`$\\tan\\theta=${fr(o, a)}<${mu}$, so it stays at rest.`, 'The friction available is enough to balance the pull down the plane.')]) };
  } },

{ id: 'slopes-mu-from-motion', section: 'sliding', name: 'Find μ from how an object slides', level: 2,
  make(r) {
    const an = r.pick([25, 30, 35, 40, 45]), T = r.pick([1, 1.5, 2, 2.5, 3]), s = r.int(2, 20) / 2, a = 2 * s / T / T, mu = (G * S(an) - a) / (G * C(an));
    if (mu < 0.08 || a < 0.3) return redo('slopes-mu-from-motion', r); need(near(0.5 * (G * S(an) - mu * G * C(an)) * T * T, s));
    return { q: `A particle is released from rest on a rough slope at $${an}^\\circ$ to the horizontal. It slides ${s} m in the first ${T} s. Find the coefficient of friction.`,
      a: `$${f3(mu)}$`,
      steps: [m(`${s}=\\tfrac12a(${T})^2\\;\\Rightarrow\\;a=${f4(a)}`, 'Use $s=ut+\\tfrac12at^2$ with $u=0$.'),
        m(`mg\\sin${an}^\\circ-\\mu mg\\cos${an}^\\circ=ma`, '$F=ma$ down the slope, with $R=mg\\cos\\theta$ and friction $\\mu R$.'),
        m(`\\mu=\\frac{g\\sin${an}^\\circ-a}{g\\cos${an}^\\circ}=${f3(mu)}`, 'Divide by $m$ and rearrange.')] };
  } },

{ id: 'slopes-hanging', section: 'strings', name: 'Join a slope to a hanging mass', level: 2,
  make(r) {
    const A = r.int(2, 6), B = r.int(3, 10), an = r.pick([20, 25, 30, 35, 40]), mu = r.int(1, 5) / 10;
    const w = A * G * S(an), F = mu * A * G * C(an), net = B * G - w - F; if (net < 3) return redo('slopes-hanging', r);
    const a = net / (A + B), T = B * (G - a); need(near(T - w - F, A * a) && a < G);
    return { q: `$A$, of mass ${A} kg, is on a rough slope at $${an}^\\circ$ with $\\mu=${mu}$. A light string over a smooth pulley at the top joins it to $B$, of mass ${B} kg, which hangs freely. The system is released from rest and $B$ falls. Find the acceleration and the tension.`,
      a: `$${f3(a)}$ m s⁻² and $${f3(T)}$ N`,
      steps: [m(`F=${mu}\\times${A}g\\cos${an}^\\circ=${f4(F)}`, '$A$ slides, so friction is $\\mu R$.'),
        m(`A:\\ T-${f4(w)}-${f4(F)}=${A}a`, `$A$ moves up. The part of its weight, $${A}g\\sin${an}^\\circ$, and friction both act down the slope.`),
        m(`B:\\ ${ex(B * G)}-T=${B}a`, '$B$ moves down with the same size of acceleration.'),
        m(`${f4(net)}=${A + B}a\\;\\Rightarrow\\;a=${f3(a)}\\text{ m s}^{-2}`, 'Add the equations, so that $T$ cancels.'),
        m(`T=${ex(B * G)}-${B}a=${f3(T)}\\text{ N}`, 'Use the equation for $B$ with the unrounded $a$.')] };
  } },

{ id: 'slopes-slack', section: 'strings', name: 'Find what happens after the string goes slack', level: 3,
  make(r) {
    const M = r.int(2, 8), [o, a, h] = r.pick(TRI), mu = r.int(1, 6) / 10, u = r.int(8, 40) / 10, d = G * (o + mu * a) / h, s = u * u / 2 / d; need(near(u * u - 2 * d * s, 0));
    return { q: `$A$, of mass ${M} kg, is being pulled up a rough slope by a string. The slope is at angle $\\theta$ with $\\tan\\theta=${fr(o, a)}$, and $\\mu=${mu}$. When $A$ is moving at ${u} m s⁻¹ the string breaks. Find how much further $A$ moves up the slope.`,
      a: `$${f3(s)}$ m`,
      steps: [m(`-${M}g\\sin\\theta-${mu}\\times${M}g\\cos\\theta=${M}a`, 'The tension is now zero. $A$ is still moving up, so friction acts down the slope.'),
        m(`a=-g\\left(${fr(o, h)}+${mu}\\times${fr(a, h)}\\right)=-${f4(d)}`, 'Divide by the mass and use the exact ratios.'),
        m(`0=${u}^2-2(${f4(d)})s`, 'Use $v^2=u^2+2as$. The speed at the break is the starting speed.'),
        m(`s=${f3(s)}\\text{ m}`, 'Rearrange.')] };
  } },

{ id: 'slopes-stacked', section: 'stacked', name: 'Slide one block over another', level: 3,
  make(r) {
    const A = r.int(2, 6), B = r.int(3, 12), a = r.int(2, 8) / 2, F = r.int(2, 5 * A), P = F + A * a, m1 = F / (A * G), m2 = F / ((A + B) * G);
    if (!Number.isInteger(P) || m1 > 0.9 || m1 < 0.05) return redo('slopes-stacked', r); need(m2 < m1);
    return { q: `$A$, of mass ${A} kg, is on top of $B$, of mass ${B} kg, on rough level ground. A horizontal force of ${P} N pulls $A$, which slides over $B$ with acceleration ${a} m s⁻². $B$ stays at rest. Find the coefficient of friction between $A$ and $B$, and the least possible coefficient between $B$ and the ground.`,
      a: `$${f3(m1)}$ between the blocks, and at least $${f3(m2)}$ with the ground`,
      steps: [m(`${P}-F=${A}\\times${a}\\;\\Rightarrow\\;F=${F}\\text{ N}`, '$F=ma$ for $A$ only.'),
        m(`\\mu_1=\\frac{${F}}{${A}g}=${f3(m1)}`, '$A$ is sliding, so $F=\\mu R$ with $R$ equal to its weight.'),
        t(`$A$ pushes $B$ forwards with ${F} N. So the ground gives ${F} N of friction the other way.`, "Newton's third law, and then balance for $B$."),
        m(`R=${B}g+${A}g=${A + B}g`, 'The ground holds up both blocks.'),
        m(`${F}\\le\\mu_2\\times${A + B}g\\;\\Rightarrow\\;\\mu_2\\ge${f4(m2)}`, 'The friction needed is no more than the greatest available.')] };
  } },

{ id: 'slopes-beam', section: 'leaning', name: 'Find the ground forces on a leaning beam', level: 3,
  make(r) {
    const W = r.int(6, 20) * 10, a = r.pick([25, 30, 35, 40, 50, 55, 60]), N = Math.round(W * C(a) * r.pick([0.55, 0.6, 0.7, 0.8]) / 5) * 5; if (N < W * C(a) / 2 || N * S(a) > 0.95 * (W - N * C(a))) return redo('slopes-beam', r);
    const R = W - N * C(a), F = N * S(a), K = Math.hypot(R, F), mu = F / R; need(near(K * K, W * W + N * N - 2 * W * N * C(a)));
    return { q: `A beam of weight ${W} N rests at $${a}^\\circ$ to the horizontal, with its foot on rough level ground and a smooth rail supporting it higher up. The rail pushes the beam with ${N} N. Find the magnitude of the contact force at the ground. If the beam is in limiting equilibrium, find $\\mu$.`,
      a: `$${f3(K)}$ N and $\\mu=${f3(mu)}$`,
      steps: [t(`The rail's push is at right angles to the beam, so it is at $${a}^\\circ$ to the vertical.`, 'A smooth rail can push only at right angles to the beam.'),
        m(`R=${W}-${N}\\cos${a}^\\circ=${f4(R)}`, 'Balance vertically. The rail holds up part of the weight.'),
        m(`F=${N}\\sin${a}^\\circ=${f4(F)}`, 'Balance horizontally.'),
        m(`\\sqrt{F^2+R^2}=${f3(K)}\\text{ N}`, 'The contact force is both parts together.'),
        m(`\\mu=\\frac FR=${f3(mu)}`, 'Limiting means $F=\\mu R$.')] };
  } },

{ id: 'slopes-time', section: 'changing', name: 'Go from a changing force to a speed', level: 2,
  make(r) {
    const M = r.pick([2, 3, 4, 5]), p = r.int(1, 4), q = r.nz(-6, 6), T = r.int(1, 4), u = r.nz(-5, 5), w = r.nz(-5, 5);
    const x = p * T * T + u, y = q * T + w, V = Math.hypot(x, y); if (!x || !y) return redo('slopes-time', r); need(near(p * T * T - (x - u), 0));
    const sg = n => n < 0 ? '-' : '+', vec = (a, b) => `${a}\\mathbf i${sg(b)}${co(Math.abs(b), '\\mathbf j')}`;
    const vv = (a, b) => `${co(a, '\\mathbf i')}${sg(b)}${co(Math.abs(b), '\\mathbf j')}`;
    const vt = `(${co(p, 't^2')}${sg(u)}${Math.abs(u)})\\mathbf i+(${co(q, 't')}${sg(w)}${Math.abs(w)})\\mathbf j`;
    return { q: `${an(M)} kg particle has velocity $(${vv(u, w)})$ m s⁻¹ when $t=0$. At time $t$ s the force on it is $(${vec(2 * p * M + 't', q * M)})$ N. Find its speed when $t=${T}$.`,
      a: `$${f3(V)}$ m s⁻¹`,
      steps: [m(`\\mathbf a=${vec(2 * p + 't', q)}`, `Divide both parts by the mass, ${M}.`),
        m(`\\mathbf v=${vt}`, 'Integrate each part. The constants come from the velocity at $t=0$.'),
        m(`t=${T}:\\ \\mathbf v=${vv(x, y)}`, 'Substitute the time.'),
        m(`|\\mathbf v|=\\sqrt{${x * x}+${y * y}}=${f3(V)}\\text{ m s}^{-1}`, 'Speed is the magnitude of the velocity.')] };
  } },
];
