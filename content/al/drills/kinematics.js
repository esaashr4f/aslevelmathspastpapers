// Fresh-number practice for "Motion in a straight line". g = 9.8 unless a question says otherwise.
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
module.exports = [
{ id: 'kinematics-average', section: 'words', name: 'Find average speed and average velocity', level: 1,
  make(r) {
    const t1 = r.int(20, 60), t2 = r.int(20, 60), d1 = r.int(12, 40) * 10, d2 = r.int(3, 11) * 10, D = d1 + d2, s = d1 - d2, T = t1 + t2; need(D > s && s > 0);
    return { q: `A runner goes ${d1} m along a straight track in ${t1} s, then turns and jogs ${d2} m back in ${t2} s. Find the average speed and the average velocity for the whole time.`,
      a: `$${f3(D / T)}$ m s⁻¹, and $${f3(s / T)}$ m s⁻¹ in the first direction`,
      steps: [m(`\\text{distance}=${d1}+${d2}=${D},\\quad\\text{displacement}=${d1}-${d2}=${s}`, 'Distance counts every metre. Displacement counts the way back as negative.'),
        m(`\\text{average speed}=\\frac{${D}}{${T}}=${f3(D / T)}\\text{ m s}^{-1}`, `Divide by the total time, ${t1} + ${t2} = ${T} s.`),
        m(`\\text{average velocity}=\\frac{${s}}{${T}}=${f3(s / T)}\\text{ m s}^{-1}`, 'Displacement divided by the same time.')] };
  } },
{ id: 'kinematics-either-way', section: 'words', name: 'Find when the speed has a given value', level: 1,
  make(r) {
    const b = r.int(2, 6), p = r.int(1, 5), q = r.int(p + 1, p + 7), k2 = b * (q - p); if (k2 % 2) return redo('kinematics-either-way', r);
    const k = k2 / 2, a = b * p + k; need(a - b * p === k && a - b * q === -k);
    return { q: `A particle has velocity $v=${a}-${b}t$ m s⁻¹ at time $t$ s, for $t\\ge0$. Find the times when its speed is ${k} m s⁻¹.`, a: `$t=${p}$ and $t=${q}$`,
      steps: [t(`Speed ${k} means $v=${k}$ or $v=-${k}$.`, 'Speed is the size of the velocity, in either direction.'),
        m(`${a}-${b}t=${k}\\;\\Rightarrow\\;t=${p}`, 'Moving in the positive direction.'),
        m(`${a}-${b}t=-${k}\\;\\Rightarrow\\;t=${q}`, 'Moving in the negative direction.')] };
  } },
{ id: 'kinematics-read-graph', section: 'graphs', name: 'Read a velocity–time graph that crosses the axis', level: 2,
  make(r) {
    const V = r.int(4, 12), t1 = r.int(2, 6), a = r.pick([1, 2, 4]); if (V % a) return redo('kinematics-read-graph', r);
    const up = V / a, dn = r.int(1, 6), W = a * dn, t0 = t1 + up, t2 = t0 + dn, A = V * t1 + V * up / 2, B = W * dn / 2; need(near(A - B, V * t1 + (V - W) / 2 * (up + dn)));
    return { q: `A velocity–time graph is made of two straight lines. They join $(0,${V})$ to $(${t1},${V})$, and then $(${t1},${V})$ to $(${t2},-${W})$. Units are m s⁻¹ and s. Find the acceleration in the second stage, the displacement at $t=${t2}$ and the total distance travelled.`,
      a: `$-${a}$ m s⁻², $${ex(A - B)}$ m and $${ex(A + B)}$ m`,
      steps: [m(`a=\\frac{-${W}-${V}}{${t2}-${t1}}=-${a}\\text{ m s}^{-2}`, 'Acceleration is the gradient: change in velocity over change in time.'),
        m(`\\text{at rest at }t=${t1}+\\frac{${V}}{${a}}=${t0}`, 'The graph crosses the axis here, so split the area.'),
        m(`\\text{above: }${V}\\times${t1}+\\tfrac12\\times${up}\\times${V}=${ex(A)}`, 'A rectangle and a triangle.'),
        m(`\\text{below: }\\tfrac12\\times${dn}\\times${W}=${ex(B)}`, 'A triangle under the axis.'),
        m(`\\text{displacement}=${ex(A)}-${ex(B)}=${ex(A - B)},\\quad\\text{distance}=${ex(A)}+${ex(B)}=${ex(A + B)}`, 'The part below counts as negative for displacement and positive for distance.')] };
  } },
{ id: 'kinematics-journey', section: 'journeys', name: 'Find a missing time in a journey', level: 2,
  make(r) {
    const V = r.int(8, 30), t1 = r.int(4, 20), t3 = r.int(4, 20), T = r.int(10, 90), D = V * (t1 + t3) / 2 + V * T; if (!Number.isInteger(D)) return redo('kinematics-journey', r);
    const tot = t1 + T + t3; need(near(D, V * (tot + T) / 2));
    return { q: `A train starts from rest and accelerates uniformly to ${V} m s⁻¹ in ${t1} s. It keeps this speed for $T$ seconds, then decelerates uniformly to rest in ${t3} s. It travels ${D} m altogether. Find $T$ and the average speed.`,
      a: `$T=${T}$ and $${f3(D / tot)}$ m s⁻¹`,
      steps: [m(`\\tfrac12\\times${t1}\\times${V}+${V}T+\\tfrac12\\times${t3}\\times${V}=${D}`, 'Distance is the area under the velocity–time graph: triangle, rectangle, triangle.'),
        m(`${V}T=${D}-${ex(V * (t1 + t3) / 2)}=${V * T}`, 'Take away the two triangles.'),
        m(`T=${T}`, `Divide by ${V}.`),
        m(`\\frac{${D}}{${tot}}=${f3(D / tot)}\\text{ m s}^{-1}`, `Total distance over total time, ${t1} + ${T} + ${t3} = ${tot} s.`)] };
  } },
{ id: 'kinematics-choose', section: 'choosing', name: 'Choose a constant acceleration formula', level: 1,
  make(r) {
    const u = r.int(2, 12), a = r.pick([0.5, 1, 1.5, 2, 2.5, 3]), T = r.int(2, 10), v = u + a * T, s = u * T + a * T * T / 2, k = r.int(0, 3); need(near(v * v, u * u + 2 * a * s));
    const Q = [[`Its velocity goes from ${u} m s⁻¹ to ${ex(v)} m s⁻¹ over a distance of ${ex(s)} m. Find the acceleration.`, `$${ex(a)}$ m s⁻²`, `${ex(v)}^2=${u}^2+2a(${ex(s)})`, `2a(${ex(s)})=${ex(v * v - u * u)}\\;\\Rightarrow\\;a=${ex(a)}\\text{ m s}^{-2}`, 'Time is neither known nor wanted, so use $v^2=u^2+2as$.'],
      [`Its initial velocity is ${u} m s⁻¹ and its acceleration is ${a} m s⁻². Find its displacement after ${T} s.`, `$${ex(s)}$ m`, `s=${u}(${T})+\\tfrac12(${a})(${T})^2`, `s=${ex(u * T)}+${ex(a * T * T / 2)}=${ex(s)}\\text{ m}`, 'The final velocity is neither known nor wanted, so use $s=ut+\\tfrac12at^2$.'],
      [`It reaches ${ex(v)} m s⁻¹ after travelling ${ex(s)} m in ${T} s. Find its initial velocity.`, `$${u}$ m s⁻¹`, `${ex(s)}=\\tfrac12(u+${ex(v)})\\times${T}`, `u+${ex(v)}=${ex(2 * s / T)}\\;\\Rightarrow\\;u=${u}\\text{ m s}^{-1}`, 'The acceleration is neither known nor wanted, so use $s=\\tfrac12(u+v)t$.'],
      [`It has acceleration ${a} m s⁻² for ${T} s, and reaches ${ex(v)} m s⁻¹. Find its displacement in that time.`, `$${ex(s)}$ m`, `s=${ex(v)}(${T})-\\tfrac12(${a})(${T})^2`, `s=${ex(v * T)}-${ex(a * T * T / 2)}=${ex(s)}\\text{ m}`, 'The initial velocity is neither known nor wanted, so use $s=vt-\\tfrac12at^2$.']][k];
    return { q: 'A particle moves in a straight line with constant acceleration. ' + Q[0], a: Q[1], steps: [m(Q[2], Q[4]), m(Q[3], 'Work it out.')] };
  } },
{ id: 'kinematics-two-times', section: 'choosing', name: 'Find both times at a given position', level: 2,
  make(r) {
    const p = r.int(1, 4), q = r.int(p + 1, 8), k = r.pick([1, 1.5, 2, 2.5]), a = -2 * k, u = k * (p + q), s = k * p * q; need(near(u * p + a * p * p / 2, s) && near(u * q + a * q * q / 2, s));
    return { q: `A particle passes $O$ with velocity ${ex(u)} m s⁻¹ and has constant acceleration $${ex(a)}$ m s⁻². Find the times when it is ${ex(s)} m from $O$ on the positive side.`, a: `$t=${p}$ and $t=${q}$`,
      steps: [m(`${ex(s)}=${ex(u)}t+\\tfrac12(${ex(a)})t^2`, 'Use $s=ut+\\tfrac12at^2$. The final velocity is not involved.'),
        m(`${poly([[k, 't^2'], [-u, 't'], [s, '']])}=0`, 'Bring every term to one side.'),
        ...(k === 1 ? [] : [m(`${poly([[1, 't^2'], [-(p + q), 't'], [p * q, '']])}=0`, `Divide by ${k}.`)]),
        m(`(t-${p})(t-${q})=0`, 'Factorise. Both times are positive, so it passes this point going out and coming back.')] };
  } },
{ id: 'kinematics-two-stretches', section: 'choosing', name: 'Use two stretches to find the acceleration', level: 3,
  make(r) {
    const u = r.int(1, 12), a = r.pick([0.5, 1, 1.5, 2, 3]), p = r.int(2, 5), q = r.int(2, 6), f = T => u * T + a * T * T / 2, A = f(p), B = f(p + q) - A, n = p + q; need(near(B, (u + a * p) * q + a * q * q / 2));
    return { q: `A car has constant acceleration. It travels ${ex(A)} m in ${p} s and a further ${ex(B)} m in the next ${q} s. Find its acceleration and its speed at the start.`, a: `$${ex(a)}$ m s⁻² and $${u}$ m s⁻¹`,
      steps: [m(`${ex(A)}=${p}u+${ex(p * p / 2)}a`, 'Use $s=ut+\\tfrac12at^2$ for the first stretch.'),
        m(`${ex(A + B)}=${n}u+${ex(n * n / 2)}a`, `Start from the same point again, so $u$ is the same. The time is ${n} s and the distance is the total.`),
        m(`${ex(A * n / p)}`.length > 8 ? `${p}\\times${ex(A + B)}-${n}\\times${ex(A)}=\\left(${p}\\times${ex(n * n / 2)}-${n}\\times${ex(p * p / 2)}\\right)a` : `${p}\\times${ex(A + B)}-${n}\\times${ex(A)}=${ex(p * n * n / 2 - n * p * p / 2)}a`, `Multiply the second equation by ${p} and the first by ${n}, then subtract. The $u$ terms cancel.`),
        m(`a=\\frac{${ex(p * (A + B) - n * A)}}{${ex(p * n * n / 2 - n * p * p / 2)}}=${ex(a)}`, 'Divide.'),
        m(`${p}u=${ex(A)}-${ex(p * p * a / 2)}\\;\\Rightarrow\\;u=${u}`, 'Put $a$ back into the first equation.')] };
  } },
{ id: 'kinematics-throw', section: 'gravity', name: 'Throw a ball up from above the ground', level: 2,
  make(r) {
    const u = r.int(4, 22), h = r.int(2, 30), up = u * u / 19.6, T = (u + Math.sqrt(u * u + 19.6 * h)) / G, v = Math.sqrt(u * u + 19.6 * h); need(near(u * T - 4.9 * T * T, -h));
    return { q: `A ball is thrown straight up at ${u} m s⁻¹ from a point ${h} m above the ground. Find its greatest height above the ground, the time until it lands, and its speed as it lands.`,
      a: `$${f3(up + h)}$ m, $${f3(T)}$ s and $${f3(v)}$ m s⁻¹`,
      steps: [m(`0=${u}^2-19.6s\\;\\Rightarrow\\;s=${f4(up)}`, 'Up is positive, so $a=-9.8$. At the highest point $v=0$.'),
        m(`${f4(up)}+${h}=${f3(up + h)}\\text{ m}`, 'Add the height of the starting point.'),
        m(`-${h}=${u}t-4.9t^2`, 'It lands below the start, so the displacement is negative.'),
        m(`t=\\frac{${u}+\\sqrt{${u}^2+4(4.9)(${h})}}{9.8}=${f3(T)}\\text{ s}`, 'Use the quadratic formula. The other root is negative, before the throw.'),
        m(`v^2=${u}^2+2(-9.8)(-${h})=${ex(u * u + 19.6 * h)}\\;\\Rightarrow\\;\\text{speed}=${f3(v)}\\text{ m s}^{-1}`, 'Use $v^2=u^2+2as$ for the whole flight.')] };
  } },
{ id: 'kinematics-above', section: 'gravity', name: 'Find how long an object is above a height', level: 3,
  make(r) {
    const u = r.int(10, 30), h = r.int(2, Math.floor(u * u / 19.6) - 1), d = u * u - 19.6 * h, T = 2 * Math.sqrt(d) / G; if (d < 4) return redo('kinematics-above', r); need(T < 2 * u / G);
    return { q: `A stone is projected straight up from the ground at ${u} m s⁻¹. For how long is it more than ${h} m above the ground?`, a: `$${f3(T)}$ s`,
      steps: [m(`${h}=${u}t-4.9t^2`, 'Find when it is exactly at that height. Up is positive.'),
        m(`4.9t^2-${u}t+${h}=0`, 'Bring every term to one side.'),
        m(`t=\\frac{${u}\\pm\\sqrt{${ex(d)}}}{9.8}`, 'One time is on the way up and the other on the way down.'),
        m(`\\frac{2\\sqrt{${ex(d)}}}{9.8}=${f3(T)}\\text{ s}`, `Subtract the two times. The ${u} cancels.`)] };
  } },
{ id: 'kinematics-release', section: 'stages', name: 'Follow an object after it is released', level: 3,
  make(r) {
    const a = r.pick([0.8, 1, 1.2, 1.5, 2, 2.5]), T = r.int(3, 8), v = a * T, h = a * T * T / 2, x = (v + Math.sqrt(v * v + 19.6 * h)) / G; need(near(v * x - 4.9 * x * x, -h) && x > Math.sqrt(h / 4.9));
    return { q: `A crane lifts a crate from rest on the ground with acceleration ${a} m s⁻². After ${T} s the cable breaks. Ignoring air resistance, find how long the crate then takes to hit the ground.`, a: `$${f3(x)}$ s`,
      steps: [m(`v=${a}\\times${T}=${ex(v)}`, 'Velocity when the cable breaks. The crate keeps this upward velocity at that instant.'),
        m(`s=\\tfrac12(${a})(${T})^2=${ex(h)}`, 'Its height at that instant.'),
        m(`-${ex(h)}=${ex(v)}t-4.9t^2`, 'New stage. Now $a=-9.8$, and it ends below where this stage starts.'),
        m(`t=\\frac{${ex(v)}+\\sqrt{${ex(v)}^2+4(4.9)(${ex(h)})}}{9.8}=${f3(x)}\\text{ s}`, 'Rearrange to $4.9t^2-vt-h=0$ and take the positive root.')] };
  } },
{ id: 'kinematics-catch', section: 'stages', name: 'Find when one object catches another', level: 3,
  make(r) {
    const a = r.pick([1.5, 2, 2.5, 3]), t1 = r.pick([4, 6, 8, 10]), V = a * t1, w = r.int(Math.ceil(V / 2) + 1, V - 2), d = V * t1 / 2; if (w < 2 || w >= V || w * t1 <= d) return redo('kinematics-catch', r);
    const T = (V * t1 - d) / (V - w), tg = w / a, gap = w * tg - a * tg * tg / 2; if (T > 80) return redo('kinematics-catch', r); need(near(w * T, d + V * (T - t1)) && T > t1);
    return { q: `At $t=0$ a bus passes a stationary car. The bus keeps a constant ${w} m s⁻¹. The car sets off at once with acceleration ${a} m s⁻² until it reaches ${ex(V)} m s⁻¹, then keeps that speed. Find when the car catches the bus, and the greatest distance between them before that.`,
      a: `$t=${f3(T)}$ s, and $${f3(gap)}$ m`,
      steps: [m(`${ex(V)}\\div${a}=${t1}\\text{ s},\\quad\\tfrac12\\times${t1}\\times${ex(V)}=${ex(d)}\\text{ m}`, 'The time and distance for the car to reach top speed.'),
        m(`t=${t1}:\\ \\text{bus }${ex(w * t1)}\\text{ m}>${ex(d)}\\text{ m}`, 'The bus is still ahead, so the car catches it at top speed.'),
        m(`${w}t=${ex(d)}+${ex(V)}(t-${t1})`, 'Equal distances from the same point.'),
        m(`${ex(V - w)}t=${ex(V * t1 - d)}\\;\\Rightarrow\\;t=${f3(T)}`, 'Multiply out and collect the $t$ terms.'),
        m(`${a}t=${w}\\;\\Rightarrow\\;t=${f4(tg)}`, 'The gap is greatest when the speeds are equal.'),
        m(`${w}t-\\tfrac12(${a})t^2=${f3(gap)}\\text{ m}`, 'Put in that time, unrounded.')] };
  } },
{ id: 'kinematics-differentiate', section: 'calculus', name: 'Find when the acceleration has a given value', level: 1,
  make(r) {
    const p = r.int(1, 5), q = r.nz(-9, 9), c = r.int(1, 12), T = r.int(1, 6), a = 2 * p * T + q, v = p * T * T + q * T + c; if (!a) return redo('kinematics-differentiate', r); need(near((p * (T + 1e-4) ** 2 + q * (T + 1e-4) - p * T * T - q * T) / 1e-4 / 100, (a + p * 1e-4) / 100));
    return { q: `A particle has velocity $v=${poly([[p, 't^2'], [q, 't'], [c, '']])}$ m s⁻¹. Find its velocity at the moment when its acceleration is $${a}$ m s⁻².`, a: `$${v}$ m s⁻¹`,
      steps: [m(`a=\\frac{\\mathrm dv}{\\mathrm dt}=${poly([[2 * p, 't'], [q, '']])}`, 'Acceleration is the derivative of velocity.'),
        m(`${poly([[2 * p, 't'], [q, '']])}=${a}\\;\\Rightarrow\\;t=${T}`, 'Solve for the time.'),
        m(`v=${poly([[p * T * T, ''], [q * T, ''], [c, '']])}=${v}\\text{ m s}^{-1}`, `Put $t=${T}$ into $v$.`)] };
  } },
{ id: 'kinematics-integrate', section: 'calculus', name: 'Go from acceleration to position', level: 2,
  make(r) {
    const p = r.int(1, 4), q = r.nz(-5, 5), u = r.nz(-8, 8), x0 = r.nz(-6, 9), T = r.int(2, 5), x = p * T ** 3 + q * T * T + u * T + x0;
    return { q: `A particle moves on a line through $O$ with acceleration $a=${poly([[6 * p, 't'], [2 * q, '']])}$ m s⁻². When $t=0$ its velocity is $${u}$ m s⁻¹ and its position is $x=${x0}$ m. Find its position when $t=${T}$.`, a: `$x=${x}$ m`,
      steps: [m(`v=${poly([[3 * p, 't^2'], [2 * q, 't']])}+c,\\quad c=${u}`, 'Integrate, then use the velocity at $t=0$.'),
        m(`x=${poly([[p, 't^3'], [q, 't^2'], [u, 't']])}+k,\\quad k=${x0}`, 'Integrate again, then use the position at $t=0$.'),
        m(`x=${poly([[p * T ** 3, ''], [q * T * T, ''], [u * T, ''], [x0, '']])}=${x}`, `Put in $t=${T}$.`)] };
  } },
{ id: 'kinematics-constants', section: 'calculus', name: 'Find two constants in a velocity', level: 2,
  make(r) {
    const a = r.nz(-4, 4) / 10, b = r.nz(-12, 12) / 10, c = r.int(5, 15), p = r.int(2, 5), q = r.int(6, 10), acc = 2 * a * p + b, v = a * q * q + b * q + c; if (acc > -0.05 || v < 0 || q === 2 * p || a * p * p + b * p + c <= 0) return redo('kinematics-constants', r);
    need(near((v - c - q * acc) / (q * q - 2 * p * q), a));
    return { q: `The velocity of a car is $v=pt^2+qt+${c}$ m s⁻¹, where $p$ and $q$ are constants. When $t=${p}$ it is moving forwards and decelerating at ${ex(-acc)} m s⁻². When $t=${q}$ its velocity is ${ex(v)} m s⁻¹. Find $p$ and $q$.`, a: `$p=${ex(a)}$ and $q=${ex(b)}$`,
      steps: [m(`\\frac{\\mathrm dv}{\\mathrm dt}=2pt+q`, 'The first fact is about acceleration, so differentiate.'),
        m(`${2 * p}p+q=${ex(acc)}`, `Put $t=${p}$. Decelerating means the acceleration is negative.`),
        m(`${q * q}p+${q}q=${ex(v)}-${c}=${ex(v - c)}`, `The second fact is about velocity. Put $t=${q}$ into $v$.`),
        m(`${q * q}p+${q}(${ex(acc)}-${2 * p}p)=${ex(v - c)}`, 'Substitute $q$ from the first equation.'),
        m(`${q * q - 2 * p * q}p=${ex(v - c - q * acc)}`, 'Multiply out and collect the $p$ terms.'),
        m(`p=${ex(a)},\\quad q=${ex(b)}`, 'Divide, then put $p$ back.')] };
  } },
{ id: 'kinematics-k-distance', section: 'calculus', name: 'Find a constant from a distance', level: 3,
  make(r) {
    const T = r.pick([2, 3, 4, 5]), n = r.int(1, 7), d = r.pick([2, 4, 5, 8]), b = r.int(1, 6), k = n / d, D = k * T ** 3 + b * T * T, acc = 6 * k * T + 2 * b; if (gcd(n, d) > 1) return redo('kinematics-k-distance', r);
    return { q: `A particle moves forwards with velocity $v=3kt^2+${2 * b}t$ m s⁻¹, where $k$ is a constant. It travels ${ex(D)} m in the first ${T} s. Find its acceleration when $t=${T}$.`, a: `$${ex(acc)}$ m s⁻²`,
      steps: [m(`\\int_0^{${T}}(3kt^2+${2 * b}t)\\,\\mathrm dt=\\left[kt^3+${co(b, 't^2')}\\right]_0^{${T}}=${T ** 3}k+${b * T * T}`, 'The distance is the integral of the velocity.'),
        m(`${T ** 3}k+${b * T * T}=${ex(D)}\\;\\Rightarrow\\;k=${ex(k)}`, 'Set it equal to the distance and solve.'),
        m(`a=6kt+${2 * b}`, 'Differentiate the velocity.'),
        m(`a=6(${ex(k)})(${T})+${2 * b}=${ex(acc)}\\text{ m s}^{-2}`, `Put in $k$ and $t=${T}$.`)] };
  } },
{ id: 'kinematics-total', section: 'turning', name: 'Find a total distance when the particle turns', level: 3,
  make(r) {
    const p = r.int(1, 3), q = r.int(p + 1, p + 4), T = r.int(p + 1, q + 2), k = (p + q) % 2 ? 6 : 3; if (T > 7) return redo('kinematics-total', r);
    const F = x => k * x ** 3 / 3 - k * (p + q) * x * x / 2 + k * p * q * x, cut = [0, p].concat(T > q ? [q] : []).concat([T]), pts = cut.map(F), parts = pts.slice(1).map((x, i) => x - pts[i]), D = parts.reduce((s, x) => s + Math.abs(x), 0);
    need(D > Math.abs(F(T)) && parts.every((x, i) => i % 2 ? x < 0 : x > 0));
    const P = poly([[k / 3, 't^3'], [-k * (p + q) / 2, 't^2'], [k * p * q, 't']]);
    return { q: `A particle has velocity $v=${poly([[k, 't^2'], [-k * (p + q), 't'], [k * p * q, '']])}$ m s⁻¹. Find the total distance it travels from $t=0$ to $t=${T}$.`, a: `$${ex(D)}$ m`,
      steps: [m(`v=${k}(t-${p})(t-${q})=0\\;\\Rightarrow\\;t=${p}\\text{ or }${q}`, T > q ? 'It turns at both times, and both are inside the interval.' : `Only $t=${p}$ is inside the interval, so it turns once.`),
        m(`\\int v\\,\\mathrm dt=${P}`, 'Integrate once, then use it for each part.')].concat(parts.map((x, i) => m(`\\left[${P}\\right]_{${cut[i]}}^{${cut[i + 1]}}=${ex(x)}`, x < 0 ? 'Negative, because it is moving backwards.' : 'Positive, because it is moving forwards.')),
        [m(`${parts.map(x => ex(Math.abs(x))).join('+')}=${ex(D)}\\text{ m}`, 'Distance counts every part as positive.')]) };
  } },
{ id: 'kinematics-pieces', section: 'pieces', name: 'Find a constant when velocity is given in pieces', level: 3,
  make(r) {
    const c = r.int(1, 3), T = r.int(c + 1, 6), E = T + r.int(1, 5), k = r.pick([0.5, 1.5, 2, 2.5, 3]), J = T - c, A = c * c / 2, B = J * J / 2, n = J * T * T, I = n * (1 / T - 1 / E), D = k * (A + B + I); if (!near(I, Number(I.toFixed(2)))) return redo('kinematics-pieces', r);
    need(near(n / (T * T), J) && D > 0);
    return { q: `A particle has velocity $v=k(t-${c})$ for $0\\le t\\le${T}$ and $v=\\dfrac{${co(n, 'k')}}{t^2}$ for $${T}\\le t\\le${E}$, where $k$ is a positive constant. The total distance it travels is ${ex(D)} m. Find $k$.`, a: `$k=${ex(k)}$`,
      steps: [t(`$v=0$ at $t=${c}$, and $v$ is negative before that.`, 'The particle moves backwards first, so split the time there.'),
        m(`\\tfrac12\\times${c}\\times ${co(c, 'k')}=${co(A, 'k')}`, 'The triangle below the axis, counted as positive for distance.'),
        m(`\\tfrac12\\times${J}\\times ${co(J, 'k')}=${co(B, 'k')}`, `The triangle above the axis, up to $t=${T}$.`),
        m(`\\int_{${T}}^{${E}}${co(n, 'k')}t^{-2}\\,\\mathrm dt=\\left[-\\frac{${co(n, 'k')}}{t}\\right]_{${T}}^{${E}}=${co(I, 'k')}`, 'Raise the power by 1 to get $-1$, then divide by $-1$.'),
        m(`${co(A + B + I, 'k')}=${ex(D)}\\;\\Rightarrow\\;k=${ex(k)}`, 'Add the three parts and set them equal to the total distance.')] };
  } },
];
