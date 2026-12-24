from common import *
import sympy as sp
from statistics import pstdev

Q = []
E = 'explain-interpret'
EXW = "Explain/interpret/model-evaluate parts are the worst-answered type: ER p1-jun2023 overview, 'written answers… recited generic facts instead of addressing the specific question'; 'Explain questions need an explanation specific to the question, often in context'. "

# fair vs biased die sd (verify the qualitative answer)
fair = [1, 2, 3, 4, 5, 6]
biased_probs = {1: .1, 2: .1, 3: .3, 4: .3, 5: .1, 6: .1}
mu = sum(k * p for k, p in biased_probs.items())
sd_b = (sum(k * k * p for k, p in biased_probs.items()) - mu ** 2) ** .5
assert sd_b < pstdev(fair)
x = sp.symbols('x', real=True)
assert sp.solve(3 * (x - 2) ** 2 + 0, x) == [2]

Q.append(q('mechanics-model-assumptions', 'graded', 1, 'P2',
  "A ball is thrown vertically upwards. It is modelled as a particle moving freely under gravity, and the model predicts that it rises 11.0 m.",
  [part('(a)', "State what is meant by modelling the ball as a particle.", "Its size is ignored: all its mass is treated as being at a single point (so no rotation and no air resistance effects from its shape).", [
      ('B1', "Dimensions ignored / mass concentrated at a point", "", "The ball's size is ignored: its mass is treated as concentrated at one point")]),
   part('(b)', "State, with a reason, whether the real ball would rise more or less than 11.0 m.", "Less: air resistance acts downwards while it rises, so its deceleration is greater than g.", [
      ('E1', "Less, because air resistance (ignored in the model) opposes the upward motion, increasing the deceleration", "Must give the direction of the effect and why", "Less than 11.0 m. While the ball rises, air resistance acts downwards as well as its weight, so it decelerates faster than 9.8 m s⁻² and stops sooner")])],
  EXW + "Template mechanics-model-assumptions: 5 real parts.", E))

Q.append(q('mechanics-model-assumptions', 'exam', 2, 'P2',
  "Two particles are connected by a light inextensible string passing over a smooth pulley, and the system is released from rest.",
  [part('(a)', "State how the tensions in the two parts of the string would differ if the pulley were not smooth.", "The tensions on each side would no longer be equal.", [
      ('E1', "Tensions on the two sides would be different", "Not just 'tension increases/decreases'", "With a rough pulley, friction at the pulley means the tension is not the same on both sides of the pulley")]),
   part('(b)', "State how the accelerations of the two particles would be affected if the string were extensible.", "The magnitudes of the accelerations would not necessarily be equal.", [
      ('E1', "The two particles would not have equal magnitudes of acceleration", "Must refer to magnitude/equality", "An inextensible string forces both particles to move the same distance, so their accelerations have equal magnitude. If the string can stretch, their accelerations need not be equal in magnitude")])],
  EXW + "ER p2-jun2024 10(d): 'hardly any candidates referred to the magnitude of the acceleration'; ER p2-jun2025 11(c): 'the idea that tension is not constant was needed, but most just said it increased or decreased'.", E))

Q.append(q('binomial-model-validity', 'exam', 2, 'P1',
  "A box contains 40 sweets, of which 10 are lemon. Kim takes 12 sweets from the box at random, without replacement, and X is the number of lemon sweets she takes.",
  [part('(a)', "Explain why the distribution B(12, 0.25) is not a valid model for X.", "Without replacement, the probability that the next sweet is lemon changes after each sweet is taken, so p is not constant.", [
      ('E1', "Without replacement, the probability of a lemon changes after each sweet (p not constant), in context", "Not just 'not independent' without context", "After each sweet is removed the box changes: e.g. if the first sweet is lemon the probability the second is lemon becomes 9/39, not 10/40. So the probability of 'lemon' is not constant")]),
   part('(b)', "Explain why B(12, 0.25) would be a reasonable model if the box contained 4000 sweets of which 1000 were lemon.", "Removing 12 of 4000 barely changes the proportion of lemon sweets, so p stays approximately 0.25.", [
      ('E1', "With a large population, removing 12 sweets changes the probability only slightly", "", "Taking 12 sweets from 4000 hardly changes the proportion (e.g. 999/3999 ≈ 0.2498), so p is approximately constant at 0.25")])],
  EXW + "ER p1-jun2023 11(c)(ii) ('poor'): 'credit required explaining in context that without replacement the probability of success is not constant'.", E))

