'''What is inheritance?
Inheritance allows one class to reuse the properties and methods of another class.

Think of it this way:
- Parent class /Base class: has common properties and methods.
- Child class / Derived Class: inherits those properties and methods and can add its own.
For example, a Dog is an Animal. So instead of writing the common animal features again, we can inherit them.'''

class College:
    def college_name(self):
        print("Sipna College Of Engineering")
class Student(College):
    def student_name(self):
        print("Name : Aaditya Vidhale")
        print("Branch : Information Technology")
obj = Student()
obj.college_name()
obj.student_name()
fun = College()
fun.college_name()
# fun.student_name()  #Error