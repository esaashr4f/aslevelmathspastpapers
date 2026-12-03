# ---------------- Coordinates and circles ----------------
E("N-CIRC-line-intersection",
  "A straight line and a circle can cross at two points, touch at one point, or miss each other. "
  "A meeting point has coordinates that make both equations true at once. "
  "Substituting the line into the circle's equation gives a quadratic equation. "
  "The discriminant of that quadratic tells you how many meeting points there are.",
  "Where does the line y = x + 1 meet the circle x² + y² = 25?",
  ["x² + y² = 25 holds for exactly the points 5 units from (0, 0), by Pythagoras. So it is the circle of radius 5 centred at the origin.",
   "Points on both have y = x + 1, so replace y: x² + (x + 1)² = 25.",
   "Expand: x² + x² + 2x + 1 = 25, so 2x² + 2x − 24 = 0.",
   "Divide by 2: x² + x − 12 = 0, which factorises as (x + 4)(x − 3) = 0.",
   "x = 3 gives y = 4. x = −4 gives y = −3.",
   "Check: 3² + 4² = 25 and (−4)² + (−3)² = 25."],
  "(3, 4) and (−4, −3). Two meeting points, so the line cuts the circle.",
  "Substitute the line into the circle's equation to get a quadratic. Two different real roots: the line crosses the circle twice. One repeated root: the line touches it (a tangent). No real roots: they do not meet.",
  ["A meeting point lies on both graphs, so its coordinates solve both equations at once. Substituting one equation into the other finds them.",
   "Each real root of the resulting quadratic gives one meeting point, so count the roots with the discriminant b² − 4ac."],
  ["discriminant (Δ, the Greek letter delta): b² − 4ac for the quadratic ax² + bx + c = 0. Δ > 0 means two real roots, Δ = 0 one repeated root, Δ < 0 no real roots.",
   "tangent: a line that touches a curve at a point without crossing it there.",
   "⇔: 'exactly when'. Each side implies the other."],
  "To show a line is a tangent, show the discriminant is exactly 0. To find the k that makes a line a tangent, set the discriminant equal to 0 and solve for k.",
  "x=sp.symbols('x'); assert sp.expand(x**2+(x+1)**2-25)==2*x**2+2*x-24 and set(sp.solve(x**2+x-12,x))=={3,-4} and 3**2+4**2==25 and (-4)**2+(-3)**2==25 and 1**2-4*1*(-12)>0")

E("N-COORD-gradient",
  "The gradient of a straight line is the number of units it goes up for every 1 unit it goes across to the right. "
  "A negative gradient means the line goes down as you move right. "
  "You find it from any two points on the line: the change in y divided by the change in x. "
  "Gradients let you write equations of lines and test whether lines are parallel or at right angles.",
  "Find the gradient of the line through (1, 2) and (4, 11).",
  ["Change in y: 11 − 2 = 9.",
   "Change in x: 4 − 1 = 3.",
   "Gradient = change in y ÷ change in x = 9 ÷ 3 = 3.",
   "So for every 1 unit right, the line goes up 3 units.",
   "Swapping the points gives (2 − 11) ÷ (1 − 4) = (−9) ÷ (−3) = 3, the same answer."],
  "3.",
  "The gradient of the line through (x₁, y₁) and (x₂, y₂), with x₁ ≠ x₂, is m = (y₂ − y₁)/(x₂ − x₁). It is the same whichever two points of the line you use.",
  ["Join two points of the line with a horizontal and a vertical segment: this makes a right-angled triangle. Any two such triangles have the same angles, so they are similar.",
   "Similar triangles have sides in the same ratio. So rise ÷ run is the same for every pair of points, and the gradient has one value.",
   "Swapping the two points changes the sign of both differences. A negative divided by a negative is positive, so the gradient does not change."],
  ["m: the usual letter for a gradient.",
   "(x₁, y₁) and (x₂, y₂): two particular points. The small numbers are labels, not powers.",
   "similar triangles: triangles with the same angles. One is a scaled copy of the other."],
  "Subtract in the same order on the top and the bottom of the fraction.",
  "assert (11-2)/(4-1)==3 and (2-11)/(1-4)==3")

