str=["eat","tea","tan","ate","nat","bat"]
h=[]
for s in str:
    if s in h:
        if s==s+1:
            h.append([s,s+1])
        else:
            h.append([s+1])
    else:
        h.append(s)
print(h)