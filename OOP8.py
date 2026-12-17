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

def sound_report(animals):
    result=[]
    for animal in animals:
        result.append(f"{animal.name} : {animal.make_sound()}")
    return result

class Shelter:
    def __init__(self):
        self.animals = []

    def add(self,animal):
        self.animals.append(animal)

    def names(self):
        result = []
        for animal in self.animals:
            result.append(animal.name)
        return result

    def sounds(self):
        return sound_report(self.animals)

    def remove(self,name):
        for i in range (len(self.animals)):
            if self.animals[i].names==name:
                self.animals.pop(i)
                return True
        return False

shelter=Shelter()
shelter.add(Dog("Rex",3))
shelter.add(Cat("Mia",2))
shelter.add(Bird("Kiwi",1,True))
print(shelter.names())
print(shelter.sounds())
print(shelter.remove("Rex"))
print(shelter.names())
print(shelter.sounds())