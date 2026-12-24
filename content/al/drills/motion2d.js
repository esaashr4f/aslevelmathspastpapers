// Fresh-number practice for "Motion in two dimensions". g = 9.8 unless a question says otherwise.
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
const TRI = [[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 15, 17], [15, 8, 17], [7, 24, 25], [24, 7, 25]];
const sq = x => ex(x * x), sg = x => x < 0 ? `(${ex(x)})` : ex(x);
module.exports = [
{ id: 'motion2d-bearing', section: 'where', name: 'Speed and bearing from a velocity', level: 1,
  make(r) {
    const x = r.nz(-9, 9), y = r.nz(-9, 9), al = deg(Math.atan(Math.abs(x) / Math.abs(y))), b = x > 0 ? (y > 0 ? al : 180 - al) : (y > 0 ? 360 - al : 180 + al);
    need(near(Math.hypot(x, y) * S(b), x) && near(Math.hypot(x, y) * C(b), y));
    const B = String(Math.round(b) % 360).padStart(3, '0'), ew = x > 0 ? 'east' : 'west', ns = y > 0 ? 'north' : 'south';
    return { q: `$\\mathbf i$ is east and $\\mathbf j$ is north. A boat has velocity $${br(x, y)}$ m s⁻¹. Find its speed and the bearing on which it is moving.`,
      a: `$${f3(Math.hypot(x, y))}$ m s⁻¹ on a bearing of $${B}^\\circ$`,
      steps: [m(`\\sqrt{${sg(x)}^2+${sg(y)}^2}=\\sqrt{${x * x + y * y}}=${f3(Math.hypot(x, y))}\\text{ m s}^{-1}`, 'Speed is the size of the velocity, by Pythagoras.'),
        m(`\\tan\\alpha=\\frac{${Math.abs(x)}}{${Math.abs(y)}}\\;\\Rightarrow\\;\\alpha=${f3(al)}^\\circ`, `The boat moves ${ew} and ${ns}. $\\alpha$ is the angle between ${ns} and the velocity.`),
        m(x > 0 ? (y > 0 ? `\\text{bearing}=${B}^\\circ` : `180^\\circ-${f3(al)}^\\circ=${B}^\\circ`) : (y > 0 ? `360^\\circ-${f3(al)}^\\circ=${B}^\\circ` : `180^\\circ+${f3(al)}^\\circ=${B}^\\circ`), 'Bearings go clockwise from north and have three figures.')] };
  } },
{ id: 'motion2d-suvat', section: 'constant', name: 'Position and speed with constant acceleration', level: 1,
  make(r) {
    const u = [r.nz(-6, 6), r.nz(-6, 6)], a = [r.nz(-3, 3), r.nz(-3, 3)], p = [r.nz(-9, 9), r.nz(-9, 9)], T = r.int(1, 4) * 2;
    const s = [0, 1].map(i => u[i] * T + a[i] * T * T / 2), v = [0, 1].map(i => u[i] + a[i] * T); if (!v[0] || !v[1] || !s[0] || !s[1]) return redo('motion2d-suvat', r);
    need([0, 1].every(i => near(s[i], (u[i] + v[i]) * T / 2))); const f = [s[0] + p[0], s[1] + p[1]]; if (!f[0] && !f[1]) return redo('motion2d-suvat', r);
    return { q: `A particle has constant acceleration $${br(...a)}$ m s⁻². When $t=0$ its position is $${br(...p)}$ m and its velocity is $${br(...u)}$ m s⁻¹. Find its position and its speed when $t=${T}$.`,
      a: `$${br(...f)}$ m and $${f3(Math.hypot(...v))}$ m s⁻¹`,
      steps: [m(`\\mathbf s=${T}${br(...u)}+\\tfrac12(${T}^2)${br(...a)}=${vec(...s)}`, 'Use $\\mathbf s=\\mathbf ut+\\tfrac12\\mathbf at^2$. This is the displacement.'),
        m(`\\mathbf r=${br(...p)}+${br(...s)}=${vec(...f)}`, 'Add the starting position.'),
        m(`\\mathbf v=${br(...u)}+${T}${br(...a)}=${vec(...v)}`, 'Use $\\mathbf v=\\mathbf u+\\mathbf at$.'),
        m(`\\sqrt{${sg(v[0])}^2+${sg(v[1])}^2}=${f3(Math.hypot(...v))}\\text{ m s}^{-1}`, 'Speed is the size of the velocity.')] };
  } },
{ id: 'motion2d-find-acceleration', section: 'constant', name: 'Find the acceleration from two positions', level: 2,
  make(r) {
    const a = [r.nz(-4, 4), r.nz(-4, 4)], u = [r.nz(-5, 5), r.nz(-5, 5)], p = [r.int(-6, 6), r.nz(-6, 6)], T = r.pick([2, 4]), s = [0, 1].map(i => u[i] * T + a[i] * T * T / 2), q = [p[0] + s[0], p[1] + s[1]];
    if ((!q[0] && !q[1]) || !s[0] || !s[1]) return redo('motion2d-find-acceleration', r); const d = [0, 1].map(i => s[i] - u[i] * T); need(d.every((x, i) => near(2 * x / (T * T), a[i])));
    return { q: `A particle has constant acceleration. It passes the point with position vector $${br(...p)}$ m with velocity $${br(...u)}$ m s⁻¹. After ${T} s it is at $${br(...q)}$ m. Find its acceleration.`,
      a: `$${br(...a)}$ m s⁻²`,
      steps: [m(`\\mathbf s=${br(...q)}-${br(...p)}=${vec(...s)}`, 'Displacement is new position minus old position.'),
        m(`${vec(...s)}=${T}${br(...u)}+\\tfrac12(${T}^2)\\mathbf a`, 'Use $\\mathbf s=\\mathbf ut+\\tfrac12\\mathbf at^2$. The final velocity is not involved.'),
        m(`${T * T / 2}\\mathbf a=${br(...s)}-${br(u[0] * T, u[1] * T)}=${vec(...d)}`, 'Collect the known vectors on one side.'),
        m(`\\mathbf a=${vec(...a)}`, `Divide both parts by ${T * T / 2}.`)] };
  } },
{ id: 'motion2d-differentiate', section: 'rates', name: 'Differentiate a position vector', level: 1,
  make(r) {
    const p = r.int(1, 3), q = r.nz(-6, 6), c = r.nz(-4, 4), d = r.nz(-9, 9), T = r.int(1, 3), v = [3 * p * T * T + q, 2 * c * T], a = [6 * p * T, 2 * c];
    const f = t => [p * t ** 3 + q * t, c * t * t + d], h = 1e-4; need([0, 1].every(i => Math.abs((f(T + h)[i] - f(T - h)[i]) / (2 * h) - v[i]) < 1e-5)); if (!v[0]) return redo('motion2d-differentiate', r);
    return { q: `The position of a particle is $\\mathbf r=(${poly([[p, 't^3'], [q, 't']])})\\mathbf i+(${poly([[c, 't^2'], [d, '']])})\\mathbf j$ metres. Find its speed and the magnitude of its acceleration when $t=${T}$.`,
      a: `$${f3(Math.hypot(...v))}$ m s⁻¹ and $${f3(Math.hypot(...a))}$ m s⁻²`,
      steps: [m(`\\mathbf v=(${poly([[3 * p, 't^2'], [q, '']])})\\mathbf i${c < 0 ? '-' : '+'}${co(Math.abs(2 * c), 't')}\\mathbf j`, 'Differentiate each part. The constant disappears.'),
        m(`\\mathbf a=${co(6 * p, 't')}\\mathbf i${c < 0 ? '-' : '+'}${Math.abs(2 * c)}\\mathbf j`, 'Differentiate again.'),
        m(`t=${T}:\\ \\mathbf v=${vec(...v)},\\quad\\text{speed}=${f3(Math.hypot(...v))}\\text{ m s}^{-1}`, 'Substitute, then use Pythagoras.'),
        m(`\\mathbf a=${vec(...a)},\\quad|\\mathbf a|=${f3(Math.hypot(...a))}\\text{ m s}^{-2}`, 'The same for the acceleration.')] };
  } },
{ id: 'motion2d-integrate', section: 'back', name: 'Integrate a velocity vector', level: 2,
  make(r) {
    const a = r.int(1, 3), b = r.nz(-4, 4), c = r.nz(-3, 3), d = r.nz(-5, 5), t0 = r.int(1, 2), T = r.int(t0 + 1, 4), f = t => [a * t ** 3 + b * t * t, c * t * t + d * t], k = [r.nz(-5, 5), r.nz(-5, 5)];
    const p = [f(t0)[0] + k[0], f(t0)[1] + k[1]], e = [f(T)[0] + k[0], f(T)[1] + k[1]]; if ((!p[0] && !p[1]) || (!e[0] && !e[1])) return redo('motion2d-integrate', r);
    return { q: `A particle has velocity $\\mathbf v=(${poly([[3 * a, 't^2'], [2 * b, 't']])})\\mathbf i+(${poly([[2 * c, 't'], [d, '']])})\\mathbf j$ m s⁻¹. When $t=${t0}$ its position is $${br(...p)}$ m. Find its position when $t=${T}$, and its distance from $O$ then.`,
      a: `$${br(...e)}$ m, at a distance of $${f3(Math.hypot(...e))}$ m`,
      steps: [m(`\\mathbf r=(${poly([[a, 't^3'], [b, 't^2']])})\\mathbf i+(${poly([[c, 't^2'], [d, 't']])})\\mathbf j+\\mathbf c`, 'Integrate each part and add a constant vector.'),
        m(`t=${t0}:\\ ${br(...f(t0)) === '(0)' ? '\\mathbf 0' : vec(...f(t0))}+\\mathbf c=${vec(...p)}`, 'Use the known position at its own time.'),
        m(`\\mathbf c=${vec(...k)}`, 'Subtract.'),
        m(`t=${T}:\\ \\mathbf r=${br(...f(T)) === '(0)' ? '\\mathbf 0' : br(...f(T))}+${br(...k)}=${vec(...e)}`, 'Substitute and add the constant vector.'),
        m(`|\\mathbf r|=${f3(Math.hypot(...e))}\\text{ m}`, 'Distance from $O$ is the size of the position vector.')] };
  } },
{ id: 'motion2d-direction', section: 'direction', name: 'Find when it moves in a given direction', level: 2,
  make(r) {
    const p = r.int(1, 7), q = -r.int(0, 5), s = r.pick([1, -1]), b = p + q, n = p * q, c = r.nz(-3, 3), d = r.int(1, 9);
    // t^2 + e t + g = s(c t + d) has roots p and q
    const e = s * c - b, g = s * d + n, x = p * p + e * p + g, y = c * p + d; need(near(x, s * y)); if (x <= 0 || !g && !e) return redo('motion2d-direction', r);
    return { q: `$\\mathbf i$ is east and $\\mathbf j$ is north. For $t\\ge0$ a particle has velocity $\\mathbf v=(${poly([[1, 't^2'], [e, 't'], [g, '']])})\\mathbf i+(${poly([[c, 't'], [d, '']])})\\mathbf j$ m s⁻¹. Find every time when it is moving on a bearing of $${s > 0 ? '045' : '135'}^\\circ$.`,
      a: `$t=${p}$`,
      steps: [m(`${poly([[1, 't^2'], [e, 't'], [g, '']])}=${s > 0 ? poly([[c, 't'], [d, '']]) : `-(${poly([[c, 't'], [d, '']])})`}`, s > 0 ? 'North-east: the two parts are equal.' : 'South-east: the parts have equal size and opposite signs.'),
        m(`${poly([[1, 't^2'], [-b, 't'], [n, '']])}=0\\;\\Rightarrow\\;t=${p}${q === p ? '' : `\\text{ or }${q}`}`, 'Bring every term to one side and solve.'),
        m(`t=${p}:\\ \\mathbf v=${vec(x, y)}`, `East is positive and ${s > 0 ? 'north is positive' : 'north is negative'}, so this is the right direction.`),
        t(q < 0 ? `Reject $t=${q}$, because $t\\ge0$.` : `At $t=0$, $\\mathbf v=${vec(g, d)}$, which is ${g > 0 ? 'also in this direction, so keep it' : 'in the opposite direction, so reject it'}.`, 'Always check the signs at each root.')], ...(q === 0 && g > 0 ? { a: `$t=0$ and $t=${p}$` } : {}) };
  } },
{ id: 'motion2d-horizontal', section: 'model', name: 'An object thrown horizontally', level: 1,
  make(r) {
    const u = r.int(3, 20), h = r.int(2, 60), T = Math.sqrt(2 * h / G); need(near(G * T * T / 2, h));
    return { q: `A stone is thrown horizontally at ${u} m s⁻¹ from a point ${h} m above level ground. Find the time until it lands and the horizontal distance it travels.`,
      a: `$${f3(T)}$ s and $${f3(u * T)}$ m`,
      steps: [m(`-${h}=0-4.9t^2`, 'Vertical motion, up positive. The vertical starting velocity is 0.'),
        m(`t=\\sqrt{\\frac{${h}}{4.9}}=${f4(T)}`, 'Take the positive root and keep the full value.'),
        m(`x=${u}\\times${f4(T)}=${f3(u * T)}\\text{ m}`, 'The horizontal velocity is constant.')] };
  } },
{ id: 'motion2d-level', section: 'level', name: 'Time, range and height on level ground', level: 1,
  make(r) {
    const [o, a, h] = r.pick(TRI), k = r.pick(h === 5 ? [2, 3, 4, 5, 6] : h === 13 ? [1, 2] : [1]), U = h * k, ux = a * k, uy = o * k, T = 2 * uy / G, H = uy * uy / (2 * G); need(near(H, uy * T / 2 - G * T * T / 8));
    return { q: `A ball is projected from level ground at ${U} m s⁻¹, at an angle $\\theta$ above the horizontal, where $\\sin\\theta=\\tfrac{${o}}{${h}}$. Find the time until it lands, its range and its greatest height.`,
      a: `$${f3(T)}$ s, $${f3(ux * T)}$ m and $${f3(H)}$ m`,
      steps: [m(`\\text{up: }${U}\\times\\tfrac{${o}}{${h}}=${uy},\\qquad\\text{across: }${U}\\times\\tfrac{${a}}{${h}}=${ux}`, `Draw the triangle with sides ${o}, ${a}, ${h} to get $\\cos\\theta$.`),
        m(`0=${uy}t-4.9t^2\\;\\Rightarrow\\;t=\\frac{${uy}}{4.9}=${f4(T)}`, 'It lands when the vertical displacement is 0. Reject $t=0$.'),
        m(`x=${ux}\\times${f4(T)}=${f3(ux * T)}\\text{ m}`, 'Constant horizontal velocity.'),
        m(`0=${uy}^2-19.6H\\;\\Rightarrow\\;H=${f3(H)}\\text{ m}`, 'At the top the vertical velocity is 0. Use $v^2=u^2+2as$.')] };
  } },
{ id: 'motion2d-find-launch', section: 'level', name: 'Find the launch from the flight', level: 2,
  make(r) {
    const T = r.int(2, 6), ux = r.int(6, 30), R = ux * T, uy = 4.9 * T, U = Math.hypot(ux, uy), th = deg(Math.atan(uy / ux)); need(near(U * U * S(2 * th) / G, R));
    return { q: `A ball is hit from level ground. It lands ${R} m away on the same level after ${T} s. Find its speed and angle of projection.`,
      a: `$${f3(U)}$ m s⁻¹ at $${f3(th)}^\\circ$ above the horizontal`,
      steps: [m(`\\text{across: }${R}\\div${T}=${ux}`, 'The horizontal velocity is constant.'),
        m(`0=${T}u-4.9(${T})^2\\;\\Rightarrow\\;u=${ex(uy)}`, 'The vertical displacement is 0 for the whole flight.'),
        m(`\\sqrt{${ux}^2+${ex(uy)}^2}=${f3(U)}\\text{ m s}^{-1}`, 'Combine the parts with Pythagoras.'),
        m(`\\tan\\theta=\\frac{${ex(uy)}}{${ux}}\\;\\Rightarrow\\;\\theta=${f3(th)}^\\circ`, 'Vertical part over horizontal part.')] };
  } },
{ id: 'motion2d-cliff', section: 'heights', name: 'Land below the starting point', level: 2,
  make(r) {
    const U = r.int(6, 25), th = r.pick([15, 20, 25, 30, 35, 40, 50, 55]), up = r.int(0, 3) > 0, h = r.int(5, 50), uy = (up ? 1 : -1) * U * S(th), T = (uy + Math.sqrt(uy * uy + 4 * 4.9 * h)) / 9.8, x = U * C(th) * T; need(near(uy * T - 4.9 * T * T, -h) && T > 0);
    return { q: `A stone is thrown at ${U} m s⁻¹ from the top of a vertical cliff ${h} m high. The direction is $${th}^\\circ$ ${up ? 'above' : 'below'} the horizontal. Find the time until it reaches the ground, and how far from the foot of the cliff it lands.`,
      a: `$${f3(T)}$ s and $${f3(x)}$ m`,
      steps: [m(`-${h}=${up ? '' : '-'}(${U}\\sin${th}^\\circ)t-4.9t^2`, `Vertical motion with up positive. The ground is at $-${h}$.${up ? '' : ' It is thrown downwards, so its vertical velocity is negative too.'}`),
        m(`4.9t^2${up ? '-' : '+'}${f4(Math.abs(uy))}\\,t-${h}=0`, 'Bring every term to one side.'),
        m(`t=${f4(T)}`, 'Solve the quadratic. Reject the negative root, because it is before the throw.'),
        m(`x=${U}\\cos${th}^\\circ\\times${f4(T)}=${f3(x)}\\text{ m}`, 'Horizontal velocity times time.')] };
  } },
{ id: 'motion2d-wall', section: 'heights', name: 'Does it clear a wall?', level: 2,
  make(r) {
    const U = r.int(14, 30), th = r.pick([30, 35, 40, 45, 50, 55]), R = U * U * S(2 * th) / G, d = r.int(Math.ceil(R * 0.2), Math.floor(R * 0.85)), T = d / (U * C(th)), y = U * S(th) * T - 4.9 * T * T, w = Math.max(1, Math.round(y) + r.nz(-3, 2)), g = y - w; if (Math.abs(g) < 0.1) return redo('motion2d-wall', r);
    need(near(y, d * Math.tan(rad(th)) - G * d * d / (2 * U * U * C(th) ** 2)) && y > 0);
    return { q: `A ball is kicked from level ground at ${U} m s⁻¹ and $${th}^\\circ$ above the horizontal, towards a vertical wall ${w} m high and ${d} m away. Find how far above or below the top of the wall it is when it gets there.`,
      a: `$${f3(Math.abs(g))}$ m ${g > 0 ? 'above the top, so it clears the wall' : 'below the top, so it hits the wall'}`,
      steps: [m(`${d}=(${U}\\cos${th}^\\circ)t\\;\\Rightarrow\\;t=${f4(T)}`, 'Horizontal motion gives the time to the wall.'),
        m(`y=(${U}\\sin${th}^\\circ)(${f4(T)})-4.9(${f4(T)})^2=${f4(y)}`, 'Vertical motion at the same time.'),
        m(g > 0 ? `${f4(y)}-${w}=${f3(g)}\\text{ m}` : `${w}-${f4(y)}=${f3(-g)}\\text{ m}`, `Compare the height with the wall. It ${g > 0 ? 'clears' : 'hits'} the wall.`)] };
  } },
{ id: 'motion2d-velocity', section: 'velocity', name: 'Speed and direction after a given time', level: 2,
  make(r) {
    const U = r.int(12, 30), th = r.pick([25, 30, 35, 40, 50, 55, 60]), top = U * S(th) / G, T = r.int(2, Math.max(3, Math.floor(top * 2 * 5))) / 5, x = U * C(th), y = U * S(th) - G * T, V = Math.hypot(x, y), al = deg(Math.atan(Math.abs(y) / x)); if (Math.abs(y) < 0.5) return redo('motion2d-velocity', r);
    need(near(V * V, U * U - 2 * G * (U * S(th) * T - 4.9 * T * T)));
    return { q: `A ball is thrown at ${U} m s⁻¹ and $${th}^\\circ$ above the horizontal. Find its speed and direction of motion ${ex(T)} s later, while it is still in the air.`,
      a: `$${f3(V)}$ m s⁻¹ at $${f3(al)}^\\circ$ ${y > 0 ? 'above' : 'below'} the horizontal`,
      steps: [m(`v_x=${U}\\cos${th}^\\circ=${f4(x)}`, 'Horizontal: constant.'),
        m(`v_y=${U}\\sin${th}^\\circ-9.8(${ex(T)})=${f4(y)}`, `Vertical: $v=u+at$. The sign shows it is moving ${y > 0 ? 'up' : 'down'}.`),
        m(`\\sqrt{${f4(x)}^2+${f4(Math.abs(y))}^2}=${f3(V)}\\text{ m s}^{-1}`, 'Pythagoras.'),
        m(`\\tan\\alpha=\\frac{${f4(Math.abs(y))}}{${f4(x)}}\\;\\Rightarrow\\;\\alpha=${f3(al)}^\\circ`, `Vertical part over horizontal part. Say that it is ${y > 0 ? 'above' : 'below'} the horizontal.`)] };
  } },
{ id: 'motion2d-speed-height', section: 'velocity', name: 'Use a speed at a known height', level: 3,
  make(r) {
    const uy = r.int(10, 24), h = r.int(2, Math.floor(uy * uy / (2 * G)) - 2), w2 = uy * uy - 2 * G * h, V = Math.ceil(Math.sqrt(w2)) + r.int(1, 9), x = Math.sqrt(V * V - w2); need(w2 > 0 && near(x * x + uy * uy - 2 * G * h, V * V));
    return { q: `A ball leaves the ground with vertical velocity ${uy} m s⁻¹. When it is ${h} m above the ground its speed is ${V} m s⁻¹. Find the horizontal part of its velocity.`,
      a: `$${f3(x)}$ m s⁻¹`,
      steps: [m(`v_y^2=${uy}^2-2(9.8)(${h})=${ex(w2)}`, 'Vertical motion only. The speed in the question is not a vertical velocity.'),
        m(`v_x^2+${ex(w2)}=${V}^2`, 'The speed is made of two parts at right angles.'),
        m(`v_x=\\sqrt{${ex(V * V - w2)}}=${f3(x)}\\text{ m s}^{-1}`, 'This part is the same for the whole flight.')] };
  } },
{ id: 'motion2d-path', section: 'path', name: 'Find the equation of the path', level: 2,
  make(r) {
    const p = r.pick([2, 4, 5, 10]), q = r.int(2, 15), h = r.int(1, 9), A = q / p, B = 5 / (p * p), X = A / (2 * B), Y = h + A * X - B * X * X; need(near(Y, h + q * q / 20) && near(X, p * q / 10));
    return { q: `Take $g=10$. A ball is thrown from a point ${h} m above level ground with velocity $${br(p, q)}$ m s⁻¹, where $\\mathbf j$ is upwards. Find an equation for its height $y$ metres above the ground when it has travelled $x$ metres horizontally. Then find its greatest height.`,
      a: `$y=${h}+${co(A, 'x')}-${co(B, 'x^2')}$, and ${ex(Y)} m`,
      steps: [m(`x=${p}t,\\qquad y=${h}+${q}t-5t^2`, 'The horizontal and vertical displacements, with the starting height added.'),
        m(`t=\\frac{x}{${p}}`, 'Make $t$ the subject of the simpler equation.'),
        m(`y=${h}+${q}\\left(\\frac{x}{${p}}\\right)-5\\left(\\frac{x}{${p}}\\right)^2=${h}+${co(A, 'x')}-${co(B, 'x^2')}`, `Substitute, and square the ${p} as well.`),
        m(`\\frac{\\mathrm dy}{\\mathrm dx}=${ex(A)}-${co(2 * B, 'x')}=0\\;\\Rightarrow\\;x=${ex(X)}`, 'The path is flat at the top.'),
        m(`y=${ex(Y)}\\text{ m}`, 'Substitute into the path.')] };
  } },
{ id: 'motion2d-unknown-speed', section: 'unknown', name: 'Find the speed that hits a target', level: 3,
  make(r) {
    const th = r.pick([30, 35, 40, 45, 50, 55, 60]), d = r.int(10, 50), k = d * Math.tan(rad(th)), y = r.int(-6, Math.min(12, Math.floor(k * 0.7))), W = 4.9 * d * d / C(th) ** 2, U = Math.sqrt(W / (k - y)), T = d / (U * C(th)); need(near(U * S(th) * T - 4.9 * T * T, y));
    return { q: `A ball is thrown at $${th}^\\circ$ above the horizontal. It hits a target ${d} m away horizontally, ${y === 0 ? 'at the same level as the starting point' : `${Math.abs(y)} m ${y > 0 ? 'above' : 'below'} the starting point`}. Find the speed of projection.`,
      a: `$${f3(U)}$ m s⁻¹`,
      steps: [m(`t=\\frac{${d}}{U\\cos${th}^\\circ}`, 'Horizontal motion, with $U$ for the unknown speed.'),
        m(`${y}=${d}\\tan${th}^\\circ-\\frac{4.9\\times${d}^2}{U^2\\cos^2${th}^\\circ}`, 'Vertical motion with this $t$. In the first term $U$ cancels.'),
        m(`\\frac{${f4(W)}}{U^2}=${f4(k)}${y ? `${y < 0 ? '+' : '-'}${Math.abs(y)}=${f4(k - y)}` : ''}`, 'Work out the numbers and get the $U^2$ term alone.'),
        m(`U=\\sqrt{\\frac{${f4(W)}}{${f4(k - y)}}}=${f3(U)}\\text{ m s}^{-1}`, 'Rearrange and take the positive root.')] };
  } },
{ id: 'motion2d-unknown-angle', section: 'unknown', name: 'Find the two angles that hit a target', level: 3,
  make(r) {
    const U = r.pick([14, 20, 21, 28, 35]), d = r.int(8, Math.floor(U * U / G * 0.85)), y = r.int(1, 10), k = 4.9 * d * d / (U * U), D = d * d - 4 * k * (k + y); if (D < 1) return redo('motion2d-unknown-angle', r);
    const a = (d - Math.sqrt(D)) / (2 * k), b = (d + Math.sqrt(D)) / (2 * k), A = deg(Math.atan(a)), B = deg(Math.atan(b)); if (B > 88) return redo('motion2d-unknown-angle', r); for (const z of [A, B]) need(near(d * Math.tan(rad(z)) - 4.9 * d * d / (U * U * C(z) ** 2), y));
    return { q: `A ball is thrown at ${U} m s⁻¹ and hits a point ${d} m away horizontally and ${y} m higher than the start. Find the two possible angles of projection.`,
      a: `$${f3(A)}^\\circ$ and $${f3(B)}^\\circ$`,
      steps: [m(`${y}=${d}\\tan\\theta-\\frac{9.8\\times${d}^2}{2\\times${U}^2\\cos^2\\theta}`, 'Remove $t$ from the two equations of motion.'),
        m(`${y}=${d}\\tan\\theta-${f4(k)}(1+\\tan^2\\theta)`, 'Use $\\dfrac1{\\cos^2\\theta}=1+\\tan^2\\theta$.'),
        m(`${f4(k)}\\tan^2\\theta-${d}\\tan\\theta+${f4(k + y)}=0`, 'A quadratic in $\\tan\\theta$.'),
        m(`\\tan\\theta=${f4(a)}\\text{ or }${f4(b)}`, 'Solve it.'),
        m(`\\theta=${f3(A)}^\\circ\\text{ or }${f3(B)}^\\circ`, 'One low throw and one high throw.')] };
  } },
{ id: 'motion2d-letters', section: 'letters', name: 'Two points at the same height, in letters', level: 3,
  make(r) {
    // tan at A = p/q, AB = n h; horizontal^2 = (n q / 2p) gh ; speed^2 = that + (p/q)^2 that + 2gh
    const [p, q] = r.pick([[1, 2], [1, 3], [2, 3], [1, 1], [3, 4], [1, 4]]), n = r.int(1, 8), a = n * q, b = 2 * p, N = a * (q * q + p * p) + 2 * b * q * q, D = b * q * q;
    need(near(N / D, a / b * (1 + p * p / (q * q)) + 2)); const f = frac(N, D), h2 = frac(a, b), w2 = frac(a * p * p, b * q * q), TA = frac(p, q), u = s => s === '1' ? '' : s;
    return { q: `A particle is projected from level ground. On its way up it passes $A$, at height $h$, moving at angle $\\alpha$ to the horizontal, where $\\tan\\alpha=${TA}$. On its way down it passes $B$, also at height $h$. The distance $AB$ is $${co(n, 'h')}$. Find the speed of projection in terms of $g$ and $h$.`,
      a: `$\\sqrt{${u(f)}gh}$`,
      steps: [m(`\\text{at }A:\\ \\text{across }p,\\quad\\text{up }w=${u(TA)}p`, 'The direction at $A$ comes from the velocity at $A$.'),
        m(`0=wT-\\tfrac12gT^2\\;\\Rightarrow\\;T=\\frac{2w}{g}`, 'From $A$ to $B$ there is no change in height. $T$ is the time between them.'),
        m(`${co(n, 'h')}=pT=\\frac{2pw}{g}\\;\\Rightarrow\\;p^2=${u(h2)}gh`, `Horizontal distance $AB$. Then replace $w$ by $${u(TA)}p$.`),
        m(`w^2=${u(w2)}gh`, `Multiply $p^2$ by $\\left(${TA}\\right)^2$.`),
        m(`V^2=w^2+2gh`, 'From the ground to $A$, vertically. $V$ is the vertical part of the launch velocity.'),
        m(`\\text{speed}^2=p^2+V^2=${u(f)}gh`, 'Pythagoras at the launch point. The horizontal part has not changed.')] };
  } },
];
