class Vehicle:
    def Vehicle_info(self):
        print("In Vehicle Class")

class Car(Vehicle):
    def Car_info(self):
        print("In Car Class")

class Sport_car(Car):
    def Sport_car_info(self):
        print("In Sport car Class")

s_car = Sport_car()
s_car.Sport_car_info()
s_car.Car_info()
s_car.Vehicle_info()

