class Rbi:
    def publicPolicy(self):
        print("Check the public policy")

    def __privatepolicy(self):
        print("This is some private policy which is not accessible for the public")

class Sbi(Rbi):
    def __init__(self):
        Rbi.__init__(self)
    def callingPublicMethod(self):
        print("\nInside child class")
        self.publicPolicy()
    def callingPrivateMethod(self):
        self.__privatepolicy()

obj1 = Sbi()
# obj1.callingPublicMethod()
# obj1.callingPrivateMethod()
# obj1.publicPolicy()
# obj1.__privatepolicy()

# obj2 = Rbi()
# obj2.publicPolicy()
# obj2.__privatepolicy()