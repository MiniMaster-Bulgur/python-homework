import math

a = float(input())
b = float(input())

values = [
    round(math.sin(x), 2)
    for x in [a + i * 0.1 for i in range(int((b - a) / 0.1) + 1)]
]

print(values)
