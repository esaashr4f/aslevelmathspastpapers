from common_build import L, W, P, T, Q, R

datatypes = {
 "id": "data-types",
 "title": "Types of data and which diagrams suit them",
 "why": "Choosing or criticising a diagram is a specification item (2.02i) and it is examined as short, sharp 1-mark explanations that most candidates lose. jun2019 P1 Q8(b): 'why can a histogram not be drawn for method of travel?' — very few candidates said the data are not numerical; 'no class widths', 'not continuous' and 'too much data' all scored 0. jun2019 P1 Q8(a): most candidates used the wrong class width for the age group '0 to 4' because they did not see that age is continuous. jun2023 P1 Q10(d): 'advantage of a histogram over a pie chart' — generic answers ('shows spread', 'easier to read') scored 0. Knowing what kind of variable you have, and what each diagram actually encodes, answers all of these.",
 "premises": [
  {"statement": "A variable is a quantity or quality that can differ from one member of a population to another (e.g. height, method of travel).", "kind": "definition"},
  {"statement": "Categorical (qualitative) data are values that are names of categories, not numbers: e.g. bus, car, walk. Numbers used only as labels (shirt numbers, area codes) are categorical too.", "kind": "definition"},
  {"statement": "Numerical (quantitative) data are values that are numbers on which arithmetic makes sense (differences and averages mean something).", "kind": "definition"},
  {"statement": "Discrete numerical data can only take separate values with gaps between them, usually counts: 0, 1, 2, … siblings.", "kind": "definition"},
  {"statement": "Continuous numerical data can take any value in an interval; they are measured, not counted, and any recorded value is rounded: height, mass, time, age.", "kind": "definition"},
  {"statement": "In a histogram, the AREA of each bar is proportional to the frequency of its class. So bar height = frequency density = frequency ÷ class width.", "kind": "definition"},
  {"statement": "A bar chart (or vertical line chart) shows frequency by bar HEIGHT, with gaps between bars; a pie chart shows each category's share of the total as a sector ANGLE, angle = (frequency/total) × 360°.", "kind": "convention"},
  {"statement": "Age is usually recorded in completed years, so 'aged 0 to 4' means 0 ≤ age < 5, a class of width 5 years.", "kind": "convention"}
 ],
 "words": [
  {"term": "categorical / qualitative", "meaning": "Values are category names (colour, method of travel). No numerical scale."},
  {"term": "numerical / quantitative", "meaning": "Values are numbers with a meaningful scale."},
  {"term": "discrete", "meaning": "Numerical, only separate values (counts)."},
  {"term": "continuous", "meaning": "Numerical, any value in a range (measurements)."},
  {"term": "class", "meaning": "An interval that groups continuous (or many-valued discrete) data, e.g. 10 ≤ t < 15."},
  {"term": "class boundaries", "meaning": "The exact ends of a class, e.g. 10 and 15 for 10 ≤ t < 15."},
  {"term": "class width", "meaning": "Upper boundary − lower boundary."},
  {"term": "frequency density", "meaning": "Frequency ÷ class width: frequency per unit of the variable."},
  {"term": "histogram", "meaning": "Diagram for grouped numerical (normally continuous) data; touching bars on a numerical axis, area ∝ frequency."},
  {"term": "bar chart", "meaning": "Diagram for categorical or discrete data; separate bars, height = frequency."},
  {"term": "vertical line chart", "meaning": "Like a bar chart but with thin lines; used for discrete numerical data to stress that values in between are impossible."},
  {"term": "pie chart", "meaning": "A circle divided into sectors whose angles are proportional to frequencies; shows proportions of a whole."},
  {"term": "proportion", "meaning": "A part divided by the whole, e.g. 30 out of 120 = 0.25."}
 ],
 "concrete_case": "A survey of 8 students records: method of travel (bus, walk, car, …), number of siblings (0, 1, 2, …), height in cm (162.4, 175.0, …) and age in years (16, 17, 17, …). Method of travel: categorical — you cannot add 'bus' and 'car', and there is no order or distance between them. Number of siblings: discrete — 1.5 siblings is impossible. Height: continuous — 162.4 cm is really 'somewhere between 162.35 and 162.45'. Age: continuous, even though written as whole numbers: a person recorded as 16 is anywhere from exactly 16 years old to just under 17. Now try to draw a histogram of method of travel. A histogram needs a numerical horizontal axis divided into classes with widths; bar height = frequency ÷ width. 'Bus' has no position on a number line and no width, so frequency density cannot even be defined. The root cause is that the data are not numerical. By contrast, grouped heights 150 ≤ h < 160 (frequency 3), 160 ≤ h < 180 (frequency 4), 180 ≤ h < 185 (frequency 1) give frequency densities 0.3, 0.2 and 0.2 per cm; the middle class is twice as wide, so its bar is lower than its frequency alone suggests, and its area (20 × 0.2 = 4) is correct.",
 "explain": [
  "Why the type of data decides the diagram. Each diagram encodes frequency in a particular way, and that encoding only makes sense for some types of data. A bar chart uses height and treats the horizontal axis as a list of labels, so it works for anything you can list: categories or discrete values. A pie chart uses angle as a share of 360°, so it shows proportions of a whole; it works for categories (or a few discrete values) and loses the actual numbers unless the total is stated. A histogram uses area on a continuous numerical axis, so it needs numbers with widths between them.",
  "Why area (not height) in a histogram. Classes often have different widths. If a class is twice as wide, it would naturally collect about twice as many values even if the data were spread evenly. Plotting height = frequency would make wide classes look too important. Dividing by width gives frequency per unit of the variable (frequency density), which is comparable between classes; then area = density × width = frequency. This is also why a histogram links to probability distributions: area ↔ probability.",
  "Why a histogram cannot be drawn for categorical data. All of the following are consequences of one fact: there are no class widths, no class boundaries, no frequency density, no ordering. The fact is that the data are not numerical. The mark scheme for jun2019 Q8(b) gives the mark for 'not numerical' (or 'categorical / qualitative') and rejects 'no class widths', 'no class boundaries', 'need continuous data' and 'not grouped' — the examiner wants the root reason, not one of its symptoms.",
  "Why 'not continuous' is the wrong reason. Discrete numerical data CAN be shown on a histogram if they are grouped (e.g. number of days absent in classes 0–4, 5–9, …, with boundaries placed at 4.5, 9.5, …). So continuity is not what the histogram needs; being numerical is.",
  "Age is continuous. 'Age 0 to 4' contains everyone from birth up to the day before their 5th birthday, so its class is 0 ≤ age < 5 with width 5, not 4. In jun2019 Q8(a) the frequency was 2143, so frequency density = 2143/5 = 428.6 people per year, and with 1 cm = 1000 units the bar is 0.429 cm tall. Most candidates divided by 4.",
  "Comparing diagrams in context. A pie chart shows proportions; a histogram (with its scale) gives actual frequencies, from which you can estimate the mean and standard deviation (jun2023 Q10(d)). Two pie charts of different-sized groups can look identical while the groups differ enormously in size. Two bar charts of numbers can mislead about proportions when the totals differ (jun2025 Q10(a): similar numbers of tram users, but Liverpool's employed population was smaller, so its proportion was larger).",
  "Provenance. William Playfair introduced the line graph and bar chart in The Commercial and Political Atlas (1786) and the pie chart in the Statistical Breviary (1801). Florence Nightingale's 1858 polar-area diagrams of deaths in the Crimean War are an early use of area to carry frequency. The word 'histogram' was introduced by Karl Pearson in his lectures of 1891–1895. The classification of data into nominal, ordinal, interval and ratio scales is due to S. S. Stevens (1946)."
 ],
 "derivations": [
  {"result": "Histogram bar height = frequency ÷ class width", "steps": [
   "Premise (definition): bar area ∝ frequency. Take the constant as 1 for now: area = frequency.",
   "A bar is a rectangle: area = width × height.",
   "So height = frequency ÷ width = frequency density.",
   "If a scale is given (e.g. 1 cm represents 1000 units of frequency density), divide the density by that unit: 428.6 ÷ 1000 = 0.429 cm."]},
  {"result": "Pie chart angle = (frequency ÷ total) × 360°", "steps": [
   "Premise: each sector's share of the circle equals the category's share of the total.",
   "Share of circle = angle/360°; share of total = f/N.",
   "angle/360° = f/N, so angle = (f/N) × 360°. Consequence: the angles encode only f/N, so N is lost unless stated."]},
  {"result": "Frequency in part of a class (uniform spread assumption)", "steps": [
   "Assume values are spread evenly across the class (an assumption, not a fact).",
   "Then the frequency between a and b inside the class = (b − a) × frequency density.",
   "Example: class 10 ≤ t < 15 with frequency 30 has density 6; the estimated number with 12 ≤ t < 15 is 3 × 6 = 18."]}
 ],
 "beyond_as": [
  "⚠ The split categorical / discrete / continuous is a simplification. Statisticians distinguish nominal categories (no order: colour), ordinal categories (ordered but no distances: grades A–E, survey ratings), interval scales (differences meaningful, zero arbitrary: °C) and ratio scales (true zero: mass). Ordinal data can be shown in order on a bar chart and have a median, but still no histogram, because the gaps between categories have no size.",
  "⚠ All recorded continuous data are rounded, so they look discrete in a table. Decide the type by what is being measured, not by how it is written (age, time, length).",
  "⚠ Discrete data with many values (e.g. marks out of 100) are often treated as continuous and put on a histogram, with boundaries at the half-way points (e.g. 39.5). This is a modelling choice.",
  "What the exam expects: name the type of data and give the reason in context in one line; use frequency density for histograms; give a specific, contextual comparison of diagrams."
 ],
 "method": [
  {"step": 1, "do": "Ask: are the values names or numbers? If names (or numbers used as labels), the data are categorical.", "why": "Only numerical data have a scale for histograms, means and standard deviations."},
  {"step": 2, "do": "If numerical, ask: counted or measured? Counted → discrete; measured → continuous (even if recorded as whole numbers).", "why": "Continuous data need class boundaries without gaps; discrete data have gaps."},
  {"step": 3, "do": "Choose the diagram: categorical → bar chart or pie chart; discrete with few values → vertical line chart or bar chart; grouped numerical → histogram (also box plot or cumulative frequency graph).", "why": "Each diagram's encoding (height, angle, area) must make sense for the data."},
  {"step": 4, "do": "For a histogram: write the exact class boundaries, compute each width, then frequency density = frequency ÷ width, then apply any given scale.", "why": "Area represents frequency, so height must be frequency per unit width."},
  {"step": 5, "do": "To criticise or compare diagrams, say what information each one shows or hides in this context (actual frequencies vs proportions, shape of distribution, comparing groups of different sizes).", "why": "Mark schemes reject generic statements; they credit a specific contrast."}
 ],
 "exam_technique": [
  "For 'why can a histogram not be drawn': write 'because the data (method of travel) are categorical / not numerical'. Do NOT write 'not continuous', 'no class widths' or 'not grouped' — all rejected (jun2019 Q8(b) mark scheme).",
  "For 'advantage of a histogram over a pie chart' (jun2023 Q10(d)): a specific advantage such as 'the histogram shows the actual frequencies, so the mean and standard deviation can be estimated; the pie chart shows only proportions'. 'Shows the spread' and 'easier to read' were rejected.",
  "One-mark explanations: one precise sentence in context. Long essays that never state the key point score 0.",
  "Show the frequency density calculation (e.g. 2143 ÷ 5 = 428.6) — the M1 is for this (jun2019 Q8(a)); then convert with the scale and give 3 s.f.",
  "When comparing groups of different sizes, compare proportions (or percentages), and name which group you mean (jun2025 Q10(a) report)."
 ],
 "worked": [
  W("A council collects data on households: (i) the type of heating (gas, electric, oil, heat pump), (ii) the number of people living in the house, (iii) the annual electricity use in kWh. (a) Classify each variable. (b) Explain why a histogram could not be used to display (i). (c) Suggest a suitable diagram for (ii) and for (iii).",
    [L("(a) (i) categorical; (ii) discrete numerical (a count); (iii) continuous numerical (a measurement).", "B1", "Names vs counts vs measurements."),
     L("(b) Type of heating is categorical (not numerical), so it has no numerical scale on which to place classes.", "B1", "The root reason; widths and density are only consequences."),
     L("(c) (ii) vertical line chart or bar chart; (iii) histogram of grouped values (or box plot).", "B1", "Discrete with few values vs continuous grouped data.")],
    "(a) categorical, discrete, continuous (b) not numerical (c) line/bar chart; histogram"),
  W("The times, t minutes, taken by 74 people to complete a puzzle are grouped: 0 ≤ t < 10, frequency 20; 10 ≤ t < 15, frequency 30; 15 ≤ t < 30, frequency 24. (a) Find the frequency density for each class. (b) On a histogram, the bar for 0 ≤ t < 10 is 4 cm tall. Find the height of the bar for 15 ≤ t < 30. (c) Estimate the number of people who took between 12 and 20 minutes.",
    [L("(a) Widths 10, 5, 15. Densities: 20/10 = 2, 30/5 = 6, 24/15 = 1.6 people per minute.", "M1 A1", "Frequency density = frequency ÷ class width."),
     L("(b) Scale: 2 units ↔ 4 cm, so 1 unit ↔ 2 cm. Height = 1.6 × 2 = 3.2 cm.", "B1", "Heights are proportional to density, not frequency."),
     L("(c) 12 to 15: 3 × 6 = 18; 15 to 20: 5 × 1.6 = 8.", "M1", "Assume uniform spread within each class: width of the part × density."),
     L("Estimate = 18 + 8 = 26 people.", "A1", "")],
    "(a) 2, 6, 1.6 (b) 3.2 cm (c) 26"),
  W("In a Local Authority, 4180 people are aged '15 to 19'. A histogram uses the scale 1 cm = 500 units of frequency density. Find the height of the bar for this class.",
    [L("Age 15 to 19 means 15 ≤ age < 20, width 5 years.", "", "Age is continuous: you are 19 until the day before your 20th birthday."),
     L("Frequency density = 4180 ÷ 5 = 836.", "M1", "Divide by the true width (5, not 4)."),
     L("Height = 836 ÷ 500 = 1.672 ≈ 1.67 cm.", "A1", "Apply the scale; 3 s.f.")],
    "1.67 cm")
 ],
 "diagram": "Three panels side by side, same small data set. Panel 1 (bar chart, categorical): horizontal axis labelled 'Method of travel' with separate bars Bus 12, Walk 8, Car 5, Cycle 3, gaps between bars, vertical axis 'Frequency' 0 to 14. Panel 2 (pie chart): the same four categories with angles 154.3°, 102.9°, 64.3°, 38.6° (frequency/28 × 360), labelled with percentages only, to show that totals are lost. Panel 3 (histogram, continuous): horizontal axis 't (minutes)' from 0 to 30 with boundaries at 0, 10, 15, 30; touching bars with heights 2, 6, 1.6 on a 'frequency density' axis 0 to 7; each bar annotated with its area (20, 30, 24). Under panel 1 a crossed-out attempted histogram with the note 'Bus has no width: data not numerical'.",
 "calculator": None,
 "traps": [
  T("'A histogram cannot be drawn because the data are not continuous' (or 'there are no class widths').", "'Because the data are categorical (not numerical).'", "jun2019 P1 Q8(b): mark scheme rejects 'no class boundaries', 'no class widths', 'need continuous data', 'not grouped data'; examiners: very few stated the data are non-numerical."),
  T("Using width 4 for the age class '0 to 4'.", "Width 5: the class is 0 ≤ age < 5.", "jun2019 P1 Q8(a): examiners' report — the vast majority used 4; the fix is to treat 'a to b' years as a ≤ age < b + 1."),
  T("Reading a histogram's bar heights as frequencies.", "Frequency = area = width × frequency density.", "nov2020 P1 Q8(a) and jun2026 P1 Q10(a): pitfalls 'using bar heights as frequencies'."),
  T("Generic diagram comparisons: 'the histogram shows the spread', 'easier to read'.", "Say what specific information one diagram gives that the other does not, e.g. actual frequencies vs proportions.", "jun2023 P1 Q10(d): those phrases rejected in the mark scheme."),
  T("Comparing numbers when the groups have different sizes.", "Compare proportions (number ÷ group total).", "jun2025 P1 Q10(a): examiners note some argued from numbers not proportions.")
 ],
 "reasoning_checks": [
  Q("A football team's shirt numbers are 1 to 11. Someone calculates the mean shirt number. Is that meaningful? Classify the data.", "Not meaningful: shirt numbers are labels, so the data are categorical even though written as numbers. Arithmetic on them (a mean of 6) says nothing about the players."),
  Q("Two pie charts show the age structure of two towns and look identical. Can you conclude that the towns have the same number of children?", "No. A pie chart shows only proportions. If one town has 10 times the population, it has 10 times as many children even with identical charts."),
  Q("Why can grouped discrete data (days absent 0–4, 5–9, 10–19) be shown on a histogram while method of travel cannot?", "Days absent are numerical, so classes have boundaries (−0.5 to 4.5, 4.5 to 9.5, 9.5 to 19.5) and widths, and frequency density is defined. Method of travel has no numerical scale at all. The requirement is numerical data, not continuity."),
  Q("In a histogram one class is 0 ≤ x < 10 with frequency 40 and another is 10 ≤ x < 30 with frequency 40. Which bar is taller, and why is that correct?", "The first: density 4 vs 2. Both classes hold 40 values, but the second spreads them over twice the width, so values are less concentrated there; equal areas show equal frequencies.")
 ],
 "practice": [
  P("Classify each variable as categorical, discrete or continuous: (a) blood group, (b) number of goals in a match, (c) time to run 100 m, (d) shoe size (UK sizes), (e) age in years.", 3, "(a) categorical (b) discrete (c) continuous (d) discrete (e) continuous",
    ["Blood group: names.", "Goals: counts.", "Time: measured.", "UK shoe sizes come only in steps of a half, so as recorded they are discrete (although foot length is continuous).", "Age: measured time since birth, continuous although recorded in whole years."], "graded"),
  P("Give one reason why a pie chart is more suitable than a histogram for showing the favourite type of music of 200 students.", 1, "The data are categorical (not numerical), so a histogram cannot be drawn; a pie chart shows the proportion choosing each type.",
    ["Identify the data type: categorical.", "State the consequence for each diagram."], "graded"),
  P("A class 20 ≤ m < 25 (mass in kg) has frequency 35, and the class 25 ≤ m < 40 has frequency 45. On the histogram, the bar for 20 ≤ m < 25 is 7 cm high. Find the height of the bar for 25 ≤ m < 40.", 3, "3 cm",
    ["Densities: 35/5 = 7 and 45/15 = 3.", "Scale: density 7 ↔ 7 cm, so 1 unit of density ↔ 1 cm.", "Height = 3 × 1 cm = 3 cm. (The frequency is larger, 45 vs 35, but spread over three times the width.)"], "graded"),
  P("The ages of 600 residents of a village are grouped as 0 to 17 (150 people), 18 to 64 (330 people), 65 to 89 (120 people). Find the frequency density for each class, stating the class widths you used.", 3, "Widths 18, 47, 25; densities 8.33, 7.02, 4.8 people per year",
    ["0 to 17 means 0 ≤ age < 18: width 18; 150/18 = 8.33.", "18 to 64 means 18 ≤ age < 65: width 47; 330/47 = 7.02.", "65 to 89 means 65 ≤ age < 90: width 25; 120/25 = 4.8."], "exam"),
  P("Two towns are compared using bar charts of the number of people who cycle to work: Town P 4000 cyclists out of 50 000 workers, Town Q 3500 cyclists out of 20 000 workers. A councillor says Town P has the greater cycling culture. Comment.", 2, "Town Q has the larger proportion (17.5% vs 8%), so the claim, based on numbers, is not supported.",
    ["Proportions: P 4000/50 000 = 0.08; Q 3500/20 000 = 0.175.", "Q's proportion is more than twice P's; the bar chart of numbers hides the different totals."], "exam")
 ],
 "real_questions": [R(1, "jun2019", "8(b)"), R(1, "jun2019", "8(a)"), R(1, "jun2023", "10(d)"), R(1, "jun2025", "10(a)"), R(1, "nov2020", "8(a)"), R(1, "jun2026", "10(a)")]
}

