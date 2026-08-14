from abc import ABC,abstractmethod
import math 
class Shape(ABC):
    @abstractmethod
    def calcarea(self):
        pass
    @abstractmethod
    def calcperi(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def calcarea(self):
        return math.pi*self.radius*self.radius
    def calcperi(self):
        return 2*math.pi*self.radius
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def calcarea(self):
        return self.length*self.width
    def calcperi(self):
        return 2*(self.length+self.width)
class Triangle(Shape):
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    def calcarea(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s-self.a) * (s-self.b) * (s-self.c))
    def calcperi(self):
        return self.a+self.b+self.c
    
shapes=[Circle(5),Rectangle(4,6),Triangle(3,4,5)]
for shape in shapes:
    print("Area",shape.calcarea())
    print("Perimeter",shape.calcperi())
    print("===========================================")