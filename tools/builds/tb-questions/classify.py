"""Rule-based tagging with the docs/schema-analysis.md type/move/difficulty lists.
classify(cmd, full, chapter, section, source, has_parts, n_parts_before) -> (type, moves, difficulty, dr)
cmd  = the text that carries the command (the part's own wording)
full = cmd plus stem/context (for topic and context words)."""
import re

TYPES = ['calculate', 'solve', 'find-expression', 'find-equation', 'show-that', 'prove', 'sketch', 'hypothesis-test',
         'data-read', 'interpret', 'model-evaluate', 'explain', 'state', 'other']
MOVES = ['algebra', 'substitute', 'complete-square', 'discriminant', 'factor-theorem', 'hence-use', 'chain', 'choose-method',
         'model-translate', 'interpret-context', 'sketch-reason', 'differentiate', 'integrate', 'trig-identity', 'trig-rule', 'logs',
         'linearise', 'binomial-expansion', 'vectors', 'proof-structure', 'probability', 'calculator-dist', 'inference',
         'stats-measure', 'sampling', 'suvat', 'newton2', 'forces-resolve', 'kin-graph', 'units', 'accuracy', 'verify']


def has(rx, s):
    return re.search(rx, s, re.I) is not None


def ctype(cmd, full, ch, sec):
    c = cmd.strip()
    lo = c.lower()
    if has(r'\b(prove|disprove|counter[- ]?example)\b', c) or has(r'show that .{0,80}\bfor all\b', c) or \
            (has(r'^\s*show that', c) and has(r'\b(even|odd|integer|divisible|multiple of|always|never)\b', c) and ch == 1):
        return 'prove'
    if has(r'\b(test|carry out a (hypothesis )?test|critical region|rejection region)\b', c) and (ch == 18 or has(r'signific', full)):
        return 'hypothesis-test'
    if has(r'\b(show that|verify|show clearly|deduce that|confirm that)\b', c):
        return 'show-that'
    if has(r'^\W*(sketch|draw|illustrate|shade|on the (same )?(axes|diagram)|on a graph|add the graph|label|mark)\b', c) or \
            has(r'\b(sketch|draw) (the|a|an|on|their|both|graphs?|curves?|diagram)', c) or has(r'\bshade\b|leave .{0,20}unshaded|identify the region', c):
        return 'sketch'
    if has(r'\b(assumption|modelling|model is|the model|limitation|refine|realistic|suitab|valid|appropriate)\b', c) and \
            has(r'\b(explain|why|comment|state|suggest|give|criticis|evaluate|discuss|how would|what|is it|reason|describe)\b', c) and \
            not has(r'^\W*(find|calculate|use the model to (find|estimate|predict|calculate))', c):
        return 'model-evaluate'
    if has(r'\b(interpret|what does .{0,60}(represent|mean|tell)|meaning of|significance of|in (the )?context)\b', c) or \
            has(r'describe the (correlation|relationship|association|shape|distribution|motion)|what can you say|compare the', c):
        return 'interpret'
    if has(r'^\W*(explain|why|give a reason|comment|suggest|justify|criticise|how would your answer|is .{0,40} correct|'
           r'identify (the )?(error|mistake)|which .{0,30}(better|more|best)|do you agree|decide whether)', c) or has(r'\bexplain\b|\bgive a reason\b|\bwhy\b', c):
        return 'explain'
    if has(r'^\W*(state|write down|name|identify|list|describe|give the name|what (is|are) the (name|conditions?)|which of the|classify|is .{0,30} a (polynomial|function))', c):
        return 'state'
    if has(r'\bequations? of (the|a|an) (straight )?(line|tangent|normal|circle)|equations of the following: tangent|\bequation of (the|a|an) (straight )?(line|tangent|normal|circle|perpendicular bisector|chord|diameter)|'
           r'equation of the (tangent|normal|line|circle)|find the equation of [a-z ]{0,20}(line|tangent|normal|circle)|'
           r'(tangent|normal) to the curve .{0,80}(find|determine) (its|the) equation', c):
        return 'find-equation'
    if has(r'\b(solve|solutions?|roots?|values? of .{0,25} for which|set of values|range of values|for what values|'
           r'possible values|intersection|intersect|meets?|coordinates of the point)', c) and not has(r'\bhow many\b|number of (solutions|roots)', c):
        if has(r'coordinates|intersect|meets?', c) and not has(r'\bsolve\b', c):
            return 'solve' if ch in (3, 4, 5, 6, 10) else 'calculate'
        return 'solve'
    if has(r'\b(expand|simplify|factori[sz]e|differentiate|integrate|find .{0,10}(d ?y|f ?′|f\'|derivative|integral|expression|'
           r'formula|the first (two|three|four|\d) terms|expansion|equation of the curve|in terms of))|express|in the form|write .{0,40} as (a|an|single)|'
           r'rationali[sz]e|complete the square|first principles|indefinite|equation for|expression for|find an equation|polynomial division|quotient|'
           r'divide|rewrite|combine', c):
        if has(r'\bcoefficient\b|\bvalue of\b|\bconstant term\b', c) and not has(r'in terms of|expression', c):
            return 'calculate'
        if has(r'^\W*(integrate|find) .{0,40}(definite|area|between)', c):
            return 'calculate'
        return 'find-expression'
    if has(r'\b(table|data set|large data|from the (graph|diagram|chart|histogram|box)|read off|use the (diagram|graph|chart))\b', c) and \
            has(r'\b(find|state|write down|how many|estimate|read|what)', c) and ch == 16:
        return 'data-read'
    return 'calculate'


