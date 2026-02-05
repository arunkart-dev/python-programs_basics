a = [1,2,3,4,5,6,7,8,9,1,2,3,4,5,3]

seen = set()
max_length = 0
start = 0

for end in range(len(a)):
    while a[end] in seen:
        seen.remove(a[start])
        start += 1
    seen.add(a[end])
    max_length = max(max_length,end-start+1)

print("Longest unique element is : ",max_length)