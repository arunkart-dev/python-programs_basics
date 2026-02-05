student = ["adm","hjk","gfd","ght","kio","kl"]
marks = [100,25,67,35,150]

assume_top = student[0]
assume_mark_top = marks[0]

for i in range(len(marks)):
    if marks[i] > assume_mark_top:
        assume_mark_top = marks[i]
        assume_top = student[i]

print("Student", assume_top, "Top scorer", assume_mark_top)
