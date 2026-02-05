a = [1,2,3,4,5,6,7,8,10,1,21,13,1,1]
num = []
for x in a:
    if a.count(x)%2 != 0 and x not in num:
        num.append(x)
print("Numbers appearing odd times",num)