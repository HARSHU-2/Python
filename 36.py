# Write a Python program to:
# 1. Create a class named Student.
# 2. Create a constructor accepting student name, roll number and marks.
# 3. Make marks a private data member.
# 4. Create getter and setter methods for marks.
# 5. Validate marks (0–100) inside the setter.
# 6. Create a display method to display student details.
# 7. Create two student objects and display their details.
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.rollno = roll_no
        self.__marks = 0
        self.set_marks(marks)

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Incorrect marks")

    def display(self):
        print("Name: ", self.name)
        print("Roll No: ", self.rollno)
        print("Marks: ", self.get_marks())


s1 = Student("Raju", 32, 85)
s2 = Student("Riya", 35, 95)

s1.display()
s2.display()