E("N-COORD-distance",
  "The distance between two points is the length of the straight line joining them. "
  "Move horizontally and then vertically from one point to the other. Those two moves are the short sides of a right-angled triangle. "
  "Pythagoras' theorem then gives the length. You need this for lengths of segments and for the radius of a circle.",
  "Find the distance between (1, 2) and (4, 6).",
  ["Horizontal change: 4 − 1 = 3.",
   "Vertical change: 6 − 2 = 4.",
   "These are the two shorter sides of a right-angled triangle. By Pythagoras, distance² = 3² + 4² = 9 + 16 = 25.",
   "Distance = √25 = 5."],
  "5.",
  "The distance from (x₁, y₁) to (x₂, y₂) is √((x₂ − x₁)² + (y₂ − y₁)²).",
  ["The axes are at right angles. So the horizontal move, the vertical move and the straight line between the points form a right-angled triangle.",
   "Pythagoras' theorem gives the longest side: square the two short sides, add, and take the square root.",
   "Simplify the square root where possible, for example √45 = √(9 × 5) = 3√5."],
  ["exact: written with whole numbers, fractions or square roots, not rounded. 3√5 is exact; 6.71 is not."],
  None,
  "import math; assert 3**2+4**2==25 and math.isqrt(25)==5 and sp.sqrt(45)==3*sp.sqrt(5)")

E("N-CIRC-equation",
  "A circle is the set of all points that are the same distance, the radius, from one fixed point, the centre. "
  "The equation of a circle is the condition a point (x, y) must meet to be on it: its distance from the centre equals the radius. "
  "Writing that distance with Pythagoras gives (x − a)² + (y − b)² = r².",
  "Is the point (5, 1) on the circle with centre (2, −3) and radius 5?",
  ["Horizontal change from the centre: 5 − 2 = 3.",
   "Vertical change: 1 − (−3) = 4.",
   "Distance squared: 3² + 4² = 25.",
   "The radius squared is 5² = 25, the same. So the point is on the circle.",
   "The circle's equation is (x − 2)² + (y + 3)² = 25."],
  "Yes. The circle is (x − 2)² + (y + 3)² = 25.",
  "The circle with centre (a, b) and radius r has equation (x − a)² + (y − b)² = r².",
  ["By definition, a circle is every point at distance r from the centre.",
   "The distance from (x, y) to (a, b) is √((x − a)² + (y − b)²), by Pythagoras.",
   "Square both sides to remove the square root. Both sides are positive or zero, so squaring loses no information."],
  ["r: the radius.",
   "(a, b): the coordinates of the centre.",
   "x² + y² = r²: the circle of radius r centred at the origin (0, 0)."],
  "Watch the signs. Centre (2, −3) gives (y + 3), because y − (−3) = y + 3. The right-hand side is r², not r.",
  "assert 5-2==3 and 1-(-3)==4 and 3**2+4**2==25==5**2")

