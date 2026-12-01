import math

class Shape:  #parent class
    def calc_area(self):
        pass
    def calc_peri(self):
        pass

class Circle(Shape):  #child class
    def __init__(self, radius):
        self.radius = radius
    def calc_area(self):
        return math.pi * self.radius * self.radius
    def calc_peri(self):
        return 2 * math.pi * self.radius

R = int(input("Enter Any No :"))
c1 = Circle(R)
c_area = c1.calc_area()
c_peri = c1.calc_peri()
print("Area of Circle is:", c_area)
print("Perimeter of Circle is:", c_peri)
