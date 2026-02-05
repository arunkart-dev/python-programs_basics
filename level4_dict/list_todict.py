l1 = [1,2,3,4,5,5,4]
dict = {}
for i in range(len(l1)):
    if l1[i] in dict:
        dict[l1[i]].append(i)
    else:
        dict[l1[i]] = [i]
print(dict)