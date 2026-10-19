a,b,c=map(int,input().split(','))
t=b*b-4*a*c
if t>0:
    x1=(-b+t**0.5)/(2*a)
    x2=(-b-t**0.5)/(2*a)
    print("x1=%.2f, x2=%.2f"%(x1,x2))
elif t==0:
    x=-b/(2*a)
    print("x=%.2f"%x)
else:
    print("方程无实数根")