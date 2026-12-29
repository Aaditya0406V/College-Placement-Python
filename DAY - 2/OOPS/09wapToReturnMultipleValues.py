def arithmatic(val1,val2):
    add = val1+val2
    sub = val1-val2
    mul = val1*val2
    div = val1/val2
    return add,sub,mul,div

val1 = int(input("Enter Value 1 : "))
val2 = int(input("Enter Value 2 : "))

result = arithmatic(val1,val2)