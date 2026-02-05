a = [1,1,1,2,3,45]
unique = {}
for x in a:
    if x in unique:
        unique[x] += 1
    else:
        unique[x] = 1
print(unique)
