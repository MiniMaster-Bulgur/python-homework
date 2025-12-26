class Dog:
    def __init__(self, name, age=0):
        self.name = name
        self.age = age

    def bark(self):
        print("Гав!")


d = Dog("собака")
d.bark()
