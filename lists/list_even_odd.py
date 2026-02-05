def eveodd():
    a = [1,6,7,5,3,24,55]
    even = []
    odd = []
    for c in a:
        if(c%2==0):
            even.append(c)
        else:
            odd.append(c)
    print("Even numbers list : ",even)
    print("Odd numbers list  : ",odd)
eveodd()
