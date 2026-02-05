a = [9.7,0,7,5]
is_sorted = True
for i in range(1,len(a)-1):
    if a[i] > a[i+1]:
        is_sorted = False

if is_sorted:
 print("Sorted list")
else:
    print("not sorted")