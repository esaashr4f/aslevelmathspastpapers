"""Part 2: vectors, sampling and data plain layer."""
P = {}


def E(q, lines, a):
    return {"question": q, "lines": lines, "answer": a}


# ------------------------------------------------------------------ vectors
P["N-VEC-operations"] = dict(
    intro="A vector is a quantity with a size and a direction, such as a movement of 3 m east and 4 m north. "
          "In two dimensions you describe it by two components: how far it goes in the x-direction and how far in the y-direction. "
          "You add vectors by adding matching components, and multiply a vector by a number by multiplying both components. "
          "So one vector equation is really two ordinary equations, one for each component.",
    example=E("Let a = 2i + j and b = i − 3j. Find 3a + b and a − b. Then find numbers p and q with pa + qb = 4i + 9j.",
              ["3a = 6i + 3j, because multiplying by 3 multiplies both components by 3.",
               "3a + b = (6 + 1)i + (3 − 3)j = 7i + 0j = 7i. Add the i-parts, then the j-parts.",
               "a − b = (2 − 1)i + (1 − (−3))j = i + 4j.",
               "pa + qb = (2p + q)i + (p − 3q)j. Match it to 4i + 9j one component at a time.",
               "i-components: 2p + q = 4. j-components: p − 3q = 9.",
               "From the first, q = 4 − 2p. Substitute: p − 12 + 6p = 9, so 7p = 21, p = 3 and q = −2.",
               "Check: 3a − 2b = (6 − 2)i + (3 + 6)j = 4i + 9j."],
              "3a + b = 7i, a − b = i + 4j, p = 3 and q = −2."),
    statement="Vectors add component by component. On a diagram this means drawing them nose to tail. Also, k(xi + yj) = kxi + kyj. "
              "a − b means a + (−b), where −b is b reversed. A vector equation gives two equations, one per component.",
    steps=["By definition, vectors add component by component: (ai + bj) + (ci + dj) = (a + c)i + (b + d)j. They scale the same way: k(ai + bj) = kai + kbj.",
           "Two vectors are equal exactly when their i-components are equal and their j-components are equal. So one vector equation gives two ordinary equations.",
           "Solve the two simultaneous equations by elimination or substitution."],
    symbols=["vector: a quantity with a size and a direction.",
             "bold letters a, b: names of vectors. In handwriting you underline them instead.",
             "i, j: vectors of length 1 pointing along the positive x-axis and the positive y-axis.",
             "3i − 2j: 3 units in the x-direction and 2 units in the negative y-direction.",
             "column vector (3 over −2): the same vector written with its x-component on top and its y-component below.",
             "scalar: an ordinary number with no direction, such as 2 or −3.",
             "component: the part of a vector along one axis."],
    exam_plain="In P1 nov2021 4(a), each component of 2(6, −3) − 3(−1, 2) = (15, −12) earned its own mark (B1). "
               "Final equations must not still contain i and j: that was refused in P1 jun2026 4(b)(iii).",
    chk="p,q=sp.symbols('p q')\n"
        "a=sp.Matrix([2,1]); b=sp.Matrix([1,-3])\n"
        "assert 3*a==sp.Matrix([6,3]) and 3*a+b==sp.Matrix([7,0]) and a-b==sp.Matrix([1,4])\n"
        "assert sp.solve([2*p+q-4,p-3*q-9],[p,q])=={p:3,q:-2} and 3*a-2*b==sp.Matrix([4,9])\n"
        "assert 2*sp.Matrix([6,-3])-3*sp.Matrix([-1,2])==sp.Matrix([15,-12])")

P["N-VEC-magnitude"] = dict(
    intro="The magnitude of a vector is its length. For xi + yj, the components x and y are the two shorter sides of a right-angled triangle, and the vector is the longest side. "
          "So Pythagoras' theorem gives the length: √(x² + y²). "
          "A unit vector is a vector of length 1. Dividing a vector by its magnitude gives the unit vector in its direction.",
    example=E("Find the magnitude of 6i − 8j and the unit vector in its direction.",
              ["The components 6 and −8 are the sides of a right-angled triangle. Squaring removes the sign: 6² = 36 and (−8)² = 64.",
               "Pythagoras: |6i − 8j| = √(36 + 64) = √100 = 10.",
               "Divide the vector by 10: (6i − 8j)/10 = 0.6i − 0.8j.",
               "Check its length: √(0.36 + 0.64) = √1 = 1."],
              "The magnitude is 10. The unit vector is 0.6i − 0.8j."),
    statement="The magnitude of xi + yj is √(x² + y²).",
    steps=["The components are the two shorter sides of a right-angled triangle, and the vector is its longest side.",
           "Pythagoras' theorem: the longest side squared equals the sum of the squares of the other two.",
           "Dividing a vector by its magnitude keeps its direction and makes its length 1."],
    symbols=["|a|: the magnitude (length) of the vector a.",
             "|xi + yj| = √(x² + y²): the length of the vector with components x and y.",
             "unit vector: a vector of length 1.",
             "√: the square root that is not negative."],
    exam_plain="Find the vector first, then use Pythagoras on it, then give an exact value when asked: √13, not 3.61 [P1 jun2024 2(b)]. "
               "A decimal 4.47 instead of the exact √20 was refused in P1 jun2026 4(b)(i).",
    chk="assert 6**2==36 and (-8)**2==64 and sp.sqrt(36+64)==10\n"
        "assert (sp.Rational(6,10),sp.Rational(-8,10))==(sp.Rational(3,5),sp.Rational(-4,5)) and sp.Rational(36,100)+sp.Rational(64,100)==1\n"
        "assert sp.sqrt((-3)**2+2**2)==sp.sqrt(13) and abs(float(sp.sqrt(13))-3.61)<0.005 and abs(float(sp.sqrt(20))-4.47)<0.005")

