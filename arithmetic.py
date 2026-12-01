# Q1 define a class calculator with methods to add, subtract, multiply and divide two numbers. Create an object of the class and call all the methods.

class calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        
    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        return self.a / self.b

a1 = calculator(4, 2)
print("Addition of two numbers is:", a1.add())
print("Subtraction of two numbers is:", a1.subtract())
print("Multiplication of two numbers is:", a1.multiply())
print("Division of two numbers is:", a1.divide())