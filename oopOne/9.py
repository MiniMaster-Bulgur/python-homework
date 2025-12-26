import datetime

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def get_age(self):
        current_year = datetime.datetime.now().year
        return current_year - self.year


car = Car("Toyota", "Corolla", 2015)
print("Возраст машины:", car.get_age())