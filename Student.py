# Question 1 – Student Management System
# Create a Student class with:
# 1. Constructor accepting name and marks.
# 2. Getter and setter methods for marks.
# 3. A method to display student details.
# 4. Create two student objects and display their details.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    # Display method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.get_marks())


s1 = Student("Rahul", 85)
s2 = Student("Priya", 90)

s1.display()
s2.display()

# Updating marks
s1.set_marks(95)

print("Updated Details:")
s1.display()