P["N-VEC-direction"] = dict(
    intro="The direction of a vector is usually given as the angle it makes with the positive x-direction, measured anticlockwise. "
          "For xi + yj, the right-angled triangle of components gives tan θ = y/x. "
          "A calculator's tan⁻¹ only gives angles between −90° and 90°, so you use the signs of x and y to choose the correct direction. "
          "Going the other way, a vector of length r at angle θ has components r cos θ and r sin θ.",
    example=E("Find the direction of 2i − 2j. Then write a force of 20 N at 60° to i in components.",
              ["For 2i − 2j: x = 2 > 0 and y = −2 < 0, so the vector points right and down.",
               "tan θ = y/x = −2/2 = −1, and tan⁻¹(−1) = −45°.",
               "So the vector is 45° below the positive x-axis. Measured anticlockwise, that is 360° − 45° = 315°.",
               "For the force: x-component = 20 cos 60° = 20 × 0.5 = 10.",
               "y-component = 20 sin 60° = 20 × (√3/2) = 10√3 ≈ 17.3."],
              "2i − 2j is at −45° (or 315°) to the positive x-axis. The force is 10i + 10√3 j ≈ 10i + 17.3j N."),
    statement="The direction of xi + yj is the angle θ from the positive x-axis with tan θ = y/x, with the quadrant chosen from the signs of x and y. "
              "A vector of magnitude r at angle θ is r cos θ i + r sin θ j.",
    steps=["A vector of length r at angle θ to the positive x-axis ends at (r cos θ, r sin θ). This is the unit-circle definition of cos and sin, scaled by r.",
           "So tan θ = (r sin θ)/(r cos θ) = y/x, which is the gradient of the vector's line.",
           "tan⁻¹ gives only angles from −90° to 90°. If x < 0, the true angle is 180° away from the calculator's answer, so use the signs of the components to pick it."],
    symbols=["θ: the Greek letter theta, used for an angle.",
             "tan⁻¹: the inverse tangent. It gives the angle whose tangent is a given number. It is not 1/tan.",
             "quadrant: one of the four quarters of the plane cut out by the axes.",
             "N: newtons, the unit of force."],
    exam_plain="Always say what your angle is measured from. In P1 jun2023 2(b), '45°' with no reference was refused. "
               "In P1 jun2024 2(c), 33.7° (the angle with the y-axis) was refused when the angle with the x-axis was asked.",
    chk="import math\n"
        "assert math.isclose(math.degrees(math.atan(-2/2)),-45) and 360-45==315\n"
        "assert 20*sp.cos(sp.pi/3)==10 and 20*sp.sin(sp.pi/3)==10*sp.sqrt(3) and abs(float(10*sp.sqrt(3))-17.3)<0.05\n"
        "assert abs(math.degrees(math.atan(3/2))-56.3)<0.05 and abs(90-math.degrees(math.atan(3/2))-33.7)<0.05")

P["N-VEC-position"] = dict(
    intro="A position vector says where a point is, by giving the movement from the origin O to the point. If A is at (2, 5), its position vector is a = 2i + 5j. "
          "To go from A to B you can go from A back to O, then from O out to B. That gives the rule AB = b − a.",
    example=E("A has position vector 3i + j and B has position vector 7i + 9j. Find AB and the position vector of the midpoint M of AB.",
              ["AB = b − a = (7 − 3)i + (9 − 1)j = 4i + 8j.",
               "M is halfway from A to B, so m = a + ½AB.",
               "½AB = 2i + 4j.",
               "m = (3 + 2)i + (1 + 4)j = 5i + 5j.",
               "Check with the shortcut m = ½(a + b) = ½(10i + 10j) = 5i + 5j."],
              "AB = 4i + 8j and m = 5i + 5j."),
    statement="The position vector of a point A is a = OA, the vector from the origin to A. The vector from A to B is AB = b − a.",
    steps=["Take the route A → O → B. AO = −a (OA reversed) and OB = b, so AB = −a + b = b − a.",
           "The midpoint is halfway along the movement from A to B, so m = a + ½(b − a) = ½(a + b)."],
    symbols=["O: the origin, the point (0, 0).",
             "OA (with an arrow over it): the vector from O to A.",
             "position vector: the vector from O to a point. A lower-case bold letter matches the point's capital letter: a for A.",
             "AB (with an arrow): the vector from A to B."],
    exam_plain="Write each movement as a subtraction of position vectors for the method mark (M1): AB = b − a [P1 jun2023 2(a)(i)]. "
               "Give a position vector when one is asked, not coordinates: coordinates scored at most one mark in P1 jun2023 2(c).",
    chk="a=sp.Matrix([3,1]); b=sp.Matrix([7,9])\n"
        "assert b-a==sp.Matrix([4,8]) and (b-a)/2==sp.Matrix([2,4]) and a+(b-a)/2==sp.Matrix([5,5]) and (a+b)/2==sp.Matrix([5,5]) and a+b==sp.Matrix([10,10])")

P["N-VEC-distance"] = dict(
    intro="The distance between two points A and B is the length of the vector from A to B. That vector is b − a, and its length is its magnitude. "
          "So the distance is |b − a|, found with Pythagoras on the components.",
    example=E("Find the distance between the points with position vectors a = i + 2j and b = 4i + 6j.",
              ["The vector from A to B: b − a = (4 − 1)i + (6 − 2)j = 3i + 4j.",
               "Its magnitude: √(3² + 4²) = √(9 + 16) = √25 = 5."],
              "The distance AB is 5."),
    statement="The distance between points A and B is |b − a|.",
    steps=["The vector from A to B is b − a.",
           "The length of a vector is its magnitude, found by Pythagoras."],
    symbols=["|b − a|: the magnitude of the vector b − a, which is the distance from A to B."],
    exam_plain="If the vector contains an unknown and the distance is given, square both sides to remove the root. "
               "In P2 jun2019 5(b), (1 − 4)² + (2 − k)² = 13 led to k = 0 or k = 4, one mark (A1) each.",
    chk="k=sp.symbols('k')\n"
        "assert (4-1,6-2)==(3,4) and sp.sqrt(9+16)==5\n"
        "assert set(sp.solve((1-4)**2+(2-k)**2-13,k))=={0,4}")

