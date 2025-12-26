class AgeDescriptor:
    def __get__(self, instance, owner):
        return instance._age

    def __set__(self, instance, value):
        if type(value) == int and 0 <= value <= 120:
            instance._age = value
        else:
            print("Неверный возраст")


class Person:
    age = AgeDescriptor()

    def __init__(self, age):
        self.age = age


p = Person(25)
print(p.age)
p.age = 200
