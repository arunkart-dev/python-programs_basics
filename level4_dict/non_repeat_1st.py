l1 = [1,2,45,2,456]
f = {}
for i in l1:
    if i in f:
        f[i] +=1
    else:
        f[i] = 1
for i in l1:
    if f[i] == 1:
        print("Non repeating element  : ",i)
        break