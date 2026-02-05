a = [1,1,2,3,4,5,1,2,3]
request = set()
for ch in a:
    if a.count(ch)>1:
        request.add(ch)
print("Repeated elements: ",request)

a =[2,4,5,6,7,8,9,12,3,4,5,2,23,4,5]
b = set(a)
duplicates = set()
for x in a:
    if a.count(x) > 1:
        duplicates.add(x)
print("Duplicates at : ",duplicates)
print(b)



