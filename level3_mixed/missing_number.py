a = [1,2,3,4,8]
n = max(a)
given_set = set(a)
full_set  = set(range(1,1+n))
missing = full_set - given_set
print("Missing elements is : ",missing)
