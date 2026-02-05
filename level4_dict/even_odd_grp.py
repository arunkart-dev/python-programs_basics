g = [1,2,3,4,5,67,8,10]
group ={
    "even" : [],
    "odd" : []
}

for num in g:
    if num%2==0:
        group["even"].append(num)
    else:
        group["odd"].append(num)
print(group)