# Question 3 – Student Marks (Operator Overloading)
# Create a Student class with name and marks.
# Requirements:
# 1. Define __add__() to add marks of two students.
# 2. Define __eq__() to compare their marks.
# 3. Create two objects and display the results.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __add__(self, others):
        return self.marks + others.marks

    def __eq__(self, others):
        return self.marks == others.marks


s1 = Student("Rahul", 80)
s2 = Student("Priya", 80)

print("Total Marks:", s1 + s2)
print("Equal Marks:", s1 == s2)
