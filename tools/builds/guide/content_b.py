C['find-expression'] = dict(
  label="Find an expression",
  recognise=dict(
    command_words=["Find", "Express", "Write down", "Determine", "State", "Use differentiation from first principles to find", "Expand", "Factorise"],
    mark_pattern="B1 per term or constant (completed square B1 B1 B1); M1 A1 A1 for differentiation, integration and expansions",
    notes="The answer is algebra, not a number: a derivative, an integral, an expansion, a completed square, a transformed equation y = …, a vector in a and c, or an answer 'in terms of g'. Mostly routine (39 of 55 at difficulty 1) and examiners rated over half 'well'; marks go on form and notation."),
  what_to_write=[
    "Rewrite before you operate: √x = x^(1/2), 5/x³ = 5x⁻³, (√x/x²)² as one power.",
    "Differentiate/integrate term by term; write 'dy/dx =' or 'f′(x) =' on the left.",
    "Integrals: raise the power, divide by the new power, add + c on every indefinite integral, no ∫ or dx in the answer.",
    "Finding a curve from dy/dx: integrate with + c, substitute the given point to find c on a separate line, then write the full 'y = …'.",
    "Expansions: bracket every term with its sign, e.g. (−2x)³ and (kx/3)², write coefficients simplified and in ascending powers if asked; give the term (with x) if the term is asked.",
    "Completed square a(x + b)² + c: factor out a first, halve inside, multiply the correction back by a.",
    "Transformations of curves: replace x by (x − a) for a translation of a in the +x direction, x by x/k for a stretch factor k parallel to the x-axis; always start the answer 'y ='.",
    "First principles: write [f(x + h) − f(x)]/h, expand, cancel h, then 'as h → 0' (or lim) before the result. Substituting h = 0 loses the mark.",
    "Under DR (surds, factorising a cubic): show the conjugate multiplication or the division/inspection line; 'factorise completely' means all linear factors.",
    "Mechanics 'in terms of g': keep g symbolic (27g/10)."],
  model=dict(
    question="A curve has gradient dy/dx = 6x² − 4x + 1 and passes through the point (1, 5). Find the equation of the curve. [4]",
    marks=4,
    lines=[
      dict(text="y = ∫(6x² − 4x + 1) dx = 2x³ − 2x² + x + c", mark="M1 A1", why="M1: powers raised by 1 for at least two terms; A1: all terms correct with + c."),
      dict(text="At (1, 5): 5 = 2(1)³ − 2(1)² + 1 + c = 1 + c", mark="M1", why="The given point substituted into the integrated expression including c."),
      dict(text="c = 4, so y = 2x³ − 2x² + x + 4", mark="A1", why="Correct constant and the full equation written with 'y ='.")]),
  ms_awards=[
    "B marks for each correct term or constant; M1 A1 for a method (power rule, binomial coefficients) then a fully correct result.",
    "Unsimplified but correct derivatives and integrals are accepted; isw for later wrong simplification.",
    "+ c is required for the final mark of an indefinite integral (penalised once across linked parts).",
    "First principles: marks for the difference quotient, the expansion, the division by h and the limit notation; standard differentiation scores 0.",
    "An equation of a transformed curve needs 'y ='; a coordinate answer where a position vector is asked is capped."],
  habits=[
    "Write negative and fractional powers before differentiating or integrating.",
    "Put brackets round every term you raise to a power.",
    "Finish curve answers with 'y = …'.",
    "Check a translation by testing one point on the new curve."],
  lost=[
    "p1 jun2024 9: terms cancelled instead of factors; a^(3/2) not converted to the required √ form (rated poor).",
    "p1 jun2022 5(b): limits substituted in the wrong order and calculator relied on instead of the integral from (a).",
    "p2 jun2024 1(b), p2 jun2023 7(b): strict inequalities although boundaries were included; wrong side of a curve.",
    "p2 jun2019 3(b), p2 jun2022 5(c): translation in the wrong direction (x + 2 for 2 units right) or 'y =' omitted.",
    "p2 nov2020 4(b): stopped at linear × quadratic when asked to factorise completely; no division shown under DR.",
    "p1 jun2023 2(c): coordinates given where position vectors were asked (max 1).",
    "p2 jun2022 8(a), p1 jun2026 5(b): h set to 0 instead of a limit in first principles."],
  examples=[(1,"jun2018","4(b)"),(2,"jun2024","1(a)"),(1,"jun2022","5(a)"),(2,"jun2022","8(a)"),(2,"nov2020","4(b)"),(1,"jun2024","9"),(2,"nov2021","6(b)")])

