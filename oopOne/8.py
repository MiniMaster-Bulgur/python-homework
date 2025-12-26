class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостаточно средств")
        else:
            self.balance = self.balance - amount


acc = BankAccount("Анна")
acc.deposit(200)
acc.withdraw(50)
acc.withdraw(300)
print("Баланс:", acc.balance)