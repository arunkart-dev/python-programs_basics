a = [1,2,3,4,5,6,77,8,9,1,2,3,3,4]

unique = []
duplicates = []

for x in a:
    if a.count(x) == 1:
        unique.append(x)
    elif x not in duplicates:
        duplicates.append(x)

print("Separated unique values are:", unique)
print("Duplicate values are:", duplicates)
