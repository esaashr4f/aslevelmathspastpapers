
# Lessons 5-8
def ev(p, s, q): return {"paper": p, "slug": s, "q": q}
L = []

L.append({
"id": "integral-unknown",
"title": "Integration with an unknown: turn every condition into an equation",
"organising_idea": "Integrating leaves something unknown: the constant c, a coefficient a, or a limit a. Every piece of information in the question — a point on the curve, the value of a definite integral, a gradient, a stationary point — is exactly one equation. Count the unknowns, write that many equations, solve them.",
"spot": [
 "'dy/dx = … and the curve passes through (6, 20)': the point fixes c.",
 "'∫₀⁵ (ax² − 2x + 4) dx = 45': an unknown coefficient inside a definite integral.",
 "'The area is 45; find a' or '∫₄ᵃ … dx = 7': an unknown limit, usually leading to a hidden quadratic.",
 "Two points with an unknown, e.g. (2, a) and (3, 2a): two equations for c and a (P1 jun2026 8).",
 "Two conditions of different kinds: a minimum at x = 2 (differentiate) and an area of 48 (integrate) — two equations for a and b (P2 jun2024 6, P2 jun2022 8(b)).",
 "Kinematics: v from a with 'v = 2 when t = 1', or a distance of 297 m between two times fixing k (P2 jun2023 10(a), P2 nov2021 12)."
],
"why_it_works": [
 "Concrete case: dy/dx = 2x. The curves y = x², y = x² + 1, y = x² − 7 all have this gradient everywhere: they are the same parabola shifted up or down. 'Passes through (1, 5)' picks one: 5 = 1 + c, so c = 4.",
 "Premise 1 (established result): if two functions have the same derivative everywhere on an interval, they differ by a constant. (Their difference has gradient 0 everywhere, so it never changes.) Hence every antiderivative of f is F(x) + c.",
 "Premise 2 (established result, the fundamental theorem of calculus): ∫ₐᵇ f(x) dx = F(b) − F(a), where F′ = f. The c cancels: (F(b) + c) − (F(a) + c). So definite integrals never need + c, and the result is a number (or an expression in the unknowns).",
 "Step: an unknown coefficient comes out of the integral linearly: ∫₀⁵ ax² dx = a × 125/3. So 'integral = number' is a linear equation in a.",
 "Step: an unknown limit enters through F(a), so the equation has whatever shape F has — with √x or x^(1/3) terms it is usually a quadratic in √a or a^(2/3): the hidden-quadratic lesson then takes over.",
 "Premise 3 (established result): n unknowns need n independent equations. One point fixes c; a curve with c and a needs two conditions; a, b and c need three.",
 "Hidden premise for area conditions: the integral equals the area only where the curve is above the axis. If the region is below the axis, the integral equals −(area). In P2 jun2024 6 the region of area 48 was below the axis, so the equation was ∫₀² y dx = −48.",
 "Provenance: Newton called antiderivatives 'fluents' and Leibniz introduced the ∫ sign (a long S for 'summa') in 1675; the '+ c' is the family of fluents with the same fluxion."
],
"method": [
 {"step": 1, "do": "List the unknowns (c, a, b, k, a limit).", "why": "Tells you how many equations you need before you start."},
 {"step": 2, "do": "Integrate (index form first). For an indefinite integral write + c; for a definite one write the bracket [F(x)] with the limits.", "why": "+ c is required ('+ c must be included', P1 jun2024 6); limits go into the integrated expression, not the integrand (P1 jun2025 2)."},
 {"step": 3, "do": "Turn each piece of information into an equation, and say which condition each comes from.", "why": "'List each given condition as an equation' was the examiners' fix for P2 jun2022 8(b)."},
 {"step": 4, "do": "Solve: linear, simultaneous, or a quadratic (in a, √a or a^(2/3)), with working; reject impossible roots.", "why": "DR often applies; the final A1 can depend on the rejection (P2 jun2023 8)."},
 {"step": 5, "do": "Answer what is asked: the full equation 'y = …', the coordinates, the value of a (not √a).", "why": "'y =' was required (P2 nov2021 6(b), P1 jun2022 5(a)); giving √a = 7/3 instead of a lost the A1 (P2 jun2023 8)."}
],
"worked": [
 {"question": "Given that ∫₀³ (kx² − 4x + 1) dx = 12, find the value of the constant k. [3]",
  "lines": [
   {"text": "∫(kx² − 4x + 1) dx = kx³/3 − 2x² + x", "mark": "M1", "why": "Power rule term by term; k is just a constant multiplier."},
   {"text": "[kx³/3 − 2x² + x]₀³ = (9k − 18 + 3) − 0 = 9k − 15", "mark": "M1", "why": "Upper limit minus lower limit, substituted into the integral, not the integrand."},
   {"text": "9k − 15 = 12, so k = 3", "mark": "A1", "why": "A linear equation in k."}
  ],
  "answer": "k = 3"},
 {"question": "In this question you must show detailed reasoning. The gradient of the curve C is given by dy/dx = 4x − 3. C passes through the points (1, p) and (2, 3p). Find the equation of C, and the coordinates of the points where C meets the line y = x + 5. [7]",
  "lines": [
   {"text": "y = 2x² − 3x + c", "mark": "M1", "why": "Integrate the gradient; + c is essential."},
   {"text": "(1, p): p = 2 − 3 + c = c − 1. (2, 3p): 3p = 8 − 6 + c = c + 2", "mark": "M1", "why": "Two points give two equations in the two unknowns c and p."},
   {"text": "3(c − 1) = c + 2, so c = 5/2 (and p = 3/2). C: y = 2x² − 3x + 5/2", "mark": "A1", "why": "Eliminate p and solve; state the curve with 'y ='."},
   {"text": "2x² − 3x + 5/2 = x + 5", "mark": "M1", "why": "Where they meet, the y-values are equal."},
   {"text": "4x² − 8x − 5 = 0, so (2x − 5)(2x + 1) = 0", "mark": "M1", "why": "Multiply by 2 to clear the fraction, then factorise visibly (DR)."},
   {"text": "x = 5/2 or x = −1/2", "mark": "A1", "why": "Both roots."},
   {"text": "Points (5/2, 15/2) and (−1/2, 9/2)", "mark": "A1", "why": "y from the line: 5/2 + 5 and −1/2 + 5; paired as coordinates."}
  ],
  "answer": "y = 2x² − 3x + 5/2; (5/2, 15/2) and (−1/2, 9/2)"},
 {"question": "In this question you must show detailed reasoning. Find the exact value of a, where a > 1, such that ∫₁ᵃ (1/√x + 1) dx = 4. [6]",
  "lines": [
   {"text": "∫(x^(−1/2) + 1) dx = 2x^(1/2) + x", "mark": "M1", "why": "1/√x = x^(−1/2), which integrates to x^(1/2)/(1/2) = 2x^(1/2)."},
   {"text": "(2√a + a) − (2 + 1) = 4, so a + 2√a − 7 = 0", "mark": "M1", "why": "Substitute the limits and equate to 4."},
   {"text": "Let u = √a: u² + 2u − 7 = 0, so u = (−2 ± √32)/2 = −1 ± 2√2", "mark": "M1", "why": "A quadratic in √a, solved with the formula."},
   {"text": "u = −1 − 2√2 is rejected because √a ≥ 0", "mark": "B1", "why": "Explicit rejection."},
   {"text": "√a = 2√2 − 1", "mark": "A1", "why": "The surviving root."},
   {"text": "a = (2√2 − 1)² = 8 − 4√2 + 1 = 9 − 4√2", "mark": "A1", "why": "Square to get a itself, exact. (≈ 3.34, which is > 1.)"}
  ],
  "answer": "a = 9 − 4√2"}
],
"variations": [
 "Find the curve from dy/dx and one point (P1 jun2022 5(a)); then a definite integral of it in terms of p (P1 jun2022 5(b)).",
 "Curve from the gradient, then where it meets a line (P1 jun2024 6, P1 jun2026 8 with two points (2, a), (3, 2a)).",
 "Unknown coefficient inside a definite integral (P1 jun2025 2).",
 "Unknown limit with fractional powers giving a quadratic in √a or a^(2/3) (P2 jun2023 8, P2 jun2018 8).",
 "Unknown limit beyond a root, area of a region below and above the axis (P2 jun2019 7, P2 jun2025 7(b)); see the areas lesson.",
 "Two unknowns from two different conditions: minimum point plus area (P2 jun2024 6); area plus tangent gradient (P2 jun2022 8(b)).",
 "Integrating twice from d²y/dx², with two constants (P2 nov2021 6(b)).",
 "Kinematics: constant of integration from a velocity condition (P2 jun2023 10(a)); k from a distance (P2 nov2021 12)."
],
"traps": [
 {"wrong": "Leaving out + c and then finding the wrong curve.", "right": "Integrate to −x² + c and use (4, −13) to get c = 3; + c had to be seen.", "evidence": ev(1, "jun2024", "6")},
 {"wrong": "Substituting the limits into the integrand ax² − 2x + 4 instead of into the integral.", "right": "Integrate first: [ax³/3 − x² + 4x]₀⁵ = 125a/3 − 5 = 45.", "evidence": ev(1, "jun2025", "2")},
 {"wrong": "Setting the integral equal to +48 for a region below the x-axis.", "right": "Below the axis the integral is negative: ∫₀² y dx = −48.", "evidence": ev(2, "jun2024", "6")},
 {"wrong": "Giving √a = 7/3 as the answer, or keeping √a = −5.", "right": "Reject √a = −5 explicitly, then square: a = 49/9.", "evidence": ev(2, "jun2023", "8")},
 {"wrong": "Integrating twice with only one constant.", "right": "Each integration adds a constant: dy/dx = … + c₁, y = … + c₁x + c₂; two conditions find both.", "evidence": ev(2, "nov2021", "6(b)")},
 {"wrong": "Writing the curve without 'y =' (just an expression).", "right": "The equation of a curve is 'y = x³/3 − 3x²/2 + 2'.", "evidence": ev(1, "jun2022", "5(a)")},
 {"wrong": "Differentiating the given gradient instead of integrating it.", "right": "The gradient is dy/dx; to get y you integrate.", "evidence": ev(1, "jun2022", "5(a)")}
],
"exam_technique": [
 "'Determine' and DR mean the working for c must be shown: P1 jun2022 5(a) gave only a special case for a correct curve with no working for c.",
 "Write each condition as its own equation with a label ('from (2, 3p): …'); method marks are attached to forming each equation.",
 "In the solving stage the last method mark is often dependent on all the earlier M marks (P2 jun2023 8, P2 jun2018 8): a wrong integral can sink the rest, so check the integration by differentiating.",
 "Final answers: the full equation with 'y =', coordinates as pairs, the variable asked for, exact if asked.",
 "If you cannot do the integration, write the equations you would form in terms of F(a) — dependent marks are lost, but independent B marks (like a rejection) may still be available."
],
"reasoning_checks": [
 {"question": "dy/dx = 6x, and the curve passes through (1, 5) and (2, 14). Is this information consistent? What if the second point were (2, 15)?", "answer": "y = 3x² + c; (1, 5) gives c = 2, so y(2) = 12 + 2 = 14: consistent. With (2, 15) no curve fits: two conditions for one unknown can contradict each other. That is why the number of conditions in a question matches the number of unknowns."},
 {"question": "Why does a definite integral such as ∫₂⁵ f(x) dx never need + c?", "answer": "(F(5) + c) − (F(2) + c) = F(5) − F(2): the constant appears in both terms and cancels."},
 {"question": "∫₀ᵃ (2x − 4) dx = 0 with a > 0. Find a and explain the answer using areas.", "answer": "[x² − 4x]₀ᵃ = a² − 4a = 0, so a = 0 or a = 4, and a > 0 gives a = 4. From 0 to 2 the line is below the axis (a triangle of area 4, integral −4); from 2 to 4 it is above (area 4, integral +4). The signed areas cancel."}
]
})

