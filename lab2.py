'''bank account lab acivity'''

class BankAccount():
    def __init__(self, account_number, account_holder_name, balance):
        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.balance = balance

    def  deposit(self, amount):
        self.balance = self.balance + amount
        print(f"amount deposited tothe account:{amount}")
        print(f"total balance in the account:{self.balance}")

    def  withdraw(self, amount):
        if amount <= self.balance-amount:
            print(f"The amount withdraw from account:{amount}")
            print(f"The current balance in the account:{self.balance}")
        else:
            print(f"insuffincent amoount in the account!!!")

    def check_balance(self):
        print(f"show balance{self.balance}")

account1 = BankAccount("101","prachi",1200)
        
account1.check_balance()
account1.deposit(500)
account1.withdraw(200)
account1.withdraw(2000)
