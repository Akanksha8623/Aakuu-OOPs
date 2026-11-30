class Course_info:
    college_name  = "Saraswati College"
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def showinfo(self):
        return self.college_name, self.course_name, self.duration

n1 = Course_info("AIML", "2 years")
n2 = Course_info("Data Science", "1.5 years")

print(n1.course_name)
print(n1.duration)
print(n2.course_name)
print(n2.duration)
print(n1.showinfo())
print(n2.showinfo())