class Student:
    def __init__(self):
        self.s_name = "Aaditya"
        self.s_rollno = 101

    def getdata(self):
        self.s_mb = 8282828282828282

obj = Student()
obj.getdata()

del obj.s_mb
obj.s_branch = "CS"
print(obj.__dict__)