registry = {}

class PluginMeta(type):
    def __new__(cls, name, bases, attrs):
        new_class = super().__new__(cls, name, bases, attrs)
        registry[name] = new_class
        return new_class

class PluginA(metaclass=PluginMeta):
    pass

class PluginB(metaclass=PluginMeta):
    pass

print(registry)