P["N-VEC-parallel-collinear"] = dict(
    intro="Two vectors are parallel when one is a number times the other: they point the same way or opposite ways, possibly with different lengths. "
          "Points are collinear when they all lie on one straight line. "
          "For points A, B and C, showing AB and BC are parallel is not enough on its own. "
          "They must also share a point, B, so that they lie on the same line rather than on two parallel lines.",
    example=E("Show that A(2, 1), B(5, 3) and C(11, 7) are collinear, and find AB : BC.",
              ["AB = (5 − 2)i + (3 − 1)j = 3i + 2j.",
               "BC = (11 − 5)i + (7 − 3)j = 6i + 4j.",
               "6i + 4j = 2(3i + 2j), so BC = 2AB: the two vectors are parallel.",
               "AB and BC both pass through the point B, so A, B and C lie on one line.",
               "BC is twice as long as AB, so AB : BC = 1 : 2."],
              "A, B and C are collinear, and AB : BC = 1 : 2."),
    statement="Non-zero vectors u and v are parallel exactly when u = kv for some number k. "
              "Points A, B and C are collinear when AB is parallel to BC and the two vectors share the point B.",
    steps=["Multiplying a vector by a number k keeps its direction (k > 0) or reverses it (k < 0). So u = kv means u and v are parallel.",
           "Work out each vector as a difference of position vectors.",
           "Two parallel lines that share a point are the same line, so the three points lie on one line."],
    symbols=["u = kv: the vector u is k times the vector v.",
             "collinear: lying on one straight line.",
             "AB : BC: the ratio of the length AB to the length BC."],
    exam_plain="Show that one vector is a multiple of the other, and state the common point [P1 jun2023 2(a)(i)]. "
               "Writing AB + BC = AC does not prove collinearity, because that is true for any three points; examiners' reports refused it.",
    chk="A=sp.Matrix([2,1]); B=sp.Matrix([5,3]); C=sp.Matrix([11,7])\n"
        "assert B-A==sp.Matrix([3,2]) and C-B==sp.Matrix([6,4]) and C-B==2*(B-A)")

P["N-VEC-geometry"] = dict(
    intro="Vectors let you prove facts about shapes with algebra. You name two basic vectors, write every other line in the diagram as a combination of them by following routes, and compare. "
          "The key fact is this. If a and b are not parallel, the only way pa + qb can equal ra + sb is p = r and q = s.",
    example=E("In triangle OAB, OA = a and OB = b. M is the midpoint of OA and N is the midpoint of OB. Show that MN is parallel to AB and half its length.",
              ["OM = ½a, because M is halfway along OA.",
               "ON = ½b, because N is halfway along OB.",
               "MN = MO + ON = −½a + ½b = ½(b − a), by going from M back to O and then out to N.",
               "AB = b − a, by going from A back to O and then out to B.",
               "So MN = ½AB: MN is a positive number times AB, so it is parallel to AB and half as long."],
              "MN = ½AB, so MN is parallel to AB and half its length."),
    statement="Name the basic vectors (for example OA = a and OB = b). Write every route as a combination of them and compare. "
              "If a and b are not parallel, then pa + qb = ra + sb forces p = r and q = s.",
    steps=["Routes add nose to tail: going O → A → C gives OA + AC.",
           "The midpoint of a line is halfway along it, so you add half of that line's vector.",
           "If a and b are not parallel, each vector can be written as pa + qb in only one way. So equal combinations have equal numbers in front of a and equal numbers in front of b.",
           "Each line of the argument follows from the one before by a stated rule, which is what makes it a proof."],
    symbols=["pa + qb: p times the vector a plus q times the vector b, where p and q are numbers.",
             "bisect: cut into two equal halves.",
             "parallelogram: a four-sided shape whose opposite sides are parallel and equal in length."],
    exam_plain="Justify each vector you write. In P1 jun2018 7(b), stating PB = ½(a + c) without justification scored 0. "
               "The explanation mark (E1) needed the conclusion in words: 'so the diagonals bisect each other'.",
    chk="a,b=sp.symbols('a b')\n"
        "MN=-a/2+b/2; assert sp.expand(MN-(b-a)/2)==0 and sp.simplify(MN/(b-a))==sp.Rational(1,2)")

# ------------------------------------------------------------------ sampling
P["N-SAMP-terms"] = dict(
    intro="Statistics answers questions about a large group of things by measuring them. The population is the whole group you want to know about. "
          "Measuring every member is a census. Measuring only some of them is a sample. "
          "The sampling frame is the actual list you choose the sample from.",
    example=E("A school of 1200 students wants to know how long its students sleep. It asks 60 students chosen from the register. Name each part.",
              ["Population: all 1200 students, because the question is about the whole school.",
               "Sample: the 60 students asked.",
               "Sampling frame: the register, the list the 60 were chosen from.",
               "The sample is 60/1200 = 0.05 = 5% of the population.",
               "A census would ask all 1200. It gives the exact answer for the school but takes far more time."],
              "Population: the 1200 students. Sample: the 60 asked. Sampling frame: the register."),
    statement="A population is every item of interest. A census measures all of them. A sample is a part of the population. The sampling frame is the list the sample is chosen from. "
              "A census gives exact values but can be costly or slow, and impossible when testing destroys the item. A sample is cheaper, but its results vary by chance.",
    steps=["Population, census, sample and sampling frame are definitions: agreed meanings of words.",
           "Different samples contain different members, so numbers calculated from them (such as an average) come out different."],
    symbols=["population: the whole set of items you want to know about.",
             "census: a measurement of every member of the population.",
             "sample: a subset (part) of the population that is measured.",
             "sampling frame: the list of members from which the sample is chosen.",
             "statistic: a number calculated from data, such as an average."],
    exam_plain="Give reasons in the context of the question. In P1 jun2018 9(ii), the explanation mark (E1) needed a reason why students at one school may not represent all UK students.",
    chk="assert sp.Rational(60,1200)==sp.Rational(5,100)")

