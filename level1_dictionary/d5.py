g = [1,2,3,4,5,6,7,8,9,]
h = [2,4,5,6,7,7,]
num = {}
dum = {}
for x in g:
    if x%2 == 0:
        num[x] = "Even"
    else:
        num[x] = "Odd"
print("For list G",num)


for y in h:
    if y%2 == 0:
        dum[y] = "Even"
    else:
        dum[y] = "Odd"
print("For list H",dum)