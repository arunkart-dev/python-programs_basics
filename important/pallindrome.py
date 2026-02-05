a =[1,1,1]
temp = a.copy()
a.reverse()
if temp == a:
    print("The list is pallindrome : ",a)
else:
    print("It is not a pallindrome")