C['find-equation'] = dict(
  label="Find the equation of a line, tangent, normal or circle",
  recognise=dict(
    command_words=["Find", "Determine", "Hence determine", "Write down", "State"],
    mark_pattern="M1 (gradient from dy/dx) M1 (perpendicular gradient) M1 (y − y₁ = m(x − x₁)) A1 (required form); circles B1 centre B1 r² then M1 A1",
    notes="The answer is an equation, usually in a stated form (ax + by + c = 0 with integers, y = 3x + c with c exact, (x − a)² + (y − b)² = r²). Four of the 13 parts were DR; examiners rated 40% poor, mostly for tangent/normal mix-ups and form."),
  what_to_write=[
    "Find the point: both coordinates (substitute x into the curve, not into dy/dx).",
    "Find the gradient: differentiate (rewrite roots as powers first) and substitute the x-value.",
    "Normal: gradient −1/m. Tangent to a circle: perpendicular to the radius, so −1/(gradient of radius). At a turning point the normal is vertical, x = constant.",
    "Use y − y₁ = m(x − x₁) with the numbers in.",
    "Rearrange to exactly the requested form: all terms on one side, integer coefficients, '= 0'; keep c exact (simplify e^(3 ln 2) = 8).",
    "Circles: complete the square on x and y, write (x − a)² + (y − b)² = r² with r² evaluated on the right (not r); centre (a, b).",
    "Tangency or 'touches' conditions: substitute the line into the curve and set the discriminant = 0; reject the solution that breaks a stated condition (positive gradient).",
    "Under DR: show the derivative, the substitution and each rearrangement line."],
  model=dict(
    question="Find the equation of the normal to the curve y = x² − 8√x at the point where x = 4. Give your answer in the form ax + by + c = 0, where a, b and c are integers. [5]",
    marks=5,
    lines=[
      dict(text="At x = 4: y = 16 − 8(2) = 0, so the point is (4, 0)", mark="B1", why="y-coordinate from the curve."),
      dict(text="dy/dx = 2x − 4x^(−1/2)", mark="M1", why="√x rewritten as x^(1/2) and differentiated."),
      dict(text="At x = 4: dy/dx = 8 − 4/2 = 6, so the normal gradient is −1/6", mark="M1", why="Gradient evaluated and the negative reciprocal taken."),
      dict(text="y − 0 = −(1/6)(x − 4)", mark="M1", why="Straight-line equation through the point with the normal gradient."),
      dict(text="6y = −x + 4 ⇒ x + 6y − 4 = 0", mark="A1", why="Integer coefficients, '= 0' form as requested.")]),
  ms_awards=[
    "M1 for differentiating and substituting the x-value; M1 for the negative reciprocal; M1 for using y − y₁ = m(x − x₁) with their values; A1 for the required form (any integer multiple accepted).",
    "Circle: B1 centre, B1 r² (FT), then M marks for the geometry (perpendicular distance, normals meeting, discriminant).",
    "A1 is cao in the stated form; y = ½x − 5 when ax + by + c = 0 is asked loses it."],
  habits=[
    "Write 'tangent gradient = …, normal gradient = …' as two labelled lines.",
    "Clear fractions by multiplying the whole equation, then move everything to one side.",
    "Check that the point lies on your final line."],
  lost=[
    "p2 jun2019 2(c): y = −17 (the tangent) given for the normal at a minimum point.",
    "p2 jun2023 7(a): tangent gradient used for the normal; answer not in integer '= 0' form.",
    "p2 jun2024 5(b): c left as a decimal when exact was required.",
    "p1 jun2018 8: circle left as (x − 0)² + (y − 5)² = 20, and tangent gradients used instead of normals.",
    "p2 nov2020 6, p2 jun2023 6(e): r instead of r² on the right-hand side.",
    "p1 jun2022 3(a): two quadratics equated instead of isolating the line to draw."],
  examples=[(2,"jun2019","2(c)"),(2,"jun2025","1"),(2,"jun2023","7(a)"),(2,"nov2020","3"),(1,"jun2018","8"),(1,"nov2021","9")])

