a =[10,20,45,67,89,34,25]
eve_count = 0
odd_count = 0
for ch in a:
    if ch%2==0:
        eve_count +=1
    else:
        odd_count +=1
print("Odd numbers count is : ",odd_count)
print("Even numbers count is : ",eve_count)