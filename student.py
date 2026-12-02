class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def display(self):
        print("Student Name :", self.name)
        print("Student Roll No :", self.roll_no)
        print("Student Marks :", self.marks)
        print("=====================================")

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

    def findStudent(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()

def main():
    system = StudentManagementSystem()
    system.addStudent("Aakuuu", 101, 95)
    system.addStudent("Vaishuu", 103, 95)
    student = system.findStudent(101)
    system.displaystudents()

if __name__ == "__main__":
    main()
