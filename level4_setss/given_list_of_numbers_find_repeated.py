a = [1,4,3,2,5,6,7,8,9,2]
repeated = []
for x in a:
    if x in repeated:
        print("The first repeated element is : ",x)
        break
    else:
        repeated.append(x)
