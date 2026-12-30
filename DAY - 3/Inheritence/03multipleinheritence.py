class Submarks:
    MERN = int(input("Enter MERN marks : "))
    DSA = int(input("Enter DSA marks : "))
    Devops = int(input("Enter DEVEOPS marks : "))

class Practical_Marks:
    dsaprac = int(input("Enter practical marks of DSA : "))

class Average(Submarks,Practical_Marks):
    def __init__(self):
        self.percentage = self.MERN + self.DSA + self.Devops + self.dsaprac
        self.percentage = self.percentage*100/350

class Result(Average):
    def total(self):
        if self.percentage>=40:
            print("Pass")
        else:
            print("Fail")
obj = Result()
obj.total()

