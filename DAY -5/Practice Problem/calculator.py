import sys
def add():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("Addition :",a+b)

def sub():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("Subtraction :",a-b)

def mul():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("Multiplication :",a*b)

def div():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Division :",a/b)

while True:
    print("1 : Addition")
    print("2 : Subtraction")
    print("3 : Multiplication")
    print("4 : Division")
    print("5 : Exit")
    choice = int(input("Enter you choice : "))
    if choice == 1:
        add()
    elif choice == 2:
        sub()
    elif choice == 3:
        mul()
    elif choice == 4:
        div()
    elif choice == 5:
        sys.exit()
    else:
        print("Enter valid keyword for the operation")