P["N-SAMP-random"] = dict(
    intro="A simple random sample of size n is chosen so that every possible group of n members is equally likely to be the sample. "
          "It is the basic way to avoid choosing in a way that favours some members over others. "
          "In practice you number the sampling frame and use random numbers to pick.",
    example=E("Choose a simple random sample of 5 from 250 workers. The calculator gives the random numbers 073, 318, 145, 073, 009, 221, 186.",
              ["Number the workers 001 to 250 on the list.",
               "073: use it.",
               "318: skip it, because there is no worker 318.",
               "145 and then 073 again: use 145, skip the repeat, because a worker cannot be chosen twice.",
               "009, 221, 186: use them. That makes 5 workers.",
               "Each worker has the same chance of being chosen: 5/250 = 0.02."],
              "The sample is workers 073, 145, 009, 221 and 186. Each worker had probability 0.02 of being chosen."),
    statement="In a simple random sample of size n, every possible group of n members is equally likely to be chosen. "
              "Method: number the sampling frame from 1 to N, then choose n different numbers with a random number generator, ignoring repeats and numbers out of range.",
    steps=["'Equally likely' means probabilities come from counting: the number of favourable cases divided by the total number of cases.",
           "Samples of 20 from 400 that include one named student: choose the other 19 from the remaining 399, in ³⁹⁹C₁₉ ways. Out of ⁴⁰⁰C₂₀ samples in total, that fraction is 20/400 = 1/20."],
    symbols=["n: the sample size; N: the population size.",
             "ⁿCr: the number of ways to choose r items from n when the order does not matter.",
             "random number generator: a calculator or computer function whose outputs are equally likely."],
    exam_plain="Number the frame, read the random numbers, and skip any that are out of range or repeated. In P1 specimen 8(b), 965 and a repeat of 156 had to be discarded.",
    chk="assert sp.Rational(5,250)==sp.Rational(2,100) and sp.binomial(399,19)/sp.binomial(400,20)==sp.Rational(20,400)==sp.Rational(1,20)\n"
        "nums=[73,318,145,73,9,221,186]; s=[]\n"
        "for v in nums:\n"
        "    if v<=250 and v not in s: s.append(v)\n"
        "assert s==[73,145,9,221,186]")

P["N-SAMP-methods"] = dict(
    intro="There are several ways to choose a sample, and they differ in how much chance is involved. "
          "Random methods give every member a known chance of being chosen, which protects against bias. "
          "Bias is a tendency of a method to give results that are off in one direction. "
          "Non-random methods are quicker but can leave out whole groups. Criticising a method means saying who is left out and why they might differ.",
    example=E("A college has 600 students: 360 in Year 12 and 240 in Year 13. Take a stratified sample of 50, and describe a systematic sample of 50.",
              ["Year 12 is 360/600 = 0.6 of the college, so it gets 0.6 × 50 = 30 places.",
               "Year 13 is 240/600 = 0.4 of the college, so it gets 0.4 × 50 = 20 places.",
               "Check: 30 + 20 = 50. Choose the 30 and the 20 by simple random sampling within each year.",
               "Systematic: 600/50 = 12, so pick a random start from 1 to 12, then every 12th student on the list."],
              "Stratified: 30 from Year 12 and 20 from Year 13. Systematic: every 12th student after a random start from 1 to 12."),
    statement="Systematic: every k-th item after a random start. Stratified: sample each subgroup in proportion to its size. Quota: an interviewer fills a set number from each group, not at random. "
              "Cluster: choose whole groups at random. Opportunity: whoever is available, which is quick but likely to be biased. "
              "To criticise a method, say who is left out and why they might differ.",
    steps=["A sample is only useful if it represents the population: each kind of member appears in about the right proportion.",
           "Random methods give each member a known chance, so no group is left out by design.",
           "In stratified sampling, each group's share of the sample matches its share of the population: group sample size = n × (group size) ÷ N."],
    symbols=["bias: a tendency of a method to give results that are off in one direction.",
             "strata: the subgroups used in stratified sampling (one is a stratum).",
             "k-th: every k-th item means items number k, 2k, 3k and so on after the start."],
    exam_plain="Reasons must fit the situation in the question. In P1 jun2024 13(a), 'only one entrance is used' and 'only early arrivals on one morning' scored as two separate reasons.",
    chk="assert sp.Rational(360,600)==sp.Rational(6,10) and sp.Rational(6,10)*50==30 and sp.Rational(240,600)*50==20 and 30+20==50 and 600/50==12")

P["N-SAMP-inference"] = dict(
    intro="Inference means using a sample to say something about a population. "
          "A number calculated from a sample, such as a sample proportion, is an estimate of the population value, not the value itself. "
          "A different random sample would give a different estimate; this is sampling variation. "
          "Larger random samples vary less, but a biased method stays wrong however large the sample.",
    example=E("Two random samples of 25 people each are asked whether they wear glasses. 8 and 11 say yes. What is the proportion in the population?",
              ["Sample 1: 8/25 = 0.32.",
               "Sample 2: 11/25 = 0.44.",
               "Neither is the population proportion. They differ because each sample contains different people.",
               "Combining them gives a larger sample of 50: 19/50 = 0.38. A larger random sample gives a more reliable estimate."],
              "The population proportion is unknown. 0.38, from all 50 people, is the best estimate available."),
    statement="A sample statistic estimates the population value, but different samples give different results. "
              "Larger random samples vary less, so conclusions from them are more reliable. Conclusions from a biased sample can be wrong however large it is.",
    steps=["A sample is a subset chosen by chance, so which members it contains, and so its statistics, change from sample to sample.",
           "Random selection removes bias built into the method, but it cannot remove chance variation."],
    symbols=["inference: drawing a conclusion about a population from a sample.",
             "estimate: a value calculated from a sample and used in place of the unknown population value.",
             "sampling variation: the differences between results from different samples."],
    exam_plain="Comments must be specific to the situation. 'The last day of term may be untypical' earned the mark in P1 jun2025 12(c).",
    chk="assert sp.Rational(8,25)==sp.Rational(32,100) and sp.Rational(11,25)==sp.Rational(44,100) and sp.Rational(8+11,25+25)==sp.Rational(38,100)")

