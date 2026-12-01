import math

class Shape:
    def calc_area(self):
        pass
    def calc_peri(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def calc_area(self):
        return math.pi * self.radius * self.radius
    def calc_peri(self):
        return 2 * math.pi * self.radius

R = int(input("Enter Any No :"))
c1 = Circle(R)
print("Area of Circle is:", c1.calc_area())
print("Perimeter of Circle is:", c1.calc_peri())
