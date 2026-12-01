class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def display(self):
        print("Student Name :", self.name)
        print("Student Roll NO :", self.roll_no)
        print("Student Marks :", self.marks)

class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def addStudent(self,name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def displaystudents(self):

        for student in self.studentsList:
            student.display()

def main():
    system = StudentManagementSystem()
    system.addStudent("Aakuuu", 101, 95)
    system.displaystudents()

if __name__ == "__main__":
    main()
