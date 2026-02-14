class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __init__(self, name, age):
        super().__init__(name, age)

        print(f"Assalyamu Aleykum {self.name}, you are {self.age} age")

p1 = Person("Ali", 19)
print(p1)