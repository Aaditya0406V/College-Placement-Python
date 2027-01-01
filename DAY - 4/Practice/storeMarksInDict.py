n = int(input("Enter number of Students : "))
d = {}
for i in range(n):
    name = input("Enter name of student : ")
    marks = int(input("Enter the marks of student : "))
    d[name] = marks
while True:
    name = input("Enter student name to find the marks : ")
    marks = d.get(name)
    if marks is None:
        print("Student not found")
    else:
        print("The marks of",name,"are",marks)
    option = input("Do you want to find other students marks [Yes|No] : ")
    if option == "No":
        break
print("Thanks for using our application")