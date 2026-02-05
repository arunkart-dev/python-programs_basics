a=[10,50.45,67,89,45]
largest = a[0]
for i in range(1,len(a)):
    if a[i] > largest:
        largest = a[i]
print("The largest number is : ",largest)

def smallest():
    a1 =[5,7,89,45,78,0]
    small = a1[0]
    for i in range(1,len(a1)):
        if a1[i] < small:
            small = a1[i]
    print("The smallest numbwr in the list : ",small)
smallest()