C['explain'] = dict(
  label="Explain / justify / comment",
  recognise=dict(
    command_words=["Explain", "Comment", "Give a reason", "Suggest", "State, with a reason", "Use … to determine (nature)"],
    mark_pattern="B1 (23 of 34 parts are a single B1); occasionally B1* B1dep* or M1 A1",
    notes="A judgement about a claim, a method, an error or a feature, not a model assumption. Mostly Paper 1 statistics and Large Data Set questions. The worst-answered type: 65% of reviewed parts poor, none well. Answers fail by being generic, out of context or uncommitted."),
  what_to_write=[
    "Commit first: 'No, the student is wrong', 'Yes, I agree', 'Maximum'. Then 'because …'.",
    "Give one specific, checkable reason tied to this question: quote a value, a named category, an age band, the coefficient's sign, the sign of d²y/dx².",
    "Use the right statistical word: proportion vs number; correlation, not causation; estimate because the exact values in each class are unknown.",
    "Compare both sides when a comparison is implied (both areas, both columns, both age groups).",
    "Nature of a stationary point: evaluate d²y/dx² at the point, state its sign, then conclude.",
    "Graph-count arguments: rearrange the equation into f(x) = g(x) that matches the sketch, then 'the curves meet once, so one real root'.",
    "Give exactly the number of reasons asked; an extra wrong reason can cancel a right one.",
    "One or two short sentences; no essays, no hedging."],
  model=dict(
    question="A student says: 'The gradient of y = x³ is zero at the origin, so the curve has a maximum or a minimum there.' Explain why the student is wrong. [2]",
    marks=2,
    lines=[
      dict(text="dy/dx = 3x², which is positive for x < 0 and for x > 0 (e.g. 3 at x = −1 and at x = 1).", mark="B1", why="Specific evidence: the sign of the gradient either side of the point."),
      dict(text="The gradient does not change sign, so the origin is a point of inflection, not a maximum or minimum.", mark="B1", why="Clear verdict linked to the evidence.")]),
  ms_awards=[
    "B1 for a correct, specific reason in context; generic textbook statements ('more representative', 'easier to read', 'skew') are listed as B0.",
    "B1* B1dep*: the second mark needs the first (e.g. a choice, then a data-based reason).",
    "Statistics: number vs proportion confusions are refused; 'correlation is not causation' alone does not earn a mark that asks for a reason.",
    "Calculus explanations need the value or sign of the derivative, not just the word 'minimum'."],
  habits=[
    "Start with yes/no or the choice.",
    "Underline the context nouns in the question and reuse them.",
    "Quote one number from the data.",
    "Stop after the reason asked for."],
  lost=[
    "p1 jun2019 9(c): generic 'skew' instead of pointing to the specific outlier.",
    "p1 jun2023 10(b)(ii): 'because midpoints are used' without saying the values within classes are unknown.",
    "p1 jun2024 12(b): no explicit agree/disagree.",
    "p1 jun2025 9(b): a causal story offered when a confounding factor was wanted.",
    "p2 nov2020 2(b): one intersection stated without linking x ln x − k = 0 to ln x = k/x.",
    "p1 jun2024 5(b): 'minimum' asserted without the sign of d²y/dx².",
    "p2 jun2018 4(iii): r = 0 case omitted when explaining how r controls the number of roots."],
  examples=[(1,"jun2026","10(c)"),(1,"jun2024","5(b)"),(1,"jun2023","10(b)(ii)"),(1,"jun2025","9(b)"),(2,"nov2020","2(b)"),(2,"jun2018","4(iii)"),(1,"jun2025","9(e)")])

