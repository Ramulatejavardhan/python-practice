class Containsdulicate():
    def containsduplicate(self,n):
        d=set()
        for i in n:
            if i in d:
                return True
            else:
                d.add(i)
        else:
            return False
result=Containsdulicate()
print(result.containsduplicate([1,2,4,6,2,4]))
# time complexity:O(n)
# space complexity:O(n)