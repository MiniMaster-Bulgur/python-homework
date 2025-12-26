class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def get_info(self):
        return "Студент: " + self.name + ", Оценка: " + str(self.grade)


s = Student("Иван", 5)
print(s.get_info())

