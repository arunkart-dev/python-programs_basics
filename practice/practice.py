# sumofdigits
def sumofdigits():
    a = int(input("Enter a number : "))
    temp = a
    sum = 0
    while temp > 0:
        digits = temp % 10
        sum += digits
        temp = temp // 10
    print(sum)
sumofdigits()
