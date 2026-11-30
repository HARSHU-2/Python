# 1. Create an Employee class with a constructor accepting employee name,
# ID and salary. Create an object and display the details.
# class Employee:
#     def __init__(self, e_name, e_id, salary):
#         self.ename = e_name
#         self.eid = e_id
#         self.salary = salary

#     def display(self):
#         print("Employee Name: ", self.ename)
#         print("Employee ID: ", self.eid)
#         print("Salary: ", self.salary)


# e1 = Employee("Rahul", 101, 85000)
# e1.display()

# Object Creation and Display / Basic Method
# 2. Create a BankAccount class with the following requirements:
# 1.Create a constructor accepting account holder name and balance.
# 2.Create a deposit() method that accepts an amount and adds it to thebalance.
# 3.Create a display() method to display account holder name and updatedbalance
# 4.Create two objects and display their details.

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance = self.balance + amount

#     def display(self):
#         print("Name: ", self.name)
#         print("Updated balance: ", self.balance)


# b1 = BankAccount("Soham", 5000)
# b2 = BankAccount("Sheetal", 6000)

# b1.deposit(15000)
# b2.deposit(18000)

# b1.display()
# b2.display()

# Getter / Setter / Encapsulation
# 3. Create a Student class that:
# 1. Has a private data member __marks.
# 2. Creates a getter method get_marks().
# 3. Creates a setter method set_marks(marks).
# 4. Validates marks between 0 and 100. If invalid, print "Incorrect marks".
# Create one student object, set marks to 85 and display marks using the getter
# class Student:
#     def __init__(self, name, rollno, marks):
#         self.name = name
#         self.rollno = rollno
#         self.__marks = 0
#         self.set_marks(marks)

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self, marks):
#         if marks >= 0 and marks <= 100:
#             self.__marks = marks
#         else:
#             print("Invalid Marks")

#     def display(self):
#         print("Name: ", self.name)
#         print("RollNo: ", self.rollno)
#         print("Marks:", self.get_marks())


# s1 = Student("Rahul", 10, 85)
# s1.display()

# Core Business Logic Implementation
# 4. Write a Python program to calculate an electricity bill based
# on units consumed
# Use these conditions:
# Units consumed	Rate
# First 100 units	₹5/unit
# Next 100 units	₹7/unit
# Above 200 units	₹10/unit
# Requirements:
# 1. Accept electricity units from the user.
# 2. Calculate the bill according to the slab rates.
# 3. Display the total electricity bill.
# units = int(input("Enter Units Consumed:"))

# if units <= 100:
#     bill = units * 5

# elif units <= 200:
#     bill = (100 * 5) + (units - 100) * 7

# else:
#     bill = (100 * 5) + (100 * 7) + (units - 200) * 10

# print("Total Electricity Bill:", bill)

# Container Class / Composition

# 5. Create a Python program with the following requirements:
# 1. Create a Book class with a constructor accepting book name and author.
# 2. Create a Library class.
# 3. Inside the Library class, create a list to store Book objects.
# 4. Create an add_book() method to add books to the list.
# 5. Create a display_books() method to display all book details
# class Book:
#     def __init__(self, name, author):
#         self.name = name
#         self.author = author


# class Library:
#     def __init__(self):
#         self.books = []

#     def add_book(self, book):
#         self.books.append(book)

#     def display(self):
#         print("Library Books")

#         for book in self.books:
#             print("Name: ", book.name)
#             print("Author: ", book.author)
#             print()


# b1 = Book("Python Programming", "John")
# b2 = Book("Data Structures", "Mark")

# lib = Library()

# lib.add_book(b1)
# lib.add_book(b2)

# lib.display()

# 6. Write a Python program that:
# 1. Accepts account balance and withdrawal amount.
# 2. Raises a ValueError if the withdrawal amount exceeds the balance.
# 3. Handles invalid input and insufficient balance.
# 4. Uses finally to print "Transaction completed".
# balance = int(input("Enter account balance: "))
# try:
#     amount = int(input("Enter withdrawal amount: "))

#     if amount > balance:
#         raise ValueError("Insufficient Balance")

#     balance = balance - amount
#     print("Remaining balance:", balance)

# except ValueError as e:
#     print("Error:", e)

# finally:
#     print("Transaction completed")

# 7. Write a Python program that:
# 1. Imports random and datetime.
# 2. Generates a random 6-digit OTP.
# 3. Displays the current date and time.
# 4. Uses a class method to display the application name.
# import random
# import datetime


# class Application:
#     @classmethod
#     def display(cls):
#         print("Application : Secure Banking App")


# otp = random.randint(100000, 999999)
# print("OTP: ", otp)

# now = datetime.datetime.now()
# print("Current Date and Time: ", now)

# Application.display()

# 8. Create a Python program that:
# 1. Creates a parent class Employee with name and salary.
# 2. Creates a child class Manager that inherits Employee.
# 3. Uses super() to initialize parent class members.
# 4. Displays employee name, salary and manager department.
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Name: ", self.name)
#         print("Salary: ", self.salary)


# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def show_details(self):
#         self.display()
#         print("Department: ", self.department)


# m1 = Manager("Rahul", 90000, "IT")
# m1.show_details()

# 9. Create a Product class with the following requirements:
# 1. Create a constructor accepting product name and price.
# 2. Define __add__() to overload the + operator.
# 3. Add the prices of two Product objects.
# 4. Display the total price.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __add__(self, others):
        return self.price + others.price


p1 = Product("CCTV", 30000)
p2 = Product("Computer", 50000)

print("Total Price: ", p1 + p2)

# 10. Write a Python program that:
# 1. Imports the threading module.
# 2. Creates two functions: process_order1() and process_order2().
# 3. Each function prints its order processing status.
# 4. Creates two threads using threading.Thread().
# 5. Starts both threads using start().
# 6. Uses join() to wait for both threads.
# 7. Prints "All orders processed" at the end.
# import threading


# def process_order1():
#     print("Order 1 is being processed")


# def process_order2():
#     print("Order 2 is being processed")


# t1 = threading.Thread(target=process_order1)
# t2 = threading.Thread(target=process_order2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()
# print("All orders processed")