C['interpret'] = dict(
  label="Interpret in context",
  recognise=dict(
    command_words=["Explain (what … represents)", "Suggest", "State", "Give", "Identify", "Describe", "Give a geometrical interpretation", "Use data"],
    mark_pattern="B1 or B1 B1; occasionally M1 E1 or B1* B1dep*",
    notes="Give the meaning of a number, parameter, gradient, correlation or result in the real situation. Mostly Large Data Set and modelling questions. Context is the mark: a correct statement about the graph instead of the situation scores 0."),
  what_to_write=[
    "Name the real quantity and its unit: 'the room temperature, 20 °C', 'the initial number of members'.",
    "For a parameter in a model: say what happens at t = 0 or as t → ∞ in words of the context.",
    "For correlation: name both variables and the direction ('areas with a higher proportion of X tend to have a lower proportion of Y').",
    "For a choice from data: name the item and give one data-based reason, quoting the figure.",
    "For algebraic results: translate the condition (discriminant = 0 means the line is a tangent to the circle; k = 0 means Q is at A).",
    "Use proportion/percentage words when the chart shows proportions; number words when it shows counts.",
    "Make two different points when two are asked (strength, direction, outlier, subgroup)."],
  model=dict(
    question="The temperature T °C of a cup of tea t minutes after it is made is modelled by T = 20 + 65e^(−0.04t). Explain the meaning of the numbers 20 and 65 in this model. [2]",
    marks=2,
    lines=[
      dict(text="20: the temperature of the room (in °C), which the tea's temperature approaches as t increases.", mark="B1", why="Long-term value interpreted in context, not 'the asymptote'."),
      dict(text="65: how many degrees hotter than the room the tea is when it is made (initial temperature 20 + 65 = 85 °C).", mark="B1", why="Initial excess over room temperature in context.")]),
  ms_awards=[
    "B1 for each correct contextual meaning; graph language alone ('y-intercept', 'asymptote') is not enough.",
    "LDS: proportions, specific age bands or LA types must be referred to; 'number' is refused where the data are proportions (SC at most).",
    "E1 for interpreting a mathematical condition (tangent, at rest, ahead) correctly."],
  habits=[
    "Copy the context nouns from the stem.",
    "Include units.",
    "Check the claim against the chart's axis label (number or proportion)."],
  lost=[
    "p1 jun2018 13(iii): numbers compared instead of proportions.",
    "p1 jun2022 7(b): 'line meets circle' without 'tangent' or 'touches'.",
    "p1 jun2024 12(c)(i), 12(c)(ii): only one age column used when two were needed.",
    "p2 jun2018 6(ii): 25 described as 'initial' rather than the room temperature.",
    "p1 jun2023 12(b): number instead of proportion in contextual reasons."],
  examples=[(2,"jun2018","6(ii)"),(1,"jun2022","8(a)"),(1,"jun2022","7(b)"),(1,"jun2025","10(a)"),(1,"jun2024","12(c)(i)"),(1,"specimen","11(b)")])

