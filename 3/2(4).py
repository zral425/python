import math
x=float(input())
if x<0:
    a=10-math.sqrt(x*x*x*x+4)
    print("%.2f"%a)
elif 0<=x<=1:
    a=8-6*math.sqrt(x)
    print("%.2f"%a)
else:
    a=1+x*x
    print("%.2f"%a)