class Animal:
    def make_sound(self):
        pass


class Dog(Animal):
    def make_sound(self):
        print("Гав")


class Cat(Animal):
    def make_sound(self):
        print("Мяу")


class Cow(Animal):
    def make_sound(self):
        print("Му")


def animal_sounds(animals):
    for animal in animals:
        animal.make_sound()


animals = [Dog(), Cat(), Cow()]
animal_sounds(animals)
print()
