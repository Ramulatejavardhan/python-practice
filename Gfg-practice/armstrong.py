import math
n=int(input())
dup=n
val=0
c=str(n)
c=len(c)
while n>0:
    s=n%10
    val=val+s**c
    n=n//10
if dup==val:
    print("True")
else:
    print("False")