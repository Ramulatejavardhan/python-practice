s="anagram"
t="nagaram"
# s="rat"
# t="mat"
m=0
for i in s:
    if i in t:
        m=m+1
    else:
        print("Not an anagram")
if m==len(s):
    print("Its a anagram")