L.append({
"id": "area-roots",
"title": "Areas: find the roots first, then integrate piece by piece",
"organising_idea": "A definite integral measures signed area: area above the x-axis counts positive, area below counts negative. So before integrating for an area, find where the curve crosses the axis (factorise), split the interval at those roots, and add the sizes of the pieces. Distance travelled from a velocity works in exactly the same way, split where v = 0.",
"spot": [
 "'Find the total area enclosed between the curve and the x-axis.'",
 "A cubic or quadratic that is factorised, or that you can factorise, with a shaded region on both sides of the axis.",
 "A sketch where one region is above and one below the axis.",
 "'Distance travelled' when the velocity changes sign; 'distance' versus 'displacement'.",
 "An area made of a curve plus a triangle or trapezium under a straight line (P2 nov2021 8(c)).",
 "An area given as a number with an unknown limit (P2 jun2019 7, P2 jun2025 7(b))."
],
"why_it_works": [
 "Concrete case: y = x³ − 4x = x(x − 2)(x + 2). The region between −2 and 0 is above the axis, the region between 0 and 2 is below, and by symmetry they are the same size. ∫₋₂² (x³ − 4x) dx = 0, but the enclosed area is 4 + 4 = 8 (P1 jun2023 5).",
 "Premise 1 (definition): ∫ₐᵇ f(x) dx is the limit of the sums Σ f(xᵢ)δx of thin strips of width δx. The height f(xᵢ) is signed, so a strip below the axis contributes a negative amount.",
 "Consequence: the integral over a region entirely below the axis equals −(its area).",
 "Premise 2 (established result): ∫ₐᶜ f dx = ∫ₐᵇ f dx + ∫ᵇᶜ f dx. Splitting at the roots lets you take the size of each piece separately.",
 "Kinematics (established result): displacement = ∫v dt, which is signed; distance = ∫|v| dt, which is not. Splitting at v = 0 is the same operation as splitting at a root.",
 "Provenance: Newton and Leibniz (1660s–1680s) linked area to antiderivatives; Riemann (1854) gave the strip-sum definition used above, which is what makes 'signed area' precise.",
 "⚠ Area between a curve and a line: integrate (upper − lower) over an interval where they do not swap. At AS this is usually set as 'area under the curve' plus or minus a triangle or trapezium, which is the same thing."
],
"method": [
 {"step": 1, "do": "Find the roots in the interval (factorise; use the factor theorem for a cubic). Under DR show the factorisation.", "why": "'Roots with no working' and 'roots not stated' were listed errors (P1 jun2023 5)."},
 {"step": 2, "do": "Sketch, or decide from the factor signs, which pieces are above and which are below the axis.", "why": "Tells you which integrals will come out negative."},
 {"step": 3, "do": "Integrate once to F(x).", "why": "One antiderivative serves every piece."},
 {"step": 4, "do": "Evaluate each piece separately: F(root₂) − F(root₁), and so on.", "why": "A single integral across a root cancels regions (P1 nov2020 5(c): 'single integral from −3 to 4' refused)."},
 {"step": 5, "do": "For a negative piece write 'this region is below the x-axis, so its area is …' with the positive value.", "why": "'Changing a negative integral to positive without comment' and false statements like '−4 = 4' were criticised (P1 jun2023 5)."},
 {"step": 6, "do": "Add the sizes. For kinematics add the distances; the signed total is the displacement.", "why": "Subtracting instead of adding magnitudes was a listed error (P2 nov2020 10(c), P2 jun2023 10(c))."}
],
"worked": [
 {"question": "In this question you must show detailed reasoning. Find the total area enclosed between the curve y = x³ − 4x² + 3x and the x-axis. [6]",
  "lines": [
   {"text": "x³ − 4x² + 3x = x(x² − 4x + 3) = x(x − 1)(x − 3), so the curve meets the axis at x = 0, 1, 3", "mark": "B1", "why": "Roots by factorising: common factor x, then a quadratic."},
   {"text": "F(x) = x⁴/4 − 4x³/3 + 3x²/2", "mark": "M1", "why": "Integrate once."},
   {"text": "∫₀¹ y dx = F(1) − F(0) = 1/4 − 4/3 + 3/2 = 5/12", "mark": "A1", "why": "First region (above the axis, since y > 0 between 0 and 1)."},
   {"text": "∫₁³ y dx = F(3) − F(1) = (81/4 − 36 + 27/2) − 5/12 = −9/4 − 5/12 = −8/3", "mark": "A1", "why": "Second region, evaluated separately."},
   {"text": "The region from 1 to 3 is below the x-axis, so its area is 8/3", "mark": "M1", "why": "Say why the sign is dropped."},
   {"text": "Total area = 5/12 + 8/3 = 37/12", "mark": "A1", "why": "Add the sizes. (The single integral from 0 to 3 would give −9/4, which is not the area.)"}
  ],
  "answer": "37/12"},
 {"question": "A particle moves in a straight line with velocity v = t² − 5t + 4 m s⁻¹ for 0 ≤ t ≤ 5. Find the total distance it travels. [5]",
  "lines": [
   {"text": "v = (t − 1)(t − 4) = 0 at t = 1 and t = 4, where the direction changes", "mark": "B1", "why": "The particle reverses at each root, so split there."},
   {"text": "s(t) = t³/3 − 5t²/2 + 4t", "mark": "M1", "why": "Displacement is the integral of velocity."},
   {"text": "∫₀¹ v dt = 11/6, ∫₁⁴ v dt = −9/2, ∫₄⁵ v dt = 11/6", "mark": "A1", "why": "Each piece evaluated separately."},
   {"text": "Distance = 11/6 + 9/2 + 11/6", "mark": "M1", "why": "Add the magnitudes."},
   {"text": "= 49/6 ≈ 8.17 m (the displacement is only 11/6 − 9/2 + 11/6 = −5/6 m)", "mark": "A1", "why": "Distance, not displacement, was asked."}
  ],
  "answer": "49/6 m ≈ 8.17 m"}
],
"variations": [
 "Total area for a factorised cubic (P1 jun2023 5 with x³ − 4x; P1 nov2020 5(c) with roots −3, −1, 4).",
 "Region crossing the axis at a given root between fixed limits (P1 specimen 5(b)(ii), 4/x² − 1 from 1 to 5).",
 "Unknown limit with a region below and one above the axis (P2 jun2019 7, P2 jun2025 7(b)); an area equation with a negative integral (P2 jun2024 6).",
 "Curve plus trapezium under a normal line (P2 nov2021 8(c)).",
 "Area made of curve and powers with an unknown limit (P2 jun2018 8).",
 "Kinematics: total distance when v changes sign (P2 jun2022 11(c), P2 jun2023 10(c), P2 nov2020 10(c)); distance versus displacement from a v–t graph (P2 specimen 9(b))."
],
"traps": [
 {"wrong": "Integrating straight from −2 to 2 and getting 0 for the area.", "right": "Split at x = 0: the integrals are 4 and −4, so the area is 8.", "evidence": ev(1, "jun2023", "5")},
 {"wrong": "One integral from −3 to 4 (net area), or adding 8 + (−93.75).", "right": "Two integrals, 8 and −375/4; area = 8 + 375/4 = 407/4.", "evidence": ev(1, "nov2020", "5(c)")},
 {"wrong": "Integrating 4/x² − 1 from 1 to 5 in one go (0.8).", "right": "Split at the root x = 2: 1 + 9/5 = 2.8.", "evidence": ev(1, "specimen", "5(b)(ii)")},
 {"wrong": "Distance from 0 to 6 in one integral (36 m).", "right": "Split at t = 3, where v = 0: 117/4 + 261/4 = 94.5 m.", "evidence": ev(2, "jun2022", "11(c)")},
 {"wrong": "Subtracting the negative piece instead of adding its size.", "right": "Distance = 27/2 + 25/6 = 53/3 m, not 27/2 − 25/6.", "evidence": ev(2, "nov2020", "10(c)")},
 {"wrong": "Using limits 1 to a when the region starts at the second root x = 5.", "right": "Find the roots first; the region runs from 5 to a.", "evidence": ev(2, "jun2025", "7(b)")},
 {"wrong": "Integrating from 0 to 4 on a curve with 6/√x, which is undefined at 0.", "right": "Integrate only where the curve bounds the region (1 to 4) and add the trapezium.", "evidence": ev(2, "nov2021", "8(c)")}
],
"exam_technique": [
 "Under DR show the factorisation for the roots, each integral with its limits substituted, and a sentence explaining the sign change.",
 "Never write a false equality such as '−4 = 4'. Write 'area = 4' or '|−4| = 4'.",
 "Keep exact fractions until the end (37/12, 407/4); the schemes often say 'exact'.",
 "For a 'show that distance exceeds …' make the comparison explicit with numbers ('44 > 40'), or the E1 is lost (P2 specimen 9(b)).",
 "Some schemes give a special-case mark for the correct net integral even if you forgot to split (P2 nov2020 10(c)): write it down, but then split."
],
"reasoning_checks": [
 {"question": "Without integrating, explain why ∫₋₃³ x³ dx = 0. Then find the area between y = x³, the x-axis and the lines x = −3 and x = 3.", "answer": "x³ is odd: the curve for x < 0 is the curve for x > 0 rotated through 180° about the origin, so the region on the left is below the axis and the same size as the one on the right. The signed areas cancel. Area = 2∫₀³ x³ dx = 2 × 81/4 = 81/2."},
 {"question": "A particle has v = 4 − t m s⁻¹ for 0 ≤ t ≤ 6. Find its displacement and its distance travelled.", "answer": "s = 4t − t²/2. Displacement: s(6) = 24 − 18 = 6 m. It stops at t = 4, where s = 8. So it goes 8 m forward, then 8 − 6 = 2 m back: distance 10 m."},
 {"question": "f(x) = (x − 1)(x − 5). Is ∫₀⁶ f(x) dx the area between the curve and the axis from 0 to 6? Find both.", "answer": "No. F(x) = x³/3 − 3x² + 5x. The pieces are ∫₀¹ = 7/3, ∫₁⁵ = −32/3, ∫₅⁶ = 7/3. The integral is 7/3 − 32/3 + 7/3 = −6; the area is 7/3 + 32/3 + 7/3 = 46/3."}
]
})

