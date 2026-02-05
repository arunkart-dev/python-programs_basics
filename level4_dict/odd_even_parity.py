l1 = [1,2,3,4,5,6,7,8,8]
final = {}
parity = {}
for x in l1:
    if x in final:
        final[x] +=1
    else:
        final[x] = 1
print(final)

for k,v in final.items():
    if v%2 ==0:
        parity[k] = "even"
    else:
        parity[k] = "odd"
print(parity)
