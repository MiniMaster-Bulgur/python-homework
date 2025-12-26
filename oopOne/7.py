import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to_zero(self):
        return math.sqrt(self.x * self.x + self.y * self.y)


p = Point(3, 4)
print("Расстояние:", p.distance_to_zero())
