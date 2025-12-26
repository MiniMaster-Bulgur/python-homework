def bubble_sort(data):
    return sorted(data)

def quick_sort(data):
    return sorted(data)

class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def sort(self, data):
        return self.strategy(data)

s = Sorter(bubble_sort)
print(s.sort([3, 1, 2]))

s.set_strategy(quick_sort)
print(s.sort([5, 2, 4]))
