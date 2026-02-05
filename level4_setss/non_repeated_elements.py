a = [1,1,2,3,3]
not_repeated =[]
for x in a:
    if a.count(x) == 1:
        print("The first non repeated element is : ",x)
        break
    else:
        not_repeated.append(x)
