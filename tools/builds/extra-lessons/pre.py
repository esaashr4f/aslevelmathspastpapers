from fractions import Fraction as F
from math import *
print('ms jun2019', F(25,100)*F(36,99)+F(18,100)*F(37,99))
print('club W3', F(6,60)*F(14,59)+F(18,60)*F(15,59))
print('T7', F(6,50)*F(11,49)+F(16,50)*F(12,49))
print('T9', 2*F(18,80)*F(22,79))
print('T6', 1-F(5*4+4*3+3*2,12*11))
print('T5', 0.02*0.95+0.98*0.04, 0.019/(0.019+0.98*0.04))
print('W4', 1-0.65**4, log(0.05)/log(0.65))
print('T4',1-0.92**3)
for n in range(1,10): print(n, F(n*(n-1)+6,(n+3)*(n+2)))
# sectors
r,t=6,40
print('arc',t/360*2*pi*r,'sec',t/360*pi*r*r,'tri',0.5*r*r*sin(radians(t)),'seg',t/360*pi*r*r-0.5*r*r*sin(radians(t)))
r,t=9.5,25
print('nov2020', 2*r*sin(radians(t/2)), t/360*pi*r*r-0.5*r*r*sin(radians(t)))
print(degrees(acos(-0.4)), 360-degrees(acos(-0.4)))
print(degrees(asin(-2/3)))
print(degrees(acos(-1/3)))
