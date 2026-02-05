a =[1,2,3,4,5,6,71,2,3,4,5]
repeated = []
for x in a:
    if a.count(x) > 1 and x not in repeated:
        repeated.append(x)
print(repeated)
