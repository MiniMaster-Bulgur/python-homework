cities = input().split()

cities_tuple = tuple(cities)

result = []

for city in cities_tuple:
    if city != "Самара":
        result.append(city)

print(" ".join(result))
