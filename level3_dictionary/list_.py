l1 = [1,2,3,3,45,56,1,1,]
print("List : ",l1)
b = set(l1)
print("Set : ",b)
count = {}
for x in b:
    if x in count:
        count[x]+=1
    else:
        count[x] = 1
print("Dictionary : ",count)
