a = [1,2,3,10,15,10,20,50]
largest = second_largest = float('-inf')
for x in a:
    if x > largest:
        second_largest = largest
        largest = x
    elif x>largest and x!=largest:
        second_largest = x
print(second_largest)