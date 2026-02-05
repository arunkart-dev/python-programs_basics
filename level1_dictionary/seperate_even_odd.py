n = int(input("Enter a number : "))
even ={}
odd = {}
for i in range(1,n+1):
    if i%2 == 0:
        even[i] = "Even"
    else:
        odd[i] = "Odd"
print("Even dictionary : ",even)
print("Odd dictionary : ",odd)

