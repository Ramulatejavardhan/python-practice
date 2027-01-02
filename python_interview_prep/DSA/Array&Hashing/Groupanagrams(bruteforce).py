str=["eat","tea","tan","ate","nat","bat"]
f1={}
f2={}
g=[]
l=[]
for i in range(len(str)):
    if i==1:
        for j in str[i]:
            if j in f2:
                f2[j]=f2[j]+1
            else:
                f2[j]=1
    else:
        for j in str[i]:
            if j in f1:
                f1[j]=f1[j]+1
            else:
                f1[j]=1
if f1!=f2:
    g.append([[str[len(str)]],[str[len(str)]]])
else:
    print([str])