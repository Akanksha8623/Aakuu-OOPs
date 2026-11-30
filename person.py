#simple person class
class Person:
    dept = "AIML"
    def __init__(self,name,age):
        self.name = name
        self.age=age

    def getAge(self):
        return self.age

p1 = Person("Akuuuu", 22)
p_name = p1.name
p_age = p1.getAge()
print("Name = ",p_name)
print("Age :",p1.getAge())
p_dept = p1.dept
print("Department :",p_dept)