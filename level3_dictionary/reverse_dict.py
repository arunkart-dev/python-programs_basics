#values become keys
d1 = {"a":1,"b":2,"c":3,"d":4}
d2 = {}
for k,v in d1.items():
    d2[v] = k
print(d2)