def cmoves(t, cmd, full, ch, sec, source):
    m = []
    lo = full.lower()
    sec = (sec or '').lower()

    def add(x):
        if x not in m:
            m.append(x)
    # topic moves by chapter
    if ch == 1 and t == 'prove':
        add('proof-structure')
    if t == 'prove':
        add('proof-structure')
    if ch == 3 and ('completing' in sec or has(r'complet(e|ing) the square|turning point|vertex|minimum point|maximum point|'
                                            r'in the form .{0,6}\(', full)):
        add('complete-square')
    if has(r'complet(e|ing) the square', full):
        add('complete-square')
    if has(r'discriminant|real roots|real solutions|repeated root|distinct roots|equal roots|no (real )?(roots|solutions)|'
           r'tangent to the (curve|circle)|does not (meet|intersect)|touches', full) and ch in (3, 4, 5, 6, 10, 13, 14):
        add('discriminant')
    if ch == 4 and ('factor' in sec or 'division' in sec) or has(r'factor theorem|remainder|is a factor|factors? of|polynomial division|divid', full) and ch in (4, 5):
        add('factor-theorem')
    if ch in (5,) or has(r'\bhow many (solutions|roots|points|times)|number of (solutions|roots|points of intersection)|graphically|'
                         r'use (your|the) (sketch|graph|diagram)', full):
        add('sketch-reason')
    if t == 'sketch' and ch not in (5,):
        add('sketch-reason')
    if ch in (13, 14) or (ch == 19 and has(r'differentiat|accelerat.{0,40}(when|at time|after)|d ?v|d ?s', full) and has(r'\bt\b|time', full) and 'graph' not in lo) or \
            has(r'differentiat|stationary|gradient of the (curve|tangent)|tangent to the curve|normal to the curve|first principles|derivative|maximum|minimum|'
                r'increasing|decreasing|rate of change', full) and ch in (13, 14, 15):
        add('differentiate')
    if ch == 15 or has(r'integrat|area (under|between|bounded|of the (shaded )?region)|displacement .{0,40}(from|between) .{0,20}t ?=', full) and ch not in (16, 17, 18):
        add('integrate')
    if ch == 10 and t != 'sketch' or has(r'\b(sin|cos|tan)\b.{0,40}(identity|for 0|interval|°|solve)', full) and ch in (10, 13, 14):
        add('trig-identity')
    if ch == 11 or has(r'sine rule|cosine rule|area of (the )?triangle .{0,30}(angle|sin)|bearing', full) and ch not in (12, 19, 20, 21, 22):
        add('trig-rule')
    if ch == 7 or has(r'\blog|\bln\b|logarithm', full) and ch not in (16, 17, 18):
        add('logs')
    if ch == 8:
        add('logs' if has(r'\bln|\blog|exponential|e\b', full) else 'algebra')
        if 'fitting' in sec or has(r'straight line|linear|log y|ln y|log-log|plotted|gradient and intercept', full):
            add('linearise')
    if ch == 9 or has(r'binomial expansion|expansion of|ascending powers', full) and ch not in (1, 16, 17, 18):
        add('binomial-expansion')
    if ch == 12 or has(r'\bvector|position vector|\bi\b.{0,5}\bj\b|column vector|magnitude and direction', full) and ch in (12, 19, 20, 21, 22):
        add('vectors')
    if ch == 17 or has(r'probabilit|\bP\(', full) and ch in (16, 17, 18):
        add('probability')
    if ch in (17, 18) and has(r'binomial|B\(|at least|at most|no more than|fewer than|more than', full) and t in ('calculate', 'hypothesis-test', 'solve'):
        add('calculator-dist')
    if ch == 18 and (t == 'hypothesis-test' or has(r'hypothes|significan|critical|p-value|reject', full)):
        add('inference')
        if t == 'hypothesis-test':
            add('calculator-dist')
    if ch == 16 and not has(r'sampl', cmd) or has(r'\bmean\b|standard deviation|median|quartile|outlier|interquartile|variance|correlation', full) and ch == 16:
        add('stats-measure')
    if has(r'\bsampl|population|census|questionnaire', cmd) and ch in (16, 17, 18):
        add('sampling')
    if ch == 20 or has(r'constant acceleration|uniform(ly)? accelerat|decelerat|free(ly)? (fall|under gravity)|projected vertically|thrown (vertically )?(up|down)', full) and ch in (19, 20, 21, 22):
        add('suvat')
    if ch in (21, 22) and has(r'mass|accelerat|tension|thrust|friction|resistance|driving force|pulley|tow|lift', full) and not ('equilibrium' in sec and not has(r'accelerat', full)):
        add('newton2')
    if ch in (21, 22) and has(r'resolv|equilibrium|component|resultant|perpendicular forces|at an angle|bearing', full):
        add('forces-resolve')
    if ch in (19, 20) and has(r'(velocity|speed|displacement|distance)[–-] ?time graph|travel graph|v–t|s–t', full):
        add('kin-graph')
    if ch == 19 and ('unit' in sec or has(r'km ?/ ?h|kilometres per hour|convert|units?\b', full)) and has(r'convert|km|units|hour|minute|cm|grams|kg', full):
        add('units')
    # generic moves
    if has(r'\bhence\b|using (your|the) (answer|result)s? (to|from|in) |use your answer|from part|in part \(?[a-d]|using part', cmd):
        add('hence-use')
    if has(r'\bverify\b|\bcheck\b', cmd):
        add('verify')
    if has(r'exact|surd|s\.f\.|significant figure|decimal place|nearest|to 1 d\.p|to 2 d\.p|in the form a ?\+ ?b', cmd):
        add('accuracy')
    if t == 'interpret' or has(r'in (the )?context|what does .{0,60}(represent|mean)|interpret', cmd):
        add('interpret-context')
    worded = has(r'\b(model|£|\$|km|cost|price|population|bacteria|temperature|company|car|ball|stone|ladder|garden|fence|box|tank|water|'
                  r'profit|years?|days?|hours?|minutes|people|students|patients|cycle|journey|runner|train|lorry|boat|particle|sales|investment|'
                  r'lawn|cars?|height of|volume|metal|sheet|field|athlete|plant|tree|fuel|petrol|salary|bank|interest|rope|crate|lift|van)\b', full)
    if worded and t in ('calculate', 'solve', 'find-expression', 'show-that') and ch not in (16, 17, 18):
        if ch in (19, 20, 21, 22):
            if len(cmd) > 140 and not has(r'\bparticle\b', cmd):
                add('model-translate')
        elif ch in (8, 14) or has(r'\bmodel|\bform(s|ing)? (an|the) equation|in terms of|write down an expression|let x', full) or source != 'exercise':
            add('model-translate')
    if t in ('solve', 'find-expression', 'show-that', 'find-equation', 'prove') and ch <= 15:
        add('algebra')
    if has(r'\bwhen (x|t|it|the)\b|at the point|given that .{0,30}=|value of .{0,30}when|substitut', full) and t in ('calculate', 'find-equation', 'show-that', 'solve', 'find-expression'):
        add('substitute')
    if ch == 6 or (t == 'find-equation'):
        if t in ('calculate', 'find-equation', 'solve'):
            add('algebra')
    if t in ('state', 'explain') and not m:
        pass
    return m


