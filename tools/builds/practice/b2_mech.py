from common import *
import sympy as sp

Q = []
T = 'scarce-template'
t = sp.symbols('t', real=True)
g = 9.8

# ---------------------------------------------------------------- two-bodies-meet-overtake
assert sp.solve(6 * t - sp.Rational(2, 5) * t ** 2, t) == [0, 15] and 6 * 15 == 90
r = sorted(sp.solve(t ** 2 - 18 * t + 27, t)); r = [float(v) for v in r]
close(r[0], 9 - 54 ** .5); assert sf(r[1]) == '16.3' and sf(r[1] ** 2) == '267' and r[0] < 3
assert sp.expand(t ** 2 - sp.Rational(3, 2) * (t - 3) ** 2 + sp.Rational(1, 2) * (t ** 2 - 18 * t + 27)) == 0
tm = (-32 + 2944 ** .5) / 2
assert sf(tm) == '11.1' and sf(0.25 * tm ** 2) == '31.0' and sf(0.5 * tm) == '5.56'
assert sp.solve(8 * t - (20 * t - sp.Rational(1, 4) * t ** 2), t) == [0, 48]
assert 20 / 0.5 == 40 and 20 ** 2 / (2 * 0.5) == 400 and 400 / 8 == 50 and (20 - 8) / 0.5 == 24

Q.append(q('two-bodies-meet-overtake', 'graded', 1, 'P2',
  "Cyclist A passes a point O, moving at a constant speed of 6 m s⁻¹. At the same instant cyclist B starts from rest at O and moves in the same direction as A with constant acceleration 0.8 m s⁻². The cyclists are modelled as particles.",
  [part('(a)', "Find the time at which B catches up with A.", "15 s", [
      ('M1', "Displacements 6t and 0.4t² equated", "Both expressions needed; s = ut + ½at² for B", "A: s = 6t (constant velocity). B: s = 0 × t + ½(0.8)t² = 0.4t². Same position: 6t = 0.4t²"),
      ('A1', "t = 15 (t = 0 rejected as the start)", "t = 0 must not be given as the answer", "0.4t² − 6t = 0 ⇒ t(0.4t − 6) = 0 ⇒ t = 0 (start) or t = 15 s")]),
   part('(b)', "Find the distance from O at which this happens.", "90 m", [
      ('A1', "90 m", "FT their t", "s = 6 × 15 = 90 m")]),
   part('(c)', "Find the time at which the two cyclists have the same speed.", "7.5 s", [
      ('B1', "t = 7.5", "", "B's speed is 0.8t; 0.8t = 6 ⇒ t = 7.5 s")])],
  "ER p2-nov2020 11(a) ('poor'): 'the time offset… was not understood, leading to t = 0 as a meeting time'; ER p2-jun2025 10(a) 'same velocity' was well done, so (c) is the easy anchor.", T))

Q.append(q('two-bodies-meet-overtake', 'graded', 2, 'P2',
  "Car P starts from rest at a point O and moves along a straight road with constant acceleration 2 m s⁻². Three seconds later car Q starts from rest at O and follows P along the road with constant acceleration 3 m s⁻². Time t seconds is measured from the instant P starts.",
  [part('(a)', "Show that Q catches up with P when t² − 18t + 27 = 0.", "P: t²; Q: 1.5(t − 3)²; equate and simplify", [
      ('M1', "P's displacement t²", "", "P: s = ½ × 2 × t² = t²"),
      ('M1', "Q's displacement with (t − 3): 1.5(t − 3)²", "Not 1.5t²: Q has only been moving for t − 3 seconds", "Q has been moving for (t − 3) s, so s = ½ × 3 × (t − 3)² = 1.5(t − 3)²"),
      ('A1', "Equate and simplify to t² − 18t + 27 = 0", "AG; an intermediate line must be seen", "t² = 1.5(t² − 6t + 9) ⇒ 0 = 0.5t² − 9t + 13.5 ⇒ t² − 18t + 27 = 0  AG")]),
   part('(b)', "Find the value of t when Q catches P, and the distance from O at this time.", "t ≈ 16.3 s, ≈ 267 m", [
      ('M1', "Solve the quadratic", "", "t = (18 ± √(324 − 108))/2 = 9 ± √54"),
      ('A1', "t = 16.3, with t = 1.65 rejected because Q has not started (t < 3)", "Rejection reason required", "t = 16.348… or 1.652…; 1.652 < 3 so Q has not yet started: reject. t ≈ 16.3 s"),
      ('A1', "Distance 267 m", "awrt 267", "s = t² = 16.348…² = 267.27… ≈ 267 m")])],
  "The delayed start is the key trap: template trap 'not modelling the delayed start'; ER p2-nov2020 11(a) ('poor').", T))

