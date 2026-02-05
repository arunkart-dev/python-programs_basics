n = int(input("Enter a number : "))
val = 65
for i in range(n):
    for j in range(n):
        print(chr(val),end=" ")
    print()
    val += 1
