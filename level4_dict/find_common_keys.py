a = {"a":1,"b":3}
d = {"a":1 , "c":5}

common = []

for key in a:
    if key in d:
        common.append(key)

if common:
    print("Common elememts ",common)
else:
    print("No common")