Q.append(q('two-bodies-meet-overtake', 'exam', 2, 'P2',
  "Two points A and B are 120 m apart on a straight path. A runner R starts from rest at A and runs towards B with constant acceleration 0.5 m s⁻². At the same instant a cyclist C passes B moving towards A at a constant speed of 8 m s⁻¹.",
  [part('(a)', "In this question you must show detailed reasoning. Find the time at which R and C meet.", "t ≈ 11.1 s", [
      ('M1', "R travels 0.25t², C travels 8t", "", "In time t, R travels ½(0.5)t² = 0.25t² from A and C travels 8t from B"),
      ('M1', "Sum of distances = 120", "Moving towards each other, so distances ADD to 120", "They meet when 0.25t² + 8t = 120"),
      ('M1', "Solve the quadratic t² + 32t − 480 = 0 with working", "DR: formula or completing the square must be seen", "t² + 32t − 480 = 0 ⇒ t = (−32 ± √(1024 + 1920))/2 = (−32 ± √2944)/2"),
      ('A1', "t = 11.1 s (negative root rejected)", "awrt 11.1", "t = (−32 + 54.259…)/2 = 11.129… ≈ 11.1 s; the negative root is before the start")]),
   part('(b)', "Find the distance from A of the meeting point.", "≈ 31.0 m", [
      ('A1', "31.0 m", "awrt 31.0", "0.25 × 11.129…² = 30.97… ≈ 31.0 m")]),
   part('(c)', "Find the speed of R when they meet.", "≈ 5.56 m s⁻¹", [
      ('B1', "5.56 m s⁻¹", "awrt 5.56", "v = 0 + 0.5 × 11.129… = 5.56 m s⁻¹")])],
  "Equation set-up is the scored skill: ER p2-jun2025 10(b) ('poor'): 'setting up the equation was a challenge'. DR solution of the quadratic: ER p2-jun2024 11(b) 'most did not show factorisation and solution'.", T))

Q.append(q('two-bodies-meet-overtake', 'exam', 3, 'P2',
  "A lorry L passes a point X travelling at 20 m s⁻¹. It immediately decelerates uniformly at 0.5 m s⁻² until it comes to rest, and then remains at rest. At the instant L passes X, a car C also passes X, travelling in the same direction at a constant speed of 8 m s⁻¹.",
  [part('(a)', "Find the time after passing X at which L and C have the same speed.", "24 s", [
      ('M1', "20 − 0.5t = 8", "", "L's velocity: v = 20 − 0.5t. Set equal to 8"),
      ('A1', "t = 24", "", "0.5t = 12 ⇒ t = 24 s")]),
   part('(b)', "A student writes 8t = 20t − 0.25t² to find when C overtakes L. Solve this equation and explain why the student's answer is wrong.", "Gives t = 48, but L stops at t = 40, so the formula for L is not valid at t = 48.", [
      ('M1', "Solve to get t = 48", "", "0.25t² − 12t = 0 ⇒ t = 0 or t = 48"),
      ('A1', "L stops at t = 40", "", "L stops when 20 − 0.5t = 0, i.e. at t = 40"),
      ('E1', "So the expression 20t − 0.25t² is not valid at t = 48 (L does not reverse)", "Must link the stopping time to the invalid formula", "After t = 40 L is at rest, but 20t − 0.25t² would have L moving backwards. So the student's equation is invalid at t = 48")]),
   part('(c)', "Find the time at which C overtakes L.", "50 s", [
      ('M1', "L's stopping distance 400 m", "v² = u² + 2as", "L stops after s = 20²/(2 × 0.5) = 400 m from X"),
      ('M1', "8t = 400", "", "C reaches L's resting position when 8t = 400"),
      ('A1', "t = 50 s", "", "t = 50 s (after t = 40, so L is indeed at rest)")])],
  "Exactly the error ER p2-jun2025 10(b) reports ('ignoring P's change of motion'); template poor-rate 0.71.", T))

