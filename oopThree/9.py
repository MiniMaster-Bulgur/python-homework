def log_methods(cls):
    for name in cls.__dict__:
        if callable(getattr(cls, name)):
            old = getattr(cls, name)

            def new(self, *args, old=old, name=name):
                print("Вызван метод:", name)
                return old(self, *args)

            setattr(cls, name, new)
    return cls

@log_methods
class Test:
    def hello(self):
        print("Привет")

t = Test()
t.hello()
