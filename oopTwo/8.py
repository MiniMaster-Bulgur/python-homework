from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        print("Машина заведена")

    def stop_engine(self):
        print("Машина заглушена")


class Motorcycle(Vehicle):
    def start_engine(self):
        print("Мотоцикл заведен")

    def stop_engine(self):
        print("Мотоцикл заглушен")


car = Car()
car.start_engine()
car.stop_engine()
