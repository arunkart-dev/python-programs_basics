a =[25,45,67,80,10,89,10,89]
a.sort()
for i in range(0,len(a)-2):
    if a[i] == a[i+1]:
        a.remove(a[i+1])
print("Dupliates",a)

