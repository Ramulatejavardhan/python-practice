s="anagram"
t="nagaram"
m=0
for i in s:
    if i in t:
        m=m+1
    else:
        print("false")
if m==len(s):
    print("true")