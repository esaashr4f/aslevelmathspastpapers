D = {}

def E(id, intro, q, lines, ans, statement, steps, symbols=None, exam=None, chk=None):
    d = {"intro": intro, "example": {"question": q, "lines": lines, "answer": ans},
         "statement": statement, "steps": steps}
    if symbols: d["symbols"] = symbols
    if exam: d["exam_plain"] = exam
    d["chk"] = chk
    D[id] = d

# ---------------- Binomial ----------------
E("N-BIN-factorial",
  "n! (said 'n factorial') is the product of every whole number from n down to 1. So 4! = 4 × 3 × 2 × 1 = 24. "
  "It matters because n! is exactly the number of different orders you can put n different objects in. "
  "Factorials are the building blocks of the counting numbers used in binomial expansions.",
  "How many different orders can 4 books A, B, C and D stand in on a shelf?",
  ["The first place can hold any of the 4 books: 4 choices.",
   "Whichever book went first, 3 books are left for the second place: 3 choices.",
   "Then 2 choices for the third place, and 1 book is left for the last place.",
   "Every choice can follow every earlier choice, so the numbers of choices multiply: 4 × 3 × 2 × 1 = 24."],
  "24 orders, which is 4!.",
  "For a whole number n ≥ 1, n! means n × (n − 1) × … × 2 × 1. It counts the orders of n different objects. 0! is defined to be 1.",
  ["To arrange n objects you have n choices for the first place, then n − 1 for the second, and so on. Choices made one after another multiply.",
   "So n! counts the arrangements. Also n! = n × (n − 1)!, because after the first choice you arrange the n − 1 objects that are left.",
   "Put n = 1 into n! = n × (n − 1)! to get 1 = 1 × 0!. So 0! must be 1 for the rule to keep working, and there is exactly one way to arrange nothing."],
  ["n!: read 'n factorial'. It means n × (n − 1) × … × 2 × 1.",
   "0!: defined as 1.",
   "…: 'and so on', continuing the same pattern."],
  "Your calculator has an x! key. In the exam, factorials mostly appear inside the formula for ⁿCr.",
  "import math; assert math.factorial(4)==24==4*3*2*1 and math.factorial(1)==1*math.factorial(0)==1")

E("N-BIN-nCr",
  "ⁿCr (said 'n choose r') is the number of different groups of r objects you can pick from n different objects, when the order of picking does not matter. "
  "Picking Ann then Bob gives the same pair as Bob then Ann. "
  "These numbers turn out to be the coefficients in the expansion of (a + b)ⁿ. A coefficient is the number multiplying a term.",
  "How many different pairs can be chosen from 4 people A, B, C and D?",
  ["Count ordered picks first: 4 choices for the first person, then 3 for the second, so 4 × 3 = 12.",
   "Each pair was counted twice, once in each order (AB and BA). That is 2! = 2 times.",
   "Divide out the repeats: 12 ÷ 2 = 6.",
   "List them to check: AB, AC, AD, BC, BD, CD. That is 6.",
   "The formula gives 4!/(2! × 2!) = 24/(2 × 2) = 6."],
  "⁴C₂ = 6.",
  "The number of ways to choose r objects from n, ignoring order, is n! divided by r! × (n − r)!. Choosing which r to take is the same as choosing which n − r to leave, so ⁿCr = ⁿCₙ₋ᵣ.",
  ["Put all n objects in a row (n! ways) and call the first r of them 'chosen'.",
   "Each group of r appears r! × (n − r)! times in that count. Shuffling the chosen ones among themselves, or the others among themselves, gives the same group. So divide n! by r!(n − r)!.",
   "Picking which r to take decides which n − r you leave. So the two counts are equal: ⁿCr = ⁿCₙ₋ᵣ."],
  ["ⁿCr: read 'n choose r'. The number of ways to choose r objects from n when order does not matter. It is also written as n above r inside tall round brackets, and as nCr on a calculator.",
   "coefficient: the number multiplying a term. In 6x², the coefficient of x² is 6."],
  "Your calculator's nCr key gives these numbers directly.",
  "import math; assert 4*3==12 and 12//2==6 and math.comb(4,2)==6==math.factorial(4)//(math.factorial(2)*math.factorial(2)) and math.factorial(4)==24")