def cdiff(t, moves, cmd, full, source, has_parts, drill, qpos, qn):
    """1/2/3 per schema rules, approximated from structure and wording."""
    L = len(cmd)
    topical = [x for x in moves if x not in ('accuracy', 'hence-use', 'substitute', 'interpret-context', 'verify', 'algebra')]
    worded = 'model-translate' in moves
    if drill:
        return 1
    if t == 'prove':
        return 3
    if t == 'state':
        return 1
    if t in ('explain', 'interpret', 'model-evaluate', 'data-read'):
        return 2 if L > 140 or has(r'\bwhy\b.{0,80}\b(not|wrong|incorrect)|error|mistake|criticis|evaluate', cmd) else 1
    if t == 'sketch':
        return 2 if (L > 100 or len(topical) >= 2 or has(r'label|intercept|asymptote|coordinates|stationary', cmd)) else 1
    score = 0.0
    score += 0.5 * max(0, len(topical) - 1)
    if worded:
        score += 1
    if t in ('show-that', 'hypothesis-test'):
        score += 1
    if has(r'\bhence\b', cmd):
        score += 0.5
    if L > 220:
        score += 1.5
    elif L > 130:
        score += 1
    elif L > 70:
        score += 0.5
    if 'discriminant' in moves or 'complete-square' in moves or 'factor-theorem' in moves:
        score += 0.5
    if has(r'set of values|range of values|least|greatest|smallest|largest|optimi|closest|possible values|how many', cmd):
        score += 0.5
    if source in ('mixed-practice', 'review', 'practice-paper') and not has_parts and L > 150:
        score += 1  # unstructured single-part problem
    if source == 'exercise' and qpos is not None:
        score += 2.0 * qpos - 0.5  # book orders exercises from routine to problem solving
    if source == 'worked-example':
        score -= 0.3
    if has(r'^\W*(find|calculate|work out|evaluate|write|simplify|expand|differentiate|integrate|solve|convert)\b', cmd) and L < 60:
        score -= 0.5
    if score >= 2.5:
        return 3
    if score >= 0.75:
        return 2
    return 1


