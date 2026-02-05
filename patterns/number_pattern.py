n = int(input("Enter number : "))
val = 1
for i in range(n):
    for j in range(n):
        if i%2==0:
            print(val,end=" ")
        else:
            print("*",end=" ")
    print()
    if i%2 ==0:
        val +=2
