from h import *

ITEMS = []

# ---------------------------------------------------------------- T-force-diagram
ITEMS.append({
"id": "T-force-diagram",
"name": "Force diagrams",
"premises": [
  P("A force diagram shows one chosen body and every force acting ON that body, each as an arrow in its direction, labelled.", D),
  P("Weight W = mg acts vertically downwards on every body near the Earth.", R),
  P("A surface in contact pushes perpendicular to itself (normal reaction R) and, if rough, along itself (friction F) opposing motion or the tendency to move.", D),
  P("A taut string pulls on the body along the string, away from the body (tension T). A light string over a smooth pulley has the same tension on both sides; different strings generally have different tensions.", R),
  P("Newton's third law: forces the body exerts on others are not drawn on its diagram; only forces on it.", R)
],
"concrete_case": "A 5 kg block rests on a rough horizontal table, pulled by a horizontal string with tension 12 N to the right, and stays at rest. Forces on the block: weight 5g = 49 N down; normal reaction R up; tension 12 N right; friction F left. At rest, resultant zero: R = 49 N and F = 12 N. If friction were omitted, the diagram would predict an acceleration of 12/5 = 2.4 m s⁻², contradicting the observation.",
"derivation": [
  "Step 1: choose one body (or a system of bodies moving together) and draw it alone.",
  "Step 2: weight first: mg down from the body.",
  "Step 3: go round every contact: each surface gives R (perpendicular) and, if rough, F (along the surface, opposing motion or the tendency to move); each string gives a tension along it, away from the body.",
  "Step 4: add given forces (driving force, resistance, pull).",
  "Step 5: label different strings with different letters (T₁, T₂); the same string over a smooth pulley keeps one label.",
  "Step 6: check: no force that acts on another body; no 'force of motion' (motion is not a force)."
],
"statement": "Draw only forces acting on the chosen body: weight, normal reaction(s), friction(s), tension(s), and applied/resistive forces, each labelled with its direction.",
"beyond_as": [
  "⚠ For a particle model all arrows act at one point; for extended bodies (A-level Year 2 moments) the point of application matters.",
  "⚠ R and F are two components of a single contact force; drawing one contact force in the right direction is equivalent (accepted in jun2025 11(d))."
],
"history": None,
"uses": [
  "Forces on one body in a connected system (template connected-bodies-in-line).",
  "Forces on a particle on a rough surface between two strings (template connected-particles-pulley)."
],
"working": {
  "what_examiners_expect": [
    "All forces, correctly directed, each labelled; no extra forces.",
    "Different labels for tensions in different strings.",
    "Friction drawn once, in the direction opposing the tendency to move.",
    "Values optional, but correct if given."
  ],
  "mark_lines": [
    ml("Crate: tension up, crate weight down, reaction from car floor down", "B1", "Three correct forces; no extra forces.", 2, "nov2020", "9(b)"),
    ml("B: weight, normal reaction, T_BC right, T_AB left, friction towards P", "B1", "All five forces correct.", 2, "jun2025", "11(d)")
  ],
  "accepted_alternatives": [
    "W or mg for weight (jun2025 11(d)).",
    "A single contact force replacing F and R, correctly directed (jun2025 11(d))."
  ],
  "refused": [
    "The same T on both strings (jun2025 11(d)).",
    "Writing F = μR (not AS; refused in jun2025 11(d)).",
    "Forces acting on other bodies included; missing reaction (nov2020 9(b) report).",
    "Friction drawn in both directions (jun2025 11(d) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A block of mass 5 kg rests on a rough horizontal table. A horizontal string attached to the block has tension 12 N, and the block remains at rest. Draw a force diagram for the block and find the normal reaction and the friction force.",
  "lines": [
    wl("Diagram: 5g (49 N) down, R up, 12 N to the right, F to the left", "B1", "All four forces, correct directions."),
    wl("Vertical: R − 5g = 0 ⇒ R = 49 N", "M1", "Equilibrium vertically."),
    wl("Horizontal: 12 − F = 0 ⇒ F = 12 N", "A1", "Friction balances the pull.")
  ],
  "answer": "R = 49 N up; F = 12 N opposing the pull."
},
"traps": [
  "Missing friction or the reaction.",
  "Same label for different tensions.",
  "Drawing forces that act on the other body (e.g. the crate's push on the car on the crate's diagram).",
  "Adding a 'force of motion'."
],
"reasoning_checks": [
  rc("A crate sits on the floor of a car-lift being pulled up by a cable attached to the car. Why does the cable tension not appear on the crate's diagram?", "The cable is attached to the car, not the crate; it pulls the car. The crate only touches the car floor, so its forces are its weight and the floor's reaction."),
  rc("B rests on a rough table between strings to A (2 kg hanging) and C (3 kg hanging) on opposite sides, all at rest. Which way does friction on B act and how big is it?", "Tensions: T_AB = 2g, T_BC = 3g. B tends to move towards C, so friction acts towards A with magnitude 3g − 2g = g = 9.8 N."),
  rc("Why is 'the force of the block on the table' not on the block's diagram?", "It acts on the table. Its third-law partner, the table's reaction on the block (R), is the force that appears on the block's diagram.")
],
"questions": 2
})

# ---------------------------------------------------------------- T-n2l
ITEMS.append({
"id": "T-n2l",
"name": "Newton's second law equations",
"premises": [
  P("Newton's second law: for a body of mass m, (sum of force components in a direction) = m × (acceleration in that direction).", R),
  P("Resolving: only components along the chosen direction enter that equation; perpendicular forces contribute 0.", R),
  P("Bodies moving together (connected by a taut inextensible string or in contact) share the same acceleration magnitude.", R),
  P("Internal forces between bodies of a system come in equal and opposite pairs (N3), so they cancel in a whole-system equation.", R),
  P("Sign convention: take the direction of (expected) acceleration as positive; a negative answer means the acceleration is the other way.", C)
],
"concrete_case": "A car of mass 1200 kg tows a trailer of mass 400 kg. Driving force 3000 N; resistances 600 N on the car and 200 N on the trailer. Whole system: 3000 − 600 − 200 = 1600a, so a = 1.375 m s⁻². Trailer alone: T − 200 = 400 × 1.375 = 550, so T = 750 N. Car alone check: 3000 − 600 − 750 = 1650 = 1200 × 1.375 ✓.",
"derivation": [
  "Step 1: draw force diagrams for each body.",
  "Step 2: choose the positive direction along the motion for each body (for a pulley system, the direction each body actually moves).",
  "Step 3: write F = ma for each body: forces in the positive direction minus forces against it = m × a.",
  "Step 4: count terms: every force with a component along the direction must appear; the equation fails if one is missing or if a force on another body appears.",
  "Step 5: solve simultaneously (adding the equations of a two-body system eliminates the internal force T).",
  "Step 6: use the whole-system equation as a shortcut for a, then a single body for the internal force.",
  "Step 7: for vectors, write F_resultant = ma as a vector equation and compare components."
],
"statement": "For each body: (forces with the motion) − (forces against) = m a, with the correct number of terms; solve simultaneously.",
"beyond_as": [
  "⚠ At AS all forces are horizontal or vertical, or given as i, j vectors. Inclined planes and resolving at angles (with friction F ≤ μR) are A-level Year 2.",
  "⚠ The whole-system shortcut works directly only when bodies move along one line; for a pulley system, it works by treating the string as turning the direction (OCR accepts it, but separate equations are safer)."
],
"history": None,
"uses": [
  "F = ma with force vectors (template vector-forces-equilibrium-n2l).",
  "Connected particles over a pulley (template connected-particles-pulley).",
  "Bodies in a line: lifts and towing (template connected-bodies-in-line).",
  "New acceleration after a string breaks (template string-breaks-then-suvat)."
],
"working": {
  "what_examiners_expect": [
    "One equation per body, clearly identified ('For P: …').",
    "Correct number of terms, dimensionally consistent (no mga).",
    "Mass, not weight, multiplying a.",
    "Elimination shown when solving."
  ],
  "mark_lines": [
    ml("N2L for P and Q, three terms each", "M1", "Separate equations (M1*).", 2, "jun2018", "10(i)"),
    ml("Eliminate a, solve for T = 36.75 N", "M1", "Solve simultaneously (M1dep*).", 2, "jun2018", "10(i)"),
    ml("P: 40 − T − 8 = 3a", "A1", "All horizontal forces on P.", 2, "jun2019", "11(a)"),
    ml("Substitute a = 2.48 into either equation: T = 24.56 N", "M1", "Use the acceleration from (a).", 2, "jun2019", "11(b)"),
    ml("N2L for P: T − 4.5 = 0.6 × 3.5, T = 6.6 N", "M1", "Correct number of terms; no 0.6g in a horizontal equation.", 2, "jun2023", "11(a)"),
    ml("Both equations for Q and R correct, m = 0.648", "A1", "3 s.f. required.", 2, "jun2023", "11(b)"),
    ml("N2L on the whole train with the correct number of terms", "M1", "Driving force 10 950 N.", 2, "nov2021", "11(b)"),
    ml("N2L applied to A or B alone gives coupling tension 1450 N", "M1", "Internal force from one body.", 2, "nov2021", "11(c)"),
    ml("F = ma with resultant (6, 4) and m = 2.5: a = (2.4, 1.6)", "M1", "Vector N2L with the resultant.", 2, "jun2024", "9(b)")
  ],
  "accepted_alternatives": [
    "Whole-system equations where bodies move together (jun2019 11(a), jun2025 11(a): g = 10a then 3g − T = 3a).",
    "Sign confusion condoned for the M marks (jun2023 11(a), (b)).",
    "Eliminating T first then substituting a (jun2024 10(a))."
  ],
  "refused": [
    "Equations with no a, e.g. 3g − T = T − 2g (jun2024 10(a) report).",
    "Weight for mass: M0 (jun2019 11(b)).",
    "Extra or missing terms; wrong tension in R's equation (jun2023 11(b) report).",
    "T = 0 or 6.6 used after the string breaks (jun2023 11(c) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A car of mass 1200 kg tows a trailer of mass 400 kg along a straight horizontal road using a light rigid towbar. The car's driving force is 3000 N. Resistances of 600 N and 200 N act on the car and trailer respectively. Find the acceleration and the tension in the towbar.",
  "lines": [
    wl("Whole system: 3000 − 600 − 200 = (1200 + 400)a", "M1", "N2L with all external forces; tension is internal."),
    wl("a = 2200/1600 = 1.375 m s⁻²", "A1", "Acceleration."),
    wl("Trailer: T − 200 = 400 × 1.375", "M1", "Single body with the correct number of terms."),
    wl("T = 750 N", "A1", "Tension."),
    wl("Check (car): 3000 − 600 − 750 = 1650 = 1200 × 1.375 ✓", "", "The third equation confirms consistency.")
  ],
  "answer": "a = 1.375 m s⁻²; T = 750 N"
},
"traps": [
  "Putting the tension into the whole-system equation.",
  "Using the total mass in a single-body equation (nov2020 9(c)).",
  "Missing the resistance on one body.",
  "Writing weight × a."
],
"reasoning_checks": [
  rc("Why does the tension cancel when the car and trailer equations are added?", "The towbar pulls the trailer forward with T and (N3) the car backward with T. Adding the equations gives +T − T = 0, leaving only external forces."),
  rc("If the trailer's resistance doubles to 400 N, how do a and T change?", "a = (3000 − 600 − 400)/1600 = 1.25. Trailer: T = 400 + 400 × 1.25 = 900 N. a falls and T rises."),
  rc("A 4 kg body has acceleration (−2i + 3j) m s⁻² under F and (3i + 2j) N. Find F.", "F + (3i + 2j) = 4(−2i + 3j) = −8i + 12j ⇒ F = −11i + 10j N.")
],
"questions": 18
})

# ---------------------------------------------------------------- T-connected-particles
ITEMS.append({
"id": "T-connected-particles",
"name": "Connected particles and pulleys",
"premises": [
  P("Light inextensible string: tension is the same along it (light) and the connected particles have equal speeds and equal magnitudes of acceleration (inextensible) while it is taut.", C),
  P("Smooth pulley: no friction, so the tension is the same on both sides.", C),
  P("Newton's second law for each particle (T-n2l).", R),
  P("When the string goes slack or breaks, the tension becomes 0 and each particle moves under its remaining forces (free fall has a = g).", R),
  P("The force exerted on a pulley by a string with tension T on each side is the vector sum of the two tensions; for two vertical strings it is 2T.", R)
],
"concrete_case": "Block A (3 kg) on a horizontal table with a constant resistance of 4.9 N, joined by a string over a smooth pulley at the edge to B (2 kg) hanging. B: 2g − T = 2a. A: T − 4.9 = 3a. Add: 2g − 4.9 = 5a, so 14.7 = 5a, a = 2.94 m s⁻², T = 4.9 + 8.82 = 13.72 N. Check B: 19.6 − 13.72 = 5.88 = 2 × 2.94 ✓. The tension (13.72 N) is less than B's weight (19.6 N), as it must be for B to accelerate down.",
"derivation": [
  "Step 1: draw diagrams for each particle; mark the direction of motion.",
  "Step 2: N2L for each particle in its own direction of motion, with the same a and (same string) the same T.",
  "Step 3: add to eliminate T, solve for a; substitute back for T.",
  "Step 4 (sanity): for a hanging particle accelerating down, 0 < T < mg; accelerating up, T > mg.",
  "Step 5 (next stage): if B hits the floor after falling h, find its speed with v² = 2ah; then A continues with the string slack: a new N2L with T = 0 gives a new acceleration; suvat for the new stage.",
  "Step 6 (string breaks): each particle becomes independent; a hanging particle moves freely under gravity (a = g downward) starting with its velocity at the break."
],
"statement": "Same a and T along a light inextensible string over a smooth pulley; N2L per particle; when the string goes slack, start a new stage with new accelerations.",
"beyond_as": [
  "⚠ Real strings stretch and have mass, and real pulleys have friction and rotational inertia; then tensions differ on the two sides and accelerations are not exactly equal (M-string-pulley).",
  "⚠ On a rough surface at AS, friction is given as a value or found from equilibrium; F ≤ μR is A-level Year 2."
],
"history": "George Atwood's machine (1784), two masses over a light pulley, was built to slow down free fall so that the constant-acceleration laws could be measured accurately; a = (m₁ − m₂)g/(m₁ + m₂) is the 'Atwood' result.",
"uses": [
  "Acceleration and tension over a pulley, with a table or two hanging particles (template connected-particles-pulley).",
  "Force on the pulley (template connected-particles-pulley).",
  "Lifts and towing (template connected-bodies-in-line).",
  "After the string breaks or a particle hits the floor (template string-breaks-then-suvat)."
],
"working": {
  "what_examiners_expect": [
    "Separate N2L equations for each particle with consistent directions.",
    "Correct tension in each string (different strings, different tensions: jun2025 11(a)).",
    "For later stages: the speed at the change, the new acceleration from new N2L equations, then suvat.",
    "Total distances combining stages correctly."
  ],
  "mark_lines": [
    ml("v² = 0 + 2(2.45)(2.5) for P, then v = 0, a = −g for P rising freely; 2h = 1.25 m", "M1", "Two stages, with free motion after Q lands.", 2, "jun2018", "10(ii)"),
    ml("Q: T − 2g = 2a", "A1", "Hanging particle accelerating upwards.", 2, "jun2019", "11(a)"),
    ml("8g − T = 8a and T − 6g = 6a", "A1", "Both particles.", 2, "jun2022", "12(b)"),
    ml("Force on pulley is 2T", "B1", "Two vertical tensions.", 2, "jun2022", "12(b)"),
    ml("a = 1.4 after P lands; extra 0.25 m when Q moves freely; total 2 m", "B1", "Changed acceleration in the second stage.", 2, "jun2022", "12(c)"),
    ml("N2L for P and Q after the break, a = −0.58", "M1", "New equations with the lower string gone.", 2, "jun2023", "11(c)"),
    ml("0 = 5.77 − 9.8t₂ for Q moving freely; total 1.39 s", "M1", "Free motion after P reaches the floor.", 2, "jun2024", "10(c)"),
    ml("All three equations correct for A, B, C", "A1", "Two different tensions.", 2, "jun2025", "11(a)"),
    ml("N2L for B and C after the break: a₁ = 3g/8", "M1", "New stage.", 2, "jun2025", "11(b)")
  ],
  "accepted_alternatives": [
    "Whole-system equation first (jun2019 11(a), jun2025 11(a)).",
    "Up-then-down split for free motion (jun2019 11(c))."
  ],
  "refused": [
    "Acceleration g or 0 for particles while the string is taut (jun2018 10(i)).",
    "Force on the pulley given as T (jun2022 12(b) report).",
    "One tension throughout a two-string system (jun2025 11(a) report).",
    "Same acceleration in both stages (jun2022 12(c) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Block A of mass 3 kg lies on a horizontal table and experiences a constant resistance of 4.9 N. It is connected by a light inextensible string passing over a smooth pulley at the edge of the table to block B of mass 2 kg, hanging 0.5 m above the floor. The system is released from rest. (a) Find the acceleration and the tension. (b) B hits the floor and does not rebound. Find how much further A travels (A does not reach the pulley).",
  "lines": [
    wl("B: 2g − T = 2a", "M1", "N2L for B (down positive)."),
    wl("A: T − 4.9 = 3a", "A1", "N2L for A (towards the pulley positive)."),
    wl("Add: 19.6 − 4.9 = 5a ⇒ a = 2.94 m s⁻²", "A1", "Eliminate T."),
    wl("T = 4.9 + 3(2.94) = 13.72 N", "A1", "Tension."),
    wl("B lands: v² = 2(2.94)(0.5) = 2.94 ⇒ v ≈ 1.71 m s⁻¹", "M1", "Speed at the end of stage 1."),
    wl("String slack: A: −4.9 = 3a₂ ⇒ a₂ = −49/30 ≈ −1.63 m s⁻²", "M1", "New N2L with T = 0."),
    wl("0 = 2.94 + 2a₂s ⇒ s = 2.94/(2 × 49/30) = 0.9 m", "A1", "Further distance.")
  ],
  "answer": "(a) 2.94 m s⁻², 13.72 N; (b) 0.9 m"
},
"traps": [
  "Using a = g for B while the string is taut.",
  "Keeping the tension in A's equation after the string goes slack.",
  "Forgetting that the pulley force is 2T, not T.",
  "Using u = 0 for the second stage."
],
"reasoning_checks": [
  rc("For masses m₁ > m₂ over a smooth pulley, show a = (m₁ − m₂)g/(m₁ + m₂) and check that a < g.", "m₁g − T = m₁a and T − m₂g = m₂a. Add: (m₁ − m₂)g = (m₁ + m₂)a. Since m₁ − m₂ < m₁ + m₂, a < g."),
  rc("3 kg and 2 kg balls hang over a smooth pulley. Find the tension and compare it with both weights.", "a = g/5 = 1.96; T = 2(g + 1.96) = 23.52 N, between 2g = 19.6 N and 3g = 29.4 N, as needed for the 2 kg ball to accelerate up and the 3 kg ball down."),
  rc("Why is the tension in the string to a hanging particle not equal to its weight once the system moves?", "The hanging particle accelerates, so the resultant on it is ma ≠ 0; T = m(g − a) for downward acceleration a.")
],
"questions": 16
})

# ---------------------------------------------------------------- T-equilibrium
ITEMS.append({
"id": "T-equilibrium",
"name": "Equilibrium and resultant forces",
"premises": [
  P("The resultant of several forces is their vector sum; in component form add the i-components and the j-components separately.", D),
  P("A particle is in equilibrium when the resultant force on it is zero; by Newton's first law it is then at rest or moving with constant velocity.", D),
  P("Resultant zero ⇔ each component of the resultant is zero (sum of i-components = 0 and sum of j-components = 0).", R),
  P("The magnitude of a vector xi + yj is √(x² + y²) (Pythagoras); its direction is found from tan θ = y/x, with a diagram to fix the quadrant.", R)
],
"concrete_case": "Forces (3i + 4j) N, (−7i + pj) N and (qi − 9j) N act on a particle in equilibrium. i-components: 3 − 7 + q = 0 ⇒ q = 4. j-components: 4 + p − 9 = 0 ⇒ p = 5. If the third force is removed, the resultant of the other two is (−4i + 9j) N, magnitude √97 ≈ 9.85 N: exactly the negative of the removed force, as equilibrium requires.",
"derivation": [
  "Step 1: write all forces in components (i, j or horizontal/vertical).",
  "Step 2: equilibrium: Σ(i-components) = 0 and Σ(j-components) = 0; this gives two equations.",
  "Step 3: solve for at most two unknowns (simultaneously if both equations contain both).",
  "Step 4: for a particle at rest on a floor or table, resolving vertically gives the normal reaction; with strings attached, include their tensions.",
  "Step 5: to explain motion: zero resultant in a direction means no acceleration in that direction (N1), so an initially eastward-moving body keeps moving east if the north–south resultant is zero."
],
"statement": "Equilibrium ⇔ ΣF = 0 ⇔ Σ(i-components) = 0 and Σ(j-components) = 0.",
"beyond_as": [
  "⚠ For a particle, zero resultant is enough. For a rigid body, equilibrium also needs zero total moment (A-level Year 2), otherwise it rotates.",
  "⚠ Equilibrium includes constant velocity, not only rest."
],
"history": "Simon Stevin (1586) found the triangle (parallelogram) of forces using his 'wreath of spheres' argument on an inclined plane, an early statement that forces add as vectors.",
"uses": [
  "Find a missing force or unknown components for equilibrium (template vector-forces-equilibrium-n2l).",
  "Resolve horizontally and vertically for a body at rest (template vector-forces-equilibrium-n2l).",
  "Normal reaction on a particle resting on the floor (template string-breaks-then-suvat).",
  "Friction on a body held between two strings (template connected-particles-pulley).",
  "Explain direction of motion from the resultant (template vector-forces-equilibrium-n2l)."
],
"working": {
  "what_examiners_expect": [
    "A vector equation F₁ + F₂ + F₃ = 0 or component equations written down.",
    "Answers as vectors (i, j or column) when a force is asked.",
    "Explanations that refer to components of the resultant.",
    "Justifications that refer to the forces (tensions or weights) when a value is stated."
  ],
  "mark_lines": [
    ml("F = (−9, 1) N", "B1", "B2 for both components; B1 for one.", 2, "jun2019", "9"),
    ml("p = 2 from the j-components", "B1", "One component equation.", 2, "nov2020", "8"),
    ml("i-components sum to zero, using p, to find q = −3", "M1", "Second component equation.", 2, "nov2020", "8"),
    ml("3F₂ + 30 = F₁ and 2F₁ + F₂ = 88", "A1", "Both resolved equations.", 2, "nov2021", "9"),
    ml("F₁ + F₂ + F₃ = 0 ⇒ F₃ = (2, −3)", "M1", "Equilibrium vector equation.", 2, "jun2024", "9(a)"),
    ml("Normal reaction on Q = 2g = 19.6 N", "B1", "Vertical equilibrium with tension.", 2, "jun2022", "12(a)"),
    ml("Friction = g N since F = T_BC − T_AB = 3g − 2g", "B1", "Value with justification via both tensions.", 2, "jun2025", "11(e)"),
    ml("Zero resultant in the j-direction, so no north–south motion", "E1", "Explanation from components.", 2, "specimen", "11(a)")
  ],
  "accepted_alternatives": [
    "−9i + j for (−9, 1) (jun2019 Q9).",
    "Sign errors condoned for the M1 in jun2024 9(a); one correct component implies M1.",
    "Isw if a magnitude is found afterwards (jun2024 9(a))."
  ],
  "refused": [
    "F₁ + F₂ = F₃ (jun2024 9(a) report).",
    "(−9, 1) written as coordinates or a row only earns a special case (jun2019 Q9).",
    "4.9 N from the tension difference in another part, without the new justification (jun2025 11(e) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Three forces (3i + 4j) N, (−7i + pj) N and (qi − 9j) N act on a particle, which is in equilibrium. (a) Find p and q. (b) The third force is removed. Find the magnitude of the resultant of the remaining forces.",
  "lines": [
    wl("(3i + 4j) + (−7i + pj) + (qi − 9j) = 0", "M1", "Equilibrium: vector sum zero."),
    wl("i: 3 − 7 + q = 0 ⇒ q = 4", "A1", "i-components."),
    wl("j: 4 + p − 9 = 0 ⇒ p = 5", "A1", "j-components."),
    wl("Remaining resultant = (3 − 7)i + (4 + 5)j = −4i + 9j", "M1", "Add the two remaining forces."),
    wl("|R| = √(16 + 81) = √97 ≈ 9.85 N", "A1", "Magnitude.")
  ],
  "answer": "p = 5, q = 4; √97 ≈ 9.85 N"
},
"traps": [
  "Writing F₁ + F₂ = F₃ instead of F₁ + F₂ + F₃ = 0.",
  "Giving a force as coordinates.",
  "Ignoring a tension when finding a normal reaction.",
  "Confusing equilibrium with 'at rest'."
],
"reasoning_checks": [
  rc("A body in equilibrium under three forces has two of them removed. Explain why the resultant of the remaining force equals minus the sum of the two removed forces.", "F₁ + F₂ + F₃ = 0 ⇒ F₃ = −(F₁ + F₂)."),
  rc("A ship moving east has forces 600i N and −200i N acting (i east, j north). Explain why it continues to move east.", "Resultant 400i: positive i-component, so it accelerates east; zero j-component, so no acceleration north or south, and its velocity stays due east."),
  rc("A particle at rest has forces F₁ (horizontal), F₂ and others such that resolving gives 3F₂ + 30 = F₁ and 2F₁ + F₂ = 88. Solve.", "Substitute F₁ = 3F₂ + 30: 6F₂ + 60 + F₂ = 88 ⇒ F₂ = 4, F₁ = 42.")
],
"questions": 9
})

# ---------------------------------------------------------------- M-particle
ITEMS.append({
"id": "M-particle",
"name": "Particle model",
"premises": [
  P("A mathematical model is a simplified description of a real situation, chosen so that the mathematics is manageable; its predictions are tested against reality.", D),
  P("Particle model: the object is treated as a single point with mass; its size and shape are ignored, so it cannot rotate and all forces act at one point.", C),
  P("Newton's laws as used at AS apply to particles.", R),
  P("A modelling assumption is criticised by saying which real feature it ignores and how that would change the prediction.", C)
],
"concrete_case": "A block P of length 0.1 m slides towards a pulley 2 m away. As a particle, the model predicts P stops after 1.97 m, just short of the pulley (jun2023 11(c)). But a real block's front face is about 0.05 m ahead of its centre, and the pulley has a radius, so the front of P can reach the pulley even though the 'point' stops 0.03 m short. The neglected dimensions explain the discrepancy.",
"derivation": [
  "Step 1: identify what the model throws away: size, shape, rotation, the spread of forces over the body.",
  "Step 2: decide when that matters: when distances in the problem are comparable to the body's size; when the body could roll or tip.",
  "Step 3: state the effect: e.g. positions are measured to a point, so a real body's edge is nearer than the model says.",
  "Step 4: in exam answers, name the specific factor relevant to the scenario."
],
"statement": "Particle: a point mass; size and rotation ignored; all forces act at a single point.",
"beyond_as": [
  "⚠ For extended bodies, moments (A-level Year 2) and, beyond A-level, rotational dynamics are needed. A rolling ball and a sliding block of the same mass accelerate differently down a slope.",
  "⚠ The model is better when the object is small compared with distances moved."
],
"history": "Newton's Principia proved that a uniform sphere attracts as if all its mass were at its centre (the 'shell theorem'), which is why the Earth and planets can be treated as particles in gravitation.",
"uses": [
  "Explain why a prediction fails in reality using the neglected dimensions (template mechanics-model-assumptions)."
],
"working": {
  "what_examiners_expect": [
    "One factor, specific to the situation, e.g. 'the dimensions of P (or the pulley) have been ignored'.",
    "If several factors are given, every one must be acceptable."
  ],
  "mark_lines": [
    ml("A relevant modelling factor, e.g. dimensions of P or of the pulley neglected", "B1", "Explains why P actually reaches the pulley.", 2, "jun2023", "11(d)")
  ],
  "accepted_alternatives": [
    "Friction not constant; string not light, or not inextensible / elastic; even 'friction' alone (jun2023 11(d))."
  ],
  "refused": [
    "'Surface smooth', 'air resistance', 'particle smooth', 'friction on the pulley' (jun2023 11(d) reject).",
    "A list containing one wrong factor."
  ],
  "dr": None
},
"worked_example": {
  "question": "A block P is modelled as a particle sliding on a rough table towards a pulley 2 m away. The model predicts P stops 1.97 m from its start. In reality P reaches the pulley. Give one factor in the modelling that could explain this.",
  "lines": [
    wl("The block's dimensions are ignored: as a particle its position is a single point, but the real front edge is ahead of that point, so the block can reach the pulley although the model's point stops 0.03 m short.", "B1", "Specific, relevant factor with its effect.")
  ],
  "answer": "P's dimensions (or the pulley's size) are neglected in the particle model."
},
"traps": [
  "Vague 'other forces'.",
  "Factors that would make P go less far (air resistance) when the question asks why it went further.",
  "Listing several factors, one of them wrong."
],
"reasoning_checks": [
  rc("In the jun2023 situation, why does 'air resistance' not explain P reaching the pulley?", "Air resistance would slow P more, making it stop sooner. It cannot explain P going further than predicted."),
  rc("When is treating a car as a particle reasonable, and when not?", "Reasonable for its motion along a 1 km road (size ≪ distance); not for whether it tips over on a bend or how it parks in a 5 m space."),
  rc("A ball is modelled as a particle falling from 20 m. Name one consequence of ignoring its size.", "It cannot spin, so effects such as the Magnus force are absent; and its height is measured to a point, so 'hits the ground' is when the centre reaches the ground, not the bottom of the ball.")
],
"questions": 1
})

# ---------------------------------------------------------------- M-string-pulley
ITEMS.append({
"id": "M-string-pulley",
"name": "Light inextensible string, smooth pulley",
"premises": [
  P("'Light' means the string's mass is negligible (modelled as 0).", C),
  P("'Inextensible' means its length cannot change.", C),
  P("'Smooth pulley' means no friction between string and pulley (and the pulley's own mass and rotation are ignored).", C),
  P("Newton's second law applies to any piece of string: (tension at one end) − (tension at the other) = (mass of piece) × a.", R)
],
"concrete_case": "4 kg and 6 kg particles hang over a smooth pulley on a light inextensible string. 6g − T = 6a and T − 4g = 4a; adding: 2g = 10a, a = 1.96 m s⁻², T = 4(9.8 + 1.96) = 47.04 N (check: 6(9.8 − 1.96) = 47.04 ✓). The pulley is pulled down by 2T = 94.08 N, which is less than the total weight 98 N, because the system's centre of mass is accelerating downward.",
"derivation": [
  "Step 1 (light ⇒ same tension): for a piece of string of mass m, T₁ − T₂ = ma. If m = 0, T₁ = T₂ for any a. So a light string has one tension along its length.",
  "Step 2 (smooth pulley ⇒ same tension both sides): with no friction, nothing along the string changes the tension where it passes over the pulley.",
  "Step 3 (inextensible ⇒ same acceleration): if one end moves Δx, the other moves Δx (the length is fixed). Differentiating twice, speeds and accelerations have equal magnitudes.",
  "Step 4 (consequences of relaxing each): extensible → accelerations not equal in magnitude or not constant; pulley not smooth → tension different on the two sides; string not light → tension varies along the string.",
  "Step 5 (force on pulley): the string presses on the pulley with the vector sum of the tensions on both sides: 2T if both parts are vertical."
],
"statement": "Light: same tension throughout. Inextensible: same magnitude of acceleration for connected particles. Smooth pulley: tension the same on both sides.",
"beyond_as": [
  "⚠ A real pulley has mass and must be turned; then the tensions on the two sides differ even without friction (moment of inertia, beyond A-level).",
  "⚠ Elastic strings (Hooke's law) appear in Further Mathematics mechanics."
],
"history": "Atwood's machine (1784) relied on exactly these idealisations; its accuracy was limited by pulley friction and inertia, which later versions reduced with light wheels on friction-reducing bearings.",
"uses": [
  "Use equal tension and acceleration in pulley problems (template connected-particles-pulley).",
  "State the effect of relaxing an assumption (template mechanics-model-assumptions).",
  "Suggest a refinement of the model (template mechanics-model-assumptions)."
],
"working": {
  "what_examiners_expect": [
    "When asked about a relaxed assumption, refer precisely to the quantity affected: 'the accelerations would not be equal in magnitude', 'the tension would not be the same throughout the string'.",
    "Refinements should change the mathematical model (e.g. 'include friction at the pulley'), not the physical set-up ('use a stronger string').",
    "In calculations, use one T and one a per string."
  ],
  "mark_lines": [
    ml("Accelerations of P and Q would not be equal in magnitude (or not constant)", "B1", "Effect of an extensible string.", 2, "jun2024", "10(d)"),
    ml("Tension would not be the same throughout the string", "B1", "Effect of a rough pulley.", 2, "jun2025", "11(c)"),
    ml("Valid improvement, e.g. include friction at the pulley or variable resistance", "B1", "A change to the model.", 2, "jun2019", "11(f)"),
    ml("Any valid factor, e.g. air resistance, pulley friction, string not light/inextensible", "B1", "Why Q travels less than predicted.", 2, "jun2022", "12(d)"),
    ml("Relevant factor: dimensions of P or the pulley neglected", "B1", "Why P actually reaches the pulley.", 2, "jun2023", "11(d)"),
    ml("T − 3g = 3a and 5g − T = 5a", "A1", "Same T and a either side of a smooth pulley.", 2, "jun2018", "10(i)")
  ],
  "accepted_alternatives": [
    "'Acceleration not constant / variable' or 'one ball accelerates more than the other' (jun2024 10(d)).",
    "Friction at pulley, string not light or inextensible, particles not points, wind (jun2022 12(d))."
  ],
  "refused": [
    "'Accelerations greater' or 'lower' (jun2024 10(d) reject).",
    "'Tension increases/decreases' (jun2025 11(c) report).",
    "'Stronger string', 'higher pulley', 'smooth surface' as improvements (jun2019 11(f) report).",
    "'More accurate value of g' for why Q travels less (jun2022 12(d) reject)."
  ],
  "dr": None
},
"worked_example": {
  "question": "Particles of mass 4 kg and 6 kg are connected by a light inextensible string over a smooth fixed pulley and released from rest. (a) Find the acceleration and the tension. (b) Find the force exerted by the string on the pulley. (c) State how your answer to (a) would change if the pulley were not smooth.",
  "lines": [
    wl("6 kg: 6g − T = 6a; 4 kg: T − 4g = 4a", "M1", "N2L for each particle; same T (light, smooth) and same a (inextensible)."),
    wl("Add: 2g = 10a ⇒ a = 1.96 m s⁻²", "A1", "Acceleration."),
    wl("T = 4(g + 1.96) = 47.04 N", "A1", "Tension."),
    wl("Force on pulley = 2T = 94.08 N downwards", "B1", "Both string parts pull down on the pulley."),
    wl("Not smooth: the tensions on the two sides would differ, so a single T cannot be used (and the acceleration would be smaller)", "B1", "Effect stated in terms of tension.")
  ],
  "answer": "(a) 1.96 m s⁻², 47.04 N; (b) 94.08 N; (c) tension not the same on both sides."
},
"traps": [
  "Saying 'tension increases' instead of 'tension not the same throughout'.",
  "Saying 'acceleration decreases' for an extensible string instead of 'not equal in magnitude'.",
  "Giving physical changes instead of model refinements.",
  "Force on pulley as T."
],
"reasoning_checks": [
  rc("Prove that a light string has the same tension at both ends even when accelerating.", "N2L on the string: T₁ − T₂ = m_string × a = 0 × a = 0, so T₁ = T₂."),
  rc("Why is the force on the pulley (94.08 N) less than the total weight (98 N) in the example?", "Take the two particles and the string as one system. External forces: total weight 98 N down and the pulley's push 2T = 94.08 N up. The 6 kg particle accelerates down at 1.96 m s⁻² and the 4 kg particle up at 1.96 m s⁻², so the net downward (mass × acceleration) is 6(1.96) − 4(1.96) = 3.92 N, which equals 98 − 94.08. More mass accelerates down than up, so the support force is less than the weight."),
  rc("If the string could stretch, which of 'same tension' and 'same acceleration' fails first, and why?", "Same acceleration fails: stretching changes the length, so the two ends need not move by the same amount. Tension can still be the same along a light stretchy string.")
],
"questions": 11
})

# ---------------------------------------------------------------- M-smooth-rough
ITEMS.append({
"id": "M-smooth-rough",
"name": "Smooth and rough surfaces",
"premises": [
  P("A smooth surface is modelled as exerting no friction: the contact force is entirely perpendicular to the surface (normal reaction only).", C),
  P("A rough surface can exert friction, a force along the surface opposing the motion or the tendency to move.", D),
  P("For a body at rest on a rough surface, friction takes whatever value (up to a limit) is needed to keep it at rest; this value comes from the equilibrium equations.", R),
  P("At AS, friction is given as a value (or a 'resistance') or found from equilibrium; the law F ≤ μR is not used.", C)
],
"concrete_case": "A 4 kg block on a horizontal surface is pulled by a horizontal 20 N force. Smooth: a = 20/4 = 5 m s⁻². Rough with friction 6 N: a = (20 − 6)/4 = 3.5 m s⁻². If the pull is only 3 N and the block stays at rest, friction is exactly 3 N (not 6 N): friction only provides what is needed, up to its maximum.",
"derivation": [
  "Step 1: decide smooth or rough from the wording ('smooth', 'rough', 'resistance').",
  "Step 2: if rough, draw friction along the surface, opposite to the direction the body moves or would move.",
  "Step 3: if the body is at rest, find friction from equilibrium (it can be less than its maximum).",
  "Step 4: if moving, use the given friction/resistance in N2L.",
  "Step 5 (between two strings): the direction of the tendency to move is towards the side with the larger tension."
],
"statement": "Smooth: no friction. Rough: friction along the surface opposing (tendency to) motion; at rest it equals what equilibrium needs.",
"beyond_as": [
  "⚠ No real surface is smooth; 'smooth' means friction is small enough to ignore.",
  "⚠ The model F ≤ μR, with F = μR when sliding (Coulomb, 1785), is A-level Year 2; it is itself an empirical approximation, as μ varies with speed, temperature and surface condition."
],
"history": "Leonardo da Vinci (c. 1500) and Guillaume Amontons (1699) found that friction is roughly proportional to the normal force and independent of contact area; Charles-Augustin de Coulomb (1785) distinguished static and kinetic friction.",
"uses": [
  "Forces on a particle on a rough table between two strings (template connected-particles-pulley).",
  "Friction value with justification from tensions (template connected-particles-pulley)."
],
"working": {
  "what_examiners_expect": [
    "Friction drawn once, opposing the tendency to move.",
    "Its value from the equilibrium of the forces actually present, with a justification referring to those forces.",
    "No F = μR at AS."
  ],
  "mark_lines": [
    ml("B: weight, normal reaction, T_BC (right), T_AB (left), friction towards P", "B1", "Friction direction opposes the tendency to move towards C.", 2, "jun2025", "11(d)"),
    ml("Friction = g N since F = T_BC − T_AB = 3g − 2g", "B1", "Value justified by the tensions (or weights).", 2, "jun2025", "11(e)")
  ],
  "accepted_alternatives": [
    "A single contact force in the correct direction (jun2025 11(d)).",
    "Justification via the weights of the other particles (jun2025 11(e))."
  ],
  "refused": [
    "F = μR (jun2025 11(d)).",
    "4.9 N carried from the earlier moving situation (jun2025 11(e) report).",
    "Friction drawn in both directions (jun2025 11(d) report)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A block of mass 4 kg is on a horizontal surface and is pulled by a horizontal force of 20 N. (a) Find its acceleration if the surface is smooth. (b) Find its acceleration if the surface is rough and friction of 6 N acts. (c) The pulling force is reduced to 3 N and the block remains at rest on the rough surface. State the friction force.",
  "lines": [
    wl("(a) Smooth ⇒ no friction: 20 = 4a ⇒ a = 5 m s⁻²", "B1", "N2L with no friction."),
    wl("(b) 20 − 6 = 4a", "M1", "Friction opposes motion."),
    wl("a = 3.5 m s⁻²", "A1", "Acceleration."),
    wl("(c) At rest ⇒ equilibrium: friction = 3 N, opposite to the pull", "B1", "Friction only as large as needed.")
  ],
  "answer": "(a) 5 m s⁻²; (b) 3.5 m s⁻²; (c) 3 N"
},
"traps": [
  "Assuming friction always has its maximum value.",
  "Friction in the same direction as motion.",
  "Using a friction value from a different situation in the same question."
],
"reasoning_checks": [
  rc("Why must static friction be able to take different values?", "If it always had one fixed value, a small pull would be overpowered and the block would accelerate backwards, which never happens. Friction adjusts to balance the pull, up to a maximum."),
  rc("In jun2025, B (on a rough table) is held between A (2 kg) and C (3 kg) hanging on opposite sides, at rest. Why is the friction g and not 4.9 N?", "At rest, T_AB = 2g and T_BC = 3g. Equilibrium of B: friction = 3g − 2g = g. The 4.9 N came from a different (moving) situation."),
  rc("What changes in the equations of a connected-particle problem if the table is described as smooth instead of rough?", "The friction term disappears from the table-particle's horizontal N2L equation; the vertical equation (R = mg) is unchanged.")
],
"questions": 2
})

# ---------------------------------------------------------------- M-air-resistance
ITEMS.append({
"id": "M-air-resistance",
"name": "Ignoring air resistance and constant g",
"premises": [
  P("Air resistance (drag) is a force opposing motion through air; it increases with speed.", R),
  P("Standard AS assumption: air resistance is ignored, so a freely moving body has acceleration g downward only.", C),
  P("Standard AS assumption: g is constant (9.8 m s⁻²) over the motion.", C),
  P("A model's predictions are compared with reality; a factor that explains a discrepancy must change the prediction in the observed direction.", C)
],
"concrete_case": "A ball is dropped from 20 m. Model (no air resistance, g = 9.8): t = √(2 × 20/9.8) = 2.02 s, impact speed √(2 × 9.8 × 20) = 19.8 m s⁻¹. With air resistance the downward resultant is less than mg, so the acceleration is less than 9.8: the ball takes longer than 2.02 s and lands slower than 19.8 m s⁻¹. A feather (large drag compared with its weight) differs from the model hugely; a steel ball hardly at all.",
"derivation": [
  "Step 1: with drag D upward on a falling body, N2L gives mg − D = ma, so a = g − D/m < g.",
  "Step 2: a smaller acceleration means lower speeds at each time and a shorter distance in a given time: the body takes longer to fall and lands slower; a thrown-up body reaches a lower height.",
  "Step 3: D/m is small for dense compact objects, so the model fits them well.",
  "Step 4: g varies slightly with height and latitude; over a few metres the change is negligible (about 3 × 10⁻⁶ of g per metre).",
  "Step 5: in exam answers, pick the factor whose effect matches the observed discrepancy (e.g. Q travels less than predicted: air resistance fits)."
],
"statement": "AS models ignore air resistance and take g constant; real air resistance reduces accelerations, so real objects go less far and land later and slower than predicted.",
"beyond_as": [
  "⚠ Drag is roughly proportional to v for small, slow objects and to v² for most everyday speeds; a falling object approaches a terminal velocity where drag equals weight (e.g. about 55 m s⁻¹ for a skydiver).",
  "⚠ g decreases with height as GM/r² and varies with latitude (about 9.78 to 9.83 m s⁻²)."
],
"history": "Galileo realised that air resistance hides the equal acceleration of all falling bodies, and argued from motion in denser and denser media towards the vacuum case. Robert Boyle (1660s) used his air pump to show a feather and a coin falling together in an evacuated tube.",
"uses": [
  "Give a factor explaining why a particle travels less than predicted (template mechanics-model-assumptions)."
],
"working": {
  "what_examiners_expect": [
    "A single, relevant factor (e.g. air resistance) whose effect is in the right direction for the discrepancy described.",
    "If several factors are given, all must be valid."
  ],
  "mark_lines": [
    ml("Any valid factor, e.g. air resistance", "B1", "Explains why Q travels less than predicted.", 2, "jun2022", "12(d)")
  ],
  "accepted_alternatives": [
    "Friction at the pulley; string not light or not inextensible; particles not points; wind (jun2022 12(d))."
  ],
  "refused": [
    "'More accurate value of g' (jun2022 12(d) reject).",
    "Air resistance as the explanation when the body went further than predicted (jun2023 11(d) reject)."
  ],
  "dr": None
},
"worked_example": {
  "question": "A ball is dropped from rest from a height of 20 m. (a) Using a model with no air resistance and g = 9.8 m s⁻², find the time to reach the ground and the speed on impact. (b) The ball actually takes longer to land. Give a reason and state how the impact speed compares with (a).",
  "lines": [
    wl("s = ½gt²: 20 = 4.9t² ⇒ t = √(20/4.9) = 2.02 s", "M1", "suvat with u = 0, a = g."),
    wl("t ≈ 2.02 s", "A1", "Time."),
    wl("v² = 2gs = 2(9.8)(20) = 392 ⇒ v ≈ 19.8 m s⁻¹", "A1", "Impact speed."),
    wl("Air resistance acts upward, so a < g: the ball takes longer and lands at less than 19.8 m s⁻¹", "B1", "Factor whose effect matches the observation.")
  ],
  "answer": "(a) 2.02 s, 19.8 m s⁻¹; (b) air resistance: slower impact than 19.8 m s⁻¹."
},
"traps": [
  "Choosing a factor that would change the prediction in the wrong direction.",
  "'Use a more accurate g' (changes predictions by far less than the discrepancy).",
  "Listing several factors with one wrong."
],
"reasoning_checks": [
  rc("A model predicts a ball thrown up at 15 m s⁻¹ rises 11.5 m. Will the real ball rise higher or lower, and why?", "Lower. On the way up both weight and air resistance act downward, so the deceleration exceeds g and the ball stops sooner. (Model height 15²/19.6 ≈ 11.5 m.)"),
  rc("Estimate the change in g between the ground and 10 m up, using g ∝ 1/r² with r ≈ 6.4 × 10⁶ m. Is ignoring it reasonable?", "Fractional change ≈ 2 × 10/(6.4 × 10⁶) ≈ 3 × 10⁻⁶, i.e. about 0.00003 m s⁻². Negligible compared with air resistance effects."),
  rc("Why does air resistance matter more for a feather than a steel ball of the same size?", "Drag depends on size, shape and speed, not on mass. a = g − D/m; the feather's tiny mass makes D/m large, so its acceleration falls well below g.")
],
"questions": 1
})
