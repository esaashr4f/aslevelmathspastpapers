import re
from defs import D
# (tid, step_index) -> extra alternation ; priorities ; inserted steps
EXTRA = {
 ("integrate-powers",3): r"\+ ?c",
 ("stationary-points-nature",2): r"substitute",
 ("optimisation-context",2): r"dv/dx",
 ("tangent-normal-curve",0): r"y' =",
 ("curve-from-gradient",4): r"x = ",
 ("curve-from-gradient",2): r"uses y'",
 ("area-under-curve",1): r"12√x",
 ("integral-condition-find-unknown",2): r"a\^\{4/3\}",
 ("cubic-factor-theorem",0): r"result seen",
 ("polynomial-in-disguise",0): r"form quadratic|quadratic factor|expansions",
 ("line-meets-curve-discriminant",4): r"reject",
 ("quadratic-inequality",0): r"\(x-2\)\(x\+3\)",
 ("quadratic-inequality",1): r"interval clearly",
 ("graphical-solution-roots",0): r"m = -1",
 ("graph-transformations",0): r"−1/\(x|substitutes|\(x - 3\)\^2",
 ("circle-centre-radius",1): r"\(x − 3\)²",
 ("circle-tangent-geometry",1): r"y = -2x",
 ("circle-tangent-geometry",2): r"three-term|diagram",
 ("circle-tangent-geometry",4): r"area =|double|sin α",
 ("coord-geometry-lines",0): r"pq\^2",
 ("triangle-trig-rules",1): r"angle abc = 90|cos 60|equation in one variable",
 ("triangle-trig-rules",2): r"sin c =|= 2/3|sin α = 1/3",
 ("trig-identity-quadratic",4): r"sin x = |interval",
 ("trig-multiple-angle",2): r"one correct value",
 ("exponential-model-context",2): r"equate to ±15",
 ("exponential-model-context",3): r"k = 1/5",
 ("exponential-model-context",0): r"1\.015",
 ("log-linearise-model",0): r"log p = log k",
 ("indices-surds",2): r"a\^\(3/2\)|denominator simplified|replace √45",
 ("binomial-expansion",1): r"correct values|sum 1\.008",
 ("binomial-expansion",2): r"64a|form 3-term",
 ("vectors-coordinates",0): r"identify q|od =|^b1:-12|oc = oa",
 ("vectors-coordinates",1): r"\(1 − 4\)²|\|ab\|",
 ("vectors-coordinates",2): r"tan⁻¹|81r|cosine rule",
 ("vectors-coordinates",3): r"direction|k = 4|one correct k|simplifies",
 ("discrete-distribution-combined",3): r"1/2 \(1",
 ("histogram",1): r"half of each",
 ("summary-statistics",0): r"set equal to 3\.4",
 ("summary-statistics",2): r"1\.10",
 ("lds-age-cohort-projection",1): r"77\.8",
 ("lds-table-claims",1): r"numbers matter|contextual point",
 ("connected-particles-pulley",1): r"q: t",
 ("connected-bodies-in-line",2): r"correct equation",
 ("vector-forces-equilibrium-n2l",2): r"solve quadratic",
 ("two-bodies-meet-overtake",0): r"motorcycle s|v_p",
 ("two-bodies-meet-overtake",2): r"t\^2 \+ 30t",
 ("two-bodies-meet-overtake",4): r"^a1:8 m",
 ("kinematics-calculus",1): r"factorises",
 ("kinematics-calculus",2): r"−t³ \+ 12t²",
 ("kinematics-calculus",4): r"^b1:0$|deceleration 11|v = −22|c = −4|interpret|v = −t³",
 ("kinematics-total-distance",0): r"t1 = 1\.5",
}
PRI = {("tangent-normal-curve",2):1, ("cubic-factor-theorem",5):1, ("coord-geometry-lines",1):1,
       ("string-breaks-then-suvat",3):1, ("binomial-probability",1):1, ("circle-centre-radius",3):1, ("kinematics-calculus",1):1}
INSERT = {
 "stationary-points-nature": [(7, ("Line through the stationary points / where it meets the axis", r"gradient −8|equation of line|substitute y = 0|−9/8", 1))],
 "tangent-normal-curve": [(3, ("y-coordinate at the point / solve a gradient condition (x = ln 2, k = ½)", r"y = −3 when|y-coordinate|p = \(4, 4\)|set equal to 3|take ln|x = ln 2|3k = ", 1))],
 "integral-condition-find-unknown": [(0, ("Find roots / the known region first", r"area from 1 to 5|second root", 1)),
                                     (7, ("Second condition (stationary point / tangent) gives another equation", r"differentiate|8a \+ b|tangent at|derivative zero", 0))],
 "coord-geometry-lines": [(3, ("Substitute the condition / solve for the unknown", r"substitute \(7p|5p\^2|solves to|cosine rule", 1))],
 "two-bodies-meet-overtake": [(4, ("Interpret relative positions", r"ahead", 1))],
}
def steps_for(tid):
  st=[list(s)+[None]*(3-len(s)) if len(s)<3 else list(s) for s in D[tid]['marks']]
  st=[[s[0],s[1],s[2] if len(s)>2 else None,PRI.get((tid,i),5)] for i,s in enumerate(st)]
  for i,s in enumerate(st):
    if (tid,i) in EXTRA: s[1]=s[1]+'|'+EXTRA[(tid,i)]
  for pos,(f,rx,pri) in sorted(INSERT.get(tid,[]),key=lambda x:-x[0]):
    st.insert(pos,[f,rx,None,pri])
  return st
def ncode(c):
  m=re.match(r'([A-Z]+)(\d)',c.replace(' ','')); return m.group(1)+m.group(2) if m else c
def match(steps,m):
  s1=m['point'].lower(); s2=(m['code']+':'+m['point']).lower()
  for i in sorted(range(len(steps)),key=lambda i:(steps[i][3],i)):
    f=steps[i][2]
    if f and ncode(m['code'])[0] not in f: continue
    if re.search(steps[i][1],s1) or re.search(steps[i][1],s2): return i
  return None
