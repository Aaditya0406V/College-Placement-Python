class College:
    collegename = "Ram Meghe"
    def __init__(self):
        self.name = "Aaditya"
principal = College()
teacher = College()
student = College()
print(principal.collegename,"->",principal.name)
print(teacher.collegename,"->",teacher.name)
print(student.collegename,"->",student.name)

College.collegename = "Sipna College"
student.name = "Purva"
principal.collegename = "Vidya Bharti"
print()
print(principal.collegename,"--->",principal.name)
print(teacher.collegename,"--->",teacher.name)
print(student.collegename,"--->",student.name)

College.__name__ = "Twinkle"
print()
print(principal.collegename,"------>",principal.name)
print(teacher.collegename,"------>",teacher.name)
print(student.collegename,"------>",student.name)