# ------------------------------------------------------------------ data
P["N-DATA-mean"] = dict(
    intro="The mean of a set of numbers is their total divided by how many there are. It is one way to give a single typical value. "
          "In a frequency table, each value x occurs f times, so it adds f × x to the total. "
          "With grouped data you do not know the exact values, so you use each class's midpoint, and the mean is only an estimate.",
    example=E("Find the mean of 4, 7, 7, 10. Then estimate the mean of 20 lengths: 4 in 0 ≤ x < 10, 10 in 10 ≤ x < 20 and 6 in 20 ≤ x < 30.",
              ["List: total 4 + 7 + 7 + 10 = 28, and there are 4 values, so the mean is 28/4 = 7.",
               "Grouped: the midpoints are 5, 15 and 25, halfway across each class.",
               "Total frequency: Σf = 4 + 10 + 6 = 20.",
               "Estimated total: Σfx = 4 × 5 + 10 × 15 + 6 × 25 = 20 + 150 + 150 = 320.",
               "Estimated mean: 320/20 = 16."],
              "The mean of the list is 7. The estimated mean length is 16."),
    statement="Mean x̄ = Σx/n for a list of values, and x̄ = Σfx/Σf for a frequency table. For grouped data use the class midpoints, which gives an estimate. "
              "The mean uses every value, so extreme values affect it.",
    steps=["The mean is a defined summary: the total of the values divided by the number of values.",
           "A value x that appears f times contributes x + x + … + x (f times) = fx to the total."],
    symbols=["x̄: read 'x bar'. It is the mean of the x-values.",
             "Σ: the Greek capital letter sigma, meaning 'add up all of'. Σx is the total of the x-values.",
             "f: frequency, the number of times a value occurs.",
             "Σf: the total frequency, which equals n.",
             "n: the number of data values.",
             "midpoint (of a class): the value halfway between the class's lower and upper boundaries."],
    exam_plain="Divide by the total frequency, not by the number of classes [P1 jun2019 9(a)]. "
               "A grouped mean is an estimate because 'actual values within each class are unknown' [P1 jun2023 10(b)(ii)].",
    chk="assert sp.Rational(4+7+7+10,4)==7 and 4+7+7+10==28\n"
        "assert [(0+10)/2,(10+20)/2,(20+30)/2]==[5,15,25] and 4+10+6==20 and 4*5+10*15+6*25==320 and 320/20==16")

P["N-DATA-median-quartiles"] = dict(
    intro="The median is the middle value when the data are put in order: half the values lie below it and half above. "
          "The quartiles split the data into quarters. The lower quartile Q₁ is the middle of the lower half, and the upper quartile Q₃ is the middle of the upper half. "
          "The interquartile range, Q₃ − Q₁, measures how spread out the middle half of the data is. Extreme values do not affect it.",
    example=E("Find the median and interquartile range of 2, 5, 6, 9, 11, 14, 18, 20.",
              ["The data are already in order and there are 8 values.",
               "With an even number of values, the median is halfway between the 4th and 5th: (9 + 11)/2 = 10.",
               "Lower half 2, 5, 6, 9: Q₁ = (5 + 6)/2 = 5.5.",
               "Upper half 11, 14, 18, 20: Q₃ = (14 + 18)/2 = 16.",
               "IQR = Q₃ − Q₁ = 16 − 5.5 = 10.5."],
              "Median 10, IQR 10.5."),
    statement="The median is the middle value of ordered data. Q₁ and Q₃ are the middles of the lower and upper halves. "
              "IQR = Q₃ − Q₁ measures the spread of the middle half and is not affected by extremes. Percentiles extend the idea: Q₁ is the 25th percentile.",
    steps=["These are defined summaries. Books use slightly different rules for quartiles, and OCR accepts either common rule unless a question says which.",
           "Putting data in order uses the ordinary order of numbers, from smallest to largest."],
    symbols=["Q₁, Q₂, Q₃: the lower quartile, the median, and the upper quartile.",
             "IQR: the interquartile range, Q₃ − Q₁.",
             "percentile: the value below which a given percentage of the data lies. Q₁ is the 25th percentile."],
    exam_plain="Find the median of the data values, not of the frequencies [P1 jun2019 9(b)]. In P1 jun2025 9(c), the median and the IQR from raw data earned one mark (B1) each.",
    chk="d=[2,5,6,9,11,14,18,20]\n"
        "assert d==sorted(d) and len(d)==8 and (d[3]+d[4])/2==10 and (5+6)/2==5.5 and (14+18)/2==16 and 16-5.5==10.5")

