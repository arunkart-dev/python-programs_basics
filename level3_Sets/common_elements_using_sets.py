a = [12,12,13,14,15,12,13,5,6,7]
b = [1,2,3,4,5,6,7,1,2]
common = set(a) & set(b)
com = []
found = False
print("Common elements are : ",common)
# two common elements in list
for x in a:
    if  x in b and x not in com:
        com.append(x)
        found = True
        break
if found == True:
    print("Lists have common elements ")
else:
    print("List are not common")


