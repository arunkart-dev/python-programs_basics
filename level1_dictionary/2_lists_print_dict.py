names = ["Adams","sdfhj","oio","fghj"]
marks = [25,45,24,90]
students = {}
for i in range(len(names)):
    students[names[i]] = marks[i]
print("Students above 70 marks: ")
for nmae in students:
    if students[nmae] > 70:
        print(nmae ," :", students[nmae] )


