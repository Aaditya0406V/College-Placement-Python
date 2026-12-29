math = int(input("Enter the marks of Mathematics : "))
phy = int(input("Enter the marks of Physics : "))
chem = int(input("Enter the marks of Chemestry : "))

gender = input("Enter your gender : M  or F :")

percentage = math + chem + phy
percentage = percentage/3



if gender == 'M' and percentage>=65:
    print("Candididate eligible")
else:
    print("Not eligible")