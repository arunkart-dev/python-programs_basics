a = [1,2,3,5,6,7,8,9,10]
m = len(a)+1
expected_sum = m*(m+1)//2
actual_sum = 0

for x in a:
    actual_sum += x

missing = expected_sum - actual_sum
print(missing)