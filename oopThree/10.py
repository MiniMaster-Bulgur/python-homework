class Model:
    def __init__(self, **fields):
        self.fields = fields

    def save(self):
        keys = ", ".join(self.fields.keys())
        values = ", ".join(str(v) for v in self.fields.values())
        print("INSERT INTO", self.__class__.__name__,
              "(" + keys + ") VALUES (" + values + ")")

class User(Model):
    def __init__(self, name, email):
        super().__init__(name=name, email=email)

u = User("Иван", "ivan@mail.com")
u.save()
