class Student:
    college = "NRI University"

    def display(self):
        print("Instance Method")

    @classmethod
    def college_name(cls):
        print("College:", cls.college)

    @staticmethod
    def greet():
        print("Welcome Students")

s = Student()
s.display()
Student.college_name()
Student.greet()