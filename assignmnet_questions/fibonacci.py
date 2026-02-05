def fibonacci(n):
    if n == 0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
n=  int(input("ENTER A NUMBER : "))
print("The fibonacci series is : ",fibonacci(n))

#amstrong number
def amstrong():
    n = int(input("Enter a number : "))
    temp = n
    sum = 0
    while temp>0:
        digits = temp%10
        sum += digits**3
        temp //= 10
    print(sum)
    if n == sum:
           print("It is a amstrong number ")
    else:
        print("it is not a amstrong number")

amstrong()

#count no of digits

def sumofdigits():
    n = int(input("Enter a number : "))
    temp = n
    sum = 0
    while temp > 0:
        digits = temp%10
        sum = sum + digits
        temp //=10
    print(sum)
sumofdigits()

