a = [1,2,3,5]
n = 5
expected_sum = n*(n+1)//2
actual_sum = 0

for x in a:
    actual_sum += x

missing = expected_sum - actual_sum
print("Missing number is :  ",missing)
