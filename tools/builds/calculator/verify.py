from scipy.stats import binom
import math, statistics as st, numpy as np
from scipy import integrate
print('frac', 2/(3-math.sqrt(5)), (3+math.sqrt(5))/2)
x=1.0
for i in range(1,6):
    x=math.sqrt(2*x+3); print('iter',i,repr(x))
print('B20,.35 P(X=7)',binom.pmf(7,20,.35),'P<=5',binom.cdf(5,20,.35),'P>=10',1-binom.cdf(9,20,.35))
for c in range(0,8): print('B25,.4 c',c,binom.cdf(c,25,.4))
for c in range(12,20): print('B25,.4 upper >=',c,1-binom.cdf(c-1,25,.4))
d=[12,15,9,20,14,17,11]; print('list n',len(d),'mean',st.mean(d),'sum',sum(d),'sumsq',sum(v*v for v in d),'pop sd',st.pstdev(d),'samp sd',st.stdev(d))
xs=[0,1,2,3,4]; fs=[5,9,8,5,3]
data=[v for v,f in zip(xs,fs) for _ in range(f)]
print('freq n',len(data),'mean',st.mean(data),'sum',sum(data),'sumsq',sum(v*v for v in data),'pop',st.pstdev(data),'samp',st.stdev(data),'var',st.pvariance(data))
print('quad roots',2+math.sqrt(5),2-math.sqrt(5))
print('simul', np.linalg.solve([[3,2],[1,-4]],[7,7]))
print('cubic roots', np.roots([1,-2,-5,6]))
f=lambda x:x**3-3*x**2+1
print('table',[(v/2,f(v/2)) for v in range(-2,9)])
g=lambda t:2*math.sin(math.radians(t))-1
print('trig table',[(t,round(g(t),4)) for t in range(0,361,30)])
h=1e-6; F=lambda x:x**3-4*x; print('deriv',(F(2+h)-F(2-h))/(2*h))
print('int',integrate.quad(lambda x:x*x+1,1,3), 32/3)
print('int x3-4x -2..2',integrate.quad(F,-2,2),'area',integrate.quad(lambda x:abs(F(x)),-2,2))
print('log3 20',math.log(20)/math.log(3),'ln10/3',math.log(10)/3)
a=math.degrees(math.asin(-0.4)); print('asin',a,180-a,360+a)
print('tan', math.degrees(math.atan(2.5)), math.degrees(math.atan(2.5))+180)
print('pval B40,.25 >=16',1-binom.cdf(15,40,.25),'<=15',binom.cdf(15,40,.25))
print('sin30 rad',math.sin(30))
# rounding early
r=math.sqrt(2*1.3+3) ; print('round demo')
# sigma vs s pitfall from P(X<x)
print('P(X<5) B20,.35',binom.cdf(4,20,.35))
# paper check values
print('jun2018 11ii',binom.pmf(2,7,.3),'jun2018 12',binom.cdf(36,250,.2),'nov2021 12c',binom.cdf(4,50,1/6),binom.cdf(3,50,1/6),'jun2023',1-binom.cdf(49,60,.75),'jun2025',1-binom.cdf(200,552,1/3),'jun2026',binom.cdf(6,60,.2),binom.pmf(12,60,.2),'jun2024 13b',binom.cdf(9,50,.3))
# 2-var example
X=[2,4,5,7,9]; Y=[3,6,6,9,11]; print('2var r',np.corrcoef(X,Y)[0,1],'meanx',np.mean(X),'meany',np.mean(Y))
# variable storage example: triangle area
import math
print('area', 0.5*7.3*5.8*math.sin(math.radians(41)))
print('cosine rule', math.sqrt(7.3**2+5.8**2-2*7.3*5.8*math.cos(math.radians(41))))
print('-3^2',-3**2,(-3)**2)
print('round early demo', 1000*1.035**10, 1000*1.04**10)
