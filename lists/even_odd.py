list1 = [10,20,30,40,35,65]
even = []
odd = []
for x in list1:
    if(x%2 ==0):
        print("Even number added in lists .. ")
        even.append(x)
    else:
        print("Odd number added in lists .. ")
        odd.append(x)
print("Even numbers are : ",even)
print("Odd numbers are :  ",odd)
