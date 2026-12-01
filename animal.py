class Animal:
    def get_name(self):
        pass
    def get_no_of_Legs(self):
        pass

class Dog(Animal):
    def __init__(self, name, no_of_Legs):
        self.name = name
        self.no_of_Legs = no_of_Legs
    def get_name(self):
        return self.name
    def get_no_of_Legs(self):
        return self.no_of_Legs

dog1 = Dog("Ronny", 4)
dog2 = Dog("Lucky", 4)
dog3 = Dog("Charlie", 4)

print("Dog Name :", dog1.get_name())
print("Dog Legs :", dog1.get_no_of_Legs())
print("Dog Name :", dog2.get_name())
print("Dog Legs :", dog2.get_no_of_Legs())
print("Dog Name :", dog3.get_name())
print("Dog Legs :", dog3.get_no_of_Legs())