E("N-COORD-line-equation",
  "The equation of a line is a rule that the coordinates (x, y) of every point on the line obey, and no other points obey. "
  "For a straight line, the rule is that the gradient from one fixed point of the line to (x, y) is always the same number. "
  "This gives y − y₁ = m(x − x₁), which you can rearrange into other forms.",
  "Find the equation of the line with gradient 2 through (1, 5).",
  ["Use y − y₁ = m(x − x₁) with m = 2, x₁ = 1 and y₁ = 5.",
   "y − 5 = 2(x − 1).",
   "Expand the bracket: y − 5 = 2x − 2.",
   "Add 5 to both sides: y = 2x + 3.",
   "Move everything to one side: 2x − y + 3 = 0.",
   "Check with (1, 5): 2 × 1 + 3 = 5. ✓"],
  "y = 2x + 3, or 2x − y + 3 = 0.",
  "The line with gradient m through (x₁, y₁) is y − y₁ = m(x − x₁). Other forms are y = mx + c, where c is where it crosses the y-axis, and ax + by + c = 0.",
  ["A point (x, y) is on the line exactly when the gradient from (x₁, y₁) to (x, y) is m: (y − y₁)/(x − x₁) = m.",
   "Multiply both sides by (x − x₁). This also includes the point (x₁, y₁) itself, where the fraction would mean dividing by zero.",
   "Expanding the bracket and rearranging gives the forms y = mx + c and ax + by + c = 0."],
  ["c (in y = mx + c): the y-intercept, the value of y where the line crosses the y-axis (where x = 0).",
   "ax + by + c = 0: every term on one side. Questions often ask for a, b and c to be integers (whole numbers)."],
  None,
  "x=sp.symbols('x'); assert sp.expand(5+2*(x-1))==2*x+3 and 2*1+3==5")

E("N-COORD-midpoint",
  "The midpoint of a line segment is the point exactly halfway between its two ends. "
  "Its x-coordinate is halfway between the two x-coordinates, and the same for y. "
  "So you add each pair and halve, which is the mean of the coordinates. "
  "You use it to find the centre of a circle from a diameter, and to build perpendicular bisectors.",
  "Find the midpoint of (2, 7) and (8, 1).",
  ["Halfway between x = 2 and x = 8: (2 + 8)/2 = 5.",
   "Halfway between y = 7 and y = 1: (7 + 1)/2 = 4.",
   "Check: from (2, 7) to (5, 4) is 3 right and 3 down. From (5, 4) to (8, 1) is also 3 right and 3 down."],
  "(5, 4).",
  "The midpoint of (x₁, y₁) and (x₂, y₂) is ((x₁ + x₂)/2, (y₁ + y₂)/2).",
  ["Halfway means half of each change: x₁ + ½(x₂ − x₁), which simplifies to (x₁ + x₂)/2. The same works for y.",
   "The two halves of the segment form congruent triangles, so the midpoint is the same distance from both ends."],
  ["segment: the part of a line between two end points.",
   "congruent: exactly the same shape and size."],
  None,
  "assert (2+8)/2==5 and (7+1)/2==4 and 2+0.5*(8-2)==5")

E("N-COORD-perpendicular",
  "Two lines are perpendicular when they meet at a right angle (90°). "
  "Their gradients are linked by a fixed rule: multiply them and you always get −1. "
  "So if one line has gradient m, a perpendicular line has gradient −1/m. "
  "You use this for tangents to circles, normals to curves and perpendicular bisectors.",
  "A line has gradient 2. Find the gradient of a line perpendicular to it.",
  ["Gradient 2 means the step '1 right, 2 up' moves along the line.",
   "Turn that step through 90° anticlockwise: it becomes '2 left, 1 up'.",
   "That step has gradient 1 ÷ (−2) = −1/2.",
   "Check the product: 2 × (−1/2) = −1."],
  "−1/2.",
  "Two lines with gradients m₁ and m₂, neither vertical nor horizontal, are perpendicular exactly when m₁ × m₂ = −1. So m₂ = −1/m₁.",
  ["A line of gradient m contains the step (1, m): 1 across and m up.",
   "Turning a right-angled triangle through 90° gives a triangle of the same size with its two short sides swapped. So the step (1, m) becomes (−m, 1).",
   "The new gradient is 1 ÷ (−m) = −1/m, and m × (−1/m) = −1."],
  ["⊥: 'is perpendicular to'.",
   "m₁, m₂: the gradients of the first and second lines.",
   "normal: the line through a point of a curve that is perpendicular to the tangent there."],
  "The perpendicular gradient is the negative reciprocal: turn the fraction upside down and change its sign. So 2/3 becomes −3/2.",
  "assert 2*sp.Rational(-1,2)==-1 and sp.Rational(1,-2)==sp.Rational(-1,2) and sp.Rational(2,3)*sp.Rational(-3,2)==-1")

