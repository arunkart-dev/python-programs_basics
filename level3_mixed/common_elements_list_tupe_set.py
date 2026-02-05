a = [1,2,3,44,5,6,7]
b = (1,2,3,4,45,6,78)
c = {1,23,4,52,34,5,6}
common = set(a) & set(b) & set(c)
print("Common elements between list , set , tuple : ",common)