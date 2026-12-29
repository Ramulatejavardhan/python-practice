n=[2,5,16,7,15]
t=12
a=0
h={}
ind=0
for i in n:
    h[i]=ind
    a=t-i
    if a in h:
        print(h[a],h[i])
    else:
        ind=ind+1