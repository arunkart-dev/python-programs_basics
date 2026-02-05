d1 = {"Abc":10,"cvb":20,"ghk":30}
d2 = {}
for k,v in d1.items():
    d2[k] = v + (v * 10 / 100)
print(d2)