Q.append(q('binomial-model-validity', 'graded', 1, 'P1',
  "X is the number of days in a particular week in November on which it rains in Bristol. A student suggests X ~ B(7, 0.4).",
  [part('(a)', "State, in context, one condition required for this binomial model to be valid.", "Whether it rains on one day is independent of whether it rains on any other day (or: the probability of rain is the same each day).", [
      ('B1', "Condition in context, e.g. rain on different days is independent", "Context required (days, rain); generic 'trials independent' scores B0", "Whether it rains on a given day must be independent of whether it rains on the other days of the week")]),
   part('(b)', "Comment on whether this condition is likely to hold.", "Unlikely: weather systems last several days, so rain on one day makes rain the next day more likely.", [
      ('E1', "Unlikely, because weather on consecutive days is linked", "", "Unlikely to hold: wet weather often lasts several days, so rain on Monday makes rain on Tuesday more likely")])],
  EXW + "ER p1-jun2018 11(i) ('poor'): 'quoted generic binomial conditions or gave correct conditions without context'.", E))

Q.append(q('scatter-correlation', 'exam', 2, 'P1',
  "For 30 days in summer, a pharmacy records the number of bottles of sun cream sold and the number of ice creams sold by a shop next door. The scatter diagram shows strong positive correlation.",
  [part('(a)', "A newspaper says 'buying sun cream makes people buy ice cream'. Suggest a reason why the points follow this pattern even though one does not cause the other.", "A third factor, hot sunny weather, increases both sales.", [
      ('E1', "Third variable affecting both: temperature/sunshine", "A causal story linking the two directly, or 'sample too small', scores E0", "On hot, sunny days people buy more sun cream AND more ice cream. The weather affects both variables, which produces the correlation")]),
   part('(b)', "On one day sun cream sales were fairly high but ice cream sales were fairly low, although neither number was unusual on its own. Explain whether this point should be described as an outlier.", "It may be an outlier from the overall pattern (bivariate), even if neither value is unusual on its own.", [
      ('E1', "A point can be away from the pattern of the scatter diagram even if each value is within the usual range of its own variable", "Must distinguish separate variables from the bivariate pattern", "Each value is within the usual range for its own item, so neither is unusual alone. But the pattern is that high sun cream sales go with HIGH ice cream sales. This point does not fit that pattern, so it is an outlier relative to the relationship")])],
  EXW + "ER p1-jun2025 9(b) and 9(e) ('poor'): third-factor reasoning missed; 'missing the distinction between outliers in each variable separately and an outlier from the bivariate pattern'.", E))

Q.append(q('histogram', 'exam', 2, 'P1',
  "A teacher records the times taken by 80 students to complete a puzzle in a grouped frequency table, and calculates the mean and standard deviation from the table. She also records each student's usual method of travel to school.",
  [part('(a)', "Explain why the mean and standard deviation she calculates are only estimates.", "The actual times within each class are unknown; the calculation assumes each time equals the class midpoint (values spread evenly).", [
      ('E1', "Individual values unknown; assumed to be at the midpoints / evenly spread within each class", "'Midpoints were used' alone is not enough: must say why that matters", "The table does not give the exact times. The calculation treats every time in a class as the class midpoint, which is only true on average if the times are spread evenly within each class")]),
   part('(b)', "Explain why a histogram cannot be drawn for the method of travel data.", "Method of travel is categorical (not numerical), so there are no class widths/continuous scale.", [
      ('E1', "Data are categorical / qualitative, not numerical", "", "A histogram needs numerical data on a continuous scale with class widths. Method of travel is categorical, so a bar chart should be used")])],
  EXW + "ER p1-jun2023 10(b)(ii) ('poor'): 'generic statements such as midpoints were used earned nothing'; ER p1-jun2019 8(b) ('poor'): 'very few stated that the data is non-numerical'.", E))

Q.append(q('summary-statistics', 'exam', 2, 'P1',
  "The numbers of minutes late of 9 trains are: 2, 3, 3, 4, 5, 5, 6, 7, 95.",
  [part('(a)', "Give a reason, specific to these data, why the median is a better average than the mean.", "The value 95 is an extreme value (outlier) which raises the mean (14.4) far above the typical delay, but does not affect the median (5).", [
      ('E1', "Identifies 95 as an outlier that distorts the mean but not the median", "Rote 'the median is not affected by outliers' without naming the 95 is E0", "The value 95 is far from the others. It pulls the mean up to 130/9 = 14.4 minutes, larger than 8 of the 9 values, whereas the median is 5, which is typical")]),
   part('(b)', "A second dice is biased so that it lands on 3 or 4 more often than a fair dice. Without calculation, state whether its standard deviation is larger or smaller than that of a fair dice, and explain why.", "Smaller: more of the outcomes are close to the mean of 3.5.", [
      ('E1', "Smaller, because more probability is near the mean 3.5 (less spread)", "", "Smaller. Both have mean 3.5 (by symmetry), but the biased dice gives values near 3.5 more often and the extreme values 1 and 6 less often, so the spread is less")])],
  EXW + "ER p1-jun2019 9(c) ('poor'): 'rote statements about outliers without identifying the actual outlier'; ER p1-jun2024 11(b) ('poor'): dice standard deviation.", E))