C['state'] = dict(
  label="State / recall",
  recognise=dict(
    command_words=["State", "Describe fully", "Choose", "Identify", "Write down", "Give details"],
    mark_pattern="B1 (18 of 27 parts); B1 B1 or B2 for two-part facts (type and scale factor, n and p)",
    notes="Recall a fact, condition, model or name; no working is required. The marks hinge on exact standard wording: transformations, binomial conditions in context, implication symbols, distribution with parameters."),
  what_to_write=[
    "Give the fact in its standard form with every component: 'Stretch, scale factor 4, parallel to the y-axis'; 'Translation by vector (3, −2)'; 'Reflection in the x-axis'.",
    "Distributions: 'X ~ B(20, 0.9)' with both parameters and the success probability for the event being counted.",
    "Binomial conditions in context: 'whether one seed germinates is independent of whether another does' and 'each seed has the same probability of germinating'.",
    "Connectives ⇒, ⇐, ⇔: test each direction separately with an example before choosing.",
    "Read values from a form you already have (vertex from a(x + b)² + c) rather than recomputing.",
    "Avoid 'move', 'shift', 'in the y-axis', 'on the axis'. Avoid generic 'events are independent' without the context."],
  model=dict(
    question="X is the number of seeds that germinate in a packet of 20. State two conditions needed for X to be modelled well by a binomial distribution. [2]",
    marks=2,
    lines=[
      dict(text="Whether one seed germinates is independent of whether any other seed in the packet germinates.", mark="B1", why="Independence stated in the context of seeds."),
      dict(text="The probability of germinating is the same for every seed in the packet.", mark="B1", why="Constant probability in context (a fixed 20 trials alone is not enough here).")]),
  ms_awards=[
    "B1 per fact, needing the standard vocabulary; '… independent' without context is refused.",
    "Transformations: one mark for the type, one for the factor/vector and direction; 'in/on/along the y-axis' and 'move' are refused.",
    "Distribution answers need both parameters."],
  habits=[
    "Learn the exact phrases as flashcards (transformations, binomial conditions, connectives).",
    "Name the object (seed, patient, day) in every condition.",
    "Write a vector for a translation as a column or (a, b) with the word 'vector'."],
  lost=[
    "p1 jun2018 11(i), p1 jun2019 11(a): binomial condition stated without context (rated poor).",
    "p2 jun2018 2(ii), p2 jun2023 5(a): stretch described 'in the y-axis' or as '4 units'.",
    "p2 jun2018 3(iii): ⇔ chosen without checking y ≤ 0, where ln y is undefined.",
    "p1 jun2024 4(b)(ii): a used as the success probability instead of comparing with (q + p)ⁿ.",
    "p2 jun2025 6(b): 'shift' instead of 'translation by vector'."],
  examples=[(1,"jun2022","9(a)(i)"),(2,"jun2019","2(b)"),(1,"jun2019","11(a)"),(2,"jun2018","2(ii)"),(2,"jun2018","3(iii)"),(1,"jun2024","4(b)(ii)"),(2,"jun2025","6(b)")])

