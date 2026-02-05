a =[10,30,23,45,67,12,34,12]
even = []
odd = []
for value in a:
    if value %2==0:
        even.append(value)
    else:
        odd.append(value)
print("Even numbers list : ",even)
print("Odd numbers list : ",odd)
