a = [1,2,3,4,6,7,1,2,34]
b = [3,4,56,7,8,9,334,5]
unique_a = []
unique_b = []
for x in a:
    if x not  in  unique_a:
        unique_a.append(x)
print(unique_a)
for y in b:
    if y not in unique_b:
        unique_b.append(y)
print(unique_b)
add_unique = unique_a + unique_b
print("The uncommon elements are : ",add_unique)