E("N-BIN-pascal",
  "Pascal's triangle is a triangle of numbers in which row n lists ⁿC₀, ⁿC₁, …, ⁿCₙ. "
  "Each row starts and ends with 1, and every other number is the sum of the two numbers above it. "
  "It gives you the coefficients of (a + b)ⁿ for small n without a calculator.",
  "Build row 4 of the triangle from row 3, which is 1 3 3 1.",
  ["Start with 1, because there is one way to choose nothing.",
   "Add neighbouring pairs of row 3: 1 + 3 = 4, 3 + 3 = 6, 3 + 1 = 4.",
   "End with 1, because there is one way to choose everything.",
   "Check one entry with the formula: ⁴C₂ = 6, which matches."],
  "1 4 6 4 1.",
  "ⁿCr = ⁿ⁻¹Cᵣ₋₁ + ⁿ⁻¹Cr. In words: each entry of Pascal's triangle is the sum of the two entries above it.",
  ["Fix one object X. Groups that contain X: choose the other r − 1 from the n − 1 objects left. Groups without X: choose all r from the n − 1 objects left.",
   "No group is in both cases and every group is in one of them, so the two counts add to give ⁿCr."],
  None, None,
  "import math; assert [math.comb(4,r) for r in range(5)]==[1,4,6,4,1] and 1+3==4 and 3+3==6 and [math.comb(3,r) for r in range(4)]==[1,3,3,1]")

E("N-BIN-theorem",
  "The binomial theorem tells you how to multiply out (a + b)ⁿ without doing it one bracket at a time. "
  "A binomial is an expression with two terms, such as a + b. "
  "The coefficient of each term in the answer is a choose number ⁿCr. "
  "This saves a lot of work: (2 − 5x)⁵ is five brackets multiplied together.",
  "Expand (1 + x)³ fully.",
  ["(1 + x)³ means (1 + x)(1 + x)(1 + x).",
   "Each term of the answer comes from picking 1 or x from each of the 3 brackets and multiplying.",
   "Pick x from no brackets: ³C₀ = 1 way, giving 1.",
   "Pick x from exactly 1 bracket: ³C₁ = 3 ways, giving 3x.",
   "Pick x from exactly 2 brackets: ³C₂ = 3 ways, giving 3x².",
   "Pick x from all 3 brackets: ³C₃ = 1 way, giving x³."],
  "(1 + x)³ = 1 + 3x + 3x² + x³.",
  "For a positive whole number n, (a + b)ⁿ = aⁿ + ⁿC₁aⁿ⁻¹b + ⁿC₂aⁿ⁻²b² + … + bⁿ. There are n + 1 terms. In each term the powers of a and b add up to n.",
  ["(a + b)ⁿ is n copies of the bracket multiplied together. Multiplying out picks a or b from every bracket, in every possible way, and adds the products.",
   "If you pick b from exactly r of the brackets, the product is aⁿ⁻ʳbʳ. There are ⁿCr ways to choose which r brackets.",
   "The order of multiplying does not change a product, so all those ⁿCr products are equal. They collect into one term, ⁿCr aⁿ⁻ʳbʳ.",
   "When b contains a number, such as −5x, the power applies to both parts: (−5x)ʳ = (−5)ʳ × xʳ."],
  ["binomial: an expression with two terms, such as a + b or 2 − 5x.",
   "Σ: 'add up'. Σ ⁿCr aⁿ⁻ʳbʳ (r = 0 to n) means: work out ⁿCr aⁿ⁻ʳbʳ for r = 0, 1, 2, …, n and add the results.",
   "ascending powers of x: the terms in the order x⁰, x¹, x², and so on."],
  "Put the second term in a bracket with its sign, such as (−5x), before raising it to a power. 'First three terms in ascending powers of x' means the term with no x, then the x term, then the x² term.",
  "x=sp.symbols('x'); assert sp.expand((1+x)**3)==1+3*x+3*x**2+x**3 and [sp.binomial(3,r) for r in range(4)]==[1,3,3,1]")

