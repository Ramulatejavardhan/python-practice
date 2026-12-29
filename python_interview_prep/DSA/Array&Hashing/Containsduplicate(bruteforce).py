n=[1,3,6,8,2,3,1]
d=[]
for i in n:
    if i in d:
            print("list containing duplicates")
            break
    else:
        d.append(i)
else:
     print("no duplicates")
# time complexity:O(n)
# space complexity:O(n)