a = [1,2,3,456,789,1,]
b = []
for x in a:
    if a.count(x) == 2:
        b.append(x)
print(b)
