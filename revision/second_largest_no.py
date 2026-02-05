a ={1,2,3,4,5,6}
b = list(a)
print(b)
largest = max(b)
second_largest = b[0]
for i in range(0,len(b)-1):
    if largest > b[i]:
        if b[i] > second_largest:
            second_largest = b[i]
print("Second largest number is : ",second_largest)