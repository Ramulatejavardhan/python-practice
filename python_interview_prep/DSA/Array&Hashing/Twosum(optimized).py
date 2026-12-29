n=[2,5,16,7,15]
t=12
a=0
h={}
ind=0
for i in n:
    a=t-i
    if a in h:
        print([h[a],ind])
    else:
        h[i]=ind
    ind=ind+1
# Time complexity:O(n)
# space complexity:O(n)