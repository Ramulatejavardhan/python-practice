n=99
r=0
temp=n
b=n
c=0
while temp>0:
    tem=tem//10
    c=c+1
while n>0:
    a=n%10
    r=a*a*a+r
    n=n//10
if r==b:
    print("true")
else:
    print("false")