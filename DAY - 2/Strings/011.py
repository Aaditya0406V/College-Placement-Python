# WAP to accept any one character and check that entered character is uppercase,lowercase,digit,special symbol and according to that display proper message

string = input("Enter your string : ")

upr = []
lwr = []
num = []
symbl = []
for i in string:
    if i.isalpha():
        if i.isupper():
            upr.append(i)
        if i.islower():
            lwr.append(i)
    if i.isnumeric():
        num.append(i)
    if not i.isalnum():
        symbl.append(i)

print("Uppercase : ",upr) 
print("Lowercase : ",lwr) 
print("Number : ",num) 
print("Symbol : ",symbl) 