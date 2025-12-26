items = []

for i in range(4):
    line = input()
    name, weight = line.split("=")
    items.append([name, int(weight)])

print(items)
