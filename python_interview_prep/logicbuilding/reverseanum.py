n=123
a=0
r=0
while n>0:
	a=n%10
	n=n//10
	r=r*10+a
print(r)