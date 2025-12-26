class Statistics:
    def __init__(self, numbers):
        self.numbers = numbers
        self._mean = None
        self._median = None
        self._mode = None

    def mean(self):
        if self._mean is None:
            self._mean = sum(self.numbers) / len(self.numbers)
        return self._mean

    def median(self):
        if self._median is None:
            nums = sorted(self.numbers)
            mid = len(nums) // 2
            self._median = nums[mid]
        return self._median

    def mode(self):
        if self._mode is None:
            counts = {}
            for n in self.numbers:
                counts[n] = counts.get(n, 0) + 1
            self._mode = max(counts, key=counts.get)
        return self._mode


s = Statistics([1, 2, 2, 3, 4])
print(s.mean())
print(s.median())
print(s.mode())

