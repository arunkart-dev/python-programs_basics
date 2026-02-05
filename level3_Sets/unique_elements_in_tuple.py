a =(1,2,3,4,5,6,7,8,9,1,2,3,5,6,7,0,10,4)
unique = []
for x in a:
    if a.count(x) == 1:
        unique.append(x)
print("Unique elements are : ",unique)