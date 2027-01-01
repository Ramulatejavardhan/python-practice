str=["eat","tee"]
f1={}
f2={}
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
    print([[str[len(str)-2]],[str[len(str)-1]]])
else:
    print([str])