sector = {
 "id": "sector",
 "title": "Arc length, sector area and segment area (degrees)",
 "why": "Circle measurements in degrees appear in Pure questions on triangles and trigonometry. nov2020 P2 Q1 asked for the chord of a sector (radius 9.5 cm, angle 25°) and the area of the segment between the chord and the arc (5 marks in total). The marks were for 'sector minus triangle' set up correctly and for the accuracy; the examiners report lost marks for wrong accuracy and for giving a wrong answer with no method. These results also prepare you for radians in the full A level, where the same formulas become rθ and ½r²θ.",
 "premises": [
  {"statement": "π is defined as the ratio circumference ÷ diameter, which is the same for every circle (all circles are similar). So circumference = 2πr.", "kind": "definition"},
  {"statement": "The area of a circle is πr² (Archimedes, Measurement of a Circle, c. 250 BC).", "kind": "established result"},
  {"statement": "A full turn is 360° (a convention inherited from Babylonian base-60 astronomy).", "kind": "convention"},
  {"statement": "Equal angles at the centre of a circle cut off equal arcs and equal sectors: rotating the circle about its centre carries one onto the other.", "kind": "established result"},
  {"statement": "Area of a triangle = ½ab sin C, where a and b are two sides and C is the angle between them.", "kind": "established result"},
  {"statement": "A sector is the region bounded by two radii and the arc between them. A segment is the region between a chord and its arc.", "kind": "definition"}
 ],
 "words": [
  {"term": "radius r", "meaning": "Distance from the centre to the circle."},
  {"term": "arc", "meaning": "Part of the circumference between two points."},
  {"term": "chord", "meaning": "Straight line segment joining two points on the circle."},
  {"term": "sector", "meaning": "'Pizza slice': two radii and an arc."},
  {"term": "segment", "meaning": "Region between a chord and the arc it cuts off."},
  {"term": "minor / major", "meaning": "The smaller / larger of the two arcs, sectors or segments made by two points."},
  {"term": "angle at the centre θ", "meaning": "The angle between the two radii, here in degrees."},
  {"term": "perimeter", "meaning": "Total length of the boundary."}
 ],
 "concrete_case": "Radius 6 cm, angle at the centre 40°. The sector is 40/360 = 1/9 of the whole circle, because 9 copies of it fit round the centre. Arc length = 1/9 of the circumference = (1/9)(2π × 6) = 4π/3 ≈ 4.19 cm. Sector area = 1/9 of πr² = (1/9)(36π) = 4π ≈ 12.57 cm². The triangle formed by the two radii and the chord has two sides 6 and included angle 40°: area = ½ × 6 × 6 × sin 40° = 18 sin 40° ≈ 11.57 cm². The segment is the sector with that triangle removed: 4π − 18 sin 40° ≈ 0.996 cm². The chord itself: split the isosceles triangle down the middle into two right-angled triangles with angle 20° at the centre, so half the chord = 6 sin 20° and the chord = 12 sin 20° ≈ 4.10 cm.",
 "explain": [
  "Why a fraction of the circle. Because equal angles give equal arcs (rotation symmetry), the arc length is proportional to the angle. Doubling the angle doubles the arc. A full 360° gives the full circumference. So an angle θ gives the fraction θ/360 of everything: of the circumference and of the area.",
  "Why the segment is sector minus triangle. The sector is made of two non-overlapping pieces: the isosceles triangle (centre and the two ends of the chord) and the segment. So segment = sector − triangle. The triangle's area comes from ½ab sin C with a = b = r and C = θ.",
  "The chord. In the isosceles triangle, the line from the centre to the midpoint of the chord is perpendicular to the chord and bisects the angle. Each half is a right-angled triangle with hypotenuse r and angle θ/2 opposite half the chord: half-chord = r sin(θ/2). So chord = 2r sin(θ/2). The cosine rule gives the same: chord² = r² + r² − 2r² cos θ.",
  "A neat link. Sector area = (θ/360)πr² = ½ r × (θ/360)(2πr) = ½ × r × arc length. So if you know the arc and the radius, the sector area is half their product, exactly like a triangle with base = arc and height = r. (Archimedes proved the circle's area this way: a circle has the same area as a right triangle with legs r and 2πr.)",
  "Major segments and reflex angles. For a reflex angle (between 180° and 360°), sin θ is negative, so −½r² sin θ is positive: the formula sector − ½r² sin θ then ADDS the triangle, which is exactly right (the major segment is the major sector plus the triangle). One formula covers both cases. Alternatively: major segment = whole circle − minor segment.",
  "Provenance. The idea of a circle's area as half 'radius × circumference' is Archimedes' (c. 250 BC). Degrees (360 per turn) come from Babylonian astronomy. The formula ½ab sin C is in Heron-era and earlier Greek geometry in other forms; in this form it is the standard result in the AS specification (1.05c)."
 ],
 "derivations": [
  {"result": "Arc length = (θ/360) × 2πr", "steps": [
   "Premise: arc length is proportional to θ (equal angles give equal arcs; so k equal angles give k equal arcs).",
   "So arc = kθ for some constant k. A full turn (θ = 360°) gives the circumference: k × 360 = 2πr, so k = 2πr/360.",
   "Arc = (θ/360) × 2πr. Example: r = 6, θ = 40°: 40/360 × 12π = 4π/3 ≈ 4.19 cm."]},
  {"result": "Sector area = (θ/360) × πr²", "steps": [
   "Same argument: sector area is proportional to θ, and θ = 360° gives πr².",
   "Area = (θ/360) × πr². Example: 40/360 × 36π = 4π ≈ 12.57 cm².",
   "Equivalent form: ½ × r × arc."]},
  {"result": "Area of triangle OAB = ½r² sin θ", "steps": [
   "OA = OB = r with angle AOB = θ between them.",
   "½ab sin C with a = b = r, C = θ: area = ½r² sin θ.",
   "Why ½ab sin C holds: take OA as the base; the height from B to line OA is r sin θ (opposite side in a right-angled triangle with hypotenuse OB = r); area = ½ × base × height = ½ × r × r sin θ."]},
  {"result": "Segment area = (θ/360)πr² − ½r² sin θ", "steps": [
   "Sector = triangle + segment, and these two pieces do not overlap.",
   "Segment = sector − triangle = (θ/360)πr² − ½r² sin θ.",
   "Example: 4π − 18 sin 40° ≈ 12.566 − 11.570 = 0.996 cm²."]},
  {"result": "Chord = 2r sin(θ/2)", "steps": [
   "Drop the perpendicular from O to the chord AB, meeting it at M. Triangles OMA and OMB are congruent (common side OM, OA = OB, right angles at M), so M is the midpoint and angle AOM = θ/2.",
   "In right-angled triangle OMA: AM = r sin(θ/2).",
   "AB = 2AM = 2r sin(θ/2). Check with the cosine rule: AB² = 2r² − 2r² cos θ = 2r²(1 − cos θ) = 4r² sin²(θ/2) (using cos θ = 1 − 2 sin²(θ/2), a full A level identity)."]}
 ],
 "beyond_as": [
  "⚠ In the full A level, angles are measured in radians: θ radians = θ × 180/π degrees, a full turn is 2π. Then arc = rθ, sector = ½r²θ, segment = ½r²(θ − sin θ). The θ/360 factor disappears because the radian is defined so that arc = rθ. The degree formulas here are exactly the same results.",
  "⚠ ½r² sin θ is the area of the triangle only when θ ≤ 180°; for reflex θ it is negative and the segment formula still gives the right answer (see explanation).",
  "⚠ The formula πr² is itself a theorem; proving it needs a limit argument (Archimedes used the method of exhaustion), which is why it is listed as an established result.",
  "What the exam expects: correct sector and triangle expressions, calculator in degree mode, answers to 3 s.f., and method shown."
 ],
 "method": [
  {"step": 1, "do": "Sketch the circle, mark r and θ, and shade what you need (arc, sector, segment, perimeter).", "why": "Segment vs sector vs triangle is easy to confuse without a picture."},
  {"step": 2, "do": "Write the fraction θ/360 and the formula you are using: arc = (θ/360) × 2πr; sector = (θ/360) × πr².", "why": "Both are 'fraction of the whole circle'."},
  {"step": 3, "do": "For a segment, write sector − ½r² sin θ with the numbers substituted.", "why": "Segment = sector − isosceles triangle."},
  {"step": 4, "do": "For a chord, use 2r sin(θ/2) or the cosine rule.", "why": "Needed for segment perimeters (arc + chord)."},
  {"step": 5, "do": "Check that the calculator is in Degree mode (D in the status bar), evaluate without rounding until the end, and give 3 s.f. with units.", "why": "Radian mode gives a wrong sin; early rounding changes the third figure of a small difference (the segment)."},
  {"step": 6, "do": "Sanity check: segment < sector; a small angle gives a tiny segment.", "why": "A segment bigger than its sector means a sign or mode error."}
 ],
 "exam_technique": [
  "Write the full expression, e.g. 'Area = (25/360) × π × 9.5² − ½ × 9.5² × sin 25°', before the number: in nov2020 P2 Q1(b) this earns M2, and a wrong answer with no working scores 0 even though a correct bare answer scores 3.",
  "Give the accuracy asked for. Default is 3 s.f.; nov2020 P2 Q1 examiners noted marks lost through confusing significant figures with decimal places.",
  "Keep the sector and triangle values unrounded (store them, or compute in one line): the segment is a small difference of two large numbers, so rounding each to 3 s.f. first can change the answer's third figure.",
  "Units: cm for lengths, cm² for areas.",
  "Degree mode: a radian-mode calculator makes sin 25° = −0.132, giving nonsense."
 ],
 "worked": [
  W("A sector OAB of a circle has radius 8 cm and angle AOB = 35°. Find (a) the length of the arc AB, (b) the length of the chord AB, (c) the area of the segment between the chord AB and the arc, (d) the perimeter of the segment.",
    [L("(a) Arc = (35/360) × 2π × 8 = 4.886… ≈ 4.89 cm.", "B1", "Fraction of the circumference."),
     L("(b) AB = 2 × 8 × sin 17.5° = 4.811… ≈ 4.81 cm.", "M1 A1", "Half-angle in the right-angled half-triangle (or cosine rule: AB² = 64 + 64 − 128 cos 35°)."),
     L("(c) Segment = (35/360) × π × 8² − ½ × 8² × sin 35°", "M1 M1", "Sector minus isosceles triangle; each term earns method credit."),
     L("= 19.547… − 18.354… = 1.19 cm² (3 s.f.).", "A1", "Subtract unrounded values."),
     L("(d) Perimeter = arc + chord = 4.886… + 4.811… = 9.70 cm.", "B1", "A segment's boundary is the arc and the chord (no radii).")],
    "(a) 4.89 cm (b) 4.81 cm (c) 1.19 cm² (d) 9.70 cm"),
  W("A sector has radius 7 cm and arc length 10 cm. Find (a) the angle at the centre in degrees, (b) the area of the sector.",
    [L("(a) (θ/360) × 2π × 7 = 10, so θ = 10 × 360/(14π)", "M1", "Arc formula rearranged for θ."),
     L("= 81.85…° ≈ 81.9°.", "A1", ""),
     L("(b) Sector = ½ × r × arc = ½ × 7 × 10 = 35 cm².", "B1", "From sector = (θ/360)πr² = ½r × (θ/360)(2πr); exact, no rounding of θ needed.")],
    "(a) 81.9° (b) 35 cm²"),
  W("Points A and B lie on a circle with centre O and radius 5 cm, and angle AOB = 150°. Find the area of the minor segment cut off by the chord AB, and the area of the major segment.",
    [L("Minor segment = (150/360) × π × 25 − ½ × 25 × sin 150°", "M1", "Sector minus triangle."),
     L("= 125π/12 − 6.25 = 32.72… − 6.25 = 26.5 cm² (3 s.f.).", "A1", "sin 150° = ½ exactly."),
     L("Major segment = π × 25 − 26.47… = 78.54… − 26.47… = 52.1 cm².", "M1 A1", "Whole circle minus minor segment. Check with θ = 210°: (210/360)(25π) − 12.5 sin 210° = 45.81… + 6.25 = 52.06…")],
    "Minor 26.5 cm²; major 52.1 cm²")
 ],
 "diagram": "A circle with centre O, radius 8 cm. Radii OA and OB with angle AOB = 35° marked at O. Chord AB drawn. The sector OAB is lightly shaded; the segment between chord AB and arc AB is darker. A dashed line from O perpendicular to AB, meeting it at M, with the angle 17.5° marked at O between OA and OM, and the right angle at M. Labels: 'arc AB', 'chord AB', 'r = 8'. A second small diagram shows a reflex angle 210° with the major segment shaded, illustrating sector + triangle.",
 "calculator": "Check D (Degree) in the status bar first ([SETTINGS] > Calc Settings > Angle Unit > Degree; calculator lesson 'exam-setup'). Compute the segment in one line so nothing is rounded: [□/□] 35 [▼] 360 [▶] [×] [SHIFT][7] (π) [×] 8 [x²] [−] [□/□] 1 [▼] 2 [▶] [×] 8 [x²] [×] [sin] 35 ) [EXE], then [FORMAT] > Decimal (≈ 1.193). Or store the sector in A and the triangle in B ([VARIABLE] > A= > Store, calculator lesson 'store-recall') and compute A − B.",
 "traps": [
  T("Finding only the sector (or only the triangle) for a segment.", "Segment = sector − triangle; both terms are needed.", "nov2020 P2 Q1(b) mark scheme: M2 for sector minus triangle; only a special-case B1 for one correct term."),
  T("Rounding the sector and triangle to 3 s.f. before subtracting.", "Subtract full-accuracy values; round only the final answer.", "nov2020 P2 Q1(b): pitfall 'premature rounding gives an answer off at 3 s.f.'; examiners note accuracy lost."),
  T("Calculator in radian mode.", "Degree mode for degree angles.", "nov2020 P2 Q1(a) pitfall: radian mode gives a wrong chord; calculator exam rules."),
  T("Giving 2 d.p. when 3 s.f. was required (or the reverse).", "Read the accuracy instruction; the default is 3 s.f.", "nov2020 P2 Q1 examiners: 'confusing significant figures with decimal places'."),
  T("Including the two radii in a segment's perimeter.", "Segment perimeter = arc + chord; sector perimeter = arc + 2r.", "Definitions of sector and segment (premises).")
 ],
 "reasoning_checks": [
  Q("For a fixed radius, what happens to the segment area as θ → 0°? Use the formula to explain why the segment is a small difference of two nearly equal numbers.", "As θ → 0 both the sector (θ/360)πr² and the triangle ½r² sin θ → 0, and they become almost equal (sin θ is close to θ in radians). The segment shrinks much faster than either. This is why rounding the two terms early ruins the answer."),
  Q("Show that a sector with radius r and arc length s has area ½rs, and explain why it does not depend on knowing θ.", "Sector = (θ/360)πr² = ½r × (θ/360)2πr = ½r × s. The arc already contains the information about θ (s = (θ/360)2πr), so θ is not needed separately."),
  Q("For which angle θ (0° < θ < 360°) is the segment area exactly half the circle's area? Explain without solving numerically.", "θ = 180°: the chord is a diameter, the 'triangle' has area ½r² sin 180° = 0, and the segment is the semicircle, area ½πr²."),
  Q("If the radius is doubled and the angle kept the same, by what factor does the segment area change? Why?", "By 4: every term in (θ/360)πr² − ½r² sin θ is proportional to r², because all lengths double and areas scale with the square of lengths.")
 ],
 "practice": [
  P("A sector has radius 12 cm and angle 75°. Find the exact arc length and the perimeter of the sector.", 3, "Arc 5π cm; perimeter 24 + 5π ≈ 39.7 cm",
    ["Arc = (75/360) × 24π = 5π ≈ 15.71 cm.", "Perimeter = 2r + arc = 24 + 5π ≈ 39.7 cm."], "graded"),
  P("A sector with angle 40° has area 50 cm². Find its radius.", 3, "11.97 cm (3 s.f. 12.0 cm)",
    ["(40/360)πr² = 50, so r² = 50 × 360/(40π) = 450/π.", "r = √(450/π) = 11.968… ≈ 12.0 cm."], "graded"),
  P("A chord AB of a circle with centre O and radius 4 cm subtends angle AOB = 100°. Find the area of the major segment.", 4, "44.2 cm²",
    ["Minor segment = (100/360) × 16π − 8 sin 100° = 13.96… − 7.878… = 6.085….", "Major = 16π − 6.085… = 50.265… − 6.085… = 44.18… ≈ 44.2 cm².", "Check with θ = 260°: (260/360)16π − 8 sin 260° = 36.30… + 7.878… = 44.18…"], "graded"),
  P("A chord of length 10 cm is drawn in a circle of radius 8 cm. Find the angle the chord subtends at the centre and the area of the minor segment.", 5, "77.4°; 12.0 cm²",
    ["Cosine rule: cos θ = (8² + 8² − 10²)/(2 × 8 × 8) = 28/128 = 0.21875.", "θ = 77.36…°.", "Segment = (77.36…/360)π × 64 − 32 sin 77.36…° = 43.21… − 31.22… = 11.98… ≈ 12.0 cm² (3 s.f.)."], "exam"),
  P("A design is formed from a sector of radius 10 cm and angle 60°, with the segment between the chord and the arc removed. Show that the remaining area is 25√3 cm².", 3, "Remaining shape is the equilateral triangle: ½ × 10² × sin 60° = 25√3.",
    ["Sector − segment = sector − (sector − triangle) = triangle.", "Triangle with sides 10, 10 and angle 60°: ½ × 100 × (√3/2) = 25√3 cm² (≈ 43.3)."], "exam")
 ],
 "real_questions": [R(2, "nov2020", "1(a)"), R(2, "nov2020", "1(b)"), R(1, "nov2021", "1(a)")]
}

