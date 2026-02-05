l1 = [12,23,23,24,25,26,78,]
l2 = [14,15,16,24,34,34,35,36]
common = {}
common2 = {}
final_common = {}
for x in l1:
    if x in common :
        common[x] +=1
    else:
        common[x]=1
print(common)

for y in l2:
    if y in common2:
        common2[y] +=1
    else:
        common2[y]=1
print(common2)

for k in common:
    if k in common2:
        final_common[k] = common[k] + common2[k]
print(final_common)