a = [10,20,45,67,80,34,56,10]
visited = []

for i in range(len(a)):
    if a[i] in visited:
        continue
    count = 0
    for j in range(len(a)):
        if a[i] == a[j]:
            count += 1
    print(a[i],"appears",count,"times")
    visited.append(a[i])