P["N-DATA-variance"] = dict(
    intro="The standard deviation measures how far the data typically lie from the mean. "
          "First find each value's deviation: the value minus the mean. Square each deviation so that negatives do not cancel positives, and take the mean of the squares. That is the variance. "
          "The standard deviation is the square root of the variance, which brings it back to the units of the data.",
    example=E("Find the variance and standard deviation of 3, 5, 7, 9, 11 in two ways.",
              ["Mean: (3 + 5 + 7 + 9 + 11)/5 = 35/5 = 7.",
               "Deviations from 7: −4, −2, 0, 2, 4. Their squares: 16, 4, 0, 4, 16, with total 40.",
               "Variance = 40/5 = 8 (the mean of the squared deviations).",
               "Second way: Σx² = 9 + 25 + 49 + 81 + 121 = 285. Then Σx²/n − x̄² = 285/5 − 7² = 57 − 49 = 8. The same.",
               "Standard deviation = √8 = 2√2 ≈ 2.83."],
              "Variance 8, standard deviation √8 ≈ 2.83."),
    statement="Variance = Σ(x − x̄)²/n = Σx²/n − x̄². Standard deviation = √variance, in the same units as the data. OCR AS divides by n.",
    steps=["Variance is defined as the mean of the squared deviations from the mean: Σ(x − x̄)²/n.",
           "Multiply out (x − x̄)² = x² − 2x̄x + x̄² and add over all n values: Σx² − 2x̄Σx + nx̄².",
           "Since Σx = nx̄, this is Σx² − 2nx̄² + nx̄² = Σx² − nx̄². Dividing by n gives Σx²/n − x̄²."],
    symbols=["σ: the Greek small letter sigma. It stands for the standard deviation, and σ² for the variance.",
             "Σx²: square each value first, then add the squares.",
             "deviation: a value minus the mean.",
             "Σ(x − x̄)²: add up the squared deviations."],
    exam_plain="OCR AS divides by n. In P1 jun2022 8(b) only the divide-by-n value 7.93 scored; the calculator's divide-by-(n − 1) value 8.36 did not. "
               "For a frequency table, use Σfx²/Σf − x̄² [P1 jun2024 11(a)(ii)].",
    chk="d=[3,5,7,9,11]; m=sp.Rational(sum(d),5)\n"
        "assert sum(d)==35 and m==7 and [x-m for x in d]==[-4,-2,0,2,4] and sum((x-m)**2 for x in d)==40 and sp.Rational(40,5)==8\n"
        "assert sum(x*x for x in d)==285 and sp.Rational(285,5)-49==8 and 285/5==57\n"
        "assert sp.sqrt(8)==2*sp.sqrt(2) and abs(float(sp.sqrt(8))-2.83)<0.005\n"
        "assert abs((8.36/7.93)**2-10/9)<0.01  # consistent with n = 10: the two divisors differ by sqrt(n/(n-1))")

P["N-DATA-coding"] = dict(
    intro="Sometimes every value is changed by the same rule, such as converting units. "
          "If each x becomes y = ax + b, the mean changes by the same rule. The standard deviation is multiplied by |a| but is not changed by b. "
          "Adding b shifts every value by the same amount, so the gaps between values, and so the spread, stay the same.",
    example=E("Three marks 50, 60, 70 have mean 60 and standard deviation about 8.16. Each mark is changed to y = 2x + 10. Find the new mean and standard deviation.",
              ["New marks: 2 × 50 + 10 = 110, 2 × 60 + 10 = 130, 2 × 70 + 10 = 150.",
               "New mean: (110 + 130 + 150)/3 = 130. The rule gives the same: 2 × 60 + 10 = 130.",
               "Old variance: (10² + 0² + 10²)/3 = 200/3, so the old standard deviation is √(200/3) ≈ 8.16.",
               "New deviations are 20, 0, 20: twice the old ones. The +10 has no effect on them.",
               "New standard deviation: √(800/3) ≈ 16.33, which is 2 × 8.16."],
              "New mean 130, new standard deviation about 16.33."),
    statement="If every value is changed to y = ax + b, then the new mean is ax̄ + b and the new standard deviation is |a| times the old one. Adding a constant moves the data but does not change its spread.",
    steps=["Mean of ax + b: Σ(ax + b)/n = aΣx/n + nb/n = ax̄ + b.",
           "Each deviation becomes (ax + b) − (ax̄ + b) = a(x − x̄). Squaring multiplies each squared deviation by a², so the variance is multiplied by a².",
           "The standard deviation is the square root, and √(a²) = |a|, because a square root is never negative."],
    symbols=["|a|: the absolute value of a, its size without its sign. For example |−3| = 3.",
             "ȳ: the mean of the y-values."],
    exam_plain="⚠ This rule is not named in the H230 specification. It is useful for understanding, and for checking unit conversions such as °C to °F.",
    chk="d=[50,60,70]; y=[2*x+10 for x in d]\n"
        "assert y==[110,130,150] and sp.Rational(sum(y),3)==130 and 2*60+10==130 and sp.Rational(sum(d),3)==60\n"
        "v=sp.Rational(10**2+0+10**2,3); assert v==sp.Rational(200,3) and abs(float(sp.sqrt(v))-8.16)<0.005\n"
        "vy=sp.Rational(sum((t-130)**2 for t in y),3); assert vy==sp.Rational(800,3) and abs(float(sp.sqrt(vy))-16.33)<0.005 and sp.sqrt(vy)==2*sp.sqrt(v)")

P["N-DATA-outliers"] = dict(
    intro="An outlier is a value that lies unusually far from the rest of the data. "
          "'Unusually far' needs a precise test, so two conventions are used. One: more than 1.5 × IQR below Q₁ or above Q₃. Two: more than 2 standard deviations from the mean. "
          "Finding an outlier is a prompt to investigate. Remove it only if it is an error; keep it if it is a genuine value.",
    example=E("Data have Q₁ = 30 and Q₃ = 42. Are 11, 58 and 63 outliers by the 1.5 × IQR rule? Other data have mean 40 and standard deviation 5. Is 52 an outlier by the 2-standard-deviation rule?",
              ["IQR = 42 − 30 = 12, and 1.5 × 12 = 18.",
               "Lower fence: 30 − 18 = 12. Upper fence: 42 + 18 = 60.",
               "11 < 12, so 11 is an outlier. 58 lies between the fences, so it is not. 63 > 60, so 63 is an outlier.",
               "2 standard deviations = 2 × 5 = 10, so the limits are 40 − 10 = 30 and 40 + 10 = 50.",
               "52 > 50, so 52 is an outlier by this rule."],
              "11 and 63 are outliers, 58 is not. 52 is an outlier by the 2-standard-deviation rule."),
    statement="Common definitions of an outlier: more than 1.5 × IQR below Q₁ or above Q₃, or more than 2 standard deviations from the mean. "
              "Investigate an outlier: remove it only if it is an error, and keep it if it is a genuine value.",
    steps=["The 1.5 × IQR rule is a convention built on the quartiles: the fences are Q₁ − 1.5 × IQR and Q₃ + 1.5 × IQR.",
           "The 2-standard-deviation rule is a convention built on the mean and standard deviation: the limits are x̄ − 2σ and x̄ + 2σ."],
    symbols=["outlier: a value unusually far from the rest of the data, by an agreed rule.",
             "fence: the cut-off value beyond which a data value counts as an outlier."],
    exam_plain="Show the rule being used for both fences, then conclude [P1 jun2025 9(d)]. "
               "In P1 jun2023 10(c), x̄ − 2σ = 57.7 − 2 × 6.20 = 45.3 earned the method mark (M1).",
    chk="assert 42-30==12 and 1.5*12==18 and 30-18==12 and 42+18==60 and 11<12 and 12<58<60 and 63>60\n"
        "assert 2*5==10 and 40-10==30 and 40+10==50 and 52>50 and abs(57.7-2*6.20-45.3)<1e-9")

