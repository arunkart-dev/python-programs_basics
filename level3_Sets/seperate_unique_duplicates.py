a = [1,1,2,2,3,3,4,4,5,5,1,2,3,10]
unique = []
duplicate =[]
for c in a:
    if a.count(c) == 1:
        unique.append(c)
    elif a.count(c) > 1 and c not in duplicate:
        duplicate.append(c)
print(unique)
print(duplicate)
