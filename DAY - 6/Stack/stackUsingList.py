# stack using List 
import sys
class Stack:
    def __init__(self,data):
        self.stackSize = data
        self.myStack = []
    def isFull(self):
        if self.stackSize == len(self.myStack):
            return True
        else:
            return False
    def isEmpty(self):
        if self.myStack == []:
            return True
        else:
            return False
    def push(self,value):
        if self.isFull():
            print("Stack is Full")
        else:
            self.myStack.append(value)

    def display(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack)
    def POP(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            self.myStack.pop()
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print(f"Top element of stack is {self.myStack[-1]}")
    def deleteStack(self):
        self.myStack = None

obj = Stack(size)
while True:
    
    while True:
        print("------------------------------------------------------------------------------------")
        print("1 : Push")
        print("2 : POP")
        print("3 : Peek")
        print("4 : isEmpty")
        print("5 : isFull")
        print("6 : Delete Stack")
        print("7 : Display")
        print("8 : Exit")
        choice = int(input("Enter your choice : "))
        if choice == 1:
            value = int(input("Enter value to push is Stack : "))
            obj.push(value)
        elif choice == 2:
            obj.POP()
        elif choice == 3:
            obj.peek()
        elif choice == 4:
            if obj.isEmpty():
                print("Stack is empty")
            else:
                print("Stack is not empty")
        elif choice == 5:
            if obj.isFull():
                print("Stack is full")
            else:
                print("Stack is not full")
        elif choice == 6:
            obj.deleteStack()
            print("Stack Deleted")
        elif choice == 7:
            obj.display()
        elif choice == 8:
            sys.exit()    