# ---------------------------------------------------------------- kinematics-total-distance
v1 = t ** 2 - 4 * t + 3
assert sp.solve(v1, t) == [1, 3]
d1 = sp.integrate(v1, (t, 0, 1)); d2 = sp.integrate(v1, (t, 1, 3))
assert d1 == sp.Rational(4, 3) and d2 == -sp.Rational(4, 3) and sp.integrate(v1, (t, 0, 3)) == 0
v2 = 6 * t - t ** 2
assert sp.solve(v2, t) == [0, 6]
D2 = sp.integrate(v2, (t, 0, 6)) - sp.integrate(v2, (t, 6, 8))
assert D2 == sp.Rational(152, 3) and sf(float(D2)) == '50.7'
v3 = sp.integrate(6 * t - 12, t) + 9
assert sp.expand(v3 - (3 * t ** 2 - 12 * t + 9)) == 0 and sp.solve(v3, t) == [1, 3]
x3 = sp.integrate(v3, t)
assert [x3.subs(t, s) for s in (1, 3, 4)] == [4, 0, 4]
v4 = t ** 3 - 9 * t
X4 = sp.integrate(v4, (t, 0, 4)); a_ = sp.integrate(v4, (t, 0, 3)); b_ = sp.integrate(v4, (t, 3, 4))
assert X4 == -8 and a_ == sp.Rational(-81, 4) and b_ == sp.Rational(49, 4) and -a_ + b_ == sp.Rational(65, 2)

Q.append(q('kinematics-total-distance', 'graded', 1, 'P2',
  "A particle moves in a straight line. At time t seconds its velocity is v m s⁻¹, where v = t² − 4t + 3, for 0 ≤ t ≤ 3.",
  [part('(a)', "Find the times when the particle is instantaneously at rest.", "t = 1 and t = 3", [
      ('M1', "v = 0 solved", "", "t² − 4t + 3 = 0 ⇒ (t − 1)(t − 3) = 0"),
      ('A1', "t = 1, t = 3", "", "t = 1 and t = 3")]),
   part('(b)', "Find the total distance travelled between t = 0 and t = 3.", "8/3 m", [
      ('M1', "Split the integral at t = 1", "A single integral from 0 to 3 gives 0 (displacement) and scores M0", "v changes sign at t = 1 (positive before, negative after), so split: ∫₀¹ v dt and ∫₁³ v dt"),
      ('A1', "∫₀¹ = 4/3", "", "[t³/3 − 2t² + 3t]₀¹ = 1/3 − 2 + 3 = 4/3"),
      ('A1', "∫₁³ = −4/3 and total 8/3", "Total from magnitudes", "[t³/3 − 2t² + 3t]₁³ = 0 − 4/3 = −4/3. Distance = 4/3 + 4/3 = 8/3 m")]),
   part('(c)', "State the displacement of the particle at t = 3 from its position at t = 0, and explain the difference between this and your answer to (b).", "0: it returns to its start; distance counts both legs.", [
      ('E1', "Displacement 0 (back at start); distance adds the lengths of both journeys regardless of direction", "", "∫₀³ v dt = 4/3 − 4/3 = 0: the particle ends where it started. Distance counts the 4/3 m out and the 4/3 m back")])],
  "ER p2-nov2020 10(c) ('poor'): 'most integrated from 0 to 4 without accounting for the change of direction'; repeated in ER p2-jun2023 10(c).", T))

Q.append(q('kinematics-total-distance', 'graded', 2, 'P2',
  "A particle P moves in a straight line. Its velocity at time t seconds is v m s⁻¹, where v = 6t − t².",
  [part('(a)', "Find the total distance travelled by P between t = 0 and t = 8.", "152/3 ≈ 50.7 m", [
      ('M1', "v = 0 at t = 6 found", "", "6t − t² = t(6 − t) = 0 ⇒ t = 0 or 6, so P changes direction at t = 6"),
      ('M1', "Integrate: 3t² − t³/3", "", "∫(6t − t²) dt = 3t² − t³/3"),
      ('M1', "Split at t = 6 and add magnitudes", "", "Distance = |∫₀⁶ v dt| + |∫₆⁸ v dt|"),
      ('A1', "∫₀⁶ = 36 and ∫₆⁸ = −44/3", "", "∫₀⁶ = 108 − 72 = 36; ∫₆⁸ = (192 − 512/3) − 36 = −44/3"),
      ('A1', "152/3 ≈ 50.7 m", "awrt 50.7", "Distance = 36 + 44/3 = 152/3 = 50.7 m")])],
  "ER p2-jun2022 11(c): 'common errors were integrating from 0 to 6 directly or wrong combinations of limits'.", T))

