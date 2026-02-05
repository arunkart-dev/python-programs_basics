a =[1,2,3,4,5,6,7,8]
frq ={}
for x in a:
    if x in frq:
        frq[x] += 1
    else:
        frq[x] = 1
print(frq)


b =["asd","ghj","fghhj"]
words = {}
for y in b:
   words[y] = len(y)
print(words)




