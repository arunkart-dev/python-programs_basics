a = (1,2,3,4,5,67,8,9)
largest = a[0]
for i in range(1,len(a)):
    if a[i] > largest:
        largest = a[i]
print("Largest number in the tuple is : ",largest)
