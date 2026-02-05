a =[12,12,13,14,15,15]
visited = []
for i in range(len(a)):
    if a[i] in visited:
        continue
    count = 0
    for j in range(len(a)):
        if a[i] == a[j]:
            count+=1
            visited.append(a)
    print(a[i],"number","count",count)