E("N-COORD-line-models",
  "A linear model uses a straight-line equation y = mx + c to describe a real situation. "
  "The gradient m is a constant rate: how much y changes for each 1 unit of x, in the units of the situation. "
  "The intercept c is the value of y when x = 0. "
  "A model is a simplified description, so you also ask where it stops being realistic.",
  "A taxi fare is F = 2.5d + 3 pounds for a journey of d miles. Interpret 2.5 and 3, and find the fare for 8 miles.",
  ["2.5 is the gradient: the fare rises by £2.50 for each extra mile.",
   "3 is the value when d = 0: a fixed charge of £3 before any distance.",
   "For 8 miles: F = 2.5 × 8 + 3 = 20 + 3 = 23."],
  "£2.50 per mile, a £3 fixed charge, and a fare of £23 for 8 miles.",
  "In a linear model y = mx + c, y changes at the constant rate m per unit of x and starts from c when x = 0. Interpret m and c in the units of the situation, and question whether a constant rate is realistic.",
  ["The gradient is the change in y for each 1 unit increase in x, so it is a rate in the situation's units.",
   "The intercept c is the value of y when x = 0, the starting value.",
   "A model is a simplification. Its assumption of a constant rate can be questioned, especially far outside the data it came from."],
  ["model: an equation used to describe a real situation, built on simplifying assumptions.",
   "extrapolation: using a model outside the range of the data it was built from."],
  "'Interpret in context' means give the units and say what the number means in the situation, such as 'the fare rises by £2.50 per mile', not 'the gradient is 2.5'.",
  "assert 2.5*8+3==23")

E("N-CIRC-tangent-radius",
  "A tangent to a circle is a straight line that touches the circle at exactly one point. "
  "At that point the tangent is perpendicular to the radius. "
  "So once you know the gradient of the radius, the tangent's gradient is −1 divided by it. "
  "This is the standard way to find the equation of a tangent to a circle.",
  "Find the tangent to x² + y² = 25 at the point P(3, 4).",
  ["The centre is (0, 0). Check P is on the circle: 3² + 4² = 25. ✓",
   "Gradient of the radius from (0, 0) to (3, 4): 4/3.",
   "The tangent is perpendicular to it, so its gradient is −3/4.",
   "Line through (3, 4) with gradient −3/4: y − 4 = −(3/4)(x − 3).",
   "Multiply by 4: 4y − 16 = −3x + 9, so 3x + 4y − 25 = 0."],
  "3x + 4y − 25 = 0.",
  "The tangent to a circle at a point P is perpendicular to the radius from the centre to P. So its gradient is −1 ÷ (gradient of the radius).",
  ["Every point of the tangent line except P is outside the circle, so further than r from the centre. So P is the closest point of the line to the centre.",
   "The shortest segment from a point to a line is the perpendicular one. Any other segment is the hypotenuse of a right-angled triangle, so it is longer.",
   "So the radius to P is perpendicular to the tangent, and the tangent's gradient is −1 ÷ (gradient of the radius).",
   "Then write the line through P with that gradient."],
  None, None,
  "x,y=sp.symbols('x y'); L=3*x+4*y-25; assert 3**2+4**2==25 and L.subs({x:3,y:4})==0 and sp.Rational(4,3)*sp.Rational(-3,4)==-1 and sp.expand(4*(y-4)+3*(x-3))==L and len(sp.solve([L,x**2+y**2-25],[x,y]))==1")

