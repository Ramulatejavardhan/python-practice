class Solution:
    def isPerfectSquare(self, n):
        a=0
        if n==1:
            return True
        if n==0:
            return True
        for a in range(n):
            if a*a ==n:
                return True
        else:
            return False
obj=Solution()
print(obj.isPerfectSquare(64))
print(obj.isPerfectSquare(22))