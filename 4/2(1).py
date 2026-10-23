x=eval(input())
g=x/2
while not abs(x-g*g)<10**-6:
    g=(g+x/g)/2
print('%.5f' %g)