class Person:
    def Person_info(self, name, age):
        print("Inside Person Class")
        print("Name :",name, "Age :,age")

class Company:
    def Company_info(self, company_name, location):
        print("Inside Company Class")
        print("Name :",company_name, "Location :",location)

class Employee(Person, Company):
    def Employee_info(self, salary, skill):
        print("Inside Employee Class")
        print("Salary :",salary, "Skill :",skill)

emp = Employee()
salary = 50000
skill = "Python"
emp.Employee_info(salary,skill)
company_name = "Google"
location = "Mumbai"
emp.Company_info(company_name,location)
name = "Aakuuu"
age = 22
emp.Person_info(name,age)