class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Car Name:", self.name)
        print("Car Brand:", self.brand)
        print("Car Color:", self.color)
        print("Car Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")

# Creating objects
car1 = Car("Hyryder", "Toyoto", "White", 2026)
car2 = Car("Scorpion", "Mahindra", "Black", 2022)
car3 = Car("Creta", "Hyundai", "White", 20224)

# Displaying details
car1.display()
print("------------------")

car2.display()
print("------------------")

car3.display()