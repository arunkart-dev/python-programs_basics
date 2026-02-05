a = [12,14,1,2,3,4,56,7,1]
b =[]
for x in a:
    if a.count(x) > 1 and x not in b:
        b.append(x)
print("The frequency greater than 1 is : ",b)