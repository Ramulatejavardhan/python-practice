# s="anagram"
# t="nagaram"
s = "aacc"
t = "ccac"
f={}
tf={}
if len(s)==len(t):
    for i in s:
        if i in f:
            f[i]=f[i]+1
        else:
            f[i]=1
    for j in t:
        if j in tf:
            tf[j]=tf[j]+1
        else:
            tf[j]=1
    for k in f:
        if f[k]!=tf.get(k,0): #its a dictionary method
            print("its not an anagram")
            break
    else:
        print("anagram")
else:
    print("its not an anagram")
#Time complexity:O(n) -> O(n+n+k)
#space complexity:O(1)