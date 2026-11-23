def sum_n(n):
    if n<0:
        return 0
    else:
        return n+sum_n(n-1)
def reverse_str(s):
    if len(s)==0:
        return s
    else:
        return s[-1]+reverse_str(s[:-1])
def to_binary(n):
    if n==0:
        return '0'
    elif n==1:
        return '1'
    else:
        return to_binary(n//2)+str(n%2)
n=int(input())
m=str(input())
p=int(input())
print(sum_n(n))
print(reverse_str(m))
print(to_binary(p))