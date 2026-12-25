class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
        else:
            self.balance = self.balance - amount


account = BankAccount("Khang", 100)
account.deposit(50)
print(account.balance)
account.withdraw(30)
print(account.balance)
account.withdraw(500)
print(account.balance)