n=1121
c=0
if n==0:
    c=1
else:
    while n>0:
        n=n//10
        c=c+1
print(c)