P["N-DATA-cleaning"] = dict(
    intro="Cleaning data means checking a data set before analysing it, and dealing with entries that are wrong, missing or not numbers. "
          "An impossible value, such as a negative rainfall, is an error and is removed. "
          "Missing entries are left out, which reduces the number of values n. Each decision should be stated with its reason.",
    example=E("The ages of six people are recorded as 34, 29, 340, 41, (blank), 27. Clean the data and find the mean age.",
              ["340 is not a possible human age, so it is an error. Remove it.",
               "The blank is missing data. Leave it out.",
               "That leaves 4 values: 34, 29, 41, 27.",
               "Mean = (34 + 29 + 41 + 27)/4 = 131/4 = 32.75."],
              "After removing the error and the missing value, the mean age is 32.75 years, from n = 4."),
    statement="Before analysing data: remove impossible values (errors), decide how to treat missing values and entries such as 'tr', check units, and justify each decision in context.",
    steps=["Statistics are calculated from recorded measurements. An impossible value is not a measurement of anything, so it does not belong in the calculation.",
           "Outliers are a different issue: they are unusual but possibly real values, which are investigated rather than removed automatically."],
    symbols=["'tr': in the weather tables of the large data set, a trace of rain: less than 0.05 mm. It is a real value, not missing.",
             "n/a: not available, meaning the value is missing."],
    exam_plain="Not examined on its own. It appears inside large-data-set questions, where each decision needs a reason in context.",
    chk="d=[34,29,41,27]; assert len(d)==4 and sum(d)==131 and float(sp.Rational(131,4))==32.75 and 0.05>0")

P["N-DATA-histogram"] = dict(
    intro="A histogram shows grouped continuous data as bars with no gaps between them. The area of each bar, not its height, represents the frequency. "
          "This matters when classes have different widths: a wide class would look too important if its height showed the frequency. "
          "So the height is the frequency density: frequency ÷ class width.",
    example=E("Classes: 0 ≤ x < 10 with frequency 20, 10 ≤ x < 15 with frequency 30, 15 ≤ x < 30 with frequency 45. Find the bar heights, and estimate how many values lie in 10 ≤ x < 12.",
              ["Class widths: 10 − 0 = 10, 15 − 10 = 5, 30 − 15 = 15.",
               "Frequency densities: 20/10 = 2, 30/5 = 6, 45/15 = 3. These are the bar heights.",
               "Check one area: width 5 × height 6 = 30, the frequency of that class.",
               "Assume the values in 10 ≤ x < 15 are spread evenly. The part from 10 to 12 has width 2.",
               "Estimated frequency = 2 × 6 = 12."],
              "Heights 2, 6 and 3. About 12 values lie in 10 ≤ x < 12."),
    statement="In a histogram the area of each bar is proportional to its frequency. With the usual scale, frequency density = frequency ÷ class width. "
              "To estimate the frequency in part of a class, assume the values are spread evenly across it.",
    steps=["Area is the defined choice. If heights showed frequency, a class twice as wide would look twice as big for no good reason.",
           "A bar is a rectangle, so its area = width × height = class width × frequency density = frequency."],
    symbols=["frequency density: frequency ÷ class width. It is the height of a histogram bar.",
             "class width: the upper boundary minus the lower boundary of a class.",
             "continuous data: measurements that can take any value in a range, such as length or time."],
    exam_plain="If the vertical scale is not given, use one known class to find how area converts to frequency, then scale the other bars [P1 nov2020 8(a)]. "
               "In P1 nov2020 8(b), half of each of two neighbouring classes gave ½ × 24 + ½ × 12 = 18.",
    chk="assert (10-0,15-10,30-15)==(10,5,15) and (20/10,30/5,45/15)==(2,6,3) and 5*6==30 and 12-10==2 and 2*6==12 and 24/2+12/2==18")

