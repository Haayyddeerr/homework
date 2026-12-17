from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self,width,height):
        self.width=width
        self.height=height

    def area(self):
        return self.width*self.height

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return math.pi * self.radius**2

def total_area(shapes):
    total=0
    for shape in shapes:
        total+=shape.area()
    return total

shapes=[Rectangle(3,4),Circle(1)]
print(Rectangle(3,4).area())
print(Circle(1).area())
print(total_area(shapes))
print(total_area([]))
    
    