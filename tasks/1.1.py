import math

R = float(input("Введите радиус круга: "))
a = float(input("Введите сторону квадрата: "))
circle_area = math.pi * R * R
square_area = a * a

print(circle_area > square_area)
