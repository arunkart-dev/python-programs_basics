list1 = [1,3,4,5,6,7,9]
list2 = [2,4,5,6,7,9,1]
common = []
for i in list1:
    if i in list2 and i not in common:
        common.append(i)
print(common)