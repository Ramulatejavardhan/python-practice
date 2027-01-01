str=["eat","tea"]
f1={}
f2={}
c=0
for i in str:
    if i==len(str)-1:
        for j in i:
            if j in f2:
                f2[j]=f2[j]+1
            else:
                f2[j]=1
    else:
        for j in i:
            if j in f1:
                f1[j]=f1[j]+1
            else:
                f1[j]=1
    # c=c+1
if f1!=f2:
    print([[str[len(str)-2]],[str[len(str)-1]]])
else:
    print([str])