C['sketch'] = dict(
  label="Sketch or draw",
  recognise=dict(
    command_words=["Sketch", "Draw", "Indicate", "On your sketch show", "Complete", "Show on a diagram"],
    mark_pattern="B1 per feature (shape, intercepts, asymptotes, turning point); B1* B1dep* for shape then detail; M1 A1 for transformed graphs",
    notes="Graphs of standard functions, cubics, reciprocals, logs, transformed graphs, regions, v–t graphs and force diagrams. Each feature is a separate B mark, so a rough correct shape with labelled intercepts earns most of it. Examiners rated 36% poor, mainly reciprocal and ln shapes and force diagrams."),
  what_to_write=[
    "Find the key facts first in the margin: roots (factorise), repeated roots, y-intercept (x = 0), leading coefficient sign, asymptotes.",
    "Draw the right global shape: positive cubic rises left to right; negative x² coefficient opens down; reciprocal branches in the right quadrants.",
    "Label every intercept on the axes with its value (or in terms of a, b).",
    "Repeated root: the curve touches the axis and turns; single root: crosses.",
    "Asymptotes: the curve gets closer without touching or crossing, and never curls away.",
    "Transformed graphs: move key points (turning points, intercepts) by the rule and redraw through them; f(x + 3) moves left, f(−x) reflects in the y-axis.",
    "Regions: test a point for each inequality and shade the part satisfying all, within the stated x bounds.",
    "v–t graphs: straight segments, steeper for larger acceleration, speeds and times labelled on axes.",
    "Force diagrams: draw the body alone; weight, normal reaction, friction (opposing motion), and each tension separately labelled (T₁, T₂)."],
  model=dict(
    question="Sketch the curve y = (x − 1)²(x + 3), showing the coordinates of the points where it meets the axes. [3]",
    marks=3,
    lines=[
      dict(text="Positive cubic: starts bottom left, ends top right.", mark="B1", why="Correct orientation from the leading coefficient +1."),
      dict(text="Crosses the x-axis at (−3, 0); touches the x-axis and turns at (1, 0).", mark="B1", why="Single root crossed, repeated root touched, both labelled."),
      dict(text="Meets the y-axis at (0, 3), since (0 − 1)²(0 + 3) = 3.", mark="B1", why="y-intercept labelled.")]),
  ms_awards=[
    "B1 for the correct shape/orientation; B1 for each set of labelled intercepts or asymptotes.",
    "B1* B1dep*: the detail mark (asymptotic behaviour, symmetry) needs the shape mark.",
    "Wrong cubic orientation can still score the intercept marks (SC); slight drift at the asymptote ends is condoned.",
    "Force diagrams: all forces present and correctly directed, none extra."],
  habits=[
    "Factorise before you draw.",
    "Mark intercepts with numbers on the axes, not just dots.",
    "Check a few points with the calculator table.",
    "Use a ruler for lines; extend curves to the edge of the axes."],
  lost=[
    "p1 jun2018 6(ii): curve crossed at the repeated root x = 3 instead of touching.",
    "p1 jun2018 6(i), p2 jun2019 3(a): reciprocal branches turning away from or crossing the axes.",
    "p1 jun2022 3(c): one of two regions missed and x bounds ignored.",
    "p2 nov2020 2(a): ln x and k/x drawn in the wrong quadrants or meeting more than once.",
    "p1 jun2023 3(a): derivative of a quadratic drawn as a curve, root not aligned with the minimum.",
    "p2 nov2020 9(b), p2 jun2025 11(d): forces from other bodies added, or one tension used for two strings."],
  examples=[(1,"specimen","7(a)"),(2,"jun2019","3(a)"),(1,"jun2018","6(ii)"),(1,"jun2023","3(a)"),(1,"jun2022","3(c)"),(2,"nov2020","9(b)")])

C['model-evaluate'] = dict(
  label="Evaluate or refine a model",
  recognise=dict(
    command_words=["Explain", "State", "Suggest", "Give a reason", "Comment", "Identify (an assumption)"],
    mark_pattern="B1 (21 of 28 parts); B1 B1 for an assumption plus its effect",
    notes="Criticise or refine a model or a sampling method: binomial conditions failing, a biased sample, a mechanics assumption (smooth, light, inextensible, particle), a domain limit on a modelling variable. Every answer must name the context and say what changes."),
  what_to_write=[
    "Name the specific assumption in this question (smooth pulley, inextensible string, constant probability, sample from one place).",
    "Say how reality differs, in context ('shoppers on a Saturday may differ from weekday shoppers').",
    "Say the consequence for the model's result (tension differs on each side; acceleration of the two particles not equal; probability changes after each pick; results may not represent all UK students).",
    "Refinements: give one concrete change (include air resistance; make the pulley rough; add an upper limit so the model levels off at 60 000; multiply rather than add a constant).",
    "Validity questions: commit (yes/no, valid/not valid) then give the reason; compare a model's prediction with the data where possible.",
    "Avoid generic answers ('not random', 'not accurate', 'more accurate g', 'sample too small') unless tied to this situation."],
  model=dict(
    question="In a connected-particles question the pulley is modelled as smooth. State how the model would change if the pulley were rough, and the effect on the tensions. [2]",
    marks=2,
    lines=[
      dict(text="A rough pulley exerts a frictional force on the string as it passes over.", mark="B1", why="The specific assumption and how reality differs."),
      dict(text="So the tension would no longer be the same in the two parts of the string; the equations for the two particles would need different tensions T₁ and T₂.", mark="B1", why="Consequence for the model stated.")]),
  ms_awards=[
    "B1 for a relevant, contextual criticism or refinement; generic statements are listed as B0.",
    "Binomial validity: changing probability (without replacement) or lack of independence in context.",
    "Mechanics: effect stated on the right quantity (tension, acceleration), not a vague 'more accurate'."],
  habits=[
    "Use the pattern: assumption → reality → effect.",
    "Name the people or objects in the context.",
    "One clear sentence per mark."],
  lost=[
    "p1 jun2023 11(c)(ii): 'might pick the same student again' instead of 'the probability changes between picks'.",
    "p2 jun2024 10(d): vague 'accelerations increase/decrease' instead of 'the accelerations would not be equal'.",
    "p2 jun2025 11(c): talked about acceleration when the effect on tension was asked.",
    "p1 jun2018 9(ii): 'not representative' with no reason.",
    "p2 nov2020 7(d): upper bound on x stated without the positivity reason."],
  examples=[(1,"specimen","8(a)"),(2,"jun2019","11(f)"),(1,"jun2023","11(c)(ii)"),(2,"jun2024","10(d)"),(1,"jun2022","11(b)"),(2,"nov2020","7(d)")])

