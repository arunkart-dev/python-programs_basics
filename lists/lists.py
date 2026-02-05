fruits = ["apple","banana","orange"]
names = ["Joe","Mothi","tycoon"]
mixed = [1,"python",3.5,True]


print(fruits[1])
print(fruits[0])

for i in names:
    print(i)

#append in lists


mixed.append(6)
print(mixed)

#extends in lists

names.extend(["admin","joshi","india"])
print(names)

#insert in lists

fruits.insert(1,"Mango")
print(fruits)

#remove in lists

mixed.remove("python")
print(mixed)

#pop in lists

names.pop(0)
print(names)

#clear in lists

names.clear()
print(names)

#index in lists

print(fruits.index("apple"))

#count in lists

print(fruits.count("orange"))

#sort in lists

fruits.sort()
print(fruits)  #modifies original lists

#numbers list

nums = [4,1,3,2]
nums.sort()
nums.sort(reverse=True)
print(nums)
nums1 = [3,4,5,6,7,8]
print(nums1.reverse())
print(nums1)

#copy in lists

a = [1,2]
b = a.copy()
print(b)

#sorted in lists

sorted(nums1) #returns a new list