triginequal = {
 "id": "trig-inequalities",
 "title": "Trigonometric inequalities from a graph",
 "why": "Solving an inequality needs one step beyond solving the equation: deciding which intervals between the solutions satisfy it. jun2019 P2 Q6(b) (5 marks, 'show detailed reasoning', a graph supplied) was answered poorly: most found the angles but did not turn them into inequalities, used slack signs, missed the intervals next to 0° and 360°, or gave calculator values without the quadratic. The same 'roots then read the graph' skill is needed for quadratic and cubic inequalities (nov2021 P1 Q3(a), specimen P1 Q7(b)).",
 "premises": [
  {"statement": "sin θ and cos θ are defined for every angle θ as the y- and x-coordinates of the point at angle θ on the unit circle (measured anticlockwise from the positive x-axis); tan θ = sin θ/cos θ, undefined where cos θ = 0 (90°, 270°, …).", "kind": "definition"},
  {"statement": "y = sin θ and y = cos θ are continuous with period 360°; y = tan θ has period 180° and vertical asymptotes at 90° + 180°k.", "kind": "established result"},
  {"statement": "f(θ) > g(θ) exactly where the graph of y = f(θ) lies above the graph of y = g(θ).", "kind": "definition"},
  {"statement": "A continuous function can only change sign by passing through 0 (intermediate value theorem, Bolzano 1817). So between consecutive solutions of f(θ) = g(θ), with no asymptote between them, the sign of f − g is constant.", "kind": "established result"},
  {"statement": "Strict inequalities (<, >) exclude the boundary values; non-strict (≤, ≥) include them.", "kind": "definition"},
  {"statement": "Set notation for a solution: {θ : 30° < θ < 150°}; a union of intervals uses ∪.", "kind": "convention"}
 ],
 "words": [
  {"term": "critical values", "meaning": "The angles where the two sides are equal (or where a side is undefined): the only places the inequality can switch between true and false."},
  {"term": "interval", "meaning": "All the numbers between two end values, e.g. 30° < θ < 150°."},
  {"term": "strict / non-strict", "meaning": "< and > exclude the ends; ≤ and ≥ include them."},
  {"term": "principal value", "meaning": "The single angle the calculator gives for sin⁻¹, cos⁻¹ or tan⁻¹."},
  {"term": "asymptote", "meaning": "A vertical line the graph approaches but never meets; tan θ is undefined there."},
  {"term": "test value", "meaning": "A convenient angle inside an interval used to check whether the inequality holds there."}
 ],
 "concrete_case": "Solve sin θ > ½ for 0° ≤ θ ≤ 360°. Table of values: θ = 0°, 30°, 60°, 90°, 120°, 150°, 180°, 270°, 360° gives sin θ = 0, 0.5, 0.866, 1, 0.866, 0.5, 0, −1, 0. Equality sin θ = ½ at θ = 30° (principal value) and 180° − 30° = 150°. Between 30° and 150°, sin θ is above ½ (at the test value 90°, sin 90° = 1 > ½). From 0° to 30° and from 150° to 360° it is below. So the solution is 30° < θ < 150°; the end values are excluded because at them sin θ equals ½, not more than ½. In set notation: {θ : 30° < θ < 150°}.",
 "explain": [
  "Why find the equation's solutions first. The inequality f(θ) > g(θ) can only change from true to false where f − g changes sign. For continuous functions that happens only where f = g (premise: intermediate value theorem). So the solutions of the equation cut the interval into pieces, and in each piece the inequality is either true everywhere or false everywhere. For tan, an asymptote is also a place where the sign can change without passing through 0, so asymptotes are critical values too.",
  "Why the graph (or a test value) decides each piece. Once you have the pieces, you only need one piece of information for each: above or below. The graph shows it at a glance; a single test value inside the piece proves it.",
  "Rewriting first. If the inequality mixes functions, rearrange to one function compared with a constant, or to a quadratic in one function. Example: 6cos²θ > sin θ + 4 becomes 6(1 − sin²θ) > sin θ + 4, i.e. 6sin²θ + sin θ − 2 < 0, i.e. (2 sin θ − 1)(3 sin θ + 2) < 0, so −2/3 < sin θ < ½. Then solve each boundary and read the sine graph.",
  "Never multiply or divide by an expression whose sign can change. Dividing both sides by cos θ reverses the inequality where cos θ < 0 and keeps it where cos θ > 0. Instead move everything to one side, factorise, and study the sign of each factor on each interval.",
  "The ends of the given interval are not automatically critical values, but the solution intervals often touch them, e.g. 0° < θ < 30° and 318.2° < θ < 360° in jun2019 P2 Q6(b). Those end pieces are the ones most often forgotten.",
  "Provenance. The sign-constancy argument is Bolzano's intermediate value theorem (1817), which made precise the idea that a continuous curve cannot get from below a line to above it without crossing it. Using a sketch to read off inequality regions is the same method you use for quadratic inequalities."
 ],
 "derivations": [
  {"result": "The solution set of f(θ) > g(θ) is a union of intervals between consecutive critical values", "steps": [
   "Let h(θ) = f(θ) − g(θ). The inequality is h(θ) > 0.",
   "Suppose h is continuous on an interval (a, b) and h(θ) ≠ 0 there. If h were positive at one point and negative at another, the intermediate value theorem would give a zero between them — contradiction. So h has one sign on all of (a, b).",
   "Hence: list all zeros of h and points where h is undefined; between consecutive ones, test one value; include the zeros themselves only for ≥ or ≤."]},
  {"result": "Second solutions in [0°, 360°): sin θ = k gives θ = α and 180° − α; cos θ = k gives θ = α and 360° − α; tan θ = k gives θ = α and α + 180°", "steps": [
   "Unit circle: points with the same y-coordinate are reflections in the y-axis, angles α and 180° − α.",
   "Points with the same x-coordinate are reflections in the x-axis, angles α and −α ≡ 360° − α.",
   "tan has period 180°: tan(α + 180°) = (−sin α)/(−cos α) = tan α.",
   "Add or subtract 360° to bring answers into the required interval."]}
 ],
 "beyond_as": [
  "⚠ In the full A level the same inequalities are solved in radians (e.g. 0 ≤ θ ≤ 2π) and may involve compound angles like sin(2θ + 30°); the method is identical: transform the interval, solve, read the graph, transform back.",
  "⚠ The intermediate value theorem needs continuity. tan θ is not continuous at 90° and 270°, which is exactly why asymptotes must be treated as critical values.",
  "⚠ 'tan θ cos θ = sin θ' is true only where tan θ is defined; at 90° and 270° the left side is undefined, so those angles are excluded from the solution of an inequality containing tan θ cos θ even if sin θ would fit. In jun2019 P2 Q6(b) they are excluded anyway because sin 90° = 1 and sin 270° = −1 lie outside −2/3 < sin θ < ½.",
  "What the exam expects: the algebra shown (under 'detailed reasoning' calculator-only roots score little), all critical values in the interval, correct strict/non-strict signs, every interval written, and set notation if asked."
 ],
 "method": [
  {"step": 1, "do": "Rearrange so one side is 0, or so it is one trig function compared with a constant (use sin²θ + cos²θ = 1 and tan θ = sin θ/cos θ). Do not divide by anything that could be negative or zero.", "why": "Keeps the inequality valid everywhere and makes the boundaries easy to find."},
  {"step": 2, "do": "If it is quadratic in sin θ (or cos θ, tan θ), factorise and solve the quadratic inequality for that function first, e.g. −2/3 < sin θ < ½.", "why": "A quadratic in s is negative between its roots and positive outside them."},
  {"step": 3, "do": "Find every angle in the given interval where each boundary equation holds: principal value from the calculator, then the second solution from the symmetry of the graph, then ±360° (or ±180° for tan).", "why": "These are the critical values; missing one shifts every interval."},
  {"step": 4, "do": "Add any asymptotes of tan θ in the interval to the list of critical values.", "why": "The sign can change across an asymptote."},
  {"step": 5, "do": "Sketch the graph of the trig function over the interval with horizontal lines at the boundary values (or use the graph given). Mark the critical values.", "why": "Shows which pieces are above or below."},
  {"step": 6, "do": "Pick the pieces that satisfy the inequality; check one test value in each.", "why": "A test value proves the sign on the whole piece."},
  {"step": 7, "do": "Write each interval with the correct signs (strict for < >, include ends for ≤ ≥, exclude asymptotes), including pieces touching the ends of the domain. Use set notation and ∪ if asked.", "why": "Each interval and the notation can carry marks."}
 ],
 "exam_technique": [
  "Under 'In this question you must show detailed reasoning': write the rearrangement, the factorisation (or formula), the values of sin θ, and the angles; calculator roots alone were penalised in jun2019 P2 Q6(b).",
  "Write the critical angles to 1 d.p. when not exact (e.g. 221.8°, 318.2°); keep exact ones exact (30°, 150°).",
  "State the final answer as inequalities, not as a list of angles: stopping at the angles was the main error in jun2019 P2 Q6(b).",
  "Signs: that mark scheme condoned ≤ for <, but do not rely on it; nov2021 P1 Q3(a) lost one B1 for ≤ instead of <. Use the sign that matches the question.",
  "Set notation: {θ : 0° < θ < 30°} ∪ {θ : 150° < θ < 221.8°} ∪ {θ : 318.2° < θ < 360°}. Use ∪ (union), never ∩, to join separate pieces (nov2021 P1 Q3(a) pitfall).",
  "If you used the given graph, refer to it ('from the graph, 6cos²θ lies above the other curve between …')."
 ],
 "worked": [
  W("Solve cos θ ≤ −0.4 for 0° ≤ θ ≤ 360°.",
    [L("cos⁻¹(−0.4) = 113.58° (principal value).", "M1", "Calculator in degrees; cos⁻¹ gives a value in 0° to 180°."),
     L("Second solution 360° − 113.58° = 246.42°.", "A1", "Symmetry of the cosine graph about 180°."),
     L("The cosine graph is below −0.4 between these values (test 180°: cos 180° = −1 ≤ −0.4).", "M1", "Read the graph or use a test value."),
     L("113.6° ≤ θ ≤ 246.4°.", "A1", "Non-strict, so the end values are included.")],
    "113.6° ≤ θ ≤ 246.4°"),
  W("In this question you must show detailed reasoning. Solve 2cos²θ + 3 sin θ > 3 for 0° ≤ θ ≤ 360°.",
    [L("2(1 − sin²θ) + 3 sin θ > 3 ⇒ 2sin²θ − 3 sin θ + 1 < 0.", "M1", "Use cos²θ = 1 − sin²θ; multiplying by −1 reverses the inequality."),
     L("(2 sin θ − 1)(sin θ − 1) < 0 ⇒ ½ < sin θ < 1.", "M1 A1", "A quadratic with positive leading coefficient is negative between its roots."),
     L("sin θ = ½ at θ = 30°, 150°; sin θ = 1 at θ = 90° only.", "B1", "Critical values in the interval."),
     L("sin θ > ½ for 30° < θ < 150°, but sin θ < 1 excludes θ = 90°.", "", "At 90° sin θ = 1, not less than 1."),
     L("{θ : 30° < θ < 90°} ∪ {θ : 90° < θ < 150°}.", "A1", "Two intervals; 90° must be excluded.")],
    "30° < θ < 90° or 90° < θ < 150°"),
  W("Solve tan 2θ ≥ 1 for 0° ≤ θ < 180°.",
    [L("Let x = 2θ, so 0° ≤ x < 360°.", "M1", "Transform the interval for the compound angle."),
     L("tan x = 1 at x = 45°, 225°; asymptotes at x = 90°, 270°.", "B1", "tan has period 180°; asymptotes are critical values."),
     L("tan x ≥ 1 for 45° ≤ x < 90° and 225° ≤ x < 270°.", "M1", "Each branch of tan increases from −∞ to +∞, so it is ≥ 1 from the root up to the asymptote."),
     L("Divide by 2: 22.5° ≤ θ < 45° or 112.5° ≤ θ < 135°.", "A1", "The ends at asymptotes are excluded (tan undefined).")],
    "22.5° ≤ θ < 45° or 112.5° ≤ θ < 135°")
 ],
 "diagram": "Graph of y = sin θ for 0° ≤ θ ≤ 360°, horizontal axis marked every 30°, vertical axis from −1 to 1. Horizontal dashed line y = ½ meeting the curve at 30° and 150°; the part of the curve above the line is drawn thicker, and the θ-axis between 30° and 150° is shaded with open circles at both ends (strict inequality). Second panel (jun2019 P2 Q6 style): y = sin θ with two dashed lines y = ½ and y = −2/3, crossings at 30°, 150°, 221.8°, 318.2°; the three solution intervals (0°, 30°), (150°, 221.8°), (318.2°, 360°) shaded on the axis where the curve lies between the two lines.",
 "calculator": "Principal values with [SHIFT][cos] (cos⁻¹) −0.4 ) [EXE] in Degree mode (calculator lesson 'trig-inverse'); the second solution is yours. To check which pieces satisfy the inequality, use the Table app (calculator lesson 'table-app'): Define f(x) = 2cos(x)² + 3sin(x) − 3, Start 0, End 360, Step 15; positive rows are where the inequality holds. The table is a check only — under 'detailed reasoning' write the algebra.",
 "traps": [
  T("Stopping at the critical angles: 'θ = 30°, 150°, 221.8°, 318.2°'.", "Use the graph to turn them into intervals: 0° < θ < 30°, 150° < θ < 221.8°, 318.2° < θ < 360°.", "jun2019 P2 Q6(b) examiners' report: 'finding θ values without forming inequalities'."),
  T("Missing the intervals that touch 0° or 360°.", "Check the pieces at both ends of the domain.", "jun2019 P2 Q6(b) pitfall in the analysis of the mark scheme."),
  T("Roots from the calculator without the quadratic under detailed reasoning.", "Show the rearrangement and factorisation (2 sin θ − 1)(3 sin θ + 2).", "jun2019 P2 Q6(b): M1 is for solving the 3-term quadratic; examiners penalised calculator-only roots."),
  T("Dividing by cos θ (or tan θ) without considering its sign.", "Move everything to one side and factorise; analyse the sign of each factor.", "Logic of inequalities (premise); see practice question 5."),
  T("Joining separate intervals with ∩ in set notation.", "Use ∪ for 'or'.", "nov2021 P1 Q3(a) pitfall: intersection instead of union loses the notation mark."),
  T("Wrong strict/non-strict signs.", "< or > ⇒ open ends; ≤ or ≥ ⇒ closed; asymptotes always open.", "nov2021 P1 Q3(a): ≤ instead of < lost one B1; jun2019 P2 Q6(b) report: 'slack inequality signs'.")
 ],
 "reasoning_checks": [
  Q("Why can't you solve sin θ > cos θ by dividing both sides by cos θ to get tan θ > 1?", "Dividing by cos θ reverses the inequality where cos θ < 0. On 0° ≤ θ ≤ 360°, sin θ > cos θ holds for 45° < θ < 225°, but tan θ > 1 holds for 45° < θ < 90° and 225° < θ < 270°: the two answers differ on 90°–225° and 225°–270° exactly where cos θ < 0."),
  Q("The equation 2sin²θ − 3 sin θ + 1 = 0 has three solutions in [0°, 360°] (30°, 90°, 150°). Why does the inequality 2sin²θ − 3 sin θ + 1 < 0 not change sign at 90°?", "At 90°, sin θ = 1 is a maximum of sin θ, so sin θ touches 1 and goes back down without crossing. The factor (sin θ − 1) is ≤ 0 on both sides of 90°, so the product keeps its sign; 90° is a zero but not a sign change, and it is excluded only because the inequality is strict."),
  Q("For sin θ > k on 0° ≤ θ < 360°, for which values of k is the solution set empty, and for which is it all θ except one or more angles?", "Empty for k ≥ 1 (sin θ never exceeds 1). For k < −1 every θ works. For k = −1 every θ except 270°."),
  Q("A student solves tan θ < 1 on 0° ≤ θ < 360° and answers 0° ≤ θ < 45° and 180° ≤ θ < 225°. What has been missed and why?", "The pieces after each asymptote: tan θ is negative (so < 1) on 90° < θ < 180° and 270° < θ < 360°. Correct answer: 0° ≤ θ < 45°, 90° < θ < 225°, 270° < θ < 360°. The asymptotes at 90° and 270° are critical values.")
 ],
 "practice": [
  P("Solve sin θ ≤ 0.3 for 0° ≤ θ ≤ 360°.", 3, "0° ≤ θ ≤ 17.5° or 162.5° ≤ θ ≤ 360°",
    ["sin⁻¹ 0.3 = 17.46°; second solution 162.54°.", "sin θ ≤ 0.3 outside the hump between them.", "0° ≤ θ ≤ 17.5°, 162.5° ≤ θ ≤ 360°."], "graded"),
  P("Solve √3 tan θ < 1 for 0° ≤ θ ≤ 360°.", 4, "0° ≤ θ < 30°, 90° < θ < 210°, 270° < θ ≤ 360°",
    ["tan θ < 1/√3; tan θ = 1/√3 at 30°, 210°.", "Asymptotes at 90°, 270°.", "Each branch increases; below 1/√3 from the asymptote (or 0°) up to the root.", "0° ≤ θ < 30°, 90° < θ < 210°, 270° < θ ≤ 360°."], "graded"),
  P("Solve 6cos²θ − cos θ − 1 > 0 for 0° ≤ θ ≤ 360°.", 5, "0° ≤ θ < 60°, 109.5° < θ < 250.5°, 300° < θ ≤ 360°",
    ["(3 cos θ + 1)(2 cos θ − 1) > 0 ⇒ cos θ > ½ or cos θ < −1/3.", "cos θ = ½ at 60°, 300°; cos θ = −1/3 at 109.47°, 250.53°.", "cos θ > ½: 0° ≤ θ < 60° or 300° < θ ≤ 360°.", "cos θ < −1/3: 109.5° < θ < 250.5°."], "graded"),
  P("In this question you must show detailed reasoning. Solve 3cos²θ > 2 + sin θ for 0° < θ < 360°, giving the critical angles to 1 decimal place.", 6, "0° < θ < 25.7°, 154.3° < θ < 230.1°, 309.9° < θ < 360°",
    ["3(1 − sin²θ) > 2 + sin θ ⇒ 3sin²θ + sin θ − 1 < 0.", "Roots of 3s² + s − 1 = 0: s = (−1 ± √13)/6 = 0.4343 or −0.7676. So −0.7676 < sin θ < 0.4343.", "sin θ = 0.4343: θ = 25.7°, 154.3°. sin θ = −0.7676: principal value −50.1°, so θ = 230.1°, 309.9°.", "From the sine graph: sin θ < 0.4343 on (0°, 25.7°) and (154.3°, 360°); sin θ > −0.7676 removes (230.1°, 309.9°).", "Answer: 0° < θ < 25.7°, 154.3° < θ < 230.1°, 309.9° < θ < 360°."], "exam"),
  P("Solve 2 sin θ > tan θ for 0° < θ < 360°, θ ≠ 90°, 270°.", 6, "0° < θ < 60°, 90° < θ < 180°, 270° < θ < 300°",
    ["Do not divide by cos θ. Write 2 sin θ − sin θ/cos θ > 0 ⇒ sin θ(2 cos θ − 1)/cos θ > 0.", "Critical values: sin θ = 0 at 180°; cos θ = ½ at 60°, 300°; cos θ = 0 at 90°, 270°.", "Signs (sin, 2cos − 1, cos): (0°,60°) +,+,+ ⇒ +; (60°,90°) +,−,+ ⇒ −; (90°,180°) +,−,− ⇒ +; (180°,270°) −,−,− ⇒ −; (270°,300°) −,−,+ ⇒ +; (300°,360°) −,+,+ ⇒ −.", "Answer: 0° < θ < 60°, 90° < θ < 180°, 270° < θ < 300°."], "exam")
 ],
 "real_questions": [R(2, "jun2019", "6(b)"), R(1, "nov2021", "3(a)"), R(1, "specimen", "7(b)")]
}

