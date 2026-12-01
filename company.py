# Use of Super Key
class Company:
    def get_company_name(self):
        print("In parent class")
        return "Google"

class Employee(Company):
    def info(self):
        # Calling the super class method using super function
        c_name = super().get_company_name()
        print("Akuuu works at ", c_name)

#Creating object of child class
emp = Employee()
emp.info()
#emp.get_company_name