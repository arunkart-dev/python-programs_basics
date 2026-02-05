t = [1,2,3,4,4,5,6,6,5,44]
unique = True
for x in t:
    if t.count(x) > 1:
        unique = False
if unique == True:
    print("List elements are unique !")
else:
    print("Not Unique")

