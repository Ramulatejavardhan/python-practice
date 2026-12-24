arr=[1, 2, 3, 2, 1, 4, 5, 3, 2,4,6,8,9]
freq = {}
for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
print(freq)