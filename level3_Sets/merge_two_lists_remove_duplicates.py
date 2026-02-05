a =[12,14,15,12,1,3,23,2,34]
b =[1,2,3,4,5,6,7,8,9]

merge = []
for x in a:
    if x not in merge:
        merge.append(x)
for y in b:
    if y not in merge:
        merge.append(y)

print(merge)