
import random
import datetime
import math
import threading
import time
import asyncio
import importlib
from functools import reduce
from result import calculate_grade
import result


# Q1: Student Class and Constructor
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Q5: Inheritance
class Student(Person):
    def __init__(self, roll_no, name, age, course):
        super().__init__(name, age)
        self.rollno = roll_no
        self.course = course
        self.__marks = 0

    # Q2: Display Student Details
    def display_details(self):
        print("Roll No:", self.rollno)
        super().display()
        print("Course:", self.course)

    # Q4: Getter
    def get_marks(self):
        return self.__marks

    # Q4: Setter
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    def calculate_result(self):
        if self.__marks >= 40:
            print("Pass")
        else:
            print("Fail")

    # Q7: Operator Overloading
    def __add__(self, other):
        return self.get_marks() + other.get_marks()

    # Q8: Static Method
    @staticmethod
    def college_name():
        print("MES College")

    # Q8: Class Method
    @classmethod
    def get_college_type(cls):
        print("Autonomous College")

    # Q3: Destructor
    def __del__(self):
        print("Student object destroyed")


# Q6: Method Overriding
class MeritStudent(Student):
    def calculate_result(self):
        print("Congratulations! Merit Student")


# Q9: Delegation
class Payment:
    def make_payment(self, amount):
        print("Payment of", amount, "completed")


class StudentAccount:
    def __init__(self):
        self.payment = Payment()

    def pay_fees(self, amount):
        self.payment.make_payment(amount)


# Q10: Container Class
class Department:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for student in self.students:
            student.display_details()


# Main Program
print("\n----- STUDENT MANAGEMENT -----")

s1 = Student(21, "Raju", 20, "MCA")
s2 = Student(22, "Tina", 21, "MCA")

s1.set_marks(85)
s2.set_marks(90)

s1.display_details()
print("Marks:", s1.get_marks())
s1.calculate_result()

print("\n----- MERIT STUDENT -----")

m1 = MeritStudent(23, "Amit", 21, "MCA")
m1.set_marks(95)
m1.calculate_result()

print("\n----- OPERATOR OVERLOADING -----")
print("Total Marks:", s1 + s2)

print("\n----- STATIC AND CLASS METHODS -----")
Student.college_name()
Student.get_college_type()


# Q9: Delegation
print("\n----- FEE PAYMENT -----")

account = StudentAccount()
account.pay_fees(5000)


# Q10: Container Class
print("\n----- DEPARTMENT STUDENTS -----")

department = Department()
department.add_student(s1)
department.add_student(s2)
department.display_students()


# Q11: Exception Handling
print("\n----- EXCEPTION HANDLING -----")

try:
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    print("Valid Marks:", marks)

except ValueError as e:
    print("Error:", e)

finally:
    print("Marks verification completed")


# Q12: Built-in Modules
print("\n----- BUILT-IN MODULES -----")

print("Square Root:", math.sqrt(85))
print("Random Number:", random.randint(1, 100))

now = datetime.datetime.now()
print("Current Date and Time:", now)


# Q13: map(), filter(), reduce()
print("\n----- MAP FILTER REDUCE -----")

student_marks = [45, 65, 80, 90, 35]

grace_marks = list(map(lambda x: x + 5, student_marks))
print("Grace Marks:", grace_marks)

passed = list(filter(lambda x: x >= 50, grace_marks))
print("Passed Students:", passed)

total = reduce(lambda x, y: x + y, grace_marks)
print("Total Marks:", total)


# Q14: User-defined Module
print("\n----- USER DEFINED MODULE -----")

grade = result.calculate_grade(s1.get_marks())
print("Grade:", grade)


# Q16: Namespace and Module Reload
print("\n----- MODULE RELOAD -----")

print("Grade before reload:", result.calculate_grade(85))

importlib.reload(result)

print("Grade after reload:", calculate_grade(95))


# Q17: Multithreading, Lock, sleep(), join()
print("\n----- MULTITHREADING -----")

lock = threading.Lock()
reports = []


def generate_report(name):
    print(name, "started")

    time.sleep(2)

    lock.acquire()
    try:
        reports.append(name)
        print(name, "completed")
        print("Critical Section")
    finally:
        lock.release()


t1 = threading.Thread(target=generate_report, args=("Student Report",))
t2 = threading.Thread(target=generate_report, args=("Fee Report",))

t1.start()
t2.start()

t1.join()
t2.join()

print("All Reports:", reports)


# Q18: Asyncio
print("\n----- ASYNCIO -----")


async def student_registration():
    print("Student registration started")
    await asyncio.sleep(2)
    print("Student registration completed")


async def fee_payment():
    print("Fee payment started")
    await asyncio.sleep(2)
    print("Fee payment completed")


async def main():
    await asyncio.gather(
        student_registration(),
        fee_payment()
    )


asyncio.run(main())


# Q19: Multiple Inheritance and MRO
print("\n----- METHOD RESOLUTION ORDER -----")


class StudentMRO(Person):
    def display(self):
        print("Student class")
        super().display()


class Teacher(Person):
    def display(self):
        print("Teacher class")
        super().display()


class TeachingAssistant(StudentMRO, Teacher):
    def display(self):
        print("Teaching Assistant class")
        super().display()


ta = TeachingAssistant("Rahul", 22)
ta.display()

print("MRO:", TeachingAssistant.mro())
