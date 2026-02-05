s1 ={1,2,3,3,2}
print(s1)
s2 = set([4,5,6])
print(s2)
for i in s1:
    print(i)
s1.add(67)
print(s1)
s1.remove(3) #produce key error
print(s1)
s1.discard(90) #produce no key error
x = s1.pop()
print(x)
print(s1)
s1.clear()
print(s1)
c = s2.copy()
print(c)


