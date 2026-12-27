n=[2, 5, 16,7,15]
t=12
for i in range(len(n)):
    for j in range(1,len(n)):
        if n[i]+n[j]==t:
            print([i,j])
            break
        else:
            pass