Q.append(q('kinematics-total-distance', 'exam', 2, 'P2',
  "A particle P moves along a straight line through a fixed point O. At time t seconds, t ≥ 0, its acceleration is (6t − 12) m s⁻². When t = 0, P is at O with velocity 9 m s⁻¹.",
  [part('(a)', "Show that the velocity of P at time t is (3t² − 12t + 9) m s⁻¹.", "Integrate and use v = 9 at t = 0", [
      ('M1', "Integrate a", "", "v = ∫(6t − 12) dt = 3t² − 12t + c"),
      ('A1', "c = 9 from v(0) = 9", "AG", "t = 0, v = 9 ⇒ c = 9, so v = 3t² − 12t + 9  AG")]),
   part('(b)', "Find the times at which P is instantaneously at rest.", "t = 1 and t = 3", [
      ('B1', "t = 1, 3", "", "3(t² − 4t + 3) = 3(t − 1)(t − 3) = 0 ⇒ t = 1, 3")]),
   part('(c)', "Find the total distance travelled by P in the first 4 seconds.", "12 m", [
      ('M1', "x = t³ − 6t² + 9t", "", "x = ∫v dt = t³ − 6t² + 9t (x = 0 at t = 0)"),
      ('M1', "Split at t = 1 and t = 3", "", "P changes direction at t = 1 and t = 3: consider [0, 1], [1, 3], [3, 4]"),
      ('A1', "x(1) = 4, x(3) = 0, x(4) = 4", "", "x(1) = 4, x(3) = 0, x(4) = 64 − 96 + 36 = 4"),
      ('A1', "Distance 12 m", "", "Distance = 4 + |0 − 4| + |4 − 0| = 4 + 4 + 4 = 12 m")])],
  "Two direction changes. ER p2-jun2023 10(c): 'using limits 0 to 3 without splitting scored nothing, repeating a 2022 error'.", T))

Q.append(q('kinematics-total-distance', 'exam', 3, 'P2',
  "A particle moves in a straight line from a point O. At time t seconds its velocity is v m s⁻¹, where v = t³ − 9t, for 0 ≤ t ≤ 4.",
  [part('(a)', "Find the displacement of the particle from O when t = 4.", "−8 m (8 m on the negative side of O)", [
      ('M1', "∫₀⁴ (t³ − 9t) dt", "", "s = [t⁴/4 − 4.5t²]₀⁴"),
      ('A1', "−8", "", "= 64 − 72 = −8 m")]),
   part('(b)', "Find the total distance travelled in the 4 seconds.", "32.5 m", [
      ('M1', "v = 0 at t = 3, split there", "", "v = t(t² − 9) = 0 ⇒ t = 0 or t = 3 (t ≥ 0); v < 0 for 0 < t < 3 and v > 0 for 3 < t ≤ 4"),
      ('A1', "∫₀³ = −20.25", "", "[t⁴/4 − 4.5t²]₀³ = 20.25 − 40.5 = −20.25"),
      ('A1', "∫₃⁴ = 12.25", "", "(−8) − (−20.25) = 12.25"),
      ('A1', "32.5 m", "", "Distance = 20.25 + 12.25 = 32.5 m")]),
   part('(c)', "State the greatest distance of the particle from O during the motion.", "20.25 m (at t = 3)", [
      ('B1', "20.25 m", "", "The particle moves in the negative direction until t = 3, reaching 20.25 m from O, then comes back to 8 m from O. Greatest distance 20.25 m")])],
  "Displacement vs distance vs greatest distance. Template has only 3 old-spec items; ER p2-jun2022 11(c) and p2-jun2023 10(c) show the splitting error persists.", T))

# ---------------------------------------------------------------- string-breaks-then-suvat
h1 = 3.5 ** 2 / (2 * g)
tb = (3.5 + (3.5 ** 2 + 2 * g * 4) ** .5) / g
vb = (3.5 ** 2 + 2 * g * 4) ** .5
assert sf(h1 + 4, 4) == '4.625' and sf(tb) == '1.33' and sf(vb) == '9.52'
aA = 2 * g / 5
close(aA, 3.92); close(aA * 1.5, 5.88); close(aA * 1.5 + g * 0.5, 10.78)
a3 = 2 * g / 10; T3 = 4 * (g + a3); v3_ = (2 * a3 * 2.5) ** .5
close(a3, 1.96); close(T3, 47.04); assert sf(v3_) == '3.13'; close(v3_ ** 2 / (2 * g), 0.5)
close((2400 - 400) / 1600, 1.25); close(400 * 1.25 + 100, 600); close(15 ** 2 / (2 * 0.25), 450)
close(2100 / 1200, 1.75); close((15 * 10 + 0.875 * 100) - (15 * 10 - 0.125 * 100), 100)
assert 15 / 0.25 == 60  # trailer still moving at 10 s

