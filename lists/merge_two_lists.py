list1 = [10,20,30,40,'and']
list2 = ['you','jio','pop','remove']
merged = []
for u in list1:
    if u not in merged:
        merged.append(u)
for x in list2:
    if x not in merged:
        merged.append(x)

print(merged)