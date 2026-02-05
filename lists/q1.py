# 1️⃣ Write a program to print numbers from 1 to 100, but:
#
# Print “Fizz” for multiples of 3
#
# Print “Buzz” for multiples of 5
#
# Print “FizzBuzz” for multiples of both
for i in range(1,101):
    if(i%3==0 and i%5==0):
        print("fizz")
    elif(i%3==0):
        print("Buzz")
    elif(i%5==0):
        print("FizzBuzz")
    else:
        print(i)
