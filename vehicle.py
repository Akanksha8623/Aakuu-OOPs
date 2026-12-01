class Vehicle:
    def Vehicle_info(self):
        print("In Vehicle Class")

class Car(Vehicle):
    def Car_info(self):
        print("In Car Class")

class Truck(Vehicle):
    def Truck_info(self):
        print("In Truck Class")

class Sport_car(Car,Truck):
    def Sport_car_info(self):
        print("In Sport car Class")

s_car = Sport_car()
s_car.Sport_car_info()
s_car.Car_info()
s_car.Vehicle_info()
s_car.Truck_info()

