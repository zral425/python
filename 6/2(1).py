def is_prime(num):
    if num<2:
        return False
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            return False
    return True
def get_primes(m,n):
    primes=[]
    for i in range(m,n+1):
        if is_prime(i):
            primes.append(i)
    return primes
num=int(input())
m=int(input())
n=int(input())
is_prime(num)
primes=get_primes(m,n)
print(is_prime(n))
print(primes)
def count_char(s,ch):
    count=0
    for i in s:
        if i==ch:
            count+=1
    return count
s=input()
ch=input()
count=count_char(s,ch)
print(count)