C['data-read'] = dict(
  label="Read data from a table, graph or LDS",
  recognise=dict(
    command_words=["State", "Use the graph", "Approximately how many", "Calculate", "Circle", "Label", "Find (using random numbers)"],
    mark_pattern="B1 (8 of 13 parts); M1 A1 for a histogram area reading",
    notes="Read values or patterns straight from a given diagram, table, histogram, scatter graph or the Large Data Set. Short and usually well answered; marks are lost by using bar heights as frequencies, ignoring the drawn line, or naming extra items."),
  what_to_write=[
    "Read the axis labels and units first (frequency density, proportion, thousands).",
    "Histograms: frequency = frequency density × class width; for part of a class use the fraction of the width.",
    "Graphical solutions: draw the required line on the graph and read the intersections; answers not from the line score 0.",
    "Random-number sampling: skip numbers above the population size and repeats, then continue.",
    "Give exactly the number of items asked for, with the data value that supports each.",
    "LDS: compare proportions with the right word, citing the category or age band."],
  model=dict(
    question="A histogram has a bar of frequency density 2.4 for the class 20 ≤ x < 30 and 1.5 for 30 ≤ x < 40. Estimate the number of values between 25 and 32. [2]",
    marks=2,
    lines=[
      dict(text="25 to 30: 5 × 2.4 = 12; 30 to 32: 2 × 1.5 = 3", mark="M1", why="Area = width × frequency density for each part."),
      dict(text="Estimate = 12 + 3 = 15", mark="A1", why="Sum of the two parts.")]),
  ms_awards=[
    "B1 for a correct reading or choice with its supporting value.",
    "M1 A1 for area-based histogram frequencies; bar height as frequency scores 0.",
    "Readings within the stated tolerance (±0.1 or 2 mm) accepted.",
    "Extra wrong items lose a mark each where the scheme says so."],
  habits=[
    "Write width × density as a calculation.",
    "Use a ruler for drawn lines and read carefully.",
    "List the discarded random numbers so the rule is visible."],
  lost=[
    "p1 jun2022 3(b): roots found algebraically, not from the drawn line.",
    "p1 nov2020 9(d): extra categories named, losing a mark each.",
    "p1 jun2026 12(a)(i), 12(a)(ii): numbers compared instead of proportions.",
    "p1 nov2021 11(c)(i): the right-most point circled as a university LA.",
    "p1 specimen 8(b): 965 not discarded or a repeat kept."],
  examples=[(1,"jun2023","10(a)"),(1,"specimen","8(b)"),(1,"jun2022","3(b)"),(1,"jun2026","12(a)(ii)"),(1,"nov2020","9(d)")])
