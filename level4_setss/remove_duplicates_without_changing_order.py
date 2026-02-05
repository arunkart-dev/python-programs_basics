a =[1,2,4,5,6,7,8,9,1,2,3]
duplicates = []
for x in a:
    if a.count(x) > 1 and x not in duplicates:
        duplicates.append(x)
print(duplicates)
