d = {"a":4,"b":76,"c":43,"d":78}

g ={}
for k,v in d.items():
    if v >= 50:
        g[k] = v
print("New dictionary below 50: ",g)



