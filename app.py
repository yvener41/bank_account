class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount < 0:
            print("Can't Deposit Negative Amount.")
            return
        self.balance = self.balance + amount
        print(f"Amount Deposited ${amount}, Balance Now ${self.balance}")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Can't Withdraw More than the Actual Balance ${self.balance}")
        self.balance = self.balance - amount
        print(f"Withdraw in the amount of ${amount} was succesfull and the balance now is ${self.balance}")
    
    def show_balance(self):
        print(f"Your Total Balance is ${self.balance}")
owner_1 = BankAccount('Yvener', 0)
owner_1.deposit(1000)
owner_1.withdraw(80)
owner_1.show_balance()
