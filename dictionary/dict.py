student = {
    "name" : "Arun",
    "age" : 22,
    "course": "python"
}
print(student)

#accesing values
print(student["name"])
print(student["age"])

#creating dict

d1 ={}
d2 = dict()
d3 = {"a":1,"b":2}
print(d1)
print(d2)
print(d3)

#accessing Values

print(student["name"])
print(student.get('age'))

#add
student['grade'] = "A"
print(student)
#update
student['age'] = 23
print(student)
#delete
del student["name"]
student.pop("age")
print(student)

d ={"a":1 , "b":2 , "c":3}

for key in d:
    print(key, d[key])


for k, v in d.items():
    print(k, ":", v)







