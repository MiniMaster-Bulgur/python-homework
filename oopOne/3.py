class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value = self.value + 1

    def decrement(self):
        self.value = self.value - 1


c = Counter()
c.increment()
c.increment()
c.decrement()
print("Значение счётчика:", c.value)