E("N-CIRC-centre-radius",
  "Circle equations are often given multiplied out, such as x² + y² − 4x + 6y − 3 = 0, which hides the centre and radius. "
  "Completing the square in x and in y separately puts it back into the form (x − a)² + (y − b)² = r². "
  "Completing the square means rewriting x² + px as (x + p/2)² − (p/2)². "
  "Then you read off the centre (a, b) and the radius r.",
  "Find the centre and radius of x² + y² − 4x + 6y − 3 = 0.",
  ["Group the x terms and the y terms: (x² − 4x) + (y² + 6y) − 3 = 0.",
   "Complete the square: x² − 4x = (x − 2)² − 4, and y² + 6y = (y + 3)² − 9.",
   "Substitute: (x − 2)² − 4 + (y + 3)² − 9 − 3 = 0.",
   "Move the numbers across: (x − 2)² + (y + 3)² = 16.",
   "Compare with (x − a)² + (y − b)² = r²: a = 2, b = −3 and r² = 16."],
  "Centre (2, −3), radius 4.",
  "x² + y² + 2gx + 2fy + c = 0 can be rewritten as (x + g)² + (y + f)² = g² + f² − c. The centre is (−g, −f) and the radius is √(g² + f² − c). It is a circle only when g² + f² − c > 0.",
  ["Complete the square for the x terms and, separately, for the y terms.",
   "Compare with the standard circle equation to read off the centre and r².",
   "r² must be positive. Squares are never negative, so a sum of squares equal to 0 is a single point, and equal to a negative number is no points at all."],
  ["g, f, c: letters for the numbers in the multiplied-out form. 2g is the coefficient of x and 2f is the coefficient of y."],
  None,
  "x,y=sp.symbols('x y'); assert sp.expand((x-2)**2+(y+3)**2-16-(x**2+y**2-4*x+6*y-3))==0 and sp.expand((x-2)**2-4)==x**2-4*x and sp.expand((y+3)**2-9)==y**2+6*y and 4+9+3==16 and sp.sqrt(16)==4")

E("N-COORD-perp-bisector",
  "The perpendicular bisector of a segment AB is the line that cuts AB in half at a right angle. "
  "Every point on it is the same distance from A as from B, and no other point is. "
  "That is why it is used to find the centre of a circle through given points.",
  "Find the perpendicular bisector of A(2, 1) and B(6, 3).",
  ["Midpoint: ((2 + 6)/2, (1 + 3)/2) = (4, 2).",
   "Gradient of AB: (3 − 1)/(6 − 2) = 2/4 = 1/2.",
   "Perpendicular gradient: −1 ÷ (1/2) = −2.",
   "Line through (4, 2) with gradient −2: y − 2 = −2(x − 4), so y = −2x + 10.",
   "Check the point (5, 0), which is on it: distance² to A is 3² + 1² = 10, and to B is 1² + 3² = 10. Equal. ✓"],
  "y = −2x + 10.",
  "The perpendicular bisector of AB passes through the midpoint of AB with gradient −1 ÷ (gradient of AB). Every point on it is the same distance from A and from B.",
  ["It passes through the midpoint of AB.",
   "Its gradient is the perpendicular gradient, −1 ÷ (gradient of AB).",
   "Writing 'distance to A = distance to B' with the distance formula and simplifying gives the same line. So 'equally far from A and B' and 'on the bisector' mean the same thing."],
  ["bisect: cut into two equal parts.",
   "perpendicular bisector: the line that cuts a segment in half at a right angle."],
  None,
  "x,y=sp.symbols('x y'); assert ((2+6)/2,(1+3)/2)==(4,2) and sp.Rational(3-1,6-2)==sp.Rational(1,2) and -1/sp.Rational(1,2)==-2 and sp.expand(2-2*(x-4))==-2*x+10 and (5-2)**2+(0-1)**2==10==(5-6)**2+(0-3)**2 and -2*5+10==0")

