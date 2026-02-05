list1 = [1,2,3,4,5,6,7,8]
list2 = [1,2,3,4,5,6,7,8,7,9]
b = set(list1)
c = set(list2)
d = b & c
print("Common elements in the list is : ",d)