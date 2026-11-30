class Circle:
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius *self.radius

N1 = int(input("Enter a Radius :"))
c1 = Circle(5)
c_area = c1.area()
print("Area of Circle is :",c_area)


#using math package
import math
class Circle:
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
    def perimeter(self):
        return 2 * math.pi * self.radius

N1 = int(input("Enter a Radius :"))
c1 = Circle(5)
c_area = c1.area()
c_perimeter =  c1.perimeter()
print("Area of Circle is :",round(c_area, 2))
print("Perimeter of Circle is :",c_perimeter)

    
