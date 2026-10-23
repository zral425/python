n = int(input())
pi = 0
for i in range(n):
    pi+=((-1)**i)/(2*(i+1)-1)
pi*=4
print('%.6f' % pi)