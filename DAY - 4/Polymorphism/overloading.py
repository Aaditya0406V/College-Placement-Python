class Deposit:
    def __init__(self,cash):
        self.cash = cash
d1 = Deposit(1000)
d2 = Deposit(2000)
print(d1 + d2)