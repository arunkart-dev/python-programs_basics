a = {1,2,3,4,5,6}
print(a)
a.add(7)
print(a)
a.remove(5)
print(a)
len(a)
print("The lenght of the set is : ",len(a))
b = [12,23,2,14,13]
c = set(b)
print(c)
f = (24,45,6,7,7,5,3)
g = set(f)
print(g)
num = int(input("Enter a number : "))
if num  in a:
        print("The element is  in the set : ",num)
else:
    print("It is not in the set : ",num)
