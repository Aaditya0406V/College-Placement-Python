class Father:
    def __init__(self):
        print("Father : I am already at breakfast table")
class Child(Father):
    def __init__(self):
        super().__init__()
        print("Child : I will be late for breakfast")

obj = Child()