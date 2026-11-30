class Bank:

    def __init__(self, acc_no, balance):
        self.acc_no=acc_no
        self.balance=balance

    def deposit(self,amount):
        self.balance = balance + amount
        print("Balance = ", self.balance)

    def get_balance(self):
        print("Balance = ", self.balance)
        
acc_no = 1000
balance = 2000
amount=3000
b1 = Bank(acc_no, amount)
b1.deposit(amount)