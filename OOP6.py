class Animal:
    def __init__(self, name, age):
        self.name= name
        self.age=age

    def info (self):
        return f"{self.name}, age {self.age}"
    def make_sound(self):
        return "..."

class Dog(Animal):
    def make_sound(self):
        return "Woof"

class Cat(Animal):
    def make_sound(self):
        return "Meow"

class Bird(Animal):
    def __init__(self, name, age,can_fly):
        super().__init__(name, age)
        self.can_fly= can_fly
    def make_sound(self):
        return "Chirp"
    def fly(self):
        if self.can_fly:
            return "Flying"
        else:
            return "Cannot fly"

print(Dog("Rex",3).info())
print(Dog("Rex",3).make_sound())
print(Bird("Kiwi", 2, False).fly())
print(Bird("Rio", 1, True).fly())