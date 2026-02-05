n = int(input("Enter number : "))
val = 1
for i in range(n):  #rows

    for j in range(n):  #columns
        print(val,end = " ")

    print()
    val += 1
    if val >= 10:
        val = 1