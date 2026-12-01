#Hybrid Code

class Vehicle: #parent class
    def info(self):
        print("This is Vehicle class")

class Car(Vehicle): #child class1
    def car_info(self, name):
        print("Car name is : ", name)

class Truck(Vehicle): #child class2
    def truck_info(self, name):
        print("Truck name is : ", name)

obj1 = Car()
obj1.info()
obj1.car_info("BMW")

obj2 = Truck()
obj2.info()
obj2.truck_info("TATA")