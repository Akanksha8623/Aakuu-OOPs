class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)
        print("-------------------")


# Creating 5 objects
dog1 = Dog("Lucci", "Labrador")
dog2 = Dog("Lucky", "German Shepherd")
dog3 = Dog("Ronny", "Bulldog")
dog4 = Dog("Charlie", "Pug")
dog5 = Dog("Max", "Golden Retriever")

# Printing values
dog1.display()
dog2.display()
dog3.display()
dog4.display()
dog5.display()