class Base:
    def __init__(self):
        print("Parent Class Constructor called")
        self.a = "Aaditya"
        self.__c = "Sachin"
class Deprived(Base):
    def __init__(self):
        Base.__init__(self)
        # print(self.a)
        # print(self.__c)
obj2 = Deprived()
# obj2 = Base()
print(obj2.a)
# print(obj2.__c)