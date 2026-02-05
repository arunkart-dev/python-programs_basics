d1 = {"a":1,"b":2,"c":3}
d2 = {"v":3 , "f":5 , "h":6}
merge = {}
for k,v in d2.items():
    if k not in merge:
        merge[k] = v



for h,j in d1.items():
    if h not in merge:
        merge[h]=j
print("Merged : ",merge)

