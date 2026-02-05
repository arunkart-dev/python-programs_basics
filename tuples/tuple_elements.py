a =(1,2,2,4,4,5,6,7,8,8)
visited = []
for i in range(len(a)):
    if a[i] in visited:
        continue
    count = 0
    for j in range(len(a)):
        if a[i] == a[j]:
            count +=1
    print(a[i],"appears",count,"times")
    visited.append(count)
    