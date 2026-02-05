l1 = [1,2,3,5,6,7,8]
l2 = [1,2,3,4,5,6,7,8,9]
a = set(l1)
b = set(l2)
common_count = a & b
c = len(common_count)
print("Common count length is ",c)
print(a)
print(b)