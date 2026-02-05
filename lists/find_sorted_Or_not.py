a = [10,3,4,23,4,44]
is_sorted = True
for i in range(1,len(a)-1):
    if a[i] > a[i+1]:
     is_sorted = False
if is_sorted:
    print("Is sorted ..")
else:
    print("It is not sorted")