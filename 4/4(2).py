a=1
b=1
count=0
while True:
    if count>0 and count%10!=0:
        print(',',end='')
    print(a,end='')
    count+=1
    if count%10==0:
        print()
    if a>1000:
        break
    a=b
    b=a+b
if count%10!=0:
    print()