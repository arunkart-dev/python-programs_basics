a = [1,2,3,4,5,6,7,2,34,]
b = [1,2,3,4,5,6,6,3,4,55,6,]
c = set(a) ^ set(b)
unique_elements = []
for x in c:
    if a.count(x) + b.count(x) == 1:
        unique_elements.append(x)
print("Truly unique elements : ",unique_elements)
print(c)
