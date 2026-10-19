n=int(input())
if n==1:
    print(0)
else:
    if n%2==0:
        a=n*n/2
        print(a)
    else:
        a=(n*n-1)/2
        print(a)