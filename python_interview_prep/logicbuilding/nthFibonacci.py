n=5
if n ==1:
    print("1")
if n ==2:
    print("1")
if n==0:
    print("0")
a = 0
b = 1
for i in range(n-1):
    c = a + b
    a = b
    b = c
print(b)