P["N-DATA-diagrams"] = dict(
    intro="Different diagrams suit different kinds of data. Categorical data (labels such as colours) use bar charts or pie charts. "
          "Grouped continuous data use histograms. A box plot summarises one numerical variable with five values and is good for comparing groups. "
          "A cumulative frequency graph lets you read off the median and percentiles. A scatter diagram shows two variables measured on the same items.",
    example=E("80 values are grouped and drawn as a cumulative frequency graph. Which values do you read off for the median and the quartiles? And what five values does a box plot show for data with smallest 2, Q₁ 5.5, median 10, Q₃ 16 and largest 20?",
              ["Median: half of 80 is 40, so read across from 40 on the cumulative frequency axis.",
               "Q₁: a quarter of 80 is 20. Q₃: three quarters of 80 is 60.",
               "Box plot: a box from Q₁ = 5.5 to Q₃ = 16 with a line at the median 10.",
               "Whiskers run out to the smallest value 2 and the largest value 20."],
              "Read at 40 (median), 20 (Q₁) and 60 (Q₃). The box plot shows 2, 5.5, 10, 16 and 20."),
    statement="Box plots show the smallest value, Q₁, the median, Q₃ and the largest value, with outliers marked. Cumulative frequency graphs let you read medians and percentiles. "
              "Bar charts and pie charts suit categorical data. Histograms suit continuous grouped data. Scatter diagrams show two variables. Choose the diagram that fits the data type and the question.",
    steps=["Data types are defined: categorical (labels), discrete (separate values) or continuous (any value in a range). The type decides which diagrams make sense.",
           "Histograms show continuous grouped data, with area representing frequency.",
           "Box plots draw the quartiles and the median, so they show where the data are centred and how spread out they are."],
    symbols=["box plot: a box from Q₁ to Q₃ with a line at the median, and whiskers out to the smallest and largest values.",
             "cumulative frequency: the running total of frequencies up to each value.",
             "categorical data: data that are labels or categories, not numbers.",
             "discrete data: numerical data that can only take separate values, such as counts."],
    exam_plain="Give the reason from the data type. In P1 jun2019 8(b), a histogram could not be drawn because 'the data are not numerical (categorical)'.",
    chk="assert 80/2==40 and 80/4==20 and 3*80/4==60 and 2<5.5<10<16<20")

P["N-DATA-compare"] = dict(
    intro="Comparing two distributions means saying how two sets of data differ. "
          "A full comparison has two parts. One is a measure of location: where the data are centred, such as the median or the mean. "
          "The other is a measure of spread, such as the IQR or the standard deviation. Each part gives the numbers and says what they mean in the situation.",
    example=E("Weekly rainfall in Town A has median 12 mm and IQR 9 mm. In Town B the median is 8 mm and the IQR is 4 mm. Compare.",
              ["Location: 12 > 8, so Town A had more rain in a typical week.",
               "Spread: 9 > 4, so Town A's weekly rainfall varied more from week to week.",
               "Put both into the context of rainfall."],
              "On average Town A had more rain per week than Town B (median 12 mm against 8 mm). Town B's weekly rainfall was more consistent (IQR 4 mm against 9 mm)."),
    statement="A full comparison names one measure of location and one of spread, compares them with the numbers, and says what each means in context.",
    steps=["Location and spread are separate defined summaries, so a comparison needs one of each.",
           "Mean with standard deviation is the other usual pair. It suits data that are not skewed."],
    symbols=["location (average): a value describing where the data are centred.",
             "spread: how far apart the values are.",
             "skewed: lopsided, with a long tail of values on one side.",
             "distribution: the pattern of how the values of a data set are spread out."],
    exam_plain="When the groups are different sizes, compare proportions, not raw numbers. In P1 jun2018 13(iii), a comparison of numbers was refused.",
    chk="assert 12>8 and 9>4")

P["N-DATA-correlation"] = dict(
    intro="A scatter diagram plots one point for each item, using two measurements of that item as the point's coordinates. "
          "Correlation describes how closely the points lie to a straight line. With positive correlation, higher x goes with higher y. With negative correlation, higher x goes with lower y. "
          "A regression line y = a + bx is a straight line fitted to the points and used to predict y from x.",
    example=E("Data with x from 4 to 20 have regression line y = 12 + 2.5x. Predict y at x = 10 and at x = 50, and comment on reliability.",
              ["At x = 10: y = 12 + 2.5 × 10 = 37.",
               "At x = 50: y = 12 + 2.5 × 50 = 137.",
               "x = 10 is inside the range of the data (4 to 20). This is interpolation, which is reasonably reliable.",
               "x = 50 is far outside the range. This is extrapolation: the straight-line pattern may not continue, so it is unreliable."],
              "37 (reasonably reliable) and 137 (unreliable)."),
    statement="Correlation describes how close points lie to a straight line: positive, negative or none, and strong or weak. "
              "A regression line y = a + bx predicts y from x. Interpolation (inside the data range) is reasonably reliable, and extrapolation (outside it) is not. "
              "Separate clusters of points can suggest sub-groups.",
    steps=["Each pair of measurements is plotted as a point (x, y) using coordinates.",
           "A regression line is a straight-line model y = a + bx, where a is the y-intercept and b is the gradient.",
           "Correlation is a defined measure of how close the points are to a straight line. It says nothing about curved patterns."],
    symbols=["correlation: how closely the points of a scatter diagram lie to a straight line.",
             "regression line: the straight line fitted to the data to predict y from x.",
             "interpolation: predicting inside the range of the data; extrapolation: predicting outside it.",
             "linear: to do with straight lines."],
    exam_plain="State the type of correlation in context: 'negative correlation: the more hours studied, the less earned' [P1 jun2022 8(a)].",
    chk="assert 12+2.5*10==37 and 12+2.5*50==137 and 4<=10<=20 and 50>20")

P["N-DATA-causation"] = dict(
    intro="Causation means that changing one variable makes the other change. Correlation only says that the two change together. "
          "A correlation can come from causation in either direction, from a third variable that drives both, or from coincidence. "
          "Data on the two variables alone cannot tell these apart.",
    example=E("Towns with more fire engines have more fire damage. Do fire engines cause fire damage?",
              ["Ask what else could make both larger.",
               "Bigger towns have more fire engines and also more buildings that can catch fire.",
               "So town size, a third variable, can explain the correlation without either causing the other."],
              "No. The correlation shows the two go together, but town size can explain it. Correlation alone does not show cause."),
    statement="Two variables can be correlated because one causes the other, because a third variable drives both, or by coincidence. Correlation alone never shows which.",
    steps=["Correlation measures how two variables move together. It treats them the same way round, so it holds no information about which one, if either, causes the other.",
           "'A and B happen together' is a different statement from 'A causes B'. The first does not imply the second."],
    symbols=["causation: one variable changing makes another change.",
             "third (confounding) variable: another quantity that affects both variables being compared."],
    exam_plain="Offer a third variable rather than a cause. 'A third factor, such as ability, could affect both' scored in P1 jun2025 9(b).",
    chk="pass  # no numbers in this entry")
