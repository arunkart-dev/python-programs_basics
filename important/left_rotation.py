#leftrotation

a = [1,2,3,4,5,6,7]
first = a[0]
for i in range(len(a)-1):
    a[i] = a[i+1]
a[-1] = first
print("Rotation from left : ",a)


#rightrotation
b = [1,2,3,4,5,6,7,8]
last = b[-1]
for i in range(len(b)-1,0,-1):
    b[i] = b[i-1]
b[0] = last
print("Right rotation : ",b)