def finalize_moves(t, moves, d, cmd, full, source, has_parts):
    if d >= 2 and t in ('calculate', 'solve', 'find-expression', 'find-equation', 'hypothesis-test') and 'chain' not in moves and \
            (len([x for x in moves if x not in ('accuracy', 'interpret-context')]) >= 2 or len(cmd) > 120):
        moves.append('chain')
    if d == 3 and source != 'exercise' and not has_parts and 'hence-use' not in moves and t not in ('show-that', 'state', 'explain', 'prove') \
            and 'choose-method' not in moves:
        moves.append('choose-method')
    if not moves:
        moves.append({'calculate': 'substitute', 'solve': 'algebra', 'find-expression': 'algebra', 'find-equation': 'algebra',
                      'show-that': 'algebra', 'sketch': 'sketch-reason', 'interpret': 'interpret-context',
                      'model-evaluate': 'interpret-context', 'explain': 'interpret-context', 'state': 'interpret-context',
                      'hypothesis-test': 'inference', 'data-read': 'stats-measure', 'prove': 'proof-structure'}.get(t, 'algebra'))
    # order: topic moves first already; cap at 5
    return moves[:5]


TOPIC = [(22, r'\b(pulley|connected by a (light )?string|tow bar|towing|coupling|lift|peg|in contact)\b'), (21, r'\bmass\b.{0,120}\b(force|tension|accelerat)|\bforces?\b.{0,40}(newtons|\bN\b|equilibrium)|resultant|weight'),
         (20, r'constant acceleration|uniform(ly)? accelerat|decelerat|projected vertically|thrown|dropped|free fall|under gravity'),
         (19, r'velocity|displacement|particle moves|travel graph|km ?/ ?h|speed'),
         (18, r'hypothes|significance|critical region|test, at'), (17, r'probabilit|binomial distribution|B\(|at random|dice|coin|independent'),
         (16, r'sampl|mean|standard deviation|median|quartile|outlier|histogram|correlation|scatter|box plot|data|survey'),
         (15, r'integrat|area of the region|area (under|between|bounded)|∫'), (14, r'stationary|maximum|minimum|tangent|normal|optimi|increasing|decreasing'),
         (13, r'differentiat|gradient of the curve|first principles|derivative|d ?y ?/ ?d ?x'), (12, r'vector|position vector|parallelogram'),
         (11, r'triangle|sine rule|cosine rule|angle [A-Z]{3}|bearing'), (10, r'\b(sin|cos|tan)\b|identity|°'),
         (9, r'expansion|coefficient|binomial'), (8, r'exponential|model.{0,40}(grow|decay)|population|half-life|\be\b'), (7, r'\blog|\bln\b'),
         (6, r'circle|straight line|perpendicular|midpoint|gradient|coordinates'), (4, r'factor|polynomial|cubic|remainder'),
         (5, r'sketch|graph|transformation|translation|stretch|inequalit|region'), (3, r'quadratic|real roots|discriminant|complete the square|turning point'),
         (1, r'prove|disprove|counter|integer|even|odd|prime'), (2, r'surd|indices|exact value|rationalise')]


def guess_chapter(text):
    for ch, rx in TOPIC:
        if re.search(r'\b(?:' + rx + r')', text, re.I):
            return ch
    return 2
