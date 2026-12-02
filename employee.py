from turtle import st

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print("-" * 20)


class EmployeeManagementSystem:
    def __init__(self):
        self.employeesList = []

    def add_employee(self,emp_id,name,department,salary):
        employee = Employee(emp_id,name,department,salary)
        self.employeesList.append(employee)
        return True

    def display_employees(self):
        if not self.employeesList:
            print("No employee records found.")
            return

        for employee in self.employeesList:
            employee.display()

    def find_employee(self, emp_id):
        for employee in self.employeesList:
            if employee.emp_id == emp_id:
                employee.display()
                return
        print("Employee with employee id", emp_id, "not found.")


def main():
    
    sms = EmployeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employee")
        print("3. Find Employee by Employee Id")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            emp_id = input("Enter employee id: ")
            name = input("Enter employee name: ")
            department =(input("Enter department: "))
            salary = float(input("Enter salary: "))
            sms.add_employee(emp_id, name, department, salary)
            print("Employee added successfully!")

        elif choice == "2":
            print("\n--- Employee Records ---")
            sms.display_employees()

        elif choice == "3":
            emp_id = input("Enter employee id to search: ")
            sms.find_employee(emp_id)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()