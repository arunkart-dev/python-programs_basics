dict = {"a":[1,2,3,4,5,6,7,7,6]}
d2 = {}
for g,h in dict.items():
    d2[g] = list(set(h))
print(d2)



