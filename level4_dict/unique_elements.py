a = [1,2,3,4,5,6,1,2,3,4,5]
unique = []
for x in a:
    if x  not in unique :
        unique.append(x)
if len(a) == len(unique):
    print("Elemnts are unique")
else:
    print("Not unique")
print(unique)