a = [1,23,23,4,51,1]
b = [1,23,23,4,51,1,34]
unique = []
unique2 = []
common = []
for x in a:
    if x not in unique:
        unique.append(x)
for y in b:
    if y not in unique2:
        unique2.append(y)
for  ch in unique:
    if ch in unique2:
        common.append(ch)

print(unique2)
print(unique)
print("Common  elements from both lists : ",common)