class bank:
    def __init__(self):
        self.balance=1000
    def deposit(self,amount):
        self.balance+=amount
    def show_balance(self):
        print(self.balance)
acc1=bank()
acc1.deposit(3000)
acc1.show_balance()