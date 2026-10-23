for i in range(100,1000):
    m=i//100
    n=i//10%10
    t=i%10
    if m**3+n**3+t**3==i:
        print(i)