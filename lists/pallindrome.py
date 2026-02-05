#palindrome

def ispallindrome():
    a = input("Enter a number : ")
    reversed_a = ''.join(reversed(a))
    print(reversed_a)
    if(reversed_a == a):
        print("It is a pallindrome !",a)
    else:
        print("It is not a pallindrome")
ispallindrome()