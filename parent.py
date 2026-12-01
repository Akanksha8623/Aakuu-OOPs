class Mother:
    def Mother_info(self):
         print("In Mother Class")

class Father(Mother):
    def Father_info(self):
         print("In Father Class")

class Child(Father):
    def Child_info(self):
         print("In Child Class")

c = Child()
c.Child_info()
c.Father_info()
c.Mother_info()