Q.append(q('exponential-model-context', 'exam', 2, 'P1',
  "The temperature T °C of a cup of tea t minutes after it is made is modelled by T = 20 + 75e^(−0.04t).",
  [part('(a)', "State the initial temperature of the tea.", "95 °C", [
      ('B1', "95 °C", "", "At t = 0, e⁰ = 1, so T = 20 + 75 = 95 °C")]),
   part('(b)', "Explain the meaning of the 20 in the model.", "The temperature of the room: as t → ∞, e^(−0.04t) → 0 so T → 20.", [
      ('E1', "Long-term temperature, i.e. room temperature, with reason e^(−0.04t) → 0", "", "As t increases, e^(−0.04t) → 0, so T → 20. The tea cools towards 20 °C, the temperature of the room")]),
   part('(c)', "The cup is moved to a room at 25 °C. State how the model should be changed, and explain your choice.", "Replace 20 by 25 (and 75 by 70 if the tea still starts at 95 °C).", [
      ('E1', "Replace 20 by 25 and adjust 75 to 70 to keep T(0) = 95", "Both changes for E1", "The tea will now cool towards 25 °C, so replace 20 by 25. To keep the initial temperature 95 °C, the 75 must become 70: T = 25 + 70e^(−0.04t)")])],
  EXW + "Template exponential-model-context: 13 real parts with interpret/refine variations.", E))

Q.append(q('complete-the-square', 'exam', 2, 'P2',
  "The equation 3(x − 2)² + r = 0 is given, where r is a constant.",
  [part('(a)', "Explain how the value of r determines the number of real roots of the equation.", "r < 0: two roots; r = 0: one (repeated) root x = 2; r > 0: no real roots. Because (x − 2)² ≥ 0.", [
      ('E1', "Rearranged: (x − 2)² = −r/3 and (x − 2)² ≥ 0", "", "Rearrange: (x − 2)² = −r/3. A real square is never negative"),
      ('E1', "r > 0: −r/3 < 0, no real roots; r = 0: one root x = 2", "", "If r > 0 then −r/3 < 0, impossible: no real roots. If r = 0, (x − 2)² = 0: one repeated root x = 2"),
      ('E1', "r < 0: two distinct real roots x = 2 ± √(−r/3)", "", "If r < 0, −r/3 > 0, so x − 2 = ±√(−r/3): two distinct real roots")])],
  EXW + "ER p2-jun2018 4(iii) ('poor'): 'many could not start the argument, and discriminant attempts were rarely accurate'.", E))

Q.append(q('logic-connectives', 'graded', 1, 'P2',
  "In each part, choose one of the symbols ⇒, ⇐ or ⇔ to put in place of the box, and give a reason.",
  [part('(a)', "x² = 9   □   x = 3", "⇐", [
      ('B1', "⇐ with reason (x = −3 also gives x² = 9)", "", "If x = 3 then x² = 9, but x² = 9 does not imply x = 3 (x could be −3). So x² = 9 ⇐ x = 3")]),
   part('(b)', "n is a multiple of 6   □   n is even (n an integer)", "⇒", [
      ('B1', "⇒ with reason (4 is even but not a multiple of 6)", "", "Every multiple of 6 is 2 × 3k, so even; but 4 is even and not a multiple of 6. So ⇒")]),
   part('(c)', "eˣ > 1   □   x > 0 (x real)", "⇔", [
      ('B1', "⇔ with reason (eˣ is increasing and e⁰ = 1)", "", "eˣ is an increasing function with e⁰ = 1, so eˣ > 1 exactly when x > 0. Both directions hold: ⇔")])],
  EXW + "ER p2-jun2018 3(ii),(iii): 'the commonest error was selecting a one-way implication where equivalence was correct'; template trap 'not checking the converse'. 0 old-spec items.", E))

_d = [2, 3, 3, 4, 5, 5, 6, 7, 95]
assert sum(_d) == 130 and sf(130 / 9) == '14.4' and sorted(_d)[4] == 5 and sum(v < 130 / 9 for v in _d) == 8
