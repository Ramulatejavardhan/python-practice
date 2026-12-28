n=[2, 5, 16,7,15]
class Twosum():
    def twosum(self,t):
        for i in range(len(n)):
            for j in range(i+1,len(n)):
                if n[i]+n[j]==t:
                    return([i,j])
obj=Twosum()
print(obj.twosum(12))