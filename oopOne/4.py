class Wallet:
    def __init__(self):
        self.balance = 0

    def add_money(self, amount):
        self.balance = self.balance + amount

    def spend_money(self, amount):
        if amount > self.balance:
            print("Недостаточно средств")
        else:
            self.balance = self.balance - amount


w = Wallet()
w.add_money(100)
w.spend_money(30)
w.spend_money(100)
print("Баланс:", w.balance)