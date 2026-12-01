from math import comb, sqrt
from fractions import Fraction as F
def pmf(x,n,p): return comb(n,x)*p**x*(1-p)**(n-x)
def cdf(x,n,p): return sum(pmf(k,n,p) for k in range(0,x+1))
print('--F-sd concrete'); d=[4,7,7,9,13]; m=sum(d)/5; print(m, sum((x-m)**2 for x in d), sum(x*x for x in d), sum(x*x for x in d)/5-m*m, sqrt(8.8))
print('--F-sd worked'); xs=[1,2,3,4,5]; fs=[3,5,8,6,2]; n=sum(fs); sfx=sum(x*f for x,f in zip(xs,fs)); sfx2=sum(x*x*f for x,f in zip(xs,fs)); print(n,sfx,sfx2,sfx/n, sfx2/n-(sfx/n)**2, sqrt(sfx2/n-(sfx/n)**2))
print('--binomial concrete B(4,0.3)'); print(pmf(2,4,0.3), [round(pmf(k,4,0.3),4) for k in range(5)], sum(pmf(k,4,0.3) for k in range(5)))
print('--B(9,0.4) P3 P4'); print(pmf(3,9,0.4),pmf(4,9,0.4), comb(9,3),comb(9,4), F(84*2**3*3**6, 5**9), F(126*2**4*3**5,5**9))
print('mean var B(4,0.3)', sum(k*pmf(k,4,0.3) for k in range(5)), sum(k*k*pmf(k,4,0.3) for k in range(5))-1.2**2)
print('--prob rules'); p=[F(k,10) for k in range(1,5)]; print(sum(p), 2*(p[0]*p[3]+p[1]*p[2]), sum(q*q for q in p), (1-sum(q*q for q in p))/2)
print('--stats measures a'); print((25+2*10)/(20+10))
print('--T-prob'); print(F(12,43)*F(11,42), float(F(12,43)*F(11,42)), 2*F(18,43)*F(25,42), float(2*F(18,43)*F(25,42)), 0.6*0.5)
print('--binomial calc'); a=pmf(1,5,0.2); print(a); print(1-cdf(2,4,a), pmf(3,4,a)+pmf(4,4,a))