Q.append(q('string-breaks-then-suvat', 'graded', 1, 'P2',
  "A small parcel is being lifted vertically by a light string. When the parcel is 4 m above the ground and moving upwards at 3.5 m s⁻¹, the string breaks. Air resistance may be ignored and g = 9.8 m s⁻².",
  [part('(a)', "Find the greatest height of the parcel above the ground.", "4.625 m", [
      ('M1', "0 = 3.5² − 2(9.8)s with u = 3.5 (not 0)", "After the break only gravity acts: a = −9.8 (upwards positive)", "After the break the only force is the weight, so a = −9.8. At the top v = 0: 0 = 3.5² + 2(−9.8)s"),
      ('A1', "s = 0.625, height 4.625 m", "Accept 4.63", "s = 12.25/19.6 = 0.625 m, so greatest height = 4 + 0.625 = 4.625 m")]),
   part('(b)', "Find the time from the string breaking until the parcel hits the ground.", "≈ 1.33 s", [
      ('M1', "−4 = 3.5t − 4.9t² (displacement −4 with u = +3.5)", "Sign convention must be consistent", "Taking upwards as positive, the parcel ends 4 m BELOW the break point: s = −4: −4 = 3.5t − 4.9t²"),
      ('A1', "t = 1.33 s", "awrt 1.33", "4.9t² − 3.5t − 4 = 0 ⇒ t = (3.5 + √(12.25 + 78.4))/9.8 = 1.3287… ≈ 1.33 s")]),
   part('(c)', "Find the speed of the parcel as it hits the ground.", "≈ 9.52 m s⁻¹", [
      ('B1', "9.52", "awrt 9.52", "v² = 3.5² + 2(−9.8)(−4) = 90.65 ⇒ speed = 9.52 m s⁻¹")])],
  "ER p2-jun2019 11(c),(d) ('poor'): 'signs… mishandled, wrong s or u values used'; 'spoiled by using u = 0'.", T))

Q.append(q('string-breaks-then-suvat', 'graded', 2, 'P2',
  "A particle A of mass 3 kg lies on a smooth horizontal table. It is attached to a light inextensible string which passes over a smooth pulley at the edge of the table and carries a particle B of mass 2 kg hanging freely, high above the floor. The system is released from rest. After 1.5 s the string breaks. A has not reached the pulley.",
  [part('(a)', "Find the acceleration of the system before the string breaks.", "3.92 m s⁻²", [
      ('M1', "N2L for each particle (or the whole system): T = 3a and 2g − T = 2a", "", "A: T = 3a. B: 2g − T = 2a"),
      ('A1', "a = 3.92", "", "Adding: 2g = 5a ⇒ a = 19.6/5 = 3.92 m s⁻²")]),
   part('(b)', "Find the speed of the particles when the string breaks.", "5.88 m s⁻¹", [
      ('B1', "5.88", "", "v = 0 + 3.92 × 1.5 = 5.88 m s⁻¹")]),
   part('(c)', "Explain why A moves with constant speed after the string breaks.", "No horizontal force acts on A (smooth table, string slack), so its acceleration is zero.", [
      ('E1', "No resultant horizontal force on A (table smooth, no tension)", "Must mention both no tension and no friction", "After the break there is no tension, and the table is smooth so there is no friction: the resultant horizontal force on A is zero, so by Newton's first law its speed stays 5.88 m s⁻¹")]),
   part('(d)', "Find the speed of B 0.5 s after the string breaks.", "10.78 m s⁻¹", [
      ('M1', "B now has acceleration g (not 3.92) with u = 5.88", "Using the old acceleration 3.92 is M0", "B now falls freely: a = 9.8, u = 5.88"),
      ('A1', "10.78", "Accept 10.8", "v = 5.88 + 9.8 × 0.5 = 10.78 m s⁻¹")])],
  "ER p2-jun2025 11(b) ('poor'): 'few applied N2L after the string broke, using previous acceleration, g or 0'.", T))