radar = {
 "id": "radar",
 "title": "Radar diagrams",
 "why": "The specification includes 'non-standard representations' of data (2.02a guidance), and the large data set is often presented in unfamiliar diagrams. jun2018 P1 Q13 used two radar diagrams of the 2011 age profiles of Liverpool and Rutland for 7 marks. Part (iii) was answered poorly: the diagrams had different scales, so only proportions could be compared, and answers comparing numbers were rejected. Part (i) needed a precise advantage and disadvantage of using different scales; vague statements scored 0.",
 "premises": [
  {"statement": "A radar diagram (radar chart, star plot, spider chart) has one spoke (radius) per category, all starting at a common centre and spaced at equal angles.", "kind": "definition"},
  {"statement": "The distance of the dot along a spoke from the centre represents the value for that category, on a linear scale usually starting from 0 at the centre and shown by concentric rings.", "kind": "convention"},
  {"statement": "The dots are joined to form a polygon. The lines between spokes have no meaning in themselves (there is no data 'between' two categories).", "kind": "convention"},
  {"statement": "If two diagrams use different scales, a given distance represents different numbers on each, but the SHAPE of each polygon still shows how the values compare with each other within that diagram.", "kind": "established result"},
  {"statement": "The proportion in a category = value ÷ total of all categories.", "kind": "definition"}
 ],
 "words": [
  {"term": "spoke / radius", "meaning": "A line from the centre for one category."},
  {"term": "scale ring", "meaning": "A concentric circle (or polygon) marking a value, e.g. 50 000."},
  {"term": "profile", "meaning": "The pattern of values across all the categories: the shape of the polygon."},
  {"term": "proportion", "meaning": "Value as a fraction of the total."},
  {"term": "absolute number", "meaning": "The actual count, not a fraction."},
  {"term": "cohort", "meaning": "A group of people born in the same period, who move into the next age group as time passes."}
 ],
 "concrete_case": "Two towns' populations by age group (spokes 1–6: 0–17, 18–29, 30–44, 45–59, 60–74, 75+). Town A: 30 000, 20 000, 25 000, 22 000, 15 000, 8000 (total 120 000). Town B: 3000, 1200, 2000, 2400, 2200, 1200 (total 12 000). Draw A with rings at 10 000, 20 000, 30 000 and B with rings at 1000, 2000, 3000. Both polygons reach the outer ring on spoke 1, because 0–17 is the largest group in each. Proportions: Town A 25.0%, 16.7%, 20.8%, 18.3%, 12.5%, 6.7%; Town B 25.0%, 10.0%, 16.7%, 20.0%, 18.3%, 10.0%. So: the same proportion of children (25%) in both; A has a larger proportion of 18–29s (16.7% vs 10%) and B a larger proportion of over-60s (28.3% vs 19.2%). With different scales the polygons look about the same size, so any statement like 'B has about as many 0–17s as A' would be wildly wrong: A has 10 times as many.",
 "explain": [
  "What a radar diagram encodes. Each value is a distance along its own spoke. Reading one value is like reading a bar on a bar chart that has been rotated: find the dot, compare its distance with the rings, interpolate. The polygon joining the dots is only a visual aid to see the profile at once.",
  "Why the scale matters for comparisons. If two diagrams share a scale, equal distances mean equal numbers, so you can compare absolute numbers category by category. If the scales differ (one ring = 50 000 on one, 5000 on the other), you cannot compare numbers by eye, but you can compare shapes: whether a category is large or small relative to the others in the same place. That is a comparison of proportions. This is exactly the advantage and disadvantage asked for in jun2018 Q13(i).",
  "Why the polygon area is misleading. For n equally spaced spokes the polygon is made of n triangles, each with two sides rᵢ and rᵢ₊₁ and angle 360°/n between them, so area = ½ sin(360°/n) Σ rᵢrᵢ₊₁. The area depends on which categories are next to each other (the order of the spokes) and grows like the square of the values. So a bigger-looking polygon does not mean a proportionally bigger total, and reordering the spokes changes the area without changing the data.",
  "When radar diagrams are useful. For several categories measured on the same scale, especially cyclical ones (months of the year, hours of the day, compass directions), and to compare profiles of a few groups. They are poor for precise reading and for many groups at once; a bar chart of percentages is usually clearer.",
  "Interpreting in context (large data set questions). Age profiles over time: each age group moves into the next older group as years pass (cohorts), and births depend on how many people are of child-bearing age. jun2018 Q13(iv): Liverpool had a large proportion of 18–29s and 30–44s and Rutland a small one, so more births would be expected in Liverpool relative to its population.",
  "Provenance. Star-shaped plots of several variables are credited to the German statistician Georg von Mayr (1877). They became popular for comparing multivariate profiles in the 20th century, including in sports and product comparisons."
 ],
 "derivations": [
  {"result": "Area of a radar polygon with n equally spaced spokes = ½ sin(360°/n) × (r₁r₂ + r₂r₃ + … + rₙr₁)", "steps": [
   "The polygon is split by the spokes into n triangles meeting at the centre.",
   "Triangle i has sides rᵢ and rᵢ₊₁ with angle 360°/n between them, so its area is ½rᵢrᵢ₊₁ sin(360°/n) (area = ½ab sin C).",
   "Add the n triangles (with rₙ₊₁ = r₁).",
   "Consequences: doubling every value multiplies the area by 4; swapping the order of spokes changes the products rᵢrᵢ₊₁ and so changes the area. Example with Town A in thousands (30, 20, 25, 22, 15, 8), 6 spokes: area = ½ sin 60° × (600 + 500 + 550 + 330 + 120 + 240) = 1013.2 units²; reordering to (30, 8, 25, 15, 20, 22) gives ½ sin 60° × (240 + 200 + 375 + 300 + 440 + 660) = 959.1 units². Same data, different area."]},
  {"result": "Comparing proportions between diagrams with different scales", "steps": [
   "Proportion in category i = rᵢ/Σr (in that diagram's units).",
   "Changing the scale multiplies every rᵢ by the same factor, which cancels in rᵢ/Σr.",
   "So the shape (relative lengths) carries the proportions, whatever the scale; the absolute values need the scale."]}
 ],
 "beyond_as": [
  "⚠ Radar diagrams are not standard in most statistics courses; the exam expects you to read them from first principles, as with any non-standard diagram.",
  "⚠ The polygon's lines between spokes have no meaning, and the area depends on spoke order. Never compare areas of radar polygons to compare totals.",
  "⚠ Comparing shapes is only a rough guide to proportions. A precise comparison needs the actual values divided by each total.",
  "What the exam expects: read a value from a scale (with a sensible range accepted), compare proportions not numbers when scales differ, give one-line advantages and disadvantages, and justify claims in context using both areas."
 ],
 "method": [
  {"step": 1, "do": "Read the key: which category each spoke is, and what each ring is worth on EACH diagram.", "why": "Scales may differ between diagrams."},
  {"step": 2, "do": "To read a value, locate the dot, see which rings it lies between, and interpolate (state an approximate value).", "why": "Distance along the spoke is the value."},
  {"step": 3, "do": "To compare two diagrams with different scales, compare proportions: which categories are large or small relative to the others in each diagram. Do not compare numbers by eye.", "why": "Only shape (relative sizes) survives a change of scale."},
  {"step": 4, "do": "If numbers are needed, estimate each value, add for the total, and divide.", "why": "Turns a visual impression into a checkable proportion."},
  {"step": 5, "do": "For claims about the future (e.g. births, ageing), name the relevant age group, say whether it is a large or small proportion in EACH place, and link to the claim.", "why": "Mark schemes require both places to be contrasted."}
 ],
 "exam_technique": [
  "Advantage/disadvantage of different scales (jun2018 Q13(i)): one line each — 'Advantage: the shapes (age profiles, proportions) can be compared. Disadvantage: the actual numbers (population sizes) cannot easily be compared.' Vague statements ('easier to see the results', 'can't compare results') were rejected.",
  "Reading a value: give a single sensible estimate (jun2018 Q13(ii) accepted 75 000 to 95 000 for about 90 000). Check whether the dot is above or below a ring before writing the ring's value.",
  "Comparing profiles (jun2018 Q13(iii)): name the age group and the place, and use the word 'proportion', e.g. 'Liverpool has a larger proportion of 18–29 year olds than Rutland.' 'Liverpool has more 18–29s' was rejected.",
  "Justifying a claim (jun2018 Q13(iv)): identify the group that drives the change (people of child-bearing age), and say it is large in one place AND small in the other.",
  "Keep answers short. The examiners noted long essays that never stated the key point."
 ],
 "worked": [
  W("Two radar diagrams show the numbers of people in six age groups (spokes 1–6: 0–17, 18–29, 30–44, 45–59, 60–74, 75+) in Town A and Town B. Town A's rings are at 10 000, 20 000, 30 000; Town B's rings are at 1000, 2000, 3000. The dots are: Town A 30 000, 20 000, 25 000, 22 000, 15 000, 8000; Town B 3000, 1200, 2000, 2400, 2200, 1200. (a) Estimate the number of 45–59 year olds in Town A. (b) State two main differences between the age profiles of the towns. (c) A councillor says 'Town B has a similar number of children to Town A, because the diagrams look the same on spoke 1.' Comment.",
    [L("(a) The dot on spoke 4 lies a little above the 20 000 ring: about 22 000.", "B1", "Interpolate between rings; a range would be accepted."),
     L("(b) Town A has a larger proportion of 18–29 year olds than Town B (A: 20 000/120 000 ≈ 17%; B: 1200/12 000 = 10%).", "E1", "Name the group, the town and 'proportion'."),
     L("Town B has a larger proportion of people aged 60 and over than Town A (B: 3400/12 000 ≈ 28%; A: 23 000/120 000 ≈ 19%).", "E1", "Second distinct difference, again as proportions."),
     L("(c) The scales differ: spoke 1 reaches the outer ring on both, but that ring is 30 000 for A and 3000 for B, so A has about 10 times as many children. The same proportion (25%) are children in both towns, not the same number.", "E1", "The disadvantage of different scales applied in context.")],
    "(a) about 22 000 (b) A: larger proportion of 18–29s; B: larger proportion of over-60s (c) wrong: same proportion, not same number"),
  W("Using the data for Towns A and B above: (a) give one advantage and one disadvantage of drawing the two radar diagrams with different scales; (b) assuming no migration, explain why the number of children aged 0–17 might be expected to increase faster, relative to population, in Town A than in Town B over the next ten years.",
    [L("(a) Advantage: both polygons fill the diagram, so the shapes (proportions in each age group) are easy to compare.", "E1", "Different scales preserve shape."),
     L("Disadvantage: the actual numbers in each age group (the population sizes) cannot easily be compared between the towns.", "E1", "Distances mean different numbers on each diagram."),
     L("(b) Most births are to people aged about 18–44.", "E1", "Identify the group that produces new children."),
     L("Town A has a larger proportion in these groups (45 000/120 000 = 37.5%) than Town B (3200/12 000 ≈ 26.7%), so more births per head would be expected in A.", "E1", "Contrast both towns, using proportions.")],
    "(a) proportions comparable / numbers not comparable (b) larger proportion of child-bearing age in A")
 ],
 "diagram": "Two radar diagrams side by side, each with six spokes at 60° intervals, spoke 1 pointing straight up and numbering clockwise. Left: 'Town A', concentric hexagonal rings labelled 10 000, 20 000, 30 000; dots at 30 000 (spoke 1), 20 000 (2), 25 000 (3), 22 000 (4), 15 000 (5), 8000 (6), joined into a polygon. Right: 'Town B', rings 1000, 2000, 3000; dots at 3000, 1200, 2000, 2400, 2200, 1200. A key below: spoke 1 = 0–17, 2 = 18–29, 3 = 30–44, 4 = 45–59, 5 = 60–74, 6 = 75+. A third small panel: the same Town A data with spokes reordered (30, 8, 25, 15, 20, 22) to show a different polygon shape and area for identical data.",
 "calculator": None,
 "traps": [
  T("Comparing numbers between diagrams with different scales ('Liverpool has more 18–29s than Rutland').", "Compare proportions: 'Liverpool has a larger proportion of 18–29 year olds than Rutland.'", "jun2018 P1 Q13(iii): mark scheme rejects comparing numbers; examiners' report — answered poorly for this reason."),
  T("Vague advantages/disadvantages: 'easier to see the results', 'can't compare results'.", "Advantage: proportions/shape comparable; disadvantage: actual numbers not easily compared.", "jun2018 P1 Q13(i) mark scheme rejects both vague phrases."),
  T("Describing only one area when justifying a contrast.", "State the relevant group is large in one area and small in the other.", "jun2018 P1 Q13(iv): E1dep needs the contrast; 'this group is larger in L' alone was rejected."),
  T("Reading the ring value when the dot is below it (e.g. 100 000 for a dot just below that ring).", "Check which side of the ring the dot lies and interpolate.", "jun2018 P1 Q13(ii) examiners' report."),
  T("Judging totals by polygon area.", "Area depends on spoke order and on squares of the values; add the values instead.", "Area formula derived above (½ab sin C on each triangle).")
 ],
 "reasoning_checks": [
  Q("Two radar diagrams with the SAME scale have polygons of exactly the same shape, but one is twice as large in every direction. What can you say about the totals and the proportions?", "Every value is doubled, so the total is doubled and every proportion is the same. The polygon's area is 4 times as large, which shows why area overstates the difference."),
  Q("Why is a radar diagram a natural choice for average monthly rainfall, but a poor choice for six unrelated survey questions scored on different scales?", "Months are cyclical, so December's spoke sits next to January's, and the shape shows the seasonal cycle. Unrelated questions on different scales cannot share rings, and their order is arbitrary, so the shape means nothing."),
  Q("A radar diagram has 4 spokes with values 4, 4, 4, 4. Find its area and compare with values 8, 0, 8, 0 (same total).", "Area = ½ sin 90° × (16 + 16 + 16 + 16) = 32. For 8, 0, 8, 0: ½ × (0 + 0 + 0 + 0) = 0. Same total, completely different areas: the polygon collapses to a line.")
 ],
 "practice": [
  P("On a radar diagram the rings are at 2000, 4000 and 6000. A dot lies about one quarter of the way from the 4000 ring to the 6000 ring. Estimate the value.", 1, "About 4500",
    ["Rings 2000 apart; a quarter of 2000 = 500.", "4000 + 500 = 4500."], "graded"),
  P("Explain why the order in which categories are placed around a radar diagram can change the impression it gives, even though it does not change the data.", 2, "The polygon area and shape depend on which values are adjacent (area = ½ sin(360°/n) Σ rᵢrᵢ₊₁), so reordering changes the picture though the values are the same.",
    ["Each triangle's area depends on the two adjacent values.", "Reordering changes the pairs, so the polygon's area and shape change; the values on each spoke do not."], "graded"),
  P("Town C has 0–17: 18 000, 18–29: 9000, 30–44: 15 000, 45–59: 16 000, 60–74: 14 000, 75+: 8000. Town D has 0–17: 1500, 18–29: 1600, 30–44: 1400, 45–59: 1000, 60–74: 700, 75+: 300. Their radar diagrams use different scales. State two main differences in the age profiles.", 2, "D has a larger proportion of 18–29s (about 24.6% vs 11.25%); C has a larger proportion of people aged 60+ (27.5% vs about 15.4%).",
    ["Totals: C 80 000, D 6500.", "18–29: C 9000/80 000 = 11.25%; D 1600/6500 ≈ 24.6%.", "60+: C 22 000/80 000 = 27.5%; D 1000/6500 ≈ 15.4%.", "State each as a comparison of proportions."], "exam"),
  P("Using Towns C and D, a planner claims that over the next 15 years, assuming no migration, the proportion of residents aged 75+ will rise more in Town C than in Town D. Use the data to justify this claim.", 2, "The 60–74 group, who will move into 75+, is a much larger proportion in C (17.5%) than in D (about 10.8%).",
    ["Over 15 years most of today's 60–74s become 75+.", "C: 14 000/80 000 = 17.5%; D: 700/6500 ≈ 10.8%.", "So C's 75+ proportion is fed by a larger share of its population."], "exam")
 ],
 "real_questions": [R(1, "jun2018", "13(i)"), R(1, "jun2018", "13(ii)"), R(1, "jun2018", "13(iii)"), R(1, "jun2018", "13(iv)")]
}