E("N-CIRC-semicircle",
  "If AB is a diameter of a circle and P is any other point on the circle, then angle APB is exactly 90°. "
  "The reverse is also true: if angle APB = 90°, then P lies on the circle with diameter AB. "
  "In coordinates, this lets you prove a right angle or find a circle from a right angle.",
  "A(0, 0), B(10, 0) and P(2, 4). Show that angle APB = 90°, and that P is on the circle with diameter AB.",
  ["Gradient of AP: (4 − 0)/(2 − 0) = 2.",
   "Gradient of BP: (4 − 0)/(2 − 10) = 4/(−8) = −1/2.",
   "Product: 2 × (−1/2) = −1, so AP is perpendicular to BP.",
   "The midpoint of AB is (5, 0). Its distance to P is √(3² + 4²) = 5.",
   "AB = 10, so the radius is 5. P is 5 from the centre, so P is on the circle."],
  "Angle APB = 90°, and P lies on the circle with diameter AB.",
  "If AB is a diameter and P is another point on the circle, angle APB = 90°. If angle APB = 90°, P is on the circle with diameter AB.",
  ["Call the centre O. OA, OP and OB are all radii, so triangles OAP and OBP each have two equal sides (they are isosceles).",
   "Isosceles triangles have equal base angles: call them α in triangle OAP and β in triangle OBP. The angles of triangle APB are α, α + β and β, which add to 180°. So α + β = 90°, and that is angle APB.",
   "In coordinates, a right angle at P shows up as the gradients of AP and BP multiplying to −1."],
  ["diameter: a chord through the centre. Its length is twice the radius.",
   "chord: a straight segment joining two points of a circle.",
   "isosceles triangle: a triangle with two equal sides. The angles opposite them (the base angles) are equal.",
   "α, β (alpha, beta): Greek letters used as names for angles."],
  None,
  "assert sp.Rational(4,2)*sp.Rational(4,2-10)==-1 and sp.sqrt(3**2+4**2)==5 and (0+10)/2==5 and 10/2==5")

E("N-CIRC-perp-chord",
  "A chord is a straight segment joining two points on a circle. "
  "The line from the centre that meets a chord at a right angle cuts the chord exactly in half. "
  "So the centre lies on the perpendicular bisector of every chord. "
  "Two chords give two such lines, and the centre is where they cross.",
  "A circle passes through A(1, 1) and B(5, 1), and its centre is on the line y = x. Find the centre.",
  ["AB is horizontal (both points have y = 1), so its perpendicular bisector is a vertical line.",
   "The midpoint of AB is (3, 1), so the bisector is the line x = 3.",
   "The centre is on x = 3 and on y = x, so it is (3, 3).",
   "Check: distance² to A is 2² + 2² = 8, and to B is 2² + 2² = 8. Equal. ✓"],
  "(3, 3).",
  "The perpendicular from the centre of a circle to a chord cuts the chord in half. So the centre lies on the perpendicular bisector of every chord.",
  ["A and B are both on the circle, so both are at distance r from the centre O. So O is equally far from A and B.",
   "The points equally far from A and B are exactly the perpendicular bisector of AB, so O lies on it."],
  None, None,
  "assert ((1+5)/2,1)==(3,1) and (3-1)**2+(3-1)**2==8==(3-5)**2+(3-1)**2")

E("N-COORD-parallel",
  "Parallel lines are lines in the same direction that never meet. "
  "Lines in the same direction rise by the same amount for each unit across, so parallel lines have equal gradients. "
  "To find a line parallel to a given one, read off its gradient and use it through your new point.",
  "Find the line through (1, 4) parallel to y = 3x − 2.",
  ["y = 3x − 2 has gradient 3, the number multiplying x when y is on its own.",
   "A parallel line also has gradient 3.",
   "Through (1, 4): y − 4 = 3(x − 1).",
   "Expand and add 4 to both sides: y = 3x + 1.",
   "Check: 3 × 1 + 1 = 4. ✓"],
  "y = 3x + 1.",
  "Two lines that are not vertical are parallel exactly when they have the same gradient.",
  ["Parallel lines make equal angles with the x-axis (corresponding angles are equal).",
   "The gradient is rise ÷ run in a right-angled triangle with that angle. So equal angles give equal gradients, and equal gradients give equal angles.",
   "Then use the point-and-gradient form y − y₁ = m(x − x₁)."],
  None,
  "To read a gradient from a form such as 3x + 2y = 7, first rearrange to y = … .",
  "x=sp.symbols('x'); assert sp.expand(4+3*(x-1))==3*x+1 and 3*1+1==4")
