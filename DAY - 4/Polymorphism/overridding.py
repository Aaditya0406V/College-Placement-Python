class RBI:
    def homeLoan_ROI(self):
        print("Home Loan Rate Of Intrest : 7.5%")

    def carLoan(self):
        print("Car Loan Rate of Intrest = 8%")

class SBI(RBI):
    def homeLoan_ROI(self):
        print("Home Loan Rate Of Intrest : 6.5%")
        super().homeLoan_ROI() #by using super key word we can access the parent class method in child class

obj = SBI()
obj.homeLoan_ROI()
obj.carLoan()