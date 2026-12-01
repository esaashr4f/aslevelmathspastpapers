import re
from load import load
P=load()
ID=lambda p:(p['paper'],p['slug'],p['q'])
def has(p,*ids): return any(i in p['needs'] for i in ids)
def mv(p,*m): return any(i in p['moves'] for i in m)
def tpl(p,*t): return p['template'] in t or p['template2'] in t
ALGEBRA_T={'quadratic-inequality','discriminant-roots','complete-the-square','simultaneous-line-curve','indices-surds'}
def txt(p): return ' '.join([p['context'],p['answer'],p['kdetail'],' '.join(p['results_used'])])
MECH=lambda p:p['paper']==2 and p['section']=='B'
R={}
# 1 hidden quadratic
R['hidden-quadratic']=lambda p:(has(p,'T-solve-quadratic','R-quadratic-formula') or tpl(p,'polynomial-in-disguise','trig-identity-quadratic')) and p['template'] not in ALGEBRA_T
# 2 indices before calculus
POW=re.compile(r'√x|√a|/x|x\^\(|x\^-|x⁻|x\^\{|/√|1/x|x\^\(1/3|x\^\{1/3|x\^\{−|x\^\(−|/x²|/x³|/x\^')
R['indices-before-calculus']=lambda p:mv(p,'differentiate','integrate') and (has(p,'R-indices') or bool(POW.search(p['context']+' '+p['answer']+' '+p['kdetail']))) and not tpl(p,'exponential-model-context')
# 3 tangents/normals
R['tangent-normal']=lambda p:has(p,'R-tangent-normal') or tpl(p,'tangent-normal-curve') or (mv(p,'differentiate') and has(p,'R-line-equations'))
# 4 stationary chain
R['stationary-chain']=lambda p:(has(p,'R-stationary','T-stationary-points','T-optimisation','R-increasing')) and (mv(p,'differentiate') or has(p,'T-stationary-points','T-optimisation','R-increasing') or tpl(p,'curve-from-gradient','gradient-function-graph'))
# 5 integral + unknown
R['integral-unknown']=lambda p:mv(p,'integrate') and (tpl(p,'integral-condition-find-unknown','curve-from-gradient') or ID(p) in {(2,'jun2023','10(a)'),(2,'nov2021','12')})
# 6 areas with roots
R['area-roots']=lambda p:(has(p,'T-area') or tpl(p,'area-under-curve','kinematics-total-distance')) and mv(p,'integrate','sketch-reason') and ID(p)!=(2,'jun2022','6(d)')
# 7 circle/line/discriminant
R['circle-line-discriminant']=lambda p:tpl(p,'line-meets-curve-discriminant','circle-tangent-geometry') or (tpl(p,'circle-centre-radius') and (mv(p,'complete-square','discriminant') or has(p,'T-line-circle','R-circle-properties'))) or ID(p) in {(1,'jun2026','4(b)(iii)')}
# 8 trig equation chain
R['trig-equation-chain']=lambda p:has(p,'T-trig-equations') or tpl(p,'trig-identity-quadratic','trig-identity-proof')
# 9 logs + models
R['logs-models']=lambda p:tpl(p,'log-linearise-model') or has(p,'R-log-linear','T-log-graph') or (tpl(p,'exponential-model-context') and (mv(p,'logs','differentiate')))
# 10 factor theorem chain
R['factor-theorem-chain']=lambda p:mv(p,'factor-theorem') or has(p,'R-factor-theorem','T-poly-division') or tpl(p,'cubic-factor-theorem') or (tpl(p,'graphical-solution-roots') ) or (tpl(p,'curve-sketching') and re.search(r'x\^3|x³|cubic|quartic|\(x − a\)',p['context']+p['answer'])) or ID(p) in {(1,'jun2023','5'),(1,'nov2020','5(c)')}
# 11 calculus kinematics
R['calculus-kinematics']=lambda p:has(p,'R-kinematics-calculus','T-variable-acceleration')
# 12 N2L + suvat chains
R['n2l-suvat-chain']=lambda p:MECH(p) and (tpl(p,'string-breaks-then-suvat','two-bodies-meet-overtake','connected-particles-pulley','connected-bodies-in-line') or (tpl(p,'suvat-constant-acceleration','vt-graph-journey') and mv(p,'chain','hence-use','model-translate','choose-method')) or ID(p) in {(2,'specimen','11(b)'),(2,'jun2018','9')}) and not tpl(p,'mechanics-model-assumptions') and not has(p,'R-kinematics-calculus')
# 13 stats chain
R['stats-chain']=lambda p:has(p,'T-hypothesis-test','T-critical-region','T-binomial-calc','S-binomial-conditions','S-hypothesis-language') or tpl(p,'ht-binomial-test','binomial-probability','binomial-model-validity')
# 14 vectors
R['vectors-geometry']=lambda p:p['template'] and p['template'].startswith('vectors-') or (p['template2'] or '').startswith('vectors-')
# 15 proof
R['proof-algebra']=lambda p:mv(p,'proof-structure') or has(p,'T-proof-deduction','T-proof-exhaustion','T-counter-example')
# 16 hence
R['hence-chains']=lambda p:p['hence']
def sel(lid): return [p for p in P if R[lid](p)]
ADD={'hidden-quadratic':[(2,'jun2019','8(a)'),(2,'jun2019','8(b)')],
 'stationary-chain':[(1,'jun2019','4(b)'),(2,'jun2022','11(a)'),(2,'jun2022','11(b)')],
 'area-roots':[(2,'jun2024','6'),(2,'specimen','9(b)')],
 'trig-equation-chain':[(2,'jun2018','1(i)'),(1,'jun2024','3'),(2,'jun2024','2(a)'),(2,'jun2022','7(b)'),(2,'jun2025','3(b)')],
 'proof-algebra':[(2,'specimen','7'),(1,'jun2026','5(b)'),(1,'jun2023','7(a)(i)')]}
DROP={'hidden-quadratic':[(1,'jun2024','11(a)(i)')],
 'circle-line-discriminant':[(1,'jun2019','6(b)'),(1,'specimen','2(a)')],
 'factor-theorem-chain':[(2,'jun2019','6(b)')],
 'n2l-suvat-chain':[(2,'jun2019','11(e)'),(2,'jun2022','12(a)'),(2,'jun2025','11(d)'),(2,'jun2025','11(e)'),(2,'nov2020','9(b)'),(2,'jun2018','9')]}
_base=sel
def sel(lid):
    S=[p for p in _base(lid) if ID(p) not in DROP.get(lid,[])]
    have={ID(p) for p in S}
    for k in ADD.get(lid,[]):
        if k not in have: S.append(next(p for p in P if ID(p)==k))
    return S
