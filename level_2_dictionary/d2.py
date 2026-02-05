a =[1,2,3,6,5,6,7,8]
val = []
for x in a:
    val.append(x*x)
c = dict(zip(a,val))
print(c)
