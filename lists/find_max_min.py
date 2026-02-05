a =[0,1,2,4,6,7,8,9]
max = []
min = a[0]
max = a[0]
sum = 0
averagw =0

#max
for i in range(1,len(a)):
    if a[i] > max:
        max = a[i]
print("Largest number in the list : ",max)

#min
for i in range(1,len(a)):
    if a[i] < min:
        min = a[i]
print("Minimum number in the list is : ",min)

#sum
for b in a:
    sum += b
    averagw = sum//len(a)
print(sum)
print(averagw)










