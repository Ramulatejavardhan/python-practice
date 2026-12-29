nums=[4,5,6,3,7,4,5,3,3]
f={}
for n in nums:
    if n in f:
        f[n]+=1
    else:
        f[n]=1
print(f)