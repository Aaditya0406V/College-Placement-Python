# ================= POLYMORPHISM =================

# Polymorphism means "many forms".
# It allows the same method, function or operator to behave differently
# depending on the object or data type.

# 1. METHOD OVERRIDING
# When a child class provides its own implementation of a
# method already defined in the parent class.

# 2. RUNTIME POLYMORPHISM
# The method that executes depends on the actual object.
# Python determines which method to call at runtime.

# 3. INHERITANCE AND POLYMORPHISM
# If a child class overrides a parent method,
# the child's method gets executed.
#
# If a child class does not override the method,
# Python searches the parent class and executes its method.

# 4. OPERATOR OVERLOADING
# Same operator performs different operations depending
# on the operands.
#
# Example:
# 10 + 20             -> 30
# "Hello" + "World"   -> HelloWorld
# [1, 2] + [3, 4]     -> [1, 2, 3, 4]

# 5. PYTHON FUNCTION POLYMORPHISM
# The same function can work with different data types.
#
# Example:
# len("Python")       -> 6
# len([1, 2, 3])      -> 3
# len({"a": 1})       -> 1

# IMPORTANT:
# Python supports runtime polymorphism and operator overloading.
# Traditional method overloading (multiple methods with the same
# name but different parameters) is not directly supported.

# METHOD RESOLUTION ORDER (MRO)
# Python searches the class hierarchy to find the method.
# Use ClassName.mro() to check the search order.

# class Arithmatic:
#     def sum(a):
#         print(a)
#     def sum(a,b):
#         print(a+b)
#     def sum(a,b,c):
#         print(a+b+c)
# obj = Arithmatic()
# obj.sum(5)

# -----------------------------------------------------------

class Arithmatic:
    def __init__(self):
        print("There is no argumnet")
    def __init__(self,a):
        print("Passing one argument")
    def __init__(self,a,b):
        print("Passing two argument")

obj = Arithmatic()
obj = Arithmatic(1)
obj = Arithmatic(1,2)