L.append({
"id": "circle-line-discriminant",
"title": "Circles, lines and the discriminant",
"organising_idea": "Substituting a line into a circle (or a parabola) gives one quadratic in x, and each real root is one meeting point. So the discriminant b² − 4ac counts the meeting points: > 0 two, = 0 one (the line is a tangent), < 0 none. Completing the square turns an expanded circle equation into its centre and radius, and r² > 0 is itself a condition.",
"spot": [
 "'touches', 'is a tangent to', 'does not meet', 'for which values of m does the line meet the circle'.",
 "A circle in the expanded form x² + y² + ax + by + c = 0: complete the square first.",
 "'The circle has radius 5; find k' or 'find the two values of k' (r² equation).",
 "A tangent at a given point on a circle: the radius is perpendicular to it.",
 "Tangents from an outside point, or a line touching a parabola (P1 jun2023 8, P2 jun2018 5, P1 nov2021 9).",
 "'Interpret geometrically' a repeated root (P1 jun2022 7(b))."
],
"why_it_works": [
 "Premise 1 (definition): a circle is the set of points at a fixed distance r from a centre (a, b). Pythagoras on the horizontal and vertical differences gives (x − a)² + (y − b)² = r².",
 "Step: expanding gives x² + y² − 2ax − 2by + (a² + b² − r²) = 0. Completing the square reverses this: x² − 6x = (x − 3)² − 9, because (x − 3)² = x² − 6x + 9.",
 "Hidden premise: a square is never negative, so the number on the right after completing the square must be positive for a real circle: r² > 0. With an unknown constant this is a genuine condition (13 − k > 0 means k < 13).",
 "Premise 2: a point lies on both the line and the circle exactly when its coordinates satisfy both equations. Substituting y = mx + c into the circle gives one equation in x, a quadratic Ax² + Bx + C = 0; each real root gives one meeting point.",
 "Premise 3 (established result): Ax² + Bx + C = 0 has two, one (repeated) or no real roots according as B² − 4AC is > 0, = 0, < 0 (from the quadratic formula: the ± term is √(B² − 4AC)).",
 "Consequence: tangent ⇔ repeated root ⇔ B² − 4AC = 0. For a circle this is safe because a line that meets a circle at only one point cannot pass inside it.",
 "Premise 4 (established result, circle theorem): the tangent at a point is perpendicular to the radius to that point. Equivalent test: the distance from the centre to the line equals r. Both routes give the same answer; choose the shorter one.",
 "Provenance: Apollonius of Perga (c. 200 BCE) studied tangents to circles and conics geometrically; Descartes (1637) turned them into equations, which is where the 'repeated root' test comes from.",
 "⚠ For general curves 'meets once ⇔ tangent' fails (a line can cross a cubic once without touching it, or touch it and cross it elsewhere). For circles and parabolas, the shapes AS uses, it holds."
],
"method": [
 {"step": 1, "do": "Complete the square in x and in y separately; collect all constants on the right. Read off the centre and r².", "why": "Common errors: (y + k)² instead of (y + k/2)², and wrong constants (P1 jun2019 2)."},
 {"step": 2, "do": "If an unknown is in the constant, write r² = … > 0 (or = the given r²).", "why": "r² is the right-hand side, not r: '13 − k = 5' instead of 25 was the P2 jun2022 4 error."},
 {"step": 3, "do": "Substitute the line into the circle and expand every bracket.", "why": "Errors expanding (mx)² terms and sign errors in substitution were the main losses (P1 jun2022 7(a), P2 jun2018 5)."},
 {"step": 4, "do": "Collect into Ax² + Bx + C = 0 and write A, B, C (they may contain m or k).", "why": "The discriminant must contain only the unknown, not x (P1 jun2022 7(a) report)."},
 {"step": 5, "do": "Write the condition: B² − 4AC > 0, = 0, < 0, or ≥ 0 for 'meets'.", "why": "Using > instead of = for a tangent, or < instead of ≤, loses the A mark (P2 jun2018 5, P1 jun2022 7(a))."},
 {"step": 6, "do": "Solve for the unknown (often a quadratic inequality: sketch it) and interpret: repeated root ⇒ tangent; find the point of contact if asked.", "why": "'Link a repeated root or zero discriminant to the line being a tangent' (P1 jun2022 7(b))."}
],
"worked": [
 {"question": "In this question you must show detailed reasoning. The circle C has equation x² + y² − 6x + 4y + k = 0. (a) Find the centre of C and the set of values of k for which C is a circle. [3] (b) The line y = x − 1 is a tangent to C. Find k and the coordinates of the point of contact. [5]",
  "lines": [
   {"text": "(x − 3)² − 9 + (y + 2)² − 4 + k = 0", "mark": "M1", "why": "Complete the square in x and in y; half of −6 is −3, half of 4 is 2."},
   {"text": "(x − 3)² + (y + 2)² = 13 − k, so the centre is (3, −2)", "mark": "A1", "why": "Constants collected on the right."},
   {"text": "r² = 13 − k > 0, so k < 13", "mark": "B1", "why": "A real circle needs a positive r²."},
   {"text": "x² + (x − 1)² − 6x + 4(x − 1) + k = 0", "mark": "M1", "why": "Substitute the line into the circle."},
   {"text": "2x² − 4x + (k − 3) = 0", "mark": "A1", "why": "Expand and collect: x² + x² − 2x + 1 − 6x + 4x − 4 + k."},
   {"text": "Tangent, so a repeated root: (−4)² − 4(2)(k − 3) = 0", "mark": "M1", "why": "Discriminant = 0."},
   {"text": "16 − 8k + 24 = 0, so k = 5", "mark": "A1", "why": "Note 5 < 13, so C is a circle."},
   {"text": "2x² − 4x + 2 = 0, so 2(x − 1)² = 0, x = 1, y = 0: the point of contact is (1, 0)", "mark": "A1", "why": "The repeated root is the x-coordinate of the contact point. Check: (1 − 3)² + (0 + 2)² = 8 = 13 − 5."}
  ],
  "answer": "Centre (3, −2), k < 13; k = 5, contact at (1, 0)"},
 {"question": "In this question you must show detailed reasoning. Find the set of values of m for which the line y = mx meets the circle x² + y² − 8x + 12 = 0. [5]",
  "lines": [
   {"text": "x² + m²x² − 8x + 12 = 0", "mark": "M1", "why": "Substitute y = mx; (mx)² = m²x²."},
   {"text": "(1 + m²)x² − 8x + 12 = 0", "mark": "A1", "why": "A = 1 + m², B = −8, C = 12."},
   {"text": "Meets means real roots: (−8)² − 4(1 + m²)(12) ≥ 0", "mark": "M1", "why": "≥ includes the tangent cases, where the line still meets the circle."},
   {"text": "64 − 48 − 48m² ≥ 0, so m² ≤ 1/3", "mark": "A1", "why": "Simplify."},
   {"text": "−1/√3 ≤ m ≤ 1/√3", "mark": "A1", "why": "A quadratic inequality ≤: between the roots. (Check by geometry: centre (4, 0), r = 2, so the tangent from O makes angle 30° with the x-axis and tan 30° = 1/√3.)"}
  ],
  "answer": "−1/√3 ≤ m ≤ 1/√3"},
 {"question": "The point P(5, 1) lies on the circle (x − 2)² + (y + 3)² = 25. Find the equation of the tangent to the circle at P, in the form ax + by + c = 0. [4]",
  "lines": [
   {"text": "Check: (5 − 2)² + (1 + 3)² = 9 + 16 = 25, so P is on the circle", "mark": "", "why": "A one-line check prevents working with a wrong point."},
   {"text": "Gradient of the radius from (2, −3) to (5, 1) = 4/3", "mark": "M1", "why": "The radius to P is perpendicular to the tangent at P."},
   {"text": "Tangent gradient = −3/4", "mark": "M1", "why": "Negative reciprocal."},
   {"text": "y − 1 = −(3/4)(x − 5)", "mark": "M1", "why": "Line through P."},
   {"text": "3x + 4y − 19 = 0", "mark": "A1", "why": "Multiply by 4 and collect: 4y − 4 = −3x + 15."}
  ],
  "answer": "3x + 4y − 19 = 0"}
],
"variations": [
 "Centre and radius by completing the square, with a surd radius (P1 jun2025 3(b), P2 nov2021 7(a)).",
 "An unknown in the equation fixed by the radius (P1 jun2019 2: k = ±6; P2 jun2022 4: k = −12).",
 "Line through the origin meeting a circle: a range of gradients by the discriminant, then the tangent case interpreted (P1 jun2022 7).",
 "Tangent to a parabola by the discriminant (P2 jun2018 5; P1 nov2021 9, where the negative gradient is rejected).",
 "Circle from two tangents and their contact points: normals meet at the centre (P1 jun2018 8); circle from centre and a tangent line (P2 nov2020 6).",
 "Tangent at a given point on a circle (P1 specimen 2(b)); tangent then a triangle area (P2 nov2021 7(b)).",
 "Angle between two tangents from an outside point by right-angled trigonometry (P1 jun2023 8).",
 "Touching circles: centres 2r apart (P1 jun2024 8); chord bisected by the perpendicular from the centre (P2 jun2023 6(f)); a point on a circle via a vector with unknown k (P1 jun2026 4(b)(iii))."
],
"traps": [
 {"wrong": "Completing the square as (y + k)² and giving only k = 6.", "right": "(y + k/2)², so (x − 2)² + (y + k/2)² = k²/4 − 8 = 1, giving k = ±6: both values.", "evidence": ev(1, "jun2019", "2")},
 {"wrong": "Equating 13 − k to the radius 5.", "right": "The right-hand side is r²: 13 − k = 25, k = −12.", "evidence": ev(2, "jun2022", "4")},
 {"wrong": "Using a strict inequality for 'meets', losing the tangent cases.", "right": "Meets ⇔ b² − 4ac ≥ 0, giving −1/2 ≤ m ≤ 2.", "evidence": ev(1, "jun2022", "7(a)")},
 {"wrong": "Using b² − 4ac > 0 for a tangent.", "right": "A tangent is a repeated root: b² − 4ac = 0.", "evidence": ev(2, "jun2018", "5")},
 {"wrong": "Giving r = 10 when r² = 10, or 'radius 52' when r² = 52.", "right": "Write the circle with r² on the right, and the radius as √10.", "evidence": ev(2, "nov2020", "6")},
 {"wrong": "Assuming the outside point (0, 2) lies on the parabola, or keeping the negative gradient.", "right": "Use y = mx + 2, require a repeated root, then reject m = −5 because a positive gradient was asked.", "evidence": ev(1, "nov2021", "9")},
 {"wrong": "Writing (y − 4)² when the equation has no linear y term.", "right": "No y term means the centre's y-coordinate is 0: (x − 3)² + y² = 25.", "evidence": ev(1, "jun2025", "3(b)")}
],
"exam_technique": [
 "Detailed reasoning is common: show the completed squares, the substituted quadratic, the discriminant with numbers, and the solution of the inequality.",
 "Set notation or inequalities exactly as asked; for 'meets' use ≤ / ≥.",
 "A circle's equation in the requested form: (x − a)² + (y − b)² = r² with r² (not r), or the expanded form if asked (P1 jun2018 8 lost A1 for leaving the centre–radius form).",
 "When asked to 'interpret geometrically', use the words 'the line is a tangent to the circle' and say where (P1 jun2022 7(b)).",
 "Draw a sketch with the centre, radius and tangent marked; the P1 jun2023 8 report's fix was 'an accurate labelled diagram'."
],
"reasoning_checks": [
 {"question": "Is x² + y² + 4x − 2y + 9 = 0 a circle?", "answer": "(x + 2)² + (y − 1)² = 4 + 1 − 9 = −4. A sum of squares cannot be −4, so no point satisfies the equation: it is not a circle (it is the empty set)."},
 {"question": "For the circle (x − 4)² + y² = 4, find the gradients of the tangents from the origin using geometry only, and check them against the discriminant answer m = ±1/√3.", "answer": "The distance from O to the centre is 4 and the radius is 2. The radius meets the tangent at 90°, so the angle α between the tangent and the x-axis satisfies sin α = 2/4, α = 30°. Gradients ±tan 30° = ±1/√3, matching."},
 {"question": "The line y = 2x + c is a tangent to y = x². Find c in two ways.", "answer": "Discriminant: x² − 2x − c = 0 needs 4 + 4c = 0, so c = −1. Calculus: the gradient 2x = 2 at x = 1, so the contact point is (1, 1) and 1 = 2 + c gives c = −1. For a parabola both tests agree."}
]
})