discrete = {
 "id": "discrete-distributions",
 "title": "Discrete probability distributions from a table or formula; the discrete uniform distribution",
 "why": "A distribution given by a table or a formula appears in almost every Paper 1: find an unknown using 'probabilities sum to 1' (jun2018 Q10(i), nov2021 Q13(a)), then combine two or three independent values (jun2018 Q10(ii), nov2020 Q11(b), specimen Q9, jun2022 Q11, jun2025 Q11, jun2026 Q9). The examiners report candidates missing cases or orders (jun2018 Q10(ii) 'most scored only one mark'), and trying to find n instead of using symmetry for a uniform distribution (nov2021 Q13(b)). jun2024 Q11(b) showed many think a fair (uniform) die has LESS spread than a biased one.",
 "premises": [
  {"statement": "A random variable X is a rule that gives a number to each outcome of an experiment (e.g. the score on a spinner). Capital X is the variable; small x is a particular value it can take.", "kind": "definition"},
  {"statement": "X is discrete if it can take only separate values (a finite list at AS).", "kind": "definition"},
  {"statement": "The probability distribution of X lists every value x with P(X = x), as a table or a formula.", "kind": "definition"},
  {"statement": "The events X = x₁, X = x₂, … are mutually exclusive and together cover the sample space, so Σ P(X = x) = 1, and each 0 ≤ P(X = x) ≤ 1.", "kind": "established result"},
  {"statement": "X has a discrete uniform distribution on n values if each value has probability 1/n.", "kind": "definition"},
  {"statement": "'Two values of X are chosen at random' means two independent observations X₁, X₂ with the same distribution, so P(X₁ = a and X₂ = b) = P(X = a)P(X = b).", "kind": "convention"}
 ],
 "words": [
  {"term": "random variable", "meaning": "A numerical outcome of a random experiment, written with a capital letter."},
  {"term": "P(X = x)", "meaning": "The probability that the random variable X takes the particular value x."},
  {"term": "probability distribution", "meaning": "The full list of values and their probabilities."},
  {"term": "discrete uniform", "meaning": "All n values equally likely, each with probability 1/n."},
  {"term": "independent observations", "meaning": "Values whose outcomes do not affect each other's probabilities."},
  {"term": "Σ", "meaning": "'Sum of': add the expression over every value."},
  {"term": "P(X ≤ x)", "meaning": "Probability that X is at most x: add P(X = k) for every k ≤ x."}
 ],
 "concrete_case": "A fair four-sided spinner has sides 1, 2, 3, 4. Score X: P(X = x) = 1/4 for x = 1, 2, 3, 4 — a discrete uniform distribution. Sum 4 × 1/4 = 1. Now a biased spinner with P(X = x) = kx for x = 1, 2, 3, 4: the probabilities k, 2k, 3k, 4k must add to 1, so 10k = 1 and k = 1/10. Table: x = 1, 2, 3, 4 with probabilities 0.1, 0.2, 0.3, 0.4. Spin it twice. P(both 4) = 0.4 × 0.4 = 0.16. P(total 5) needs the pairs (1, 4), (4, 1), (2, 3), (3, 2): 2(0.1 × 0.4) + 2(0.2 × 0.3) = 0.08 + 0.12 = 0.2. P(the two scores are equal) = 0.1² + 0.2² + 0.3² + 0.4² = 0.01 + 0.04 + 0.09 + 0.16 = 0.3, so by symmetry P(first > second) = (1 − 0.3)/2 = 0.35.",
 "explain": [
  "Why probabilities sum to 1. X must take exactly one of its values: the events 'X = x' do not overlap and between them cover everything. By the addition axiom their probabilities add to P(S) = 1. This single equation is how unknowns in a table or formula are found.",
  "A formula is just a compact table. P(X = x) = 0.05x(x + 1) for x = 1, 2, 3 means: substitute each allowed x. x = 1: 0.1; x = 2: 0.3; x = 3: 0.6. Sum 1. Always tabulate before using it; values outside the stated list have probability 0.",
  "Combining independent values. Two values X₁, X₂ form a two-stage experiment: a tree with branches P(X = x) at each stage, or a grid with one row per value of X₁ and one column per value of X₂. Each cell's probability is a product (independence). An event like 'sum is 5' or 'product exceeds sum' is a set of cells: list them all, multiply, add.",
  "The symmetry shortcut. Because X₁ and X₂ have the same distribution and are independent, P(X₁ > X₂) = P(X₂ > X₁). With P(X₁ = X₂) = Σ p², we get P(X₁ > X₂) = (1 − Σ p²)/2. This is the accepted alternative method in specimen Q9 and the intended method in nov2021 Q13(b).",
  "Uniform distributions. With n equally likely values, P(X₁ = X₂) = n × (1/n)² = 1/n. In nov2021 Q13(b), P(Y₁ = Y₂) = 0.02 gives n = 50, but the question only needs P(Y₁ > Y₂) = (1 − 0.02)/2 = 0.49.",
  "Spread of a uniform distribution. Equal probabilities put as much weight at the extremes as in the middle, so a uniform distribution on 1–6 is more spread out than a distribution on 1–6 that is concentrated near the middle. jun2024 Q11(b) expected 'larger' for a fair die's standard deviation, with this reason.",
  "Provenance. Gerolamo Cardano (Liber de ludo aleae, written c. 1564, published 1663) counted equally likely dice outcomes to find probabilities of totals — the uniform distribution and the sample-space grid are this idea. The random variable as a function on the sample space is Kolmogorov's 1933 formalisation."
 ],
 "derivations": [
  {"result": "Σ P(X = x) = 1", "steps": [
   "For different values a ≠ b, 'X = a' and 'X = b' cannot both happen: mutually exclusive.",
   "Every outcome gives X some value, so the union of all 'X = x' is S.",
   "Axiom 3 (finite additivity) and axiom 2: Σ P(X = x) = P(S) = 1."]},
  {"result": "For independent X₁, X₂ with the same distribution: P(X₁ = X₂) = Σ p(x)² and P(X₁ > X₂) = (1 − Σ p(x)²)/2", "steps": [
   "'X₁ = X₂' is the union over x of 'X₁ = x and X₂ = x', mutually exclusive; each has probability p(x) × p(x) by independence. So P(X₁ = X₂) = Σ p(x)².",
   "Swapping the labels of the two (identical, independent) observations turns 'X₁ > X₂' into 'X₂ > X₁', so these have equal probability.",
   "'X₁ > X₂', 'X₁ < X₂', 'X₁ = X₂' are mutually exclusive and exhaustive: 2P(X₁ > X₂) + P(X₁ = X₂) = 1.",
   "Example (specimen Q9: P = 0.6, 0.3, 0.1): Σp² = 0.36 + 0.09 + 0.01 = 0.46, so P(second > first) = 0.54/2 = 0.27."]},
  {"result": "Discrete uniform on n values: P(X = x) = 1/n and P(X₁ = X₂) = 1/n", "steps": [
   "n equal probabilities adding to 1: n × p = 1, so p = 1/n.",
   "P(X₁ = X₂) = Σ (1/n)² over n values = n/n² = 1/n."]}
 ],
 "beyond_as": [
  "⚠ OCR's AS specification excludes calculating the mean and variance of a discrete random variable (2.04a guidance). They exist and are defined by E(X) = Σ x P(X = x) and Var(X) = Σ x² P(X = x) − [E(X)]²; they appear in Further Mathematics. The examined AS skills are building and using the table.",
  "⚠ 'Discrete uniform' does not have to mean the values 1 to n; any n equally likely values (e.g. 0, 5, 10) form a discrete uniform distribution. There is also a continuous uniform distribution (equal probability density over an interval), which is not on the AS course.",
  "⚠ Independence of repeated values is an assumption of the model. Real 'repeated spins' are independent; 'goals in consecutive matches' (jun2022 Q11) are independent only because the question says so.",
  "What the exam expects: Σp = 1 written as an equation, tabulated probabilities, systematic listing of every pair or triple (all orders), products of the correct number of factors, and the symmetry shortcut when it fits."
 ],
 "method": [
  {"step": 1, "do": "If the distribution is a formula, substitute every allowed x and write the table.", "why": "A table makes missing values and errors visible."},
  {"step": 2, "do": "If there are unknowns, write Σ P(X = x) = 1 as an equation (plus any extra condition given) and solve.", "why": "The only general constraint on a distribution."},
  {"step": 3, "do": "Check each probability is between 0 and 1.", "why": "A negative 'probability' means an error or a rejected root."},
  {"step": 4, "do": "For two (or three) values, draw a grid (or list) of all combinations and mark the ones that satisfy the event.", "why": "Systematic listing is the cure for missing cases."},
  {"step": 5, "do": "Multiply the probabilities in each marked combination (one factor per value) and add.", "why": "Independence within a combination; mutual exclusivity between combinations."},
  {"step": 6, "do": "Look for a shortcut: complement (1 − P(not)), or symmetry P(X₁ > X₂) = (1 − P(X₁ = X₂))/2.", "why": "Fewer terms, fewer slips."},
  {"step": 7, "do": "Give the answer exactly (fraction) or to 3 s.f.; answer any 'decide' part with a sentence.", "why": "Accuracy and conclusion marks."}
 ],
 "exam_technique": [
  "Write the equation, e.g. '3/8 + 5/16 + 4p + p = 1', for the M1 (jun2018 Q10(i)); sum the probabilities, not x × P (examiners noted some summed xp).",
  "In 'show that' parts with a given answer (jun2026 Q9(b) 'Show that P(X = 5) = 1/9'), write every product, e.g. 2 × (1/3 × 1/6), before the given value.",
  "List the combinations explicitly: the B1/M1 in nov2020 Q11(b) and nov2021 Q13(a) is for identifying the outcomes ((1,1,3), (1,1,4), (1,2,4), (2,1,4); or (2,3), (3,2), (3,3)).",
  "Use the shortcut where it is natural; the mark schemes accept (1 − P(equal))/2 (specimen Q9) and 1 − (5/8)² (jun2018 Q10(ii)).",
  "Answer only in 'Determine' questions risks 0: jun2026 Q9(c) gave only SC B1 for an unsupported answer."
 ],
 "worked": [
  W("The random variable X has probability distribution P(X = x) = k(x + 1) for x = 0, 1, 2, 3. (a) Find k. (b) Find P(X ≥ 2). (c) Two values of X are chosen at random. Find the probability that their product is 0.",
    [L("(a) k(1) + k(2) + k(3) + k(4) = 1 ⇒ 10k = 1 ⇒ k = 1/10.", "M1 A1", "Probabilities sum to 1; the formula tabulates as k, 2k, 3k, 4k."),
     L("Table: x = 0, 1, 2, 3 with P = 0.1, 0.2, 0.3, 0.4.", "", "Write it out before using it."),
     L("(b) P(X ≥ 2) = 0.3 + 0.4 = 0.7.", "B1", "Add the values 2 and 3."),
     L("(c) Product is 0 unless both are non-zero: P(product ≠ 0) = (1 − 0.1)² = 0.81.", "M1", "Complement: needs X₁ ≠ 0 and X₂ ≠ 0."),
     L("P(product = 0) = 1 − 0.81 = 0.19.", "A1", "Direct: 0.1 × 0.1 + 2 × 0.1 × 0.9 = 0.01 + 0.18 = 0.19 (three cases).")],
    "(a) 1/10 (b) 0.7 (c) 0.19"),
  W("The random variable X takes values 1, 2, 3, 4 with P(X = 1) = a, P(X = 2) = 0.3, P(X = 3) = b, P(X = 4) = 0.2. It is given that P(X ≤ 2) = 0.45. (a) Find a and b. (b) Two values of X are chosen at random. Find the probability that their sum is 5.",
    [L("(a) a + 0.3 = 0.45 ⇒ a = 0.15.", "B1", "Use the extra condition."),
     L("0.15 + 0.3 + b + 0.2 = 1 ⇒ b = 0.35.", "M1 A1", "Sum to 1."),
     L("(b) Sum 5: (1, 4), (4, 1), (2, 3), (3, 2).", "B1", "List all orders."),
     L("P = 2(0.15 × 0.2) + 2(0.3 × 0.35) = 0.06 + 0.21", "M1", "Products of independent values; two orders each."),
     L("= 0.27.", "A1", "")],
    "(a) a = 0.15, b = 0.35 (b) 0.27"),
  W("A random variable Y has a discrete uniform distribution on n values. Two values Y₁ and Y₂ are chosen at random, and P(Y₁ = Y₂) = 0.04. (a) Find n. (b) Find P(Y₁ > Y₂).",
    [L("(a) P(Y₁ = Y₂) = n × (1/n)² = 1/n = 0.04 ⇒ n = 25.", "B1", "Each of the n matching pairs has probability 1/n²."),
     L("(b) By symmetry P(Y₁ > Y₂) = P(Y₁ < Y₂), and the three cases sum to 1:", "M1", "Identical independent observations."),
     L("P(Y₁ > Y₂) = ½(1 − 0.04) = 0.48.", "A1", "Part (a) is not needed for (b).")],
    "(a) 25 (b) 0.48")
 ],
 "diagram": "A 4 × 4 sample-space grid for two independent spins of the biased spinner P(X = x) = 0.1, 0.2, 0.3, 0.4 (x = 1–4). Rows labelled X₁ = 1–4 with their probabilities in the margin, columns X₂ = 1–4 likewise. Each cell shows the product, e.g. row 2, column 3: 0.06. Cells with total 5 ((1,4), (2,3), (3,2), (4,1)) shaded in one colour (sum 0.2); diagonal cells (equal scores) outlined (sum 0.3); cells above the diagonal (X₂ > X₁) hatched, sum 0.35 = (1 − 0.3)/2.",
 "calculator": "Tabulate a formula with the Table app (calculator lesson 'table-app'): Define f(x) = (x + 1)/10, Start 0, End 3, Step 1 gives 0.1, 0.2, 0.3, 0.4. Fractions with [□/□] keep results exact (calculator lesson 'exact-fractions-surds'). The calculator's Distribution app is for binomial distributions; there is no menu for a general table, so the products are written by hand.",
 "traps": [
  T("Missing cases or orders when two values are combined (e.g. product 0 counted only for (0, non-zero)).", "List every pair in a grid; or use a complement: P(product 0) = 1 − P(both non-zero).", "jun2018 P1 Q10(ii) examiners' report: most scored 1 of 3 marks for missing combinations; mark scheme accepts 1 − (5/8)²."),
  T("Counting only one order of a pair: P(X = 5) = P(2)P(3).", "Both (2, 3) and (3, 2): 2 × P(2)P(3).", "jun2026 P1 Q9(b) pitfall 'counting only one order'; nov2021 P1 Q13(a) pitfall 'missing one ordering'."),
  T("Including a case that fails the condition, e.g. (2, 2) for 'product greater than sum'.", "Check each case: 2 × 2 = 4 = 2 + 2, not greater.", "nov2021 P1 Q13(a) pitfall 'including (2,2) where product equals sum'."),
  T("Summing x × P(X = x) instead of P(X = x) to find an unknown.", "Σ P(X = x) = 1.", "jun2018 P1 Q10(i) examiners' report."),
  T("Trying to find n for a uniform distribution when only symmetry is needed.", "P(Y₁ > Y₂) = (1 − P(Y₁ = Y₂))/2.", "nov2021 P1 Q13(b) pitfall."),
  T("Doubling the values of X instead of pairing sums ('sum of first two is double the sum of the last two').", "Pair the values of the sums: P(S = 4)P(S = 2) + P(S = 6)P(S = 3).", "jun2026 P1 Q9(c) mark scheme: doubling X values scores 0."),
  T("Thinking a uniform (fair) distribution has less spread than a biased one centred in the middle.", "Equal probabilities put more weight at the extremes, so the standard deviation is larger.", "jun2024 P1 Q11(b) examiners' report: misconception 'equal probabilities imply less spread'.")
 ],
 "reasoning_checks": [
  Q("P(X = x) = c/x for x = 1, 2, 3. Explain why c must be 6/11, and why c = 1 is impossible.", "c(1 + 1/2 + 1/3) = 1 gives c × 11/6 = 1, c = 6/11. With c = 1 the probabilities would sum to 11/6 > 1, breaking the rule that the 'X = x' events (mutually exclusive and exhaustive) have total probability 1."),
  Q("For a discrete uniform distribution on n values, show that P(X₁ > X₂) → ½ as n grows, and explain why.", "P(X₁ > X₂) = (1 − 1/n)/2 → ½. Ties become rare (probability 1/n), and the two remaining cases are equally likely by symmetry."),
  Q("A distribution has P(X = 1) = 0.5 + q and P(X = 2) = 0.5 − q. For which q is it a valid distribution, and for which q is P(X₁ = X₂) smallest?", "Valid for −0.5 ≤ q ≤ 0.5 (both between 0 and 1; they already sum to 1). P(X₁ = X₂) = (0.5 + q)² + (0.5 − q)² = 0.5 + 2q², smallest at q = 0, the uniform case: equal probabilities make a tie least likely."),
  Q("Without listing any pairs, explain why P(sum of two fair-die scores is 7) is the largest of all the possible totals.", "Every first score 1–6 has exactly one partner that makes 7 (7 − x is always between 1 and 6), so 6 of the 36 equally likely pairs give 7. Any other total has some first scores with no valid partner (e.g. total 8 needs first score ≥ 2), so fewer than 6 pairs.")
 ],
 "practice": [
  P("P(X = x) = 0.05x(x + 1) for x = 1, 2, 3. (a) Show that this is a valid probability distribution. (b) Find P(X ≥ 2).", 3, "(a) 0.1 + 0.3 + 0.6 = 1, each between 0 and 1 (b) 0.9",
    ["x = 1: 0.05 × 2 = 0.1; x = 2: 0.05 × 6 = 0.3; x = 3: 0.05 × 12 = 0.6.", "Sum = 1 and all in [0, 1], so valid.", "P(X ≥ 2) = 0.3 + 0.6 = 0.9."], "graded"),
  P("X has distribution P(X = 1) = 0.5, P(X = 2) = 0.3, P(X = 3) = 0.2. Two values are chosen at random. Find the probability that the second is greater than the first, (a) by listing cases, (b) by symmetry.", 4, "0.31",
    ["(a) (1,2): 0.5 × 0.3 = 0.15; (1,3): 0.5 × 0.2 = 0.10; (2,3): 0.3 × 0.2 = 0.06. Total 0.31.", "(b) P(equal) = 0.25 + 0.09 + 0.04 = 0.38; (1 − 0.38)/2 = 0.31."], "graded"),
  P("X takes values 0, 1, 2, 3 with probabilities 1/10, 3/10, p, 2p. (a) Find p. (b) Two values of X are chosen at random. Determine the probability that their product is greater than their sum.", 5, "(a) p = 1/5 (b) 8/25",
    ["1/10 + 3/10 + 3p = 1 ⇒ 3p = 3/5 ⇒ p = 1/5. So P(2) = 1/5, P(3) = 2/5.", "Product > sum: check pairs. (2,3): 6 > 5 ✓; (3,2) ✓; (3,3): 9 > 6 ✓; (2,2): 4 = 4 ✗; any pair containing 0 or 1 fails (0 × b = 0 ≤ 0 + b; 1 × b = b < 1 + b).", "P = 2 × (1/5)(2/5) + (2/5)(2/5) = 4/25 + 4/25 = 8/25 (= 0.32)."], "exam"),
  P("A six-sided spinner has sides 1, 1, 2, 2, 2, 3, each equally likely to land. The spinner is spun twice and X is the sum of the two scores. (a) Show that P(X = 5) = 1/6. (b) Find the full distribution of X. (c) The spinner is spun four times. Find the probability that the sum of the first two scores is exactly double the sum of the last two.", 6, "(a) 1/6 (b) x = 2, 3, 4, 5, 6 with P = 1/9, 1/3, 13/36, 1/6, 1/36 (c) 4/81",
    ["Single spin: P(1) = 2/6 = 1/3, P(2) = 3/6 = 1/2, P(3) = 1/6.", "(a) X = 5 from (2,3) and (3,2): 2 × 1/2 × 1/6 = 1/6.", "(b) X = 2: (1/3)² = 1/9; X = 3: 2 × 1/3 × 1/2 = 1/3; X = 4: (1,3), (3,1), (2,2): 2 × 1/18 + 1/4 = 13/36; X = 6: 1/36. Sum 4/36 + 12/36 + 13/36 + 6/36 + 1/36 = 1.", "(c) Sums range from 2 to 6, so the only possibilities are (first two sum 4, last two sum 2) and (first two sum 6, last two sum 3).", "P = 13/36 × 1/9 + 1/36 × 1/3 = 13/324 + 3/324 = 16/324 = 4/81 (≈ 0.0494)."], "exam"),
  P("X has probability distribution P(X = x) = (5 − x)/10 for x = 1, 2, 3, 4. Three values of X are chosen at random. Find the probability that the third value is greater than or equal to the sum of the first two.", 5, "193/1000 = 0.193",
    ["Table: P(1) = 4/10, P(2) = 3/10, P(3) = 2/10, P(4) = 1/10.", "First two sum 2 (1,1), probability 16/100: third ≥ 2 has probability 6/10 ⇒ 96/1000.", "First two sum 3 ((1,2) or (2,1)), probability 24/100: third ≥ 3 has probability 3/10 ⇒ 72/1000.", "First two sum 4 ((1,3), (3,1), (2,2)), probability 8/100 + 8/100 + 9/100 = 25/100: third = 4 has probability 1/10 ⇒ 25/1000.", "First two sum ≥ 5: impossible for the third to reach it. Total = (96 + 72 + 25)/1000 = 193/1000."], "exam")
 ],
 "real_questions": [R(1, "jun2018", "10(i)"), R(1, "jun2018", "10(ii)"), R(1, "nov2020", "11(a)"), R(1, "nov2020", "11(b)"), R(1, "nov2021", "13(a)"), R(1, "nov2021", "13(b)"), R(1, "specimen", "9"), R(1, "jun2022", "11(a)(i)"), R(1, "jun2022", "11(a)(ii)"), R(1, "jun2022", "11(b)"), R(1, "jun2025", "11"), R(1, "jun2026", "9(a)"), R(1, "jun2026", "9(b)"), R(1, "jun2026", "9(c)"), R(1, "jun2024", "11(b)")]
}
