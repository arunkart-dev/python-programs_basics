a = [12,2,3,14,15,16,17]
b = [12,1,3,41,4,13,15,17]

common = set(a) & set(b)
print(common)
new_A = []
new_B = []
for x in a:
    if x not in common:
        new_A.append(x)

for y in b:
    if y not in common:
        new_B.append(y)

print(new_A)
print(new_B)