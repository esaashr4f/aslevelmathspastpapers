from math import comb, sqrt
def pmf(x,n,p): return comb(n,x)*p**x*(1-p)**(n-x)
def cdf(x,n,p): return sum(pmf(k,n,p) for k in range(0,x+1))
print('sd worked', 1+8+24+20+10, (1+16+72+80+50)/20-3.15**2, sqrt((1+16+72+80+50)/20-3.15**2))
print('HT: B(80,0.15) lower tail'); 
for x in range(4,9): print(x, cdf(x,80,0.15))
print('HT upper: B(40,0.25)');
for x in range(13,18): print(x, 1-cdf(x-1,40,0.25))
print('CR: B(30,0.25) lower');
for x in range(1,6): print(x, cdf(x,30,0.25))
print('CR two-tail B(30,0.25) upper');
for x in range(11,16): print(x, 1-cdf(x-1,30,0.25))
print('Arbuthnot', 0.5**82)
print('jun2024 check B(50,0.3)<=9', cdf(9,50,0.3), 'B(60,.2)<=6',cdf(6,60,0.2), 'B(450,.097)>=51', 1-cdf(50,450,0.097), 'B(150,.08)>=18',1-cdf(17,150,0.08), 'B(50,1/6)', cdf(3,50,1/6),cdf(4,50,1/6))
print('jun2018 B(7,.3)=2', pmf(2,7,0.3), 'Y', 1-cdf(3,6,pmf(2,7,0.3)), 'B(250,.2)<=36', cdf(36,250,0.2))
print('nov2020 B(20,.25)<=1',cdf(1,20,0.25),'jun2023 B(60,.75)>=50',1-cdf(49,60,0.75),'jun2025 B(552,1/3)>=201',1-cdf(200,552,1/3),'jun2026 B(60,.2)=12',pmf(12,60,0.2))
