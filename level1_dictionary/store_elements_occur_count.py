a =  [1,2,3,4,5,6,7,8,12]
count = {}
for x in a:
    if x in count:
        count[x]+=1
    else:
        count[x]=1
print(count)
