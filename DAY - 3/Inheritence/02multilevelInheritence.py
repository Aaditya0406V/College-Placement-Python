class College:
    def college_name(self):
        print("Sipna College Of Enginerring")


class Student(College):
    def student_info(self):
        print("Name : Aaditya")
        print("Branch : Information Technology")

class Exam(Student):
    def subject(self):
        print("Subject : MERN Stack")
        print("Subject : DSA")
        print("Subject : Devops")

obj = Exam()

obj.college_name()
obj.student_info()
obj.subject()