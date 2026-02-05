a = [2,3,4,56,6,6,]
largest = a[0]
for  i in range(1,len(a)):
    if a[i] > largest:
        largest = a[i]
print("The largest element in the list is ",largest)