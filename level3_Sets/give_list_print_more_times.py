a = [1,2,3,4,4,5,6,1,2,3,4,1,2,3,4,5,6,7]
more_than_1_time = []
only_one = []
for x in a:
    if a.count(x) > 1:
        more_than_1_time.append(x)
print(more_than_1_time)

for y in a:
    if a.count(y) == 1:
        only_one.append(y)
print(only_one)

