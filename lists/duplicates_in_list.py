a1 = [1,1,2,3,4,5,6,7,7,6]
unique = []
for x in a1:
    if x not  in unique:
        unique.append(x)
print(unique)