L.append({
"id": "trig-equation-chain",
"title": "The trig equation chain: identity → quadratic → reject → symmetry → interval",
"organising_idea": "A trig equation is solved in a fixed chain. Use an identity to get one trig function. Solve the resulting (often quadratic) equation for that function. Reject values it cannot take. Use the calculator for one angle, then the graph's symmetry for all the others. Finally keep only the angles in the interval — after widening the interval if the angle is 2θ or 3x.",
"spot": [
 "cos²x together with sin x (or sin²x with cos x): use sin²x + cos²x = 1.",
 "tan x together with sin x or cos x: use tan x = sin x / cos x.",
 "sin²t = 0.25 or tan²x = 1/2: square root gives ± (two cases).",
 "A multiple angle: sin 2θ, tan 3p, cos(30x + 60)°: widen the interval first.",
 "'Hence solve' after 'show that … can be written as 3cos²x + 5cos x − 2 = 0'.",
 "A trig model in context, e.g. h = 15 − 14cos(kt)°: greatest/least values and 'for how long is h ≥ 20'.",
 "Triangle problems where one angle comes from sin or cos: the second (obtuse) solution and the sign of cos."
],
"why_it_works": [
 "Concrete case: 2sin²x + 5sin x − 3 = 0 (P1 jun2022 4(b)). With s = sin x it is (2s − 1)(s + 3) = 0, so sin x = 1/2 or sin x = −3. sin x = −3 is impossible. sin x = 1/2 gives 30° from the calculator and 150° from symmetry; in 0° ≤ x ≤ 360° there are no others.",
 "Premise 1 (definition): for an angle x, cos x and sin x are the coordinates of the point at angle x on the unit circle, measured anticlockwise from the positive x-axis; tan x = sin x / cos x.",
 "Premise 2 (established result): sin²x + cos²x = 1, which is Pythagoras on the unit circle (legs |cos x| and |sin x|, hypotenuse 1). It lets you replace cos²x by 1 − sin²x, turning a mixed equation into a quadratic in sin x.",
 "Premise 3 (from the definition): −1 ≤ sin x ≤ 1 and −1 ≤ cos x ≤ 1 for real x; tan x takes every real value. This is the reason for every rejection.",
 "Premise 4 (established result, symmetry): sin(180° − x) = sin x; cos(360° − x) = cos x; tan(180° + x) = tan x; and every function repeats every 360° (tan every 180°). The calculator gives only one 'principal value'; symmetry gives the rest.",
 "Multiple angles: if 0° ≤ θ < 180°, then 0° ≤ 2θ < 360°. Solve for the block 2θ over the widened interval, then divide by 2. Dividing first loses solutions (P2 nov2021 5(b)).",
 "Hidden premise in 'divide by sin x': dividing is only valid when sin x ≠ 0. Dividing loses the solutions with sin x = 0; factorise instead (P2 specimen 2, P1 nov2020 3(a)).",
 "Provenance: the identity sin²θ + cos²θ = 1 is Pythagoras (c. 500 BCE) in disguise; the sine function itself comes from Indian astronomy (Aryabhata, c. 500 CE), later 'sinus' in Latin translations.",
 "⚠ At AS the angles are in degrees. In Year 2 radians become the default; a calculator in radian mode gave wrong values and A0 in P2 jun2023 3(c)."
],
"method": [
 {"step": 1, "do": "Use an identity so that only one trig function of one angle remains (tan = sin/cos; sin² + cos² = 1). Write the identity you use.", "why": "M1 for each identity used (P2 jun2018 7(i), P2 nov2021 5(a)); for given answers each step must be shown."},
 {"step": 2, "do": "Rearrange to a quadratic in that function and solve it with working (factorise or formula).", "why": "DR: 'show factorisation of the quadratic' (P1 jun2022 4(b) fix)."},
 {"step": 3, "do": "Reject any value outside [−1, 1] for sin or cos, with the reason.", "why": "B1 in P1 jun2022 4(b) and P1 jun2019 3(b): crossing out was refused."},
 {"step": 4, "do": "For a multiple angle, write the widened interval for the block (e.g. 0° ≤ 3θ < 360°).", "why": "Not widening misses solutions: 80° in P1 jun2018 3(ii), 97.9° in P2 nov2021 5(b), 75° in P1 jun2025 4(b)."},
 {"step": 5, "do": "Get the principal value from the calculator, then all the others from symmetry and the period.", "why": "Missing the second angle (150°, 236°, 145°) is the commonest single loss."},
 {"step": 6, "do": "Divide back (for multiple angles), round as asked, and keep only angles in the interval; check the endpoints.", "why": "'Extra solutions in range lose the final A1' appears in almost every scheme."}
],
"worked": [
 {"question": "In this question you must show detailed reasoning. Solve 3cos²x + 7sin x − 5 = 0 for 0° ≤ x < 360°. [5]",
  "lines": [
   {"text": "3(1 − sin²x) + 7sin x − 5 = 0", "mark": "M1", "why": "cos²x = 1 − sin²x, from sin²x + cos²x = 1."},
   {"text": "3sin²x − 7sin x + 2 = 0", "mark": "A1", "why": "Collect and multiply by −1: a quadratic in sin x."},
   {"text": "(3sin x − 1)(sin x − 2) = 0, so sin x = 1/3 or sin x = 2", "mark": "M1", "why": "Factorise visibly."},
   {"text": "sin x = 2 has no solutions because −1 ≤ sin x ≤ 1", "mark": "B1", "why": "Rejection with its reason."},
   {"text": "sin x = 1/3: x = 19.5° or x = 180° − 19.5° = 160.5°", "mark": "A1", "why": "Principal value, then sin(180° − x) = sin x. No other angles in the interval."}
  ],
  "answer": "x = 19.5°, 160.5°"},
 {"question": "In this question you must show detailed reasoning. Solve 2sin²2θ = 1 + cos 2θ for 0° ≤ θ < 180°. [6]",
  "lines": [
   {"text": "2(1 − cos²2θ) = 1 + cos 2θ", "mark": "M1", "why": "Same identity, with the block 2θ."},
   {"text": "2cos²2θ + cos 2θ − 1 = 0, so (2cos 2θ − 1)(cos 2θ + 1) = 0", "mark": "M1", "why": "Quadratic in cos 2θ, factorised."},
   {"text": "cos 2θ = 1/2 or cos 2θ = −1", "mark": "A1", "why": "Both values are in [−1, 1], so neither is rejected."},
   {"text": "0° ≤ θ < 180° means 0° ≤ 2θ < 360°", "mark": "", "why": "Widen the interval before finding angles."},
   {"text": "cos 2θ = 1/2: 2θ = 60° or 360° − 60° = 300°; cos 2θ = −1: 2θ = 180°", "mark": "M1", "why": "Principal values and cosine symmetry, all in the widened interval."},
   {"text": "θ = 30°, 90°, 150°", "mark": "A1", "why": "Divide by 2 at the end."},
   {"text": "No other values in 0° ≤ θ < 180°", "mark": "A1", "why": "The final A1 is lost for extra values; say you have checked."}
  ],
  "answer": "θ = 30°, 90°, 150°"}
],
"variations": [
 "Single function, two angles: tan x = 3/2 (P1 jun2022 4(a)); sin²t = 1/4 giving ± (P1 jun2018 3(i)); 2sin²x = cos²x giving tan²x = 1/2 (P1 jun2023 1(b)).",
 "Identity then quadratic: P1 jun2022 4(b), P2 specimen 2 (two-term quadratic, don't divide), P1 nov2020 3(a) (common factor sin²θ).",
 "Show-that to a quadratic, then 'hence' with a multiple angle: P2 jun2018 7 (2θ), P2 nov2021 5 (3θ), P2 jun2019 6 (an inequality read from a graph).",
 "Identity proofs that set up a 'hence': P1 jun2025 4 (then 3x), P1 jun2023 1(a), P1 nov2020 3(b).",
 "Multiple angles alone: tan 3p = √3 (P1 jun2018 3(ii)).",
 "Cubic in sin t using the factor theorem (P1 jun2019 3(b), P1 specimen 6(b)).",
 "Trig models in context: period from 'returns after 150 s', time above a height (P2 jun2023 3), x where y is greatest or y = 7 (P2 jun2024 7).",
 "Triangles: two possible angles from the sine rule (P2 jun2018 1(i)); the obtuse angle from ½ab sin C (P2 jun2024 2(a)); exact sin from cos and vice versa, with the sign decided by the context (P1 jun2024 3 gives ±; P2 jun2022 7(b), P2 jun2025 3(b) give the positive value only)."
],
"traps": [
 {"wrong": "Crossing out sin x = −3, or rejecting it 'because it is negative'.", "right": "'sin x = −3 has no solutions since −1 ≤ sin x ≤ 1.'", "evidence": ev(1, "jun2022", "4(b)")},
 {"wrong": "Dividing 2sin²x − sin x = 0 by sin x and losing 0° and 180°.", "right": "Factorise: sin x(2sin x − 1) = 0, so sin x = 0 (0°, 180°) or sin x = 1/2 (30°, 150°).", "evidence": ev(2, "specimen", "2")},
 {"wrong": "Not widening the interval for 3θ, so missing 97.9°; or dividing by 3 before using arccos.", "right": "0° < 3θ < 360°; find all 3θ, then divide by 3.", "evidence": ev(2, "nov2021", "5(b)")},
 {"wrong": "Taking only the positive square root of sin²t = 0.25.", "right": "sin t = ±1/2 gives 30°, 150°, 210°, 330°.", "evidence": ev(1, "jun2018", "3(i)")},
 {"wrong": "Listing extra angles such as 180° or 210° that do not satisfy the equation, or angles outside the interval.", "right": "Check each angle; extras in range lose the final A1.", "evidence": ev(1, "jun2019", "3(b)")},
 {"wrong": "Using the calculator in radian mode in a degrees question.", "right": "Set degree mode; the scheme gave A0 for radian values.", "evidence": ev(2, "jun2023", "3(c)")},
 {"wrong": "Giving ±√5/3 for sin of a triangle's angle.", "right": "An angle of a triangle is between 0° and 180°, so its sine is positive: √5/3. (cos can be negative: P1 jun2024 3 needed both signs.)", "evidence": ev(2, "jun2025", "3(b)")},
 {"wrong": "Giving only the acute angle from the sine rule.", "right": "sin C = 0.884 gives C = 62.1° or 117.9°; check both fit the triangle.", "evidence": ev(2, "jun2018", "1(i)")}
],
"exam_technique": [
 "Most of these parts are DR: write the identity, the quadratic, its factorisation, the rejection and the principal value. A list of angles alone scores little or nothing.",
 "For 'show that … can be written as …' every algebraic step must be visible, including multiplying through by cos x (P2 jun2018 7(i)) and writing tan θ cos θ = sin θ (P2 jun2019 6(a)); end with the exact printed equation, '= 0' included.",
 "Write full notation: sin²x, not sin x² or 'sin' without an angle (refused in P1 nov2020 3(a), criticised in P2 jun2019 6(a)).",
 "Round as asked (1 d.p. in P2 jun2018 7(ii); nearest 0.1 s in P2 jun2023 3(c)), and only at the end.",
 "In identity proofs show the line before the printed result (P1 jun2023 1(a), P1 nov2020 3(b)); work on one side only and never assume what you are proving.",
 "In a 'hence', use the result just shown instead of starting again (P1 jun2025 4(b) report: some repeated the proof and wasted time)."
],
"reasoning_checks": [
 {"question": "Solve sin x = sin x cos x for 0° ≤ x ≤ 360°. A student divides by sin x and gets x = 0°, 360°. What is missing?", "answer": "Factorise: sin x(1 − cos x) = 0. sin x = 0 gives 0°, 180°, 360°; cos x = 1 gives 0°, 360°. So x = 0°, 180°, 360°. Dividing by sin x silently assumed sin x ≠ 0 and lost 180° (it only kept 0° and 360° by luck, through cos x = 1)."},
 {"question": "How many solutions does tan 3x = 1 have for 0° ≤ x < 180°, and why that many?", "answer": "0° ≤ 3x < 540°. tan has period 180°, so 3x = 45°, 225°, 405°: three solutions, x = 15°, 75°, 135°. Tripling the angle triples the number of periods covered by the interval."},
 {"question": "Why can the equation 3cos²x + 7sin x − 5 = 0 never have more than four solutions in 0° ≤ x < 360°?", "answer": "It is a quadratic in sin x, so there are at most two values of sin x, and each value strictly between −1 and 1 is taken exactly twice in one 360° period (by the symmetry sin(180° − x) = sin x). 2 × 2 = 4. Here one value was impossible, so only two solutions."}
]
})
