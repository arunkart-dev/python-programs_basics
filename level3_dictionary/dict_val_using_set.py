d = {1:1,2:2,3:3,4:3}
print("Dictionary values : ",d.values())
seen = set()
repeated = []
for x in d.values():
    if x in seen and x not in repeated:
        repeated.append(x)
    else:
        seen.add(x)
print("Repeating elements : ",repeated)