Q.append(q('string-breaks-then-suvat', 'exam', 2, 'P2',
  "Particles P, of mass 4 kg, and Q, of mass 6 kg, are attached to the ends of a light inextensible string which passes over a smooth fixed pulley. The particles hang with the string taut and the parts of the string not in contact with the pulley vertical. Q is 2.5 m above the floor and P is well below the pulley. The system is released from rest.",
  [part('(a)', "Find the acceleration of the particles and the tension in the string.", "a = 1.96 m s⁻², T = 47.04 N", [
      ('M1', "N2L for Q: 6g − T = 6a", "", "Q (down): 6g − T = 6a"),
      ('M1', "N2L for P: T − 4g = 4a", "", "P (up): T − 4g = 4a"),
      ('A1', "a = 1.96", "", "Adding: 2g = 10a ⇒ a = 1.96 m s⁻²"),
      ('A1', "T = 47.04 N", "Accept 47.0", "T = 4(9.8 + 1.96) = 47.04 N")]),
   part('(b)', "Find the speed of Q when it hits the floor.", "≈ 3.13 m s⁻¹", [
      ('B1', "√9.8 = 3.13", "awrt 3.13", "v² = 0 + 2(1.96)(2.5) = 9.8 ⇒ v = 3.130… m s⁻¹")]),
   part('(c)', "Q does not rebound. Find the greatest height reached by P above its starting point.", "3.0 m", [
      ('M1', "After Q lands, string slack: P moves under gravity only, a = −9.8, u = √9.8", "Using a = −1.96 is M0", "When Q lands the string goes slack, so P moves freely upwards with u = 3.130… and a = −9.8"),
      ('A1', "Further rise 0.5 m", "", "0 = 9.8 − 2(9.8)s ⇒ s = 0.5 m"),
      ('A1', "Total 3.0 m", "", "P had already risen 2.5 m (same as Q fell), so greatest height = 2.5 + 0.5 = 3.0 m")])],
  "ER p2-jun2018 10(ii): 'not recognising free motion under gravity afterwards'; ER p2-jun2022 12(c) ('poor'): 'many did not realise Q's acceleration changes when P hits the floor'.", T))

Q.append(q('string-breaks-then-suvat', 'exam', 3, 'P2',
  "A car of mass 1200 kg tows a trailer of mass 400 kg along a straight horizontal road by means of a light rigid tow-bar. The car's engine produces a constant driving force of 2400 N. Resistances to motion of 300 N on the car and 100 N on the trailer are modelled as constant.",
  [part('(a)', "Find the acceleration of the car and trailer and the tension in the tow-bar.", "a = 1.25 m s⁻², T = 600 N", [
      ('M1', "N2L for the whole system", "", "Whole system: 2400 − 300 − 100 = 1600a"),
      ('A1', "a = 1.25", "", "a = 2000/1600 = 1.25 m s⁻²"),
      ('M1', "N2L for the trailer", "", "Trailer: T − 100 = 400 × 1.25"),
      ('A1', "T = 600 N", "", "T = 600 N")]),
   part('(b)', "When the speed is 15 m s⁻¹ the tow-bar breaks. Find the distance the trailer travels after the break before it stops.", "450 m", [
      ('M1', "Trailer deceleration 100/400 = 0.25", "Must use the new force on the trailer alone", "After the break only the 100 N resistance acts on the trailer: a = −100/400 = −0.25 m s⁻²"),
      ('A1', "450 m", "", "0 = 15² − 2(0.25)s ⇒ s = 225/0.5 = 450 m")]),
   part('(c)', "Assuming the driving force on the car is unchanged, find the distance between the car and the trailer 10 s after the break.", "100 m", [
      ('M1', "Car's new acceleration (2400 − 300)/1200", "", "Car: 2400 − 300 = 1200a ⇒ a = 1.75 m s⁻²"),
      ('A1', "1.75", "", "a = 1.75 m s⁻²"),
      ('M1', "Both displacements over 10 s with u = 15 (trailer still moving: stops after 60 s)", "", "Car: 15(10) + ½(1.75)(100) = 237.5 m. Trailer: 15(10) − ½(0.25)(100) = 137.5 m (the trailer is still moving since it stops at t = 60 s)"),
      ('A1', "100 m", "", "Gap = 237.5 − 137.5 = 100 m (they were together at the break)")])],
  "New phase after a connection breaks. ER p2-jun2025 11(b) ('poor'); template avg difficulty 2.44 and poor-rate 0.67.", T))
