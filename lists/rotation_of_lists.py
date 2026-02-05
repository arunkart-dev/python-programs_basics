a = [1,4,5,6,7,8]
k =3
for _ in  range(k):
    last = a.pop()
    a.insert(0,last)
print(a)

