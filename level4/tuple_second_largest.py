t1 = (2,5,9,8,7,0)
largest = max(t1)
second_largest = t1[0]
for i in range(1,len(t1)-1):
    if largest > t1[i]:
        if t1[i] > second_largest:
              second_largest = t1[i]
print(second_largest)

