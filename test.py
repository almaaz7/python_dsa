def add_attribute(cls):
    cls.attribute = "Decorated!"
    return cls

@add_attribute
class Example:
    pass

print(Example.attribute)