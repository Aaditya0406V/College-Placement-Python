
try:
    a = int(input("Enter value of a : "))
    b = int(input("Enter value of b : "))

    try:
        print(a/b)
    except:
        print("Cant divide by zero")

except ValueError:
    print("Take input as integer")
except:
    print("If you are getting some other issue so wait for some time")