E("N-BIN-general-term",
  "Often a question wants one term of an expansion, not all of them. "
  "Every term of (a + b)ⁿ has the same shape, ⁿCr aⁿ⁻ʳbʳ. "
  "So you write that general term and pick the r that gives the power of x you want. "
  "The coefficient of xᵏ is the number multiplying xᵏ in that term.",
  "Find the coefficient of x² in (3 + 2x)⁵.",
  ["Here a = 3, b = 2x and n = 5. The x² term needs b picked twice, so r = 2.",
   "The term is ⁵C₂ × 3³ × (2x)².",
   "⁵C₂ = 10, 3³ = 27 and (2x)² = 4x².",
   "Multiply the numbers: 10 × 27 × 4 = 1080."],
  "1080. The term is 1080x².",
  "The term containing xᵏ in (a + bx)ⁿ is ⁿCk aⁿ⁻ᵏ(bx)ᵏ. If x appears in both parts of the bracket, as in (x + 2/x)ⁿ, write the general term, collect the powers of x, and solve for r.",
  ["Every term of the expansion has the form ⁿCr aⁿ⁻ʳbʳ, by the binomial theorem.",
   "Collect the powers of x by adding them, using the index law for multiplying: x⁶⁻ʳ × x⁻ʳ = x⁶⁻²ʳ.",
   "Write 1/x as x⁻¹, so a power of 1/x becomes a negative power of x.",
   "Set the collected power equal to the power you want. This gives a simple equation for r."],
  ["general term: the formula ⁿCr aⁿ⁻ʳbʳ that gives any one term once you choose r.",
   "term independent of x (constant term): the term with no x in it, which means x⁰."],
  None,
  "x=sp.symbols('x'); assert sp.binomial(5,2)==10 and 3**3==27 and 10*27*4==1080 and sp.expand((3+2*x)**5).coeff(x,2)==1080")

E("N-BIN-find-unknown",
  "Sometimes a question gives you a coefficient and hides a number in the bracket as a letter, such as k. "
  "You write the coefficient with k still in it, set it equal to the given value, and solve. "
  "This is the general-term method run backwards.",
  "The coefficient of x in (1 + kx)⁶ is 18. Find k.",
  ["The x term is ⁶C₁ × 1⁵ × (kx)¹.",
   "⁶C₁ = 6, so the term is 6kx.",
   "Set the coefficient equal to the given value: 6k = 18.",
   "Divide both sides by 6: k = 3."],
  "k = 3.",
  "Write the required term with the unknown kept in. Set its coefficient equal to the given number, and solve. Two choose numbers ⁿCr and ⁿCs with r ≠ s are equal exactly when r + s = n.",
  ["Write the term you need with the unknown kept in, using the general term.",
   "Set its coefficient equal to the value given, and solve that equation.",
   "If the equation becomes k² = 9, both k = 3 and k = −3 work, because a negative times a negative is positive.",
   "Choosing r to take is the same as choosing n − r to leave, so ⁿCr = ⁿCₙ₋ᵣ. That is why equal coefficients come in pairs whose r values add to n."],
  None, None,
  "k=sp.symbols('k'); assert sp.binomial(6,1)==6 and sp.solve(6*k-18,k)==[3] and set(sp.solve(k**2-9,k))=={3,-3}")

E("N-BIN-product-of-brackets",
  "Some questions multiply a binomial expansion by another short bracket, such as (1 + 2x)(3 − x)⁴, and ask for one coefficient. "
  "You do not need the whole product. "
  "Only a few pairs of terms multiply to give the power of x you want.",
  "Find the coefficient of x in (2 + x)(1 + 3x)⁴.",
  ["Expand (1 + 3x)⁴ as far as the x term: 1 + ⁴C₁(3x) + … = 1 + 12x + …",
   "An x term in the product comes from 2 × 12x or from x × 1.",
   "2 × 12x = 24x and x × 1 = x.",
   "Add them: 24x + x = 25x."],
  "25.",
  "For the coefficient of xᵏ in (c + dx)(a + bx)ⁿ, take c times the coefficient of xᵏ in the expansion, plus d times the coefficient of xᵏ⁻¹. Only those two pairings produce xᵏ.",
  ["Expand the binomial only as far as the powers you need.",
   "Multiplying out (c + dx)(…) multiplies every term of the expansion by c and, separately, by dx.",
   "x × xᵏ⁻¹ = xᵏ, so only the xᵏ and xᵏ⁻¹ terms of the expansion can produce xᵏ."],
  None, None,
  "x=sp.symbols('x'); assert sp.binomial(4,1)*3==12 and 2*12+1==25 and sp.expand((2+x)*(1+3*x)**4).coeff(x,1)==25")
