from h import *

ITEMS = []

# ---------------------------------------------------------------- F-suvat
ITEMS.append({
"id": "F-suvat",
"name": "Constant acceleration (suvat) equations",
"premises": [
  P("Motion in a straight line: choose a fixed origin and a positive direction. Displacement s (m) is position relative to the start, with sign; velocity v = ds/dt (m s⁻¹); acceleration a = dv/dt (m s⁻²).", D),
  P("Speed is the magnitude of velocity; distance travelled is the total path length (never negative).", D),
  P("Symbols: u = initial velocity (t = 0), v = velocity at time t, a = acceleration, s = displacement from the starting point at time t.", C),
  P("Model assumption: a is constant throughout the stage of motion being described.", C),
  P("Integration: ∫k dt = kt + c; ∫(u + at) dt = ut + ½at² + c.", R),
  P("Area under a velocity–time graph between two times equals the displacement in that time.", R)
],
"concrete_case": "A car moving at u = 8 m s⁻¹ accelerates at 1.5 m s⁻² for 6 s. Velocity rises by 1.5 every second: t = 0, 1, 2, …, 6 gives 8, 9.5, 11, 12.5, 14, 15.5, 17. So v = 8 + 1.5 × 6 = 17 m s⁻¹. The v–t graph is a straight line from (0, 8) to (6, 17); the area under it is a trapezium ½(8 + 17) × 6 = 75 m. Also ut + ½at² = 48 + 27 = 75 m, and v² = 64 + 2(1.5)(75) = 289, v = 17 ✓.",
"derivation": [
  "Step 1 (v = u + at): a = dv/dt is constant, so v = ∫a dt = at + c. At t = 0, v = u, so c = u: v = u + at. (Graphically: a straight line with gradient a and intercept u.)",
  "Step 2 (s = ut + ½at²): v = ds/dt, so s = ∫(u + at) dt = ut + ½at² + c. Measuring s from the start, s = 0 at t = 0, so c = 0.",
  "Step 3 (s = ½(u + v)t): area under the straight-line v–t graph is a trapezium with parallel sides u and v and width t. Or substitute at = v − u into Step 2: s = ut + ½(v − u)t = ½(u + v)t.",
  "Step 4 (v² = u² + 2as): eliminate t. From Step 1, t = (v − u)/a. Then s = ½(u + v)(v − u)/a = (v² − u²)/(2a), so v² = u² + 2as.",
  "Step 5 (s = vt − ½at²): eliminate u. u = v − at in Step 2: s = (v − at)t + ½at² = vt − ½at².",
  "Step 6 (choosing): each equation omits one of s, u, v, a, t. Identify the three you know and the one you want; use the equation that omits the fifth.",
  "Step 7 (signs): all of s, u, v, a are signed relative to the chosen positive direction. Vertical motion under gravity with 'up' positive has a = −9.8."
],
"statement": "With constant acceleration: v = u + at; s = ut + ½at²; s = ½(u + v)t; v² = u² + 2as; s = vt − ½at² (all given in the formulae booklet).",
"beyond_as": [
  "⚠ The equations are valid only while a is constant. When a depends on time (e.g. a = 4t − 9) you must use calculus (R-kinematics-calculus); OCR reports repeatedly note candidates using suvat for variable acceleration and scoring nothing.",
  "⚠ s is displacement, not distance: if the body reverses direction, s can be less than the distance travelled.",
  "⚠ Using a = g for falling objects assumes constant g and no air resistance (M-air-resistance)."
],
"history": "The mean speed theorem (distance under uniform acceleration = time × average of initial and final speeds, i.e. s = ½(u + v)t) was proved by the Merton College 'calculators' at Oxford in the 1330s, and Nicole Oresme gave a graphical proof (area of a trapezium) around 1350. Galileo (Two New Sciences, 1638) showed experimentally with inclined planes that falling bodies accelerate uniformly, with distances in successive equal times in the ratio 1 : 3 : 5 : 7.",
"uses": [
  "Single-stage constant acceleration: times, distances, speeds (template suvat-constant-acceleration).",
  "Direction changes with signed u and s (template suvat-constant-acceleration).",
  "After a string breaks or a particle hits the floor: new stage with new a (template string-breaks-then-suvat).",
  "Two bodies: equal velocities or meeting times (template two-bodies-meet-overtake).",
  "Times and accelerations on a v–t journey (template vt-graph-journey)."
],
"working": {
  "what_examiners_expect": [
    "List the known suvat values with signs (or state the positive direction).",
    "Quote the equation used, then substitute.",
    "For quadratics in t, solve and discard the negative root explicitly.",
    "Use the correct acceleration for each stage (not g for a particle on a taut string; not the old acceleration after a string breaks).",
    "Accuracy: 3 s.f. typically; better accuracy accepted."
  ],
  "mark_lines": [
    ml("Use s = ut + ½at²", "M1", "Equation choice with values.", 2, "specimen", "11(c)"),
    ml("0.002t² + 1.5t − 400 = 0", "A1", "Correct quadratic.", 2, "specimen", "11(c)"),
    ml("t = 209 s (negative root discarded)", "A1", "208 rejected; negative root must be clearly discarded.", 2, "specimen", "11(c)"),
    ml("18 = ½(u + 8) × 9", "M1", "s = ½(u + v)t.", 2, "jun2018", "11(a)(i)"),
    ml("u = −4, so initial speed 4 m s⁻¹", "A1", "Sign of u shown, speed as magnitude.", 2, "jun2018", "11(a)(i)"),
    ml("−2 = 3.5t − 4.9t²", "A1", "Whole motion in one equation, signs consistent.", 2, "jun2022", "10"),
    ml("v² = 4.2² + 2(1.96)(4)", "M1", "Their system acceleration, not g.", 2, "jun2024", "10(b)"),
    ml("v = 15 − 0.4t, equal to 10 at t = 12.5", "M1", "v = u + at for a decelerating body.", 2, "jun2025", "10(a)"),
    ml("12950 = 15t + 0.005t² and attempts to solve", "A1", "Consistent units.", 2, "nov2021", "11(a)")
  ],
  "accepted_alternatives": [
    "Splitting vertical motion into up and down stages, with a complete method (jun2022 Q10).",
    "v = u + at instead of v² = u² + 2as for the speed (specimen 11(c)).",
    "Discriminant of 10 = 4t − (2/3)t² negative to show a point is never reached (jun2018 11(ii)).",
    "Calculator solution of quadratics where DR is not required (specimen 11(c))."
  ],
  "refused": [
    "Using u = 4 instead of −4 (jun2018 11(b)(i) report).",
    "a = 9.8 for a particle still on a taut string (jun2024 10(b) report).",
    "Same acceleration in both stages after a particle hits the floor (jun2022 12(c) report).",
    "208 for 208.6… (specimen 11(c) reject)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A car moving at 8 m s⁻¹ accelerates uniformly at 1.5 m s⁻² for 6 s. Find (a) its final speed, (b) the distance travelled, and verify (b) with a different suvat equation.",
  "lines": [
    wl("u = 8, a = 1.5, t = 6; want v and s", "", "List the knowns with units understood (m, s)."),
    wl("v = u + at = 8 + 1.5 × 6 = 17 m s⁻¹", "M1", "Equation without s."),
    wl("v = 17 m s⁻¹", "A1", "Final speed."),
    wl("s = ut + ½at² = 8 × 6 + ½ × 1.5 × 36", "M1", "Equation without v (does not depend on part (a))."),
    wl("s = 48 + 27 = 75 m", "A1", "Distance (no change of direction, so distance = displacement)."),
    wl("Check: s = ½(u + v)t = ½(8 + 17)(6) = 75 m ✓", "", "Independent check.")
  ],
  "answer": "(a) 17 m s⁻¹; (b) 75 m"
},
"traps": [
  "Sign of u or s when the body moves against the positive direction.",
  "Using a = g for a particle attached to a string.",
  "Using suvat when a varies with time.",
  "Confusing v = 0 and u = 0 at the start of a new stage (jun2018 10(ii)).",
  "Forgetting to double a rise when the body goes up and comes back (jun2018 10(ii): 2h)."
],
"reasoning_checks": [
  rc("Why is s = ½(u + v)t only true for constant acceleration? Give a v–t graph where it fails.", "It is the area of a trapezium, which equals the area under the v–t graph only if the graph is a straight line. For v = t² from t = 0 to 3: ½(0 + 9)(3) = 13.5, but the true area ∫₀³ t² dt = 9."),
  rc("Derive v² = u² + 2as from v = u + at and s = ½(u + v)t.", "t = (v − u)/a. s = ½(u + v)(v − u)/a = (v² − u²)/(2a), so v² = u² + 2as."),
  rc("Galileo found that distances fallen from rest in successive seconds are in the ratio 1 : 3 : 5 : 7. Show this from s = ½at².", "Distances after 1, 2, 3, 4 s are ½a × 1, 4, 9, 16. Differences: ½a × 1, 3, 5, 7.")
],
"questions": 20
})

# ---------------------------------------------------------------- T-suvat-problems
ITEMS.append({
"id": "T-suvat-problems",
"name": "Constant-acceleration problems",
"premises": [
  P("The five suvat equations hold for each stage in which acceleration is constant (F-suvat).", R),
  P("A sign convention (positive direction) must be chosen and applied to s, u, v, a in every equation of that stage.", C),
  P("When the forces change (string breaks, particle hits the floor, engine switched off), the acceleration changes: a new stage begins, whose u is the previous stage's final v.", R),
  P("At the highest point of vertical motion the velocity is 0 (instantaneously at rest).", R),
  P("Two bodies 'meet' when their positions (displacements from a common origin) are equal at the same time.", D)
],
"concrete_case": "A stone is thrown upwards at 4.9 m s⁻¹ from 9.8 m above the ground. Up positive: a = −9.8. Time to the top: 0 = 4.9 − 9.8t, t = 0.5 s; rise 4.9²/(2 × 9.8) = 1.225 m, so maximum height 11.025 m. Whole motion: the ground is at s = −9.8: −9.8 = 4.9t − 4.9t², so t² − t − 2 = 0, (t − 2)(t + 1) = 0, t = 2 s. Velocity then: 4.9 − 19.6 = −14.7 m s⁻¹ (downwards). Check with v² = 4.9² + 2(−9.8)(−9.8) = 216.09, |v| = 14.7 ✓.",
"derivation": [
  "Step 1: draw a diagram with the origin and positive direction marked.",
  "Step 2: split the motion into stages of constant acceleration; for each stage find a (from N2L if forces are involved).",
  "Step 3: for each stage list s, u, v, a, t with signs; pick the equation that avoids the unknown you don't need.",
  "Step 4: carry the final velocity (and position) of one stage into the next stage as its initial values.",
  "Step 5: for whole-trip vertical motion, one equation with signed s covers up-and-down motion, because a = −g holds throughout.",
  "Step 6: for two bodies, write each displacement as a function of the same t (account for a delayed start, e.g. t − 1.5), equate, solve; check roots lie in the valid time range."
],
"statement": "Stages of constant a; consistent signs; carry v into the next stage; equate displacements to find meetings.",
"beyond_as": [
  "⚠ The model ignores air resistance and the body's size; real stones reach lower heights and land later and slower.",
  "⚠ Taking the negative root of a quadratic in t as 'a time before the throw' can make sense mathematically (the parabola extended backwards) but is outside the model, so it is rejected."
],
"history": None,
"uses": [
  "Single-stage problems with direction changes (template suvat-constant-acceleration).",
  "Multi-stage motion after a string breaks or a particle hits the floor (template string-breaks-then-suvat).",
  "Meeting, overtaking and equal speeds of two bodies (template two-bodies-meet-overtake).",
  "Stages of a v–t journey (template vt-graph-journey)."
],
"working": {
  "what_examiners_expect": [
    "A stated positive direction or consistent signs (jun2024 10(c): 'consistent sign convention required').",
    "Each stage's acceleration found or stated; for free motion a = ±g.",
    "The link between stages shown (speed at the break, distance before the break).",
    "For two bodies, displacement expressions including the delay, equated, solved with working.",
    "Explicit conclusions in 'show that' parts (e.g. '1.97 < 2 so P does not reach the pulley')."
  ],
  "mark_lines": [
    ml("v = u + at with v = 0 gives t = 3", "M1", "Find when P turns (velocity 0).", 2, "jun2018", "11(ii)"),
    ml("6 < 10 so P never reaches B", "A1", "Comparison and conclusion.", 2, "jun2018", "11(ii)"),
    ml("−2.31 = 1.24t − 4.9t²", "A1", "Displacement to the floor from the break point, signed.", 2, "jun2019", "11(c)"),
    ml("Car s = 2t², motorcycle s = 16(t − 1.5)", "A1", "Delayed start included.", 2, "nov2020", "11(a)"),
    ml("t = 2, 6", "A1", "Both meeting times.", 2, "nov2020", "11(a)"),
    ml("Motorcycle ahead of the car between the meetings", "B1", "Interpretation.", 2, "nov2020", "11(b)"),
    ml("v = 0, a = −g gives extra 0.25 m; total 2 m", "M1", "New stage after P hits the plane (M1dep*).", 2, "jun2022", "12(c)"),
    ml("Distance before break 0.28, speed 1.4; total 1.97 m < 2", "B1", "Stage 1 values carried forward.", 2, "jun2023", "11(c)"),
    ml("After the break: N2L gives a = 3g/8; s₂ = 2.94(2) + ½(3.675)(2²) = 13.23; PQ = 5 + 4.41 + 13.23 = 22.64 m", "M1", "New stage with new acceleration and carried-over speed (M1dep*).", 2, "jun2025", "11(b)")
  ],
  "accepted_alternatives": [
    "Time up then time down from the maximum height (jun2019 11(c) ALT).",
    "s = 16t for the first M1 in nov2020 11(a) (method only).",
    "Inequality instead of an equation for an overtaking time (jun2025 10(b))."
  ],
  "refused": [
    "t = 0 accepted as a meeting time from a two-term quadratic (nov2020 11(a) report).",
    "u = 0 or s = 1.69 in jun2019 11(d) (wrong stage values).",
    "a = 3.5 used after the string breaks (jun2023 11(c) reject).",
    "Acceleration ±g for a particle still attached to a string (jun2025 11(b) reject)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A stone is thrown vertically upwards with speed 4.9 m s⁻¹ from a point 9.8 m above the ground. Find (a) the time taken to reach the ground, (b) the speed with which it hits the ground, (c) the greatest height above the ground. Use g = 9.8 m s⁻².",
  "lines": [
    wl("Up positive: u = 4.9, a = −9.8, ground at s = −9.8", "B1", "Sign convention stated."),
    wl("s = ut + ½at²: −9.8 = 4.9t − 4.9t²", "M1", "Whole motion in one equation."),
    wl("4.9t² − 4.9t − 9.8 = 0 ⇒ t² − t − 2 = 0 ⇒ (t − 2)(t + 1) = 0", "A1", "Correct quadratic, solved."),
    wl("t = 2 s (t = −1 rejected: before projection)", "A1", "Positive root with reason."),
    wl("v = u + at = 4.9 − 9.8 × 2 = −14.7, speed 14.7 m s⁻¹", "M1", "Speed is the magnitude of v."),
    wl("Top: v = 0: 0 = 4.9² − 2(9.8)s ⇒ s = 1.225 m", "M1", "v² = u² + 2as with v = 0."),
    wl("Greatest height = 9.8 + 1.225 = 11.025 ≈ 11.0 m", "A1", "Add the launch height.")
  ],
  "answer": "(a) 2 s; (b) 14.7 m s⁻¹; (c) 11.0 m (11.025 m)"
},
"traps": [
  "Taking s = +9.8 for a point below the start when up is positive.",
  "Forgetting the launch height when asked for height above the ground.",
  "Ignoring the delay in a two-body problem.",
  "Using the old acceleration after the forces change.",
  "Giving t₁ only when a total time is asked (jun2024 10(c))."
],
"reasoning_checks": [
  rc("In the stone problem, the quadratic also gives t = −1. What does it represent and why is it rejected?", "It is where the extended parabola s(t) would pass ground level before the throw. The model only applies for t ≥ 0, so it is rejected."),
  rc("A car starts from rest at 4 m s⁻² when the lights change; a motorcycle passes 1.5 s later at a constant 16 m s⁻¹. When are they level?", "2t² = 16(t − 1.5) ⇒ t² − 8t + 12 = 0 ⇒ t = 2 or 6."),
  rc("A particle P on a string accelerates at 3.5 m s⁻² from rest for 0.4 s, then the string breaks and it decelerates at 0.58 m s⁻². How far does it travel in total before stopping?", "Stage 1: s = ½(3.5)(0.16) = 0.28 m, v = 1.4. Stage 2: 0 = 1.96 − 2(0.58)s ⇒ s = 1.69 m. Total ≈ 1.97 m.")
],
"questions": 21
})

# ---------------------------------------------------------------- R-kinematics-calculus
ITEMS.append({
"id": "R-kinematics-calculus",
"name": "Kinematics with calculus",
"premises": [
  P("Velocity is the rate of change of displacement: v = ds/dt.", D),
  P("Acceleration is the rate of change of velocity: a = dv/dt = d²s/dt².", D),
  P("Integration reverses differentiation: s = ∫v dt, v = ∫a dt, each with a constant fixed by an initial condition.", R),
  P("∫ₜ₁ᵗ² v dt = displacement between t₁ and t₂ (signed area under the v–t graph).", R),
  P("'Instantaneously at rest' means v = 0; 'maximum velocity' (for a smooth v) means dv/dt = a = 0.", D)
],
"concrete_case": "A particle has v = 6t − t² m s⁻¹ (starting at O when t = 0). At t = 3: v = 18 − 9 = 9 m s⁻¹. a = dv/dt = 6 − 2t = 0 at t = 3, so 9 m s⁻¹ is the maximum velocity. s = ∫(6t − t²) dt = 3t² − t³/3 + c; s = 0 at t = 0 gives c = 0; at t = 3, s = 27 − 9 = 18 m. Suvat would wrongly assume a constant: e.g. 'a = 6' gives s = ½ × 6 × 9 = 27 m, which is wrong.",
"derivation": [
  "Step 1: from the definitions, differentiate down the chain s → v → a.",
  "Step 2: integrate up the chain a → v → s, adding a constant each time.",
  "Step 3: find each constant from a known value (e.g. v = 2 when t = 1; s = 0 at t = 0, 'starts from O').",
  "Step 4: a stationary value of v (maximum or minimum velocity) occurs where a = 0; a stationary value of s (greatest displacement) occurs where v = 0.",
  "Step 5: displacement between two times is a definite integral of v; distance travelled requires splitting at times where v = 0 and adding magnitudes.",
  "Step 6 (link to suvat): if a is constant, integrating once gives v = u + at and again s = ut + ½at², so suvat is the special case of this method."
],
"statement": "v = ds/dt, a = dv/dt; s = ∫v dt, v = ∫a dt (+ constants from initial conditions). Use whenever a is not constant.",
"beyond_as": [
  "⚠ Here the variables are functions of time. In A-level Year 2 and beyond, a may be given as a function of v or s (e.g. resistances proportional to v), requiring differential equations.",
  "⚠ s is displacement from a fixed origin, not distance travelled."
],
"history": "Newton developed calculus ('fluxions', 1665–66) largely to describe motion: a fluxion was literally a rate of flow with respect to time, and his notation ṡ, s̈ for velocity and acceleration is still used in physics.",
"uses": [
  "Differentiate s or v to find v or a; find maximum velocity or greatest displacement (template kinematics-calculus).",
  "Integrate a or v with initial conditions (template kinematics-calculus).",
  "Find constants in a velocity model from graph information (template kinematics-calculus).",
  "Total distance with direction changes (template kinematics-total-distance).",
  "Two bodies with variable motion: when do they meet (template two-bodies-meet-overtake)."
],
"working": {
  "what_examiners_expect": [
    "Calculus used (not suvat) when a varies.",
    "The relevant derivative or integral written, with '+ c' and the condition used to find it.",
    "Setting a = 0 for maximum velocity, v = 0 for rest/greatest displacement, with roots rejected using reasons.",
    "Deceleration given as a positive magnitude with units when asked."
  ],
  "mark_lines": [
    ml("v = 18t − (9/2)t², set v = 0: t = 0 or 4; reject t = 0; s = 48 m", "E1", "Reason for rejecting t = 0 and greatest displacement.", 2, "specimen", "10(b)"),
    ml("a = 18 − 9t = −27 at t = 5", "M1", "Differentiate v (then A1 −27).", 2, "specimen", "10(d)"),
    ml("dv/dt = −11 at t = 4; deceleration 11 m s⁻²", "B1", "Positive deceleration with units.", 2, "nov2020", "10(a)"),
    ml("Differentiate and set a = 0: T = 4", "M1", "Maximum velocity where a = 0.", 2, "nov2021", "12"),
    ml("t = 10 with t = −2 explicitly rejected", "A1", "Rejection must be explicit.", 2, "nov2021", "12"),
    ml("Use t = 1, v = 2 to find c", "M1", "Initial condition (M1dep*).", 2, "jun2023", "10(a)"),
    ml("s_P = 5t + 0.001t³", "A1", "Integrate P's velocity.", 2, "jun2024", "11(a)"),
    ml("∫₀^13.1 (0.05t² − 0.4t + 7.4) dt = 100", "M1", "Distance by integration, not suvat.", 2, "jun2025", "9(c)"),
    ml("Acceleration at max velocity = 0", "B1", "a = 0 at a maximum of v.", 2, "jun2022", "11(a)")
  ],
  "accepted_alternatives": [
    "Completing the square to find the maximum of a quadratic v (nov2021 Q12).",
    "Calculator evaluation of derivatives and definite integrals where allowed (nov2020 10(a), jun2025 9(c)).",
    "Setting v = 6.6 and requiring the discriminant to be 0 (jun2025 9(b) alternative)."
  ],
  "refused": [
    "Using suvat or d = vt for variable acceleration (jun2025 9(c), jun2018 11(iii) reports).",
    "v = (4t − 9)t instead of integrating (jun2023 10(a)).",
    "Using the given k = 7.4 to get t = 4 without justification (jun2025 9(b))."
  ],
  "dr": "jun2022 11(b) was DR: v expanded, dv/dt = 0 solved by factorising (3t − 4)(t − 6), and T = 4/3 rejected with a reason from the graph."
},
"worked_example": {
  "question": "A particle P moves in a straight line. At time t s its velocity is v = 6t − t² m s⁻¹, and P is at O when t = 0. (a) Find the acceleration of P when t = 1. (b) Show that the maximum velocity is 9 m s⁻¹. (c) Find the displacement of P from O when t = 3.",
  "lines": [
    wl("a = dv/dt = 6 − 2t", "M1", "Differentiate v."),
    wl("t = 1: a = 4 m s⁻²", "A1", "Substitute."),
    wl("Max velocity when a = 0: 6 − 2t = 0 ⇒ t = 3", "M1", "Stationary value of v."),
    wl("v = 18 − 9 = 9 m s⁻¹ (a changes from + to −, so maximum)", "A1", "Given value reached with justification."),
    wl("s = ∫(6t − t²) dt = 3t² − t³/3 + c; s = 0 at t = 0 ⇒ c = 0", "M1", "Integrate and use the initial condition."),
    wl("t = 3: s = 27 − 9 = 18 m", "A1", "Displacement.")
  ],
  "answer": "(a) 4 m s⁻²; (b) 9 m s⁻¹ at t = 3; (c) 18 m"
},
"traps": [
  "Using suvat with a non-constant acceleration.",
  "Forgetting the constant of integration or the initial condition.",
  "Treating 'maximum velocity' as v = 0.",
  "Not rejecting t = 0 or negative times with a reason."
],
"reasoning_checks": [
  rc("Why is greatest displacement found from v = 0 and not from a = 0?", "Displacement s is stationary when ds/dt = v = 0. a = 0 makes v stationary, which is a different event (maximum or minimum velocity)."),
  rc("Show that if a is constant, integrating gives the suvat equations.", "v = ∫a dt = at + c, v = u at t = 0 ⇒ v = u + at. s = ∫(u + at) dt = ut + ½at² + c′, s = 0 at t = 0 ⇒ s = ut + ½at²."),
  rc("v = 0.05t² − 0.4t + k has minimum 6.6 m s⁻¹. Find k.", "a = 0.1t − 0.4 = 0 ⇒ t = 4. v(4) = 0.8 − 1.6 + k = 6.6 ⇒ k = 7.4.")
],
"questions": 20
})

# ---------------------------------------------------------------- T-variable-acceleration
ITEMS.append({
"id": "T-variable-acceleration",
"name": "Variable acceleration problems",
"premises": [
  P("v = ds/dt, a = dv/dt; s = ∫v dt, v = ∫a dt (R-kinematics-calculus).", R),
  P("Displacement between t₁ and t₂ = ∫ v dt from t₁ to t₂; it is negative for motion in the negative direction.", R),
  P("Distance travelled = sum of the magnitudes of displacements over intervals in which v keeps one sign.", D),
  P("The particle changes direction only where v = 0 and v changes sign.", R),
  P("Answers to 'determine what happens' questions are interpreted in context (e.g. s = 0 means back at the origin).", C)
],
"concrete_case": "v = t² − 5t + 4 = (t − 1)(t − 4) m s⁻¹ for 0 ≤ t ≤ 5. At rest at t = 1 and t = 4. Displacements: ∫₀¹ v dt = 11/6 m; ∫₁⁴ v dt = −9/2 m (moving backwards); ∫₄⁵ v dt = 11/6 m. Net displacement 11/6 − 9/2 + 11/6 = −5/6 m, but distance travelled 11/6 + 9/2 + 11/6 = 49/6 ≈ 8.17 m. A single integral from 0 to 5 gives −5/6, which is not the distance.",
"derivation": [
  "Step 1: from the given expression, decide what to differentiate or integrate.",
  "Step 2: find times of rest by solving v = 0 (show the factorisation; reject negative times).",
  "Step 3: for distance, split the time interval at each rest time where v changes sign; integrate on each piece.",
  "Step 4: add the absolute values of the pieces.",
  "Step 5: for maximum/minimum velocity solve a = 0; for greatest displacement solve v = 0 and evaluate s.",
  "Step 6: interpret: s = 0 means back at O; negative v means moving in the negative direction."
],
"statement": "Rest: v = 0. Max/min v: a = 0. Distance: split ∫v dt at rest times and add magnitudes.",
"beyond_as": [
  "⚠ A zero of v without a sign change (e.g. v = (t − 2)²) is a momentary stop without reversing, so no split is needed there.",
  "⚠ Models like v = t(t − 3)(8 − t) are valid only for the stated time interval."
],
"history": None,
"uses": [
  "Interpret s at a time, maximum displacement, velocity, acceleration (template kinematics-calculus).",
  "Times at rest and total distance (template kinematics-total-distance).",
  "Find constants from conditions such as v at given times or a = 0 (template kinematics-calculus).",
  "Two bodies with variable velocity meeting (template two-bodies-meet-overtake)."
],
"working": {
  "what_examiners_expect": [
    "v = 0 solved for rest times (calculator allowed unless DR).",
    "Separate integrals across each change of direction, values shown, then total.",
    "Interpretation sentences in context.",
    "Constants found from stated conditions."
  ],
  "mark_lines": [
    ml("Substitute t = 6 to get s = 0", "M1", "Evaluate s.", 2, "specimen", "10(a)"),
    ml("Boomerang returns to O (is caught)", "E1", "Interpretation of s = 0.", 2, "specimen", "10(a)"),
    ml("Set v = 0 and solve: t₁ = 1.5, t₂ = 3", "M1", "Rest times.", 2, "jun2023", "10(b)"),
    ml("∫₀^1.5 v dt = 45/8 and ∫_1.5^3 v dt = −9/8; total 6.75 m", "B1", "Split integrals (B1FT each), then total B1.", 2, "jun2023", "10(c)"),
    ml("∫₀³ = 27/2, ∫₃⁴ = −25/6, total 53/3 m", "B1", "Split at t = 3.", 2, "nov2020", "10(c)"),
    ml("t = 3 s (positive root)", "B1", "Rest time; −½ rejected.", 2, "nov2020", "10(b)"),
    ml("r = 18; 25p + 5q + 18 = 9; 10p + q = 0", "M1", "Conditions from the graph and a = 0.", 2, "jun2019", "10(a)"),
    ml("Integrate v from 2 to 5, then 9 × 5 for 5 to 10; 75.24 m", "M1", "Piecewise model handled separately.", 2, "jun2019", "10(b)")
  ],
  "accepted_alternatives": [
    "BC for definite integrals and roots (jun2023 10(b), (c)).",
    "SC B1 for correct integration or 28/3 when no other marks (nov2020 10(c))."
  ],
  "refused": [
    "A single integral across the change of direction (nov2020 10(c), jun2022 11(c), jun2023 10(c) reports: 'scored nothing').",
    "Using v = 9 at t = 10 when the graph shows otherwise (jun2019 10(a))."
  ],
  "dr": None
},
"worked_example": {
  "question": "A particle moves in a straight line with velocity v = t² − 5t + 4 m s⁻¹ for 0 ≤ t ≤ 5. (a) Find the times when it is instantaneously at rest. (b) Find the total distance travelled in the 5 seconds. (c) Find its final displacement from its starting point.",
  "lines": [
    wl("v = 0: (t − 1)(t − 4) = 0 ⇒ t = 1, t = 4", "M1", "Solve v = 0."),
    wl("t = 1 and t = 4 (v changes sign at each)", "A1", "Both times."),
    wl("∫v dt = t³/3 − 5t²/2 + 4t", "M1", "Integrate v."),
    wl("∫₀¹ = 11/6; ∫₁⁴ = −9/2; ∫₄⁵ = 11/6", "B1", "Three separate integrals."),
    wl("Distance = 11/6 + 9/2 + 11/6 = 49/6 ≈ 8.17 m", "A1", "Sum of magnitudes."),
    wl("Displacement = 11/6 − 9/2 + 11/6 = −5/6 m", "B1", "Signed sum: 5/6 m behind the start.")
  ],
  "answer": "(a) t = 1, 4; (b) 49/6 m ≈ 8.17 m; (c) −5/6 m"
},
"traps": [
  "Integrating across a change of direction for distance.",
  "Including a time outside the given interval.",
  "Forgetting the second piece of a piecewise model (jun2019 10(b)).",
  "Using suvat for any part where a varies."
],
"reasoning_checks": [
  rc("v = (2t + 1)(3 − t) for 0 ≤ t ≤ 4. Without integrating, explain why ∫₀⁴ v dt is less than the distance travelled.", "v > 0 for 0 ≤ t < 3 and v < 0 for 3 < t ≤ 4, so the last part of the integral is negative and cancels some of the forward displacement. Distance counts it as positive."),
  rc("A boomerang has s = 9t² − 1.5t³. Show it is back at the thrower at t = 6 and find its greatest displacement.", "s(6) = 324 − 324 = 0. v = 18t − 4.5t² = 4.5t(4 − t) = 0 ⇒ t = 4 (t = 0 is the throw). s(4) = 144 − 96 = 48 m."),
  rc("v = (t − 2)² for 0 ≤ t ≤ 4. Is there a change of direction at t = 2?", "No: v ≥ 0 throughout; it stops instantaneously at t = 2 but does not reverse. Distance = ∫₀⁴(t − 2)² dt = 16/3 m with no split needed.")
],
"questions": 20
})

# ---------------------------------------------------------------- R-kin-graphs
ITEMS.append({
"id": "R-kin-graphs",
"name": "Motion graphs",
"premises": [
  P("A displacement–time (s–t) graph plots s against t; a velocity–time (v–t) graph plots v against t.", D),
  P("Gradient of a graph = rate of change of the vertical quantity with respect to the horizontal one.", D),
  P("v = ds/dt and a = dv/dt (definitions).", D),
  P("∫ v dt over an interval = displacement (fundamental theorem of calculus, R-definite-area).", R),
  P("Area of a trapezium = ½(sum of parallel sides) × width; triangle = ½ × base × height.", R)
],
"concrete_case": "A cyclist accelerates uniformly from rest to 12 m s⁻¹ in 4 s, cycles at 12 m s⁻¹ for 10 s, then slows uniformly to rest in 6 s. Gradients: 12/4 = 3 m s⁻², 0, −12/6 = −2 m s⁻². Areas: ½ × 4 × 12 = 24 m, 12 × 10 = 120 m, ½ × 6 × 12 = 36 m; total 180 m in 20 s, average speed 9 m s⁻¹.",
"derivation": [
  "Step 1 (gradient of s–t): the gradient is Δs/Δt, which in the limit is ds/dt = v. A steeper s–t graph means a faster body; a horizontal s–t graph means at rest.",
  "Step 2 (gradient of v–t): dv/dt = a. A straight v–t segment means constant acceleration.",
  "Step 3 (area under v–t): in a short time δt the displacement is about v δt, a thin strip of the area; summing strips gives ∫v dt = displacement.",
  "Step 4 (below the axis): area below the t-axis is negative displacement (moving backwards). Distance = total area counted positively; displacement = area above − area below.",
  "Step 5: average speed = total distance ÷ total time (not the average of the speeds)."
],
"statement": "s–t gradient = velocity; v–t gradient = acceleration; v–t area = displacement (signed); distance = total unsigned area.",
"beyond_as": [
  "⚠ Real v–t graphs have no corners: velocity cannot change gradient instantaneously (that would need an infinite rate of change of acceleration). Straight-line segments are a model.",
  "⚠ The area rule holds for curved v–t graphs too, but the area must then be found by integration."
],
"history": "Nicole Oresme (c. 1350) drew what we call velocity–time graphs ('latitude of forms') and used the area of a triangle to prove the mean speed theorem, about 250 years before Galileo's experiments.",
"uses": [
  "Accelerations, distances and times from a multi-stage v–t graph (template vt-graph-journey).",
  "Sketching a v–t graph from a description (template vt-graph-journey).",
  "Displacement versus distance, average speed (template vt-graph-journey).",
  "Two bodies on the same v–t axes: overtaking (template two-bodies-meet-overtake)."
],
"working": {
  "what_examiners_expect": [
    "Gradient written as a fraction of changes, e.g. (0 − 4)/(8 − 5).",
    "Areas split into standard shapes, each area shown.",
    "Sketches with correct shape and labels (axes v, t; key values).",
    "Average speed as total distance over total time."
  ],
  "mark_lines": [
    ml("Gradient (0 − 4)/(8 − 5) = −4/3", "M1", "Gradient of v–t as acceleration.", 2, "specimen", "9(a)"),
    ml("Areas: distance 44 m, displacement 8 m", "A1", "Trapezium and triangle areas.", 2, "specimen", "9(b)"),
    ml("44 > 5 × 8", "E1", "Relevant comparison.", 2, "specimen", "9(b)"),
    ml("Correct shape; labels v, t, 6, 10, 25, 150", "B1", "Sketch marks (two B1s).", 2, "nov2021", "10(a)"),
    ml("Total distance 940 m as sum of areas, ÷ 150 = 6.27 m s⁻¹", "M1", "Average speed.", 2, "nov2021", "10(d)"),
    ml("Correct v–t shape (trapezium)", "B1", "Sketch reflecting the stages.", 2, "jun2023", "9(b)"),
    ml("Area equation for T gives 95 s", "M1", "Unknown time from total area.", 2, "jun2023", "9(c)")
  ],
  "accepted_alternatives": [
    "v = u + at for an acceleration instead of a gradient (specimen 9(a)).",
    "94/15 for 6.27 (nov2021 10(d))."
  ],
  "refused": [
    "T = 1950/15 ignoring the acceleration and deceleration stages (jun2023 9(c) report).",
    "Sketches whose gradients do not reflect the durations (jun2023 9(b) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A cyclist accelerates uniformly from rest to 12 m s⁻¹ in 4 s, travels at 12 m s⁻¹ for 10 s, then decelerates uniformly to rest in 6 s. (a) Sketch the v–t graph. (b) Find the deceleration. (c) Find the total distance and the average speed.",
  "lines": [
    wl("Trapezium: (0, 0) → (4, 12) → (14, 12) → (20, 0); axes labelled v (m s⁻¹), t (s)", "B1", "Shape and labels."),
    wl("Gradient of last stage = (0 − 12)/(20 − 14) = −2, so deceleration 2 m s⁻²", "M1", "Gradient as acceleration."),
    wl("Deceleration = 2 m s⁻²", "A1", "Positive magnitude for 'deceleration'."),
    wl("Distance = ½(4)(12) + 12(10) + ½(6)(12) = 24 + 120 + 36", "M1", "Sum of areas."),
    wl("= 180 m", "A1", "Total distance."),
    wl("Average speed = 180 ÷ 20 = 9 m s⁻¹", "A1", "Distance over time.")
  ],
  "answer": "(b) 2 m s⁻²; (c) 180 m, 9 m s⁻¹"
},
"traps": [
  "Using the trapezium's parallel sides wrongly (the parallel sides of the whole trapezium are the total time and the constant-speed time).",
  "Averaging speeds instead of dividing total distance by total time.",
  "Counting area below the axis as positive for displacement."
],
"reasoning_checks": [
  rc("Show that the whole trapezium area equals ½(20 + 10) × 12.", "Parallel sides along t: total time 20 s (bottom) and constant-speed time 10 s (top), height 12: ½(30)(12) = 180 m, matching 24 + 120 + 36."),
  rc("A v–t graph goes from (5, 4) to (8, 0) to (20, −2) in straight lines (from (0, 4) to (5, 4) first). Find the distance and displacement over 20 s.", "Areas: 0–5: 20; 5–8: ½(3)(4) = 6; 8–20: ½(12)(−2) = −12. Distance 20 + 6 + 12 = 38 m; displacement 20 + 6 − 12 = 14 m."),
  rc("Why does a horizontal s–t graph mean the body is at rest, but a horizontal v–t graph does not?", "Horizontal s–t: gradient (velocity) 0. Horizontal v–t: gradient (acceleration) 0, so the velocity is constant, which could be any value.")
],
"questions": 8
})

# ---------------------------------------------------------------- T-kin-graph
ITEMS.append({
"id": "T-kin-graph",
"name": "Velocity–time graph problems",
"premises": [
  P("On a v–t graph, gradient = acceleration and signed area = displacement (R-kin-graphs).", R),
  P("For a stage of constant acceleration from u to v taking time t: a = (v − u)/t, so t = (v − u)/a.", R),
  P("An unknown time T can be found by writing the total area as an expression in T and setting it equal to the given distance.", C),
  P("If the v–t graph is curved and its equation is known, the area is found by integration.", R)
],
"concrete_case": "A train accelerates from rest at 0.5 m s⁻² to 20 m s⁻¹, runs at 20 m s⁻¹, then decelerates at 0.4 m s⁻² to rest; total distance 5 km. Acceleration time 20/0.5 = 40 s, distance ½ × 40 × 20 = 400 m. Deceleration time 20/0.4 = 50 s, distance 500 m. Remaining 5000 − 400 − 500 = 4100 m at 20 m s⁻¹ takes 205 s. Total time 40 + 205 + 50 = 295 s.",
"derivation": [
  "Step 1: sketch the graph from the description, labelling known speeds and times; use letters for unknown times.",
  "Step 2: find stage times from accelerations (t = Δv/a).",
  "Step 3: write each stage's area; set the total equal to the given distance.",
  "Step 4: solve for the unknown; check it is positive and answer the question asked (e.g. the constant-speed time, not the total).",
  "Step 5: for two bodies, the second body's displacement as an area up to time t; equal areas mean they are level."
],
"statement": "Draw the graph; times from Δv/a; total area = distance gives the unknown time.",
"beyond_as": [
  "⚠ Stage times found from a constant acceleration assume the acceleration really is constant; driving data never has perfectly straight segments."
],
"history": None,
"uses": [
  "Unknown times or speeds from a total distance (template vt-graph-journey).",
  "Sketch and read accelerations from a graph (template vt-graph-journey).",
  "Overtaking using areas (template two-bodies-meet-overtake).",
  "Velocity model constants from a graph (template kinematics-calculus)."
],
"working": {
  "what_examiners_expect": [
    "A sketch with values, if asked or helpful.",
    "Stage times found from Δv/a.",
    "An area equation in the unknown, then its solution.",
    "Answer the exact quantity requested."
  ],
  "mark_lines": [
    ml("T = 150 − 25 − (10 − 6)/0.05 = 45", "M1", "Complete method for the deceleration time.", 2, "nov2021", "10(c)"),
    ml("T = 45", "A1", "Correct value.", 2, "nov2021", "10(c)"),
    ml("Correct area equation for T, using 50 s", "M1", "Total distance 1950 m.", 2, "jun2023", "9(c)"),
    ml("T = 95", "A1", "Time at constant velocity.", 2, "jun2023", "9(c)"),
    ml("Speed of P at t = 20 is 7 m s⁻¹", "M1", "From P's deceleration stage.", 2, "jun2025", "10(b)"),
    ml("Q's distance 10t", "B1", "Constant-speed body.", 2, "jun2025", "10(b)"),
    ml("Gradient (0 − 4)/(8 − 5) = −4/3", "M1", "Acceleration from the graph.", 2, "specimen", "9(a)")
  ],
  "accepted_alternatives": [
    "Inequality setup for overtaking (jun2025 10(b)).",
    "Suvat per stage instead of areas (equivalent)."
  ],
  "refused": [
    "10t = 220 + 7t (jun2025 10(b) report: ignores timing).",
    "Using 15 × 20 and 15 × 50 for the first and last distances (jun2023 9(c) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A train starts from rest and accelerates uniformly at 0.5 m s⁻² to 20 m s⁻¹. It travels at 20 m s⁻¹ for T seconds, then decelerates uniformly at 0.4 m s⁻² to rest. The total distance is 5 km. Find T and the total journey time.",
  "lines": [
    wl("Acceleration time = 20/0.5 = 40 s; deceleration time = 20/0.4 = 50 s", "B1", "Stage times from Δv/a."),
    wl("Distance = ½(40)(20) + 20T + ½(50)(20)", "M1", "Area equation in T."),
    wl("400 + 20T + 500 = 5000", "A1", "Consistent units (5 km = 5000 m)."),
    wl("T = 205 s", "A1", "Constant-speed time."),
    wl("Total time = 40 + 205 + 50 = 295 s", "A1", "Answer the question asked.")
  ],
  "answer": "T = 205 s; total 295 s"
},
"traps": [
  "Treating the whole distance as covered at the top speed.",
  "Not converting km to m.",
  "Giving the total time when the constant-speed time is asked (or vice versa)."
],
"reasoning_checks": [
  rc("P starts at 15 m s⁻¹ and decelerates at 0.4 m s⁻² for 20 s, then keeps constant speed; Q passes at a constant 10 m s⁻¹ at t = 0. When does Q overtake P?", "P's speed at 20 s: 15 − 8 = 7. P's distance by 20 s: ½(15 + 7)(20) = 220 m; Q's 200 m. After that: 10t = 220 + 7(t − 20) ⇒ 3t = 80 ⇒ t = 26.7 s."),
  rc("Why does the deceleration time not depend on the total distance in the train problem?", "It depends only on the speed change (20 → 0) and the deceleration (0.4): t = 20/0.4. The total distance only affects the constant-speed stage."),
  rc("A cyclist reaches 6 m s⁻¹ after 25 s from rest. Find the acceleration and the distance in that stage.", "a = 6/25 = 0.24 m s⁻²; distance ½ × 25 × 6 = 75 m.")
],
"questions": 9
})
