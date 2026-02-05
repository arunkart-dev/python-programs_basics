l = [1,1,2,2,3,4,5,6,7]
g = []
for a in l:
    if l.count(a) > 1 and a not in g:
        g.append(a)
print("repeated element : ",g)