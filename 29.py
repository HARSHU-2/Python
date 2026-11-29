# Create a class Student with the following requirements:
# 1. Create a constructor accepting student name and marks.
# 2. Define __add__() to add marks of two students.
# 3. Define __eq__() to check whether two students have equal marks.
# 4. Create two objects:
#    - Rahul – 80 marks
#    - Priya – 90 marks
# 5. Display their total marks.
# 6. Check whether their marks are equal.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __add__(self, others):
        return self.marks + others.marks

    def __eq__(self, others):
        return self.marks == others.marks


s1 = Student("Rahul", 80)
s2 = Student("Priya", 90)

print("Total marks: ", s1 + s2)
print("Equal marks: ", s1 == s2)
