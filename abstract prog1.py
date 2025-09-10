#define Abstract classShape with two abstract methods getarea() and getperimeter()
# Create two subclasses Circle and Rectangle,define getarea() and getperimeter() methods
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def getarea(self):
        pass

    @abstractmethod
    def getperimeter(self):
        pass
class Circle(Shape):
    def __init__(self):
        self.radius=int(input("enter the radius:"))
    def getarea(self):
        print("area of the circle is:",3.14*self.radius**2)
    def getperimeter(self):
        perimeter=2*3.14*self.radius
        print("perimeter of the circle is:",perimeter)
c=Circle()
c.getarea()
c.getperimeter()
class Rectangle(Shape):
    def __init__(self):
        self.length=int(input("enter the length:"))
        self.breadth=int(input("enter the breadth"))
    def getarea(self):
        print("area of the rectangle is:",self.length*self.breadth)
    def getperimeter(self):
        print("perimeter of the rectangle is:",2*(self.length+self.breadth))
r=Rectangle()
r.getarea()
r.getperimeter()